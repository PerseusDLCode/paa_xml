"""Check artifact_ids.csv, the register of Perseus artifact ids (standard library only).

Fails if an id is malformed, duplicated, changed or removed:

- every id has the form Perseus:artifact:YYYY.NN.NNNN and occurs once, as does
  every old aa_ number;
- the first 5,859 rows still name the records of original/*Artifact.xml, in file
  order (the rule that gave each record its number);
- with --base REF, every row of the register at that git ref is still there,
  unchanged. New rows are allowed.

    python3 tools/check_artifact_ids.py --base origin/main
"""

from __future__ import annotations

import argparse
import csv
import html
import io
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTER = "artifact_ids.csv"
FIELDS = ["id", "type", "name", "old_id"]
ID = re.compile(r"Perseus:artifact:\d{4}\.\d{2}\.\d{4,}")
ENTITY = re.compile(r"&(?!(?:amp|lt|gt|quot|apos);)([A-Za-z][\w.-]*;)")


def read(text: str) -> list[dict[str, str]]:
    rows = list(csv.DictReader(io.StringIO(text)))
    if not rows or list(rows[0]) != FIELDS:
        sys.exit(f"{REGISTER}: expected the columns {', '.join(FIELDS)}")
    return rows


def source_records() -> list[tuple[str, str]]:
    """(type, name) of every record, in the order that numbered them."""
    records = []
    for path in sorted((ROOT / "original").glob("*Artifact.xml")):
        # Named entities are defined in an external DTD: pass them through as text.
        raw = ENTITY.sub(r"&amp;\1", path.read_text(encoding="utf-8"))
        for rec in ET.fromstring(raw.encode("utf-8")):
            name = html.unescape(rec.findtext("name") or "")
            records.append((rec.findtext("type") or "", " ".join(name.split())))
    return records


def problems(rows: list[dict[str, str]], source: list[tuple[str, str]],
             base: list[dict[str, str]]) -> list[str]:
    found = [f"malformed id: {r['id']!r}" for r in rows if not ID.fullmatch(r["id"])]
    for field in ("id", "old_id"):
        counts = Counter(r[field] for r in rows if r[field])
        found += [f"duplicate {field}: {v} ({n} times)" for v, n in counts.items() if n > 1]
    by_old = {r["old_id"]: r for r in rows if r["old_id"]}
    for n, (kind, name) in enumerate(source, start=1):
        want = {"id": f"Perseus:artifact:2026.01.{n:04d}", "type": kind, "name": name,
                "old_id": f"aa_{n}"}
        if by_old.get(f"aa_{n}") != want:
            found.append(f"aa_{n}: register has {by_old.get(f'aa_{n}')}, source gives {want}")
    by_id = {r["id"]: r for r in rows}
    found += [f"changed or removed since base: {r['id']}" for r in base if by_id.get(r["id"]) != r]
    return found


def base_rows(ref: str) -> list[dict[str, str]]:
    subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
                   cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    listed = subprocess.run(["git", "ls-tree", "--name-only", ref, REGISTER], cwd=ROOT,
                            check=True, capture_output=True, text=True).stdout
    if not listed.strip():
        print(f"{ref} has no {REGISTER} yet: nothing to compare")
        return []
    return read(subprocess.run(["git", "show", f"{ref}:{REGISTER}"], cwd=ROOT, check=True,
                               capture_output=True, encoding="utf-8").stdout)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--base", help="git ref whose rows must all still be present")
    args = parser.parse_args()
    rows = read((ROOT / REGISTER).read_text(encoding="utf-8"))
    found = problems(rows, source_records(), base_rows(args.base) if args.base else [])
    for p in found[:50]:
        print(p, file=sys.stderr)
    print(f"{len(rows)} ids, {len(found)} problems")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
