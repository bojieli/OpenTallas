"""R-REACH-1 die-level relays: START provider relay stages (count-aligned PAD) and monitor-bundle relays."""
import copy
from types import SimpleNamespace

import pytest

import landing_contract as LC
import reach_relay_plan as RP
import start_provider_plan as SP


def _pv():
    """root b0 (clock node at 0,0) -> child b1 460 um east on a straight trunk; b1 drives partition q's START input"""
    def node(i, x, parent, root):
        return dict(id=i, region=f"st:{i}", rect_um=[x - 5.4, -1.3, x, 1.3], clock_node=i, clock_node_xy_um=[x + 0.5, 0.0],
                    clock_port=f"t_st_{i}__clk", module="ot_dp_landing_origin", flops=3, parent=parent, root=root)
    a, b = node("b0", 0.0, None, True), node("b1", 460.0, "st:b0", False)
    e = dict(max_hop_um=405, source_registered=True, capture_registered=True)
    return dict(form="emitted_start_stage_rows", nodes=[a, b],
                edges=[dict(e, src_stage="b0", dst_stage="b1", src_rect_um=a["rect_um"], dst_rect_um=b["rect_um"]),
                       dict(e, src_stage="b1", part="q", pin="cland_tstart_in", net="pst_b1", src_rect_um=b["rect_um"],
                            dst_rect_um=[470.0, 0.0, 470.0, 0.0])])


def _P():
    pin = dict(name="cland_tstart_in", xy_um=[470.0, 0.0])
    return SimpleNamespace(ptype=lambda n: dict(clock=dict(landing_contract=dict(pins=[pin]))), to_die=lambda n, q: q,
                           clock=dict(landing_network=dict(start_tree=dict(uses=[dict(part="q", pin="cland_tstart_in",
                                                                                     net="pst_b1")]))))


def test_start_relay_inserted_on_trunk_and_padded():
    pv = _pv()
    P = _P()
    assert SP.check(P, pv)["errors"]                       # 460 um parent edge fails the 405 gate
    regions = {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}
    rows = RP.start_relays(P, pv, regions)
    r = SP.check(P, pv)
    assert not r["errors"] and r["relays"] == 1 and r["max_hop_um"] <= RP.SITE_MAX
    assert regions["st:b1"]["pad"] == 1 and rows[0]["relays"] == 1        # the bind prices the boot cycle (K)
    rl = [n for n in pv["nodes"] if n.get("kind") == "relay"][0]
    assert rl["clock_node_xy_um"][1] == 0.0 and 0 < rl["clock_node_xy_um"][0] < 460.5   # on the b0 -> b1 trunk
    st = RP.depth_stats(pv)
    assert st["max_depth"] == 3 and st["max_relays_on_path"] == 1
    again = copy.deepcopy(pv)                              # a second pass is a no-op (idempotent)
    assert RP.start_relays(P, again, regions) == [] and again == pv and regions["st:b1"]["pad"] == 1


def test_short_edges_untouched():
    pv = _pv()
    for n in pv["nodes"][1:]:
        n["rect_um"] = [200 - 5.4, -1.3, 200, 1.3]
        n["clock_node_xy_um"] = [200.5, 0.0]
    pv["edges"][0]["dst_rect_um"] = pv["nodes"][1]["rect_um"]
    before = copy.deepcopy(pv)
    regions = {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}
    assert RP.start_relays(_P(), pv, regions) == [] and pv == before and regions["st:b1"]["pad"] == 0


# pins sit inside the 10 x 500 outline (a placed pin rectangle must not poke out, #585); to_die shifts them back to die x=0, y=0..462
def _lc_plan(relays=None, group=True, clk_relay_xy=None):
    pins = {"s": [dict(name="cland_up_ready", dir="out", kind="ctl", epoch=False, layer="M4", xy_um=[5.0, 10.0]),
                  dict(name="fclk_out_cland_up", dir="out", kind="clock", epoch=False, layer="M4", xy_um=[5.0, 12.0])],
            "d": [dict(name="cland_dn_ready_0", dir="in", kind="ctl", epoch=False, layer="M4", xy_um=[5.0, 470.0]),
                  dict(name="fclk_in_cland_dn_0", dir="in", kind="clock", epoch=False, layer="M4", xy_um=[5.0, 472.0])]}
    types = {tn: dict(outline_um=[10.0, 500.0], clock=dict(landing_contract=dict(pins=ps),
                                                            edge_clocks=[dict(port="fclk_in_cland_dn_0")]))
             for tn, ps in pins.items()}
    e = dict(width=1, epoch=False, max_hop_um=405)
    edges = [dict(e, id="cland_mon_ready__s", src=dict(part="s", bus="cland_up_ready"), dst=dict(part="d", bus="cland_dn_ready_0"),
                  kind="ctl", source_registered=True, capture_registered=True),
             dict(e, id="cland_mon_clk__s", src=dict(part="s", bus="fclk_out_cland_up"), dst=dict(part="d", bus="fclk_in_cland_dn_0"),
                  kind="clock", source_registered=False, capture_registered=False)]
    if relays is not None:
        for ed in edges:
            xy = clk_relay_xy if (clk_relay_xy and ed["kind"] == "clock") else relays
            ed["relays"] = [dict(id="rl_s_1", kind="fwd_clock_relay", xy_um=list(xy))]
            if group:
                ed["relay_group"] = "cland_mon__s"
    net = dict(edges=edges, root_observer=dict(part="s", module="m", fault_port="f", ready_port="r"))
    return SimpleNamespace(types=types, parts={"s": dict(type="s"), "d": dict(type="d")}, layers={"M4": {}},
                           clock=dict(landing_network=net), to_die=lambda pn, xy: (xy[0] - 5.0, xy[1] - 10.0))


