"""Tests for tools/die_plan/route_supply.py (PLAN-ROUTE-1, advisory plan-time routing supply vs demand)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_supply as rs  # noqa: E402


def lef(path, name, w, h, layers):
    obs = "".join(f"    LAYER {L} ;\n      RECT 0 0 {w} {h} ;\n" for L in layers)
    path.write_text(f"MACRO {name}\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE {w} BY {h} ;\n"
                    f"  OBS\n{obs}  END\nEND {name}\nEND LIBRARY\n")


def pins(path, side_x, n, h, bus="d"):
    path.write_text(json.dumps({"pins": [{"name": f"{bus}[{i}]", "layer": "M5", "x": side_x,
                                          "y": 5 + i * (h - 10) / max(n - 1, 1)} for i in range(n)]}))


def plan(tmp, layers_a=("M1", "M2", "M3", "M4", "M5"), n=4000, macro=True):
    """two small cores left/right of a tall blocking macro; core_conns joins them across it."""
    lef(tmp / "blk.lef", "blk", 200, 400, layers_a)
    lef(tmp / "c.lef", "c", 40, 400, ("M1", "M2", "M3", "M4", "M5"))
    pins(tmp / "a.json", 40, n, 400, "d")
    pins(tmp / "b.json", 0, n, 400, "d")
    hc = [dict(inst="u_a", module="c", origin_um=[10, 50], outline_um=[40, 400], orient="R0", lef="c.lef",
               pins_file="a.json"),
          dict(inst="u_b", module="c", origin_um=[350, 50], outline_um=[40, 400], orient="R0", lef="c.lef",
               pins_file="b.json")]
    if macro:
        hc.append(dict(inst="u_m", module="blk", origin_um=[100, 0], outline_um=[200, 500], orient="R0",
                       lef="blk.lef", pins_file="none.json"))
    P = {"schema": "opentallas.die_plan.v1", "die": {"name": "tst"},
         "partition_types": {"t": {"outline_um": [400, 500], "hard_cores": hc}}}
    (tmp / "plan.json").write_text(json.dumps(P))
    (tmp / "core_conns.json").write_text(json.dumps({"t": {"u_a": {"d": ["core:u_b"]}, "u_b": {"d": ["core:u_a"]}}}))
    return tmp / "plan.json"


def run(tmp, *extra):
    out = tmp / "out"
    rc = rs.main([str(tmp / "plan.json"), "--die", "tst", "--repo", str(tmp), "--out", str(out),
                  "--core-conns", str(tmp / "core_conns.json"), "--release-cache", str(tmp / "nope.json"),
                  "--views", str(tmp / "noviews.json")] + list(extra))
    d = json.loads((out / "route_supply_tst.json").read_text())
    return rc, d["rows"][0], (out / "route_supply_tst.tsv").read_text()


def test_macro_crossing_flags_h_over_core(tmp_path):
    plan(tmp_path, n=8000)
    rc, r, tsv = run(tmp_path)
    assert rc == 0                                    # advisory: never a failing exit
    assert r["verdict"] == "FLAG"
    assert r["worst"]["dir"] == "H" and r["worst"]["region"] in ("core", "street")
    assert r["regions"]["core_H"]["p99"] > 1.0
    assert r["worst"]["layer"] == "M6" or r["worst"]["region"] != "core"
    assert tsv.splitlines()[0].startswith("die\ttype\tverdict")


def test_no_macro_same_nets_ok(tmp_path):
    plan(tmp_path, macro=False, n=1500)
    _, r, _ = run(tmp_path)
    assert r["regions"].get("open_H", {}).get("p99", 0) < 1.0


def test_memory_macro_is_classified_from_lef_not_name(tmp_path):
    plan(tmp_path, layers_a=("M1", "M2", "M3", "M4"), n=1500)
    _, r, _ = run(tmp_path)
    assert r["mem_macros"] == 1                         # OBS top M4 -> SRAM/ROM class, name "blk" says nothing
    assert "mem_H" in r["regions"]


def test_template_lef_is_capped_and_views_table_wins(tmp_path):
    plan(tmp_path, layers_a=("M1", "M2", "M3", "M4", "M5", "M6", "M7"), n=1500)
    _, r, _ = run(tmp_path)
    assert any(k.startswith("plan-template") for k in r["obs_src"])
    assert "blk" in r["provisional_children"]
    (tmp_path / "views.json").write_text(json.dumps({"views": {"blk": {"obs_top": "M7", "src": "signed"}}}))
    out = tmp_path / "out2"
    rs.main([str(tmp_path / "plan.json"), "--die", "tst", "--repo", str(tmp_path), "--out", str(out),
             "--core-conns", str(tmp_path / "core_conns.json"), "--release-cache", str(tmp_path / "nope.json"),
             "--views", str(tmp_path / "views.json")])
    r2 = json.loads((out / "route_supply_tst.json").read_text())["rows"][0]
    assert "blk" not in r2["provisional_children"]
    # a signed view blocking M6/M7 removes the only H/V layers over the macro -> worse than the capped template
    assert r2["regions"]["core_H"]["p99"] > r["regions"]["core_H"]["p99"]


def test_porous_need_free_reported(tmp_path):
    plan(tmp_path, n=2500)
    _, r, _ = run(tmp_path)
    p = r["porous"]["H"]
    assert p["layer"] == "M4"
    assert p["need_free"] is None or 0.0 <= p["need_free"] <= 1.0
    assert p["p99_all_free"] <= p["p99_now"]


def test_pin_table_shapes():
    assert list(rs._pin_iter({"pins": [{"name": "a[0]", "x": 1, "y": 2}]})) == [("a[0]", [1, 2])]
    assert list(rs._pin_iter([{"name": "b", "xy_um": [3, 4]}])) == [("b", [3, 4])]
    assert list(rs._pin_iter({"pins": {"c": [5, 6]}})) == [("c", [5, 6])]


def test_density_from_measured_cells_and_cohort_base(tmp_path):
    plan(tmp_path, macro=False, n=200)
    P = json.loads((tmp_path / "plan.json").read_text())
    P["partition_types"]["t__cl0123abcd"] = P["partition_types"]["t"]
    (tmp_path / "plan.json").write_text(json.dumps(P))
    (tmp_path / "cells.json").write_text(json.dumps({"tst": {"t": {"cells": 100000, "src": "synth"}}}))
    out = tmp_path / "outd"
    rs.main([str(tmp_path / "plan.json"), "--die", "tst", "--repo", str(tmp_path), "--out", str(out),
             "--core-conns", str(tmp_path / "core_conns.json"), "--release-cache", str(tmp_path / "nope.json"),
             "--views", str(tmp_path / "noviews.json"), "--cells", str(tmp_path / "cells.json")])
    rows = {r["type"]: r for r in json.loads((out / "route_supply_tst.json").read_text())["rows"]}
    for n in ("t", "t__cl0123abcd"):
        # soft area = outline minus the two cores; measured synth counts the type top only
        assert rows[n]["soft_um2"] < 400 * 500
        assert rows[n]["regions"]["dens_A"]["p99"] == round(100000 / rows[n]["soft_um2"], 4)   # > 0.5 >= 0.42
        assert rows[n]["verdict"] == "FLAG" and rows[n]["flag_regions"][0][0] == "dens_A"
    assert "base of" in rows["t__cl0123abcd"]["cells_basis"]


def test_flags_append_and_watch_skip_unchanged(tmp_path):
    import route_supply_flags as F
    import route_supply_watch as W
    plan(tmp_path, n=8000)
    rc, _, _ = run(tmp_path)
    tsv = tmp_path / "FLAGS.tsv"
    F.main([str(tmp_path / "out"), "--tsv", str(tsv), "--stamp", "s1", "--plans", f"tst={tmp_path / 'plan.json'}"])
    lines = tsv.read_text().splitlines()
    assert lines[0].split("\t")[:3] == ["stamp", "main", "die"] and len(lines) == 2
    row = dict(zip(lines[0].split("\t"), lines[1].split("\t")))
    assert row["flagged"] == "yes" and row["plan_sha"] == F.sha(tmp_path / "plan.json")
    pl = tmp_path / "plans.jsonl"
    pl.write_text(json.dumps({"die": "tst", "plan": "plan.json", "refs": []}) + "\n")
    W.main(["--repo", str(tmp_path), "--tsv", str(tsv), "--out-root", str(tmp_path / "w"), "--plans", str(pl)])
    assert len(tsv.read_text().splitlines()) == 2          # same plan sha: nothing re-run, nothing appended


def test_grt_transition_halving_m6_over_m5_obs(tmp_path):
    """OpenROAD halves M6 over a macro M5 OBS (adjustTransitionLayers): core_H doubles vs --no grt rules."""
    plan(tmp_path, n=2500)
    _, r1, _ = run(tmp_path)
    rs_cfg = rs.DEFAULTS.copy()
    obs = {L: rs.np.zeros((1, 1)) for L in rs.LAYERS}
    obs["M5"][:] = 1.0
    obs["M6"][:] = 0.0
    rs.grt_macro_rules(obs)
    assert obs["M7"][0, 0] == 0.0                      # M7 inherits M6 OBS only
    obs["M6"][:] = 1.0
    rs.grt_macro_rules(obs)
    assert obs["M7"][0, 0] == 1.0
    assert "M6" in rs.GRT_TRANSITION and "M2" not in rs.GRT_TRANSITION
    assert r1["regions"]["core_H"]["p99"] > 1.0 and rs_cfg["bin_um"] > 0


def test_kit_lef_replaces_whole_block_template(tmp_path):
    """a plan M1-M7 template defers to the kit's real view LEF (route_supply_kit_views.json) when one exists."""
    plan(tmp_path, layers_a=("M1", "M2", "M3", "M4", "M5", "M6", "M7"), n=1500)
    _, r0, _ = run(tmp_path)
    kv = tmp_path / "kv.json"
    kv.write_text(json.dumps({"tst": {"blk": {"obs": {"M1": .9, "M2": .9, "M3": .5, "M4": .4, "M5": .25,
                                                      "M6": .1, "M7": .1}}}}))
    _, r1, _ = run(tmp_path, "--kit-views", str(kv))
    assert any(k.startswith("plan-template") for k in r0["obs_src"])
    assert "kit-lef" in r1["obs_src"] and not any(k.startswith("plan-template") for k in r1["obs_src"])
    assert r1["regions"]["core_H"]["p99"] < r0["regions"]["core_H"]["p99"]   # porous real view frees M4/M6


