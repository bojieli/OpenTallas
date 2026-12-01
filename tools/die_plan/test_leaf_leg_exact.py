"""Tests of tools/die_plan/leaf_leg_exact.py (PROP-LEG-EXACT 11-28).

1. a tiny synthetic type (outline 1000 x 800, xr 100 x 60 at (400, 100)) with hand-computed legs and an independent brute-force oracle;
2. the bit-map reader on a synthetic bound RTL (relays, other cores, constants, lane pad);
3. the kit row model against the kit's own code (kit_istations.ordered_station_row, native_istations.source_entries) when importable;
4. the fast worst_leg_um against the per-bit row() on random inputs;
5. the validation against the independent reviewer's bit-true c085 numbers (dsdv_slice_c1x_C__t3 leafdn rows) when the live files are reachable;
6. generic hard cores (no u_xr): a synthetic leaf type, the dedicated errors / CLI exit codes, and c085 leaf t12 / kv_leaf t3 (lanes, ft slots, ring -> st0).
Runs under pytest and standalone: python3 -I test_leaf_leg_exact.py
"""
import contextlib
import io
import json
import os
import random
import re
import sys
import tempfile
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_leg_exact as L  # noqa: E402

TOL = 6e-4                               # row fields are rounded to 3 decimals
warnings.filterwarnings("ignore", category=RuntimeWarning, message=r".*MODEL-FALLBACK")      # the tests that check the warning record it themselves

try:
    import pytest
except ImportError:                      # intel1 has no pytest: the __main__ runner below handles skips
    pytest = None


class _Skip(Exception):
    pass


def skip(msg):
    if pytest is not None:
        pytest.skip(msg)
    raise _Skip(msg)


# ------------------------------------------------------------------------------------------------ synthetic fixture
def synth_pins():
    pins = [{"name": "sw_d[%d]" % i, "layer": "M4", "x": 0.0, "y": 10.0 + 5 * i} for i in range(4)]
    pins += [{"name": "rb_d[%d]" % i, "layer": "M5", "x": 50.0 + i, "y": 0.0} for i in range(2)]
    pins += [{"name": "e_d[%d]" % i, "layer": "M6", "x": 0.0, "y": 40.0 + 5 * i} for i in range(2)]
    pins += [{"name": "lo_d[0]", "layer": "M5", "x": 7.0, "y": 0.0}, {"name": "clk", "layer": "M5", "x": 3.0, "y": 60.0}]
    return L.XrPins(pins)


def synth_type(orient="R0"):
    bus = lambda n, d, face, w, win: {"name": n, "dir": d, "face": face, "width": w, "order": "lsb_low", "window_um": win, "layers": ["M7", "M5"]}
    return {
        "module": "s81p_syn", "outline_um": [1000.0, 800.0],
        "hard_cores": [{"inst": "u_c.u_xr", "module": "xrsyn", "origin_um": [400.0, 100.0], "outline_um": [100.0, 60.0],
                        "orient": orient, "pins_file": "x.json"}],
        "buses": [bus("leafdn_o0", "out", "N", 300, [450.0, 550.0]), bus("leafup_i0", "in", "N", 300, [450.0, 550.0]),
                  bus("leafdn_o1", "out", "E", 40, [300.0, 340.0])],
        "internal_stations": [
            {"conn": "bus:leafdn_o0", "capture": "face flop", "launch": "u_c.u_cap.cw_n_a", "from_um": [400.0, 130.0],
             "to_um": [500.0, 800.0], "regs_um": [[500.0, 300.0], [500.0, 600.0]]},
            {"conn": "bus:leafup_i0", "capture": "u_c.u_xr.e_c", "launch": "face flop", "from_um": [500.0, 800.0],
             "to_um": [450.0, 130.0], "regs_um": [[500.0, 700.0], [500.0, 400.0]]},
            {"conn": "bus:leafdn_o1", "capture": "face flop", "launch": "u_c.u_cap.cw_n_a", "from_um": [400.0, 130.0],
             "to_um": [1000.0, 320.0], "regs_um": [[700.0, 200.0]]}]}


def synth_rtl():
    W = 300
    return """
module s81p_syn (
    input wire clk,
    input wire rst_n,
    output wire [300:0] leafdn_o0,   // 300 data + epoch
    input wire [300:0] leafup_i0,
    output wire [40:0] leafdn_o1 /* second lane */
);
    wire [299:0] w_Y;
    wire [299:0] leafdn_o0_is0_q, leafdn_o0_is1_q;
    wire leafdn_o0_is0_eq, leafdn_o0_is1_eq;
    wire [3:0] w_xr_sw_d;
    wire [1:0] w_xr_rb_d, lp_A, cap_o, d3_cap;
    wire [1:0] w_e_src, d1_e;
    wire w_lo;
    wire [299:0] leafup_i0_b, leafup_i0_q;
    wire leafup_i0_eb, leafup_i0_eq;
    wire [39:0] w_Y1;
    wire [39:0] leafdn_o1_is0_q;
    wire leafdn_o1_is0_eq;
    assign w_Y = {{292{1'b0}}, d3_cap[1:0], w_xr_sw_d[3:0], lp_A[1:0]};
    ot_dp_dly #(.W(2), .D(1)) u_y_xd_rb (.clk(clk), .d(w_xr_rb_d[1:0]), .q(lp_A));
    ot_dp_dly #(.W(2), .D(3)) u_d3_cap (.clk(clk), .d(cap_o), .q(d3_cap));
    capsyn u_cap (.o(cap_o));
    ot_dp_st #(.W(300)) u_ist_leafdn_o0_0 (.clk(clk), .rst_n(rst_n), .d(w_Y), .ea(rst_n), .q(leafdn_o0_is0_q), .eq(leafdn_o0_is0_eq));
    ot_dp_st #(.W(300)) u_ist_leafdn_o0_1 (.clk(clk), .rst_n(rst_n), .d(leafdn_o0_is0_q), .ea(leafdn_o0_is0_eq), .q(leafdn_o0_is1_q), .eq(leafdn_o0_is1_eq));
    ot_dp_st #(.W(300)) u_bout_leafdn_o0 (.clk(clk), .rst_n(rst_n), .d(leafdn_o0_is1_q), .ea(leafdn_o0_is1_eq), .q(leafdn_o0[299:0]), .eq(leafdn_o0[300]));
    ot_dp_st #(.W(300)) u_bin_leafup_i0 (.clk(clk), .rst_n(rst_n), .d(leafup_i0[299:0]), .ea(leafup_i0[300]), .q(leafup_i0_b), .eq(leafup_i0_eb));
    ot_dp_dly #(.W(301), .D(1)) u_lpad_leafup_i0 (.clk(clk), .d({leafup_i0_eb, leafup_i0_b}), .q({leafup_i0_eq, leafup_i0_q}));
    assign w_e_src = {leafup_i0_q[7], leafup_i0_q[3]};
    ot_dp_dly #(.W(2), .D(1)) u_d1_e (.clk(clk), .d(w_e_src), .q(d1_e));
    assign w_lo = leafup_i0_q[100];
    assign w_Y1 = {{36{1'b0}}, w_xr_sw_d[3:0]};
    ot_dp_st #(.W(40)) u_ist_leafdn_o1_0 (.clk(clk), .rst_n(rst_n), .d(w_Y1), .ea(rst_n), .q(leafdn_o1_is0_q), .eq(leafdn_o1_is0_eq));
    ot_dp_st #(.W(40)) u_bout_leafdn_o1 (.clk(clk), .rst_n(rst_n), .d(leafdn_o1_is0_q), .ea(leafdn_o1_is0_eq), .q(leafdn_o1[39:0]), .eq(leafdn_o1[40]));
    xrsyn #(.P(1), .Q(4'b0101)) u_u_xr (
        .sw_d(w_xr_sw_d),
        .rb_d(w_xr_rb_d),
        .e_d(d1_e),
        .lo_d(w_lo),
        .clk(clk)
    );
endmodule
"""


def synth_bit_map():
    return L.read_bit_map(synth_rtl(), {"leafdn_o0": "out", "leafup_i0": "in", "leafdn_o1": "out"}, xr_modules=["xrsyn"])


