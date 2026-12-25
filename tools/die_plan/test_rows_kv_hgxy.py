import re
import pytest
import rows_kv_hgxy as X

CUTS = [[(50.0 + 0.08, 17.28), (306.72, 181.44)], [(246.24, 155.52), (978.0, 86.4)]]


def plan():
    t = {"outline_um": [1278.72, 1520.64], "hard_cores": [
        {"inst": "a", "origin_um": [60.0, 20.0], "outline_um": [200.0, 200.0]},
        {"inst": "b", "origin_um": [340.0, 260.0], "outline_um": [200.0, 200.0]}]}
    o = {"outline_um": [400.0, 1520.64]}
    parts = []
    for i, (x, orient) in enumerate(((0.0, "R0"), (2000.0, "MY"))):
        parts.append({"name": f"hg{i}", "type": "kv3_hg", "origin_um": [x, 0.0], "orient": orient})
    parts.append({"name": "n0", "type": "kv3_hg", "origin_um": [0.0, 1520.64], "orient": "MX"})
    parts.append({"name": "side", "type": "other", "origin_um": [3278.72, 0.0], "orient": "R0"})
    return {"die": {"outline_um": [3678.72, 3041.28]}, "partition_types": {"kv3_hg": t, "other": o}, "partitions": parts, "ports": []}


def test_die_cuts_mirror():
    dc = X.die_cuts(plan(), lambda tn: CUTS)
    assert (306.72, 181.44) in dc[0] and (round(2000.0 + 1278.72 - 306.72, 6), 181.44) in dc[0]
    assert (246.24, 155.52) in dc[1] and (round(1520.64 * 2 - 246.24, 6), 155.52) in dc[1]
    assert len(dc[0]) == 4 and len(dc[1]) == 4


def test_slots_grow_in_x_and_y():
    new, rep = X.stretch(plan(), lambda tn: CUTS, retap=False)
    dx, dy = 17.28 + 181.44, 155.52 + 86.4
    assert not rep["placement_errors"] and not rep["hg_outline_errors"]
    assert rep["hg_outlines_um"] == [(round(1278.72 + dx, 6), round(1520.64 + dy, 6))]
    assert new["die"]["outline_um"] == [round(3678.72 + 2 * dx, 6), round(3041.28 + 2 * dy, 6)]
    P = {p["name"]: p for p in new["partitions"]}
    assert P["n0"]["origin_um"] == [0.0, round(1520.64 + dy, 6)]
    other = new["partition_types"][P["side"]["type"]]["outline_um"]       # same rows: stretched in y only
    assert other == [400.0, round(1520.64 + dy, 6)]
    # the block kit rule in the type frame: core b is past both x cuts and the first y cut
    b = new["partition_types"][P["hg0"]["type"]]["hard_cores"][1]["origin_um"]
    assert b == [round(340.0 + dx, 6), round(260.0 + 155.52, 6)]


def test_flipped_instance_gives_the_same_type():
    new, rep = X.stretch(plan(), lambda tn: CUTS, retap=False)
    assert not [n for n in rep.get("split_types", {}) if re.match("kv3_hg", n)]


def test_sidecar_regions_windows_and_points_follow():
    raw = plan()
    new, rep = X.stretch(raw, lambda tn: CUTS, retap=False)
    side = {"regions": [{"parts": ["hg0", "side"], "box_um": [0, 0, 1, 1]}],
            "collector": {"types": {"kv3_hg": {"bus_geometry": {"b": {"face": "N", "window_um": [400.0, 410.0]}},
                                               "mask": {"up_xy": [340.0, 260.0]}, "bands": {"b": {"rect_um": [340.0, 260.0, 350.0, 270.0]}},
                                               "tree": {"root": [340.0, 260.0]}}}}}
    n = X.map_sidecar(side, raw, new, rep["die_cuts_um"])
    t = side["collector"]["types"]["kv3_hg"]
    dx, dy = 17.28 + 181.44, 155.52
    assert n["regions"] == 1 and n["types"] == 1
    P = {p["name"]: p for p in new["partitions"]}
    right = P["side"]["origin_um"][0] + new["partition_types"][P["side"]["type"]]["outline_um"][0]
    assert side["regions"][0]["box_um"][0] == 0.0 and abs(side["regions"][0]["box_um"][2] - right) < 1e-6
    assert t["mask"]["up_xy"] == [round(340.0 + dx, 6), round(260.0 + dy, 6)]
    assert t["bands"]["b"]["rect_um"][:2] == t["mask"]["up_xy"]
    assert t["bus_geometry"]["b"]["window_um"] == [round(400.0 + dx, 6), round(410.0 + dx, 6)]
    assert t["tree"]["root"] == [340.0, 260.0]


