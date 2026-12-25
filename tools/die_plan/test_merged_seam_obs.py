import merged_seam_obs as S


def mk(cat, bbox_nm, zone="HARDCORE", window=0):
    return dict(category=cat, zone=zone, bbox_dbu=[int(v * 4) for v in bbox_nm], window=window, master="m")


def test_select_skips_parent_zone_and_witnessed():
    a = mk("SHORT.M4", (0, 0, 10, 24))
    b = mk("M4.S.5", (100, 24, 111, 24))
    c = mk("M5.S.1", (0, 0, 1, 1), zone="PARENT")
    got = S.select([a, b, c], [("SHORT.M4", tuple(a["bbox_dbu"]), 0)])
    assert [m["category"] for m in got] == ["M4.S.5"]
    assert S.select([a])[0]["layer"] == "M4"
    assert S.select([mk("V4.M5.AUX.2", (0, 0, 24, 24))])[0]["layer"] == "V4"


def test_s5_m4_blocks_only_the_projecting_piece():
    m = S.select([mk("M4.S.5", (1000, 224, 1011, 224))])[0]
    assert S.match(m, (900, 200, 1011, 224)) == (1000, 200, 1011, 224)
    assert S.match(m, (900, 300, 1011, 324)) is None
    assert S.match(m, (1011, 200, 1200, 224)) is None


def test_s5_m5_vertical():
    m = S.select([mk("M5.S.5", (224, 500, 224, 510))])[0]
    assert S.match(m, (224, 300, 248, 510)) == (224, 500, 248, 510)
    assert S.match(m, (300, 300, 324, 510)) is None


def test_via_blocked_whole_and_width_run_clipped():
    v = S.select([mk("V4.S.1-2-3", (24, 24, 48, 48))])[0]
    assert S.match(v, (24, 24, 48, 48)) == (24, 24, 48, 48)
    assert S.match(v, (200, 24, 224, 48)) is None
    w = S.select([mk("M4.W.3", (1000, 100, 1144, 100))])[0]
    r = S.match(w, (800, 88, 2000, 112))
    assert r[0] >= 998 and r[2] <= 1146 and r[1] >= 98 and r[3] <= 102


def test_emit_lists_nets_and_unowned():
    marks = S.select([mk("M4.S.5", (1000, 224, 1011, 224)), mk("M4.S.5", (5000, 224, 5011, 224))])
    idx = S.Index(marks)
    idx.add("n\\[3\\]", "M4", (900, 200, 1011, 224), "rect_patch")
    tcl, rep = S.emit(idx)
    assert "{n\\[3\\]}" in tcl and "findLayer M4] 1000 200 1011 224" in tcl
    assert rep["nets"] == 1 and rep["without_parent"] == {"M4.S.5": 1}


def test_trim_edit_keeps_corner_order():
    marks = [("M4", 1000, 224, 1001, 224, "m")]
    assert S.trim_edit("M4", (990, 212), (-20, -12, 11, 12), marks) == [-20, -12, 10, 12]
    assert S.trim_edit("M4", (990, 212), (11, 12, -20, -12), marks) == [10, 12, -20, -12]
    assert S.trim_edit("M4", (990, 500), (-20, -12, 11, 12), marks) is None
    idx = S.Index([])
    tcl, rep = S.emit(idx, [("n", 3, (1, 2, 3, 4), (1, 2, 2, 4))])
    assert "lappend ::seam_trim [list {n} 3 {1 2 3 4} {1 2 2 4}]" in tcl and rep["trims"] == 1
