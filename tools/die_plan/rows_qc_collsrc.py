#!/usr/bin/env python3
"""ROWS_QC-COLLSRC (C-COLLSRC-INDEX-DRIFT, QC-R3-SCCLK 11-29): reattach landing-collector sources whose rst_n_t<i> keys still
name nodes of the as-built sidecar tree after the plan collector_tree was re-solved on more taps.
QC 77f2: slw_sc_v3 published tree on 116 taps, 11 sources keyed on the sidecar's ~71-tap tree, 409-1318 um (ref_site REACH 11);
the same class gave R6V4 slw_sc_v1 cl63e5a7a2 rst_n_t84 = added clk_t84 (1474 um, TT setup -246 ps, pinreg equal to its sibling).

Rule = collector_reattach.py with BASE sidecar:SIDECAR: only types with a source over 405 um on their own plan tree and all in
reach on the sidecar tree; each such source moves to the nearest same-depth relay of the plan tree within 405 um
(0 collector cycles).  Every other byte of the plan is unchanged.  The bind takes in-reach plan nodes over out-of-reach
sidecar nodes (landing_collector.plan_keyed_sources), so no sidecar copy is needed.

usage: python3 -I rows_qc_collsrc.py PLAN_IN PLAN_OUT REPORT
env:   OT_COLLSRC_SIDECAR = the as-built clock_landing_table (default: the QC 77f2 tree's n46r4 sidecar beside PLAN_IN)
"""
import json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import collector_reattach as CR  # noqa: E402

SIDECAR_REL = "physical/die_plan/qwen_compute/qc_start_1106/runtime/zz_sidecar_n46r4_final_preview.json"


def sidecar_for(plan_in):
    env = os.environ.get("OT_COLLSRC_SIDECAR")
    if env:
        return env
    for p in Path(plan_in).resolve().parents:
        if (p / SIDECAR_REL).is_file():
            return str(p / SIDECAR_REL)
    raise SystemExit(f"rows_qc_collsrc: no {SIDECAR_REL} above {plan_in}; set OT_COLLSRC_SIDECAR")


def main(argv):
    if len(argv) != 3:
        raise SystemExit(__doc__)
    src, out, rep = argv
    rc = CR.main([f"sidecar:{sidecar_for(src)}", src, out, rep])
    if rc == 0 and not json.loads(Path(rep).read_text()).get("sidecar_base", {}).get("used"):
        print("ROWS_QC_COLLSRC no drifted type (plan unchanged)")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