def test_margin_default_and_what_if_options_run(tmp_path):
    plan(tmp_path, n=2500)
    assert rs.DEFAULTS["margin_bins"] == 9
    _, r9, _ = run(tmp_path)
    _, r2, _ = run(tmp_path, "--margin-bins", "2")
    _, rw, _ = run(tmp_path, "--pin-escape", "--station-spread")
    assert r9["regions"]["core_H"]["p99"] <= r2["regions"]["core_H"]["p99"] + 1e-9   # wider detour pool never worse
    assert rw["verdict"] in ("FLAG", "ok")


def test_grt_edge_halving_mode_between_full_and_none(tmp_path):
    """GRT-PATCH-1 edge image: halving only within K gcells of macro edges/pins -> core_H between stock and none."""
    plan(tmp_path, n=2500)
    _, rf, _ = run(tmp_path)
    _, re_, _ = run(tmp_path, "--grt-halving", "edge", "--grt-edge-gcells", "2")
    _, rb, _ = run(tmp_path, "--grt-halving", "edge", "--grt-edge-gcells", "400")
    _, rn, _ = run(tmp_path, "--grt-halving", "none")
    f, e, b, n = (r["regions"]["core_H"]["p99"] for r in (rf, re_, rb, rn))
    assert n <= e <= f and n < f
    assert abs(b - f) < 1e-6                           # K beyond the macro half-width = the stock image
    g = rs.Grid(400, 500, 10.8)
    w = rs.grt_halving_weight(g, [(100, 0, 300, 500, {"inst": "m"})], {"m": [("d", 200, 250)]}, 2)
    assert 0.1 < w[0, 9] < 0.3                         # edge bin: only the 1.17 um band along x=100 and y=0
    assert w[10, 15] == 0.0 and w[23, 18] > 0.0         # interior: halved only around the pin at (200, 250)
    assert w.max() <= 1.0


