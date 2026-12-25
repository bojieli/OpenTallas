#!/usr/bin/env python3
"""QC-REBUILD row C-COLLCORE-PFRET v1 (coll_core, base plan_regen da186eba837d / event tree qc_r002t_1205 + RTL of this PR).

Three parts, one plan edit, positions untouched (no seat is moved or invented; the placer seats the new registers):
  1. RTL defines (rtl/rom/ot_coll_tp8_static.sv of this PR):  OT_TP8S_PFPIPE = +1 CYCLE on the package-fold return, reduce only
     (producer g_pf[*].u_fs {sum, v_out, e_out}, consumer pf_q / pe_q, all lanes of the 512-bit word, v and e together); the
     zero-cycle timing copies of QC-TIMING-COLL v4 that close the other ends of the census (SRAM read -> hi_q/lo_q: RDQREG;
     cross-fold red_in: RED2PRE; write-data select: WDSEL/WDMUX; output select: ODSEL; REDREP / PEREP / PFNAN).  INLOCK is
     dropped as in row C-COLLCORE-TIMING v4 (every u_coll input is driven by an internal rising-edge flop of the wrapper).
  2. clock.tap_reset_split_repair (+ wire length): the reset-relay copies u_rrl_20/q..._rtap_clk_tN share ONE D net that
     tap_reset_split.tcl leaves unbuffered after the placement repair (42 loads, 401 fF, 591 ps wire; 39 ends, worst -475 ps in
     the SIGN-QC-QFD coll_core measurement).  Buffers only: no register, no cycle, LEC unchanged (tap_reset_split.tcl REPAIR).
  3. nothing else.
usage: rows_qc_collcore_pfret.py IN.json OUT.json [--wire-um 250]"""
import json
import sys
from pathlib import Path

NEW = ["OT_TP8S_ODSEL", "OT_TP8S_WDSEL", "OT_TP8S_WDMUX", "OT_TP8S_RDQREG", "OT_TP8S_REDREP", "OT_TP8S_PEREP", "OT_TP8S_PFNAN",
       "OT_TP8S_RED2PRE", "OT_TP8S_PFPIPE"]
NEED = {"OT_TP8S_SRDREG", "OT_TP8S_ODPRE", "OT_TP8S_RDPIPE", "OT_TP8S_XRPIPE", "OT_TP8S_XEPRE", "OT_TP8S_RRWD", "OT_TP8S_SWDREG"}


def apply(plan, wire_um=250):
    t = plan["partition_types"]["coll_core"]
    vd = t["verilog_defines"]
    if set(NEW) & set(vd):
        raise ValueError("row already applied or conflicting defines: %s" % sorted(set(NEW) & set(vd)))
    if not NEED <= set(vd) or "OT_TP8S_INLOCK" not in vd:
        raise ValueError("base defines are not the record's: %s" % vd)
    vd.remove("OT_TP8S_INLOCK")
    vd.extend(NEW)
    ck = t["clock"]
    if ck.get("tap_reset_split") is not True:
        raise ValueError("clock.tap_reset_split is not on: the repair has nothing to repair")
    ck["tap_reset_split_repair"] = True
    ck["tap_reset_split_repair_wire_um"] = wire_um
    return plan


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    wire = float(argv[argv.index("--wire-um") + 1]) if "--wire-um" in argv else 250
    plan = apply(json.loads(Path(argv[1]).read_text()), wire)
    Path(argv[2]).write_text(json.dumps(plan, indent=1) + "\n")
    print("C-COLLCORE-PFRET applied:", argv[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
