"""tests of wire_pipe.py (TOOL-WIREPIPE, FABLE-TOOLING T7): timing stage counts, sibling sets, lag legality, ops."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_ops as AO  # noqa: E402
import wire_pipe as W  # noqa: E402


def cal(**kw):
    return W.load_calib(None, kw)


def test_budget_and_reach_default():
    c = cal()
    assert W.budget_ps(c) == pytest.approx(833 - 60 - 72 - 20 - 30)
    assert W.reach_um(c) == pytest.approx(651 / (0.72 * 1.15))
    assert W.reach_um(c, ["M6", "M7"]) > W.reach_um(c, ["M4"])
    # a bus is as slow as its slowest declared layer
    assert W.k_ps_per_um(c, ["M6", "M4"]) == pytest.approx(0.72)
    # the flat 405-um gate implies a much slower wire than the calibrated one (the reason this tool exists)
    assert W.reach_um(c) > 405


def test_stage_count_formula_and_monotone():
    c = cal()
    r = W.reach_um(c)
    assert W.stages_needed(0.99 * r, c) == 0
    assert W.stages_needed(1.01 * r, c) == 1
    assert W.stages_needed(2.5 * r, c) == 2
    prev = 0
    for L in range(0, 6000, 50):
        n = W.stages_needed(L, c)
        assert n >= prev
        prev = n


def test_loop_cap_returns_logic_not_a_count():
    c = cal()
    B = W.budget_ps(c)
    assert W.stages_needed(1e6, c, src_ps=B - 1.0) == W.LOGIC


def test_family_anchor():
    assert W.family("kv3_pc_v2") == "kv3_pc_v2"
    assert W.family("kv3_hg_v1__r889141819") == "kv3_hg_v1"
    assert W.family("ot_s81sl_leaf__t12") == "ot_s81sl_leaf"
    assert W.family("sle_st_a_v1__cl989804f6__cl18eece69") == "sle_st_a_v1"


def test_split_longest_keeps_sites():
    pts = [[0, 0], [100, 0], [1000, 0]]
    out = W.split_longest(pts, 2)
    assert out[0] == [0, 0] and out[1] == [100, 0] and out[-1] == [1000, 0]
    assert len(out) == 5 and [550.0, 0.0] in out


def test_end_extras_and_logic_bound():
    c = cal()
    B = W.budget_ps(c)
    assert W.stages_needed(100, c, src_ps=B + 1) == W.LOGIC
    # an end extra eats the first leg: more stages than the bare wire needs
    L = 1.5 * W.reach_um(c)
    assert W.stages_needed(L, c, src_ps=0.6 * B) > W.stages_needed(L, c)


def test_mutation_budget_sign():
    """mutation guard: a smaller period must never need fewer stages"""
    L = 3000
    assert W.stages_needed(L, cal(period_ps=600)) > W.stages_needed(L, cal(period_ps=833))


def test_stage_sites_never_land_inside_a_hard_core():
    """QC cbf_q00 bc_i00: the core pin sits 0.1 um inside u_t00, so a horizontal-first walk put a station in the core."""
    core = {"inst": "u_t00", "origin_um": [100.0, 300.0], "outline_um": [500.0, 400.0]}
    boxes = [("u_t00", 100.0, 300.0, 600.0, 700.0)]
    pts = [[20.0, 10.0], [100.1, 500.0]]                       # to = core pin just inside the west edge
    assert not [p for p in W.split_longest(pts, 3, boxes)[1:-1] if W.in_core(p, boxes)]
    h, v = [20.0, 100.0], [100.1, 600.0]                        # source in the channel, pin on the core's west edge
    assert W.in_core(W.point_at([h, [v[0], h[1]], v], (v[0] - h[0] + v[1] - h[1]) / 2.0), boxes)   # the old walk
    got = W.hop_site(h, v, boxes)
    assert not W.in_core(got, boxes) and abs(W.chain_length([h, got]) - W.chain_length([h, v]) / 2.0) < 0.01
    for n in (1, 2, 3, 5):
        chain = W.split_longest([h, v], n, boxes)
        assert len(chain) == n + 2 and not [p for p in chain[1:-1] if W.in_core(p, boxes)], chain
    t = {"hard_cores": [core], "internal_stations": [{"conn": "bus:x", "from_um": h, "to_um": v, "regs_um": []}]}
    raw = {"partition_types": {"T": t}}
    legs = {("T", "ist", 0): {"emit": "ops", "need": 1, "index": 0}}
    ops = W.emit_ops(raw, legs, {("T", "ist", 0): 1})
    assert ops and not [p for p in ops[0]["value"] if W.in_core(p, boxes)]
    bad = {"partition_types": {"T": dict(t, internal_stations=[dict(t["internal_stations"][0], regs_um=[[300.0, 370.0]])])}}
    assert [x[0] for x in W.new_in_core(raw, bad)] == ["T"] and W.new_in_core(bad, bad) == []


def test_ft_reprice_counts_every_crossing_of_the_slot():
    """KV lane L663: one slot is crossed by six instances of its type; each added station is one cycle per crossing."""
    class P:
        parts = {f"v7_{i}": {"type": "hgi_v7"} for i in range(6)} | {"v8": {"type": "hgi_v8"}}

        def lane_crossings(self, lid):
            return [(f"v7_{i}", "ft4", None, None) for i in range(6)] + [("v8", "ft4", None, None), ("v8", "ft9", None, None)]
    import ft_seam_fix as SF
    assert SF.slot_crossings(P(), "L663", "hgi_v7", "ft4") == 6 and SF.slot_crossings(P(), "L663", "hgi_v8", "ft4") == 1
    row = {"stations": 33, "cycles": 53, "natural": 53, "pad": 0}
    W.reprice_lane(row, 1, 6)
    W.reprice_lane(row, 1, 1)
    W.reprice_lane(None, 1, 1)
    assert row == {"stations": 40, "cycles": 60, "natural": 60, "pad": 0}


def test_seed_sites_equal_arc():
    pts = [[0, 0], [300, 0], [300, 300]]
    s = W.seed_sites(pts, 2)
    assert s == [[200.0, 0.0], [300.0, 100.0]]


def test_siblings_take_the_max_and_logic_does_not_raise():
    legs = {"a": {"need": 2, "have": 0}, "b": {"need": 0, "have": 0}, "c": {"need": W.LOGIC, "have": 0},
            "d": {"need": 1, "have": 1}}
    delta, sset = W.solve_siblings(legs, [("a", "b"), ("c", "d")])
    assert delta == {"a": 2, "b": 2, "c": 0, "d": 0}
    assert sset["a"] == sset["b"] and sset["c"] == sset["d"]


def test_lagcheck_pure_retiming_is_legal():
    # A -> B -> C chain, +1 on A->B only: lags r(B)=r(C)=1, no conflict
    lanes = {"l1": {"src": "A", "dst": "B", "d": 1}, "l2": {"src": "B", "dst": "C", "d": 0}}
    e, w, lags = W.lag_check(lanes)
    assert not e and not w


def test_lagcheck_reconvergence_in_group_is_error():
    lanes = {"d": {"src": "A", "dst": "B", "d": 1}, "v": {"src": "A", "dst": "B", "d": 0}}
    e, w, _ = W.lag_check(lanes, groups=[("bus", "bus", ["d", "v"], 4)])
    assert any("LAG" in x for x in e)
    # outside a group it is a warning (compiler reprices), never silent
    e, w, _ = W.lag_check(lanes)
    assert not e and any("LAG" in x for x in w)


def test_lagcheck_loop_round_trip_and_frozen():
    lanes = {"req": {"src": "A", "dst": "B", "d": 1}, "rsp": {"src": "B", "dst": "A", "d": 0}}
    e, w, _ = W.lag_check(lanes)
    assert not e and any("feedback" in x for x in w)
    e, w, _ = W.lag_check(lanes, strict_loops=True)
    assert e
    # balanced loop deltas (+1 / -1) are a retiming: consistent lags
    e, w, _ = W.lag_check({"req": {"src": "A", "dst": "B", "d": 1}, "rsp": {"src": "B", "dst": "A", "d": -1}})
    assert not e and not w
    e, _, _ = W.lag_check({"x": {"src": "A", "dst": "B", "d": 1}}, frozen=["x"])
    assert any("FROZEN" in x for x in e)


def test_lagcheck_groups_must_stay_aligned():
    lanes = {"a": {"src": "A", "dst": "B", "d": 4}, "b": {"src": "C", "dst": "B", "d": 0}}
    e, _, _ = W.lag_check(lanes, groups=[("g", "landed", ["a", "b"], 4)])
    assert any("landing window" in x for x in e)
    e, w, _ = W.lag_check(lanes, groups=[("g", "bus", ["a", "b"], 4)])
    assert any("GROUP" in x for x in e)


def test_lagcheck_triangle_reconvergence_is_seen():
    """review BLOCKER 3: A->B +1 with A->C and C->B unchanged must not pass silently"""
    lanes = {"ab": {"src": "A", "dst": "B", "d": 1}, "ac": {"src": "A", "dst": "C", "d": 0},
             "cb": {"src": "C", "dst": "B", "d": 0}}
    e, w, _ = W.lag_check(lanes)
    assert any("reconvergent" in x for x in w)
    e, w, _ = W.lag_check(lanes, groups=[("g", "bus", ["ab", "cb"], 4)])
    assert e


def test_lagcheck_group_error_survives_a_return_lane():
    """review BLOCKER 4: data +1 / valid 0 of one bus group plus any B->A lane is still an ERROR"""
    lanes = {"d": {"src": "A", "dst": "B", "d": 1}, "v": {"src": "A", "dst": "B", "d": 0},
             "rsp": {"src": "B", "dst": "A", "d": 0}}
    e, w, _ = W.lag_check(lanes, groups=[("bus", "bus", ["d", "v"], 4)])
    assert e


def test_lagcheck_die_io_ends_are_distinct():
    # die in -> A (+1) and A -> die out (0): no loop through a shared die vertex
    lanes = {"i": {"src": "@in:i", "dst": "A", "d": 1}, "o": {"src": "A", "dst": "@out:o", "d": 0}}
    e, w, _ = W.lag_check(lanes, strict_loops=True)
    assert not e and not w


def test_lagcheck_unknown_frozen_is_reported():
    e, w, _ = W.lag_check({"x": {"src": "A", "dst": "B", "d": 0}}, frozen=["nope"])
    assert any("not a lane" in x for x in w)


def test_laguf_long_chains():
    u = W.LagUF()
    for i in range(50):
        assert u.relate(i, i + 1, 1) is None
    assert u.relate(0, 50, 50) is None
    assert u.relate(0, 50, 49) == 50


def plan_with(ist_len=2000.0, relay_path=1500.0, D=0):
    return {"partition_types": {"T": {
        "internal_stations": [
            {"from_um": [0, 0], "to_um": [ist_len, 0], "regs_um": [[ist_len / 2, 0]], "bits": 8,
             "launch": "core:u_a.x_d", "capture": "u_b.y", "conn": "core:u_a.x_d|core:u_b.y"},
            {"from_um": [0, 10], "to_um": [100, 10], "regs_um": [], "bits": 1,
             "launch": "core:u_a.x_v", "capture": "u_b.y", "conn": "core:u_a.x_v|core:u_b.y"}],
        "relay_depth": [{"inst": "u_b", "port": "y_d", "side": "sink", "path_um": relay_path, "D": D, "stages_existing": 0},
                        {"inst": "u_b", "port": "y_v", "side": "sink", "path_um": 100.0, "D": D, "stages_existing": 0}]}}}


def legs_of(raw, c):
    t = raw["partition_types"]["T"]
    legs = {}
    legs.update(W.ist_legs(t, "T", c))
    legs.update(W.relay_legs(t, "T", c))
    return legs


def test_bundles_move_together_and_ops_apply():
    c = cal()
    raw = plan_with(ist_len=3 * W.reach_um(c), relay_path=1.5 * W.reach_um(c))
    legs = legs_of(raw, c)
    delta, _ = W.solve_siblings(legs, W.sibling_pairs(raw, legs))
    # the data chain needs 2 internal stages (has 1): +1, and its valid sibling (short) moves with it
    assert delta[("T", "ist", 0)] == 1 and delta[("T", "ist", 1)] == 1
    # relay bundle y_d / y_v: one D, counted (relay_depth.py emits)
    assert delta[("T", "relay", 0)] == 1 and delta[("T", "relay", 1)] == 1
    ops = W.emit_ops(raw, legs, delta)
    assert ops and all(o["op"] == "replace" for o in ops)          # row_gate.py ops: replace only
    assert not any("/relay_depth/" in o["path"] for o in ops)
    new = copy.deepcopy(raw)
    ap, sk, st, stale = AO.apply(new, ops)
    assert st == 0 and ap == len(ops)
    t = new["partition_types"]["T"]
    assert len(t["internal_stations"][0]["regs_um"]) == 2 and "sites" not in t["internal_stations"][0]
    orig = raw["partition_types"]["T"]["internal_stations"][0]["regs_um"][0]
    assert [round(v, 4) for v in orig] in t["internal_stations"][0]["regs_um"] or orig in t["internal_stations"][0]["regs_um"]
    assert len(t["internal_stations"][1]["regs_um"]) == 1
    # ops are old-checked: re-applying on the new plan is idempotent, on a moved plan stale
    assert AO.apply(copy.deepcopy(new), ops)[2] == 0
    moved = copy.deepcopy(raw)
    moved["partition_types"]["T"]["internal_stations"][0]["regs_um"] = [[1, 1]]
    assert AO.apply(moved, ops)[2] >= 1


def test_exact_form_rows_are_count_only_and_block_their_set():
    c = cal()
    raw = plan_with(ist_len=3 * W.reach_um(c))
    raw["partition_types"]["T"]["internal_stations"][1]["bit_route"] = "per_bit"
    legs = legs_of(raw, c)
    delta, sset = W.solve_siblings(legs, W.sibling_pairs(raw, legs))
    blocked = {sset[k] for k, r in legs.items() if delta.get(k) and r.get("emit") != "ops"}
    for k, r in legs.items():
        if sset[k] in blocked and delta.get(k):
            r["emit_blocked"] = "x"
    assert [o for o in W.emit_ops(raw, legs, delta) if "/internal_stations/" in o["path"]] == []


def test_stage_key_filter():
    a = {"partition_types": {"T": {"ft_slots": [{"stations": 2}], "outline_um": [1, 1]}}}
    b = copy.deepcopy(a)
    b["partition_types"]["T"]["ft_slots"][0]["stations"] = 3
    assert all(any(rx.search(p) for rx in W.STAGE_KEYS) for p in W.json_diff(a, b))
    b["partition_types"]["T"]["outline_um"] = [2, 2]
    assert any(not any(rx.search(p) for rx in W.STAGE_KEYS) for p in W.json_diff(a, b))


def test_never_removes_stages():
    c = cal()
    raw = plan_with(ist_len=100.0, relay_path=50.0, D=3)
    legs = legs_of(raw, c)
    delta, _ = W.solve_siblings(legs, W.sibling_pairs(raw, legs))
    assert all(v == 0 for v in delta.values())
    assert W.emit_ops(raw, legs, delta) == []


def test_placed_report_raises_mapped_class(tmp_path):
    c = cal()
    raw = plan_with(ist_len=100.0, relay_path=50.0)
    rep = tmp_path / "sb.json"
    rep.write_text('{"groups": [{"group": "g", "kind": "ist:leafdn_i0", "need_stages": 1, "bits": 4},'
                   ' {"group": "h", "kind": "cst:zz", "need_stages": 0}]}')
    with pytest.raises(SystemExit):
        W.placed_needs([str(rep)])                  # a placed report without its type is refused
    pl = W.placed_needs([f"T={rep}"])
    assert len(pl) == 1 and pl[0]["need"] == 1 and pl[0]["type"] == "T"
    m = W.match_placed(raw, legs_of(raw, c), pl)
    assert m[0]["plan_keys"] == []           # no face bus leafdn_i0 chain in this plan: listed unmapped, not dropped
    # positive: a face-bus chain of that bus maps, and the prefix twin leafdn_i01 does not
    raw["partition_types"]["T"]["internal_stations"][0]["launch"] = "face bus leafdn_i0"
    raw["partition_types"]["T"]["internal_stations"][1]["launch"] = "face bus leafdn_i01"
    m = W.match_placed(raw, legs_of(raw, c), pl)
    assert m[0]["plan_keys"] == [["T", "ist", 0]]


# PILOT-TOOLPLACE r1 (FABLE 3.1 stock repair) on S81 leaf t12 c085, TT placement RC: the xsw2 path (-343.94 ps)
XSW2_R1 = r"""Startpoint: u_bound.g_u_vp_driver_xsw2_q$_DFF_P_
            (rising edge-triggered flip-flop clocked by clk)
