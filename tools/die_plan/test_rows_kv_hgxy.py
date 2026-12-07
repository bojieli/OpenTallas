import re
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
