#!/usr/bin/env python3
"""KV-HGV3 12-03: opt-in plan row for kv3_hg_v3 ep.g_ch[0].u_chain.valid_out -> zo / zo_d1 face flops (0 logic, 23
buffers, 1063 ps, -303 ps at 3_place; independent review BAD).  The flop feeds the zo face (N, x 58) and the zo_d1 face
(S, x 877), 2,330 um apart; GPL left it at (274, 600) with its buffer tree first running west to the err AND.

Usage (row_gate script row):  rows_kv_hgv3.py PLAN_IN PLAN_OUT REPORT

One FIRM seat for that existing flop (relay_sites) in the free channel between ex_0 and ex_1, equidistant (1,165 um) from
both faces.  0 cycles, no netlist, lane or latency change.  Opt-in by this row only (no row = byte-identical kits).
"""
import copy
import json
import sys
from pathlib import Path

TYPE = "kv3_hg_v3"
FLOP = "u_astk_u_strip_u_strip_g_ep_p_u_ep.g_ch[0].u_chain.valid_out"
SITE = [318.0, 606.0]


def apply(plan):
    plan = copy.deepcopy(plan)
    sites = plan["partition_types"][TYPE].setdefault("relay_sites", {})
    if FLOP in sites:
        raise ValueError(f"{FLOP} already seated at {sites[FLOP]}")
    clash = [k for k, v in sites.items() if abs(v[0] - SITE[0]) < 2.0 and abs(v[1] - SITE[1]) < 1.0]
    if clash:
        raise ValueError(f"site {SITE} taken by {clash}")
    sites[FLOP] = list(SITE)
    return plan, {"row": "KV-HGV3", "type": TYPE, "seat": {FLOP: SITE}, "cycles_added": 0}


def main(argv):
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    src, dst, report = argv
    base = json.loads(Path(src).read_text())
    plan, rep = apply(base)
    Path(dst).write_text(json.dumps(plan, indent=1) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