def test_grt_edge_modes_follow_grt_patch_1(tmp_path):
    """edge (OBS tile union boundary + all pins incl. PG on L-1/L/L+1) vs edge_outline (instance bbox + signal pins):
    a porous M5 view with PG straps stays halved under edge and is freed inside under edge_outline."""
    plan(tmp_path, n=2500)
    strips = "".join(f"      RECT {x} 0 {x + 2} 400 ;\n" for x in range(0, 200, 4))
    straps = "".join(f"        RECT {x} 0 {x + 0.3} 400 ;\n" for x in range(3, 200, 3))
    lefp = tmp_path / "blk.lef"
    lefp.write_text(
        "MACRO blk\n  CLASS BLOCK ;\n  ORIGIN 0 0 ;\n  SIZE 200 BY 400 ;\n"
        "  PIN VDD\n    USE POWER ;\n    PORT\n      LAYER M7 ;\n" + straps + "    END\n  END VDD\n  OBS\n"
        + "".join(f"    LAYER {L} ;\n      RECT 0 0 200 400 ;\n" for L in ("M1", "M2", "M3", "M4"))
        + "    LAYER M5 ;\n" + strips + "  END\nEND blk\nEND LIBRARY\n")
    rs._LEF_CACHE.clear()
    rs._EDGE_CACHE.clear()
    _, pf, _ = run(tmp_path)
    _, pe, _ = run(tmp_path, "--grt-halving", "edge")
    _, po, _ = run(tmp_path, "--grt-halving", "edge_outline")
    # region p99 also sees the cores beside the macro; the per-tile shares are checked below
    assert max(po["regions"]["core_H"]["p99"], pe["regions"]["core_H"]["p99"]) <= pf["regions"]["core_H"]["p99"]
    sh = rs.lef_edge_share(lefp, 2, rs.GRT_GCELL_UM)
    assert sh["M5"] > 0.95                     # 2-um strips: every OBS tile within 2 gcells of a free tile
    assert sh["M3"] < 0.05                     # solid M3, no pins on M3/M4/M5: only the rim
    assert sh["M4"] < 0.05 and sh["M5"] > sh["M4"]
    sh6 = rs.edge_share(rs.lef_shapes(lefp.read_text()), (2,), rs.GRT_GCELL_UM)["2"]
    assert sh6 == sh
    g = rs.Grid(400, 500, 10.8)
    mr = [(100, 0, 300, 400, {"inst": "m"})]
    rs._VIEW_SRC.clear()
    rs._VIEW_SRC["m"] = ("lef", lefp)
    w = rs.grt_halving_weight_obs(g, rs.coverage(g, mr), mr, {}, 2, {}, [])
    wo = rs.grt_halving_weight(g, mr, {}, 2)
    assert w["M5"][18, 18] > 0.95 and wo[18, 18] == 0.0
    # PG straps on M7 (L+1 of M6) only count for B = M5
    solid = tmp_path / "s.lef"
    solid.write_text(lefp.read_text().replace(strips, "      RECT 0 0 200 400 ;\n"))
    assert rs.lef_edge_share(solid, 2, rs.GRT_GCELL_UM)["M5"] > 0.9   # straps every 3 um, halo 2 gcells


def test_core_conns_from_plan_dir_and_refs_merged_per_type(tmp_path):
    """a materialised plan dir (HBM) carries core_conns.json beside die_plan.json: route_supply reads it (and .gz in a
    ref dir) instead of falling back to the all-core centroid; the plan dir wins per type over the die dir."""
    import gzip
    plan(tmp_path, n=1500)
    pd = tmp_path / "por"
    pd.mkdir()
    (pd / "plan.json").write_text((tmp_path / "plan.json").read_text())
    out = tmp_path / "o"
    rs.main([str(pd / "plan.json"), "--die", "tst", "--repo", str(tmp_path), "--out", str(out),
             "--release-cache", str(tmp_path / "nope.json"), "--views", str(tmp_path / "noviews.json")])
    r0 = json.loads((out / "route_supply_tst.json").read_text())["rows"][0]
    assert r0["model"] == "fallback"
    (pd / "core_conns.json").write_text((tmp_path / "core_conns.json").read_text())
    rs.main([str(pd / "plan.json"), "--die", "tst", "--repo", str(tmp_path), "--out", str(out),
             "--release-cache", str(tmp_path / "nope.json"), "--views", str(tmp_path / "noviews.json")])
    r1 = json.loads((out / "route_supply_tst.json").read_text())["rows"][0]
    assert r1["model"] == "core_conns" and r1["conns_src"].endswith("por/core_conns.json")
    ref = tmp_path / "physical" / "die_plan" / "old"
    ref.mkdir(parents=True)
    with gzip.open(ref / "core_conns.json.gz", "wt") as f:
        json.dump({"t": {}, "t2": {"u_a": {"d": ["core:u_b"]}}}, f)
    src = rs.conns_sources(tmp_path / "nodie", pd, [str(ref)])
    assert [p.name for p in src] == ["core_conns.json", "core_conns.json.gz"]
    m = rs.load_conns(tmp_path / "nodie", None, pd, [str(ref)])
    assert set(m) == {"t", "t2"} and m["t"]["u_a"]["d"] == ["core:u_b"]        # plan dir wins for t