Endpoint: u_bound.g_u_vp_driver_x_qd_q[120]$_DFF_P_
          (rising edge-triggered flip-flop clocked by clk)
Path Group: clk
Path Type: max

Fanout     Cap    Slew   Delay    Time   Description
-----------------------------------------------------------------------------
                          0.00    0.00   clock clk (rise edge)
                        425.87  425.87   clock network delay (propagated)
                 19.24    0.00  425.87 ^ u_bound.g_u_vp_driver_xsw2_q$_DFF_P_/CLK (DFFHQNx3_ASAP7_75t_R)
     1    3.03   32.17   75.69  501.56 v u_bound.g_u_vp_driver_xsw2_q$_DFF_P_/QN (DFFHQNx3_ASAP7_75t_R)
     1   20.65   12.92   27.67  529.24 v place194428/Y (BUFx12f_ASAP7_75t_R)
     1   21.56   15.99   78.01  607.24 v wire223073/Y (BUFx16f_ASAP7_75t_R)
     1   28.56   17.94   78.79  686.03 v place194427/Y (BUFx12f_ASAP7_75t_R)
     2    3.58   13.79  109.14  795.17 v place194426/Y (BUFx12f_ASAP7_75t_R)
     1    2.45   10.40   21.69  816.86 v rebuffer240461/Y (BUFx3_ASAP7_75t_R)
     2    5.52    8.58   18.09  834.95 v rebuffer240441/Y (BUFx12f_ASAP7_75t_R)
     7    9.90   13.16   18.72  853.66 v place194386/Y (BUFx12f_ASAP7_75t_R)
     1    5.07   25.79   36.26  889.93 v _31599_/Y (OA21x2_ASAP7_75t_R)
     1   17.33   19.70   30.75  920.67 v place155460/Y (BUFx6f_ASAP7_75t_R)
     1   24.44   24.59   66.90  987.58 v place155459/Y (BUFx6f_ASAP7_75t_R)
     1   18.56   25.08   97.93 1085.50 v place155458/Y (BUFx6f_ASAP7_75t_R)
     1    1.35    9.79   63.11 1148.61 v place155457/Y (BUFx6f_ASAP7_75t_R)
     1    3.52    9.06   17.93 1166.54 v place155456/Y (BUFx6f_ASAP7_75t_R)
     1   22.83   12.97   21.13 1187.68 v wire195036/Y (BUFx12f_ASAP7_75t_R)
     1   33.38   30.48   91.67 1279.35 v wire235987/Y (BUFx6f_ASAP7_75t_R)
     1    1.57   15.40  140.18 1419.52 v place155455/Y (BUFx6f_ASAP7_75t_R)
     1   16.51   19.02   24.42 1443.94 v place155454/Y (BUFx6f_ASAP7_75t_R)
     1   18.26   22.15   61.70 1505.64 v place155453/Y (BUFx6f_ASAP7_75t_R)
                 87.23   26.45 1532.09 v u_bound.g_u_vp_driver_x_qd_q[120]$_DFF_P_/D (DFFHQNx1_ASAP7_75t_R)
                               1532.09   data arrival time

                        833.00  833.00   clock clk (rise edge)
                        369.31 1202.31   clock network delay (propagated)
                          0.00 1202.31   clock reconvergence pessimism
                               1202.31 ^ u_bound.g_u_vp_driver_x_qd_q[120]$_DFF_P_/CLK (DFFHQNx1_ASAP7_75t_R)
                        -14.16 1188.15   library setup time
                               1188.15   data required time
