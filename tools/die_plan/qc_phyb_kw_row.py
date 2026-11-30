#!/usr/bin/env python3
"""QC-R3-PHYSB-F 11-30 row PHYB-KW (RC-QC-36 follow-up): make the hard-wrapper type phy_serdes_b buildable.  Applies on top
of row PHYB-WINDOW (qc_phyb_window_row.py).  Edits partition_types.phy_serdes_b and its budgets.dpl_legalizer_types entry:
(1) wrapper naming (the 11-25 PHY-PHYSINST rows): the plan type module equalled the hard macro's, so gen phys left the plan
    wrapper empty, DESIGN_NAME was the blackbox and preflight stopped PLAN-SRC-MACRO.  module += "_kw"; the content names
    the placed macro (physical_inst u_bound.u_core, physical_master = its module).
(2) N strip (DPL-0033): the resizer put ~11,000 repair buffers over the macro, where DPL cannot bring them back (legalised
    with a wide window: TT -613 ps after CTS).  macro_port_chain seats each port <-> macro-pin net's buffer chain along
    the strip (tools/die_plan/macro_port_chain.tcl); macro_rows_halo_um [2, 0.27] gives the strip 14 rows instead of 7;
    the diamond legaliser (budgets.dpl_legalizer_types) places them.
(3) arst_n: reset.tap_um up to the macro pin row height (macro rst_n is on the N edge; place -74 ps from y 2039.04).
No outline, bus, latency or neighbour change.
usage: qc_phyb_kw_row.py IN OUT REPORT"""
import argparse
import hashlib
import json

TYPE = "phy_serdes_b"
LEAF = "u_bound.u_core"
ROWS_HALO = [2, 0.27]
CHAIN = {"cell": "BUFx6f_ASAP7_75t_L", "port_cell": "BUFx16f_ASAP7_75t_L", "pitch_um": 110}
TAP_Y = round(268 * 8.64, 3)      # 2315.52


def apply(q):
    t = q["partition_types"][TYPE]
    mod = t["module"]
    cont = t["contents"]
    assert len(cont) == 1 and cont[0]["module"] == mod, "phy_serdes_b: expected one content = the type module"
    c = cont[0]
    assert "physical_inst" not in c and "physical_master" not in c and "macro_port_chain" not in t
    t["module"] = mod + "_kw"
    c["physical_inst"], c["physical_master"] = LEAF, mod
    t["macro_port_chain"] = dict(CHAIN)
    t["macro_rows_halo_um"] = list(ROWS_HALO)
    on = q["budgets"].setdefault("dpl_legalizer_types", [])
    if TYPE not in on:
        on.append(TYPE)
    old = list(t["reset"]["tap_um"])
    assert abs(old[1] - 236 * 8.64) < 1e-6, ("apply PHYB-WINDOW first", old)
    t["reset"]["tap_um"] = [old[0], TAP_Y]
    assert max(b["window_um"][1] for b in t["buses"]) <= t["outline_um"][1] - 4.0
    return {"module": [mod, t["module"]], "physical": [LEAF, mod], "macro_port_chain": CHAIN,
            "macro_rows_halo_um": ROWS_HALO, "dpl_legalizer_types": on, "reset_tap": {"old": old, "new": t["reset"]["tap_um"]}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("rep")
    a = ap.parse_args()
    raw = open(a.src, "rb").read()
    q = json.loads(raw)
    rep = {"row": "PHYB-KW", "base_sha256": hashlib.sha256(raw).hexdigest()}
    rep.update(apply(q))
    json.dump(q, open(a.dst, "w"), indent=1, ensure_ascii=False)
    open(a.dst, "a").write("\n")
    json.dump(rep, open(a.rep, "w"), indent=1)
    print("PHYB-KW", rep["module"][1], rep["reset_tap"]["new"])


if __name__ == "__main__":
    main()
