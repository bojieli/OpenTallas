#!/usr/bin/env python3
"""S81-SVC tile-core row (12-01): the svc_hi attention-engine types build the H8 RT2 head-core tile with one CTLA sender
shared by the cores; OT_S81C_TILE_CORE (ot_hdc_v41x_attn_tile_s.sv, PAIR 3) gives each core its own sender and reset
register on its west face.  0 cycles: tools proof rtl/dsrom_sys/s81_dv/svc_rs/test/svc_srx_lockstep.py --tile-core
(main 62b851e28eb): DUT event log byte-identical to the build without it; --tile-mut FAILs.
Census (S81-SVC 12-01): att eng hc load_stage -> hcore is one of the two largest failing families (87,930 endpoints).

Pure plan edit: adds the two defines to partition_types.*.verilog_defines of the svc_hi types that carry the attention
engine (OT_SVC_H8_REUSE_RT2 and early hcore clock taps).  Refuses a type that already carries a tile-input form.

usage: rows_svc_tilecore.py IN OUT REPORT"""
import json
import re
import sys
from pathlib import Path

ADD = ["OT_S81C_TILE_PAIR", "OT_S81C_TILE_CORE"]
OTHER = {"OT_S81C_TILE_STAGE", "OT_S81C_TILE_REACH"}


def apply(plan):
    done = []
    for tn, t in sorted(plan["partition_types"].items()):
        if not re.match(r"svc_hi_dsdv_svc_", tn):
            continue
        d = t.get("verilog_defines") or []
        ck = t.get("clock") or {}
        core = [x for k in ("taps", "added_taps") for x in ck.get(k) or [] if x.get("kind") == "core" and ".u_hc." in x.get("name", "")]
        if "OT_SVC_H8_REUSE_RT2" not in d or not core:
            continue
        if OTHER & set(d):
            raise SystemExit(f"{tn}: already carries {sorted(OTHER & set(d))}")
        new = [x for x in ADD if x not in d]
        if new:
            t["verilog_defines"] = d + new
            done.append(dict(type=tn, added=new, hcore_taps=len(core)))
    if not done:
        raise SystemExit("no svc_hi attention type to change")
    return dict(changed=done, added_cycles=0)


if __name__ == "__main__":
    src, dst, report = sys.argv[1:4]
    plan = json.loads(Path(src).read_text())
    rep = apply(plan)
    Path(dst).write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
