#!/usr/bin/env python3
"""S81 SVC-low macro instance names as synthesized (S81-LOOSE 12-03; MPL-0020 on all 8 svc_lo types).

dsdv_idx_fit_mem.sv selects its SRAM with an `if / else if` chain.  Yosys (kit synthesis) scopes every else-if level as
an unnamed block genblk<N>, so a macro of branch k >= 2 is `<h>.genblk2[.genblk1...].g_<WxB>.u_mem`; the plan carries
the IEEE name without those scopes and macro_place.tcl fails MPL-0020.  The first branch (g_256x256) has no extra scope.
Measured on the newest 1_synth_odb.v of each of the 8 types (178/178 macros resolve after this rename, 7 per type).

Only partition_types.svc_lo*.contents[].inst changes: no master, site, outline, pin, clock or cycle.  Guarded on the
content (not on a plan sha): every svc_lo type must hold exactly the 7 old names with the expected masters.

  python3 -I delta_svc_lo_mpl_1203.py PLAN_IN PLAN_OUT RECEIPT
"""
import json
import re
import sys
from pathlib import Path

G = "genblk1."
RULES = (  # (instance suffix, master, scopes Yosys inserts before g_<WxB>, count per type)
    (".g_768x256.u_mem", "ot_sram_1r1w_768x256_m2_r0c0", "genblk2.", 4),
    ("u_iq.g_1024x35.u_mem", "ot_sram_1r1w_1024x35_m4_r0c0", "genblk2." + G, 1),
    ("u_sq.g_1024x39.u_mem", "ot_sram_1r1w_1024x39_m4_r0c0", "genblk2." + G * 2, 1),
    ("u_mq.g_128x23.u_mem", "ot_sram_1r1w_128x23_m1_r0c0", "genblk2." + G * 3, 1),
)
TYPES = 8


def apply(plan):
    """rename in place -> [{type, old, new, master}]; AssertionError when the plan does not hold exactly the old names"""
    changes = []
    types = sorted(t for t in plan["partition_types"] if t.startswith("svc_lo_"))
    assert len(types) == TYPES, ("svc_lo types", types)
    for name in types:
        contents = plan["partition_types"][name]["contents"]
        for suffix, master, scopes, count in RULES:
            rows = [r for r in contents if r.get("inst", "").endswith(suffix)]
            assert len(rows) == count and all(r.get("module") == master for r in rows), (name, suffix, len(rows))
            for row in rows:
                old = row["inst"]
                new = re.sub(r"\.(g_\d+x\d+\.u_mem)$", lambda m: "." + scopes + m.group(1), old)
                assert new != old and not any(r.get("inst") == new for r in contents), (name, old)
                row["inst"] = new
                changes.append(dict(type=name, old=old, new=new, master=master))
    return changes


def main():
    source, output, receipt = map(Path, sys.argv[1:4])
    plan = json.loads(source.read_bytes())
    changes = apply(plan)
    output.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    drops = [f"partition_types.{c['type']}.contents[inst={c['old']}]" for c in changes]
    receipt.write_text(json.dumps(dict(changes=changes, intended_drops=drops, cycle_delta=0, coordinates_changed=0,
                                       master_changed=0), indent=2) + "\n")
    print("SVC_LO_MPL renamed", len(changes))


if __name__ == "__main__":
    main()