def test_stale_bus_name_goes_to_nearest_same_direction_face_bus(tmp_path):
    plan(tmp_path, n=400)
    P = json.loads((tmp_path / "plan.json").read_text())
    P["partition_types"]["t"]["buses"] = [{"name": "N_i", "dir": "in", "face": "W", "width": 400, "window_um": [50, 450]}]
    (tmp_path / "plan.json").write_text(json.dumps(P))
    (tmp_path / "core_conns.json").write_text(json.dumps({"t": {"u_a": {"d": ["bus:OLD7_i", "tap:u_a"]},
                                                                "u_b": {"d": ["core:u_a"]}}}))
    _, r, _ = run(tmp_path)
    assert any("nearest same-direction face bus" in n for n in r["notes"])
    assert not any("not placed" in n for n in r["notes"])          # tap: is the clock, not unresolved


def test_core_dest_with_port_suffix_resolves(tmp_path):
    """core_conns_from_bind writes core:<inst>.<port>; route_supply resolves it to the core like core:<inst>."""
    plan(tmp_path, n=800)
    _, r0, _ = run(tmp_path)
    (tmp_path / "core_conns.json").write_text(json.dumps({"t": {"u_a": {"d": ["core:u_b.d"]}, "u_b": {"d": ["core:u_a.d"]}}}))
    _, r1, _ = run(tmp_path)
    assert not any("not placed" in n for n in r1["notes"])
    assert abs(r1["regions"]["core_H"]["p99"] - r0["regions"]["core_H"]["p99"]) < 1e-6
    assert rs._names_core(["core:u_a.d"], "u_a") and not rs._names_core(["core:u_a.x.y"], "u_a")


def _t51_like(tmp, obs_max=True):
    """two abutting solid M1-M7 children (native split) tiling the outline; a 1104-bit E->W ft slot whose stations
    live inside both children (stations_in)."""
    L7 = ("M1", "M2", "M3", "M4", "M5", "M6", "M7")
    lef(tmp / "w.lef", "cw", 300, 480, L7)
    lef(tmp / "e.lef", "ce", 380, 480, L7)
    hc = [dict(inst="u_w", module="cw", origin_um=[8, 10], outline_um=[300, 480], orient="R0", lef="w.lef",
               pins_file="none.json"),
          dict(inst="u_e", module="ce", origin_um=[316, 10], outline_um=[380, 480], orient="R0", lef="e.lef",
               pins_file="none.json")]
    if obs_max:
        for h in hc:
            h["obs_max"] = "M7"
    ft = dict(name="ft0", stations_in=["u_e", "u_w"], in_face="E", out_face="W", width=4416,
              in_window_um=[20, 240], out_window_um=[20, 240], regs_um=[[704, 130], [500, 130], [150, 130], [4, 130]])
    P = {"schema": "opentallas.die_plan.v1", "die": {"name": "tst"},
         "partition_types": {"t": {"outline_um": [704, 500], "hard_cores": hc, "ft_slots": [ft],
                                   "clock": {"landing_contract": {"bands": {"ft0_i": {
                                       "rect_um": [20, 100, 120, 140], "width": 4416,
                                       "padded_data_storage_flops": 20000}}}}}}}
    (tmp / "plan.json").write_text(json.dumps(P))
    (tmp / "core_conns.json").write_text(json.dumps({}))


def test_ft_inside_hard_cores_is_not_parent_wire_over_them(tmp_path):
    """CPL-S81-STN t51: ft slots whose stations_in are the hard cores are child-internal; parent wire is only the
    face -> core, core -> core (seam) and core -> face legs."""
    _t51_like(tmp_path)
    _, r0, _ = run(tmp_path, "--ft-internal-as-parent", "--template-cap-default")
    _, r1, _ = run(tmp_path)
    assert r0["verdict"] == "FLAG" and r0["regions"]["core_H"]["p99"] > 3
    assert r1["ft_core_internal_bits"] == 4416 and r0["ft_core_internal_bits"] == 0
    assert r1["ring_bands_core_internal"] == 1 and r0["ring_bands_core_internal"] == 0
    assert r1["verdict"] != "FLAG"
    assert r1["regions"].get("core_H", {}).get("p99", 0) < 0.4 * r0["regions"]["core_H"]["p99"]
    assert r1["wirelength_mm"] < 0.1 * r0["wirelength_mm"]


def test_template_cap_follows_plan_obs_max(tmp_path):
    """a whole-block template is capped at the plan's obs_max (M7), not the M5 default: no M6 credit over it."""
    _t51_like(tmp_path)
    _, r1, _ = run(tmp_path, "--ft-internal-as-parent")
    _, r0, _ = run(tmp_path, "--ft-internal-as-parent", "--template-cap-default")
    assert any("M7 obs_max" in k for k in r1["obs_src"]) and any("M5)" in k for k in r0["obs_src"])
    assert r1["regions"]["core_H"]["p99"] > r0["regions"]["core_H"]["p99"]
    _t51_like(tmp_path, obs_max=False)
    _, r2, _ = run(tmp_path, "--ft-internal-as-parent")
    assert any("capped M5)" in k for k in r2["obs_src"])


def test_empty_core_conns_entry_is_unchecked_not_glue(tmp_path):
    plan(tmp_path, n=800)
    (tmp_path / "core_conns.json").write_text(json.dumps({"t": {"u_a": {}, "u_b": {}}}))
    _, r0, _ = run(tmp_path, "--empty-conns-glue")
    _, r1, _ = run(tmp_path)
    assert r0["glue_pins"] == 1600 and r0["unchecked_pins"] == 0
    assert r1["glue_pins"] == 0 and r1["unchecked_pins"] == 1600 and r1["verdict"] == "UNCHECKED"
    assert any("UNCHECKED" in n for n in r1["notes"])
    import route_supply_flags as rf
    out = tmp_path / "out"
    rf.main([str(out), "--tsv", str(tmp_path / "f.tsv"), "--stamp", "s"])
    assert (tmp_path / "f.tsv").read_text().splitlines()[1].split("\t")[6] == "unchecked"


