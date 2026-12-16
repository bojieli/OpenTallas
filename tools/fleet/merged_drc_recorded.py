#!/usr/bin/env python3
"""merged_drc_recorded: hub builder of the "this ODB's merged-DRC result is durably recorded" list that ot_mdrc_retire.py reads on every
build host (OPS-LANE 12-15: MERGED-DRC/out/drc per-job scratch retirement, beside the existing counted_dbs.py / exported_records.txt
pattern counted_db_refusal already uses for the same reason).

usage: merged_drc_recorded.py [--tsv lanes/MERGED-DRC.tsv] [--out merged_drc_recorded.txt]
Writes '# built <epoch>' then one odb_sha256 per line for every row of lanes/MERGED-DRC.tsv (merged_drc_gate.VERDICTS, column 1: see its
docstring for the full schema).  Every row counts whatever its verdict (PASS, FAIL, UNVERIFIABLE, ERROR) -- the point of this list is only
that the row has already been durably written to the hub's ledger, not what it decided; ot_mdrc_retire.py treats a missing, unreadable or
stale (default: older than 48 h) list as "nothing recorded" and keeps every candidate it would have gated (fail closed, never guessed)."""
import argparse, os, re, sys, time

ODB_RX = re.compile(r"[0-9a-f]{64}")


def recorded_shas(tsv_path):
    out = set()
    with open(tsv_path) as f:
        for line in f:
            if line.startswith("#"):
                continue
            sha = line.rstrip("\n").split("\t", 1)[0]
            if ODB_RX.fullmatch(sha):
                out.add(sha)
    return out


def build(tsv_path, out_path, now=None):
    shas = recorded_shas(tsv_path)
    if not shas:
        raise SystemExit("merged_drc_recorded: no odb_sha256 rows in %s: refusing to write an empty list" % tsv_path)
    now = int(time.time() if now is None else now)
    tmp = out_path + ".tmp%d" % os.getpid()
    with open(tmp, "w") as f:
        f.write("# built %d\n" % now)
        for sha in sorted(shas):
            f.write("%s\n" % sha)
    os.replace(tmp, out_path)
    return len(shas)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tsv", default=os.path.expanduser("~/coord/lanes/MERGED-DRC.tsv"))
    ap.add_argument("--out", default=os.path.expanduser("~/.local/state/ot-delete-guard/merged_drc_recorded.txt"))
    a = ap.parse_args(argv)
    n = build(a.tsv, a.out)
    print("merged_drc_recorded: %d odb sha(s) recorded" % n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
