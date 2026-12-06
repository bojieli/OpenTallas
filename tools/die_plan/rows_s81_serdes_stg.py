#!/usr/bin/env python3
"""rows_s81_serdes_stg.py PLAN_IN PLAN_OUT [REPORT] [TYPE...] [OT_EXTRA_DEFINE...]   (SERDES-ECO-STG 12-06, row C-S81-SERDES-STG)

The staged KP4 decoder form of the S81 serdes types, as plan rows (no kit hand edit):

  1. verilog_defines += OT_S81_KP4_DLY_RQ      read register at u_dly.u_dmem/rd_out; the macro is read one address earlier,
                                               0 added cycles (ot_s81_kp4_ddly RQ).  Cuts u_dmem/rd_out -> u_lpl_5_w data
                                               (serdes__t13 routed + SPEF: TT setup -136.15 ps, 151 endpoints).
                        OT_S81_KP4_CHN_OREG    register rank on the u_chn hard-core outputs (cw, apply, o_unc, o_ne, fs), +1 pma_rck
                                               on the chn -> out seam; u_dly waits one more word (DDX 1), so q_* is the same stream
                                               one recovered-clock cycle later.  Cuts u_chn/cw_q -> u_lpl_6_w and u_chn/apply ->
                                               u_lpl_7_w (serdes__t1__clfe1f0815 GRT estimate: -161.9 / -64.5 ps, 70 endpoints).
                        OT_S81_LPL_LOCALVLD    per-chunk landing valid words on landings 0 / 5 / 6, 0 cycles.
                        OT_S81_KP4_DLY_WLOCK   negedge lockup on u_dly.w_d (tools/s81_link/s81_dly_wlock.py), 0 cycles, no
                                               multicycle.  Cuts u_lpl_0_r.o -> u_dmem/wd_in (t13 routed + SPEF: FF hold -156.67 ps,
                                               278 endpoints).
     The first three are the form of the signed serdes__t1__clb45db5be arm4 kit (record 7e07b901ab74; main 0d04b99128).
  2. mcp += one row per synthesized decoder landing (10 of 11): ring u_lpl_<n>_w -> read u_lpl_<n>_r, c 2, hold 3: the contract lines of the
     landed-parent record results/arch/serdes_native_1019/ot_s81_kp4_dec_native_flat_lp_record.json (D 4, E = K = 2:
     "set_multicycle_path -setup 2 / -hold 3"), which no serdes kit SDC carried (ring -> read was timed single-cycle:
     949 of the 1446 failing internal FF hold pairs of the routed t13).  No cell and no cycle change.
     Landing 9 (o_ne -> q_nerr, unread in ot_pdie_serdes) is swept by synthesis in every serdes netlist read (t13 routed 6_final.v,
     t1__clb45db5be arm4 6_final.v: 0 cells): no row, a get_cells without a match is an SDC error.

Declared: +1 pma_rck RX decoder latency per serdes leg (CHN_OREG; 0.833 ns on a 209 ns KP4 leg of tools/uarch_model.py
HBM_SWITCH_LATENCY kp4_leg_ns; the consumer is the valid-qualified rate-match FIFO behind an asynchronous pad-clock crossing).
EQUIVALENCE_PENDING: structural changes = one 559-flop rank (u_chn_oreg), one 544-flop rank (u_dly.g_rq.rq_d), one 544-flop
negedge rank (x_q__l_dly__lk), landings 0 / 5 / 6 on the chunk masters.  Exactness: rtl/dsrom_sys/s81_link/run_s81_kp4_lp_breg.sh.
Extra defines (arguments starting OT_, only from EXTRA_OK) are added to the named types as well: OT_S81_KP4_ENC_CHS = one register
rank on the encoder chunk window in front of the 16 partials (ch_q -> ch_s -> pw), +1 ck TX encoder latency (arms D / E).
Types already carrying a define or a row of the same name are left as they are (idempotent).
COORD 12-06: the landing multicycle rows (item 2, SDC only, no cell, no cycle) go to EVERY serdes type of the landed decoder form
(serdes__*, 11 in plan 33aebeb712); the defines (item 1) only to TYPES / the types named on the command line."""
import json
import sys