def test_monitor_bundle_relay_segments_checked():
    assert any("exceeds405" in e for e in LC.check(_lc_plan())["errors"])
    r = LC.check(_lc_plan(relays=[0.0, 231.0]))
    assert not r["errors"] and r["max_hop_um"] <= 405


@pytest.mark.parametrize("bad", ["no_group", "split_sites", "far_site"])
def test_monitor_relay_mutants_fail(bad):
    P = {"no_group": lambda: _lc_plan(relays=[0.0, 231.0], group=False),
         "split_sites": lambda: _lc_plan(relays=[0.0, 231.0], clk_relay_xy=[0.0, 240.0]),
         "far_site": lambda: _lc_plan(relays=[0.0, 30.0])}[bad]()
    assert LC.check(P)["errors"]


def test_monitor_relay_second_pass_is_noop():
    P = _lc_plan(relays=[0.0, 231.0])
    P.ptype = lambda pn: P.types[P.parts[pn]["type"]]
    before = copy.deepcopy(P.clock)
    assert RP.mon_relays(P, P.clock["landing_network"], [], RP.Grid()) == [] and P.clock == before


def _trunks(region_b0="R0", detour=False, extra_other=False):
    """built clock: b0/b1 sit on built nodes c0 (2, 3) / c1 (455, 3); the built leg c0 -> c1 runs y = 3 in region R0"""
    legs = [dict(a="c0", a_xy_um=[2.0, 3.0], b="c1", b_xy_um=[455.0, 3.0], net="n0", region="R0", region_kind="local",
                 **({"detour_um": 40.0} if detour else {}))]
    if extra_other:     # a nearer leg of another region (y = 0.5) must be rejected
        legs.append(dict(a="x0", a_xy_um=[0.0, 0.5], b="x1", b_xy_um=[460.0, 0.5], net="nx", region="R9", region_kind="feed"))
    return dict(schema="opentallas.qc_trunk_nodes.v1", clock_build="t", plan_sha256="p", legs=legs,
                stages={"b0": dict(clock_node="c0", clock_net="n0", clock_node_xy_um=[2.0, 3.0], region=region_b0,
                                   region_kind="local", old_clock_node="b0"),
                        "b1": dict(clock_node="c1", clock_net="n1", clock_node_xy_um=[455.0, 3.0], region="R0",
                                   region_kind="local", old_clock_node="b1")})


def test_built_trunk_rewrites_provider_and_seats_relays_on_built_legs_of_the_source_region():
    pv, P = _pv(), _P()
    st, segs, meta = RP.load_trunks(_trunks(extra_other=True))
    rw = RP.rewrite_provider(pv, st)
    assert rw["nodes"] == 2 and pv["nodes"][0]["clock_node"] == "c0" and pv["nodes"][0]["clock_region"] == "R0"
    regions = {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}
    rej = set()
    rows = RP.start_relays(P, pv, regions, (segs, meta, RP.by_region(segs, meta)), rej)
    rl = [n for n in pv["nodes"] if n.get("kind") == "relay"][0]
    assert rows[0]["relays"] == 1 and rl["clock_node_xy_um"][1] == 3.0 and rl["site_net"] == "n0"
    assert rl["clock_node"] == "c0" and rl["clock_region"] == "R0" and not SP.check(P, pv)["errors"]
    assert not rej                              # placed on R0 (the nearer R9 leg is never offered)


def test_built_trunk_guards():
    pv = _pv()
    st, *_ = RP.load_trunks(_trunks())
    del st["b1"]
    with pytest.raises(RP.RelayError):          # a provider node without a built node: no fallback
        RP.rewrite_provider(pv, st)
    with pytest.raises(RP.RelayError):
        RP.load_trunks(dict(schema="other", legs=[], stages={}))
    pv = _pv()
    st, segs, meta = RP.load_trunks(_trunks(detour=True))
    assert segs == []                           # detoured legs carry no relay
    RP.rewrite_provider(pv, st)
    with pytest.raises(RP.RelayError):
        RP.start_relays(_P(), pv, {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}, (segs, meta, RP.by_region(segs, meta)), set())
    pv = _pv()                                  # only the FED stage's region has a leg: destination-side relay
    st, segs, meta = RP.load_trunks(_trunks(region_b0="R5"))
    RP.rewrite_provider(pv, st)
    RP.start_relays(_P(), pv, {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}, (segs, meta, RP.by_region(segs, meta)), set())
    rl = [n for n in pv["nodes"] if n.get("kind") == "relay"][0]
    assert rl["clock_side"] == "dst" and rl["clock_node"] == "c1" and rl["clock_region"] == "R0" and rl["flops"] == 4
    pv = _pv()                                  # a third region only: rejected, no site
    tk = _trunks(region_b0="R5")
    tk["stages"]["b1"]["region"] = "R6"
    st, segs, meta = RP.load_trunks(tk)
    RP.rewrite_provider(pv, st)
    rej = set()
    with pytest.raises(RP.RelayError):
        RP.start_relays(_P(), pv, {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}, (segs, meta, RP.by_region(segs, meta)), rej)
    assert rej and all(r[2] == "R0" for r in rej)