def test_family_regex_grows_another_family_in_y_only():
    """PV-WIDEN 12-06: --family adds a type family to the same die step map; --only-family drops the hg default"""
    try:
        assert X.set_families(["^kv3_pv"]) == "(?:^kv3_hg(_|$))|(?:^kv3_pv)"
        assert X.set_families(["^kv3_pv"], with_hg=False) == "^kv3_pv"
        t = {"outline_um": [1080.0, 1520.64], "hard_cores": [
            {"inst": "p1", "origin_um": [52.0, 336.96], "outline_um": [380.0, 190.08]},
            {"inst": "j", "origin_um": [164.0, 604.8], "outline_um": [172.8, 172.8]}]}
        raw = {"die": {"outline_um": [1080.0, 1520.64]}, "partition_types": {"kv3_pv_x": t},
               "partitions": [{"name": "pv0", "type": "kv3_pv_x", "origin_um": [0.0, 0.0], "orient": "R0"}], "ports": []}
        cuts = [[], [(565.92, 155.52)]]
        assert X.die_cuts(raw, lambda tn: cuts) == [[], [(565.92, 155.52)]]
        wide = dict(raw, partition_types=dict(raw["partition_types"], kv3_pv_w={"outline_um": [2160.0, 1520.64]}),
                    partitions=raw["partitions"] + [{"name": "pvw", "type": "kv3_pv_w", "origin_um": [0.0, 1520.64], "orient": "R0"}])
        assert X.die_cuts(wide, lambda tn: cuts)[0] == []      # overlapping x spans are no conflict when nobody cuts x
        new, rep = X.stretch(raw, lambda tn: cuts, retap=False)
        assert not rep["placement_errors"] and not rep["hg_outline_errors"]
        nt = new["partition_types"][new["partitions"][0]["type"]]
        assert nt["outline_um"] == [1080.0, 1676.16]
        org = {c["inst"]: c["origin_um"] for c in nt["hard_cores"]}
        assert org["p1"] == [52.0, 336.96] and org["j"] == [164.0, 760.32]       # the join moves up, the pair row below the cut stays
    finally:
        X.HG = X.HG_DEFAULT


# ---- KV-AREA 12-08: spanning bands, one-axis cuts, cut-crossing self-gate ---------------------------------------------------
def spanning():
    t = {"outline_um": [1080.0, 100.0], "hard_cores": [{"inst": "a", "origin_um": [0.0, 0.0], "outline_um": [100.0, 50.0]}]}
    wide = {"outline_um": [2160.0, 100.0], "hard_cores": []}
    parts = [{"name": "p0", "type": "kv3_hg", "origin_um": [0.0, 0.0], "orient": "R0"},
             {"name": "p1", "type": "kv3_hg", "origin_um": [1080.0, 0.0], "orient": "R0"},
             {"name": "v", "type": "kv3_hg_v1n", "origin_um": [0.0, 100.0], "orient": "R0"}]
    return {"die": {"outline_um": [2160.0, 200.0]}, "partition_types": {"kv3_hg": t, "kv3_hg_v1n": wide}, "partitions": parts, "ports": []}


def cuts_span(tn):
    return [[(540.0, 1080.0), (1620.0, 1080.0)] if tn.endswith("v1n") else [(540.0, 1080.0)], []]


def test_spanning_band_merges_and_empty_ycuts():
    dc = X.die_cuts(spanning(), cuts_span)
    assert dc[0] == [(540.0, 1080.0), (1620.0, 1080.0)] and dc[1] == []


def test_spanning_band_refuses_a_disagreement():
    bad = lambda tn: [[(540.0, 1080.0), (1700.0, 1080.0)] if tn.endswith("v1n") else [(540.0, 1080.0)], []]
    with pytest.raises(SystemExit, match="common range"):
        X.die_cuts(spanning(), bad)


def test_self_gate_core_and_port_crossing():
    assert X.cut_crossings(spanning(), cuts_span) == []
    through_core = lambda tn: [[(50.0, 8.64)], []]
    assert any("hard core a" in m for m in X.cut_crossings(spanning(), through_core))
    assert X.cut_crossings(spanning(), through_core, allow="^kv3_hg") == []
    raw = spanning()
    raw["ports"] = [{"id": "L0", "face": "N", "window_um": [530.0, 550.0], "src": {"part": "p0"}, "dst": {"part": "v"}}]
    assert any("port L0" in m for m in X.cut_crossings(raw, cuts_span))
    raw = spanning()
    raw["partitions"][1]["orient"] = "MY"                    # mirrored: the opt-out does not apply
    assert any("hard core a" in m for m in X.cut_crossings(raw, through_core, allow="^kv3_hg"))