-----------------------------------------------------------------------------
                               1188.15   data required time
                               -1532.09   data arrival time
-----------------------------------------------------------------------------
                               -343.94   slack (VIOLATED)
"""


def test_parse_real_path_report_and_count():
    r = W.parse_report(XSW2_R1)
    assert len(r) == 1
    p = r[0]
    assert p["slack"] == -343.94 and p["clk2q"] == pytest.approx(75.69) and p["n_logic"] == 1
    assert p["logic_ps"] == pytest.approx(36.26)
    assert p["wire_ps"] == pytest.approx(1532.09 - 425.87 - 75.69 - 36.26, abs=0.05)
    # R = 1188.15 - 425.87 = 762.28; room = 762.28 - 75.69 - 36.26 = 650.3; 994.3 / 650.3 -> 2 legs -> +1 stage
    assert W.path_stages(p, cal()) == 1
    # mutation: a path whose logic alone exceeds the period is logic-bound, never a stage count
    q = dict(p, logic_ps=900.0)
    assert W.path_stages(q, cal()) == W.LOGIC
    # a met path needs nothing
    assert W.path_stages(dict(p, slack=5.0), cal()) == 0


def test_paths_ledger_groups_bits():
    two = XSW2_R1 + "\n" + XSW2_R1.replace("x_qd_q[120]", "x_qd_q[7]")
    recs, gl = W.paths_ledger(two, "", cal())
    assert len(recs) == 2 and len(gl) == 1 and gl[0]["paths"] == 2 and gl[0]["need"] == 1


def test_placed_report_is_one_types_evidence_and_reset_is_not_counted(tmp_path):
    c = cal()
    raw = plan_with(ist_len=100.0, relay_path=50.0)
    raw["partition_types"]["U"] = copy.deepcopy(raw["partition_types"]["T"])
    for tn in ("T", "U"):
        raw["partition_types"][tn]["internal_stations"][0]["launch"] = "face bus b0"
    rep = tmp_path / "sb.json"
    rep.write_text('{"groups": [{"group": "g", "kind": "ist:b0", "need_stages": 1, "bits": 4},'
                   ' {"group": "r", "kind": "ist:b0", "need_stages": 2, "reset_relay": true}]}')
    legs = {}
    for tn in ("T", "U"):
        legs.update(W.ist_legs(raw["partition_types"][tn], tn, c))
    m = W.match_placed(raw, legs, W.placed_needs([f"T={rep}"]))
    assert all(k[0] == "T" for g in m for k in g["plan_keys"])
    assert [g["owner"] for g in m] == [None, "TOOL-RESET"]


XQD_VS = """Startpoint: u_bound.g_u_vp_driver_x_qd_q[253]$_DFF_P_
            (rising edge-triggered flip-flop clocked by clk)