def test_grt_halving_type_with_plan_route_4_defaults(tmp_path):
    """GRT-PATCH-1 per-type --grt-halving-type combines with the core-internal ft / obs_max cap / UNCHECKED defaults."""
    _t51_like(tmp_path)
    _, r_full, _ = run(tmp_path, "--ft-internal-as-parent")
    _, r_off, _ = run(tmp_path, "--ft-internal-as-parent", "--grt-halving-type", "t=off")
    _, r_new, _ = run(tmp_path, "--grt-halving-type", "t=off")
    assert any("M7 obs_max" in k for k in r_off["obs_src"])
    assert r_new["ft_core_internal_bits"] == 4416 and r_new["ring_bands_core_internal"] == 1
    assert r_new["regions"]["core_H"]["p99"] < r_off["regions"]["core_H"]["p99"]
    plan(tmp_path, n=800)
    (tmp_path / "core_conns.json").write_text(json.dumps({"t": {"u_a": {}, "u_b": {}}}))
    _, r_u, _ = run(tmp_path, "--grt-halving-type", "t=edge_outline")
    assert r_u["verdict"] == "UNCHECKED" and r_u["unchecked_pins"] == 1600
    _, r_u0, _ = run(tmp_path, "--grt-halving-type", "t=edge_outline", "--empty-conns-glue")
    assert r_u0["glue_pins"] == 1600 and r_full["verdict"] == "FLAG"


def test_delta_scores_before_after(tmp_path, capsys):
    """--delta: a candidate positions delta is scored against the plan (bit-mm, worst H/V, p99 before/after)."""
    plan(tmp_path, n=2000)
    (tmp_path / "d.json").write_text(json.dumps({"types": {"t": {"hard_cores": {"u_b": {"origin_um": [60, 50]},
                                                                                "u_m": {"origin_um": [150, 0]}}}}}))
    out = tmp_path / "od"
    rc = rs.main(["--plan", str(tmp_path / "plan.json"), "--die", "tst", "--repo", str(tmp_path), "--out", str(out),
                  "--core-conns", str(tmp_path / "core_conns.json"), "--release-cache", str(tmp_path / "nope.json"),
                  "--views", str(tmp_path / "noviews.json"), "--delta", str(tmp_path / "d.json"), "--types", "t"])
    assert rc == 0
    d = json.loads((out / "route_supply_tst_delta.json").read_text())
    r = d["rows"][0]
    assert r["type"] == "t" and r["bit_mm_after"] < 0.5 * r["bit_mm_before"]
    assert r["worst_H_before"][1] > r["worst_H_after"][1]
    assert "bit_mm_before" in capsys.readouterr().out
    rows = [{"type": "t", "inst": "u_b", "origin_um": [60, 50]}]
    T2 = rs.apply_delta(json.loads((tmp_path / "plan.json").read_text())["partition_types"], rows)
    assert [h["origin_um"] for h in T2["t"]["hard_cores"] if h["inst"] == "u_b"] == [[60, 50]]


def test_glue_destination_is_a_local_escape(tmp_path):
    """core_conns_netlist writes ["glue"] for a port with no partner within its depth: scored, not UNCHECKED."""
    plan(tmp_path, n=800)
    (tmp_path / "core_conns.json").write_text(json.dumps({"t": {"u_a": {"d": ["glue"]}, "u_b": {"d": ["glue"]}}}))
    _, r, _ = run(tmp_path)
    assert r["glue_pins"] == 1600 and r["unchecked_pins"] == 0 and r["verdict"] != "UNCHECKED"
    assert not any("not placed" in n for n in r["notes"])


def test_core_conns_from_gate_netlist(tmp_path):
    import core_conns_netlist as ccn
    (tmp_path / "n.v").write_text("""module BUFx2_ASAP7_75t_R(input A, output Y); endmodule
module INVx1_ASAP7_75t_R(input A, output Y); endmodule
module NAND2x1_ASAP7_75t_R(input A, input B, output Y); endmodule
module leaf(a, y);
  input a; output y;
endmodule
module top(clk, bi, bo);
  input clk;
  input [1:0] bi;
  output [1:0] bo;
  wire [1:0] x;
  wire [1:0] z;
  wire n1; wire w0; wire w1; wire n2; wire n3;
  BUFx2_ASAP7_75t_R _1_ (.A(bi[0]), .Y(x[0]));
  BUFx2_ASAP7_75t_R _2_ (.A(bi[1]), .Y(x[1]));
  cA \\u_w.u_a  (.clk(clk), .d({ x[1], x[0] }), .q({ z[1], z[0] }), .s(n1));
  INVx1_ASAP7_75t_R _3_ (.A(z[0]), .Y(w0));
  NAND2x1_ASAP7_75t_R _4_ (.A(w0), .B(z[1]), .Y(w1));
  cB \\u_w.u_b  (.i(w1), .o(bo[0]));
  INVx1_ASAP7_75t_R _5_ (.A(n1), .Y(n2));
  leaf u_l (.a(n2), .y(n3));
endmodule
""")
    for mod, dirs in {"cA": {"clk": "INPUT", "d": "INPUT", "q": "OUTPUT", "s": "OUTPUT"},
                      "cB": {"i": "INPUT", "o": "OUTPUT"}}.items():
        (tmp_path / (mod + ".lef")).write_text("MACRO " + mod + "\n" + "".join(
            "PIN " + pin + "\n DIRECTION " + direction + " ;\nEND " + pin + "\n"
            for pin, direction in dirs.items()) + "END " + mod + "\n")
    P = {"partition_types": {"t": {"module": "top", "outline_um": [100, 100],
                                   "buses": [{"name": "bi", "face": "W", "dir": "in"},
                                             {"name": "bo", "face": "E", "dir": "out"}],
                                   "hard_cores": [{"inst": "u_a", "module": "cA", "lef": str(tmp_path / "cA.lef")},
                                                  {"inst": "u_b", "module": "cB", "lef": str(tmp_path / "cB.lef")}]}}}
    r = ccn.derive(P, "t", tmp_path / "n.v", top="top")
    cc = r["core_conns"]["t"]
    assert cc["u_a"]["d"] == ["bus:bi"]
    assert cc["u_a"]["q"] == ["core:u_b.i"]
    assert cc["u_b"]["i"] == ["core:u_a.q"] and cc["u_b"]["o"] == ["bus:bo"]
    assert cc["u_a"]["s"] == ["glue"] and "clk" not in cc["u_a"]