def oracle_hops(t, pins, bit_map, bus, stations, origin, orient, credit=True):
    """independent per-bit oracle for the synthetic type: {hop kind: worst um}, station rows as the kit seats them (x +- 90, ten bits per site)"""
    ln = bit_map["lanes"][bus]
    b = next(x for x in t["buses"] if x["name"] == bus)
    W, H = t["outline_um"]
    out = ln["dir"] == "out"
    wide = ln["width"] > 256 and b["face"] in "NS"
    ngroups = -(-ln["width"] // 10)

    def site(j, bit):
        cx, cy = stations[j]
        if not wide:
            return cx, cy
        lo, hi = max(2.0, cx - 90.0), min(W - 2.0, cx + 90.0)
        return lo + (hi - lo) * (bit // 10) / (ngroups - 1), cy

    a, z = b["window_um"]
    pitch = (z - a) / (b["width"] + 1)
    worst = {"pin": 0.0, "inner": 0.0, "face": 0.0}
    for bit in range(ln["width"]):
        c = a + pitch * (bit + 1.0)                          # 2 layers: (bit + 0.5 * 2) / pins
        fp = (c, H) if b["face"] == "N" else (W, c)
        for j in range(len(stations) - 1):
            p, q = site(j, bit), site(j + 1, bit)
            worst["inner"] = max(worst["inner"], abs(p[0] - q[0]) + abs(p[1] - q[1]))
        end = site(len(stations) - 1, bit) if out else site(0, bit)
        worst["face"] = max(worst["face"], abs(end[0] - fp[0]) + abs(end[1] - fp[1]))
        for port, idx, relay in ln["bits"][bit]:
            lx, ly = next((p["x"], p["y"]) for p in synth_pins_raw() if p["name"] == "%s[%d]" % (port, idx))
            if orient == "MX":
                ly = 60.0 - ly
            px, py = origin[0] + lx, origin[1] + ly
            s = site(0, bit) if out else site(len(stations) - 1, bit)
            worst["pin"] = max(worst["pin"], (abs(s[0] - px) + abs(s[1] - py)) / (relay + 1 if credit else 1))
    return worst


def synth_pins_raw():
    return [{"name": "sw_d[%d]" % i, "x": 0.0, "y": 10.0 + 5 * i} for i in range(4)] + \
           [{"name": "rb_d[%d]" % i, "x": 50.0 + i, "y": 0.0} for i in range(2)] + \
           [{"name": "e_d[%d]" % i, "x": 0.0, "y": 40.0 + 5 * i} for i in range(2)] + [{"name": "lo_d[0]", "x": 7.0, "y": 0.0}]


# ------------------------------------------------------------------------------------------------ row model vs the kit
def test_row_x_sites_known_kit_values():
    xs = L.row_x_sites(595, 484.037, 1494.72)                      # c085 t3 u_ist_leafdn_o0_0: 60 sites, 394.037 .. 574.037
    assert len(xs) == 60 and abs(xs[0] - 394.037) < 1e-6 and abs(xs[1] - 397.088) < 1e-3 and abs(xs[59] - 574.037) < 1e-6
    xs = L.row_x_sites(595, 31.56, 1494.72)                        # west clamp at 2 um (c085 o2_0: first site 2.000)
    assert xs[0] == 2.0 and abs(xs[-1] - 121.56) < TOL
    xs = L.row_x_sites(668, 1480.0, 1494.72)                       # east clamp at outline - 2
    assert len(xs) == 67 and abs(xs[-1] - (1494.72 - 2.0)) < TOL


def test_row_matches_kit_ordered_station_row():
    try:
        import kit_istations as KI
    except Exception as e:                                           # noqa: BLE001
        skip("kit_istations not importable here: %s" % e)
    for width, cx, outline in ((595, 484.037, [1494.72, 1226.88]), (668, 31.56, [1494.72, 1226.88]), (300, 1480.0, [1494.72, 1226.88]), (1168, 1069.0, [2200, 1300])):
        lines = KI.ordered_station_row("u_ist_b_0", width, cx, 100.0, "b", "N", outline)
        xs = {}
        for ln in lines:
            m = re.match(r"is_place \{\*u_ist_b_0\[\./\]q\\\[(\[0-9\]|(\d+)\[0-9\])\\\]\*\} ([\d.]+) ", ln)
            if m:
                g = 0 if m.group(2) is None else int(m.group(2))
                xs[g] = float(m.group(3))
        mine = L.row_x_sites(width, cx, outline[0])
        assert len(xs) == len(mine) and all(abs(xs[g] - mine[g]) < 6e-4 for g in xs), (width, cx)


def test_kit_order_matches_native_source_entries():
    try:
        import native_istations as NI
    except Exception as e:                                           # noqa: BLE001
        skip("native_istations not importable here: %s" % e)
    t = {"outline_um": [1000.0, 800.0], "buses": [{"name": "b", "dir": "out"}]}
    for frm, to in (([400.0, 130.0], [500.0, 800.0]), ([400.0, 130.0], [500.0, 760.0]), ([500.0, 800.0], [400.0, 130.0]), ([0.0, 50.0], [1000.0, 40.0]), (None, [5.0, 5.0])):
        e = {"conn": "bus:b", "capture": "face flop", "launch": "u_x", "regs_um": [[1.0, 2.0], [3.0, 4.0]], "from_um": frm, "to_um": to}
        got = NI.source_entries(dict(t, internal_stations=[e]))[0]["regs_um"]
        mine, rev = L.kit_order(e, t, "out")
        assert [list(p) for p in mine] == [list(p) for p in got] and rev == (got != e["regs_um"]), (frm, to)
    e_in = {"conn": "bus:b", "capture": "u_c.u_xr.e_c", "launch": "face flop", "regs_um": [[1.0, 2.0], [3.0, 4.0]], "from_um": [5, 5], "to_um": [9, 9]}
    assert L.kit_order(e_in, t, "in") == ([(1.0, 2.0), (3.0, 4.0)], False)


# ------------------------------------------------------------------------------------------------ bit-map reader
def test_read_bit_map_synthetic():
    bm = synth_bit_map()
    assert bm["xr_inst"] == "u_u_xr" and bm["xr_module"] == "xrsyn"
    dn = bm["lanes"]["leafdn_o0"]
    assert dn["width"] == 300 and dn["source"] == "rtl" and dn["ist_stages"] == 2 and dn["pad"] is None
    assert dn["bits"][0] == [["rb_d", 0, 1]] and dn["bits"][1] == [["rb_d", 1, 1]]            # through the D1 relay u_y_xd_rb
    assert [dn["bits"][b] for b in (2, 3, 4, 5)] == [[["sw_d", i, 0]] for i in range(4)]
    assert dn["bits"][6] == [] and dn["kinds"][6] == "other:capsyn" and dn["kinds"][8] == "const"   # cap core behind a D3 relay; constants
    up = bm["lanes"]["leafup_i0"]
    assert up["bits"][3] == [["e_d", 0, 1]] and up["bits"][7] == [["e_d", 1, 1]] and up["bits"][100] == [["lo_d", 0, 0]]
    assert up["bits"][0] == [] and up["pad"] == {"W": 301, "D": 1}
    # the chain registers u_bin / u_lpad are not relays; u_d1_e is
    assert bm["lanes"]["leafdn_o1"]["bits"][2] == [["sw_d", 2, 0]]


def test_fallback_map_is_marked():
    t, pins = synth_type(), synth_pins()
    bm = L.bit_map_for_type(t, None, pins)
    assert all(v["source"] == "name-order(fallback)" for v in bm["lanes"].values())
    res = L.legs(t, bm, pins, lanes=["leafdn_o0"])
    assert res["summary"]["fallback_rows"] == ["bus:leafdn_o0"] and "FALLBACK" in L.format_report(res)
    bm2 = L.bit_map_for_type(t, None, pins)
    assert json.dumps(bm) == json.dumps(bm2)                                                    # deterministic


# ------------------------------------------------------------------------------------------------ legs on the synthetic type
def test_out_row_hand_values():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    r = L.legs(t, bm, pins, relay_credit=False)["rows"]["bus:leafdn_o0"]
    assert r["reversed"] is False and r["stations"] == [[500.0, 300.0], [500.0, 600.0]] and r["mode"] == "ordered-row"
    # pin -> s0 of group 0 (x 410, y 300): sw_d[0] (400, 110) 10 + 190 = 200; sw_d[3] 185; rb_d[1] (451, 100) 41 + 200 = 241 (direct)
    assert r["hops"][0]["name"] == "pin->s0" and abs(r["hops"][0]["worst_um"] - 241.0) < TOL and r["hops"][0]["worst_bit"] == 1
    assert abs(r["hops"][1]["worst_um"] - 300.0) < TOL                                         # s0 -> s1: 300 in y, same row centre
    rc = L.legs(t, bm, pins, relay_credit=True)["rows"]["bus:leafdn_o0"]
    assert abs(rc["hops"][0]["worst_um"] - 200.0) < TOL and rc["hops"][0]["worst_bit"] == 2    # D1 relay halves the rb_d legs (120.5)
    assert abs(rc["pin_direct_um"] - 241.0) < TOL
    assert r["worst_hop"] == "s0->s1" and abs(r["worst_um"] - 300.0) < TOL


def test_out_row_vs_oracle_and_over_list():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    for stations in ([[500.0, 300.0], [500.0, 600.0]], [[430.0, 250.0], [800.0, 520.0]]):
        t["internal_stations"][0]["regs_um"] = stations
        t["internal_stations"][0]["to_um"] = [500.0, 800.0]
        r = L.legs(t, bm, pins, lanes=["leafdn_o0"])["rows"]["bus:leafdn_o0"]
        want = oracle_hops(t, pins, bm, "leafdn_o0", stations, (400.0, 100.0), "R0")
        for k in ("pin", "inner", "face"):
            assert abs(r["worst_by_kind"][k]["um"] - want[k]) < TOL, (k, stations)
        lim = want["face"] - 1.0
        r2 = L.legs(t, bm, pins, limit=lim, lanes=["leafdn_o0"], detail=True)["rows"]["bus:leafdn_o0"]
        assert r2["n_over"] == sum(1 for v in r2["leg_um"] if v > lim) and r2["n_over"] == len(r2["over"]) and r2["n_over"] > 0
        assert all(o["leg_um"] > lim for o in r2["over"])


def test_in_row_hand_values_and_bound_model():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    r = L.legs(t, bm, pins, lanes=["leafup_i0"], relay_credit=True)["rows"]["bus:leafup_i0"]
    assert r["stations"] == [[500.0, 700.0], [500.0, 400.0]] and not r["reversed"]               # IN rows are used as written
    # s1 -> pin: lo_d[0] (407, 100), bit 100 = group 10: x = 410 + 180 * 10 / 29; relay 0 -> |x - 407| + 300
    assert abs(r["hops"][-1]["worst_um"] - (410 + 1800 / 29.0 - 407.0 + 300.0)) < TOL and r["hops"][-1]["worst_bit"] == 100
    want = oracle_hops(t, pins, bm, "leafup_i0", [(500.0, 700.0), (500.0, 400.0)], (400.0, 100.0), "R0")
    for k in ("pin", "inner", "face"):
        assert abs(r["worst_by_kind"][k]["um"] - want[k]) < TOL, k
    assert any("lane pad D=1 < 2" in w for w in r["warnings"])
    b = L.legs(t, bm, pins, lanes=["leafup_i0"], in_model="bound")["rows"]["bus:leafup_i0"]     # pad D=1 of 2 planned: packed_sites -> site 1 (point)
    assert b["mode"] == "point" and b["stations"] == [[500.0, 400.0]] and b["n_stations"] == 1


def test_point_row_east_face_and_no_row():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    r = L.legs(t, bm, pins, lanes=["leafdn_o1"])["rows"]["bus:leafdn_o1"]
    assert r["mode"] == "point" and r["n_stations"] == 1
    # point (700, 200): pin sw_d[0] (400, 110) -> 300 + 90 = 390; face E x = 1000, window [300, 340] over 41 pins: bit 0 y = 300 + 40 / 41 * 1.0
    assert abs(r["hops"][0]["worst_um"] - max(abs(700 - 400) + abs(200 - (110 + 5 * i)) for i in range(4))) < TOL
    face = max(abs(700 - 1000) + abs(200 - (300 + 40.0 / 41 * (b + 1.0))) for b in range(40))
    assert abs(r["hops"][1]["worst_um"] - face) < TOL
    t["internal_stations"] = [e for e in t["internal_stations"] if e["conn"] != "bus:leafdn_o1"]
    z = L.legs(t, bm, pins, lanes=["leafdn_o1"])["rows"]["bus:leafdn_o1"]
    assert z["mode"] == "no-row" and z["hops"][0]["name"] == "pin->face" and z["worst_um"] > 0


def test_kit_reversal_and_mx_orient():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    t["internal_stations"][0]["to_um"] = [500.0, 760.0]                                           # to_um not on the outline: the kit reverses
    r = L.legs(t, bm, pins, lanes=["leafdn_o0"])["rows"]["bus:leafdn_o0"]
    assert r["reversed"] is True and r["stations"] == [[500.0, 600.0], [500.0, 300.0]]
    g = L.legs(t, bm, pins, lanes=["leafdn_o0"], overrides={"bus:leafdn_o0": {"kit_order_given": True}})["rows"]["bus:leafdn_o0"]
    assert g["reversed"] is False and g["stations"] == [[500.0, 300.0], [500.0, 600.0]]
    t2 = synth_type("MX")                                                                         # MX: sw_d[0] local y 10 -> 60 - 10 = 50 -> abs y 150
    m = L.LegModel(t2, bm, pins, relay_credit=False)
    d = m.row("bus:leafdn_o0")
    want = oracle_hops(t2, pins, bm, "leafdn_o0", [(500.0, 300.0), (500.0, 600.0)], (400.0, 100.0), "MX", credit=False)
    assert abs(d["worst_by_kind"]["pin"]["um"] - want["pin"]) < TOL
    assert abs(m.row("bus:leafdn_o0", xr_orient="R0")["worst_by_kind"]["pin"]["um"] - 241.0) < TOL


def test_frame_flip_equals_die_frame():
    t, pins, bm = synth_type("MX"), synth_pins(), synth_bit_map()
    m = L.LegModel(t, bm, pins)
    die = m.worst_leg_um("bus:leafdn_o0", regs_um=[[500.0, 300.0], [430.0, 600.0]], xr_origin=[420.0, 90.0], kit_order_given=True)
    # canonical frame (y' = H - y, xr box lower-left y' = H - (y + 60))
    can = m.worst_leg_um("bus:leafdn_o0", regs_um=[[500.0, 500.0], [430.0, 200.0]], xr_origin=[420.0, 800.0 - (90.0 + 60.0)], kit_order_given=True, frame_flip=True)
    assert abs(die - can) < TOL


# ------------------------------------------------------------------------------------------------ adapter
def test_worst_leg_um_adapter_matches_row_on_random_inputs():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    L.configure(bm, pins)
    m = L.model_for(t)
    assert L.model_for(t) is m                                                                     # cached: no re-parse, no re-precompute
    rnd = random.Random(7)
    for _ in range(150):
        conn = rnd.choice(["bus:leafdn_o0", "bus:leafup_i0", "bus:leafdn_o1", "leafdn_o0"])
        n = 1 if conn.endswith("o1") else rnd.choice([1, 2, 3, 4])
        regs = [[rnd.uniform(5, 995), rnd.uniform(5, 795)] for _ in range(n)]
        org = [rnd.uniform(300, 600), rnd.uniform(50, 300)]
        ori = rnd.choice(["R0", "MX", "MY", "R180"])
        row = m.row(conn, regs, org, ori)
        for which, ref in (("all", row["worst_um"]), ("pin", row["worst_by_kind"]["pin"]["um"]),
                           ("inner", row["worst_by_kind"]["inner"]["um"]), ("face", row["worst_by_kind"]["face"]["um"])):
            assert abs(L.worst_leg_um(t, conn, regs, org, ori, which=which) - ref) < 2e-3, (conn, regs, which)
    d = L.worst_leg_um(t, "bus:leafdn_o0", detail=True)
    assert set(d) == {"pin", "inner", "face", "worst_um"} and d["worst_um"] == max(d["pin"], d["inner"], d["face"])
    L.configure()


def test_import_safe_and_cli_on_synthetic_files():
    t = synth_type()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "plan.json").write_text(json.dumps({"partition_types": {"syn": t}}))
        (tmp / "pins.json").write_text(json.dumps({"module": "xrsyn", "pins": synth_pins_raw()}))
        (tmp / "rtl").mkdir()
        (tmp / "rtl" / "s81p_syn.sv").write_text(synth_rtl())
        out = tmp / "out.json"
        rc = L.main(["check", str(tmp / "plan.json"), "--type", "syn", "--rtl", str(tmp), "--pins", str(tmp / "pins.json"), "--json", str(out), "--limit", "250", "--strict", "--no-relay-half"])      # --strict needs budgets unless the equal split is asked for
        assert rc == 1                                                                             # bits over 250 um -> strict exit 1
        res = json.loads(out.read_text())
        assert set(res["rows"]) == {"bus:leafdn_o0", "bus:leafup_i0", "bus:leafdn_o1"} and res["limit_um"] == 250.0
        assert res["rows"]["bus:leafdn_o0"]["map_source"] == "rtl" and res["summary"]["fallback_rows"] == []
        assert L.main(["check", str(tmp / "plan.json"), "--type", "syn", "--rtl", str(tmp / "rtl" / "s81p_syn.sv"), "--pins", str(tmp / "pins.json"), "--limit", "9999", "--strict", "--no-relay-half"]) == 0


# ------------------------------------------------------------------------------------------------ validation on live c085
LEG_DATA = os.environ.get("LEG_DATA", "/srv/opentallas-scratch2/claude/PROP-LEG-EXACT/data")    # type dicts cut from c085.plan.json c085ccb76d2e, bound RTL, core pins
PINS_ROOT = os.environ.get("LEG_PINS_ROOT", os.path.join(LEG_DATA, "pins_root"))                # <root>/inputs/core_pins/<core>.json (the sealed c085 tree layout)
C085_SCOPE = os.environ.get("LEG_C085_SCOPE", os.path.join(LEG_DATA, "c085_dsdv_slice_c1x_C__t3.json"))      # {type: dict} cut from c085.plan.json c085ccb76d2e
C085_TYPE = "dsdv_slice_c1x_C__t3"
C085_PINS = os.environ.get("LEG_XR_PINS", os.path.join(PINS_ROOT, "inputs", "core_pins", "ot_s81sl_xrt1_rf1.json"))
C085_RTL = os.environ.get("LEG_C085_RTL", os.path.join(LEG_DATA, "rtl"))              # bound RTL (bind21v6 of c085ccb76d2e)
REVIEWER = {"bus:leafdn_o0": 356.0, "bus:leafdn_o1": 264.0, "bus:leafdn_o2": 587.0, "bus:leafdn_o3": 490.0, "bus:leafdn_o4": 383.0}   # um, kit order, bit-true


def _c085():
    for p in (C085_SCOPE, C085_PINS, os.path.join(C085_RTL, "s81p_dsdv_slice_c1x_C__t3.sv")):
        if not os.path.exists(p):
            skip("live c085 file not reachable: %s" % p)
    t = json.load(open(C085_SCOPE))[C085_TYPE]
    pins = L.XrPins.load(C085_PINS)
    return t, pins, L.bit_map_for_type(t, C085_RTL, pins)


def test_c085_t3_matches_reviewer_leafdn():
    t, pins, bm = _c085()
    res = L.legs(t, bm, pins, lanes=[b for b in bm["lanes"] if b.startswith("leafdn")])
    print("\nc085 t3 leafdn max leg per row (kit order, um):  tool vs reviewer")
    for conn, ref in REVIEWER.items():
        got = res["rows"][conn]["worst_um"]
        print("  %-14s tool %7.1f  reviewer %5.0f  diff %+5.1f%%  (%s, bit %d)" % (conn, got, ref, 100.0 * (got - ref) / ref, res["rows"][conn]["worst_hop"], res["rows"][conn]["worst_bit"]))
        assert abs(got - ref) <= 0.10 * ref, (conn, got, ref)
        assert res["rows"][conn]["map_source"] == "rtl"
    assert res["rows"]["bus:leafdn_o3"]["reversed"] is True                                       # kit reverses o3 (to_um 34.56 um inside the S edge)
    lane = bm["lanes"]["leafdn_o0"]
    assert lane["bits"][0] == [["g_d", 0, 0]] and lane["bits"][158] == [["sw_d", 1024, 0]] and lane["bits"][433] == [["c_d", 0, 0]]
    assert lane["bits"][35] == [["rb_d", 0, 1]]                                                    # rb_d behind its own D1 relay
    assert lane["kinds"][68] == "core" and lane["bits"][68][0][2:] == [3, "u_c.u_cap"] and lane["pad"] is None      # cap core pins, behind a D3 relay


def test_c085_t3_fast_path_equals_row():
    t, pins, bm = _c085()
    m = L.LegModel(t, bm, pins)
    rnd = random.Random(3)
    for bus in m.lanes:
        e = L.merged_entry(t, "bus:" + bus)
        if not e:
            continue
        regs = [[x + rnd.uniform(-60, 60), y + rnd.uniform(-60, 60)] for x, y in e["regs_um"]]
        org = [440.64 + rnd.uniform(-90, 90), 69.12 + rnd.uniform(-40, 40)]
        assert abs(m.worst_leg_um("bus:" + bus, regs, org) - m.row("bus:" + bus, regs, org)["worst_um"]) < 2e-3, bus


# ------------------------------------------------------------------------------------------------ generic cores (no u_xr): synthetic
def leaf_pins_raw():
    return [{"name": "a_d[0]", "x": 0.0, "y": 10.0}, {"name": "a_d[1]", "x": 0.0, "y": 20.0}, {"name": "y_d[0]", "x": 50.0, "y": 0.0},
            {"name": "rst_n", "x": 1.0, "y": 1.0}]


def leaf_type():
    """a leaf-style type: ONE hard core that is not a u_xr (R180), an IN lane through a hold pad + lane pad, an OUT lane with a soft register"""
    bus = lambda n, d: {"name": n, "dir": d, "face": "N", "width": 300, "order": "lsb_low", "window_um": [450.0, 550.0], "layers": ["M7", "M5"]}
    return {"module": "s81p_leafsyn", "outline_um": [1000.0, 800.0],
            "hard_cores": [{"inst": "u_lf.u_core", "module": "coresyn", "origin_um": [600.0, 300.0], "outline_um": [100.0, 80.0], "orient": "R180",
                            "pins_file": "core.json"}],
            "buses": [bus("leafdn_i0", "in"), bus("leafup_o0", "out")],
            "internal_stations": [
                {"conn": "bus:leafdn_i0", "capture": "u_lf.u_core.a_d", "launch": "face bus leafdn_i0", "from_um": [500.0, 800.0], "to_um": [700.0, 365.0],
                 "bits": 2, "regs_um": [[500.0, 700.0], [500.0, 400.0]]},
                {"conn": "bus:leafup_o0", "capture": "u_lf.u_core.y_d", "launch": "face bus leafup_o0", "from_um": [500.0, 800.0], "to_um": [650.0, 380.0],
                 "bits": 1, "regs_um": [[500.0, 700.0], [500.0, 500.0]]}]}


def leaf_rtl():
    return """
module s81p_leafsyn (
    input wire clk,
    input wire rst_n,
    input wire [300:0] leafdn_i0,
    output wire [300:0] leafup_o0
);
    wire [300:0] leafdn_i0_hd;
    wire [299:0] leafdn_i0_b, leafdn_i0_q;
    wire leafdn_i0_eb, leafdn_i0_eq;
    wire [1:0] w_a;
    wire [0:0] w_y;
    wire [299:0] w_Y;
    reg [3:0] g_soft_q;
    ot_dp_hd #(.W(301), .N(3)) u_hdly_leafdn_i0 (.a(leafdn_i0[300:0]), .y(leafdn_i0_hd));
    ot_dp_st #(.W(300)) u_bin_leafdn_i0 (.clk(clk), .rst_n(rst_n), .d(leafdn_i0_hd[299:0]), .ea(leafdn_i0_hd[300]), .q(leafdn_i0_b), .eq(leafdn_i0_eb));
    ot_dp_dly #(.W(301), .D(1)) u_lpad_leafdn_i0 (.clk(clk), .d({leafdn_i0_eb, leafdn_i0_b}), .q({leafdn_i0_eq, leafdn_i0_q}));
    assign w_a = {leafdn_i0_q[9], leafdn_i0_q[5]};
    always @(posedge clk) g_soft_q <= leafdn_i0_q[13:10];
    assign w_Y = {{298{1'b0}}, g_soft_q[0], w_y[0]};
    ot_dp_st #(.W(300)) u_bout_leafup_o0 (.clk(clk), .rst_n(rst_n), .d(w_Y), .ea(rst_n), .q(leafup_o0[299:0]), .eq(leafup_o0[300]));
    coresyn u_u_core (
        .a_d(w_a),
        .y_d(w_y),
        .rst_n(leafdn_i0_q[0]),
        .clk(clk)
    );
endmodule
"""


def leaf_setup():
    t = leaf_type()
    pins = {"u_lf.u_core": L.XrPins(leaf_pins_raw())}
    cores = [{"inst": "u_lf.u_core", "module": "coresyn"}]
    bm = L.read_bit_map(leaf_rtl(), {"leafdn_i0": "in", "leafup_o0": "out"}, cores=cores, default_core=None)
    return t, pins, bm


def test_generic_core_bit_map_hold_pad_soft_reads_and_control_pins():
    t, pins, bm = leaf_setup()
    assert bm["cores"] == {"u_u_core": "u_lf.u_core"} and bm["xr_inst"] is None
    up, dn = bm["lanes"]["leafup_o0"], bm["lanes"]["leafdn_i0"]
    assert up["bits"][0] == [["y_d", 0, 0, "u_lf.u_core"]] and up["kinds"][0] == "core"                 # 4th element: the plan core
    assert up["kinds"][1] == "soft" and up["bits"][1] == [] and up["kinds"][5] == "const"               # soft register, constants
    assert dn["bits"][5] == [["a_d", 0, 0, "u_lf.u_core"]] and dn["bits"][9] == [["a_d", 1, 0, "u_lf.u_core"]]   # through ot_dp_hd, u_bin, u_lpad
    assert [dn["kinds"][b] for b in (10, 11, 12, 13)] == ["soft"] * 4 and dn["kinds"][14] == "none"     # read by a soft register / unread
    assert dn["kinds"][0] == "core" and dn["bits"][0] == [["rst_n", 0, 0, "u_lf.u_core"]]               # reset bit: a control pin
    assert dn["pad"] == {"W": 301, "D": 1}


def test_generic_core_legs_hand_values():
    t, pins, bm = leaf_setup()
    r = L.legs(t, bm, pins)["rows"]
    dn, up = r["bus:leafdn_i0"], r["bus:leafup_o0"]
    # IN lane, plan model: stations as written (500,700) (500,400); a_d[0] (R180: (100, 70) -> abs (700, 370)) of bit 5, a_d[1] (700, 360) of bit 9
    assert dn["stations"] == [[500.0, 700.0], [500.0, 400.0]] and not dn["reversed"] and dn["mode"] == "ordered-row"
    assert abs(dn["hops"][-1]["worst_um"] - 330.0) < TOL and dn["hops"][-1]["worst_bit"] == 9          # |410 - 700| + |400 - 360|
    assert dn["bits_hard_pin"] == 2 and dn["bits_soft_endpoint"] == 4                                  # bits 10..13 -> the row's core end (700, 365)
    soft = abs(410 + 180 / 29.0 - 700.0) + abs(400 - 365.0)                                            # group 1
    assert soft < 330.0 and dn["bits_no_endpoint"] == 300 - 2 - 4                                      # reset bit 0 and unread bits: no endpoint
    b = L.legs(t, bm, pins, in_model="bound")["rows"]["bus:leafdn_i0"]                                 # pad D=1 of 2 stations: one point at planned site 1
    assert b["mode"] == "point" and b["stations"] == [[500.0, 400.0]] and abs(b["hops"][-1]["worst_um"] - (200.0 + 40.0)) < TOL
    # OUT lane (kit-built: no u_ist_ in the RTL; launch 'face bus' -> kit_istations reverses: stage 0 at the leaf side)
    assert up["reversed"] is True and up["stations"] == [[500.0, 500.0], [500.0, 700.0]]
    assert abs(up["hops"][0]["worst_um"] - (abs(410 - 650) + abs(500 - 380))) < TOL                    # y_d[0] (50,0) R180 -> (50,80) -> abs (650,380); soft bit 1 the same
    assert up["bits_hard_pin"] == 1 and up["bits_soft_endpoint"] == 1


def test_generic_core_fast_path_and_core_poses():
    t, pins, bm = leaf_setup()
    m = L.LegModel(t, bm, pins)
    rnd = random.Random(11)
    for _ in range(60):
        conn = rnd.choice(["bus:leafdn_i0", "bus:leafup_o0"])
        regs = [[rnd.uniform(5, 995), rnd.uniform(5, 795)] for _ in range(rnd.choice([1, 2, 3]))]
        poses = {"u_lf.u_core": ([rnd.uniform(300, 800), rnd.uniform(50, 500)], rnd.choice(["R0", "MX", "MY", "R180"]))}
        row = m.row(conn, regs, core_poses=poses)
        for which, ref in (("all", row["worst_um"]), ("pin", row["worst_by_kind"]["pin"]["um"]), ("inner", row["worst_by_kind"]["inner"]["um"]),
                           ("face", row["worst_by_kind"]["face"]["um"])):
            assert abs(m.worst_leg_um(conn, regs, core_poses=poses, which=which) - ref) < 2e-3, (conn, which)


def test_no_u_xr_never_raises_stopiteration_and_errors_are_dedicated():
    t, pins, bm = leaf_setup()
    # xr_origin on a type without u_xr: a dedicated error naming type and reason, not StopIteration
    try:
        L.legs(t, bm, pins, xr_origin=[1.0, 2.0])
        raise AssertionError("expected LeafLegError")
    except L.LeafLegError as e:
        assert e.type_name == "s81p_leafsyn" and "u_xr" in e.reason and e.exit_code == 2 and not isinstance(e, StopIteration)
    # a single XrPins table for a type without u_xr
    try:
        L.LegModel(t, bm, L.XrPins(leaf_pins_raw()))
        raise AssertionError("expected LeafLegError")
    except L.LeafLegError as e:
        assert "u_xr" in e.reason
    # no leaf lane at all -> NoLeafLanes (a LeafLegError with exit code 3); the same type without hard cores
    for hard in (t["hard_cores"], []):
        none = dict(t, buses=[{"name": "x_i0", "dir": "in", "face": "N", "width": 4, "window_um": [1.0, 2.0]}], hard_cores=hard)
        try:
            L.LegModel(none, {}, {})
            raise AssertionError("expected NoLeafLanes")
        except L.NoLeafLanes as e:
            assert isinstance(e, L.LeafLegError) and e.exit_code == 3 and e.type_name == "s81p_leafsyn"
    # leaf buses but no bit map and no fallback (no RTL): LeafLegError listing the lanes, not NoLeafLanes
    nohard = dict(t, hard_cores=[])
    try:
        L.bit_map_for_type(nohard, None, {})
        L.LegModel(nohard, {"lanes": {}}, {})
        raise AssertionError("expected LeafLegError")
    except L.NoLeafLanes:
        raise AssertionError("must be a failure, not 'no leaf lanes'")
    except L.LeafLegError as e:
        assert "leafdn_i0" in e.reason and "leafup_o0" in e.reason
    # an unknown lane / conn
    try:
        L.LegModel(t, bm, pins).row("bus:nope")
        raise AssertionError("expected LeafLegError")
    except L.LeafLegError as e:
        assert e.conn == "bus:nope"


def test_cli_exit_codes_no_leaf_lanes_vs_failure():
    t = leaf_type()
    other = dict(t, buses=[{"name": "x_i0", "dir": "in", "face": "N", "width": 4, "window_um": [1.0, 2.0]}], internal_stations=[])
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "plan.json").write_text(json.dumps({"partition_types": {"leaf": t, "other": other}}))
        (tmp / "core.json").write_text(json.dumps({"module": "coresyn", "pins": leaf_pins_raw()}))
        (tmp / "inputs").mkdir()
        (tmp / "rtl").mkdir()
        (tmp / "rtl" / "s81p_leafsyn.sv").write_text(leaf_rtl())
        (tmp / "inputs" / "core.json").write_text((tmp / "core.json").read_text())
        plan = str(tmp / "plan.json")
        common = ["--pins-root", str(tmp)]
        assert L.main(["check", plan, "--type", "leaf", "--rtl", str(tmp), "--json", str(tmp / "o.json")] + common) == 0
        res = json.loads((tmp / "o.json").read_text())
        assert set(res["rows"]) == {"bus:leafdn_i0", "bus:leafup_o0"} and res["xr"] is None
        assert L.main(["check", plan, "--type", "other", "--rtl", str(tmp)] + common) == 3                    # no leaf lanes here
        assert L.main(["check", plan, "--type", "missing", "--rtl", str(tmp)] + common) == 2                  # failure: type not found
        assert L.main(["check", plan, "--type", "leaf"] + common) == 2                                         # failure: lanes unresolved without RTL
        assert L.main(["check", plan, "--type", "leaf", "--rtl", str(tmp / "nowhere")] + common) == 2         # failure: RTL missing
        assert L.main(["check", plan, "--type", "leaf", "--rtl", str(tmp), "--limit", "10", "--strict"] + common) == 1


