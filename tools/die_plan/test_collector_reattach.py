"""DIE-QC-97 REMAP-REATTACH 11-10: collector sources follow a re-picked reset relay; reach misses fail closed."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import collector_reattach as CR  # noqa: E402


def _tree(t1_xy):
    # root -> rst_rl_0 (depth 1) -> leaf taps rst_n_t0 / rst_n_t1 (depth 2)
    return {"root": [0.0, 0.0], "depth": 2,
            "relays": [{"q": "rst_rl_0", "d": "rst_root_n", "xy": [200.0, 0.0], "depth": 1},
                       {"q": "rst_n_t0", "d": "rst_rl_0", "xy": [300.0, 100.0], "depth": 2},
                       {"q": "rst_n_t1", "d": "rst_rl_0", "xy": list(t1_xy), "depth": 2}]}


def _lcd(tree, sources):
    return {"collector_tree": tree, "collector_root_node": "rst_root_n", "collector_local_sources": sources,
            "collector_children": []}


def _plan(tree, sources):
    # "other" carries the same (unchanged) tree in every plan of a test
    return {"partition_types": {"ctl": {"clock": {"landing_contract": _lcd(tree, sources)}},
                                "other": {"clock": {"landing_contract": _lcd(_tree([450.0, 0.0]),
                                                                              [dict(SRC[0])])}}}}


SRC = [{"name": "cws1_i", "xy_um": [500.0, 0.0], "tap": 1}]


def test_sources_follow_repicked_relay():
    base = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))       # cws1_i 50 um from rst_n_t1
    cand = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))       # re-pick moved rst_n_t1 far away; name kept
    # without reattach the stale name is out of reach (the cand21b bind failure)
    assert CR.source_hops(cand["partition_types"]["ctl"]["clock"]["landing_contract"])[0][2] > 405
    rep = CR.reattach_plan(base, cand)
    src = cand["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_local_sources"][0]
    assert src["node"] == "rst_n_t0" and src["tap"] == 0                       # nearest same-depth relay
    assert rep["over"] == {} and rep["reattached"]["ctl"]["added_collector_cycles"] == 0
    assert rep["reattached"]["ctl"]["moved"][0]["old_node"] == "rst_n_t1"
    assert "other" not in rep["reattached"]                                    # unchanged tree untouched


def test_unchanged_plan_byte_identical(tmp_path):
    p = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    b = tmp_path / "b.json"; b.write_text(json.dumps(p, indent=1) + "\n")
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([str(b), str(b), str(out), str(rep)]) == 0
    assert out.read_bytes() == b.read_bytes()


def test_no_relay_in_reach_fails_closed(tmp_path):
    base = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    far = _tree([0.0, 900.0]); far["relays"][1]["xy"] = [0.0, 1200.0]          # both depth-2 relays out of reach
    cand = _plan(far, copy.deepcopy(SRC))
    b, c = tmp_path / "b.json", tmp_path / "c.json"
    b.write_text(json.dumps(base)); c.write_text(json.dumps(cand))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([str(b), str(c), str(out), str(rep)]) == 1 and not out.exists()


def test_stale_source_on_unchanged_tree_is_reported(tmp_path):
    bad = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))
    b = tmp_path / "b.json"; b.write_text(json.dumps(bad))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([str(b), str(b), str(out), str(rep)]) == 1
    assert json.loads(rep.read_text())["over"]["ctl"][0][0] == "cws1_i"


def _side(sources):
    return {"collector": {"types": {"ctl": {"tree": _tree([450.0, 0.0]), "local_sources": sources, "children": []},
                                    "other": {"tree": _tree([450.0, 0.0]), "local_sources": [dict(SRC[0])],
                                              "children": []}}}}


def _files(tmp_path, base, cand, side):
    b, c, si = tmp_path / "b.json", tmp_path / "c.json", tmp_path / "s.json"
    b.write_text(json.dumps(base)); c.write_text(json.dumps(cand)); si.write_text(json.dumps(side, indent=1) + "\n")
    return b, c, si


def test_sidecar_sources_follow(tmp_path):
    # the bind reads the sources from the sidecar: a10 failed on the stale sidecar copy after the plan was fixed
    base = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    cand = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))
    side = _side(copy.deepcopy(SRC))
    b, c, si = _files(tmp_path, base, cand, side)
    out, rep, so = tmp_path / "o.json", tmp_path / "r.json", tmp_path / "so.json"
    assert CR.main([str(b), str(c), str(out), str(rep), "--sidecar", str(si), str(so)]) == 0
    got = json.loads(so.read_text())["collector"]["types"]
    assert got["ctl"]["local_sources"][0]["node"] == "rst_n_t0" and got["ctl"]["local_sources"][0]["tap"] == 0
    assert got["other"] == side["collector"]["types"]["other"]                # untouched type unchanged
    assert json.loads(rep.read_text())["sidecar_changed"] == {"ctl": 2}
    so2 = tmp_path / "so2.json"                                                # no reattach -> byte-identical
    assert CR.main([str(b), str(b), str(out), str(rep), "--sidecar", str(si), str(so2)]) == 0
    assert so2.read_bytes() == si.read_bytes()


def test_sidecar_name_mismatch_fails_closed(tmp_path):
    base = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    cand = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))
    b, c, si = _files(tmp_path, base, cand, _side([dict(SRC[0], name="zz_i")]))
    out, rep, so = tmp_path / "o.json", tmp_path / "r.json", tmp_path / "so.json"
    assert CR.main([str(b), str(c), str(out), str(rep), "--sidecar", str(si), str(so)]) == 1
    assert not out.exists() and not so.exists()


def test_rerooted_collector_keeps_root_site():
    # root = local relay rst_n_t1 (an up-link source); the new tree renames the relay at that site rst_n_t0
    def rooted(tree):
        p = _plan(tree, [{"name": "cws1_i", "xy_um": [300.0, 450.0], "tap": 0}])
        p["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_root_node"] = "rst_n_t1"
        return p
    base = rooted(_tree([450.0, 0.0]))
    nt = _tree([300.0, 100.0]); nt["relays"][1]["xy"] = [455.0, 0.0]          # t0 <-> t1 sites swapped (5 um off)
    cand = rooted(nt)
    rep = CR.reattach_plan(base, cand)
    lc = cand["partition_types"]["ctl"]["clock"]["landing_contract"]
    assert lc["collector_root_node"] == "rst_n_t0"
    assert rep["reattached"]["ctl"]["rerooted"]["shift_um"] == 5.0
    assert lc["collector_local_sources"][0]["node"] == "rst_n_t1"              # source follows its site too
    side = {"collector": {"types": {"ctl": {"local_sources": [{"name": "cws1_i", "tap": 0}], "children": [],
                                            "collector_root_node": "rst_n_t1", "collector_root_xy": [450.0, 0.0]}}}}
    CR.sync_sidecar(cand, side, ["ctl"])
    row = side["collector"]["types"]["ctl"]
    assert row["collector_root_node"] == "rst_n_t0" and row["collector_root_xy"] == [450.0, 0.0]


def test_reroot_out_of_reach_fails():
    base = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    base["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_root_node"] = "rst_n_t1"
    far = _tree([0.0, 900.0]); far["relays"][1]["xy"] = [0.0, 1200.0]
    cand = _plan(far, copy.deepcopy(SRC))
    cand["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_root_node"] = "rst_n_t1"
    try:
        CR.reattach_plan(base, cand)
    except ValueError as e:
        assert "collector root rst_n_t1" in str(e)
    else:
        raise AssertionError("expected a reach failure")


if __name__ == "__main__":
    import tempfile
    for n, f in sorted(globals().items()):
        if n.startswith("test_"):
            if f.__code__.co_argcount:
                with tempfile.TemporaryDirectory() as d:
                    f(Path(d))
            else:
                f()
            print("PASS", n)


def test_rerooted_collector_unchanged_root_reattaches():
    # QC-VIS-RESITE 11-12 (slw_stm_v1__cle34a73c3): root = local relay rst_n_t0 that keeps its name, site and depth
    # while another relay moves; the sources still follow their sites and the root stays as it is
    def rooted(tree):
        p = _plan(tree, copy.deepcopy(SRC))
        p["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_root_node"] = "rst_n_t0"
        return p
    base, cand = rooted(_tree([450.0, 0.0])), rooted(_tree([0.0, 900.0]))
    rep = CR.reattach_plan(base, cand)
    lc = cand["partition_types"]["ctl"]["clock"]["landing_contract"]
    assert lc["collector_root_node"] == "rst_n_t0" and "rerooted" not in rep["reattached"]["ctl"]
    assert lc["collector_local_sources"][0]["node"] == "rst_n_t0"
    assert rep["over"] == {} and rep["reattached"]["ctl"]["added_collector_cycles"] == 0


def _moved_core_plans():
    # FABLE-FIX-KV-HG 11-19 (kv3_hgi_v1__cl141fc26e d25d): the NEW plan moved a hard ring core (band rect + pin site)
    # and re-solved the tree; BASE still holds the old band.  rst_n_t1 moved away, so the child re-attaches to t0.
    band = lambda y: {"rect_um": [17.28, y, 54.0, y + 317.52], "instance": "u_cland_x"}  # noqa: E731
    src = lambda y: [{"name": "x_i", "tap": 0, "node": "rst_n_t0", "xy_um": [300.0, 110.0], "band": band(y),  # noqa: E731
                      "max_pin_to_band_hop_um": 47.52 if y < 1000 else 51.84}]
    kid = lambda: [{"part": "pv_S_0", "node": "rst_n_t1", "tap": 1, "xy_um": [310.0, 120.0], "index": 0}]  # noqa: E731
    base = _plan(_tree([450.0, 0.0]), src(760.32))
    cand = _plan(_tree([0.0, 900.0]), src(1097.28))
    for p in (base, cand):
        p["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_children"] = kid()
    return base, cand


def test_geometry_stays_as_in_cand_only_names_are_written():
    base, cand = _moved_core_plans()
    before = copy.deepcopy(cand)
    rep = CR.reattach_plan(base, cand)
    lc = cand["partition_types"]["ctl"]["clock"]["landing_contract"]
    src, kid = lc["collector_local_sources"][0], lc["collector_children"][0]
    assert src["band"]["rect_um"] == [17.28, 1097.28, 54.0, 1414.8]            # NOT base's 760.32 / 1077.84
    assert src["max_pin_to_band_hop_um"] == 51.84
    assert (kid["node"], kid["tap"]) == ("rst_n_t0", 0)
    assert rep["reattached"]["ctl"]["written"] == [["collector_children[0].node", "rst_n_t1", "rst_n_t0"],
                                                   ["collector_children[0].tap", 1, 0]]
    # the report is complete: undoing exactly the listed writes gives CAND back
    blc = before["partition_types"]["ctl"]["clock"]["landing_contract"]
    kid.update(node="rst_n_t1", tap=1)
    assert lc == blc and cand == before


def test_report_lists_written_fields_in_file(tmp_path):
    base, cand = _moved_core_plans()
    b, c = tmp_path / "b.json", tmp_path / "c.json"
    b.write_text(json.dumps(base)); c.write_text(json.dumps(cand))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([str(b), str(c), str(out), str(rep)]) == 0
    got = json.loads(out.read_text())["partition_types"]["ctl"]["clock"]["landing_contract"]
    assert got["collector_local_sources"][0]["band"]["rect_um"][1::2] == [1097.28, 1414.8]
    assert [w[0] for w in json.loads(rep.read_text())["reattached"]["ctl"]["written"]] == \
        ["collector_children[0].node", "collector_children[0].tap"]


def test_source_reattaches_from_its_cand_site():
    # the source's own site moved with the core: the relay is picked from CAND's site, not the BASE one
    base = _plan(_tree([450.0, 0.0]), [{"name": "cws1_i", "xy_um": [500.0, 0.0], "tap": 1}])
    cand = _plan(_tree([450.0, 5.0]), [{"name": "cws1_i", "xy_um": [300.0, 480.0], "tap": 1}])   # t1 is 630 um away
    rep = CR.reattach_plan(base, cand)
    src = cand["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_local_sources"][0]
    assert src["node"] == "rst_n_t0" and src["xy_um"] == [300.0, 480.0] and rep["over"] == {}


def test_cand_source_without_base_counterpart_fails_closed(tmp_path):
    base, cand = _moved_core_plans()
    cand["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_local_sources"][0]["name"] = "new_i"
    b, c = tmp_path / "b.json", tmp_path / "c.json"
    b.write_text(json.dumps(base)); c.write_text(json.dumps(cand))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([str(b), str(c), str(out), str(rep)]) == 1 and not out.exists()


# C-COLLSRC-INDEX-DRIFT (QC-R3-SCCLK 11-29): plan tree re-solved, sources still keyed on the sidecar's tree
def test_sidecar_base_reattaches_drifted_type(tmp_path):
    cand = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))       # plan tree: rst_n_t1 now 1400 um from cws1_i
    side = _side(copy.deepcopy(SRC))                             # sidecar tree: rst_n_t1 50 um from cws1_i (the keyed tree)
    c, si = tmp_path / "c.json", tmp_path / "s.json"
    c.write_text(json.dumps(cand, indent=1) + "\n"); si.write_text(json.dumps(side))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([f"sidecar:{si}", str(c), str(out), str(rep)]) == 0
    got = json.loads(out.read_text())["partition_types"]
    assert got["ctl"]["clock"]["landing_contract"]["collector_local_sources"][0]["node"] == "rst_n_t0"
    assert got["ctl"]["clock"]["landing_contract"]["collector_tree"] == _tree([0.0, 900.0])   # the plan tree stays
    assert got["other"] == cand["partition_types"]["other"]
    r = json.loads(rep.read_text())
    assert r["sidecar_base"] == {"used": ["ctl"], "skipped": {}}
    assert r["reattached"]["ctl"]["added_collector_cycles"] == 0 and r["over"] == {}


def test_sidecar_base_in_reach_plan_byte_identical(tmp_path):
    cand = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    c, si = tmp_path / "c.json", tmp_path / "s.json"
    c.write_text(json.dumps(cand, indent=1) + "\n"); si.write_text(json.dumps(_side(copy.deepcopy(SRC))))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([f"sidecar:{si}", str(c), str(out), str(rep)]) == 0
    assert out.read_bytes() == c.read_bytes()
    assert json.loads(rep.read_text())["sidecar_base"]["used"] == []


def test_sidecar_base_far_on_both_trees_fails_closed(tmp_path):
    cand = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))
    side = _side(copy.deepcopy(SRC))
    side["collector"]["types"]["ctl"]["tree"] = _tree([0.0, 1500.0])
    c, si = tmp_path / "c.json", tmp_path / "s.json"
    c.write_text(json.dumps(cand)); si.write_text(json.dumps(side))
    out, rep = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([f"sidecar:{si}", str(c), str(out), str(rep)]) == 1 and not out.exists()


def test_bind_takes_in_reach_plan_node():
    import landing_collector as LCO
    plan_tree, side_tree = _tree([0.0, 900.0]), _tree([450.0, 0.0])
    ptype = {"clock": {"landing_contract": _lcd(plan_tree, [dict(SRC[0], node="rst_n_t0", tap=0)])}}
    row = {"tree": side_tree, "local_sources": [dict(SRC[0], node="rst_n_t1")], "children": []}
    new, ch = LCO.plan_keyed_sources(ptype, row)
    assert new is not row and new["local_sources"][0]["node"] == "rst_n_t0" and new["local_sources"][0]["tap"] == 0
    assert row["local_sources"][0]["node"] == "rst_n_t1"                          # the sidecar row is not mutated
    assert ch == [["local_sources", "cws1_i", "rst_n_t1", "rst_n_t0", 300.0]]
    # plan and sidecar agree -> the same object
    same = {"tree": side_tree, "local_sources": [dict(SRC[0], node="rst_n_t0", tap=0)], "children": []}
    assert LCO.plan_keyed_sources(ptype, same) == (same, [])
    # the sidecar node already in reach on the plan tree -> kept
    near = _tree([0.0, 900.0]); near["relays"][2]["xy"] = [480.0, 0.0]
    p2 = {"clock": {"landing_contract": _lcd(near, [dict(SRC[0], node="rst_n_t0", tap=0)])}}
    assert LCO.plan_keyed_sources(p2, row) == (row, [])
    # the sidecar tree is the tree of record (no soft plan tree) -> its keys stand
    p3 = {"clock": {"landing_contract": dict(_lcd(plan_tree, [dict(SRC[0], node="rst_n_t0", tap=0)]),
                                              collector_tree={"hard": True, "relays": []})}}
    assert LCO.plan_keyed_sources(p3, row) == (row, [])
    # collector table wrapper: unpatched table passes through unchanged
    col = {"monitor": "reset", "types": {"ctl": same}}
    assert LCO.plan_keyed_collector({"partition_types": {"ctl": ptype}}, col) == (col, {})
    got, rep = LCO.plan_keyed_collector({"partition_types": {"ctl": ptype}}, {"types": {"ctl": row}})
    assert got["types"]["ctl"]["local_sources"][0]["node"] == "rst_n_t0" and list(rep) == ["ctl"]


def test_bind_plan_key_needs_equal_depth():
    """reviews 11-29: the plan node replaces the sidecar node only at the same depth (no added / removed collector cycle)"""
    import landing_collector as LCO
    plan_tree, side_tree = _tree([0.0, 900.0]), _tree([450.0, 0.0])
    ptype = {"clock": {"landing_contract": _lcd(plan_tree, [dict(SRC[0], node="rst_n_t0", tap=0)])}}
    row = {"tree": side_tree, "local_sources": [dict(SRC[0], node="rst_n_t1")], "children": []}
    assert LCO.plan_keyed_sources(ptype, row)[1]                                   # same depth: taken
    deeper = copy.deepcopy(side_tree)
    for r in deeper["relays"]:
        if r["q"] == "rst_n_t1":
            r["depth"] = r["depth"] + 1
    row2 = dict(row, tree=deeper)
    assert LCO.plan_keyed_sources(ptype, row2) == (row2, [])                       # depth differs: sidecar key stands


def test_repick_over_reach_unchanged_tree(tmp_path):
    """C-COLLECTOR-SRC-REACH 11-29: same tree, a source keyed on the wrong tap (>405 um) takes the nearest same-depth relay"""
    p = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))          # cws1_i keyed rst_n_t1, 1400 um away: over reach
    bad = tmp_path / "bad.json"; bad.write_text(json.dumps(p, indent=1) + "\n")
    lc = p["partition_types"]["ctl"]["clock"]["landing_contract"]
    assert CR.source_hops(lc)[0][2] > 405
    assert CR.reattach_plan(copy.deepcopy(p), copy.deepcopy(p))["over"]       # default: nothing repicked, miss stays reported
    rep = CR.reattach_plan(copy.deepcopy(p), p, repick_over_reach=True)
    src = lc["collector_local_sources"][0]
    assert src["node"] == "rst_n_t0" and src["tap"] == 0 and rep["over"] == {}
    assert rep["reattached"]["ctl"]["added_collector_cycles"] == 0 and rep["reattached"]["ctl"]["repicked_over_reach"]
    assert "other" not in rep["reattached"]                                      # in-reach type byte-identical
    ok = _plan(_tree([450.0, 0.0]), copy.deepcopy(SRC))
    b = tmp_path / "b.json"; b.write_text(json.dumps(ok, indent=1) + "\n")
    out, rp = tmp_path / "o.json", tmp_path / "r.json"
    assert CR.main([str(b), str(b), str(out), str(rp), "--repick-over-reach"]) == 0
    assert out.read_bytes() == b.read_bytes()
    assert CR.main([str(bad), str(bad), str(out), str(rp)]) == 1
    assert CR.main([str(bad), str(bad), str(out), str(rp), "--repick-over-reach"]) == 0
    fixed = json.loads(out.read_text())
    assert fixed["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_local_sources"][0]["node"] == "rst_n_t0"


def test_repick_type_writer_guard():
    """writer-side helper (retap / added_tap_recentre after a tree republish): in place, same depth, in-reach untouched"""
    p = _plan(_tree([0.0, 900.0]), copy.deepcopy(SRC))
    written, over = CR.repick_type(p, "ctl")
    assert over == [] and [w for w in written if w[0].endswith(".node")] == [["collector_local_sources[0].node", None, "rst_n_t0"]]
    assert CR.repick_type(p, "ctl") == ([], [])                 # idempotent
    assert CR.repick_type(p, "other") == ([], [])               # in-reach type untouched
    assert CR.repick_type(p, "absent") == ([], [])
    p["partition_types"]["ctl"]["clock"]["landing_contract"]["collector_tree"].pop("root")
    assert CR.repick_type(p, "ctl") == ([], [])                 # a tree without a root is never walked
