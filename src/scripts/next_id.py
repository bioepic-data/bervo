#!/usr/bin/env python3
"""Allocate the next free BERVO ID in a block, skipping retired IDs (issue #103).

Usage:
    python3 src/scripts/next_id.py [0|8|9] [--fill] [--template PATH] [--retired PATH]

By default, returns one past the highest ID in the block across both
``src/ontology/bervo-src.csv`` and ``src/ontology/bervo-retired-ids.tsv``.
With ``--fill``, returns the lowest unused, non-retired ID in the block.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_TEMPLATE = REPO_ROOT / "src" / "ontology" / "bervo-src.csv"
DEFAULT_RETIRED = REPO_ROOT / "src" / "ontology" / "bervo-retired-ids.tsv"

VALID_BLOCKS = (0, 8, 9)
NUMERIC_ID = re.compile(r"^BERVO:(\d{7})$")


def load_retired_ids(path: Path, *, must_exist: bool = False) -> dict[str, str]:
    """Return ``{curie: reason}`` from a retired-IDs TSV, or ``{}`` if absent."""
    if not path.exists():
        if must_exist:
            raise FileNotFoundError(f"retired-IDs file does not exist: {path}")
        return {}
    retired: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(
            (line for line in handle if line.strip() and not line.lstrip().startswith("#")),
            delimiter="\t",
        )
        if reader.fieldnames != ["id", "date", "reason"]:
            raise ValueError(
                f"{path} must start with an 'id\\tdate\\treason' header, got {reader.fieldnames!r}"
            )
        for row in reader:
            term_id = (row.get("id") or "").strip()
            if term_id:
                retired[term_id] = (row.get("reason") or "").strip()
    return retired


def next_id(
    block: int,
    *,
    template: Path = DEFAULT_TEMPLATE,
    retired_path: Path | None = None,
    fill: bool = False,
) -> str:
    """Compute the next free BERVO CURIE in ``block`` (0, 8, or 9)."""
    if block not in VALID_BLOCKS:
        raise ValueError("block must be 0 (variables), 8 (concepts), or 9 (groupings)")

    explicit_retired = retired_path is not None
    if retired_path is None:
        retired_path = template.parent / DEFAULT_RETIRED.name

    with template.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle))[2:]

    taken: set[int] = set()
    for row in rows:
        if not row:
            continue
        match = NUMERIC_ID.fullmatch(row[0].strip())
        if match and int(match.group(1)) // 1_000_000 == block:
            taken.add(int(match.group(1)))

    for term_id in load_retired_ids(retired_path, must_exist=explicit_retired):
        match = NUMERIC_ID.fullmatch(term_id)
        if match and int(match.group(1)) // 1_000_000 == block:
            taken.add(int(match.group(1)))

    start = block * 1_000_000
    limit = (block + 1) * 1_000_000

    if fill:
        for candidate in range(start, limit):
            if candidate not in taken:
                return f"BERVO:{candidate:07d}"
        raise RuntimeError(f"no free IDs left in block {block}xxxxxx")

    candidate = (max(taken) + 1) if taken else start
    if candidate >= limit:
        raise RuntimeError(f"block {block}xxxxxx is exhausted")
    return f"BERVO:{candidate:07d}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("block", nargs="?", type=int, default=0,
                        help="ID block: 0 = variables, 8 = concepts, 9 = grouping classes")
    parser.add_argument("--fill", action="store_true",
                        help="return the lowest unused, non-retired ID in the block instead of max + 1")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE,
                        help="path to bervo-src.csv")
    parser.add_argument("--retired", type=Path, default=None,
                        help="path to bervo-retired-ids.tsv (default: sibling of template)")
    args = parser.parse_args(argv)

    try:
        print(next_id(args.block, template=args.template, retired_path=args.retired, fill=args.fill))
    except (ValueError, RuntimeError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