# ------------------------------------------------------------------------------------------------ live c085: leaf t12, kv_leaf t3, dsdv regression


def _leaf(tn):
    f, rtl = os.path.join(LEG_DATA, "c085_%s.json" % tn), os.path.join(LEG_DATA, "rtl")
    for p in (f, os.path.join(rtl, "s81p_%s.sv" % tn), PINS_ROOT):
        if not os.path.exists(p):
            skip("live c085 file not reachable: %s" % p)
    t = json.load(open(f))[tn]
    pins = L.resolve_core_pins(t, f, pins_root=PINS_ROOT)
    return t, pins, L.bit_map_for_type(t, rtl, pins)


def test_c085_leaf_t12_lanes_and_numbers():
    t, pins, bm = _leaf("ot_s81sl_leaf__t12")
    assert len(bm["cores"]) == len(t["hard_cores"]) == 27                                    # every hard core matched to its RTL instance
    dn, up = bm["lanes"]["leafdn_i0"], bm["lanes"]["leafup_o0"]
    assert dn["source"] == up["source"] == "rtl" and dn["width"] == 595 and up["width"] == 668 and dn["pad"] == {"W": 596, "D": 2}
    assert dn["bits"][1] == [["g_d", 0, 0, "u_lf.u_vs"]] and dn["bits"][36][0][:3] == ["rb_d", 0, 0]           # through the ot_dp_hd hold pad
    assert up["bits"][0] == [["xf_s", 0, 0, "u_lf.u_vq"]] and up["bits"][660] == [["p_d", 26, 0, "u_lf.u_vn.u_b"]]
    res = L.legs(t, bm, pins, include_ft=True)
    rows = res["rows"]
    assert rows["bus:leafdn_i0"]["mode"] == "per-core-bit-groups" and rows["bus:leafup_o0"]["reversed"] is True
    # regression lock of the model (the kit's own bit-group planner + the true pins; no independent reference exists for leaf types)
    assert abs(rows["bus:leafdn_i0"]["worst_um"] - 561.0) < 0.1 and abs(rows["bus:leafup_o0"]["worst_um"] - 625.4) < 0.1
    b = L.legs(t, bm, pins, in_model="bound")["rows"]["bus:leafdn_i0"]
    assert b["mode"] == "point" and abs(b["worst_um"] - 561.0) < 0.1 and abs(b["worst_by_kind"]["pin"]["um"] - 530.1) < 0.1
    # the pin leg of a hard-pin bit, by hand: vs core g_d[0] (bit 1) is checked against the model's own station sites
    m = L.LegModel(t, bm, pins)
    ln = m.lanes["leafdn_i0"]
    geo = m._geometry(ln, None, None, None, False, None, None, None)
    c = m.cores["u_lf.u_vs"]
    gx, gy = L.orient_point(pins["u_lf.u_vs"].get("g_d", 0), c["orient"], *c["wh"])
    px, py = c["origin"][0] + gx, c["origin"][1] + gy
    sx, sy = m._site(geo, geo["n"] - 1, 1)
    d = m.row("bus:leafdn_i0", detail=True)["leg_um"][1]
    assert d >= abs(sx - px) + abs(sy - py) - TOL
    # ft slots: every slot with a plan site list is judged, the ring bound is reported for slots with a landing band
    assert rows["ft:ft5"]["ring_to_st0_far_um"] >= rows["ft:ft5"]["ring_to_st0_near_um"] > 0
    assert res["summary"]["rows"] == len(rows) == 2 + len(t["ft_slots"])


