import clock_leaf_report as C

HITS = """OBJ spot 12 sig M3 clknet_7_17__leaf_clk shape_um 765.756 216.216 765.774 232.254
OBJ spot 14 sig M4 clk_t4 shape_um 16.881 221.580 17.748 221.604
OBJ spot 14 sig M4 clk_t4 shape_um 16.881 221.580 17.748 221.604
OBJ spot 3 sig M2 data_net_7 shape_um 1 2 3 4
SPOTHIT 0 rect_um 357.480 17.820 359.100 18.090
"""


def test_marks_clock_only_and_dedup():
    t = C.marks_from_hits(HITS.splitlines())
    assert t.count("violation type") == 2
    assert "bbox = (765.756, 216.216) - (765.774, 232.254) on Layer M3" in t
    assert "data_net_7" not in t
    assert C.nets_from_marks(t) == ["clknet_7_17__leaf_clk", "clk_t4"]
    assert "data_net_7" in C.marks_from_hits(HITS.splitlines(), only_clock=False)


def test_net_metrics_length_vias_rc():
    rc = {"M3": (2.0, 0.5, 0.02), "M4": (1.0, 0.25, 0.02)}
    sh = [("M3", 0, 0, 10.02, 0.02, False), ("M4", 0, 0, 0.02, 4.02, False), ("", 0, 0, 0, 0, True), ("", 0, 0, 0, 0, True)]
    m = C.net_metrics(sh, rc)
    assert abs(m["length"] - 14.0) < 1e-9 and m["vias"] == 2
    assert abs(m["layers"]["M3"] - 10.0) < 1e-9 and abs(m["layers"]["M4"] - 4.0) < 1e-9
    assert abs(m["R"] - (2.0 * 10 / 0.02 + 1.0 * 4 / 0.02)) < 1e-6
    assert abs(m["C"] - (0.5 * 10 * 0.02 + 0.25 * 4 * 0.02)) < 1e-9
    assert abs(m["delay"] - 0.5 * m["R"] * m["C"]) < 1e-6


def test_rows_columns_and_missing_net():
    b = {"n1": {"length": 10.0, "vias": 4, "layers": {"M3": 10.0}, "R": 1.0, "C": 2.0, "delay": 1.0}}
    a = {"n1": {"length": 12.5, "vias": 6, "layers": {"M3": 8.0, "M4": 4.5}, "R": 1.5, "C": 2.5, "delay": 1.9}}
    r = C.rows(["n1", "gone"], b, a)
    assert r[0][3] == "2.500" and r[0][6] == 2 and r[0][8] == "M3:8.000;M4:4.500"
    assert r[1][1] == "0.000" and r[1][4] == 0
    txt = C.render(r).splitlines()
    assert txt[0].split("\t") == list(C.CLR_COLUMNS) and len(txt) == 3
    assert all("ESTIMATE" in x for x in (r[0][-1], r[1][-1]))


def test_marks_cli(tmp_path):
    h = tmp_path / "h"
    h.write_text(HITS)
    o = tmp_path / "m.rpt"
    assert C.main(["marks", "--hits", str(h), "--out", str(o)]) == 0
    assert o.read_text().count("violation type") == 2