# ---- existing-clock form (S81 J5 die_start_stages: no START provider) + die reset relays (S81-DIE-R4 11-20) ----------
def _mon_plan(dy=900.0, clock=True):
    """a status bundle s -> d dy um apart (straight up x = 0); with clock: a seam bundle (fwd_clock_relay)"""
    P = _lc_plan()
    for t in P.types.values():
        t["outline_um"] = [10.0, 2000.0]
    for tn, y in (("d", dy),):
        for p in P.types[tn]["clock"]["landing_contract"]["pins"]:
            p["xy_um"] = [5.0, y + 10.0 + (2.0 if p["kind"] == "clock" else 0.0)]      # local; to_die puts it at x = 0, y
    if not clock:
        P.clock["landing_network"]["edges"] = [e for e in P.clock["landing_network"]["edges"] if e["kind"] != "clock"]
        for t in P.types.values():
            lc = t["clock"]["landing_contract"]
            lc["pins"] = [p for p in lc["pins"] if p["kind"] != "clock"]
            t["clock"]["edge_clocks"] = []
    P.ptype = lambda pn: P.types[P.parts[pn]["type"]]
    P.W, P.H, P.budgets = 2000.0, 2000.0, dict(tap_pitch_um=200.0)
    P.clock["spine"] = dict(root_um=[1000.0, 1000.0])
    return P


@pytest.mark.parametrize("clock", [True, False])
def test_monitor_relays_without_provider_keep_segments_and_avoid_hard_boxes(clock):
    P = _mon_plan(clock=clock)
    box = (-50.0, 280.0, 50.0, 340.0)            # a hard core right on the straight path
    taken = RP.Blocked([box])
    rows = RP.mon_relays(P, P.clock["landing_network"], None, taken)
    assert len(rows) == 1 and rows[0]["max_segment_um"] <= RP.SITE_MAX
    assert rows[0]["form"] == ("fwd_clock_relay" if clock else "die_clock_relay")
    for e in P.clock["landing_network"]["edges"]:
        for r in e["relays"]:
            x, y = r["xy_um"]
            assert not (box[0] < x < box[2] and box[1] < y < box[3])
            if not clock:                        # die clock-tree node: the H-tree leaf over the site
                assert r["clock_node"].startswith("htree_") and len(r["clock_node_xy_um"]) == 2
                assert RP.htree_leaf(P, (x, y))[0] == r["clock_node"]
    r = LC.check(P)
    assert not r["errors"] and r["max_hop_um"] <= RP.SITE_MAX + 2.0
    before = copy.deepcopy(P.clock)              # second pass: no-op
    assert RP.mon_relays(P, P.clock["landing_network"], None, RP.Blocked([])) == [] and P.clock == before


def test_monitor_relays_without_provider_add_a_relay_when_targets_are_blocked():
    P = _mon_plan(dy=780.0)
    k0 = max(1, math.ceil(780.0 / RP.TRUNK) - 1)
    walls = [(-200.0, 780.0 * i / (k0 + 1) - 60.0, 200.0, 780.0 * i / (k0 + 1) + 60.0) for i in range(1, k0 + 1)]
    rows = RP.mon_relays(P, P.clock["landing_network"], None, RP.Blocked(walls))
    assert rows and rows[0]["max_segment_um"] <= RP.SITE_MAX


def test_htree_leaf_matches_spine_model():
    import spine
    P = _mon_plan()
    for pt in [(10.0, 20.0), (1500.0, 300.0), (999.0, 1999.0)]:
        name, xy = RP.htree_leaf(P, pt)
        L, legs = spine.htree_path([1000.0, 1000.0], [2000.0, 2000.0], pt, 200.0)
        assert abs(legs[-1] - (abs(pt[0] - xy[0]) + abs(pt[1] - xy[1]))) < 1e-6 and name.startswith("htree_")


import json  # noqa: E402
import math  # noqa: E402
from pathlib import Path  # noqa: E402

import reset_tree as RT  # noqa: E402
import schema  # noqa: E402

TINY = json.loads((Path(__file__).resolve().parent / "examples" / "tiny_plan.json").read_text())


def _tiny(gap=500.0):
    """the tiny die with a gap before its last partition pb: pm2 -> pb is a wavefront hop over the 300-um reset cap"""
    raw = copy.deepcopy(TINY)
    raw.setdefault("reset", {}).update(release="wavefront")
    raw["die"]["outline_um"][0] += gap
    for p in raw["partitions"]:
        if p["name"] == "pb":
            p["origin_um"][0] += gap
    assert schema.validate(raw) == []
    return raw


def test_die_reset_relays_close_long_wavefront_hops_and_price_release():
    raw = _tiny()
    P = schema.Plan(raw)
    W0 = RT.wf_plan(P)
    assert W0["long_hops"] and any("reset wavefront" in e for e in RT.check(P)[0])
    decl, rows = RT.plan_die_relays(P)
    assert decl and all(r["max_segment_um"] <= RT.hop_um(P) - RT.MARGIN_UM + 1e-6 for r in rows)
    raw["reset"]["die_relays"] = decl
    assert schema.validate(raw) == []
    P1 = schema.Plan(raw)
    W1 = RT.wf_plan(P1)
    assert W1["long_hops"] == [] and W1["unreachable"] == [] and W1["max_die_hop_um"] <= RT.hop_um(P1)
    assert not [e for e in RT.check(P1)[0] if "reset wavefront" in e]
    for p, r in W1["parts"].items():           # every relay is one more release cycle for the child and its subtree
        if r["parent"] is None:
            continue
        n = len(decl.get(p, {}).get("sites_um", []))
        assert r.get("die_relays", 0) == n
        assert r["release"] == W1["parts"][r["parent"]]["release"] + n + (W0["parts"][p]["release"] -
                                                                          W0["parts"][r["parent"]]["release"])
    assert all(W1["parts"][p]["release"] == W0["parts"][p]["release"] + len(decl[p]["sites_um"]) for p in decl)
    assert W1["max_release"] >= W0["max_release"] and W1["die_relays"]["relays"] == sum(r["relays"] for r in rows)
    # the die top carries the relays (clocked by the die clock), START rides the same relays
    lines, arst, _outs = RT.wf_die_rtl(P1, clk=lambda p: "clk_core")
    for p in decl:
        n = len(decl[p]["sites_um"])
        assert arst[p] == f"rstw_rl_{p}_{n}" and sum(f"u_rstw_rl_{p}_" in ln for ln in lines) == n
    assert all("(.clk(clk_core)" in ln for ln in lines if "ot_dp_rrelay" in ln)


