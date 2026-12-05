import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chan_cap as cc  # noqa: E402
import chan_validate as cv  # noqa: E402

LAYERS = [
    {"name": "M2", "dir": "HORIZONTAL", "pitch": 0.036},
    {"name": "M3", "dir": "VERTICAL", "pitch": 0.036},
    {"name": "M4", "dir": "HORIZONTAL", "pitch": 0.048},
    {"name": "M5", "dir": "VERTICAL", "pitch": 0.048},
]
CFG = dict(cc.DEFAULTS, layers=["M2", "M3", "M4", "M5"], eff_h=1.0, eff_v=1.0)


def two_macros(gap):
    return [dict(name="A", x0=0, y0=0, x1=100, y1=200), dict(name="B", x0=100 + gap, y0=0, x1=200 + gap, y1=200)]


def test_tracks_per_um_uses_adjust_and_direction():
    th, tv = cc.tracks_per_um(LAYERS, CFG)
    assert abs(th - (0.6 / 0.036 + 0.75 / 0.048)) < 1e-9
    assert abs(tv - (0.6 / 0.036 + 0.75 / 0.048)) < 1e-9


def test_find_channels_pair_and_blocked():
    ms = two_macros(20)
    ch = cc.find_channels(ms, [0, 0, 220, 200], CFG)
    pair = [c for c in ch if c["b"] == "B"]
    assert len(pair) == 1 and pair[0]["axis"] == "V" and abs(pair[0]["gap"] - 20) < 1e-9
    # a macro dropped into the gap blocks the pair
    ms.append(dict(name="C", x0=105, y0=50, x1=115, y1=150))
    ch = cc.find_channels(ms, [0, 0, 220, 200], CFG)
    assert not [c for c in ch if c["a"] == "A" and c["b"] == "B"]


def test_required_gap_monotone_in_demand():
    th, tv = cc.tracks_per_um(LAYERS, CFG)
    req = []
    for n in (50, 100, 400):
        g = cc.Grid([0, 0, 220, 200], 1.0)
        g.mark_macros(two_macros(20))
        # n vertical wires through the gap, x = 110, full height
        E = np.array([[110.0, 5.0, 110.0, 195.0, float(n)]])
        g.add_edges(E)
        c = cc.find_channels(two_macros(20), [0, 0, 220, 200], CFG)[0]
        m = cc.channel_metrics(c, g, th, tv, CFG)
        assert abs(m["demand_along"] - n) < 1e-3
        req.append(m["required_gap"])
    assert req[0] < req[1] < req[2]
    # required gap is exactly halo*2 + demand / (tracks x target_util)
    assert abs(req[1] - (2 * CFG["halo_um"] + 100 / (tv * CFG["target_util"]))) < 1e-6


def test_wire_outside_gap_is_not_counted():
    th, tv = cc.tracks_per_um(LAYERS, CFG)
    g = cc.Grid([0, 0, 220, 200], 1.0)
    g.add_edges(np.array([[50.0, 5.0, 50.0, 195.0, 300.0]]))     # runs inside macro A, not in the gap
    c = cc.find_channels(two_macros(20), [0, 0, 220, 200], CFG)[0]
    assert cc.channel_metrics(c, g, th, tv, CFG)["demand_along"] == 0


def test_mst_and_edges(tmp_path):
    assert cc.mst_edges([(0, 0, "C"), (1, 1, "C")]) == [(0, 1)]
    e = cc.mst_edges([(0, 0, "C"), (10, 0, "C"), (11, 0, "C")])
    assert sorted(tuple(sorted(x)) for x in e) == [(0, 1), (1, 2)]
    p = tmp_path / "n.tsv"
    p.write_text("n1\t2\t0\t0\tC\t10\t0\tM0\nbig\t99\n")
    E, big = cc.nets_to_edges(str(p))
    assert E.shape == (1, 5) and big == 1


def test_ft_edges_from_kit(tmp_path):
    (tmp_path / "ft_stations.txt").write_text("# c\nft0 3 N S 1 100 1 50 1 0\n")
    (tmp_path / "ft_track_use.json").write_text(json.dumps({"slots": [{"slot": "ft0", "width": 70}]}))
    E = cc.ft_edges_from_kit(str(tmp_path))
    assert E.shape == (2, 5) and (E[:, 4] == 70).all()


def test_rpt_parse_and_stats(tmp_path):
    t = ("violation type: Horizontal congestion\n\tsrcs: net:a\n\tcomment: capacity:8 usage:11 congestion:3\n"
         "\tbbox = (10.0, 20.0) - (10.57, 20.57) on Layer -\n")
    p = tmp_path / "c.rpt"
    p.write_text(t)
    r = cv.parse_rpt(str(p))
    assert r.shape == (1, 6) and r[0, 3] == 3 and r[0, 0] == 0
    assert abs(cv.spearman([1, 2, 3, 4], [10, 20, 30, 40]) - 1) < 1e-9
    assert abs(cv.spearman([1, 2, 3, 4], [4, 3, 2, 1]) + 1) < 1e-9
    assert cv.auc2([3, 4, 1, 2], [True, True, False, False]) == 1.0
    assert abs(cv.boxmean(np.ones((5, 5)), 3).mean() - 1) < 1e-9