def test_c085_kv_leaf_t3_ring_to_st0_and_lanes():
    t, pins, bm = _leaf("ot_s81sl_kv_leaf__t3")
    assert "u_lf.u_vq" not in t["hard_cores"] and bm["lanes"]["leafup_o0"]["kinds"].count("other:ot_s81sl_vq") == 278      # vq is soft here
    res = L.legs(t, bm, pins, include_ft=True)
    rows = res["rows"]
    assert rows["bus:leafdn_i0"]["mode"] == "per-core-bit-groups" and abs(rows["bus:leafdn_i0"]["worst_um"] - 524.8) < 0.1
    assert abs(rows["bus:leafup_o0"]["worst_um"] - 316.1) < 0.1 and rows["bus:leafup_o0"]["n_over"] == 0
    assert "ft:ft5" in res["skipped"] and "ft:ft5" not in rows                                  # no regs_um in the plan: reported, not silently dropped
    # ft0 (N -> S, 4 stations, landing band ft0_i): hops and the ring -> st0 bound by hand
    s = t["ft_slots"][0]
    r = rows["ft:ft0"]
    regs = s["regs_um"]
    inner = max(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(regs, regs[1:]))
    assert abs(r["worst_by_kind"]["inner"]["um"] - inner) < TOL
    a, z = s["in_window_um"]
    pitch = (z - a) / (s["width"] + 1)
    face_in = max(abs(a + pitch * (b + 1.0) - regs[0][0]) + abs(t["outline_um"][1] - regs[0][1]) for b in range(s["width"]))
    face_out = max(abs(a + pitch * (b + 1.0) - regs[-1][0]) + abs(regs[-1][1] - 0.0) for b in range(s["width"]))
    assert abs(r["worst_by_kind"]["face"]["um"] - max(face_in, face_out)) < TOL
    rect = t["clock"]["landing_contract"]["bands"]["ft0_i"]["rect_um"]
    near, far = L.rect_dist(regs[0], rect)
    assert abs(r["ring_to_st0_near_um"] - near) < TOL and abs(r["ring_to_st0_far_um"] - far) < TOL
    assert near <= far and r["ring_band_rects"] == [rect]
    # the kv_leaf lane rows used by the leaf pass: worst_leg_um == row on random candidates
    m = L.LegModel(t, bm, pins)
    rnd = random.Random(5)
    for bus in ("leafdn_i0", "leafup_o0"):
        es = L.core_rows(t, "bus:" + bus)
        ent = [dict(e, regs_um=[[x + rnd.uniform(-40, 40), y + rnd.uniform(-40, 40)] for x, y in e["regs_um"]]) for e in es]
        assert abs(m.worst_leg_um("bus:" + bus, entries=ent) - m.row("bus:" + bus, entries=ent)["worst_um"]) < 2e-3


