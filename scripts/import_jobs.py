#!/usr/bin/env python3
"""Import unified JD batch JSON into workspace/jobs-seed.json.

Supports Channel A mid-schema (snake_case + platform) and Kit Job objects.
Dedupes by (platform, sourceUrl). Does not read sibling private job libraries.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SEED = ROOT / "workspace" / "jobs-seed.json"

SALARY_RE = re.compile(
    r"(?P<a>\d+(?:\.\d+)?)\s*[-~—–]\s*(?P<b>\d+(?:\.\d+)?)\s*[kK万]?"
    r"|(?P<single>\d+(?:\.\d+)?)\s*[kK]"
    r"|(?P<wan>\d+(?:\.\d+)?)\s*万"
)


def _now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def _norm_url(url: str | None) -> str:
    if not url:
        return ""
    u = url.strip()
    # strip common tracking query noise lightly
    if "?" in u:
        base, _q = u.split("?", 1)
        # keep URL as-is if short; prefer base for boss/zhilian style ids in path
        if len(base) > 20:
            return base.rstrip("/")
    return u.rstrip("/")


def _parse_salary_k(raw: Any) -> float | None:
    if raw is None or raw == "":
        return None
    if isinstance(raw, (int, float)):
        return float(raw)
    s = str(raw).strip()
    m = SALARY_RE.search(s.replace(" ", ""))
    if not m:
        digits = re.findall(r"\d+(?:\.\d+)?", s)
        if len(digits) >= 2:
            a, b = float(digits[0]), float(digits[1])
            mid = (a + b) / 2
            if "万" in s:
                return mid * 10  # 万/月 ≈ 10K
            return mid
        if len(digits) == 1:
            v = float(digits[0])
            return v * 10 if "万" in s else v
        return None
    if m.group("a") and m.group("b"):
        a, b = float(m.group("a")), float(m.group("b"))
        mid = (a + b) / 2
        chunk = m.group(0)
        if "万" in chunk or "万" in s:
            return mid * 10
        return mid
    if m.group("single"):
        return float(m.group("single"))
    if m.group("wan"):
        return float(m.group("wan")) * 10
    return None


def _infer_remote(city: str, text: str) -> bool:
    blob = f"{city} {text}".lower()
    return any(k in blob for k in ("远程", "remote", "居家", "home office"))


def _split_requirements(body: str, existing: list[str] | None) -> list[str]:
    if existing:
        return [str(x).strip() for x in existing if str(x).strip()]
    if not body:
        return []
    lines = []
    for line in re.split(r"[\n\r]+|(?<=[；;。])", body):
        t = line.strip().lstrip("-•*·0123456789.、)） ")
        if 4 <= len(t) <= 120:
            lines.append(t)
        if len(lines) >= 8:
            break
    return lines


def _stable_id(platform: str, source_url: str, company: str, title: str) -> str:
    key = f"{platform}|{_norm_url(source_url)}|{company}|{title}".encode("utf-8")
    h = hashlib.sha1(key).hexdigest()[:10]
    plat = platform or "unk"
    return f"imp-{plat}-{h}"


def _dedupe_key(job: dict[str, Any]) -> str:
    plat = str(job.get("platform") or "").strip().lower()
    url = _norm_url(job.get("sourceUrl") or job.get("source_url"))
    if plat and url:
        return f"p:{plat}|u:{url}"
    if url:
        return f"u:{url}"
    company = str(job.get("company") or "").strip().lower()
    title = str(job.get("title") or "").strip().lower()
    city = str(job.get("city") or "").strip().lower()
    return f"w:{company}|{title}|{city}"


def _is_mid_record(item: dict[str, Any]) -> bool:
    return any(
        k in item
        for k in ("jd_body", "source_url", "job_id", "collected_at", "salary")
    ) and "description" not in item


def normalize_record(
    item: dict[str, Any],
    *,
    batch_id: str | None,
    default_platform: str | None,
) -> dict[str, Any]:
    if _is_mid_record(item):
        platform = str(
            item.get("platform") or default_platform or "other"
        ).strip().lower()
        title = str(item.get("title") or "").strip()
        company = str(item.get("company") or "").strip()
        location = str(item.get("location") or item.get("city") or "").strip() or "未知"
        body = str(item.get("jd_body") or item.get("description") or "").strip()
        source_url = str(item.get("source_url") or item.get("sourceUrl") or "").strip()
        salary_k = _parse_salary_k(item.get("salary") or item.get("salaryK"))
        fetched = str(item.get("collected_at") or item.get("fetchedAt") or _now_iso())
        reqs = _split_requirements(body, item.get("requirements"))
        remote = bool(item.get("remote")) if "remote" in item else _infer_remote(location, body)
        job_id = str(item.get("job_id") or "").strip()
        kid = job_id if job_id.startswith("imp-") or job_id.startswith("demo-") else None
        if not kid:
            kid = _stable_id(platform, source_url or job_id, company, title)
        source_type = str(item.get("sourceType") or f"manual-{platform}")
        out: dict[str, Any] = {
            "id": kid,
            "company": company or "未知公司",
            "title": title or "未知职位",
            "city": location,
            "salaryK": salary_k,
            "remote": remote,
            "requirements": reqs,
            "description": body,
            "sourceUrl": source_url,
            "sourceType": source_type,
            "platform": platform,
            "fetchedAt": fetched,
        }
        if batch_id:
            out["sourceBatch"] = batch_id
        if item.get("categoryHint"):
            out["categoryHint"] = item["categoryHint"]
        return out

    # Already Kit-shaped (or close)
    platform = str(
        item.get("platform") or default_platform or "other"
    ).strip().lower()
    source_url = str(item.get("sourceUrl") or item.get("source_url") or "").strip()
    company = str(item.get("company") or "").strip() or "未知公司"
    title = str(item.get("title") or "").strip() or "未知职位"
    city = str(item.get("city") or item.get("location") or "").strip() or "未知"
    body = str(item.get("description") or item.get("jd_body") or "").strip()
    salary_k = item.get("salaryK")
    if salary_k is None:
        salary_k = _parse_salary_k(item.get("salary"))
    reqs = item.get("requirements")
    if not isinstance(reqs, list):
        reqs = _split_requirements(body, None)
    else:
        reqs = [str(x).strip() for x in reqs if str(x).strip()]
    remote = bool(item.get("remote")) if "remote" in item else _infer_remote(city, body)
    kid = str(item.get("id") or "").strip() or _stable_id(
        platform, source_url, company, title
    )
    source_type = str(
        item.get("sourceType")
        or (
            f"manual-{platform}"
            if platform not in ("public", "ats", "other", "")
            else "public-url"
        )
    )
    out = {
        "id": kid,
        "company": company,
        "title": title,
        "city": city,
        "salaryK": salary_k,
        "remote": remote,
        "requirements": reqs,
        "description": body,
        "sourceUrl": source_url,
        "sourceType": source_type,
        "platform": platform or "other",
        "fetchedAt": str(item.get("fetchedAt") or item.get("collected_at") or _now_iso()),
    }
    if batch_id or item.get("sourceBatch"):
        out["sourceBatch"] = str(batch_id or item.get("sourceBatch"))
    for opt in ("categoryHint", "applyStatus", "appliedAt", "notes"):
        if opt in item and item[opt] is not None:
            out[opt] = item[opt]
    return out


def extract_items(payload: Any) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Return (items, batch_meta)."""
    meta: dict[str, Any] = {}
    if isinstance(payload, list):
        return [x for x in payload if isinstance(x, dict)], meta
    if not isinstance(payload, dict):
        raise ValueError("Input JSON must be an object or array")

    meta = dict(payload.get("meta") or {})
    for key in ("jobs", "items", "records", "batch"):
        if key in payload and isinstance(payload[key], list):
            return [x for x in payload[key] if isinstance(x, dict)], meta
    # single job object
    if "title" in payload or "jd_body" in payload:
        return [payload], meta
    raise ValueError(
        "No jobs/items/records/batch array found. "
        "Expected unified batch JSON or a Kit jobs-seed shape."
    )