Endpoint: u_bound.u_u_vs (rising edge-triggered flip-flop clocked by clk)
Path Group: clk
Path Type: max

  Delay    Time   Description
---------------------------------------------------------
   0.00    0.00   clock clk (rise edge)
 417.85  417.85   clock network delay (propagated)
   0.00  417.85 ^ u_bound.g_u_vp_driver_x_qd_q[253]$_DFF_P_/CLK (DFFHQNx1_ASAP7_75t_R)
  62.22  480.07 ^ u_bound.g_u_vp_driver_x_qd_q[253]$_DFF_P_/QN (DFFHQNx1_ASAP7_75t_R)
  22.77  502.85 v _33124_/Y (INVx4_ASAP7_75t_R)
  70.46  573.31 v place174816/Y (BUFx6f_ASAP7_75t_R)
 543.04 1116.39 v place174812/Y (BUFx3_ASAP7_75t_R)
  54.72 1171.10 v u_bound.u_u_vs/x_qd[253] (ot_s81sl_vs)
        1171.10   data arrival time

 833.00  833.00   clock clk (rise edge)
 142.80  975.80   clock network delay (propagated)
   0.00  975.80   clock reconvergence pessimism
         975.80 ^ u_bound.u_u_vs/clk (ot_s81sl_vs)
 103.95 1079.74   library setup time
        1079.74   data required time