ROW = "C-S81-SERDES-STG"
TYPES = ["serdes__t13", "serdes__t1__clfe1f0815"]
DEFINES = ["OT_S81_KP4_CHN_OREG", "OT_S81_KP4_DLY_RQ", "OT_S81_LPL_LOCALVLD", "OT_S81_KP4_DLY_WLOCK"]
EXTRA_OK = {"OT_S81_KP4_ENC_CHS": ["OT_S81_KP4_ENC_PW16"]}                    # extra define -> defines it needs
NEEDS = ["OT_KP4_DEC_HARD", "OT_S81_LPL_CHUNK", "OT_S81_DCHN_KLOCK"]     # the landed decoder form the options were benched on
DEC = "u_bound.u_core.u_dec"
LANDINGS, E, D = (0, 1, 2, 3, 4, 5, 6, 7, 8, 10), 2, 4


def mcp_rows():
    return [{"name": "kp4_lpl%d" % n, "c": E, "hold": D - 1, "from": ["%s.u_lpl_%d_w.*" % (DEC, n)],
             "to": ["%s.u_lpl_%d_r.*" % (DEC, n)],
             "note": "landing %d ring -> read, LANDING-CONTRACT L5 (D %d, E %d)" % (n, D, E)} for n in LANDINGS]


def landed_serdes_types(plan):
    return sorted(tn for tn, t in plan["partition_types"].items() if tn.startswith("serdes__")
                  and isinstance(t.get("verilog_defines"), list) and not [d for d in NEEDS if d not in t["verilog_defines"]])


def apply(plan, types=TYPES, mcp_all=True, extra=()):
    rep = {}
    for d in extra:
        if d not in EXTRA_OK:
            raise SystemExit("%s: not a known extra define" % d)
    for tn in list(types) + ([t for t in landed_serdes_types(plan) if t not in types] if mcp_all else []):
        t = plan["partition_types"].get(tn)
        if t is None:
            raise SystemExit("%s: no such type" % tn)
        v = t.get("verilog_defines")
        if not isinstance(v, list) or [d for d in NEEDS if d not in v]:
            raise SystemExit("%s: not the landed KP4 decoder form (needs %s)" % (tn, " ".join(NEEDS)))
        if (t.get("module") or "") != "" and "serdes" not in tn:
            raise SystemExit("%s: not a serdes type" % tn)
        added = [d for d in list(DEFINES) + list(extra) if d not in v] if tn in types else []
        if tn in types and [n for d in extra for n in EXTRA_OK[d] if n not in v]:
            raise SystemExit("%s: an extra define needs %s" % (tn, [EXTRA_OK[d] for d in extra]))
        v.extend(added)
        rows = t.setdefault("mcp", [])
        have = {r["name"]: r for r in rows}
        new = []
        for r in mcp_rows():
            if r["name"] in have:
                if have[r["name"]] != r:
                    raise SystemExit("%s: the plan already holds a different mcp row %s" % (tn, r["name"]))
                continue
            rows.append(r)
            new.append(r["name"])
        rep[tn] = {"defines_added": added, "mcp_added": new}
    return plan, rep


def main():
    src, dst = sys.argv[1:3]
    rest = sys.argv[3:]
    types = [a for a in rest if a.startswith("serdes__")] or TYPES
    extra = [a for a in rest if a.startswith("OT_")]
    report = [a for a in rest if not a.startswith(("serdes__", "OT_"))]
    plan, rep = apply(json.load(open(src)), types, extra=extra)
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1)
        f.write("\n")
    out = dict(row=ROW, types=rep, delta_cycles={"pma_rck_rx": 1, **({"ck_tx_enc": 1} if "OT_S81_KP4_ENC_CHS" in extra else {})},
               equivalence="EQUIVALENCE_PENDING",
               structural=["u_dec.u_chn_oreg +559 FF declared, 554 synthesized (+1 pma_rck)", "u_dec.u_dly.g_rq.rq_d +544 FF (0)",
                           "u_dec.x_q__l_dly__lk +544 negedge FF (0)", "landings 0/5/6 chunk masters (0)",
                           "10 landing multicycle rows (SDC only)"])
    if report:
        with open(report[0], "w") as f:
            json.dump(out, f, indent=1)
            f.write("\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