def test_c085_kv_leaf_t2_without_cores_or_rows_is_reported_not_measured():
    t, pins, bm = _leaf("ot_s81sl_kv_leaf__t2")
    assert not t.get("hard_cores") and pins == {}
    res = L.legs(t, bm, pins)
    for conn in ("bus:leafdn_i0", "bus:leafup_o0"):
        r = res["rows"][conn]
        assert r["n_stations"] == 0 and r["bits_hard_pin"] == 0 and r["bits_soft_endpoint"] == 0 and r["worst_um"] == 0.0
        assert any("nothing was judged" in w for w in r["warnings"])                           # 0.0 um is not presented as a measurement


def test_c085_dsdv_numbers_unchanged_by_the_generalisation():
    t, pins, bm = _c085()
    res = L.legs(t, bm, pins, lanes=[b for b in bm["lanes"] if b.startswith("leafdn")])
    want = {"bus:leafdn_o0": 355.9, "bus:leafdn_o1": 263.9, "bus:leafdn_o2": 586.5, "bus:leafdn_o3": 490.0, "bus:leafdn_o4": 383.4}
    for conn, v in want.items():
        assert abs(res["rows"][conn]["worst_um"] - v) < 0.06, (conn, res["rows"][conn]["worst_um"], v)
    # with every hard core an endpoint the cap-core bits are judged too (their D3 relay splits those legs)
    every = L.resolve_core_pins(t, C085_SCOPE, pins_root=PINS_ROOT)
    allc = L.legs(t, bm, every, lanes=["leafdn_o2"], endpoint_cores="all")["rows"]["bus:leafdn_o2"]
    assert allc["worst_um"] >= 586.4 and len(every) > 1