def test_die_reset_relays_stale_declaration_and_schema():
    raw = _tiny()
    decl, _rows = RT.plan_die_relays(schema.Plan(raw))
    p = sorted(decl)[0]
    raw["reset"]["die_relays"] = {p: dict(decl[p], site=decl[p]["site"] + 7)}
    errs = RT.check(schema.Plan(raw))[0]
    assert any("reset.die_relays" in e and "not the solved" in e for e in errs)
    raw["reset"]["die_relays"] = {p: dict(decl[p], sites_um=[])}
    assert schema.validate(raw)                  # at least one site
    assert len(decl[p]["sites_um"]) > 1
    raw["reset"]["die_relays"] = {p: dict(decl[p], sites_um=[decl[p]["sites_um"][0]])}   # one relay too few: still long
    assert RT.wf_plan(schema.Plan(raw))["long_hops"]


def test_die_reset_relays_simulated_release_matches_offsets():
    """the generated tiny die with die reset relays: every tap releases exactly at W.parts[p].release"""
    import shutil
    import subprocess
    import tempfile
    import gen_rtl
    if not shutil.which("iverilog"):
        pytest.skip("iverilog")
    HERE = Path(__file__).resolve().parent
    raw = _tiny()
    decl, _rows = RT.plan_die_relays(schema.Plan(raw))
    raw["reset"]["die_relays"] = decl
    P = schema.Plan(raw)
    W = RT.wf_plan(P)
    nets, want = [], []
    for part, p in P.parts.items():
        for i in range(len(RT.for_type(P, p["type"])["taps"])):
            nets.append(f"u_top.{gen_rtl.sv_id(part)}.rst_n_t{i}")
            want.append(W["parts"][part]["release"])
    mx = W["max_release"]
    with tempfile.TemporaryDirectory() as d:
        files = [str(f) for f in gen_rtl.write_rtl(copy.deepcopy(raw), d, rtl_root=str(HERE.parent.parent))]
        assert "u_rstw_rl_" in (Path(d) / "tiny_top.sv").read_text()
        chk = "\n".join(f"        if ({n} === 1'b1 && rel[{k}] < 0) rel[{k}] = cyc + 1;" for k, n in enumerate(nets))
        tb = Path(d) / "tb.sv"
        tb.write_text(f"""`timescale 1ns/1ps
module tb;
    reg clk = 0, rst_n = 0;
    always #0.5 clk = ~clk;
    reg [31:0] din = 0;
    wire [31:0] dout;
    tiny_top u_top (.clk(clk), .rst_n(rst_n), .din(din), .dout(dout));
    integer cyc = -{mx + 20}, k;
    integer rel [0:{len(nets) - 1}];
    initial for (k = 0; k < {len(nets)}; k = k + 1) rel[k] = -1;
    always @(posedge clk) begin
        #0.1;
{chk}
        if (cyc == -1) rst_n = 1;
        cyc = cyc + 1;
    end
    initial begin
        repeat ({2 * mx + 40}) @(posedge clk);
        for (k = 0; k < {len(nets)}; k = k + 1) $display("REL %0d %0d", k, rel[k]);
        $finish;
    end
endmodule
""")
        exe = str(Path(d) / "a.out")
        subprocess.run(["iverilog", "-g2012", "-o", exe, str(tb)] + files + [str(HERE / "examples" / "tiny_leaves.sv")],
                       check=True)
        out = subprocess.run(["vvp", "-n", exe], capture_output=True, text=True).stdout
        import re
        assert [int(x) for x in re.findall(r"REL \d+ (-?\d+)", out)] == want, out[-1500:]


def test_relay_budget_updates_exact_monitor_edge_and_recomputes_root():
    observed = dict(src="west", dst="root", seam=True, boot_transport_extra_cycles=3)
    other = dict(src="north", dst="root", seam=False, boot_transport_extra_cycles=1)
    budget = dict(ready_at_glue_max_cycles=54, raw_reset_release_max_cycles=8, ring_train_max_cycles=21,
                  local_registered_depths={"root": 3, "west": 2, "north": 15}, physical_clock_phase_qualified=True)
    side = dict(collector=dict(root="root", edges=[observed, other], boot_budget=budget))
    rows = [dict(src="west", dst="root", bundle="west", relays=11)]
    report = RP.reprice_monitor_budget(side, rows, raw_release_cycles=18)
    assert report["previous_root_cycles"] == 54
    assert report["reconstructed_previous_root_cycles"] == 55
    assert report["root_cycles"] == budget["ready_at_glue_max_cycles"] == 76
    assert report["raw_reset_cycles"] == budget["raw_reset_release_max_cycles"] == 18
    assert [observed["boot_transport_extra_cycles"], other["boot_transport_extra_cycles"]] == [14, 1]
    assert not budget["source_causal_bound_qualified"] and not budget["physical_clock_phase_qualified"]
    assert report["data_cycles_added"] == 0


