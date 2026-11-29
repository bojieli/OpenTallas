"""Tests of tools/die_plan/leaf_leg_exact.py (PROP-LEG-EXACT 11-28).

1. a tiny synthetic type (outline 1000 x 800, xr 100 x 60 at (400, 100)) with hand-computed legs and an independent brute-force oracle;
2. the bit-map reader on a synthetic bound RTL (relays, other cores, constants, lane pad);
3. the kit row model against the kit's own code (kit_istations.ordered_station_row, native_istations.source_entries) when importable;
4. the fast worst_leg_um against the per-bit row() on random inputs;
5. the validation against the independent reviewer's bit-true c085 numbers (dsdv_slice_c1x_C__t3 leafdn rows) when the live files are reachable.
Runs under pytest and standalone: python3 -I test_leaf_leg_exact.py
"""
import json
import os
import random
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_leg_exact as L  # noqa: E402

TOL = 6e-4                               # row fields are rounded to 3 decimals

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
        rc = L.main(["check", str(tmp / "plan.json"), "--type", "syn", "--rtl", str(tmp), "--pins", str(tmp / "pins.json"), "--json", str(out), "--limit", "250", "--strict"])
        assert rc == 1                                                                             # bits over 250 um -> strict exit 1
        res = json.loads(out.read_text())
        assert set(res["rows"]) == {"bus:leafdn_o0", "bus:leafup_i0", "bus:leafdn_o1"} and res["limit_um"] == 250.0
        assert res["rows"]["bus:leafdn_o0"]["map_source"] == "rtl" and res["summary"]["fallback_rows"] == []
        assert L.main(["check", str(tmp / "plan.json"), "--type", "syn", "--rtl", str(tmp / "rtl" / "s81p_syn.sv"), "--pins", str(tmp / "pins.json"), "--limit", "9999", "--strict"]) == 0


# ------------------------------------------------------------------------------------------------ validation on live c085
C085_SCOPE = os.environ.get("LEG_C085_SCOPE", "/srv/opentallas-scratch2/claude/s81-int-r3-xr2/c085-scope.json")      # scoped copy of c085.plan.json c085ccb76d2e
C085_TYPE = "dsdv_slice_c1x_C__t3"
C085_PINS = os.environ.get("LEG_XR_PINS", "/srv/opentallas-scratch2/claude/S81-INT-R3-SETTLE/fork_c085/physical/die_plan/s81/inputs/core_pins/ot_s81sl_xrt1_rf1.json")
C085_RTL = os.environ.get("LEG_C085_RTL", "/srv/opentallas-scratch2/claude/s81-allfix-int/compose/c10b_r7_lpad_1125/r11_pineol_die_bind_1125/cut2100/int-r2-cut2100/bind21v6")
REVIEWER = {"bus:leafdn_o0": 356.0, "bus:leafdn_o1": 264.0, "bus:leafdn_o2": 587.0, "bus:leafdn_o3": 490.0, "bus:leafdn_o4": 383.0}   # um, kit order, bit-true


def _c085():
    for p in (C085_SCOPE, C085_PINS, C085_RTL):
        if not os.path.exists(p):
            skip("live c085 file not reachable: %s" % p)
    t = json.load(open(C085_SCOPE))["types"][C085_TYPE]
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
    assert lane["kinds"][68].startswith("other:") and lane["pad"] is None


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