# ------------------------------------------------------------------------------------------------ relay seat weights (relay_mid HALF) and in_model
HALF_BUDGETS = {"relay_mid_half_types": {"dsdv_slice_c1x_C": {"src": "_u_xr$=0.1;_u_eg_u_(gg|nh|nk)$=0.5", "sink": "_u_xr$=0.5"}}}


def test_half_weight_config_parsing_and_precedence():
    lst = L.parse_half_list("_u_xr$=0.1;_u_eg_u_(gg|nh|nk)$=0.5;_u_q$")
    assert [w for _, w in lst] == [0.1, 0.5, 0.5]                                                  # a missing =W defaults to 0.5 (rm_half_list)
    assert L.half_w(lst, "u_u_s_2S_u_lp_u_xr") == 0.1 and L.half_w(lst, "u_x_u_eg_u_nh") == 0.5 and L.half_w(lst, "u_u_cap") == 1.0
    assert L.half_w(L.parse_half_list("_u_xr$=0.5;_u_xr$=0.1"), "a_u_xr") == 0.1                       # the smallest matching weight wins
    for bad in ("_u_xr$=0", "_u_xr$=1.5"):
        try:
            L.parse_half_list(bad)
            raise AssertionError("accepted " + bad)
        except ValueError:
            pass
    cfg = L.half_config(HALF_BUDGETS, "dsdv_slice_c1x_C__t3")                                         # type or unsplit base name
    assert cfg["from"] == "budgets.relay_mid_half_types[dsdv_slice_c1x_C]" and [w for _, w in cfg["src"]] == [0.1, 0.5] and [w for _, w in cfg["sink"]] == [0.5]
    assert L.half_config(HALF_BUDGETS, "dsdv_slice_iq_C__t1")["from"] is None                         # no entry: weights 1.0 (equal split)
    wide = {"relay_mid_half": {"src": "_u_zz$"}, "relay_mid_half_types": {"t": {"sink": "_u_k$=0.2"}}}
    assert L.half_config(wide, "x")["spec"] == {"src": "_u_zz$", "sink": None} and L.half_config(wide, "t")["spec"] == {"src": None, "sink": "_u_k$=0.2"}


