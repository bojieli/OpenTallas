"""python3 -m pytest -q tools/diecomp/  (stdlib + tools/die_plan only)"""
import copy
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compile as K  # noqa: E402
import contract as CT  # noqa: E402
import extract as X  # noqa: E402
import floorplan as FPL  # noqa: E402
import views as V  # noqa: E402
import input as I  # noqa: E402
import landing as L  # noqa: E402
import reserved as R  # noqa: E402
import split_pieces as SP  # noqa: E402

ROOT = HERE.parents[1]
TINY = ROOT / "tools/die_plan/examples/tiny_plan.json"


@pytest.fixture(scope="module")
def tiny(tmp_path_factory):
    out = tmp_path_factory.mktemp("tiny")
    _, inp, seed = X.run(TINY, out, (), ROOT)
    return out, json.loads(TINY.read_text()), inp, seed


def test_input_has_no_coordinates_or_stations(tiny):
    out = tiny[0]
    text = (out / "die_input.json").read_text()
    assert "origin_um" not in text and "window_um" not in text and '"stations"' not in text


def test_round_trip_tiny(tiny):
    _, live, inp, seed = tiny
    plan, lag, report, _ = K.compile_die(inp, seed, ROOT, plan_path=TINY)
    want = {k: v for k, v in live.items() if k not in ("latency", "note")}
    have = {k: v for k, v in plan.items() if k not in ("latency", "note")}
    assert X.structural_diff(have, want, K.keyed) == []
    model = K.S.Plan(copy.deepcopy(live), TINY)
    for lane, row in lag["lanes"].items():
        assert row["cycles"] == model.lane_latency(lane)["cycles"]
    assert all(not v for v in CT.compare(CT.contracts(live, K.S, TINY), CT.contracts(plan, K.S, TINY)).values())


def test_contract_sees_a_station_change(tiny):
    _, live, _, _ = tiny
    changed = copy.deepcopy(live)
    changed["partition_types"]["mid"]["ft_slots"][0]["stations"] += 1
    res = CT.compare(CT.contracts(live, K.S, TINY), CT.contracts(changed, K.S, TINY))
    assert "ft_stations" in res["mid"] and "port_latency" in res["src"]


def test_input_rejects_coordinates_and_station_counts(tiny):
    inp = copy.deepcopy(tiny[2])
    bad = copy.deepcopy(inp)
    bad["instances"][0]["origin_um"] = [0, 0]
    assert any("coordinate" in e for e in I.check(bad))
    inp["dataflow"][0]["stations"] = 3
    assert any("compiler output" in e for e in I.check(inp))


def test_content_hash_ignores_hints(tiny):
    inp = copy.deepcopy(tiny[2])
    before = I.content_hash(inp)
    inp["hints"] = {"seed": "other"}
    assert I.content_hash(inp) == before
    inp["policy"]["period_ps"] += 1
    assert I.content_hash(inp) != before


def test_slice_tree_reproduces_origins():
    rects = {"a": (0, 0, 2, 1), "b": (0, 1, 1, 3), "c": (1, 1, 2, 3), "d": (3, 0, 4, 3)}
    tree = FPL.slice_tree(rects, (0, 0, 4, 3))
    size = {n: (r[2] - r[0], r[3] - r[1]) for n, r in rects.items()}
    origins, gaps, outline = FPL.place(tree, size, 0.0)
    assert {n: tuple(o) for n, o in origins.items()} == {n: (r[0], r[1]) for n, r in rects.items()}
    assert outline == [4, 3] and gaps


def test_seed_groups_flatten_and_latency_is_never_carried(tiny):
    _, _, inp, seed = tiny
    assert set(K.flat_seed(seed)) >= {"floorplan", "carry"}
    bad = copy.deepcopy(seed)
    bad["groups"]["G13_other"].setdefault("carry", []).append(["set", ["latency", "lanes", "x", "cycles"], 9])
    with pytest.raises(K.CompileError):
        K.compile_die(inp, bad, ROOT, plan_path=TINY)


