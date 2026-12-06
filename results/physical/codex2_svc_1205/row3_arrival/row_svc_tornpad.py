#!/usr/bin/env python3
"""row_svc_tornpad.py (S10-SVC 12-03, row S10-SVC-TORNPAD-1203; row_gate script row: IN_PLAN OUT_PLAN REPORT).

Exactly three edits: pad +2 declared cycles on three svc lanes (the other part of each torn word crosses the hi cut seam, 2 cycles in series).
Field: lanes[id].fixed_cycles (+2, no stations: bind realises it as the receiver lane pad u_lpad_*) with latency.lanes[id] fixed / natural /
cycles +2.  Refuses (rc 2) if a lane is missing or its current values differ.  Idempotent.
"""
import hashlib
import json
import sys
from pathlib import Path

ROW_ID = "S10-SVC-TORNPAD-1203"
PADS = {"rsv__svc_0__svc_1": 6, "attn__svc_14__svc_15": 5, "hbm__svc_9__svc_8": 3}
ADD = 2


def main():
    inp, out, report = sys.argv[1:4]
    data = Path(inp).read_bytes()
    raw = json.loads(data)
    lanes = {}
    for ln in raw["lanes"]:
        if ln["id"] in PADS:
            assert ln["id"] not in lanes
            lanes[ln["id"]] = ln
    table = raw["latency"]["lanes"]
    edits, refused = {}, []
    for lid, base in PADS.items():
        ln, row = lanes.get(lid), table.get(lid)
        if ln is None or row is None:
            refused.append("%s: lane or latency row missing" % lid)
            continue
        cur = (int(ln.get("fixed_cycles", 0)), row.get("fixed"), row.get("natural"), row.get("cycles"), row.get("pad"))
        if cur == (ADD, ADD, base + ADD, base + ADD, 0):
            edits[lid] = {"already": True, "cycles": base + ADD}
        elif cur != (0, 0, base, base, 0):
            refused.append("%s: (lane fixed_cycles, fixed, natural, cycles, pad) = %s, expected (0, 0, %d, %d, 0)" % (lid, cur, base, base))
        else:
            ln["fixed_cycles"] = ADD
            row["fixed"], row["natural"], row["cycles"] = ADD, base + ADD, base + ADD
            edits[lid] = {"cycles_before": base, "cycles": base + ADD}
    rep = {"row": ROW_ID, "edits": edits, "refused": refused, "input_plan_sha256": hashlib.sha256(data).hexdigest()}
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    if refused:
        print("REFUSE", refused)
        sys.exit(2)
    Path(out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    print(ROW_ID, edits)


if __name__ == "__main__":
    main()