def _phy_like(tmp_path, inverted):
    """DIE-KV-97 kv3_phy o_phy_Q: out bus launched in the core, captured at the east face flop."""
    face, leaf = [864.0, 350.0], [306.0, 579.0]
    regs = [[686.0, 426.0], [508.0, 502.0], [330.0, 579.0]]
    e = {"conn": "bus:o_q", "launch": "u_core.pi0", "capture": "face flop",
         "from_um": face if inverted else leaf, "to_um": leaf if inverted else face,
         "regs_um": regs if inverted else regs[::-1]}
    return {"outline_um": [864.0, 1520.0], "buses": [{"name": "o_q", "dir": "out", "width": 12}],
            "internal_stations": [e]}


def test_station_lint_flags_inverted_out_bus_chain(tmp_path):
    import station_lint as sl
    bad = sl.lint_type("kv3_phy", _phy_like(tmp_path, True))
    assert [x["kind"] for x in bad] == ["INVERTED"] and bad[0]["name"] == "bus:o_q"
    assert sl.lint_type("kv3_phy", _phy_like(tmp_path, False)) == []
    # a face-launched out-bus entry is reversed by kit_istations (KW-FIX-27): face-first regs are not inverted
    t = _phy_like(tmp_path, True)
    t["internal_stations"][0]["launch"] = "face bus o_q"
    assert sl.lint_type("kv3_phy", t) == []


def test_route_supply_reports_station_inversion(tmp_path):
    plan(tmp_path, n=800)
    P = json.loads((tmp_path / "plan.json").read_text())
    t = P["partition_types"]["t"]
    W, H = t["outline_um"]
    t.setdefault("buses", []).append({"name": "o_q", "dir": "out", "width": 4})
    t["internal_stations"] = [{"conn": "bus:o_q", "launch": "u_a.q", "capture": "face flop", "from_um": [W, H / 2],
                               "to_um": [W * 0.2, H / 2], "regs_um": [[W * 0.8, H / 2], [W * 0.5, H / 2], [W * 0.25, H / 2]]}]
    (tmp_path / "plan.json").write_text(json.dumps(P))
    _, r, _ = run(tmp_path)
    assert r["station_inverted"] == ["internal_station:bus:o_q#0"]
    assert any(n.startswith("STATION-INVERTED 1") for n in r["notes"])


def test_face_bus_carried_by_station_chain_counts_once(tmp_path):
    """FEAS-AUDIT-1: a core pin whose bus:X is carried by an internal_stations chain is not a second face net."""
    plan(tmp_path, n=800, macro=False)
    P = json.loads((tmp_path / "plan.json").read_text())
    t = P["partition_types"]["t"]
    t["buses"] = [{"name": "o_q", "dir": "out", "face": "E", "width": 800}]
    t["internal_stations"] = [{"conn": "bus:o_q", "launch": "u_a.d", "capture": "face flop", "from_um": [50, 250],
                               "to_um": [400, 250], "regs_um": [[150, 250], [250, 250]], "bits": 800}]
    (tmp_path / "plan.json").write_text(json.dumps(P))
    (tmp_path / "core_conns.json").write_text(json.dumps({"t": {"u_a": {"d": ["bus:o_q"]}, "u_b": {"d": ["glue"]}}}))
    _, r1, _ = run(tmp_path)
    _, r2, _ = run(tmp_path, "--station-face-double")
    assert r1["station_carried_pins"] == 800 and r2["station_carried_pins"] == 0
    assert r1["wirelength_mm"] < r2["wirelength_mm"]


def test_station_scan_drops_bind_phantoms(tmp_path):
    """--station-scan: an internal station the bound netlist has no path for (stscan PHANTOM) is not wire."""
    plan(tmp_path, n=800, macro=False)
    P = json.loads((tmp_path / "plan.json").read_text())
    t = P["partition_types"]["t"]
    t["internal_stations"] = [{"conn": "u_a.d|u_b", "launch": "u_a.d", "capture": "u_b", "from_um": [50, 100],
                               "to_um": [350, 400], "regs_um": [[200, 100], [200, 400]], "bits": 400},
                              {"conn": "u_b.d|u_a", "launch": "u_b.d", "capture": "u_a", "from_um": [350, 100],
                               "to_um": [50, 400], "regs_um": [[200, 450]], "bits": 400}]
    (tmp_path / "plan.json").write_text(json.dumps(P))
    scan = {"t": {"phantom": [{"idx": 1, "conn": "u_b.d|u_a", "launch": "u_b.d", "capture": "u_a", "bits": 400},
                              {"idx": 7, "conn": "u_a.d|u_b", "launch": "u_a.d", "capture": "u_b", "bits": 400}]}}
    (tmp_path / "scan.json").write_text(json.dumps(scan))
    _, r0, _ = run(tmp_path)
    _, r1, _ = run(tmp_path, "--station-scan", str(tmp_path / "scan.json"))
    assert "phantom_stations_dropped" not in r0
    assert r1["phantom_stations_dropped"] == 2 and r1["phantom_bits_dropped"] == 800 and r1["phantom_unmatched"] == 0
    assert r1["station_bits"] == 0 < r0["station_bits"]
    assert any(n.startswith("PHANTOM 2") for n in r1["notes"])