def test_landing_crossings_and_stale_lock():
    plan = dict(partition_types={"t": dict(outline_um=[10, 10])},
                partitions=[dict(name=n, type="t", origin_um=[10 * k, 0]) for k, n in enumerate("abc")],
                ports=[dict(id="p0", src=dict(part="a"), dst=dict(part="b"), width=4),
                       dict(id="p1", src=dict(part="b"), dst=dict(part="c"), width=4)],
                lanes=[dict(id="l", ports=["p0", "p1"])])
    lock = dict(schema=L.LOCK_SCHEMA, bind_schema="b", period_ps=833, root="r", pad=0, root_settle_cycles=1,
                parts={}, regions={}, sched_lat={"p0": 2})
    table = L.table(plan, dict(regions={"b": ["b", "c"]}), lock)
    assert [r["port"] for r in table["ports"]] == ["p0"]           # p1 stays inside one region
    assert table["count_aligned"]["ports"] == {"p0": {"sched_lat": 2}}
    with pytest.raises(ValueError, match="stale"):
        L.table(plan, dict(regions={}), lock)


def test_reserved_sites_split_and_apply_reproduce_the_stored_list():
    row = lambda x: dict(kind="die_clock_tree", rect_um=[x, 0, x + 1, 1], route_layers="M1-M2")  # noqa: E731
    stored, derived = [row(0), row(2), row(4)], [row(2), row(6)]
    keep, drop, hit = R.split(stored, derived)
    assert (hit, keep, drop) == (1, [row(0), row(4)], [row(6)])
    plan = {"partition_types": {"t": {"clock": {}}}}
    R.apply(plan, {"t": derived}, {"types": {"t": {}}}, {"t": keep}, {"t": drop})
    assert plan["partition_types"]["t"]["clock"]["reserved_sites_um"] == sorted(stored, key=R.key)


def test_reserved_sites_refuses_a_tree_that_changed(tmp_path):
    tree = tmp_path / "tree.json"
    tree.write_text("{}")
    lock = dict(schema=R.LOCK_SCHEMA, tree=dict(locator=str(tree), sha256="0" * 64))
    with pytest.raises(ValueError, match="re-lock"):
        R.derive({}, {"types": {}}, lock)


def test_macro_legaliser_removes_overlaps_inside_the_outline():
    cores = [dict(inst=f"m{k}", origin_um=[20.0 + k, 40.0], outline_um=[50.0, 20.0]) for k in range(4)]
    t = dict(outline_um=[120.0, 400.0], clock={}, hard_cores=cores)
    SP.legalise_macros(t, "t")
    boxes = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + 50, c["origin_um"][1] + 20) for c in cores]
    assert all(a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1] for i, a in enumerate(boxes) for b in boxes[i + 1:])
    assert all(x0 >= 4.32 and y0 >= 4.32 and x1 <= 115.68 and y1 <= 395.68 for x0, y0, x1, y1 in boxes)
    with pytest.raises(SP.SplitPassError):
        SP.legalise_macros(dict(outline_um=[40.0, 40.0], hard_cores=[dict(inst="m", origin_um=[0, 0], outline_um=[50, 20])]), "t")


def test_assignment_is_literal_and_counted():
    cores = lambda *n: dict(hard_cores=[dict(inst=x) for x in n])  # noqa: E731
    base = cores("u_rg0.a[0]", "u_rg3.a[1]", "u_core.m[0]", "u_core.m[1]")
    pieces = {"r": cores("u_rg0.a[0]", "u_rg3.a[1]"), "h": cores("u_core.m[0]", "u_core.m[1]")}
    assign = {"u_rg0": "r", "u_rg3": "r", "u_core": "h"}
    assert SP.check_assignment(base, pieces, assign) == {"u_rg0": 1, "u_rg3": 1, "u_core": 2}
    assert not SP.under("u_rg01.a", "u_rg0") and SP.under("u_core.m[0]", "u_core.m[0]")
    for bad in ({"u_rg0": "r", "u_core": "h"}, dict(assign, u_nothing="r")):
        with pytest.raises(SP.SplitPassError):
            SP.check_assignment(base, pieces, bad)
    with pytest.raises(SP.SplitPassError):
        SP.check_assignment(base, {"r": cores("u_rg0.a[0]"), "h": pieces["h"]}, assign)


