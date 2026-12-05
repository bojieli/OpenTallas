#!/usr/bin/env python3
"""rows_qc_residue.py (QC-RESIDUE 12-05) -- row_gate SCRIPT row, positions / seat rows only.

  rows_qc_residue.py IN_PLAN OUT_PLAN REPORT

1. SU_C x3 (sle_su_c, slw_su_c__cl19bb38ef, slw_su_c__cl92142dac): drop the QC-SEAT t.reset_pin_relay rows on u_u_red.u_core and
   their two relay_sites seats.  No RTL consumes t.reset_pin_relay (reset_leg_plan.py form N: "the RTL stage is the consumer's"), so the
   seats name no instance and every SU_C kit of r002p failed GEN_LINT SEAT-MISS-UNKNOWN.  reset.inst_taps (the QC-SEAT fix) stays.
2. sle_su_l1__cl5ea486db: the shared x_su_c_i -> u_lane4+u_lane5 pin-face chain takes leg_order channel [447.12, 490.32]
   (QC-FIX/SULANE row_sul1_istation_channel; 0 cycles, same station count; its place+GRT probe: overflow 2708 -> 40).
Idempotent: a type already in the target form is left alone.
"""
import json
import sys
from pathlib import Path

SUC = ("sle_su_c", "slw_su_c__cl19bb38ef", "slw_su_c__cl92142dac")
SUL1, CHAN = "sle_su_l1__cl5ea486db", [447.12, 490.32]
PREFIX = "u_u_red.u_core.u_rst_pin_relay_"


def drop_phantom(plan, rep):
    for name in SUC:
        t = plan["partition_types"][name]
        rows = t.get("reset_pin_relay")
        seats = [k for k in t.get("relay_sites", {}) if k.startswith(PREFIX)]
        if rows is None and not seats:
            continue
        if [r["inst"] for r in rows or []] != ["u_u_red.u_core"]:
            raise SystemExit(f"REFUSED {name}: reset_pin_relay is not the QC-SEAT row: {rows}")
        del t["reset_pin_relay"]
        for k in seats:
            del t["relay_sites"][k]
        rep[name] = dict(reset_pin_relay_removed=1, relay_sites_removed=len(seats))
        # P-COMPOSE-DROP-FORM: a script row names its intended drops in the report (QC-PUB 12-05: gate r002r stopped on 9 undeclared drops)
        rep.setdefault("intended_drops", []).extend(
            [f"partition_types.{name}.reset_pin_relay", *(f"partition_types.{name}.relay_sites.{k}" for k in seats)])


def channel(plan, rep):
    es = [e for e in plan["partition_types"][SUL1]["internal_stations"]
          if e.get("conn") == "bus:x_su_c_i" and e.get("core") == ["u_lane4", "u_lane5"]]
    if len(es) == 1 and es[0].get("channel_um") == CHAN:
        return
    if len(es) != 1 or es[0].get("leg_order") or es[0]["leaf_um"] != [443.8, 328.159742] or len(es[0]["regs_um"]) != 4:
        raise SystemExit("REFUSED sul1: x_su_c_i lane4+5 chain not in the expected form")
    e = es[0]
    old = e["regs_um"]
    (lx, ly), (px, py) = e["leaf_um"], e["from_um"]
    col = (CHAN[0] + CHAN[1]) / 2.0
    pts = [(px, py), (col, py), (col, ly), (lx, ly)]
    length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))

    def at(d):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            seg = abs(ax - bx) + abs(ay - by)
            if d <= seg:
                f = 0.0 if seg == 0 else d / seg
                return [round(ax + f * (bx - ax), 3), round(ay + f * (by - ay), 3)]
            d -= seg
        return list(pts[-1])

    e["leg_order"], e["channel_um"] = "channel", list(CHAN)
    e["regs_um"] = [at(length * (k + 1) / 5.0) for k in range(4)]
    e["note"] = e.get("note", "") + f" | QC-RESIDUE 12-05 station strip: channel {CHAN}"
    rep[SUL1] = dict(regs_old=old, regs_new=e["regs_um"], cycles_added=0)


def apply(plan):
    rep = {}
    drop_phantom(plan, rep)
    channel(plan, rep)
    return rep


def main(argv):
    inp, out, report = argv
    plan = json.loads(Path(inp).read_bytes())
    rep = apply(plan)
    Path(out).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))


if __name__ == "__main__":
    main(sys.argv[1:])
