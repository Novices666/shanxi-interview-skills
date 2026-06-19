#!/usr/bin/env python3
"""Validate hotspot/material records stored as JSON or JSON Lines."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


REQUIRED = {
    "title", "background", "event_date", "publication_date", "issuer", "url",
    "accessed", "shanxi_connection", "angles", "question_types", "cases",
    "normative_wording", "freshness", "evidence_label",
}
LIST_FIELDS = {"angles", "question_types", "cases", "normative_wording"}
FRESHNESS = {"当前有效", "需复核", "历史背景"}
LABELS = {"已核验事实", "经验归纳", "趋势判断"}


def load_records(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8-sig").strip()
    if not raw:
        return []
    try:
        parsed = json.loads(raw)
        return parsed if isinstance(parsed, list) else [parsed]
    except json.JSONDecodeError:
        return [json.loads(line) for line in raw.splitlines() if line.strip()]


def validate(record: dict, index: int) -> list[str]:
    errors = []
    missing = sorted(REQUIRED - record.keys())
    if missing:
        errors.append(f"record {index}: missing {', '.join(missing)}")
    for field in LIST_FIELDS:
        if field in record and not isinstance(record[field], list):
            errors.append(f"record {index}: {field} must be a list")
    if record.get("freshness") not in FRESHNESS:
        errors.append(f"record {index}: invalid freshness")
    if record.get("evidence_label") not in LABELS:
        errors.append(f"record {index}: invalid evidence_label")
    url = urlparse(str(record.get("url", "")))
    if url.scheme not in {"http", "https"} or not url.netloc:
        errors.append(f"record {index}: invalid url")
    for field in ("publication_date", "accessed"):
        try:
            date.fromisoformat(str(record.get(field, "")))
        except ValueError:
            errors.append(f"record {index}: {field} must be YYYY-MM-DD")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    records = load_records(args.path)
    errors = [error for i, record in enumerate(records, 1) for error in validate(record, i)]
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print(f"OK: {len(records)} record(s) validated")


if __name__ == "__main__":
    main()
