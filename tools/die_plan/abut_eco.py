#!/usr/bin/env python3
"""ABUT-ECO (S81-COL-SEAMPAD 2026-12-03): repair an EXISTING global-routed column database whose abutted hard-core nets were
split by hold pads / repair buffers (S81 col_h9_r2 / col_h10_r2 u_view: unroutable end-of-line markers at the core seam).
Generates one OpenROAD script from the kit's own hold_gate.tcl timing context (two scenes TT/FF, same overlays):
  report: read the DB, heal the abutted nets in memory, print seam / core-pin timing and the core clock chains; writes nothing.
  apply : the native closed-GRT hold build (pregrt_ff_hold.tcl_text rc_basis=global_routing) with, inside its incremental
          global-route scene: heal, optional clock ECO (ABUT_ECO_TCL: tcl run on the healed DB), then the stock hold repair
          (abutted nets dont_touch).  Fail-safe of that build kept: TT setup gate, internal FF hold >= 0, else nothing written.
No constraint is changed.  Env at run time = that of the kit's pregrt_ff_hold step, plus ABUT_ECO_TCL (optional)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pregrt_ff_hold as P  # noqa: E402

ANCHOR = "  global_route -start_incremental\n  set pg_grt_active 1\n"
HEAL = """  set ab_h [ot_abut_heal]
  if {[lindex $ab_h 2]} { error "OT_ABUT_ECO [lindex $ab_h 2] abutted loads cannot be reconnected" }
  ot_abut_dont_touch eco
  if {[info exists ::env(ABUT_ECO_TCL)] && $::env(ABUT_ECO_TCL) ne ""} { source $::env(ABUT_ECO_TCL) }
"""


def apply_text(hold_gate_text):
    text = P.tcl_text(hold_gate_text, -1, rc_basis="global_routing")
    if text.count(ANCHOR) != 1:
        raise ValueError("abut_eco: incremental-route anchor not unique")
    return text.replace(ANCHOR, ANCHOR + HEAL, 1)


def report_text(hold_gate_text, report_procs):
    text = P.tcl_text(hold_gate_text, -1, rc_basis="global_routing")
    cut = text.index("# R-CLOCK HOLD BUILD: repair + legalize on the context above")
    head = text[:cut]
    abut = (HERE / "abut_nets.tcl").read_text()
    body = """
if {[file exists /work/hold_sdc_guard.tcl]} { source /work/hold_sdc_guard.tcl }
estimate_parasitics -placement
foreach v {e13e e13w} { foreach c {u_c u_ha u_hb} { rp_clk_chain u_bound.u_u_$v.u_view.$c } }
rp_all before
ot_abut_heal
estimate_parasitics -placement
rp_all healed
if {[info exists ::env(ABUT_ECO_TCL)] && $::env(ABUT_ECO_TCL) ne ""} {
  source $::env(ABUT_ECO_TCL)
  estimate_parasitics -placement
  rp_all clkeco
}
exit 0
"""
    return head + abut + report_procs + body


def main(argv):
    mode, kit, out = argv[:3]
    hg = (Path(kit) / "hold_gate.tcl").read_text()
    if mode == "apply":
        Path(out).write_text(apply_text(hg))
    elif mode == "report":
        Path(out).write_text(report_text(hg, Path(argv[3]).read_text()))
    else:
        raise SystemExit("abut_eco.py report|apply KIT OUT [report_procs.tcl]")


if __name__ == "__main__":
    main(sys.argv[1:])