def test_relay_budget_protects_old_measured_clock_graph():
    side = dict(collector=dict(), source_boot_readiness_contract={"measurement_sha256": "old"})
    assert RP.reprice_monitor_budget(side, []) is None
    side["collector"]["root"] = "root"
    with pytest.raises(RP.RelayError, match="remeasure the emitted boot RTL"):
        RP.reprice_monitor_budget(side, [dict(src="west", dst="root", bundle="west", relays=11)])


def test_die_relay_sites_keep_off_macro_edges_and_tap_columns():
    """PLACE-S81-SVC 12-09: a relay spot 2 um from a macro edge or on a tapcell column cuts the row (DPL-0033)"""
    raw = _tiny()
    P = schema.Plan(raw)
    decl, _rows = RT.plan_die_relays(P)
    boxes = RT._die_hard_boxes(P, RT.CLEAR_UM)
    g = RT._BoxGrid(boxes)
    sites = [xy for d in decl.values() for xy in d["sites_um"]]
    assert sites
    assert not [xy for xy in sites if g.inside(xy)]
    assert not [xy for xy in sites if RT.relay_on_tap_column(P, xy)]
    # the predicate itself: first column at x 4.32 + k * 49.896 of the type frame, clear 4.32 each side
    n = next(n for n, p in P.parts.items() if not P.types[p["type"]].get("hard"))
    x0 = P.to_die(n, (RT.RELAY_TAP_PHASE_UM + 3 * RT.RELAY_TAP_PITCH_UM, 10.0))
    assert RT.relay_on_tap_column(P, x0)
    x1 = P.to_die(n, (RT.RELAY_TAP_PHASE_UM + 3 * RT.RELAY_TAP_PITCH_UM + RT.RELAY_TAP_CLEAR_UM + 1.0, 10.0))
    assert not RT.relay_on_tap_column(P, x1)


@pytest.mark.parametrize("model", ["real", "legacy"])
def test_start_relay_rows_are_sized_with_the_stage_cells_and_say_which_model(model):
    """#779 review: a START relay row holds START_RELAY_FLOPS real flops (start_cell_geom), not 1.08 um each, and the node names the model"""
    import start_cell_geom as G
    saved = G.model()
    G.set_model(model)
    try:
        pv, regions = _pv(), {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}
        RP.start_relays(_P(), pv, regions)
        rl = [n for n in pv["nodes"] if n.get("kind") == "relay"][0]
        w = rl["rect_um"][2] - rl["rect_um"][0]
        assert w == pytest.approx(G.row_width_um(RP.START_RELAY_FLOPS), abs=1e-3) and rl["cell_model"] == model
        assert (w > RP.START_RELAY_FLOPS * 1.08 + 1e-3) == (model == "real")
    finally:
        G.set_model(saved)


# ---- COORD 12-23: jog legs count as straight, existing leaf cells, unplaced edges listed by position -------------------
REG = lambda: {"st:b0": dict(pad=0), "st:b1": dict(pad=0)}


def _built(doc):
    st, segs, meta = RP.load_trunks(doc)
    return st, (segs, meta, RP.by_region(segs, meta))


def _jog_doc(jog):
    doc = _trunks()
    doc["legs"][0]["b_xy_um"] = [455.0, 3.0 + jog]
    return doc


def test_jog_leg_up_to_2_um_is_a_straight_leg_a_larger_bend_is_not():
    for jog, n in ((1.5, 1), (2.0, 1), (2.5, 0), (40.0, 0)):
        st, segs, meta = RP.load_trunks(_jog_doc(jog))
        assert len(segs) == n
        if n:
            assert meta[segs[0]]["jog_um"] == pytest.approx(jog) and segs[0][0][1] == segs[0][1][1] == 3.0      # along the major axis at the source cell
    pv = _pv()
    st, built = _built(_jog_doc(1.5))
    RP.rewrite_provider(pv, st)
    RP.start_relays(_P(), pv, REG(), built, set())
    rl = [n for n in pv["nodes"] if n.get("kind") == "relay"]
    assert len(rl) == 1 and rl[0]["site_jog_um"] == pytest.approx(1.5) and rl[0]["clock_tap"].startswith("trunk")
    assert RP._site_stats(pv)["relays_on_jog_legs"] == 1 and RP._site_stats(pv)["max_site_jog_um"] == pytest.approx(1.5)
    pv = _pv()
    st, built = _built(_jog_doc(2.5))
    RP.rewrite_provider(pv, st)
    with pytest.raises(RP.RelayError):                                   # a real bend is not a site
        RP.start_relays(_P(), pv, REG(), built, set())


def _shift_rect(pv, sid, dx):
    n = [x for x in pv["nodes"] if x["id"] == sid][0]
    n["rect_um"] = [n["rect_um"][0] + dx, n["rect_um"][1], n["rect_um"][2] + dx, n["rect_um"][3]]
    for e in pv["edges"]:
        if e.get("dst_stage") == sid:
            e["dst_rect_um"] = n["rect_um"]
        if e.get("src_stage") == sid:
            e["src_rect_um"] = n["rect_um"]


def _biased_pv(side):
    """b0 -> b1 with the stage rect of one end pushed 60 um further from the (unchanged) clock nodes: that end's hop alone binds"""
    pv = _pv()
    _shift_rect(pv, "b1", 60.0) if side == "dst" else _shift_rect(pv, "b0", -60.0)
    return pv


