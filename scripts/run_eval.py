#!/usr/bin/env python3
"""Rule-based partial Match/Recommend eval for Career Transition Kit samples.

Computes locationRemoteSalary from city tier + salary bands.
Other dimensions use simple keyword heuristics and are marked llmRequired.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROFILE = ROOT / "docs" / "examples" / "sample-profile.json"
DEFAULT_JOBS = ROOT / "docs" / "examples" / "sample-jobs.json"
DEFAULT_RUBRIC = ROOT / "templates" / "rubric.template.yaml"
DEFAULT_OUT = ROOT / "docs" / "examples" / "sample-eval-output.json"


# ---------------------------------------------------------------------------
# Minimal YAML subset loader (stdlib only) for rubric.template.yaml
# ---------------------------------------------------------------------------

def _parse_scalar(raw: str) -> Any:
    s = raw.strip()
    if not s:
        return ""
    if s.startswith('"') and s.endswith('"'):
        return s[1:-1]
    if s.startswith("'") and s.endswith("'"):
        return s[1:-1]
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        parts = [p.strip() for p in inner.split(",")]
        return [_parse_scalar(p) for p in parts]
    if s.startswith("{") and s.endswith("}"):
        # inline map: { minK: 10, maxK: 15, score: 40 }
        inner = s[1:-1].strip()
        obj: dict[str, Any] = {}
        if inner:
            for part in inner.split(","):
                if ":" not in part:
                    continue
                k, v = part.split(":", 1)
                obj[k.strip()] = _parse_scalar(v)
        return obj
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low == "null" or low == "~":
        return None
    try:
        if "." in s:
            return float(s)
        return int(s)
    except ValueError:
        return s


def load_yaml(path: Path) -> dict[str, Any]:
    """Parse a constrained YAML subset used by rubric.template.yaml."""
    try:
        import yaml  # type: ignore

        with path.open(encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if isinstance(data, dict):
            return data
    except Exception:
        pass

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    root: dict[str, Any] = {}
    stack: list[tuple[int, Any]] = [(-1, root)]

    i = 0
    while i < len(lines):
        raw = lines[i]
        i += 1
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        # strip inline comments outside quotes
        line = re.sub(r"\s+#.*$", "", raw) if "#" in raw else raw
        if not line.strip():
            continue

        indent = len(line) - len(line.lstrip(" "))
        content = line.strip()

        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if content.startswith("- "):
            item_raw = content[2:].strip()
            if not isinstance(parent, list):
                raise ValueError(f"list item under non-list parent: {content}")
            if item_raw and ":" in item_raw and not item_raw.startswith("{"):
                # - key: value  (single-line mapping item) — rare
                parent.append(_parse_scalar(item_raw))
            else:
                parent.append(_parse_scalar(item_raw) if item_raw else {})
            continue

        if ":" not in content:
            continue

        key, _, rest = content.partition(":")
        key = key.strip()
        rest = rest.strip()

        if rest == "":
            # look ahead: list or map
            j = i
            child: Any = {}
            while j < len(lines):
                peek = lines[j]
                if not peek.strip() or peek.lstrip().startswith("#"):
                    j += 1
                    continue
                peek_indent = len(peek) - len(peek.lstrip(" "))
                if peek_indent <= indent:
                    break
                if peek.strip().startswith("- "):
                    child = []
                break
            if isinstance(parent, dict):
                parent[key] = child
            stack.append((indent, child))
        else:
            if isinstance(parent, dict):
                parent[key] = _parse_scalar(rest)

    return root


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Scoring helpers
# ---------------------------------------------------------------------------

def build_city_lookup(rubric: dict, profile: dict) -> dict[str, str]:
    """Map city name → tier. Prefer profile.constraints.cityPriority over rubric placeholders."""
    lookup: dict[str, str] = {}
    rubric_tiers = rubric.get("cityTier") or {}
    for tier, cities in rubric_tiers.items():
        if isinstance(cities, list):
            for c in cities:
                lookup[str(c).strip().lower()] = tier

    profile_tiers = (profile.get("constraints") or {}).get("cityPriority") or {}
    for tier, cities in profile_tiers.items():
        if isinstance(cities, list):
            for c in cities:
                lookup[str(c).strip().lower()] = tier
    return lookup


def city_score(job: dict, lookup: dict[str, str], rubric: dict) -> tuple[float, str, str]:
    scores = rubric.get("cityTierScores") or {}
    city = str(job.get("city") or "").strip()
    remote = bool(job.get("remote"))

    candidates = [city.lower()]
    if remote or city in ("远程", "Remote", "remote"):
        candidates.extend(["远程", "remote"])

    tier = "unknown"
    for c in candidates:
        if c in lookup:
            tier = lookup[c]
            break

    score = float(scores.get(tier, scores.get("unknown", 50)))
    return score, tier, city


def salary_score(salary_k: Any, rubric: dict, profile: dict) -> tuple[float, str]:
    bands = rubric.get("salaryBands") or []
    try:
        sk = float(salary_k) if salary_k is not None else None
    except (TypeError, ValueError):
        sk = None

    # Optional: blend with profile floors (soft nudge, still rule-based)
    target = (profile.get("constraints") or {}).get("salaryTargetMinK")
    preferred = (profile.get("constraints") or {}).get("salaryPreferredMinK")

    note_parts: list[str] = []
    if sk is None:
        return 50.0, "salaryK missing → default 50"

    base = 50.0
    for band in bands:
        if not isinstance(band, dict):
            continue
        min_k = band.get("minK")
        max_k = band.get("maxK")
        lo = float("-inf") if min_k is None else float(min_k)
        hi = float("inf") if max_k is None else float(max_k)
        if lo <= sk < hi or (max_k is None and sk >= lo):
            base = float(band.get("score", 50))
            note_parts.append(f"band score={base}")
            break

    if target is not None and sk < float(target):
        base = min(base, 30.0)
        note_parts.append(f"below salaryTargetMinK={target}")
    elif preferred is not None and sk >= float(preferred):
        base = max(base, min(100.0, base + 5))
        note_parts.append(f"meets salaryPreferredMinK={preferred}")

    return base, "; ".join(note_parts) if note_parts else f"salaryK={sk}"


def location_remote_salary(
    job: dict, profile: dict, rubric: dict, lookup: dict[str, str]
) -> dict[str, Any]:
    mix = rubric.get("locationRemoteSalaryMix") or {}
    cw = float(mix.get("cityWeight", 0.55))
    sw = float(mix.get("salaryWeight", 0.45))
    c_score, tier, city = city_score(job, lookup, rubric)
    s_score, s_note = salary_score(job.get("salaryK"), rubric, profile)
    total = round(cw * c_score + sw * s_score, 1)
    return {
        "score": total,
        "llmRequired": False,
        "note": f"city={city} tier={tier}({c_score}) · salary({s_score}: {s_note}) · mix {cw}/{sw}",
        "detail": {"cityScore": c_score, "cityTier": tier, "salaryScore": s_score},
    }


def tokenize(*parts: str) -> set[str]:
    text = " ".join(p for p in parts if p)
    # split CJK-ish by keeping 2+ char runs and latin tokens
    tokens = set()
    for m in re.finditer(r"[A-Za-z][A-Za-z0-9+.#/-]{1,}|[\u4e00-\u9fff]{2,}", text):
        tokens.add(m.group().lower())
    return tokens


def profile_corpus(profile: dict) -> set[str]:
    chunks: list[str] = []
    meta = profile.get("meta") or {}
    chunks.append(str(meta.get("primaryIdentity") or ""))
    tracks = meta.get("targetTracks") or {}
    for t in tracks.values():
        if isinstance(t, dict):
            chunks.append(str(t.get("label") or ""))
    for s in profile.get("strengths") or []:
        chunks.append(str(s))
    ev = profile.get("evidence") or {}
    for slot in ev.values():
        if isinstance(slot, dict):
            chunks.extend(str(v) for v in slot.values() if isinstance(v, (str, list)))
        elif isinstance(slot, str):
            chunks.append(slot)
    et = profile.get("experienceTranslation") or {}
    for k, v in et.items():
        chunks.append(str(k))
        chunks.append(str(v))
    for g in profile.get("gaps") or []:
        if isinstance(g, dict):
            chunks.append(str(g.get("id") or ""))
            chunks.append(str(g.get("note") or ""))
    return tokenize(*chunks)


def job_corpus(job: dict) -> set[str]:
    reqs = job.get("requirements") or []
    req_text = " ".join(str(r) for r in reqs)
    return tokenize(
        str(job.get("title") or ""),
        str(job.get("description") or ""),
        req_text,
        str(job.get("categoryHint") or ""),
    )


def overlap_ratio(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / max(1, min(len(a), len(b)))


def heuristic_score(ratio: float, soft_floor: float = 25.0, ceiling: float = 85.0) -> float:
    """Map overlap ratio to a soft score; never claim certainty."""
    return round(soft_floor + (ceiling - soft_floor) * max(0.0, min(1.0, ratio * 2.5)), 1)


def direction_fit(job: dict, profile: dict) -> dict[str, Any]:
    tracks = (profile.get("meta") or {}).get("targetTracks") or {}
    title = str(job.get("title") or "").lower()
    hint = str(job.get("categoryHint") or "").lower()
    desc = str(job.get("description") or "").lower()
    blob = f"{title} {hint} {desc}"

    best_w = 0.05
    best_label = "none"
    for key, t in tracks.items():
        if not isinstance(t, dict):
            continue
        label = str(t.get("label") or "")
        weight = float(t.get("weight") or 0)
        # light keyword hooks — industry-agnostic-ish
        needles = [w.lower() for w in re.findall(r"[\u4e00-\u9fff]{2,}|[a-z]{2,}", label.lower())]
        hit = any(n in blob for n in needles if len(n) >= 2)
        # categoryHint shortcuts
        if key == "primary" and any(x in hint for x in ("ai-pm", "pm", "product")):
            hit = True
        if "growth" in hint or "运营" in label:
            if "运营" in blob or "growth" in blob:
                hit = True
        if "devrel" in hint or "写作" in label:
            if "写作" in blob or "devrel" in hint or "开发者" in blob:
                hit = True
        if hit and weight >= best_w:
            best_w = weight
            best_label = label or key

    # map track weight to score band
    score = round(35 + best_w * 60, 1) if best_label != "none" else 30.0
    return {
        "score": score,
        "llmRequired": True,
        "note": f"heuristic track≈{best_label} (w={best_w}); full score via modes/recommend-deep.md",
    }


def match_weights(rubric: dict) -> dict[str, float]:
    m = rubric.get("match") or {}
    out: dict[str, float] = {}
    for k, v in m.items():
        if isinstance(v, dict) and "weight" in v:
            if v.get("optional") and float(v.get("weight") or 0) == 0:
                continue
            out[k] = float(v["weight"])
    return out


def recommend_weights(rubric: dict) -> dict[str, float]:
    m = rubric.get("recommend") or {}
    out: dict[str, float] = {}
    for k, v in m.items():
        if isinstance(v, dict) and "weight" in v:
            out[k] = float(v["weight"])
    return out


def band_match(total: float, rubric: dict) -> str:
    bands = rubric.get("matchBands") or {}
    high = float(bands.get("high", 75))
    mid = float(bands.get("mid", 50))
    if total >= high:
        return "high"
    if total >= mid:
        return "mid"
    return "low"


def band_recommend(total: float, rubric: dict) -> str:
    bands = rubric.get("recommendBands") or {}
    p0 = float(bands.get("P0", 75))
    p1 = float(bands.get("P1", 60))
    p2 = float(bands.get("P2", 45))
    if total >= p0:
        return "P0"
    if total >= p1:
        return "P1"
    if total >= p2:
        return "P2"
    return "Archive"


def evaluate_job(job: dict, profile: dict, rubric: dict, lookup: dict[str, str]) -> dict[str, Any]:
    p_tokens = profile_corpus(profile)
    j_tokens = job_corpus(job)
    ratio = overlap_ratio(p_tokens, j_tokens)
    base = heuristic_score(ratio)

    loc = location_remote_salary(job, profile, rubric, lookup)

    # barrier: engineering-heavy titles → higher barrier for non-eng profile
    title = str(job.get("title") or "")
    barrier = 70.0
    if any(x in title for x in ("工程师", "Backend", "Go", "后端")):
        barrier = 25.0
    elif any(x in title for x in ("初级", "助理", "校招", "转行友好")):
        barrier = 80.0
    elif "正式 PM" in " ".join(str(r) for r in (job.get("requirements") or [])) or "互联网正式" in " ".join(
        str(r) for r in (job.get("requirements") or [])
    ):
        barrier = 35.0

    gaps = profile.get("gaps") or []
    high_gaps = sum(1 for g in gaps if isinstance(g, dict) and g.get("severity") == "high")
    gap_fill = max(30.0, 80.0 - high_gaps * 15)

    evidence_statuses = []
    for slot in (profile.get("evidence") or {}).values():
        if isinstance(slot, dict):
            evidence_statuses.append(str(slot.get("status") or ""))
    ready_n = sum(1 for s in evidence_statuses if s == "ready")
    evidence_score = min(85.0, 40.0 + ready_n * 15 + base * 0.2)

    match_dims = {
        "capabilityOverlap": {
            "score": base,
            "llmRequired": True,
            "note": f"token overlap≈{ratio:.2f}; refine via modes/match-eval.md",
        },
        "evidenceReady": {
            "score": round(evidence_score, 1),
            "llmRequired": True,
            "note": f"ready slots={ready_n}; heuristic only",
        },
        "experienceTranslation": {
            "score": round(min(80.0, base + 5), 1),
            "llmRequired": True,
            "note": "uses experienceTranslation keywords; LLM for mapping quality",
        },
        "gapFillable": {
            "score": round(gap_fill, 1),
            "llmRequired": True,
            "note": f"high-severity gaps={high_gaps}",
        },
        "transitionBarrier": {
            "score": barrier,
            "llmRequired": True,
            "note": "title/requirements heuristic",
        },
        "locationRemoteSalary": loc,
    }

    mw = match_weights(rubric)
    match_total = 0.0
    for k, w in mw.items():
        match_total += float(match_dims[k]["score"]) * w
    match_total = round(match_total, 1)

    df = direction_fit(job, profile)
    sal_roi = loc["detail"]["salaryScore"]
    recommend_dims = {
        "directionFit": df,
        "marketSupply": {
            "score": 55.0,
            "llmRequired": True,
            "note": "placeholder — needs market judgment via modes/recommend-deep.md",
        },
        "companyBusiness": {
            "score": 55.0,
            "llmRequired": True,
            "note": "placeholder — fictional cos have no real intel",
        },
        "growthEndorsement": {
            "score": round(min(75.0, base + 10), 1),
            "llmRequired": True,
            "note": "heuristic from overlap",
        },
        "applyROI": {
            "score": 60.0 if match_total >= 50 else 40.0,
            "llmRequired": True,
            "note": "placeholder from match band",
        },
        "salaryROI": {
            "score": sal_roi,
            "llmRequired": True,
            "note": "seeded from salary band; LLM for market position",
        },
    }

    rw = recommend_weights(rubric)
    rec_total = 0.0
    for k, w in rw.items():
        rec_total += float(recommend_dims[k]["score"]) * w
    rec_total = round(rec_total, 1)

    composite = None
    if (rubric.get("composite") or {}).get("enabled", True):
        composite = round(math.sqrt(max(0.0, match_total) * max(0.0, rec_total)), 1)

    return {
        "jobId": job.get("id"),
        "company": job.get("company"),
        "title": job.get("title"),
        "match": match_dims,
        "matchTotal": match_total,
        "matchBand": band_match(match_total, rubric),
        "recommend": recommend_dims,
        "recommendTotal": rec_total,
        "priorityBand": band_recommend(rec_total, rubric),
        "composite": composite,
        "llmRequired": True,
        "note": "Partial rule eval. Complete Match/Recommend via modes/*.md",
    }


def extract_jobs(payload: Any) -> list[dict]:
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        if isinstance(payload.get("jobs"), list):
            return payload["jobs"]
    raise ValueError("jobs file must be a list or { jobs: [...] }")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Career Transition Kit — partial rule-based JD evaluation"
    )
    parser.add_argument("--profile", type=Path, default=DEFAULT_PROFILE)
    parser.add_argument("--jobs", type=Path, default=DEFAULT_JOBS)
    parser.add_argument("--rubric", type=Path, default=DEFAULT_RUBRIC)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    profile = load_json(args.profile)
    jobs_payload = load_json(args.jobs)
    rubric = load_yaml(args.rubric)
    jobs = extract_jobs(jobs_payload)

    meta = {}
    if isinstance(jobs_payload, dict):
        meta = dict(jobs_payload.get("meta") or {})

    lookup = build_city_lookup(rubric, profile)
    results = [evaluate_job(j, profile, rubric, lookup) for j in jobs]

    def rel_posix(p: Path) -> str:
        try:
            return p.resolve().relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            return p.as_posix()

    out_doc = {
        "meta": {
            "fictional": meta.get("fictional", True),
            "source": meta.get("source", "kit-demo-only"),
            "note": "Rule-partial scores; llmRequired dims need modes",
            "profile": rel_posix(args.profile),
            "jobs": rel_posix(args.jobs),
            "rubric": rel_posix(args.rubric),
            "rubricVersion": rubric.get("version"),
            "jobCount": len(results),
        },
        "results": results,
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(out_doc, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"OK: evaluated {len(results)} jobs → {args.out}")
    for r in results:
        print(
            f"  {r['jobId']}: match={r['matchTotal']}({r['matchBand']}) "
            f"rec={r['recommendTotal']}({r['priorityBand']}) "
            f"loc={r['match']['locationRemoteSalary']['score']} "
            f"composite={r['composite']}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
