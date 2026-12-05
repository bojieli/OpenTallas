import pytest
import hg_tile_grid as T

# kv3_hg_v1p5 (plan_row_REFLOOR-KV) hard cores, type frame, um: 4 head columns, ectl row, astk slices, face landings, channel landing
def _v1p5():
    cs = []
    for h, xs in ((0, (60.48, 336.96)), (1, (656.64, 976.32))):
        for k, (x, y) in enumerate([(xs[0], 17.28), (xs[1], 17.28), (xs[0], 336.96), (xs[1], 336.96),
                                    (xs[0], 725.76), (xs[1], 725.76), (xs[0], 1002.24), (xs[1], 1002.24)]):
            cs.append(dict(inst=f"head{h}_e{k}", x=x, y=y, w=216.0, h=216.0))
    for i, (x, w) in enumerate(((60.48, 216.0), (336.96, 243.648), (656.64, 243.648), (976.32, 216.0))):
        cs.append(dict(inst=f"ectl_q{i}", x=x, y=1321.92, w=w, h=172.8))
    for i, x in enumerate((82.08, 349.92, 665.28, 984.96)):
        cs.append(dict(inst=f"ex{i}", x=x, y=604.8, w=190.08, h=112.32))
    cs.append(dict(inst="cl_w1", x=8.64, y=175.5, w=43.2, h=219.0))          # W-face landing
    cs.append(dict(inst="cl_w2", x=8.64, y=449.28, w=43.6, h=217.7))
    cs.append(dict(inst="cl_mid", x=250.56, y=259.2, w=105.0, h=55.3))        # landing in the col0/col1 channel
    cs.append(dict(inst="cl_e1", x=1200.96, y=103.68, w=47.95, h=50.1))       # E-face landing
    return cs


def test_columns_found():
    cols = T.head_columns(_v1p5())
    assert len(cols) == 4
    assert [round(c["x0"], 2) for c in cols] == [60.48, 336.96, 656.64, 976.32]
    assert sum(len(c["members"]) for c in cols) == 16 + 4 + 4
    assert round(cols[1]["x1"], 3) == round(336.96 + 243.648, 3)           # ectl q1 is the widest member


def test_noop_when_no_growth():
    cs = _v1p5()
    s = T.solve(cs, 1278.72, 1278.72)
    # equal channels from the current free width: not identical to the base (60.5/104/103) but the same total
    assert abs(sum(s["gaps"]) - (60.48 + 76.032 + 76.032)) < 1e-3
    assert T.overlaps(cs, s["dx"]) == []


def test_surplus_goes_to_channels_and_faces_follow():
    cs = _v1p5()
    s = T.solve(cs, 1278.72 + 518.4, 1278.72)
    assert s["report"]["left"] == 60.48 and abs(s["report"]["right"] - (1278.72 - (976.32 + 216.0))) < 1e-6
    assert all(g > 150 for g in s["gaps"])
    assert s["dx"]["cl_w1"] == 0.0 and s["dx"]["cl_w2"] == 0.0              # W-face landings stay at the face (first column does not move)
    assert abs(s["dx"]["cl_e1"] - 518.4) < 1e-6                              # E-face landing follows the last column = the E face
    assert T.overlaps(cs, s["dx"]) == []
    # a column moves rigidly: every core of a column gets the same dx
    for col in T.head_columns(cs):
        assert len({s["dx"][m] for m in col["members"]}) == 1


def test_channel_landing_keeps_relative_position():
    cs = _v1p5()
    s = T.solve(cs, 1278.72 + 259.2, 1278.72)
    c = next(c for c in cs if c["inst"] == "cl_mid")
    nx = c["x"] + s["dx"]["cl_mid"]
    left_col_right = 60.48 + s["dx"]["head0_e0"] + 216.0
    right_col_left = 336.96 + s["dx"]["head0_e1"]
    assert left_col_right <= nx and nx + c["w"] <= right_col_left + 1e-6


def test_lattice_and_exact_total():
    s = T.solve(_v1p5(), 1278.72 + 216.0, 1278.72)
    assert abs(sum(s["gaps"][:-1]) % 8.64) < 1e-6 or abs(sum(s["gaps"][:-1]) % 8.64 - 8.64) < 1e-6
    r = s["report"]
    assert abs(r["left"] + r["right"] + sum(s["gaps"]) + sum(c["width"] for c in r["columns"]) - r["outline_w"]) < 1e-3