def _tightest(side):
    """smallest SITE_MAX at which the only relay of the edge has a site on the straight built leg (jog 0)"""
    pv0 = _biased_pv(side)
    st, built0 = _built(_trunks())
    RP.rewrite_provider(pv0, st)
    src, dst = pv0["nodes"]
    ca, cb = tuple(src["clock_node_xy_um"]), tuple(dst["clock_node_xy_um"])
    tg = RP._along(ca, cb, 0.5 * (abs(cb[0] - ca[0]) + abs(cb[1] - ca[1])))
    w = RP.G.row_width_um(RP.START_RELAY_FLOPS)
    return min(max(SP.hop(src["rect_um"], r), SP.hop(r, dst["rect_um"]))
               for c, _sg in RP.trunk_sites(tg, built0[0]) for side_ in (1, -1) for j in (0, 1, -1, 2, -2, 3, -3, 4, -4)
               for r in [RP.flop_rect(c, side_, j, RP.START_RELAY_FLOPS, w)])


@pytest.mark.parametrize("side", ["src", "dst"])
def test_jog_is_added_to_the_hop_measured_from_a_site_on_a_jog_leg(monkeypatch, side):
    best = _tightest(side)
    monkeypatch.setattr(RP, "TRUNK", 10000.0)           # one relay
    monkeypatch.setattr(RP, "SITE_MAX", best + 0.01)

    def run(doc):
        pv = _biased_pv(side)
        st, built = _built(doc)
        RP.rewrite_provider(pv, st)
        return pv, RP.start_relays(_P(), pv, REG(), built, set())
    run(_trunks())                                      # no jog: the tight reach still has a site
    with pytest.raises(RP.RelayError):                  # jog 1.5: the same reach has none (hop + jog > reach)
        run(_jog_doc(1.5))
    monkeypatch.setattr(RP, "SITE_MAX", best + 1.5 + 0.01)
    pv, rows = run(_jog_doc(1.5))                       # with the jog paid for in the reach it is placed
    assert rows[0]["relays"] == 1 and max(rows[0]["hops_um"]) + 1.5 <= RP.SITE_MAX + 1e-9


def _leaf_doc(cells, rules=None, far_leg=True):
    doc = _trunks()
    if far_leg:                                          # the only built leg is 2000 um away: no leg site
        doc["legs"][0].update(a_xy_um=[2.0, 2000.0], b_xy_um=[455.0, 2000.0])
    doc["leaf_cells"] = cells
    doc["leaf_rules"] = rules or dict(max_sinks=34, span_um=300.0, tap_load_ff=3.0, max_load_ff=102.0)
    return doc


def _leaf(cell="b7", xy=(230.0, 3.0), sinks=5, bbox=(200.0, 0.0, 260.0, 20.0), region="R0"):
    return dict(cell=cell, xy_um=list(xy), net="nleaf", sinks=sinks, region=region, bbox_um=list(bbox))


def _leaf_run(doc, pv=None, unplaced=None, **lim):
    pv = pv or _pv()
    st, built = _built(doc)
    RP.rewrite_provider(pv, st)
    pool = RP.LeafPool(doc, **lim)
    return pv, pool, RP.start_relays(_P(), pv, REG(), built, set(), unplaced=unplaced, leaves=pool)


def test_relay_hangs_on_an_existing_leaf_cell_when_no_leg_has_a_site():
    pv, pool, rows = _leaf_run(_leaf_doc([_leaf()]))
    rl = [n for n in pv["nodes"] if n.get("kind") == "relay"][0]
    assert rl["leaf_cell"] == "b7" and rl["clock_tap"] == "leaf b7" and rl["site_net"] == "nleaf" and rl["clock_node_xy_um"] == [230.0, 3.0]
    assert pool.added == {"b7": 1} and pool.cells["b7"]["bbox_um"][2] >= 260.0 and not SP.check(_P(), pv)["errors"]
    assert RP._site_stats(pv)["relays_on_leaf_cells"] == 1
    pv = _pv()                                           # without the pool the same file has no site
    st, built = _built(_leaf_doc([_leaf()]))
    RP.rewrite_provider(pv, st)
    with pytest.raises(RP.RelayError):
        RP.start_relays(_P(), pv, REG(), built, set())


@pytest.mark.parametrize("what", ["sinks", "span", "load", "region", "reach"])
def test_leaf_cell_rules_are_enforced(what):
    leaf = _leaf()
    rules = None
    if what == "sinks":
        leaf["sinks"] = 34
    if what == "span":
        leaf["bbox_um"] = [232.0, 0.0, 531.5, 20.0]          # 299.5 wide: the relay row beside the cell (x from 230.5) pushes it over 300
    if what == "load":
        rules = dict(max_sinks=34, span_um=300.0, tap_load_ff=3.0, max_load_ff=15.0)          # 5 + 1 sinks x 3 fF = 18 > 15
    if what == "region":
        leaf["region"] = "R9"
    if what == "reach":
        leaf["xy_um"] = [230.0, 400.0]
    with pytest.raises(RP.RelayError):
        _leaf_run(_leaf_doc([leaf], rules))
    ok_leaf = _leaf(sinks=33, bbox=(232.0, 0.0, 500.0, 20.0))        # control: inside every limit it is placed
    pv, pool, _ = _leaf_run(_leaf_doc([ok_leaf]))
    assert pool.added == {"b7": 1}