def test_second_relay_gets_its_own_pin_on_the_abutting_face():
    pin = lambda n, x: dict(name=n, dir="out", xy_um=[x, 7.0])  # noqa: E731
    typ = lambda *p: dict(outline_um=[100.0, 50.0], clock=dict(landing_contract=dict(pins=list(p))))  # noqa: E731
    edge = lambda d: dict(id=f"cland_relay__{d}", src=dict(part="r", bus="cland_rstart_out"), dst=dict(part=d, bus="cland_rstart_in"))  # noqa: E731,E501
    plan = dict(partitions=[dict(name="w", type="W", origin_um=[0, 0]), dict(name="r", type="R", origin_um=[100, 0]),
                            dict(name="x", type="H", origin_um=[200, 0])],
                partition_types=dict(R=typ(pin("cland_rstart_out", 2.656)), W=typ(pin("cland_rstart_in", 97.0)),
                                     H=typ(pin("cland_rstart_in", 50.0))),
                clock=dict(landing_network=dict(edges=[edge("w"), edge("x")])))
    got = SP.seat_relays(plan, {"cland_relay__w"})
    assert [g["pin"] for g in got] == ["cland_rstart_out_1"]
    assert plan["clock"]["landing_network"]["edges"][1]["src"]["bus"] == "cland_rstart_out_1"
    assert SP.pins_of(plan, "H")[0]["xy_um"] == [2.656, 7.0]
    assert SP.pins_of(plan, "R")[-1]["xy_um"] == [97.344, 7.0]


def test_restored_exports_go_to_the_piece_holding_the_site_and_uses_follow():
    plan = dict(partitions=[dict(name="r", type="R"), dict(name="h", type="H")], partition_types={"R": {}, "H": {}},
                clock=dict(landing_network=dict(start_tree=dict(uses=[
                    dict(part="r", pin="p0", net="wr_r__p0"), dict(part="r", pin="p1", net="wr_r__p1")]))))
    side = dict(count_aligned=dict(start_pins=dict(reset_inputs=[dict(src_part="r", src_port="p1", net="wr_r__p1")])))
    done = SP.restore_exports(plan, side, [dict(port="p0", xy_um=[10.0, 1.0]), dict(port="p1", xy_um=[120.0, 1.0])],
                              "R", ["R", "H"], 100.0)
    assert [d["piece"] for d in done] == ["R", "H"]
    assert plan["partition_types"]["H"]["reset_start_raw_exports"][0]["xy_um"] == [20.0, 1.0]
    uses = plan["clock"]["landing_network"]["start_tree"]["uses"]
    assert uses[0]["part"] == "r" and uses[1] == dict(part="h", pin="p1", net="wr_h__p1")
    assert side["count_aligned"]["start_pins"]["reset_inputs"][0]["src_part"] == "h"


def test_reserved_stack_windows_follow_their_rect_or_fail():
    t = dict(clock=dict(reserved_sites_um=[dict(rect_um=[2.0, 5.0, 4.0, 7.0], stack_um=[[102.0, 5.0, 104.0, 7.0]]),
                                           dict(rect_um=[0.0, 0.0, 1.0, 1.0], stack_um=[[0.0, 0.0, 1.0, 1.0]])]))
    assert SP.shift_stacks(t, "t", 100.0) == 1
    assert t["clock"]["reserved_sites_um"][0]["stack_um"] == [[2.0, 5.0, 4.0, 7.0]]
    with pytest.raises(SP.SplitPassError):
        SP.shift_stacks(dict(clock=dict(reserved_sites_um=[dict(rect_um=[0, 0, 1, 1], stack_um=[[5, 0, 6, 1]])])), "t", 100.0)


