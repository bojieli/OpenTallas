#!/usr/bin/env python3
"""owner_list.py -- the live owners are the OWNERS line of ~/coord/OWNER-RULES-1206.md (OWNER 12-07: about eight owners).
Status tables take their owner from it, so a dead lane is never named (REVIEW-R15 3.9).

    owner_list.py live-lanes [--coord ~/coord] --out lanes/LIVE-LANES.tsv      (columns as before)
owner_of(die, unit) is the table rule used by stage1_tally (die short names S81 / HEAD / QC / KV / HBM)."""
import argparse
import re
import sys
import time
from pathlib import Path

PAIR = re.compile(r"(?:\b\d|owner)\s+([A-Z][A-Z0-9-]+)(?:\s*\([^)]*\))?\s+(a[0-9a-f]{16})\b")
DIES = {"S81-COLUMNS": "S81", "S81-BLOCKS": "S81", "KV": "KV", "QC": "QC", "HEAD-BLOCK": "HEAD", "DIE-ASSEMBLY": "ALL",
        "STACK-TOOLS": "ALL", "FLEET": "ALL", "AUTO-CLOSE2": "ALL"}


def parse(text):
    """-> [(owner, agent id)] of the LAST OWNERS line"""
    lines = [ln for ln in text.splitlines() if ln.startswith("OWNERS (")]
    return PAIR.findall(lines[-1]) if lines else []


# FIX-LEDGER F40 12-08: the lane that holds each family now (die, unit prefix, lane); first match wins.  The lane names of the 12-07
# owner list (S81-COLUMNS, S81-BLOCKS, KV, QC, AUTO-CLOSE2) have no live lane.
FAMILY = (("S81", ("ot_s81_spine", "ot_s81_bftile"), "AUTO-CLOSE"), ("S81", ("col_h", "ot_s81_bfwing"), "COL-CREDIT"),
          ("S81", ("serdes",), "S81-SERDES"), ("S81", ("dsdv_",), "S81-DSDV"), ("S81", ("ot_s81sl_leaf", "ot_s81sl_kv_leaf"), "S81-WIDEN-BIND"),
          ("S81", ("",), "S81-SVC"), ("HEAD", ("",), "HEAD-FIX"), ("KV", ("kv3_pc",), "KV-PC"), ("KV", ("kv3_pv",), "KV-PV"),
          ("KV", ("kv3_hg_", "kv3_hg#"), "KV-AREA"), ("KV", ("",), "KV-DISPATCH"),
          ("QC", ("qfd_dv_s8_crh_rp1",), "QC-STAGE"),   # R26 12-08: MIF=1 rebuild of the core
          ("QC", ("qfd_qc_su_lane", "sle_su_l", "slw_su_l"), "QC-STAGE"),                       # R32 12-09: ATTEND owned 27 units; rebuild lanes split out
          ("QC", ("sle_sc", "slw_sc", "sle_stm", "slw_stm", "sle_fe", "sle_fw", "slw_fe", "slw_fw"), "QC-PLACE"),
          ("QC", ("coll_", "cbf_q01_s2", "cbx_q10"), "SIGN-QC-HEAD"), ("QC", ("sle_st", "slw_st"), "QC-STAGE"),
          ("QC", ("sle_su_c", "sle_hc", "slw_hc", "cb"), "QC-PLACE"), ("QC", ("",), "ATTEND"), ("HBM", ("",), "PARKED-HBM"))


def owner_of(die, unit):
    if die == "KV" and unit == "kv3_hg":
        return "KV-AREA"
    for d, prefixes, lane in FAMILY:
        if d == die and unit.startswith(prefixes):
            return lane
    return "FLEET"


def live_lanes(owners, stamp):
    rows = ["lane\tdie\tclasses\tagent\tlast_post\tstatus\tintegrator\tevidence"]
    for name, agent in owners:
        rows.append("\t".join([name, DIES.get(name, "ALL"), "owner list (OWNER-RULES-1206.md)", agent, stamp, "live", "COORD", "OWNER-RULES-1206.md"]))
    return "\n".join(rows) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["live-lanes"])
    ap.add_argument("--coord", default=str(Path.home() / "coord"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    owners = parse((Path(a.coord) / "OWNER-RULES-1206.md").read_text())
    if len(owners) < 5:
        print("owner_list: OWNERS line unreadable, nothing written", file=sys.stderr)
        return 1
    Path(a.out).write_text(live_lanes(owners, time.strftime("%Y-%m-%d %H:%M")))
    print("owner_list: %d owners" % len(owners))
    return 0


if __name__ == "__main__":
    sys.exit(main())