def test_leaf_limits_can_only_be_lowered_and_the_file_must_state_them():
    doc = _leaf_doc([_leaf(sinks=20)])
    with pytest.raises(RP.RelayError):
        _leaf_run(doc, max_sinks=20)                    # caller lowers 34 -> 20: 21 sinks refused
    assert RP.LeafPool(doc, max_sinks=99).max_sinks == 34
    assert RP.LeafPool(doc, max_load_ff=999.0).max_load == 102.0 and RP.LeafPool(doc, max_load_ff=60.0).max_load == 60.0
    del doc["leaf_rules"]["span_um"]
    with pytest.raises(RP.RelayError, match="span_um"):
        RP.LeafPool(doc)


def _long_pv(x1=700.0):
    pv = _pv()
    b1 = pv["nodes"][1]
    dx = x1 - 460.0
    b1["rect_um"] = [b1["rect_um"][0] + dx, b1["rect_um"][1], b1["rect_um"][2] + dx, b1["rect_um"][3]]
    b1["clock_node_xy_um"][0] += dx
    for e in pv["edges"]:
        if e.get("dst_stage") == "b1":
            e["dst_rect_um"] = b1["rect_um"]
        if e.get("src_stage") == "b1":
            e["src_rect_um"] = b1["rect_um"]
    return pv


def test_edges_without_a_site_are_listed_by_position_and_leave_nothing_behind(monkeypatch):
    doc = _leaf_doc([_leaf()])                          # a site for the first of two relays only (target near x = 233)
    doc["stages"]["b1"]["clock_node_xy_um"] = [700.5, 3.0]
    pv = _long_pv()
    st, built = _built(doc)
    RP.rewrite_provider(pv, st)
    before = copy.deepcopy(pv)
    regions, pool, unpl = REG(), RP.LeafPool(doc), []
    bb = list(pool.cells["b7"]["bbox_um"])
    held = []
    monkeypatch.setattr(RP.Grid, "add", lambda self, r, _a=RP.Grid.add: (held.append(tuple(r)), _a(self, r))[1] if self.B == 50.0 else _a(self, r))
    monkeypatch.setattr(RP.Grid, "remove", lambda self, r, _rm=RP.Grid.remove: (held.remove(tuple(r)), _rm(self, r))[1] if self.B == 50.0 else _rm(self, r))
    rows = RP.start_relays(_P(), pv, regions, built, set(), unplaced=unpl, leaves=pool)
    assert len(held) == len(pv["nodes"])                # only the two stage rects stay in the occupancy grid: the first relay's rect was taken back
    assert rows == [] and len(unpl) == 1 and unpl[0]["src"] == "b0" and unpl[0]["dst"] == "b1" and unpl[0]["relay_index"] == 2
    assert unpl[0]["hop_um"] > 300 and len(unpl[0]["target_xy_um"]) == 2 and unpl[0]["src_rect_um"] == pv["nodes"][0]["rect_um"]
    assert pv == before and regions == REG()            # nodes, edges and pad untouched: no half-placed chain
    assert pool.added == {"b7": 0} and pool.cells["b7"]["bbox_um"] == bb       # the leaf was given back
    pv2 = _long_pv()
    RP.rewrite_provider(pv2, st)
    with pytest.raises(RP.RelayError):
        RP.start_relays(_P(), pv2, REG(), built, set(), leaves=RP.LeafPool(doc))      # without a list: still an error


def test_plan_list_unplaced_raises_unplaced_with_the_list_and_the_stats(monkeypatch):
    doc = _leaf_doc([_leaf()])
    doc["stages"]["b1"]["clock_node_xy_um"] = [700.5, 3.0]
    pv = _long_pv()
    raw = dict(clock=dict(landing_network=dict(start_tree=dict(provider=pv), edges=[])))
    monkeypatch.setattr(RP.S, "Plan", lambda r: _P())   # the stub plan object of these tests
    try:
        RP.plan(raw, dict(count_aligned=dict(regions={"st:b0": dict(pad=0), "st:b1": dict(pad=0)})), trunks_doc=doc, list_unplaced=True)
    except RP.Unplaced as ex:
        assert len(ex.unplaced) == 1 and ex.stats["relays"] == 0
    else:
        raise AssertionError("expected Unplaced")


def test_cli_flags_leaf_and_list_unplaced_are_on_the_plan_subcommand(tmp_path, capsys):
    import json
    args = ["plan", str(tmp_path / "p.json"), str(tmp_path / "s.json"), "--out-plan", str(tmp_path / "op.json"), "--out-sidecar",
            str(tmp_path / "os.json"), "--report", str(tmp_path / "r.json")]
    for n in ("p.json", "s.json"):
        (tmp_path / n).write_text("{}")
    # the parser must accept the new flags (a stub plan() returns an Unplaced so the report path is exercised; exit code 3)
    seen = {}

    def fake(raw, side, skip, trunks_doc, reset, leaf_limits=None, list_unplaced=False):
        seen.update(lim=leaf_limits, lst=list_unplaced)
        raise RP.Unplaced([dict(src="a", dst="b")], [], dict(relays=0, relays_on_jog_legs=0, relays_on_leaf_cells=0))
    orig = RP.plan
    RP.plan = fake
    try:
        rc = RP.main(args + ["--leaf-max-sinks", "20", "--leaf-max-load-ff", "50", "--list-unplaced"])
    finally:
        RP.plan = orig
    assert rc == 3 and seen == dict(lim=dict(max_sinks=20, max_load_ff=50.0), lst=True)
    rep = json.loads((tmp_path / "r.json").read_text())
    assert rep["status"] == "UNPLACED" and rep["start"]["unplaced"] == [dict(src="a", dst="b")] and not (tmp_path / "op.json").exists()