def test_batch_fills_intra_type_header_pairs_from_netlist(tmp_path, capsys):
    """COORD 02:5x bk_sel__t2: cores nested in a soft header are wired inside it; the bound trace sees none of them,
    the gate netlist does, so core_conns_batch fills the header pairs instead of writing {}."""
    import core_conns_batch as CB
    (tmp_path / "b.sv").write_text("module top(input clk, input [1:0] bi, output [1:0] bo);\n"
                                   "  hdr u_w (.clk(clk), .bi(bi), .bo(bo));\nendmodule\n")
    (tmp_path / "n.v").write_text("""module top(clk, bi, bo);
  input clk;
  input [1:0] bi;
  output [1:0] bo;
  wire [1:0] z;
  cA \\u_w.u_a  (.clk(clk), .d(bi), .q({ z[1], z[0] }));
  cB \\u_w.u_b  (.i({ z[1], z[0] }), .o(bo));
endmodule
""")
    # The fallback must use actual HC pin directions, not infer them from
    # q/i spelling or treat two inputs of a parent cell as connected.
    for module, pins in {"cA": {"clk": "INPUT", "d": "INPUT", "q": "OUTPUT"},
                         "cB": {"i": "INPUT", "o": "OUTPUT"}}.items():
        lines = ["MACRO " + module]
        for pin, direction in pins.items():
            for bit in ([0] if pin == "clk" else [0, 1]):
                name = pin + f"[{bit}]"
                lines += [" PIN " + name, " DIRECTION " + direction + " ;", " END " + name]
        lines.append("END " + module)
        (tmp_path / (module + ".lef")).write_text("\n".join(lines) + "\n")
    P = {"partition_types": {"t": {"module": "top", "outline_um": [100, 100],
                                   "buses": [{"name": "bi", "face": "W", "dir": "in"},
                                             {"name": "bo", "face": "E", "dir": "out"}],
                                   "hard_cores": [{"inst": "u_w.u_a", "module": "cA", "lef": str(tmp_path / "cA.lef")},
                                                      {"inst": "u_w.u_b", "module": "cB", "lef": str(tmp_path / "cB.lef")}]}}}
    (tmp_path / "p.json").write_text(json.dumps(P))
    (tmp_path / "k0.json").write_text(json.dumps({"t": str(tmp_path / "b.sv")}))
    (tmp_path / "k1.json").write_text(json.dumps({"t": {"bound": str(tmp_path / "b.sv"), "netlist": str(tmp_path / "n.v")}}))
    CB.main([str(tmp_path / "p.json"), str(tmp_path / "k0.json"), str(tmp_path / "o0.json")])
    assert json.loads((tmp_path / "o0.json").read_text())["t"] == {"u_w.u_a": {}, "u_w.u_b": {}}
    assert "nested_header_unresolved" in (tmp_path / "o0.json.receipt.json").read_text()
    assert "WARNING t" in capsys.readouterr().err
    CB.main([str(tmp_path / "p.json"), str(tmp_path / "k1.json"), str(tmp_path / "o1.json")])
    cc = json.loads((tmp_path / "o1.json").read_text())["t"]
    assert cc["u_w.u_a"]["q"] == ["core:u_w.u_b.i"] and cc["u_w.u_b"]["i"] == ["core:u_w.u_a.q"]
    rc = json.loads((tmp_path / "o1.json.receipt.json").read_text())["types"]["t"]
    assert rc["cores_filled_netlist"] == 2 and rc["header_pairs"] == 2 and rc["cores_wired"] == 2


def test_calib_1111_default_unchanged_and_opt_in(tmp_path):
    """GRT-CALIB-1: default output carries no calib keys; --calib-1111 = FAIL verdict at p99 > 1, edge_outline, M6/M7."""
    plan(tmp_path, n=2500)
    _, r0, t0 = run(tmp_path)
    _, rf, tf = run(tmp_path, "--grt-halving", "full")
    assert t0 == tf and r0["verdict"] in ("FLAG", "ok") and "calib_reason" not in r0
    d0 = json.loads((tmp_path / "out" / "route_supply_tst.json").read_text())
    assert "verdict_mode" not in d0["cfg"] and "over_macro_m67" not in d0["cfg"] and d0["cfg"]["grt_halving"] == "full"
    _, rc, _ = run(tmp_path, "--calib-1111")
    d1 = json.loads((tmp_path / "out" / "route_supply_tst.json").read_text())
    assert d1["cfg"]["verdict_mode"] == "calib" and d1["cfg"]["over_macro_m67"] and d1["cfg"]["grt_halving"] == "edge_outline"
    assert rc["verdict"] in ("FAIL", "ok", "UNCHECKED") and "calib_reason" in rc
    assert (rc["verdict"] == "FAIL") == (max(v["p99"] for k, v in rc["regions"].items() if k != "dens_A") > 1.0)
    _, rcf, _ = run(tmp_path, "--calib-1111", "--grt-halving", "full")      # explicit halving wins over the preset
    assert rcf["regions"]["core_H"]["p99"] >= rc["regions"]["core_H"]["p99"] - 1e-9


def test_over_macro_m67_blocks_partial_view(tmp_path):
    """a core view that leaves most of M4 free (kit LEF, M5 top) still leaves only M6/M7 over it under
    --over-macro-m67: core_H rises (M4 H gone); SRAM-class views (top <= M4) are not touched."""
    plan(tmp_path, layers_a=("M1", "M2", "M3", "M4", "M5", "M6", "M7"), n=2500)
    kv = tmp_path / "kv.json"
    kv.write_text(json.dumps({"tst": {"blk": {"obs": {"M1": 1.0, "M2": 1.0, "M3": 1.0, "M4": 0.2, "M5": 0.6,
                                                      "M6": 0.0, "M7": 0.0}}}}))
    _, r0, _ = run(tmp_path, "--kit-views", str(kv))
    _, r1, _ = run(tmp_path, "--kit-views", str(kv), "--over-macro-m67")
    assert "kit-lef" in r0["obs_src"]
    assert r1["regions"]["core_H"]["p99"] > r0["regions"]["core_H"]["p99"] + 1e-6