---------------------------------------------------------
        1079.74   data required time
        -1171.10   data arrival time
---------------------------------------------------------
         -91.36   slack (VIOLATED)
"""


def test_early_capture_clock_is_skew_bound_not_a_stage():
    """t12 r1: x_qd -> u_vs/x_qd needs +1 only because the hard core's clock lands 275 ps before the launch flop's"""
    (p,) = W.parse_report(XQD_VS)
    assert p["skew_ps"] == pytest.approx(142.80 - 417.85)
    assert W.path_stages(p, cal()) == 1
    assert W.path_stages_noskew(p, cal()) == 0
    recs, gl = W.paths_ledger(XQD_VS, "", cal())
    assert recs[0]["kind"] == "skew-bound" and gl[0]["need_noskew"] == 0


def _order_plan(launch="u_core soft core", regs=((1163.7, 182.2), (884.5, 182.2), (744.0, 320.8))):
    return {"partition_types": {"seq__t1": {
        "outline_um": [1442.88, 1226.88],
        "buses": {"unit_o1": {"dir": "out", "face": "E", "width": 325}},
        "internal_stations": [{"conn": "bus:unit_o1", "launch": launch, "capture": "face flop",
                               "from_um": [1442.88, 182.19], "to_um": [744.0, 600.0], "regs_um": [list(p) for p in regs]}]}}}


def test_order_scan_flags_face_first_out_row_and_reverses_it():
    """S81 seqhost__t1 unit_o1: core-launched out bus written face-first; the kit sites stage 0 at the face"""
    (r,) = W.order_scan(_order_plan())
    assert r["bus"] == "unit_o1" and r["stages"] == 3
    assert r["wired_hops_um"][0] > 800 and r["planned_max_um"] < 300
    assert r["op"]["value"][0] == [744.0, 320.8] and r["op"]["op"] == "replace"
    assert W.order_scan(_order_plan(launch="face bus unit_o1")) == []           # KW-FIX-27: the kit reverses these itself
    assert W.order_scan(_order_plan(regs=((744.0, 320.8), (884.5, 182.2), (1163.7, 182.2)))) == []   # already leaf-first


def test_classifier_orders_skew_logic_order_fanout_detour_stage_layer():
    c = cal()
    base = {"start": "u_bound.a_q[0]$_DFF_P_/CLK", "end": "u_bound.b_q[0]$_DFF_P_/D", "launch_ps": 400.0, "required": 1150.0,
            "clk2q": 60.0, "logic_ps": 40.0, "n_logic": 1, "wire_ps": 700.0, "n_buf": 8, "skew_ps": 0.0}
    r = dict(base, slack=-100.0, span_um=500.0, path_um=1500.0)
    assert W.classify(r, c)[0] == "driver-placement-bound"
    assert W.classify(dict(r, skew_ps=-200.0), c)[0] == "skew-bound"
    assert W.classify(dict(r, logic_ps=500.0), c)[0] == "logic-depth-bound"
    assert W.classify(dict(r, end="u_bound.u_ist_unit_o1_2.q[0]"), c, reversed_buses=["unit_o1"])[0] == "stage-order-bound"
    assert W.classify(r, c, fanout=64)[0] == "fanout-bound"
    # t12 xsw2: 512 loads inside a 102 um box, the driver 385 um away -> a seat problem, not a duplication one
    assert W.classify(r, c, fanout=64, load_spread_um=102.0)[0] == "driver-placement-bound"
    assert W.classify(dict(r, span_um=1700.0, path_um=1800.0), c)[0] == "stage-bound"
    assert W.classify(dict(r, span_um=900.0, path_um=950.0), c)[0] == "layer-bound"
    assert W.classify(dict(r, span_um=300.0, path_um=320.0), c)[0] == "repair-bound"


def test_fanout_bound_needs_the_flop_itself_to_drive_the_loads():
    """C-REGDUP-NOOP-ON-FANOUT (hd_lep0N addr_pz): 117 failing endpoints over 326 um, the flop drives 10 loads in 122 um."""
    c = cal()
    r = {"start": "u.addr_pz$_DFF_PN0_", "end": "u.cur_q$_DFF_PN0_", "launch_ps": 445.0, "required": 1214.0, "clk2q": 56.0,
         "logic_ps": 340.0, "n_logic": 7, "wire_ps": 500.0, "n_buf": 4, "skew_ps": -24.0, "slack": -172.0,
         "span_um": 340.0, "path_um": 700.0}
    assert W.classify(r, c, fanout=117, load_spread_um=326.0)[0] == "fanout-bound"          # old extract, no load info
    cls, why = W.classify(dict(r, launch_loads=10, launch_bbox_um=122.0), c, fanout=117, load_spread_um=326.0)
    assert cls != "fanout-bound" and "not a register-duplication case" in why
    assert W.classify(dict(r, launch_loads=512, launch_bbox_um=102.0), c, fanout=117, load_spread_um=520.0)[0] != "fanout-bound"
    assert W.classify(dict(r, launch_loads=512, launch_bbox_um=600.0), c, fanout=117, load_spread_um=520.0)[0] == "fanout-bound"


def test_geo_launch_loads_and_regdup_thresholds_agree():
    import pathlib
    import re
    g = W.parse_geo("GEO 0 1.0 2.0 3.0 4 0 0 1 1 LOADS 10 122.5\nGEO 1 1.0 2.0 3.0 4 0 0 1 1\n")
    assert g[0]["launch_loads"] == 10 and g[0]["launch_bbox_um"] == 122.5 and "launch_loads" not in g[1]
    rd = (pathlib.Path(__file__).resolve().parent / "regdup.tcl").read_text()
    assert int(re.search(r"rd_env RD_FANOUT (\d+)", rd).group(1)) == W.REGDUP_FANOUT
    assert float(re.search(r"rd_env RD_BBOX_UM (\d+)", rd).group(1)) == W.REGDUP_BBOX_UM
    assert "REGDUP census:" in rd and '"census":' in rd


def test_regdup_scripts_frame_contract():
    """regdup_run.sh / wire_pipe_run_paths.sh cut tt_setup_repair.tcl at its ot_tt_wns return line: keep it present."""
    import pathlib
    d = pathlib.Path(__file__).resolve().parent
    frame = (d / "tt_setup_repair.tcl").read_text()
    assert "return [list $max_hop $length $span $stages]" in frame
    run = (d / "regdup_run.sh").read_text()
    assert "$T/wire_pipe_run_paths.sh" in run and "$T/regdup.tcl" in run
    rd = (d / "regdup.tcl").read_text()
    # remove_buffers with a list removes every buffer in this OpenROAD build: regdup dissolves its tree itself
    assert "remove_buffers [" not in rd and "odb::dbInst_destroy" in rd
    assert "rd_clock_leaf" in rd and "regdup.merge.v1" in rd
    # the fan-out / bbox threshold is decided on the final loads BEFORE the repair tree is dissolved
    assert rd.index("# 0. threshold on the final loads") < rd.index("odb::dbInst_destroy $b")
    # pre-CTS order: RD_PRECTS=1 keeps the clone on its original clock net (CTS builds the leaf)
    assert 'if {[rd_env RD_PRECTS 0] eq "1"} { return $fallback }' in rd


# ---------------------------------------------------------------- column-equal sibling sets (PV column law, 11-29)

def _col_fixture():
    leg = lambda L, need=1, have=0: {"need": need, "have": have, "L_um": L}
    legs = {("pvA", "ft", "f1"): leg(420.0), ("pvA", "ft", "f2"): leg(300.0, 0, 0), ("pvB", "ft", "f2"): leg(310.0, 0, 0),
            ("pvA", "ft", "f3"): leg(200.0, 0, 0), ("pvA", "ft", "lg"): leg(500.0, W.LOGIC, 0)}
    delta = {("pvA", "ft", "f1"): 1, ("pvA", "ft", "f2"): 0, ("pvB", "ft", "f2"): 0, ("pvA", "ft", "f3"): 0,
             ("pvA", "ft", "lg"): 0}
    # f2 is one sibling set over pvA / pvB (same family slot)
    sset = {k: k for k in legs}
    sset[("pvB", "ft", "f2")] = ("pvA", "ft", "f2")
    return legs, delta, sset


def test_column_equal_pads_the_short_flag_lane_and_its_whole_sibling_set():
    legs, delta, sset = _col_fixture()
    lane_legs = {"Lv": [("pvA", "ft", "f1")], "Lf": [("pvA", "ft", "f2")]}
    rep = W.column_equalise(lane_legs, legs, delta, sset, {"pvw_0:0": ["Lv", "Lf"]})
    assert rep["pvw_0:0"]["status"] == "EQUAL" and rep["pvw_0:0"]["adds"] == {"Lv": 1, "Lf": 1}
    assert delta[("pvA", "ft", "f2")] == 1 and delta[("pvB", "ft", "f2")] == 1      # all or none over the sibling set
    assert legs[("pvB", "ft", "f2")]["column_pad"] == "pvw_0:0"


def test_column_equal_reaches_a_fixpoint_across_coupled_columns():
    legs, delta, sset = _col_fixture()
    # column 2: lane Lc crosses pvB f2 (raised by column 1), its partner Ld crosses f3 -> f3 must follow
    lane_legs = {"Lv": [("pvA", "ft", "f1")], "Lf": [("pvA", "ft", "f2")], "Lc": [("pvB", "ft", "f2")],
                 "Ld": [("pvA", "ft", "f3")]}
    rep = W.column_equalise(lane_legs, legs, delta, sset, {"c1": ["Lv", "Lf"], "c2": ["Lc", "Ld"]})
    assert rep["c1"]["status"] == rep["c2"]["status"] == "EQUAL"
    assert delta[("pvA", "ft", "f3")] == 1


def test_column_equal_counts_repeat_crossings_and_reports_unpaddable():
    legs, delta, sset = _col_fixture()
    delta[("pvA", "ft", "f1")] = 2
    lane_legs = {"Lv": [("pvA", "ft", "f1")], "Lf": [("pvA", "ft", "f3"), ("pvA", "ft", "f3")], "Lx": [("pvA", "ft", "lg")]}
    rep = W.column_equalise(lane_legs, legs, delta, sset, {"c1": ["Lv", "Lf"], "c2": ["Lv", "Lx"]})
    assert delta[("pvA", "ft", "f3")] == 1 and rep["c1"]["status"] == "EQUAL"      # 2 crossings x +1 = +2
    assert rep["c2"]["status"] == "UNPADDABLE"                                     # a logic-bound leg is never padded


def test_hop_limit_floor_on_ft_need():
    c = W.load_calib()
    assert W.stages_needed(1000.0, c) == 1                 # timing reach 786 um
    c["hop_limit_um"] = 405.0
    import math
    assert max(W.stages_needed(1000.0, c), math.ceil(1000.0 / 405.0) - 1) == 2


# ---------------------------------------------------------------- core-pin ingress (C-PC-INGRESS, 11-29)

def test_ingress_equalise_one_latency_per_bus_and_aligned_port_bits():
    it = lambda bus, core, port, D: dict(bus=bus, core=core, port=port, D=D)
    items = [it("piN", "kvpc0", "pc__pi", 2), it("piN", "kvpc1", "pc__pi", 0),      # one bus -> two cores: one D
             it("piN_d1", "kvpc1", "pc__pi", 1),                                   # kvpc1.pc__pi also fed by piN_d1
             it("idhr", "kvpc0", "pc__cfg_stack", 1), it("idhr", "kvpc3", "pc__cfg_stack", 0),
             it("fhN", "kvpc9", "x", 0)]
    W.ingress_equalise(items)
    assert [x["D"] for x in items[:3]] == [2, 2, 2]                                # bus + port component
    assert items[1]["D_own"] == 0 and items[2]["D_own"] == 1
    assert [x["D"] for x in items[3:5]] == [1, 1]
    assert items[5]["D"] == 0
    assert items[0]["group"] == items[2]["group"] != items[3]["group"]


# ---- TOOL-WIREPIPE: hop law, relay D emission, ft restage (ported from PROP-LEG405 ft_restage380b.py)
def test_hop_law_raises_ist_and_relay_need():
    c = cal()
    c["hop_limit_um"] = 405.0
    raw = plan_with(ist_len=2000.0, relay_path=1300.0)
    legs = legs_of(raw, c)
    assert legs[("T", "ist", 0)]["need"] >= 4                  # ceil(2000 / 405) - 1
    assert legs[("T", "relay", 0)]["need"] >= 3                # ceil(1300 / 405) - 1
    assert W.plan_hop_limit({"die": {"name": "x", "reach_um": 405.0}}) == 405.0
    assert W.plan_hop_limit({}) is None


def test_relay_rows_get_D_ops_as_a_bundle():
    c = cal()
    raw = plan_with(ist_len=100.0, relay_path=1.5 * W.reach_um(c))
    legs = legs_of(raw, c)
    delta, _ = W.solve_siblings(legs, W.sibling_pairs(raw, legs))
    assert W.emit_ops(raw, legs, delta) == []                          # default kinds: internal stations only
    ops = W.emit_ops(raw, legs, delta, kinds=("ist", "relay"))
    assert sorted(o["path"] for o in ops) == ["/partition_types/T/relay_depth/0/D", "/partition_types/T/relay_depth/1/D"]
    new = copy.deepcopy(raw)
    assert AO.apply(new, ops)[2] == 0
    assert [r["D"] for r in new["partition_types"]["T"]["relay_depth"]] == [1, 1]


def _ft_plan():
    return {"partition_types": {"F": {"outline_um": [2000.0, 100.0], "ft_slots": [
        {"name": "ft0", "stations": 2, "width": 1, "regs_um": [[0.0, 50.0], [1000.0, 50.0]],
         "bit_sites_um": [[[999.0, 49.0]]]}]}},
        "latency": {"lanes": {"L1": {"stations": 2, "cycles": 4, "natural": 2}, "L2": {"cycles": 1}}}}


def _ft_patches(raw):
    from types import SimpleNamespace
    from unittest.mock import patch
    pins = {"ft0_i": {0: (0.0, 50.0, "W")}, "ft0_o": {0: (2000.0, 50.0, "E")}}
    chains = {"ft0": {0: [(0.0, 50.0), (1000.0, 50.0)]}}
    return [patch("schema.Plan", lambda r, p: SimpleNamespace(types=r["partition_types"])),
            patch("die_hop_scan.type_tables", return_value=(pins, chains)),
            patch("die_hop_scan.input_site", side_effect=lambda q: (q[0], q[1])),
            patch("ft_full_stage.load", return_value={}),
            patch("ft_seam_fix.slot_lanes", return_value=["L1"]),
            patch("ft_seam_fix.slot_crossings", return_value=1),
            patch("ft_nudge.clock_points", return_value=[])]


def test_ft_restage_keeps_every_hop_under_the_limit_and_reprices(tmp_path):
    import contextlib
    raw = _ft_plan()
    with contextlib.ExitStack() as st:
        for p_ in _ft_patches(raw):
            st.enter_context(p_)
        led = W.ft_restage(raw, tmp_path / "plan.json", {"F": set()}, 405.0, max_add=4)
    s = raw["partition_types"]["F"]["ft_slots"][0]
    (rec,) = led["slots"]
    assert rec["added"] == 3 and s["stations"] == 5 and rec["worst_after"] <= 405.0       # 2000 um -> 5 hops of 400
    assert len(s["bit_sites_um"]) == 4 and len(s["regs_um"]) == 5 and s["regs_um"][0] == [0.0, 50.0]
    assert raw["latency"]["lanes"]["L1"] == {"stations": 5, "cycles": 7, "natural": 5}
    assert raw["latency"]["lanes"]["L2"] == {"cycles": 1} and led["latency_delta"] == {"L1": [4, 7]}


def test_ft_legs_emit_slot_and_lane_ops(tmp_path):
    import contextlib
    raw = _ft_plan()
    legs = {("F", "ft", "ft0"): {"need": 4, "have": 1, "emit": "ft-restage", "index": 0, "L_um": 2000.0}}
    with contextlib.ExitStack() as st:
        for p_ in _ft_patches(raw):
            st.enter_context(p_)
        led = {}
        ops = W.emit_ops(raw, legs, {("F", "ft", "ft0"): 3}, kinds=("ft",), plan_path=tmp_path / "plan.json", limit=405.0,
                         ledger=led)
    assert sorted(o["path"] for o in ops) == ["/latency/lanes/L1", "/partition_types/F/ft_slots/0"]
    new = copy.deepcopy(raw)
    assert AO.apply(new, ops)[2] == 0 and new["partition_types"]["F"]["ft_slots"][0]["stations"] == 5
    assert led["ft"]["slots"][0]["added"] == 3


def test_s81_leaf_internal_chains_are_count_only():
    c = cal()
    c["hop_limit_um"] = 405.0
    raw = plan_with(ist_len=2000.0)
    raw["partition_types"] = {"ot_s81sl_leaf__t9": raw["partition_types"]["T"]}
    legs = W.ist_legs(raw["partition_types"]["ot_s81sl_leaf__t9"], "ot_s81sl_leaf__t9", c)
    assert all(r["emit"].startswith("count-only") and "LF_CS" in r["emit"] for r in legs.values())
    cs = {"from_um": [0, 0], "to_um": [900, 0], "regs_um": [], "conn": "core:u_lf.u_vn.u_a.c_s|core:u_lf.u_vn.u_b",
          "launch": "core:u_lf.u_vn.u_a.c_s", "capture": "u_lf.u_vn.u_b.c_s"}
    assert "core placement" in W.lfcs_reason(cs)


def test_ingress_repo_and_missing_lef_is_an_error(tmp_path, monkeypatch):
    # KV-PCIN 11-29: a sparse tools clone has no LEFs; the trace then saw 0 legs and the ingress run wrote 0 rows, no error
    monkeypatch.delenv("OT_REPO_ROOT", raising=False)
    tree = tmp_path / "tree"
    pp = tree / "physical" / "die_plan" / "x" / "plan_of_record" / "plan.json"
    assert W.ingress_repo(str(pp)) == str(tree)
    assert W.ingress_repo(str(pp), "/r") == "/r"
    monkeypatch.setenv("OT_REPO_ROOT", "/env")
    assert W.ingress_repo(str(pp)) == "/env"
    monkeypatch.delenv("OT_REPO_ROOT")
    pp.parent.mkdir(parents=True)
    pp.write_text(json.dumps({"partition_types": {"T": {"module": "T_part", "hard_cores": [
        {"inst": "c0", "module": "C", "lef": "physical/lef/C.lef"}]}}}))
    bd = tmp_path / "bound"
    bd.mkdir()
    (bd / "T_part.sv").write_text("module T_part(); endmodule\n")
    from unittest.mock import patch
    with patch("schema.Plan", lambda r, p: None):
        rep = W.ingress_reports(str(pp), "^T$", str(bd))
    assert len(rep) == 1 and "hard-core LEF not under repo" in rep[0]["error"] and "c0" in rep[0]["error"]