def test_relay_half_weights_hand_values_synthetic():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    half = L.legs(t, bm, pins, budgets=HALF_BUDGETS, plan_type="dsdv_slice_c1x_C__t3")["rows"]
    eq = L.legs(t, bm, pins)["rows"]
    # OUT lane: rb_d[1] (451, 100) is a SOURCE pin behind one D1 relay: direct 241 to (410, 300); full hop = 241 / (1 + 0.1), the pin hop 0.1 x that
    bp = half["bus:leafdn_o0"]["by_port"]["rb_d"]
    assert abs(bp["direct_um"] - 241.0) < TOL and abs(bp["leg_um"] - 241.0 / 1.1) < TOL and bp["relay"] == 1 and abs(bp["divisor"] - 1.1) < 1e-3
    assert abs(eq["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - 120.5) < TOL                         # without budgets: the equal split
    assert abs(half["bus:leafdn_o0"]["by_port"]["sw_d"]["leg_um"] - 200.0) < TOL                       # no relay: the direct leg
    # IN lane: e_d[0] (400, 140) is a SINK pin behind the u_d1 relay: direct 270 from (410, 400); full hop = 270 / (1 + 0.5), the pin hop half of it
    bp = half["bus:leafup_i0"]["by_port"]["e_d"]
    assert abs(bp["direct_um"] - 270.0) < TOL and abs(bp["leg_um"] - 180.0) < TOL and abs(bp["divisor"] - 1.5) < 1e-3
    assert abs(bp["direct_um"] / bp["divisor"] * 0.5 - 90.0) < TOL                                       # the half hop next to the pin
    assert abs(half["bus:leafup_i0"]["by_port"]["lo_d"]["leg_um"] - (410 + 1800 / 29.0 - 407.0 + 300.0)) < TOL
    # switches: relay_half=False / budgets of another type / relay_credit=False
    for kw, want in (({"budgets": HALF_BUDGETS, "plan_type": "dsdv_slice_c1x_C__t3", "relay_half": False}, 120.5), ({"budgets": HALF_BUDGETS, "plan_type": "other"}, 120.5),
                     ({"budgets": HALF_BUDGETS, "plan_type": "dsdv_slice_c1x_C__t3", "relay_credit": False}, 241.0)):
        assert abs(L.legs(t, bm, pins, **kw)["rows"]["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - want) < TOL, kw
    res = L.legs(t, bm, pins, budgets=HALF_BUDGETS, plan_type="dsdv_slice_c1x_C__t3")
    rm = res["relay_model"]
    assert rm["half"] is True and rm["source"] == "budgets.relay_mid_half_types[dsdv_slice_c1x_C]" and rm["in_model"] == "plan" and rm["fallback"] is False
    assert rm["text"].startswith("half weights src") and "relayed pin legs: rb_d" in L.format_report(res)


def test_relay_half_fast_path_equals_row_and_cli_reads_plan_budgets():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    m = L.LegModel(t, bm, pins, budgets=HALF_BUDGETS, plan_type="dsdv_slice_c1x_C__t3")
    rnd = random.Random(21)
    for _ in range(80):
        conn = rnd.choice(["bus:leafdn_o0", "bus:leafup_i0"])
        regs = [[rnd.uniform(5, 995), rnd.uniform(5, 795)] for _ in range(rnd.choice([1, 2, 3]))]
        org, ori = [rnd.uniform(300, 600), rnd.uniform(50, 300)], rnd.choice(["R0", "MX", "MY", "R180"])
        row = m.row(conn, regs, org, ori)
        assert abs(m.worst_leg_um(conn, regs, org, ori) - row["worst_um"]) < 2e-3
        assert abs(m.worst_leg_um(conn, regs, org, ori, which="pin") - row["worst_by_kind"]["pin"]["um"]) < 2e-3
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "plan.json").write_text(json.dumps({"budgets": HALF_BUDGETS, "partition_types": {"dsdv_slice_c1x_C__t3": dict(t, module="s81p_syn")}}))
        (tmp / "pins.json").write_text(json.dumps({"module": "xrsyn", "pins": synth_pins_raw()}))
        (tmp / "rtl").mkdir()
        (tmp / "rtl" / "s81p_syn.sv").write_text(synth_rtl())
        base = ["check", str(tmp / "plan.json"), "--type", "dsdv_slice_c1x_C__t3", "--rtl", str(tmp), "--pins", str(tmp / "pins.json")]
        assert L.main(base + ["--json", str(tmp / "a.json")]) == 0
        assert L.main(base + ["--json", str(tmp / "b.json"), "--no-relay-half"]) == 0
        a, b = json.loads((tmp / "a.json").read_text()), json.loads((tmp / "b.json").read_text())
        assert a["relay_model"]["half"] is True and b["relay_model"]["source"] == "equal-split(relay_half=False)" and b["relay_model"]["half"] is False
        assert abs(a["rows"]["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - 241.0 / 1.1) < TOL and abs(b["rows"]["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - 120.5) < TOL


def test_in_model_keyword_on_model_and_adapter():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    conn, regs = "bus:leafup_i0", [[500.0, 700.0], [500.0, 400.0]]
    plan = L.LegModel(t, bm, pins).worst_leg_um(conn, regs)
    bound = L.LegModel(t, bm, pins).worst_leg_um(conn, regs, in_model="bound")                         # per call
    default_bound = L.LegModel(t, bm, pins, in_model="bound").worst_leg_um(conn, regs)                 # model default
    assert abs(bound - default_bound) < 1e-9 and abs(plan - 365.069) < TOL and abs(bound - 449.668) < TOL    # pad D=1 of 2: one point register at (500, 400), face leg 400 + x
    row = L.legs(t, bm, pins, in_model="bound", lanes=["leafup_i0"])["rows"][conn]
    assert abs(row["worst_um"] - bound) < TOL and row["mode"] == "point" and row["n_stations"] == 1
    assert abs(L.legs(t, bm, pins, lanes=["leafup_i0"])["rows"][conn]["worst_um"] - plan) < TOL
    L.configure(bm, pins)                                                                              # the generator adapter
    try:
        assert abs(L.worst_leg_um(t, conn, regs) - plan) < 2e-3
        assert abs(L.worst_leg_um(t, conn, regs, in_model="bound") - bound) < 2e-3
        assert abs(L.worst_leg_um(t, conn, regs, in_model="plan") - plan) < 2e-3
        assert L.model_for(t, in_model="bound").in_model == "bound"                                    # model_for forwards it too
        L.configure(bm, pins, in_model="bound")
        assert abs(L.worst_leg_um(t, conn, regs) - bound) < 2e-3
    finally:
        L.configure()
    for call in (lambda: L.LegModel(t, bm, pins, in_model="pessimistic"), lambda: L.LegModel(t, bm, pins).worst_leg_um(conn, regs, in_model="x"),
                 lambda: L.LegModel(t, bm, pins).row(conn, in_model="x")):
        try:
            call()
            raise AssertionError("bad in_model accepted")
        except L.LeafLegError as e:
            assert "in_model" in e.reason and e.exit_code == 2


def _v19a():
    f, b = os.path.join(LEG_DATA, "v19a_dsdv_slice_c1x_C__t3.json"), os.path.join(LEG_DATA, "v19a_budgets_relay.json")
    for p in (f, b, os.path.join(LEG_DATA, "c085_budgets_relay.json")):
        if not os.path.exists(p):
            skip("live file not reachable: %s" % p)
    t = json.load(open(f))[C085_TYPE]
    pins = L.resolve_core_pins(t, f, pins_root=PINS_ROOT, only={L.default_core_of(t)})
    return t, json.load(open(b)), pins, L.bit_map_for_type(t, C085_RTL, pins)      # the c085 bound RTL: a re-floor keeps the lane widths and the bit map


def test_c085_v19a_relay_half_numbers_match_the_reviewer():
    t, bud, pins, bm = _v19a()
    rows = L.legs(t, bm, pins, type_name=C085_TYPE, budgets=bud)["rows"]
    rb = lambda conn: (max(rows[conn]["by_port"][k]["direct_um"] for k in ("rb_d", "rb_v")), max(rows[conn]["by_port"][k]["leg_um"] for k in ("rb_d", "rb_v")))
    for conn, direct, full in (("bus:leafdn_o0", 481.0, 437.0), ("bus:leafdn_o2", 453.6, 412.0)):             # reviewer, plan v19a t3: rb_d / rb_v behind u_y_xd_*
        d, f = rb(conn)
        assert abs(d - direct) < 0.1 and abs(f - full) < 0.5, (conn, d, f)
        assert abs(f - d / 1.1) < TOL                                                                         # source weight 0.1: full hop = L / (1 + 0.1)
    p = rows["bus:leafup_i1"]["by_port"]["p_d"]                                                               # reviewer: 604.0 direct -> 402.7 full + 201.3 half
    assert abs(p["direct_um"] - 604.0) < 0.1 and abs(p["leg_um"] - 402.7) < 0.1 and abs(p["leg_um"] * 0.5 - 201.3) < 0.1 and abs(p["divisor"] - 1.5) < 1e-3
    assert abs(rows["bus:leafup_i1"]["worst_um"] - 402.7) < 0.1                                               # and it is the row's worst leg: just under 405
    eq = L.legs(t, bm, pins, type_name=C085_TYPE)["rows"]                                                     # equal split on the same plan: the old, smaller numbers
    assert abs(eq["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - 481.0 / 2) < 0.1


def test_c085_relay_half_shift_vs_equal_split_is_explained():
    t, pins, bm = _c085()
    bud = json.load(open(os.path.join(LEG_DATA, "c085_budgets_relay.json"))) if os.path.exists(os.path.join(LEG_DATA, "c085_budgets_relay.json")) else skip("no c085 budgets")
    lanes = [b for b in bm["lanes"] if b.startswith("leafdn")]
    eq = L.legs(t, bm, pins, lanes=lanes)["rows"]                                                              # the regression numbers
    hf = L.legs(t, bm, pins, lanes=lanes, budgets=bud, type_name=C085_TYPE)["rows"]
    want_eq = {"bus:leafdn_o0": 355.9, "bus:leafdn_o1": 263.9, "bus:leafdn_o2": 586.5, "bus:leafdn_o3": 490.0, "bus:leafdn_o4": 383.4}
    want_hf = {"bus:leafdn_o0": 355.9, "bus:leafdn_o1": 404.3, "bus:leafdn_o2": 681.2, "bus:leafdn_o3": 490.0, "bus:leafdn_o4": 383.4}
    for conn in want_eq:
        assert abs(eq[conn]["worst_um"] - want_eq[conn]) < 0.06, conn
        assert abs(hf[conn]["worst_um"] - want_hf[conn]) < 0.06, conn
    # o0 / o3 / o4 do not move (their worst leg is a non-relayed pin or the face hop); o1 / o2 move because the rb_d relay now sits 0.1 hop from the xr pin
    for conn in ("bus:leafdn_o1", "bus:leafdn_o2"):
        assert abs(hf[conn]["worst_um"] - hf[conn]["by_port"]["rb_d"]["leg_um"]) < TOL and abs(hf[conn]["by_port"]["rb_d"]["divisor"] - 1.1) < 1e-3
        assert abs(eq[conn]["by_port"]["rb_d"]["divisor"] - 2.0) < 1e-3                                       # the equal split had halved the same leg


# ------------------------------------------------------------------------------------------------ MODEL-FALLBACK: missing budgets are never silent
def _legs_recording(*a, **k):
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        return L.legs(*a, **k), [str(x.message) for x in w if issubclass(x.category, RuntimeWarning)]


def test_missing_budgets_is_a_loud_model_fallback():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    res, wl = _legs_recording(t, bm, pins)                                                     # no budgets: the equal split, but loud
    rows, rm = res["rows"], res["relay_model"]
    assert rm["source"] == "equal-split(fallback)" and rm["half"] is False and rm["fallback"] is True and rm["in_model"] == "plan"
    assert res["model"]["fallback"] is True and res["model"]["fallback_rows"] == ["bus:leafdn_o0", "bus:leafup_i0"] and res["model"]["budgets"] == "none"
    assert len(wl) == 1 and wl[0].find("MODEL-FALLBACK") >= 0 and "bus:leafdn_o0" in wl[0]                      # RuntimeWarning for the generator adapter
    for conn in ("bus:leafdn_o0", "bus:leafup_i0"):                                                              # every row with relayed pins
        assert rows[conn]["warnings"][0].startswith("MODEL-FALLBACK") and rows[conn]["model_fallback"] is True
    assert rows["bus:leafdn_o1"]["model_fallback"] is False and not any("MODEL-FALLBACK" in w for w in rows["bus:leafdn_o1"]["warnings"])   # no relay: unaffected
    assert abs(rows["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - 120.5) < TOL                                # the equal-split numbers
    assert "MODEL-FALLBACK" in L.format_report(res)
    # budgets without any relay_mid_half key are a fallback too; budgets that name no entry for the type are the kit's own equal hops
    res2, wl2 = _legs_recording(t, bm, pins, budgets={"core_pin_relay": True}, plan_type="x")
    assert res2["relay_model"]["fallback"] is True and len(wl2) == 1
    res3, wl3 = _legs_recording(t, bm, pins, budgets=HALF_BUDGETS, plan_type="dsdv_slice_iq_C__t9")
    assert res3["relay_model"]["fallback"] is False and res3["relay_model"]["half"] is False and not wl3
    assert res3["relay_model"]["source"].startswith("equal-split(budgets have no relay_mid_half entry for dsdv_slice_iq_C__t9")
    assert abs(res3["rows"]["bus:leafdn_o0"]["by_port"]["rb_d"]["leg_um"] - 120.5) < TOL
    # asking for the equal split / the direct leg on purpose is silent and recorded
    for kw, src in (({"relay_half": False}, "equal-split(relay_half=False)"), ({"relay_credit": False}, "direct(no relay credit)")):
        r, w = _legs_recording(t, bm, pins, **kw)
        assert r["relay_model"]["source"] == src and r["relay_model"]["fallback"] is False and not w and not r["model"]["fallback"]
    # with budgets: the source is recorded, nothing falls back
    r, w = _legs_recording(t, bm, pins, budgets=HALF_BUDGETS, plan_type="dsdv_slice_c1x_C__t3")
    assert r["relay_model"]["source"] == "budgets.relay_mid_half_types[dsdv_slice_c1x_C]" and r["model"]["fallback"] is False and r["model"]["budgets"] == "given" and not w
    assert not any(x["model_fallback"] for x in r["rows"].values())
    # a lane set without relayed pins needs no budgets at all
    r, w = _legs_recording(t, bm, pins, lanes=["leafdn_o1"], require_budgets=True)
    assert r["model"]["fallback"] is False and not w


def test_require_budgets_raises_instead_of_falling_back():
    t, pins, bm = synth_type(), synth_pins(), synth_bit_map()
    for call in (lambda: L.legs(t, bm, pins, require_budgets=True), lambda: L.LegModel(t, bm, pins, require_budgets=True),
                 lambda: L.configure(bm, pins, require_budgets=True) or L.worst_leg_um(t, "bus:leafdn_o0")):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                call()
            raise AssertionError("expected LeafLegError")
        except L.LeafLegError as e:
            assert "MODEL-FALLBACK" in e.reason and e.exit_code == 2 and e.type_name == "s81p_syn"
        finally:
            L.configure()
    ok = L.legs(t, bm, pins, require_budgets=True, budgets=HALF_BUDGETS, plan_type="dsdv_slice_c1x_C__t3")                      # with budgets: fine
    assert ok["model"]["fallback"] is False


def test_cli_scoped_file_without_budgets_says_so_and_strict_requires_budgets():
    t = synth_type()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "scoped.json").write_text(json.dumps({"types": {"dsdv_slice_c1x_C__t3": t}}))
        (tmp / "full.json").write_text(json.dumps({"partition_types": {"dsdv_slice_c1x_C__t3": t}}))
        (tmp / "fullb.json").write_text(json.dumps({"partition_types": {"dsdv_slice_c1x_C__t3": t}, "budgets": HALF_BUDGETS}))
        (tmp / "bud.json").write_text(json.dumps(HALF_BUDGETS))
        (tmp / "pins.json").write_text(json.dumps({"module": "xrsyn", "pins": synth_pins_raw()}))
        (tmp / "rtl").mkdir()
        (tmp / "rtl" / "s81p_syn.sv").write_text(synth_rtl())
        for plan in ("scoped.json", "full.json"):
            info = {}
            L.load_plan_type(str(tmp / plan), "dsdv_slice_c1x_C__t3", info)
            assert info["budgets_note"].startswith("NONE:") and "no top-level budgets" in info["budgets_note"] and ("scoped file" in info["budgets_note"]) == (plan == "scoped.json")
        info = {}
        L.load_plan_type(str(tmp / "fullb.json"), "dsdv_slice_c1x_C__t3", info)
        assert info["budgets_note"].startswith("plan file")

        def run(plan, *extra):
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                rc = L.main(["check", str(tmp / plan), "--type", "dsdv_slice_c1x_C__t3", "--rtl", str(tmp), "--pins", str(tmp / "pins.json"), "--json", str(tmp / "o.json")] + list(extra))
            return rc, err.getvalue()
        rc, err = run("scoped.json")                                                                        # scoped file, no budgets: loud, still computed
        out = json.loads((tmp / "o.json").read_text())
        assert rc == 0 and "NOTE NONE: scoped file" in err and "MODEL-FALLBACK" in err
        assert out["relay_model"]["source"] == "equal-split(fallback)" and out["model"]["fallback"] is True and out["model"]["budgets"].startswith("NONE:")
        assert all("MODEL-FALLBACK" in out["rows"][c]["warnings"][0] for c in out["model"]["fallback_rows"])
        rc, err = run("scoped.json", "--require-budgets")
        assert rc == 2 and "MODEL-FALLBACK" in err
        rc, err = run("scoped.json", "--strict", "--limit", "9999")                                           # --strict implies --require-budgets
        assert rc == 2 and "require_budgets" in err
        rc, err = run("scoped.json", "--budgets", str(tmp / "bud.json"), "--strict", "--limit", "9999")        # budgets by file: fine
        out = json.loads((tmp / "o.json").read_text())
        assert rc == 0 and "MODEL-FALLBACK" not in err and out["relay_model"]["half"] is True and out["model"]["budgets"] == "--budgets %s" % (tmp / "bud.json")
        rc, err = run("fullb.json", "--strict", "--limit", "9999")                                            # the plan's own budgets
        out = json.loads((tmp / "o.json").read_text())
        assert rc == 0 and out["relay_model"]["source"] == "budgets.relay_mid_half_types[dsdv_slice_c1x_C]" and out["model"]["budgets"].startswith("plan file")
        rc, err = run("scoped.json", "--no-relay-half")                                                       # equal split on purpose: no NOTE, no fallback
        assert rc == 0 and "MODEL-FALLBACK" not in err and "NOTE" not in err


def test_c085_t3_over_405_counts_with_and_without_budgets():
    t, pins, bm = _c085()
    bud = json.load(open(os.path.join(LEG_DATA, "c085_budgets_relay.json"))) if os.path.exists(os.path.join(LEG_DATA, "c085_budgets_relay.json")) else skip("no c085 budgets")
    lanes = [b for b in bm["lanes"]]
    full, wl = _legs_recording(t, bm, pins, lanes=lanes, type_name=C085_TYPE, budgets=bud)
    assert full["relay_model"]["source"] == "budgets.relay_mid_half_types[dsdv_slice_c1x_C]" and not wl
    assert full["summary"]["n_over_total"] == 1099                                                               # 10 lane rows, half-face relay model
    assert [round(full["rows"]["bus:leafdn_o%d" % i]["worst_um"], 1) for i in range(5)] == [355.9, 404.3, 681.2, 490.0, 383.4]
    eq, wl = _legs_recording(t, bm, pins, lanes=lanes, type_name=C085_TYPE)                                      # no budgets: loud equal split
    assert eq["summary"]["n_over_total"] == 1066 and eq["model"]["fallback"] is True and len(wl) == 1
    assert [round(eq["rows"]["bus:leafdn_o%d" % i]["worst_um"], 1) for i in range(5)] == [355.9, 263.9, 586.5, 490.0, 383.4]


if __name__ == "__main__":
    import traceback
    ran = failed = skipped = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                ran += 1
                print("PASS", name)
            except _Skip as e:
                skipped += 1
                print("SKIP", name, "-", e)
            except Exception:                                                                       # noqa: BLE001
                failed += 1
                traceback.print_exc()
                print("FAIL", name)
    print("%d passed, %d failed, %d skipped" % (ran, failed, skipped))
    sys.exit(1 if failed else 0)