def test_pin_tables_compare_exactly(tmp_path):
    def lef(y):
        f = tmp_path / f"{y}.lef"
        f.write_text("MACRO m\n  SIZE 10 BY 10 ;\n  PIN a[0]\n    LAYER M4 ;\n      RECT  0 " + str(y) + " 0.1 " + str(y + 0.1)
                     + " ;\n  END a[0]\n  PIN VDD\n    USE POWER ;\n    LAYER M4 ;\n      RECT  0 0 1 1 ;\n  END VDD\n")
        return V.pin_table(f)
    a, b = lef(1.0), lef(1.5)
    assert list(a) == ["a[0]"] and V.pin_diff(a, a) == {} and list(V.pin_diff(a, b)) == ["a[0]"]
    assert V.plan_pin_diff([("a", 0, "M4", 0.05, 1.05)], a) == {}
    assert V.plan_pin_diff([("a", 0, "M4", 0.05, 1.05)], b) and V.plan_pin_diff([("a", 0, "M6", 0.05, 1.05)], a)


def test_macro_legaliser_keeps_clear_of_pin_windows():
    t = dict(outline_um=[120.0, 200.0], buses=[dict(face="W", window_um=[0.0, 100.0])],
             hard_cores=[dict(inst="m", origin_um=[4.32, 40.0], outline_um=[50.0, 20.0])])
    SP.legalise_macros(t, "t")
    x, y = t["hard_cores"][0]["origin_um"]
    assert x >= 10.8 or y >= 100.0


def test_refloor_refuses_a_wrong_spec_and_moves_the_cut():
    import refloor as RF
    with pytest.raises(RF.RefloorError):
        RF.refloor(dict(schema="x"), {})
    assert RF.length({"cut": 24.0}, 855.36) == 879.36 and RF.length(300.0, 855.36) == 300.0
    got = RF.typesplit_spec(dict(cut_um=1.0, type_split=dict(axis="x")), "p", "s", "d", 794.88)
    assert got["cuts_um"] == [794.88] and got["axis"] == "x" and got["plan"] == "p"


def test_view_contract_needs_the_newest_bytes():
    pc = dict(hash="h")
    assert CT.view_backed(pc, None, None, None)["basis"] == "plan-contract"
    lab = dict(newest_record="r", view_sha256="s", matches_newest=True)
    view = {"a[0]": [("M4", 0.0, 0.0, 1.0, 1.0)]}
    assert CT.view_backed(pc, lab, view, [("a", 0, "M4", 0.5, 0.5)])["basis"] == "view-contract"
    assert CT.view_backed(pc, lab, view, [("a", 0, "M6", 0.5, 0.5)])["basis"] == "view-contract FAILED"


def test_station_inside_a_core_moves_to_the_nearest_free_point():
    t = dict(outline_um=[100.0, 100.0], hard_cores=[dict(origin_um=[10.0, 10.0], outline_um=[50.0, 20.0])],
             internal_stations=[dict(conn="bus:a", from_um=[0.0, 28.0], to_um=[90.0, 28.0], regs_um=[[30.0, 28.0], [70.0, 28.0]])])
    moved, longest = SP.legalise_stations(t, "t")
    assert len(moved) == 1 and t["internal_stations"][0]["regs_um"][0][1] > 30.0 and longest < 405
    assert t["internal_stations"][0]["regs_um"][1] == [70.0, 28.0]


def test_side_files_live_in_diecomp_and_the_live_plan_is_never_the_output():
    assert K.side_dir("d/die_input.json") == Path("d/diecomp") and K.side_dir("d/diecomp/die_input.json") == Path("d/diecomp")


def test_committed_head_input_loads():
    f = ROOT / "physical/die_plan/s81_head/diecomp/die_input.json"
    if not f.is_file():
        pytest.skip("HEAD input not in this checkout")
    die = json.loads(f.read_text())
    assert all((f.parent / t["file"]).is_file() for t in die["types"])
    for t in die["types"]:
        assert I.digest(json.loads((f.parent / t["file"]).read_text())) == t["sha256"]