def _two_edge_pv():
    """two parallel b -> b edges of 460 um, the second 20 um further up: both want the same leaf cell"""
    pv = _pv()
    n0 = copy.deepcopy(pv)
    shift = lambda r: [r[0], r[1] + 20.0, r[2], r[3] + 20.0]
    nodes2 = []
    for n in n0["nodes"]:
        m = copy.deepcopy(n)
        m.update(id=n["id"] + "x", region=n["region"] + "x", rect_um=shift(n["rect_um"]), clock_node=n["clock_node"] + "x",
                 clock_node_xy_um=[n["clock_node_xy_um"][0], n["clock_node_xy_um"][1] + 20.0], clock_port=n["clock_port"] + "x",
                 parent=(n["parent"] + "x") if n["parent"] else None)
        nodes2.append(m)
    pv["nodes"] += nodes2
    pv["edges"].append(dict(pv["edges"][0], src_stage="b0x", dst_stage="b1x", src_rect_um=nodes2[0]["rect_um"], dst_rect_um=nodes2[1]["rect_um"]))
    return pv


def test_two_relays_wanting_one_leaf_cell_count_its_sinks():
    doc = _leaf_doc([_leaf(sinks=32)])                   # 34 is the limit: room for two relays (2 x 1 tap)
    doc["stages"].update(b0x=dict(doc["stages"]["b0"], clock_node="c0", clock_node_xy_um=[2.0, 23.0]),
                         b1x=dict(doc["stages"]["b1"], clock_node="c1", clock_node_xy_um=[455.0, 23.0]))
    st, built = _built(doc)
    pv = _two_edge_pv()
    RP.rewrite_provider(pv, st)
    pool = RP.LeafPool(doc)
    reg = dict(REG(), **{"st:b0x": dict(pad=0), "st:b1x": dict(pad=0)})
    rows = RP.start_relays(_P(), pv, reg, built, set(), leaves=pool)
    assert len(rows) == 2 and pool.added == {"b7": 2}    # the second relay sees the first on the same cell
    doc = _leaf_doc([_leaf(sinks=33)])                   # one place left: the second edge has no site and is listed
    doc["stages"].update(b0x=dict(doc["stages"]["b0"], clock_node="c0", clock_node_xy_um=[2.0, 23.0]),
                         b1x=dict(doc["stages"]["b1"], clock_node="c1", clock_node_xy_um=[455.0, 23.0]))
    st, built = _built(doc)
    pv = _two_edge_pv()
    RP.rewrite_provider(pv, st)
    pool, unpl = RP.LeafPool(doc), []
    rows = RP.start_relays(_P(), pv, dict(reg), built, set(), unplaced=unpl, leaves=pool)
    assert len(rows) == 1 and len(unpl) == 1 and pool.added == {"b7": 1}
    with pytest.raises(RP.RelayError):
        RP.start_relays(_P(), _two_edge_pv_rewritten(doc, st), dict(reg), built, set(), leaves=RP.LeafPool(doc))


def _two_edge_pv_rewritten(doc, st):
    pv = _two_edge_pv()
    RP.rewrite_provider(pv, st)
    return pv


def test_trunk_file_must_be_bound_to_this_plan(tmp_path, capsys):
    import hashlib
    import json
    plan_path = tmp_path / "p.json"
    plan_path.write_text("{}")
    (tmp_path / "s.json").write_text("{}")
    sha = hashlib.sha256(plan_path.read_bytes()).hexdigest()
    args = ["plan", str(plan_path), str(tmp_path / "s.json"), "--out-plan", str(tmp_path / "op.json"), "--out-sidecar", str(tmp_path / "os.json"),
            "--report", str(tmp_path / "r.json"), "--trunks", str(tmp_path / "t.json")]
    for bind, want in (("", "no plan_sha256"), ("0" * 64, "STALE")):
        (tmp_path / "t.json").write_text(json.dumps(dict(_trunks(), plan_sha256=bind)))
        assert RP.main(args) == 2 and want in capsys.readouterr().err
    (tmp_path / "t.json").write_text(json.dumps(dict(_trunks(), plan_sha256=sha)))
    orig = RP.plan
    RP.plan = lambda *a, **k: (_ for _ in ()).throw(RP.RelayError("reached plan()"))     # past the binding check
    try:
        assert RP.main(args) == 2 and "reached plan()" in capsys.readouterr().err
    finally:
        RP.plan = orig


def test_relays_on_leaf_cells_require_the_start_windows_to_be_proved_again(monkeypatch):
    doc = _leaf_doc([_leaf()])
    pv = _pv()
    raw = dict(clock=dict(landing_network=dict(start_tree=dict(provider=pv), edges=[])))
    monkeypatch.setattr(RP.S, "Plan", lambda r: _P())
    _r, _s, rep = RP.plan(raw, dict(count_aligned=dict(regions=REG())), trunks_doc=doc, reset=False)
    assert rep["built_clock"]["relays_on_leaf_cells"] == 1 and rep["built_clock"]["proof_required"] == ["start_windows"]
    pv2 = _pv()
    _r, _s, rep = RP.plan(dict(clock=dict(landing_network=dict(start_tree=dict(provider=pv2), edges=[]))), dict(count_aligned=dict(regions=REG())),
                          trunks_doc=_trunks(), reset=False)
    assert rep["built_clock"]["relays_on_leaf_cells"] == 0 and rep["built_clock"]["proof_required"] == []
