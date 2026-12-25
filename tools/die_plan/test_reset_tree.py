"""OWNER RESET RULE 10-24 (tools/die_plan/reset_tree.py): one root synchroniser per die region, synchronous relays every
<= 405 um, equal depth to every tap.   python3 -m pytest -q tools/die_plan/test_reset_tree.py"""
import copy
import pytest
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reset_tree as RT  # noqa: E402
import schema  # noqa: E402
import cbc_rules as CBC  # noqa: E402  CBC rule 4 reset hop cap

TINY = json.loads((HERE / "examples" / "tiny_plan.json").read_text())
PAIR = json.loads((HERE / "examples" / "s81_pair" / "s81_pair_plan.json").read_text())


def piped(raw, **kw):
    raw = copy.deepcopy(raw)
    raw.setdefault("reset", {}).update(release="pipelined", **kw)
    assert schema.validate(raw) == []
    return raw


def _hops_ok(T, reach=405.0):
    xy = {r["q"]: r["xy"] for r in T["relays"]}
    root_net = next(r["d"] for r in T["relays"] if r["d"].endswith("rst_root_n"))
    xy[root_net] = T["root"]
    return max(RT._man(xy[r["d"]], r["xy"]) for r in T["relays"]) <= reach


def test_build_equal_depth_reach_and_shared_pads():
    taps = [(f"t{i}", 200.0 + 400.0 * (i % 5), 200.0 + 400.0 * (i // 5)) for i in range(25)]
    T = RT.build(taps, (10.0, 10.0))
    assert RT.verify(T) == [] and _hops_ok(T)
    assert T["depth"] == T["own_depth"] and T["max_hop_um"] <= 405.0 - RT.MARGIN_UM + 1e-6
    # padded to a deeper contract: every tap still at exactly that depth, pads shared high in the tree
    T2 = RT.build(taps, (10.0, 10.0), depth=T["depth"] + 4)
    assert RT.verify(T2) == [] and T2["depth"] == T["depth"] + 4
    per_leaf = sum(T2["depth"] - d for d in T2["tap_depth"].values())
    assert T2["n_pad"] < per_leaf


def test_build_routes_relays_around_a_macro():
    """a 900 um macro on the straight line: no relay inside it, every hop <= 405 um (grid fallback)."""
    boxes = [(150.0, -10.0, 1050.0, 900.0)]
    taps = [("a", 50.0, 400.0), ("b", 1150.0, 400.0)]
    T = RT.build(taps, (50.0, 380.0), boxes=boxes, box_out=(0.0, 0.0, 1200.0, 1000.0))
    assert RT.verify(T) == [] and _hops_ok(T)
    for r in T["relays"]:
        x, y = r["xy"]
        assert not (150.0 < x < 1050.0 and -10.0 < y < 900.0), r
    assert T["topology"] == "grid"


def test_build_routes_hops_around_a_wall():
    """CLOCK-RESET 10-25 (S81 col_h9_r1 u_rrl_73 -> 74, TT -247.6 in the PROTO probe): a core closed through the top
    signal layer (a WALL) on the straight root -> tap line.  Without walls the planned hop crosses it (the kit then
    detours ~2x); with walls every hop has a wall-free L route, at the same reach."""
    wall = (100.0, 150.0, 500.0, 300.0)
    boxes = [(wall[0] - RT.CLEAR_UM, wall[1] - RT.CLEAR_UM, wall[2] + RT.CLEAR_UM, wall[3] + RT.CLEAR_UM)]
    taps = [("a", 300.0, 340.0)]
    box_out = (0.0, 0.0, 700.0, 500.0)
    T0 = RT.build(taps, (300.0, 50.0), boxes=boxes, box_out=box_out)
    xy0 = dict({r["q"]: r["xy"] for r in T0["relays"]}, **{"rst_root_n": T0["root"]})
    assert any(not RT._lfree(xy0[r["d"]], r["xy"], [wall]) for r in T0["relays"])     # the old plan crosses the wall
    T = RT.build(taps, (300.0, 50.0), boxes=boxes, box_out=box_out, walls=[wall])
    assert RT.verify(T) == [] and _hops_ok(T) and T["topology"] == "grid"
    xy = dict({r["q"]: r["xy"] for r in T["relays"]}, **{"rst_root_n": T["root"]})
    assert all(RT._lfree(xy[r["d"]], r["xy"], [wall]) for r in T["relays"])
    # a wall with no way around inside the outline fails closed
    try:
        RT.build(taps, (300.0, 50.0), boxes=[(-5.0, 145.0, 705.0, 305.0)], box_out=box_out,
                 walls=[(-10.0, 150.0, 710.0, 300.0)])
    except RT.ResetError:
        pass
    else:
        raise AssertionError("walled hop accepted")


def test_plan_trees_and_g0():
    P = schema.Plan(piped(PAIR))
    K = RT.part_depth(P)
    for tn in P.types:
        T = RT.for_type(P, tn)
        assert T["entry"] == "relayed" and T["depth"] == K and RT.verify(T) == []
        assert RT.release_clocks(T) == 1 + K
    e, w, info = RT.check(P)
    assert e == [] and len(w) == 1 and "DECISION 13" in w[0] and info["part_depth_K"] == K   # superseded mode
    r = info["regions"][0]
    assert r["members"] == 2 and r["release_clocks"] == 2 + r["die_depth_E"] + 1 + K
    # a counted plan is flagged (warning) but not failed
    e, w, info = RT.check(schema.Plan(copy.deepcopy(PAIR)))
    assert e == [] and len(w) == 1 and "OWNER RESET RULE" in w[0]
    # an impossible contract is an error
    e, _, _ = RT.check(schema.Plan(piped(PAIR, part_depth=1)))
    assert e and "part_depth" in e[0]


def test_g0_check_reports_reset_rule():
    import check
    R, summ = check.run(piped(TINY))
    assert not [i for i in R.errors() if i["check"] == "reset"]
    assert summ["reset"]["release"] == "pipelined" and summ["reset"]["part_depth_K"] >= 1
    R, summ = check.run(copy.deepcopy(TINY))
    assert any(i["check"] == "reset" for i in R.items) and not [i for i in R.errors() if i["check"] == "reset"]


def test_gen_rtl_pipelined_partition_and_die_top():
    import gen_rtl
    raw = piped(PAIR)
    P = schema.Plan(raw)
    with tempfile.TemporaryDirectory() as d:
        gen_rtl.write_rtl(copy.deepcopy(raw), d)
        v = (Path(d) / f"{P.types['fa']['module']}.sv").read_text()
        assert "ot_dp_rsync" not in v and "u_rst_sync" not in v and "u_rst_root" not in v
        assert "ot_dp_rrelay u_rst_in (.clk(clk), .d(arst_n), .q(rst_root_n));" in v
        n = len(schema.tap_grid(P, "fa"))
        assert all(re.search(rf"\.q\(rst_n_t{i}\)\);", v) for i in range(n))
        assert f"wire rst_n = rst_n_t{RT.leaf_tap(P, 'fa')};" in v
        top = (Path(d) / f"{P.name}_top.sv").read_text()
        assert top.count("ot_dp_rsync_s2 die0_u_rst_root (.clk(clk), .async_rst_n(rst_n)") == 1
        assert re.search(r"\.arst_n\(die0_rst_n_t\d+\)", top) and ".arst_n(rst_n)" not in top
        cells = Path(d) / "ot_dp_cells.sv"
        if shutil.which("yosys"):
            t = Path(d) / "t.sv"
            t.write_text("module t(input wire clk, input wire a, output wire y0, output wire y1);\n"
                         "  ot_dp_rrelay u0(.clk(clk), .d(a), .q(y0));\n"
                         "  ot_dp_rrelay u1(.clk(clk), .d(a), .q(y1));\nendmodule\n")
            r = subprocess.run(["yosys", "-p", f"read_verilog -sv {cells} {t}; synth -top t; stat"],
                               capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
            assert re.search(r"(?m)^\s*(?:ot_dp_rrelay\s+2|2\s+ot_dp_rrelay)\s*$", r.stdout), r.stdout        # identical relays are NOT merged


def test_tiny_die_releases_every_tap_on_one_cycle():
    """simulate the generated tiny die: every tap of every partition releases on cycle N + E + 1 + K after rst_n, and
    asserts (synchronously) by the same depth."""
    import gen_rtl
    if not shutil.which("iverilog"):
        return
    root = HERE.parent.parent
    raw = piped(TINY)
    P = schema.Plan(raw)
    info = RT.die_summary(P)
    want = info["regions"][0]["release_clocks"]
    nets = []
    for part, p in P.parts.items():
        for i in range(len(schema.tap_grid(P, p["type"]))):
            nets.append(f"u_top.{gen_rtl.sv_id(part)}.rst_n_t{i}")
    with tempfile.TemporaryDirectory() as d:
        files = [str(f) for f in gen_rtl.write_rtl(copy.deepcopy(raw), d, rtl_root=str(root))]
        tb = Path(d) / "tb.sv"
        chk = "\n".join(f"        if ({n} === 1'b1 && rel[{k}] < 0) rel[{k}] = cyc + 1;\n"
                        f"        if ({n} !== 1'b0 && cyc >= -19 && cyc < 0) bad = bad + 1;" for k, n in enumerate(nets))
        tb.write_text(f"""`timescale 1ns/1ps
module tb;
    reg clk = 0, rst_n = 0;
    always #0.5 clk = ~clk;
    reg [31:0] din = 0;
    wire [31:0] dout;
    tiny_top u_top (.clk(clk), .rst_n(rst_n), .din(din), .dout(dout));
    integer cyc = -{want + 20}, bad = 0, k;
    integer rel [0:{len(nets) - 1}];
    initial for (k = 0; k < {len(nets)}; k = k + 1) rel[k] = -1;
    always @(posedge clk) begin
        #0.1;
{chk}
        if (cyc == -1) rst_n = 1;
        cyc = cyc + 1;
    end
    initial begin
        repeat ({2 * want + 40}) @(posedge clk);
        for (k = 0; k < {len(nets)}; k = k + 1) $display("REL %0d %0d", k, rel[k]);
        $display("BAD %0d", bad);
        $finish;
    end
endmodule
""")
        exe = str(Path(d) / "a.out")
        src = files + [str(HERE / "examples" / "tiny_leaves.sv")]
        subprocess.run(["iverilog", "-g2012", "-o", exe, str(tb)] + src, check=True)
        out = subprocess.run(["vvp", "-n", exe], capture_output=True, text=True).stdout
        rel = [int(x) for x in re.findall(r"REL \d+ (-?\d+)", out)]
        assert len(rel) == len(nets) and set(rel) == {want}, out
        assert "BAD 0" in out, out
        if shutil.which("verilator"):
            r = subprocess.run(["verilator", "--lint-only", "-Wall", "-Wno-DECLFILENAME", "-Wno-UNUSED",
                                "--top-module", "tiny_top"] + src, capture_output=True, text=True)
            assert r.returncode == 0, r.stderr


def test_kit_rsync_converts_bound_and_old_kits():
    import kit_rsync
    raw = piped(PAIR)
    P = schema.Plan(raw)
    n = len(schema.tap_grid(P, "fa"))
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "plan.json").write_text(json.dumps(raw))
        kd = d / "kit"
        kd.mkdir()
        mod = P.types["fa"]["module"]
        b = kd / f"{mod}.sv"
        b.write_text(f"module {mod} (input wire clk, input wire arst_n, input wire [3:0] x, output wire [3:0] y);\n"
                     "    wire rst_n;\n"
                     "    ot_reset_sync #(.ASYNC_STAGES(2)) u_rst_sync (.clk(clk), .async_rst_n(arst_n), .sync_rst_n(rst_n));\n"
                     "    ot_dp_st #(.W(4)) u_bin_x (.clk(clk), .rst_n(rst_n), .d(x), .ea(rst_n), .q(y), .eq());\n"
                     "endmodule\n")
        c = kd / "bind_cells.sv"
        c.write_text("// cells\nmodule ot_dp_st #(parameter W = 1) (input wire clk);\nendmodule\n"
                     "module other_cell (input wire a);\nendmodule\n")
        (kd / "kit_rtl.json").write_text(json.dumps(dict(files=[str(b), str(c)], bound_module=mod)))
        for _ in range(2):          # the second run re-plans an already converted kit (idempotent)
            assert kit_rsync.main([str(d / "plan.json"), "fa", str(kd)]) == 0
            v = b.read_text()
            assert "u_rst_sync" not in v and v.count("ot_dp_rrelay u_rst_in ") == 1
            assert all(f"wire rst_n_t{i};" in v for i in range(n)) and v.count("wire rst_n_t0;") == 1
            assert re.search(r"ot_dp_ste #\(\.W\(4\)\) u_bin_x \(\.clk\(clk\), \.rst_n\(rst_n_t\d+\)", v)
            man = json.loads((kd / "kit_rtl.json").read_text())
            assert man["kit_rsync"]["reset_tree"]["entry"] == "relayed"
            assert man["kit_rsync"]["reset_tree"]["depth"] == RT.part_depth(P)
            tcl = (kd / "reset_tree.tcl").read_text()
            assert "rtr_place rst_root_n {*u_rst_in[./]*}" in tcl and len(re.findall(r"^rtr_place ", tcl, re.M)) >= n + 1
            assert "ot_dp_rrelay" in (kd / "kit_cells.sv").read_text()
        # an older per-tap kit_rsync kit converts too; a counted plan gives the interim per-partition root
        (d / "c.json").write_text(json.dumps(PAIR))
        b.write_text(f"module {mod} (input wire clk, input wire arst_n);\n    wire rst_n;\n" +
                     "".join(f"    wire rst_n_t{i};\n    ot_dp_rsync_s2 u_rsync_t{i} (.clk(clk), .async_rst_n(arst_n), "
                             f".sync_rst_n(rst_n_t{i}));  // kit_rsync: tap clk\n" for i in range(n)) +
                     "    assign rst_n = rst_n_t0;\nendmodule\n")
        (kd / "kit_rtl.json").write_text(json.dumps(dict(files=[str(b), str(c)], bound_module=mod)))
        assert kit_rsync.main([str(d / "c.json"), "fa", str(kd)]) == 0
        v = b.read_text()
        assert "u_rsync_t" not in v and v.count("ot_dp_rsync_s2 u_rst_root (.clk(clk), .async_rst_n(arst_n)") == 1
        assert json.loads((kd / "kit_rtl.json").read_text())["kit_rsync"]["converted_from"] == "per-tap"


def test_gen_phys_kit_gets_reset_tree_tcl():
    import gen_phys
    raw = piped(PAIR)
    P = schema.Plan(raw)
    with tempfile.TemporaryDirectory() as d:
        kd = gen_phys.write_type_kit(P, "fa", Path(d), [])
        tcl = (Path(kd) / "reset_tree.tcl").read_text()
        T = RT.for_type(P, "fa")
        assert len(re.findall(r"^rtr_place ", tcl, re.M)) == len(T["relays"]) + 1 and "OT_RESET_TREE entry relayed" in tcl
    ff = (HERE / "face_flops.tcl").read_text()
    assert ff.index("source /work/reset_tree.tcl") < ff.index("source /work/reset_taps.tcl")


def test_interior_pins_clear_kit_pdn_m7_straps():
    """S81-HEAD 10-25: hd_st_m rst_o_1 (1434.272) shorted the kit M7 VDD strap; interior pins clear the strap pair."""
    import gen_phys as G
    import schema as S
    raw = json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())
    P = S.Plan(raw)
    for v in (8.304, 8.608, 8.976, 1434.272, 17.312, 812.0):
        c, y = G._snap_tap(P, v, 153.376)
        ph = (c - 8.304) % 8.64
        assert 0.672 + 0.116 <= ph + 1e-9 <= 8.64 - 0.116 + 1e-9, (v, c, ph)
        assert abs(c - v) < 1.0
        assert G._snap_tap(P, c, y) == (c, y)


def test_build_avoid_cores_opt_in():
    """KV-PLAN2 10-25 (plan reset.relay_avoid_cores): with avoid_cores every hop keeps one L route outside ALL grown
    blockages, not only the walls (G2 kv3_pc rrl_13 -> rrl_14 through kvpc0); default stays the wall-only rule."""
    core = (100.0, 150.0, 500.0, 300.0)
    boxes = [(core[0] - RT.CLEAR_UM, core[1] - RT.CLEAR_UM, core[2] + RT.CLEAR_UM, core[3] + RT.CLEAR_UM)]
    taps = [("a", 300.0, 340.0)]
    box_out = (0.0, 0.0, 700.0, 500.0)
    T0 = RT.build(taps, (300.0, 50.0), boxes=boxes, box_out=box_out)
    xy0 = dict({r["q"]: r["xy"] for r in T0["relays"]}, **{"rst_root_n": T0["root"]})
    assert any(not RT._edge_ok(xy0[r["d"]], r["xy"], boxes) for r in T0["relays"])   # default: hop over the core
    T = RT.build(taps, (300.0, 50.0), boxes=boxes, box_out=box_out, avoid_cores=True)
    assert RT.verify(T) == [] and _hops_ok(T) and T["topology"] == "grid"
    xy = dict({r["q"]: r["xy"] for r in T["relays"]}, **{"rst_root_n": T["root"]})
    assert all(RT._edge_ok(xy[r["d"]], r["xy"], boxes) for r in T["relays"])


# --------------------------------------------------------------------- DQ85-SUL0 11-06: crossing-hop re-site class rule
SUL0 = json.loads((HERE / "examples" / "qc_su_l0_reset" / "su_l0_cl76fb247e_tree.json").read_text())


def _sul0_geom():
    C = RT.CLEAR_UM
    (w, h), (lw, lh) = SUL0["outline_um"], SUL0["lane_size_um"]
    boxes = [(x - C, y - C, x + lw + C, y + lh + C) for x, y in SUL0["lanes_origin_um"]]
    return boxes, (C, C, w - C, h - C)


def _graph(T):
    return [(r["name"], r["d"], r["q"], r["depth"], r["kind"], r["tap"]) for r in T["relays"]]


def _all_hops(T):
    xy = {r["q"]: tuple(r["xy"]) for r in T["relays"]}
    xy["rst_root_n"] = tuple(T["root"])
    return [(xy[r["d"]], tuple(r["xy"])) for r in T["relays"]]


def test_resite_crossing_su_l0_lane_stack():
    """QC su_l0 vA/vB GRT-0116 residual (1880 = 4 x 470 gcells): the captured tree has exactly the 4 relay hops over a
    lane; after the re-site no hop crosses a lane, the graph (names, nets, depth, kind, tap) is unchanged, every hop
    <= plan reach 380 um, no relay sits inside a grown lane box, and the lane reset taps stay at their pins."""
    boxes, box_out = _sul0_geom()
    T = SUL0["tree"]
    eb = [(a + 1e-6, b + 1e-6, c - 1e-6, d - 1e-6) for a, b, c, d in boxes]
    assert sorted(RT.crossing_hops(T, eb)) == ["u_rrl_26", "u_rrl_30", "u_rrl_35", "u_rrl_39"]
    T2, moves, unresolved = RT.resite_crossing(T, boxes, box_out)
    assert unresolved == [] and RT.crossing_hops(T2, eb) == []
    assert _graph(T2) == _graph(T)
    assert all(RT._man(a, b) <= 380.0 + 1e-6 for a, b in _all_hops(T2))
    assert all(RT._free(tuple(r["xy"]), eb, box_out) for r in T2["relays"])
    taps = {r["name"]: r["xy"] for r in T["relays"] if r["tap"] is not None}
    assert all(r["xy"] == taps[r["name"]] for r in T2["relays"] if r["name"] in taps)
    assert {"u_rrl_34", "u_rrl_38", "u_rrl_26", "u_rrl_30"} <= set(moves)
    assert T2["resited_crossing"] == len(moves) and "resited_crossing" not in T


def test_resite_crossing_noop_and_native_sites():
    """no crossing -> the same object back (byte-identical trees for every plan without such hops); the native
    overlay names the moved relays and their run copies, filtered to the captured native instance IDs."""
    boxes, box_out = _sul0_geom()
    T = SUL0["tree"]
    T2, _, _ = RT.resite_crossing(T, boxes, box_out)
    T3, moves, unresolved = RT.resite_crossing(T2, boxes, box_out)
    assert T3 is T2 and moves == {} and unresolved == []
    sites, unresolved = RT.native_resite_sites(T, boxes, box_out, paths=set(SUL0["native_paths"]))
    assert unresolved == [] and "u_rrl_34" in sites and "u_srl_34" in sites and "u_rrl_35" not in sites
    assert set(sites) <= set(SUL0["native_paths"])


def test_resite_crossing_unresolvable_is_reported():
    """a fixed tap beyond reach around the core (no free relay in the chain) stays as built and is reported."""
    core = (100.0, 100.0, 500.0, 300.0)
    T = dict(root=[300.0, 50.0], reach_um=405.0, plan_reach_um=380.0,
             relays=[dict(name="u_rrl_0", xy=[300.0, 340.0], d="rst_root_n", q="rst_n_t0", depth=1, tap=0, kind="tap")])
    T2, moves, unresolved = RT.resite_crossing(T, [core], (0.0, 0.0, 700.0, 500.0))
    assert moves == {} and unresolved == ["u_rrl_0"]


def test_plan_trees_resite_opt_in_and_skip():
    """reset.relay_resite_crossing is opt-in: true -> resite_crossing applies; absent / false ->
    the tree object comes back untouched; a type in reset.relay_resite_skip_types (signed off) comes back untouched;
    the schema accepts the flag and the skip list."""
    T = SUL0["tree"]

    class _P:
        def __init__(self, flag, skip=None):
            (w, h), (lw, lh) = SUL0["outline_um"], SUL0["lane_size_um"]
            self.reset = {} if flag is None else {"relay_resite_crossing": flag}
            if skip is not None:
                self.reset["relay_resite_skip_types"] = skip
            self.types = {"su": {"outline_um": [w, h], "reset": {"obstacle_model": "lef_origin"},
                                 "hard_cores": [{"origin_um": o, "outline_um": [lw, lh]} for o in SUL0["lanes_origin_um"]]}}
    assert RT.resite_type(_P(False), "su", T) is T
    assert RT.resite_type(_P(None), "su", T) is T
    assert RT.resite_type(_P(True, ["su"]), "su", T) is T
    for P in (_P(True), _P(True, ["other"])):
        T2 = RT.resite_type(P, "su", T)
        assert T2 is not T and T2["resited_crossing"] >= 9 and _graph(T2) == _graph(T)
    for flag in (False, True):
        raw = piped(TINY)
        raw["reset"]["relay_resite_crossing"] = flag
        raw["reset"]["relay_resite_skip_types"] = ["t0"]
        assert schema.validate(raw) == []


def test_per_type_relay_reach_only_tightens():
    # REACH-FIX-2 11-12 (HEAD-95 rp18, hd_spn_wshim_rx u_rrl_14 -> u_rrl_17 334.8 um): partition_types[t].reset.relay_um
    # re-solves that type's relay tree at the tighter reach (every hop <= it, more relays); other types keep the die
    # reach; a value above the die reach (or at the margin) is refused, never a looser rule
    P0 = schema.Plan(piped(PAIR))
    tn = max(P0.types, key=lambda t: RT.for_type(P0, t)["max_hop_um"])
    other = [t for t in P0.types if t != tn]
    T0 = RT.for_type(P0, tn)
    assert T0["max_hop_um"] > 200.0
    raw = piped(PAIR)
    raw["partition_types"][tn].setdefault("reset", {})["relay_um"] = 200.0
    assert schema.validate(raw) == []
    P = schema.Plan(raw)
    assert RT.relay_um(P, tn) == 200.0 and RT.relay_um(P) == min(405.0, CBC.reset_hop_cap_um())   # CBC rule 4 cap
    T = RT.for_type(P, tn)
    assert RT.verify(T) == [] and T["max_hop_um"] <= 200.0 - RT.MARGIN_UM + 1e-6 and _hops_ok(T, 200.0)
    assert len(T["relays"]) > len(T0["relays"])
    for t in other:
        assert RT.for_type(P, t)["max_hop_um"] == RT.for_type(P0, t)["max_hop_um"]
    raw["partition_types"][tn]["reset"]["relay_um"] = 380.0
    raw["reset"]["relay_um"] = 300.0
    try:
        RT.relay_um(schema.Plan(raw), tn)
        raise AssertionError("a per-type reach above the die reach must be refused")
    except RT.ResetError as e:
        assert "must be in" in str(e)
    bad = piped(PAIR)
    bad["partition_types"][tn].setdefault("reset", {})["relay_um"] = 500.0
    assert schema.validate(bad) != []



def test_per_type_plan_margin_only_widens_the_slack():
    # CB-REFLOOR 11-25 (cbf_q00_s2: planned max hop 275.0 um, placed 300.8 > 300 FAIL): reset.plan_margin_um plans that
    # type's tree further under the reach; the placed check stays at relay_um; other types keep MARGIN_UM
    P0 = schema.Plan(piped(PAIR))
    tn = max(P0.types, key=lambda t: RT.for_type(P0, t)["max_hop_um"])
    reach = RT.relay_um(P0, tn)
    assert RT.plan_margin_um(P0, tn) == RT.MARGIN_UM
    raw = piped(PAIR)
    raw["partition_types"][tn].setdefault("reset", {})["plan_margin_um"] = 60.0
    assert schema.validate(raw) == []
    P = schema.Plan(raw)
    T = RT.for_type(P, tn)
    assert RT.verify(T) == [] and T["max_hop_um"] <= reach - 60.0 + 1e-6 and T["reach_um"] == reach
    for t in P.types:
        if t != tn:
            assert RT.for_type(P, t)["max_hop_um"] == RT.for_type(P0, t)["max_hop_um"]
    raw["partition_types"][tn]["reset"]["plan_margin_um"] = 10.0
    assert schema.validate(raw) != []
    try:
        RT.plan_margin_um(schema.Plan(raw), tn)
        raise AssertionError("a margin under MARGIN_UM must be refused")
    except RT.ResetError as e:
        assert "must be in" in str(e)


def test_cbc_rule4_reset_hop_cap_is_the_default(monkeypatch):
    # CBC-ALL-0200 (OWNER 11-20): every reset hop <= 300 um by default, whatever the plan's relay_um; env restores the old rule
    P = schema.Plan(piped(PAIR))
    assert RT.relay_um(P) == 300.0 == CBC.reset_hop_cap_um()
    tn = max(P.types, key=lambda t: RT.for_type(P, t)["max_hop_um"])
    assert RT.for_type(P, tn)["max_hop_um"] <= 300.0 + 1e-6
    monkeypatch.setenv("OT_RESET_HOP_CAP_UM", "405")
    assert RT.relay_um(P) == 405.0


def test_relay_site_in_thin_macro_channel_is_not_legal():
    """S81-DIE-R4 11-20: col_h9_r0_p3__t1__cl0cd90c0e, rst_rl_137 at (219.58, 1092.96) between u_ha (y 993.6-1088.6) and u_hb
    (y 1097.3-), x 86-328: the 8.7 um channel minus 2 x CLEAR_UM (4.32) leaves 0.06 um, no row.  The site is refused and
    push_off moves it to the nearest legal site (a row-high free run), outside every grown core."""
    c = RT.CLEAR_UM
    ha, hb = (86, 993.6, 328, 1088.6), (86, 1097.3, 328, 1200.0)
    boxes = [(a - c, b - c, e + c, d + c) for a, b, e, d in (ha, hb)]
    box_out = (0.0, 0.0, 600.0, 2000.0)
    bad = (219.58, 1092.96)
    assert not RT._free(bad, boxes, box_out)
    q = RT.push_off(bad, boxes, box_out)
    assert RT._free(q, boxes, box_out) and q != bad
    assert not any(a < q[0] < e and b < q[1] < d for a, b, e, d in boxes)
    wide = [(a - c, b - c, e + c, d + c) for a, b, e, d in (ha, (86, 1097.3 + 0.9, 328, 1200.0))]   # 9.6 um: one row fits
    assert RT._free((219.58, 1092.95), wide, box_out)

def test_plan_margin_50_plans_at_250_and_default_stays_at_275():
    # KV-AREA-HUB 12-12 (PV kits: planned max hop 275 placed 311 > 300): with the die relay_um 300 the default plans at
    # 300 - MARGIN_UM = 275 (unchanged, identical solve), partition_types[T].reset.plan_margin_um = 50 plans that type
    # at 250 and still checks at 300; the same plan without the key gives the default solve again
    raw0 = piped(PAIR, relay_um=300.0)
    P0 = schema.Plan(raw0)
    tn = max(P0.types, key=lambda t: RT.for_type(P0, t)["max_hop_um"])
    base = RT.for_type(P0, tn)
    assert RT.relay_um(P0, tn) == 300.0 and RT.plan_margin_um(P0, tn) == RT.MARGIN_UM == 25.0
    assert base["plan_reach_um"] == 275.0 and base["reach_um"] == 300.0 and base["max_hop_um"] <= 275.0 + 1e-6
    raw = copy.deepcopy(raw0)
    raw["partition_types"][tn].setdefault("reset", {})["plan_margin_um"] = 50.0
    assert schema.validate(raw) == []
    T = RT.for_type(schema.Plan(raw), tn)
    assert RT.verify(T) == [] and T["plan_reach_um"] == 250.0 and T["reach_um"] == 300.0 and T["max_hop_um"] <= 250.0 + 1e-6
    again = RT.for_type(schema.Plan(copy.deepcopy(raw0)), tn)
    assert again["relays"] == base["relays"] and again["max_hop_um"] == base["max_hop_um"] and again["depth"] == base["depth"]


def test_core_pin_relay_site_farther_than_margin_but_within_reach(monkeypatch):
    """S81 leaf t28 (11-21 19:23): the legal-site rule moved the u_lf.u_ve.u_s.rst_n relay 176.76 um from the pin; the per-type
    relay_um is 180, so the single pin hop is legal (the 25 um margin applies to tree hops), while > relay_um is still refused."""
    import check
    raw = piped(PAIR)
    raw["partition_types"]["fa"]["reset"] = {"relay_um": 180.0, "sync_stages": 2}
    raw["partition_types"]["fa"]["hard_cores"] = [dict(inst="u_lf.u_ve.u_s", module="m", outline_um=[50.0, 50.0], origin_um=[100.0, 100.0],
                                                        orient="R0", pins_file="x_pins.json")]
    P = schema.Plan(raw)
    monkeypatch.setattr(check, "core_pins", lambda c, pd: [("rst_n", "M5", 1.0, 1.0)])
    monkeypatch.setattr(RT, "pin_table_dir", lambda P, tn, c: None)
    monkeypatch.setattr(RT, "blockages", lambda t, clear=RT.CLEAR_UM: [])
    for dist, ok in ((176.76, True), (181.0, False)):
        projected = (101.0 + dist, 101.0)
        monkeypatch.setattr(RT, "push_off", lambda p, boxes, bo: projected)
        # The stock projection is the only opening, including in the over-reach case.
        monkeypatch.setattr(RT, "_free", lambda p, boxes, bo: p == projected)
        if ok:
            assert RT.core_reset_targets(P, "fa")[0]["xy"] == list(projected)
        else:
            with pytest.raises(RT.ResetError, match="exceeds reach"):
                RT.core_reset_targets(P, "fa")


def test_bound_site_rule_interior_keeps_the_pre_legal_site_test():
    """BOUND-SITE-RULE (HEAD-PLAN-R16 11-20): a plan bound before 42eeacf87f records reset.relay_site_rule "interior" and keeps
    its sites (the strict-interior test); absent / "legal" = the legal-site test.  The scope pops on exit."""
    from types import SimpleNamespace
    c = RT.CLEAR_UM
    boxes = [(a - c, b - c, e + c, d + c) for a, b, e, d in ((86, 993.6, 328, 1088.6), (86, 1097.3, 328, 1200.0))]
    box_out, sliver = (0.0, 0.0, 600.0, 2000.0), (219.58, 1092.96)
    assert not RT._free(sliver, boxes, box_out)
    with RT.site_rule(SimpleNamespace(reset={"relay_site_rule": "interior"})):
        assert RT._free(sliver, boxes, box_out)
        assert not RT._free((200.0, 1050.0), boxes, box_out)          # inside a grown core: never free
        with RT.site_rule(SimpleNamespace(reset={})):
            assert not RT._free(sliver, boxes, box_out)
    assert not RT._free(sliver, boxes, box_out)



def test_wavefront_pin_queries_apply_plan_site_rule_before_type_tree(monkeypatch):
    from types import SimpleNamespace

    c = RT.CLEAR_UM
    boxes = [(a-c, b-c, e+c, d+c) for a, b, e, d in
             ((86, 993.6, 328, 1088.6), (86, 1097.3, 328, 1200.0))]
    bounds, sliver = (0.0, 0.0, 600.0, 2000.0), (219.58, 1092.96)
    monkeypatch.setattr(RT, "bound_native_contract", lambda plan, kind: None)
    monkeypatch.setattr(RT, "wavefront", lambda plan: True)
    monkeypatch.setattr(RT, "face_sites", lambda plan, kind: [{"xy": sliver}])

    def solve(plan):
        selected = [0] if RT._free(sliver, boxes, bounds) else []
        answer = {"outs": {"part": selected}}
        plan._reset_tree_cache["wf_solve"] = answer
        return answer

    monkeypatch.setattr(RT, "_wf_solve_once", solve)

    def plan(rule):
        return SimpleNamespace(reset={"relay_site_rule": rule}, types={"part": {}})

    pin_first = plan("interior")
    assert RT.out_pins(pin_first, "part") == [("rst_o_0", *sliver)]
    tree_first = plan("interior")
    with RT.site_rule(tree_first):
        RT.wf_solve(tree_first)
    assert RT.out_pins(pin_first, "part") == RT.out_pins(tree_first, "part")
    assert RT.out_pins(plan("legal"), "part") == []


def test_bound_plan_cap_wins_over_default_and_env(monkeypatch):
    """BOUND-PLAN-CAP (HEAD-PLAN-R16 11-20): reset.reach_cap_um is plan authority for the reset hop cap: it wins over the tool
    default and OT_RESET_HOP_CAP_UM; a receipt cap (bound_reset_hop_cap) still wins over it; absent = default / env."""
    from types import SimpleNamespace
    import cbc_rules
    P = SimpleNamespace(reset={"reach_cap_um": 405.0}, types={})
    monkeypatch.delenv("OT_RESET_HOP_CAP_UM", raising=False)
    assert RT.relay_um(P) == 405.0
    monkeypatch.setenv("OT_RESET_HOP_CAP_UM", "300")
    assert RT.relay_um(P) == 405.0
    with cbc_rules.bound_reset_hop_cap(350.0):
        assert RT.relay_um(P) == 350.0
    assert RT.relay_um(SimpleNamespace(reset={}, types={})) == 300.0
    assert cbc_rules.plan_reset_hop_cap({"reset": {"reach_cap_um": 405}}) == 405.0
    assert cbc_rules.plan_reset_hop_cap({"reset": {}}) is None and cbc_rules.plan_reset_hop_cap(None) is None


def test_wavefront_reaches_short_hop_descendants_after_die_relay(monkeypatch):
    """A valid bridge repairs its downstream hops; an invalid bridge leaves them unreachable."""
    from types import SimpleNamespace

    names = ["root", "bridge", "behind_bridge", "broken", "behind_broken", "unattached"]
    parent = {
        "root": None,
        "bridge": ("root", 0, 670.0),
        "behind_bridge": ("bridge", 0, 132.0),
        "broken": ("root", 0, 670.0),
        "behind_broken": ("broken", 0, 132.0),
    }
    sol = dict(root="root", root_type="soft", parent=parent, hard=[], hard_depth={},
               outs={"soft": [0]}, unreachable=names[1:])
    tree = dict(depth=2, entry="relayed", relays=[], max_hop_um=0)
    monkeypatch.setattr(RT, "wf_solve", lambda _p: sol)
    monkeypatch.setattr(RT, "for_type", lambda _p, _t: tree)
    monkeypatch.setattr(RT, "entry_stages", lambda _t: 1)
    monkeypatch.setattr(RT, "release_clocks", lambda _t: 3)
    monkeypatch.setattr(RT, "in_pin", lambda _p, _t: (0, 0))
    monkeypatch.setattr(RT, "out_pins", lambda _p, _t: [("rst_o_0", 0, 0)])
    monkeypatch.setattr(RT, "wf_hop_ends", lambda _p, name, _sol: ((0, 0), (parent[name][2], 0)))
    p = SimpleNamespace(parts={n: {"type": "soft"} for n in names}, types={"soft": {}},
                        reset={"release": "wavefront", "hop_um": 300, "die_relays": {
                            "bridge": {"parent": "root", "site": 0, "sites_um": [[240, 0], [460, 0]]},
                            "broken": {"parent": "root", "site": 0, "sites_um": [[400, 0]]},
                        }})

    got = RT.wf_plan(p)

    assert got["unreachable"] == ["behind_broken", "broken", "unattached"]
    assert got["long_hops"] == [["broken", "root.rst_o_0", 400.0]]
    assert got["parts"]["behind_bridge"]["release"] == 11


def test_rtr_place_skips_relay_split_clones():
    """RTR-RSCLONE: rtr_place / rtr_place_lk never capture a relay_split clone (<flop>__rs<N>) through the source relay glob"""
    import reset_tree as RT
    src = Path(RT.__file__).read_text()
    guard = "if {[string match {*__rs[0-9]*} $nm] && ![string match {*__rs[0-9]*} $pat]} continue"
    assert src.count(guard) == 2
    for proc in ("proc rtr_place {key pat x y tag}", "proc rtr_place_lk {key pat x y tag}"):
        body = src[src.index(proc):]
        body = body[:body.index("\n}\n")]
        assert body.index("![string match $pat $nm]") < body.index(guard)


def test_rtr_rsclone_glob_semantics():
    """the Tcl globs as Python fnmatch: source relay glob matches the clone (the bug); clone guard separates them"""
    from fnmatch import fnmatchcase
    pat = "u_bound[./]u_rrl_60[./]*"
    src, clone = "u_bound.u_rrl_60/q$_DFF_P_", "u_bound.u_rrl_60/q__rs0$_DFF_P_"
    assert fnmatchcase(src, pat) and fnmatchcase(clone, pat)          # mutant: without the guard the clone is captured
    g = "*__rs[0-9]*"
    assert fnmatchcase(clone, g) and not fnmatchcase(src, g) and not fnmatchcase(pat, g)


def test_shared_reset_parent_reuses_equal_age_while_retaining_terminal_names():
    from types import SimpleNamespace

    root = "rst_root_n"
    early = (0, 0)
    source = (10, 0)
    alternate = (20, 0)
    before = "rst_rl_1"
    donor = "rst_rl_2"

    def relay(k, d, xy, tap=None):
        return dict(q=f"rst_rl_{k}" if tap is None else f"rst_n_t{tap}", d=d, xy=xy,
                    name=f"u_rrl_{k}", depth=1 if tap is None else 2, tap=tap,
                    kind="wire" if tap is None else "tap")

    tree = dict(start=True, start_role="mission", depth=2, reach_um=405,
                relays=[relay(1, root, early), relay(2, root, source),
                        relay(3, before, alternate, 0), relay(4, donor, alternate, 1)])
    rule = dict(donor=donor, retire=[before], targets=["rst_n_t0"])
    typ = {"outline_um": [100.0, 100.0], "reset": {"shared_relay_parent": rule}}
    plan = SimpleNamespace(types={"leaf": typ})
    out = RT.shared_relay_parent(plan, "leaf", tree)
    assert [r["q"] for r in out["relays"]] == ["rst_rl_2", "rst_n_t0", "rst_n_t1"]
    assert all(r["d"] == donor for r in out["relays"][1:])
    assert out["depth"] == tree["depth"] and tree["relays"][2]["d"] == before

    typ["reset_start_raw_exports"] = [{"instance": "u_rrl_1", "net": before}]
    with pytest.raises(RT.ResetError, match="retired reset or START"):
        RT.shared_relay_parent(plan, "leaf", tree)
    typ.pop("reset_start_raw_exports")
    tree["relays"].append(relay(5, before, alternate, 2))
    with pytest.raises(RT.ResetError, match="another consumer"):
        RT.shared_relay_parent(plan, "leaf", tree)


def test_view_taps_do_not_move_reset_relays():
    """DIE-HEAD 12-22 (needed by QC and KV too): clock.view_taps (real clock pins, die clock side) must not change the
    reset tree; the counted block's relays were built on the grid taps. Control: tap_grid itself follows view_taps."""
    raw = piped(PAIR)
    P0 = schema.Plan(copy.deepcopy(raw))
    base_taps = schema.tap_grid(P0, "fa")
    base = RT.for_type(P0, "fa")
    shifted = copy.deepcopy(raw)
    shifted["partition_types"]["fa"].setdefault("clock", {})["view_taps"] = [[n, x + 37.0, y + 41.0] for n, x, y in base_taps]
    P1 = schema.Plan(shifted)
    assert [list(t) for t in schema.tap_grid(P1, "fa")] != [list(t) for t in base_taps]      # control: die clock follows
    T1 = RT.for_type(P1, "fa")
    assert [(r["name"], r["q"], r["xy"]) for r in T1["relays"]] == [(r["name"], r["q"], r["xy"]) for r in base["relays"]]
    assert "view_taps" in P1.types["fa"]["clock"]                                            # restored after the call


def test_relay_sites_move_only_named_internal_relays(monkeypatch):
    """RESET-RELAY-SITES 12-25: reset.relay_sites_um seats an internal relay; same relays, nets and depth; a tap relay or unknown name is refused."""
    from types import SimpleNamespace
    monkeypatch.setattr(RT, "relay_um", lambda P, tn: 405.0)
    T = {"root": [0.0, 0.0], "relays": [dict(name="u_rrl_0", xy=[10.0, 10.0], d="rst_root_n", q="rst_rl_0", depth=1, tap=None, kind="wire"),
                    dict(name="u_rrl_1", xy=[20.0, 10.0], d="rst_rl_0", q="rst_n_t0", depth=2, tap=0, kind="tap")]}
    P = lambda sites: SimpleNamespace(types={"a": {"reset": {"relay_sites_um": sites} if sites else {}}})  # noqa: E731
    base = copy.deepcopy(T)
    assert RT._relay_sites(P(None), "a", T) is T and T == base
    M = RT._relay_sites(P({"rst_rl_0": [15, 12]}), "a", T)
    assert T == base                          # the input (a cached tree) is not changed
    assert tuple(M["relays"][0]["xy"]) == (15.0, 12.0) and M["relays"][1] == base["relays"][1]
    for bad in ("rst_n_t0", "rst_rl_9"):
        with pytest.raises(RT.ResetError):
            RT._relay_sites(P({bad: [1, 1]}), "a", copy.deepcopy(T))
    with pytest.raises(RT.ResetError, match="exceeds the reach"):
        RT._relay_sites(P({"rst_rl_0": [400, 12]}), "a", T)
