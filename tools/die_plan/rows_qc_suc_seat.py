#!/usr/bin/env python3
"""rows_qc_suc_seat.py (QC-SEAT 12-04; class QC-SU_C-SEAT on sle_su_c, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac) -- row_gate SCRIPT row.

  rows_qc_suc_seat.py IN_PLAN OUT_PLAN REPORT [--data rows_qc_suc_seat.json]

Measured (r002o attempt_2 3_place): the SU_C leaf contents' reset (u_u_suvm_u_vm8q_u_rs{a,b,c,bt,l1,h1} and u_u_red) all hang on the
centre tap rst_n_t0 (u_rrl_122 / u_rrl_48), 600-950 um from the VM macros: 19-22 buffer stages, setup -450 / -521 ps.  The data file is the
output of tools/die_plan/reset_leg_plan.py (RESET-RELAY-GEN-1530, reach 300 um) on the placed geometry of those kits, one entry per type:
  reset.inst_taps        the instance reset port moves to the equal-depth tap nearest its placed sinks (0 cycles, 0 flops)
  reset_pin_relay        form N: relay stages in front of the u_u_red.u_core hard-core reset pin (+2 reset-release cycles, reset is held >= 64 clocks)
  relay_sites            FIRM seats of those two stage flops
slw_su_c__cl92142dac has no placed kit: its entry was derived from the cl19bb38ef geometry (same outline, same cores, same tap indices).
Idempotent; refuses a type whose reset.inst_taps / reset_pin_relay already differ from the data.  Nothing else changes (a script row, not a replace op).
"""
import argparse
import json
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
for a in ("inp", "out", "report"):
    ap.add_argument(a)
ap.add_argument("--data", default=str(Path(__file__).with_suffix(".json")))
A = ap.parse_args()
raw = json.loads(Path(A.inp).read_bytes())
data = json.loads(Path(A.data).read_bytes())
rep = {}
for T, d in sorted(data.items()):
    t = raw["partition_types"].get(T)
    if t is None:
        sys.exit(f"REFUSED {T}: not in the plan")
    r = t.setdefault("reset", {})
    for key, cur, new in (("inst_taps", r.get("inst_taps"), d["inst_taps"]), ("reset_pin_relay", t.get("reset_pin_relay"), d["reset_pin_relay"])):
        if cur not in (None, [], new):
            sys.exit(f"REFUSED {T}: {key} already set differently")
    r["inst_taps"] = d["inst_taps"]
    t["reset_pin_relay"] = d["reset_pin_relay"]
    rs = t.setdefault("relay_sites", {})
    added = 0
    for k, v in d["relay_sites"].items():
        if k in rs and rs[k] != v:
            sys.exit(f"REFUSED {T}: relay_sites {k} already seated elsewhere")
        added += k not in rs
        rs[k] = v
    t["relay_sites"] = dict(sorted(rs.items()))
    rep[T] = dict(inst_taps=len(d["inst_taps"]), reset_pin_relay=len(d["reset_pin_relay"]), relay_sites_added=added)
Path(A.out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
Path(A.report).write_text(json.dumps(rep, indent=1) + "\n")
print(json.dumps(rep))