def test_calib_fail_rule_regions_and_density():
    r = {"regions": {"face_H": {"p99": 1.6}, "core_H": {"p99": 0.7}}}
    assert rs.verdict(r)[0] == "ok"                       # FLAG_AT face = 3.0: the old rule passes it
    assert rs.calib_fail(r)[0] is True                    # measured: GRT fails at any region p99 > 1
    r = {"regions": {"core_H": {"p99": 0.9}, "dens_A": {"p99": 0.43}}}
    assert rs.calib_fail(r)[0] is True and "dens" in rs.calib_fail(r)[1]
    r = {"regions": {"core_H": {"p99": 1.0}, "dens_A": {"p99": 0.3}}}
    assert rs.calib_fail(r)[0] is False                   # strictly above 1.0


def test_flags_tsv_marks_calib_fail(tmp_path):
    import route_supply_flags as rf
    plan(tmp_path, n=8000)
    run(tmp_path, "--calib-1111")
    tsv = tmp_path / "flags.tsv"
    rf.main([str(tmp_path / "out"), "--tsv", str(tsv)])
    row = tsv.read_text().splitlines()[1].split("\t")
    assert row[6] == "fail"


def test_macro_hotspot_region_opt_in(tmp_path):
    """GRT-CALIB-2: --macro-hotspot adds mhot_H/V (max over hard cores of the windowed demand/supply over the macro); the default
    output has no mhot region and the worst region is unchanged."""
    plan(tmp_path, n=2500)
    _, r0, t0 = run(tmp_path)
    assert not any(k.startswith("mhot") for k in r0["regions"])
    for mode in ("pooled", "local"):
        _, r1, _ = run(tmp_path, "--macro-hotspot", mode)
        mh = r1["regions"]["mhot_H"]
        assert mh["mode"] == mode and mh["inst"] in ("u_a", "u_b", "u_m") and mh["p99"] <= mh["max"] + 1e-9
        assert r1["worst"] == r0["worst"]
    _, r2, _ = run(tmp_path, "--macro-hotspot", "pooled", "--hotspot-min-bins", "100000")
    assert "mhot_H" not in r2["regions"]
    r = {"regions": {"core_H": {"p99": 0.8}, "mhot_H": {"p99": 1.3, "inst": "u_x"}}}
    assert rs.calib_fail(r, hotspot_fail=1.4)[0] is False   # mhot is judged by its own line, not the p99 > 1 rule
    assert rs.calib_fail(r)[0] is True                       # default line 1.0
    r["regions"]["mhot_H"]["p99"] = 0.9
    assert rs.calib_fail(r)[0] is False
    r["regions"]["mhot_H"]["p99"] = 1.6
    assert rs.calib_fail(r)[0] is True and "u_x" in rs.calib_fail(r)[1]
    _, r3, _ = run(tmp_path, "--calib-1112")
    d3 = json.loads((tmp_path / "out" / "route_supply_tst.json").read_text())
    assert d3["cfg"]["macro_hotspot"] == "local" and d3["cfg"]["hotspot_fail"] == rs.CALIB_HOTSPOT_FAIL
    assert "mhot_H" in r3["regions"] and r3["verdict"] in ("FAIL", "ok", "UNCHECKED")


# STREET-MX-PINS (FABLE-RC-HEAD 06:47): orient_pt for every orientation.  A pin on the unrotated S face near the
# W end (x=1, y=0.5) of a 10 x 4 macro placed at (100, 200) lands on the expected face of the PLACED box.
import pytest  # noqa: E402

_ORIENT_CASES = {  # orient: (placed w, placed h, expected placed point offset, face)
    "R0": (10, 4, (1, 0.5), "S"), "MX": (10, 4, (1, 3.5), "N"), "MY": (10, 4, (9, 0.5), "S"),
    "R180": (10, 4, (9, 3.5), "N"), "R90": (4, 10, (3.5, 1), "E"), "R270": (4, 10, (0.5, 9), "W"),
    "MXR90": (4, 10, (0.5, 1), "W"), "MYR90": (4, 10, (3.5, 9), "E")}


@pytest.mark.parametrize("o", sorted(_ORIENT_CASES))
def test_orient_pt_every_orientation(o):
    pw, ph, (ex, ey), face = _ORIENT_CASES[o]
    h = dict(origin_um=[100.0, 200.0], outline_um=[10.0, 4.0], orient=o)
    X, Y = rs.orient_pt(h, 1.0, 0.5)
    assert (round(X - 100, 6), round(Y - 200, 6)) == (ex, ey)
    assert rs.placed_dims(o, 10.0, 4.0) == (pw, ph)
    u, v = X - 100, Y - 200
    assert 0 <= u <= pw and 0 <= v <= ph                 # inside the placed box
    assert min([(u, "W"), (pw - u, "E"), (v, "S"), (ph - v, "N")])[1] == face
    # the 4 corners of the unrotated frame map onto the 4 corners of the placed box (a bijection, no scaling)
    cs = {tuple(round(c, 6) for c in rs.orient_xy(o, 10, 4, x, y)) for x, y in ((0, 0), (10, 0), (0, 4), (10, 4))}
    assert cs == {(0, 0), (pw, 0), (0, ph), (pw, ph)}


def test_orient_def_aliases_and_unknown():
    for d, o in rs.ORIENT_ALIAS.items():
        assert rs.orient_xy(d, 10, 4, 1, 0.5) == rs.orient_xy(o, 10, 4, 1, 0.5)
    with pytest.raises(ValueError):
        rs.orient_xy("R45", 10, 4, 1, 0.5)
