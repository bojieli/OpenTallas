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
COLUMN = re.compile(r"^(col_h\d|ot_s81_spine|ot_s81_bftile|ot_s81_bfwing)")


def parse(text):
    """-> [(owner, agent id)] of the LAST OWNERS line"""
    lines = [ln for ln in text.splitlines() if ln.startswith("OWNERS (")]
    return PAIR.findall(lines[-1]) if lines else []


def owner_of(die, unit):
    if die == "S81":                                   # OWNER 12-07 17:00 / 17:05 split
        if unit.startswith(("ot_s81_spine", "ot_s81_bftile")):
            return "AUTO-CLOSE2"
        if COLUMN.match(unit):
            return "S81-COLUMNS"
        for pat, lane in (("serdes", "S81-SERDES"), ("dsdv_", "S81-DSDV"), ("ot_s81sl_leaf", "S81-BLOCKS"), ("ot_s81sl_kv_leaf", "S81-BLOCKS")):
            if unit.startswith(pat):
                return lane
        return "S81-SVC"
    if die == "KV" and unit.startswith("kv3_pc"):
        return "KV-PC"
    return {"HEAD": "HEAD-BLOCK", "QC": "QC", "KV": "KV", "HBM": "PARKED-HBM"}.get(die, "FLEET")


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
