#!/usr/bin/env python3
"""Initialize a private Career Transition Kit workspace (local only).

Creates user-owned skeleton files under ./workspace (or --out PATH).
Does not read or copy any personal job library from sibling projects.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "workspace"

PROFILE_TEMPLATE = ROOT / "templates" / "profile.template.json"
RUBRIC_TEMPLATE = ROOT / "templates" / "rubric.template.yaml"

JOBS_SEED = {
    "meta": {
        "version": "1.0.0",
        "note": "用户自备 JD。请粘贴或导入你自己的职位；Kit 不提供真实职位库。",
        "source": "user-byo",
    },
    "jobs": [],
}

USER_OVERRIDES = {
    "meta": {
        "version": "1.0.0",
        "note": "可选：人工覆盖 category / track / 评分备注。默认留空。",
    },
    "overrides": {},
}


def _ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def _write_json(path: Path, data: object, *, force: bool) -> str:
    if path.exists() and not force:
        return f"skip (exists): {path}"
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return f"wrote: {path}"


def _copy_file(src: Path, dst: Path, *, force: bool) -> str:
    if not src.is_file():
        return f"missing template: {src}"
    if dst.exists() and not force:
        return f"skip (exists): {dst}"
    shutil.copy2(src, dst)
    return f"copied: {src.name} → {dst}"


def _ensure_gitkeep(dir_path: Path) -> str:
    _ensure_dir(dir_path)
    keep = dir_path / ".gitkeep"
    if keep.exists():
        return f"skip (exists): {keep}"
    keep.write_text("", encoding="utf-8")
    return f"wrote: {keep}"


def init_workspace(out: Path, *, force: bool) -> list[str]:
    _ensure_dir(out)
    lines: list[str] = []

    profile_dst = out / "profile.json"
    if PROFILE_TEMPLATE.is_file():
        lines.append(_copy_file(PROFILE_TEMPLATE, profile_dst, force=force))
    else:
        lines.append(
            "提示: 未找到 templates/profile.template.json — "
            "请先打开 wizard/profile-wizard.html 导出 profile.json"
        )
        if not profile_dst.exists() or force:
            lines.append(
                _write_json(
                    profile_dst,
                    {
                        "meta": {
                            "version": "1.0.0",
                            "note": "占位：请用画像向导填写后覆盖本文件",
                        }
                    },
                    force=True,
                )
            )
        else:
            lines.append(f"skip (exists): {profile_dst}")

    lines.append(_write_json(out / "jobs-seed.json", JOBS_SEED, force=force))
    lines.append(_write_json(out / "user-overrides.json", USER_OVERRIDES, force=force))
    lines.append(_copy_file(RUBRIC_TEMPLATE, out / "rubric.yaml", force=force))
    lines.append(_ensure_gitkeep(out / "reviews"))
    lines.append(_ensure_gitkeep(out / "interview"))
    return lines


def _print_next_steps(out: Path) -> None:
    rel = out.as_posix()
    print()
    print("下一步：")
    print(f"  1. 打开画像向导  wizard/profile-wizard.html")
    print(f"     导出/覆盖 → {rel}/profile.json")
    print(f"  2. 校验画像")
    print(f"     python scripts/validate_profile.py --profile {rel}/profile.json")
    print(f"  3. 用虚构样例试跑评估（推荐先跑通）")
    print(
        "     python scripts/run_eval.py"
        " --profile docs/examples/sample-profile.json"
        " --jobs docs/examples/sample-jobs.json"
    )
    print(f"  4. 自备 JD 写入 {rel}/jobs-seed.json 后，再对真实职位评估")
    print("  5. BYO-LLM 流程见 modes/ 与 docs/examples/byo-llm-walkthrough.md")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Create a private Career Transition Kit workspace skeleton."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help=f"Output directory (default: {DEFAULT_OUT})",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing skeleton files",
    )
    args = parser.parse_args(argv)
    out = args.out.resolve()

    print(f"Career Transition Kit · init workspace → {out}")
    for line in init_workspace(out, force=args.force):
        print(f"  {line}")

    missing = [p for p in (PROFILE_TEMPLATE, RUBRIC_TEMPLATE) if not p.is_file()]
    if missing:
        print("警告: 部分模板缺失，骨架可能不完整：", file=sys.stderr)
        for p in missing:
            print(f"  - {p}", file=sys.stderr)

    _print_next_steps(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
