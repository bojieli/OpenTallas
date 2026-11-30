"""classifier on synthetic path_census dumps (no OpenROAD)"""
import json

import path_classify as pc

HDR = "#census paths 1 n 10\n"


def dump(tmp_path, p, pts, stage="grt", launch=None):
    txt = HDR + "\t".join(["P", "0"] + p) + "\n" + "".join("\t".join(["T", "0"] + q) + "\n" for q in pts)
    if launch:
        txt += "L\t%s\t%s\n" % launch
    (tmp_path / "paths.tsv").write_text(txt)
    (tmp_path / "meta.json").write_text(json.dumps(dict(stage=stage)))
    return pc.census(tmp_path, -42.0)["worst"]


def test_lockup_latch_into_core(tmp_path):
    r = dump(tmp_path, ["-297.6", "setup", "nan", "u_lk_nk_a/q$_DLATCH_N_/Q", "u_t22/rst_n", "792.2", "494.6", "-457", "-796"],
             [["u_lk_nk_a/q$_DLATCH_N_/Q", "792.0", "drv", "DLLx1_ASAP7_75t_R", "546", "739", "1", "n"],
              ["u_t22/rst_n", "792.2", "load", "qfd_tile_nk_a0c", "315", "648", "0", "-"]])
    assert r["cls"] == "f:latch-halfcycle>core"


def test_long_buffered_leg_is_distance(tmp_path):
    pts = [["a/q$_DFF_P_/QN", "320.0", "drv", "DFFHQNx1_ASAP7_75t_R", "0", "0", "1", "n0"]]
    t = 320.0
    for i in range(10):
        x = str(100 * (i + 1))
        pts.append(["b%d/A" % i, str(t + 45), "load", "BUFx6f_ASAP7_75t_L", x, "0", "0", "-"])
        pts.append(["b%d/Y" % i, str(t + 90), "drv", "BUFx6f_ASAP7_75t_L", x, "0", "1", "n%d" % (i + 1)])
        t += 90
    pts.append(["c/q$_DFF_P_/D", str(t + 10), "load", "DFFHQNx1_ASAP7_75t_R", "1100", "0", "0", "-"])
    r = dump(tmp_path, ["-140", "setup", "nan", "a/q$_DFF_P_/QN", "c/q$_DFF_P_/D", str(t + 10), "1090", "20", "300"], pts,
             launch=("a/q$_DFF_P_", "300"))
    assert r["cls"] == "a:distance" and r["bufs"] == 10


def test_short_path_with_small_window_is_skew(tmp_path):
    r = dump(tmp_path, ["-150", "setup", "nan", "a/q$_DFF_P_/QN", "u_core/d[0]", "600", "450", "-460", "-700"],
             [["a/q$_DFF_P_/QN", "380", "drv", "DFFHQNx1_ASAP7_75t_R", "0", "0", "1", "n0"],
              ["u_core/d[0]", "600", "load", "qfd_tile", "90", "0", "0", "-"]], launch=("a/q$_DFF_P_", "300"))
    assert r["cls"] == "d:core-pretap"