def test_weights():
    s = T.solve(_v1p5(), 1278.72 + 518.4, 1278.72, weights=[2, 1, 1])
    assert s["gaps"][0] > s["gaps"][1]


def test_refuses_when_not_fitting():
    with pytest.raises(ValueError):
        T.solve(_v1p5(), 1278.72 - 100, 1278.72)
    with pytest.raises(ValueError):
        T.solve(_v1p5()[:2], 800, 800)                                         # one column only
    with pytest.raises(ValueError):
        T.solve(_v1p5(), 1800, 1278.72, weights=[1, 0, 1])


def test_overlap_detector():
    cs = _v1p5()
    assert T.overlaps(cs, {"head0_e1": -100.0}) != []


def test_strip_redistribution_same_outline():
    """post-strip frame: everything shifted 112.32 east, outline +216; give 56 um back as a face strip and 160 um to the channels"""
    cs = [dict(c, x=c["x"] + 112.32) for c in _v1p5()]
    W = 1278.72 + 216.0
    s = T.solve(cs, W, W, left=60.48 + 56.0, right=(W - (976.32 + 112.32 + 216.0)) - 56.0 - 0.0)
    assert s["dx"]["head0_e0"] == pytest.approx(56.0 - 112.32)
    assert s["dx"]["cl_w1"] == s["dx"]["head0_e0"]                           # W landing glued to column 0
    assert s["dx"]["cl_e1"] == s["dx"]["head1_e1"]                           # E landing glued to the last column
    assert T.overlaps(cs, s["dx"]) == []


def test_physical_parts_follow_the_last_column():
    ty = dict(hard_cores=[dict(inst=c["inst"], origin_um=[c["x"], c["y"]], outline_um=[c["w"], c["h"]]) for c in _v1p5()],
              contents=[dict(), dict(physical_parts=[dict(origin_um=[1207.44, 676.092], outline_um=[55.32, 22.44]),
                                                      dict(origin_um=[1207.44, 738.732], outline_um=[57.048, 42.12])])])
    cs = T.cores_of_type(ty, parts=True)
    assert {c["inst"] for c in cs if c["inst"].startswith("phys:")} == {"phys:1:0", "phys:1:1"}
    s = T.solve(cs, 1278.72 + 259.2, 1278.72)
    assert s["dx"]["phys:1:0"] == s["dx"]["head1_e1"] and s["dx"]["phys:1:1"] == s["dx"]["head1_e1"]
    assert len(T.head_columns(cs)) == 4          # the E-edge macros are not a fifth column
    assert T.overlaps(cs, s["dx"]) == []
    assert T.shift_parts(ty, s["dx"]) == 2
    assert ty["contents"][1]["physical_parts"][0]["origin_um"][0] == pytest.approx(1207.44 + s["dx"]["head1_e1"])


def _plan_type():
    cs = _v1p5()
    return dict(partition_types={"kv3_hg_v1p5": dict(
        outline_um=[1278.72, 1520.64],
        hard_cores=[dict(inst=c["inst"], origin_um=[c["x"], c["y"]], outline_um=[c["w"], c["h"]]) for c in cs],
        contents=[dict(physical_parts=[dict(origin_um=[1207.44, 676.092], outline_um=[55.32, 22.44])])])})


def test_row_targets_tile_and_strip():
    import rows_kv_hgtile as R
    dx, W1, rep = R.targets(_plan_type(), "kv3_hg_v1p5", "tile", 259.2, 51.84, None, 112.32)
    assert W1 == pytest.approx(1537.92) and rep["mode"] == "tile"
    assert rep["left"] == pytest.approx(60.48 + 51.84)                         # face margin = original + KEEP
    assert dx["phys:0:0"] == dx["head1_e1"]
    dx, W1, rep = R.targets(_plan_type(), "kv3_hg_v1p5", "strip", 216.0, 51.84, None, 112.32)
    assert W1 == pytest.approx(1494.72) and set(dx.values()) == {112.32} and rep["we"] == pytest.approx(103.68)