def load_seed(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {
            "meta": {
                "version": "1.0.0",
                "source": "user-byo",
                "note": "用户自备 JD。Kit 不提供真实职位库。",
            },
            "jobs": [],
        }
    data = _load_json(path)
    if not isinstance(data, dict):
        raise ValueError(f"Seed must be an object: {path}")
    if "jobs" not in data or not isinstance(data["jobs"], list):
        data["jobs"] = []
    return data


def merge_jobs(
    seed: dict[str, Any],
    incoming: list[dict[str, Any]],
    *,
    update: bool,
) -> tuple[int, int, int]:
    """Returns (added, skipped, updated)."""
    jobs: list[dict[str, Any]] = list(seed.get("jobs") or [])
    index: dict[str, int] = {}
    for i, j in enumerate(jobs):
        if isinstance(j, dict):
            index[_dedupe_key(j)] = i

    added = skipped = updated = 0
    for job in incoming:
        key = _dedupe_key(job)
        if key in index:
            if update:
                # preserve applyStatus / notes / scores if present on old
                old = jobs[index[key]]
                for keep in (
                    "applyStatus",
                    "appliedAt",
                    "notes",
                    "match",
                    "recommend",
                    "category",
                    "track",
                    "humanOverride",
                ):
                    if keep in old and keep not in job:
                        job[keep] = old[keep]
                jobs[index[key]] = job
                updated += 1
            else:
                skipped += 1
            continue
        index[key] = len(jobs)
        jobs.append(job)
        added += 1

    seed["jobs"] = jobs
    meta = dict(seed.get("meta") or {})
    meta["version"] = meta.get("version") or "1.0.0"
    meta["lastImportAt"] = _now_iso()
    meta["jobCount"] = len(jobs)
    seed["meta"] = meta
    return added, skipped, updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Import unified JD batch into jobs-seed (dedupe platform+sourceUrl)."
    )
    parser.add_argument(
        "--input",
        "-i",
        type=Path,
        required=True,
        help="Batch JSON path (Channel A mid or Kit jobs array)",
    )
    parser.add_argument(
        "--seed",
        "-s",
        type=Path,
        default=DEFAULT_SEED,
        help=f"Target jobs-seed.json (default: {DEFAULT_SEED})",
    )
    parser.add_argument(
        "--batch-id",
        type=str,
        default=None,
        help="Optional sourceBatch tag written on imported jobs",
    )
    parser.add_argument(
        "--platform",
        type=str,
        default=None,
        help="Default platform when a record omits platform",
    )
    parser.add_argument(
        "--update",
        action="store_true",
        help="Update existing jobs matched by dedupe key (keep applyStatus/notes/scores)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print summary without writing seed",
    )
    args = parser.parse_args(argv)

    inp = args.input.resolve()
    if not inp.is_file():
        print(f"ERROR: input not found: {inp}", file=sys.stderr)
        return 1

    payload = _load_json(inp)
    raw_items, batch_meta = extract_items(payload)
    batch_id = args.batch_id or batch_meta.get("batchId") or batch_meta.get("batch_id")
    default_platform = args.platform or batch_meta.get("platform")

    normalized = [
        normalize_record(x, batch_id=batch_id, default_platform=default_platform)
        for x in raw_items
    ]
    if not normalized:
        print("ERROR: no job records in input", file=sys.stderr)
        return 1

    seed_path = args.seed.resolve()
    seed = load_seed(seed_path)
    added, skipped, updated = merge_jobs(seed, normalized, update=args.update)

    print(f"input:   {inp} ({len(normalized)} records)")
    print(f"seed:    {seed_path}")
    print(f"added:   {added}")
    print(f"skipped: {skipped} (dedupe platform+sourceUrl)")
    print(f"updated: {updated}")
    print(f"total:   {len(seed.get('jobs') or [])}")

    if args.dry_run:
        print("dry-run: no write")
        return 0

    _write_json(seed_path, seed)
    print(f"wrote:   {seed_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
