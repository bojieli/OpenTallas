#!/usr/bin/env python3
"""route_sweep: list sign-off records whose database was edited after route and whose DRC was not re-measured (SIGNOFF-INTEG A).

  route_sweep.py [--all] [--index INDEX.tsv] [DIR | signoff.json ...]

A record is listed when checks.drc carries route_rule.WARN; without --all only records whose verdict is SIGNED.  DIR is walked for
signoff.json files; --index reads the meta column (record path) of a signed export INDEX.  TSV on stdout, totals on stderr.
READ ONLY: it changes no record and no count.  To re-measure one, sign its kit again with a larger OT_ROUTE_BIND_BUDGET_S and
enough memory (binding.need_gb of the record)."""
import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_rule as RULE  # noqa: E402

COLUMNS = ("record", "name", "verdict", "odb_sha256", "drc_verdict", "drc_count", "generated", "reason")


def records(paths, indexes):
    for p in map(Path, paths):
        if p.is_file():
            yield p
        for d, dirs, files in os.walk(p):
            dirs[:] = [x for x in dirs if x not in ("run", "__pycache__")]
            if "signoff.json" in files:
                yield Path(d) / "signoff.json"
    for i in indexes:
        lines = Path(i).read_text(errors="replace").splitlines()
        column = lines[0].split("\t").index("meta")
        for x in lines[1:]:
            f = x.split("\t")
            if len(f) > column and f[column].endswith(".json"):
                yield Path(f[column])


def row(path, rec, everything):
    c = (rec.get("checks") or {}).get("drc") or {}
    if c.get("warn") != RULE.WARN or not (everything or rec.get("verdict") == "SIGNED"):
        return None
    return (str(path), rec.get("name"), rec.get("verdict"), c.get("odb_sha256"), c.get("verdict"), c.get("count"), rec.get("generated"),
            " ".join(str(c.get("reason")).split())[:300])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--index", action="append", default=[])
    ap.add_argument("--all", action="store_true", help="also records that are not SIGNED")
    a = ap.parse_args(argv)
    read = listed = bad = 0
    print("\t".join(COLUMNS))
    for p in records(a.paths, a.index):
        try:
            r = row(p, json.loads(p.read_text()), a.all)
            read += 1
        except (OSError, ValueError, AttributeError, TypeError):
            bad += 1
            continue
        if r:
            listed += 1
            print("\t".join(str(x) for x in r))
    print("route_sweep: %d records read, %d listed, %d unreadable" % (read, listed, bad), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