def test_constant_edits_apply_only_on_the_expected_old_value():
    plan = dict(partition_types=dict(T=dict(contents=[dict(inst="u", params=dict(KCRED="28"))])))
    e = dict(type="T", inst="u", param="KCRED", old=28, new=32)
    assert SP.apply_constant_edits(plan, [e]) == 1 and plan["partition_types"]["T"]["contents"][0]["params"]["KCRED"] == "32"
    plan["partition_types"]["T"]["contents"][0]["params"]["KCRED"] = "7"
    with pytest.raises(SP.SplitPassError):
        SP.apply_constant_edits(plan, [e])


def test_option_rows_apply_count_and_refuse_a_pattern_that_matches_nothing():
    import option_rows as OR
    t = dict(sources=["a"], contents=[dict(inst="u_core", module="m", params={"X": 1}, bind={})], buses=[dict(name="b")],
             clock=dict(landing_contract=dict(native_stage_groups=dict(contents=[], groups=[dict(prefix="u_core\\.u\\.g_c0i\\.x")]))))
    w = dict(contents=[dict(inst="u_rg1", params={"KR": 4})], clock={})
    plan = dict(partition_types=dict(hd_lep0N=t, hd_lep0N_w=w))
    rows = dict(sources_add=dict(hd_lep0N=["c0.sv"]),
                hd_lep0N_contents=dict(u_core=dict(module="m2", params={"X": 2}, bind={}),
                                       u_c0=dict(module="c0", params={"COL0": 2}, bind={})),
                bus_leaf=dict(b="u_c0.x"), native_stage_groups_rename={"u_core\\.u\\.g_c0i\\.": "u_c0\\.g_c0i\\."},
                hd_lep0N_w_params=dict(u_rg1={"KR": 0}), junk=1)
    new, rep = OR.apply_rows(plan, rows)
    nt = new["partition_types"]["hd_lep0N"]
    assert [c["inst"] for c in nt["contents"]] == ["u_core", "u_c0"] and nt["buses"][0]["leaf"] == "u_c0.x"
    assert rep["not_consumed"] == ["junk"] and new["partition_types"]["hd_lep0N_w"]["contents"][0]["params"]["KR"] == 0
    assert nt["sources"] == ["a", "c0.sv"] and plan["partition_types"]["hd_lep0N"]["contents"][0]["module"] == "m"
    assert {h["content"] for h in nt["clock"]["landing_contract"]["native_stage_groups"]["contents"]} == {"u_core", "u_c0"}
    assert nt["clock"]["landing_contract"]["native_stage_groups"]["groups"][0]["prefix"].startswith("u_c0")
    rows["native_stage_groups_rename"] = {"nomatch": "x"}
    with pytest.raises(OR.RowsError):
        OR.apply_rows(plan, rows)


def test_band_attributes_are_restored_by_name_and_phase_bind_clone_is_labelled():
    band = lambda **k: dict(width=1, **k)  # noqa: E731
    base = dict(partition_types=dict(T=dict(clock=dict(landing_contract=dict(bands=dict(b0=band(ring_place="ff", dsel_cone=3)))))))
    plan = dict(partition_types=dict(H=dict(clock=dict(landing_contract=dict(bands=dict(b0=band()))))))
    side = dict(collector=dict(types=dict(H=dict(bands=dict(b0=band())))))
    assert len(SP.restore_band_attrs(plan, side, base, "T", ["H"])) == 4
    assert side["collector"]["types"]["H"]["bands"]["b0"]["ring_place"] == "ff"
    pb = SP.phase_bind_clone(dict(reset_entry=dict(a=dict(h=2))), "a", "b", "why")
    assert pb["reset_entry"]["b"]["h"] == 2 and "not measured" in pb["reset_entry"]["b"]["provenance"]
