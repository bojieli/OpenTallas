#!/usr/bin/env python3
"""hold_shorts.py ODB_SHA_PREFIX... : take databases with a real short off stage 1 and signed off (COORD 12-08).  Adds a nonzero row to
lanes/SHORT-SCAN.tsv (stage 1) and a geometry HOLD row by record and database to lanes/COUNT-DO-NOT-COUNT.tsv (signed off).
Records are held, never deleted; a replacement database has another hash and counts again when it passes."""
import csv, sys, time
from pathlib import Path

LANES = Path.home() / "coord/lanes"
TAG = "KNOWN-DEFECT[C-ROUTE-DRC-REAL]: PIN-SHORT"


def main(prefixes):
    rows = [l.split("\t") for l in (LANES / "STAGE1-TALLY.tsv").read_text().split("\n") if l and not l.startswith("#")]
    head, rows = rows[0], [dict(zip(rows[0], r)) for r in rows[1:]]
    scan = (LANES / "SHORT-SCAN.tsv").read_text()
    dnc = (LANES / "COUNT-DO-NOT-COUNT.tsv").read_text()
    day = time.strftime("%Y-%m-%d")
    for p in prefixes:
        hit = [r for r in rows if r.get("odb_sha256", "").startswith(p)]
        old = [l for l in dnc.split("\n") if TAG in l and ("ODB " + p) in l]
        if old:
            print("already held", p)
            continue
        if not hit:
            print("NOT IN TALLY", p)
            continue
        sha = hit[0]["odb_sha256"]
        recs = sorted({r["record"] for r in hit if r.get("record")})
        units = ", ".join("%s/%s" % (r["die"], r["unit"]) for r in hit)
        scan += "%s\t1\tpin-short:COORD %s real M7 pin-to-pin short (%s)\n" % (sha, day, units)
        dnc += "db:%s/\tHOLD\t%s: %s: %s ODB %s real M7 pin-to-pin short; held until a replacement database passes; COORD %s\t%s\n" % (
            sha[:12], TAG, units, " ".join("record " + r for r in recs), sha, day, day)
        print("held", sha[:12], units, "records", len(recs))
    (LANES / "SHORT-SCAN.tsv").write_text(scan)
    (LANES / "COUNT-DO-NOT-COUNT.tsv").write_text(dnc)


if __name__ == "__main__":
    main(sys.argv[1:])
