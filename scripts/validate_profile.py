#!/usr/bin/env python3
"""Validate profile.json against templates/profile.schema.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "templates" / "profile.schema.json"


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def validate(profile: dict, schema: dict) -> list[str]:
    try:
        import jsonschema
    except ImportError:
        return _basic_validate(profile)

    validator = jsonschema.Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(profile), key=lambda e: list(e.path))
    return [f"{'.'.join(str(p) for p in err.path) or '$'}: {err.message}" for err in errors]


def _basic_validate(profile: dict) -> list[str]:
    """Fallback when jsonschema is not installed."""
    required = [
        "meta",
        "background",
        "evidence",
        "strengths",
        "gaps",
        "constraints",
        "experienceTranslation",
    ]
    errors: list[str] = []
    for key in required:
        if key not in profile:
            errors.append(f"$: missing required field '{key}'")
    if errors:
        return errors
    if not profile.get("strengths"):
        errors.append("strengths: must have at least one item")
    if not profile.get("gaps"):
        errors.append("gaps: must have at least one item")
    if not profile.get("evidence"):
        errors.append("evidence: must have at least one slot")
    tracks = profile.get("meta", {}).get("targetTracks", {})
    if "primary" not in tracks:
        errors.append("meta.targetTracks: missing primary")
    sal_min = profile.get("constraints", {}).get("salaryTargetMinK")
    sal_pref = profile.get("constraints", {}).get("salaryPreferredMinK")
    if sal_pref is not None and sal_min is not None and sal_pref < sal_min:
        errors.append("constraints: salaryPreferredMinK must be >= salaryTargetMinK")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate career transition profile JSON")
    parser.add_argument(
        "profile",
        nargs="?",
        type=Path,
        default=ROOT / "docs" / "examples" / "sample-profile.json",
        help="Path to profile.json",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=DEFAULT_SCHEMA,
        help="Path to profile.schema.json",
    )
    args = parser.parse_args()

    profile = load_json(args.profile)
    schema = load_json(args.schema)
    errors = validate(profile, schema)

    if errors:
        print(f"FAIL: {args.profile}")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {args.profile}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
