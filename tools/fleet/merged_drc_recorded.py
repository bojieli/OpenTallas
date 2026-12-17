#!/usr/bin/env python3
"""merged_drc_recorded: hub builder of the "this ODB's merged-DRC result is durably recorded" list that ot_mdrc_retire.py reads on every
build host (OPS-LANE 12-15: MERGED-DRC/out/drc per-job scratch retirement, beside the existing counted_dbs.py / exported_records.txt
pattern counted_db_refusal already uses for the same reason).

usage: merged_drc_recorded.py [--tsv lanes/MERGED-DRC.tsv] [--out merged_drc_recorded.txt]
Writes '# built <epoch>' then one odb_sha256 per line for every odb that has a DECIDED row (verdict PASS or FAIL, column 6) in
lanes/MERGED-DRC.tsv (column 1 = odb sha256).  UNVERIFIABLE and ERROR rows do NOT release scratch (review of #15, decided explicitly):
they mean the check did not reach a verdict, so the klayout scratch + merged.gds of that job is exactly what a post-mortem or a
re-run needs (the 12-16 DISK-EPYC10 lesson).  A sha with an UNVERIFIABLE row AND a later PASS/FAIL row IS released (it was decided).
A row with fewer than 6 columns or an unknown verdict is not counted (fail closed).  ot_mdrc_retire.py treats a missing, unreadable or
stale (default: older than 48 h) list as "nothing recorded" and keeps every candidate it would have gated (fail closed, never guessed)."""
import argparse, os, re, sys, time

ODB_RX = re.compile(r"[0-9a-f]{64}")
RELEASING_VERDICTS = ("PASS", "FAIL")      # a decided verdict; UNVERIFIABLE / ERROR keep their scratch


def recorded_shas(tsv_path):
    out = set()
    with open(tsv_path) as f:
        for line in f:
            if line.startswith("#"):
                continue
            cols = line.rstrip("\n").split("\t")
            if len(cols) >= 6 and ODB_RX.fullmatch(cols[0]) and cols[5] in RELEASING_VERDICTS:
                out.add(cols[0])
    return out


def build(tsv_path, out_path, now=None):
    shas = recorded_shas(tsv_path)
    if not shas:
        raise SystemExit("merged_drc_recorded: no PASS/FAIL odb_sha256 rows in %s: refusing to write an empty list" % tsv_path)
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
