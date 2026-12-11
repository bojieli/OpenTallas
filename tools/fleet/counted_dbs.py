#!/usr/bin/env python3
"""counted_dbs: hub builder of the counted-database list the delete guard reads (FLEET 12-11, COORD).
usage: counted_dbs.py [--tally lanes/STAGE1-TALLY.tsv] [--out counted_dbs.txt] [--enable | --disable]
Writes '# built <epoch> enabled <0|1>' then one line per counted unit: <odb_sha256>\t<unit>\t<die>.  A counted unit is a STAGE1-TALLY row with stage1 == yes and
a 64-hex odb_sha256.  The guard (ot_delete_guard.counted_db_refusal) refuses a tree that holds such a database until the sha is in exported_records.txt."""
import argparse, csv, os, re, sys, time


def counted_rows(tally):
    rows = [r for r in csv.reader(open(tally, newline=""), delimiter="\t") if r and not r[0].startswith("#")]
    h = rows[0]
    i, s, u, d = h.index("odb_sha256"), h.index("stage1"), h.index("unit"), h.index("die")
    out = {}
    for r in rows[1:]:
        if len(r) > max(i, s, u, d) and r[s] == "yes" and re.fullmatch(r"[0-9a-f]{64}", r[i]):
            out.setdefault(r[i], (r[u], r[d]))
    return out


def build(tally, out, enabled, now=None):
    rows = counted_rows(tally)
    if not rows:
        raise SystemExit("counted_dbs: no counted rows in %s: refusing to write an empty list" % tally)
    now = int(time.time() if now is None else now)
    tmp = out + ".tmp%d" % os.getpid()
    with open(tmp, "w") as f:
        f.write("# built %d enabled %d\n" % (now, 1 if enabled else 0))
        for sha, (u, d) in sorted(rows.items()):
            f.write("%s\t%s\t%s\n" % (sha, u, d))
    os.replace(tmp, out)
    return len(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tally", default=os.path.expanduser("~/coord/lanes/STAGE1-TALLY.tsv"))
    ap.add_argument("--out", default=os.path.expanduser("~/.local/state/ot-delete-guard/counted_dbs.txt"))
    ap.add_argument("--enable", action="store_true")
    a = ap.parse_args()
    print("counted_dbs: %d counted databases, enabled=%d -> %s" % (build(a.tally, a.out, a.enable), 1 if a.enable else 0, a.out))
