"""CHECK-ROUTECUT: a narrow street over capacity is flagged and named; the same street under capacity, or with a free detour, is silent."""
import sys
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import routecut as R  # noqa: E402

LAYERS = ["M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9"]


def make(tmp_path, nets, macros=(), die=(0, 0, 400, 400), obs_top="M8"):
    """nets: [(label, [(x, y), ...])]; macros: [(name, x0, y0, x1, y1)], obstructed M1..obs_top"""
    px, py, ptr, lab, vocab = [], [], [0], [], []
    for name, pins in nets:
        if name not in vocab:
            vocab.append(name)
        lab.append(vocab.index(name))
        px += [p[0] for p in pins]
        py += [p[1] for p in pins]
        ptr.append(len(px))
    boxes = np.array([m[1:] for m in macros], float).reshape(-1, 4)
    arrs = dict(die=np.array(die, float), macros=boxes, mnames=np.array([m[0] for m in macros], str), mmasters=np.array([m[0] for m in macros], str),
                px=np.array(px, np.float32), py=np.array(py, np.float32), ptr=np.array(ptr, np.int64), lab=np.array(lab, np.int32),
                vocab=np.array(vocab, str), max_layer=np.array("M7"), design=np.array("t"))
    for i, layer in enumerate(LAYERS):
        arrs["obs_" + layer] = boxes.astype(np.float32) if i <= LAYERS.index(obs_top) else np.zeros((0, 4), np.float32)
    path = tmp_path / "dump.npz"
    np.savez(path, **arrs)
    return str(path)


def strip_nets(n):
    """n vertical wires that start and end inside a 40 um strip between the die edge and a core"""
    return [("u_bus[]", [(2 + 36 * (i % 97) / 97, 20), (2 + 36 * (i % 89) / 89, 380)]) for i in range(n)]


CORE = [("u_core", 40, 60, 340, 340)]          # blocks every layer: no way over it, 60 um behind it


def test_overfull_edge_strip_fails_and_names_the_bus_and_fix(tmp_path):
    res = R.analyse(make(tmp_path, strip_nets(4000), CORE), margin_um=20)
    assert res["verdict"] == "FAIL"
    c = res["cuts"][0]
    assert c["direction"] == "V" and c["kind"] == "edge-strip" and c["between"] == ["die edge", "u_core"]
    assert c["cut_bits"] > c["cut_tracks"] and c["buses"][0][0] == "u_bus[]"
    assert "shift core u_core" in c["fix"] and "core shape unchanged" in c["fix"]


def test_row_proposed_only_when_there_is_room_behind_the_core(tmp_path):
    res = R.analyse(make(tmp_path, strip_nets(1900), CORE), margin_um=20, fail_excess=50, fail_total=100)
    row = res["cuts"][0]["plan_row"]
    assert row and row["action"] == "shift_core" and row["inst"] == "u_core" and row["delta_um"] > 0 and row["cycles"] == 0
    tight = [("u_core", 40, 60, 395, 340)]
    res = R.analyse(make(tmp_path, strip_nets(1900), tight), margin_um=20, fail_excess=50, fail_total=100)
    assert res["cuts"][0]["plan_row"] is None and "NOT enough" in res["cuts"][0]["fix"]


def test_strip_under_capacity_is_silent(tmp_path):
    res = R.analyse(make(tmp_path, strip_nets(1000), CORE))
    assert res["verdict"] == "PASS" and res["cuts"] == []


def test_free_layer_over_the_core_takes_the_detour(tmp_path):
    # same load, but the core only blocks M1-M4: wires within the margin go over it on M5 / M7
    res = R.analyse(make(tmp_path, strip_nets(1900), CORE, obs_top="M4"), margin_um=100)
    assert res["verdict"] != "FAIL"
    blocked = R.analyse(make(tmp_path, strip_nets(1900), CORE), margin_um=100)
    assert blocked["overflow_v"] > 2 * max(res["overflow_v"], 1)


def test_segments_are_a_tree_over_the_bins(tmp_path):
    z = np.load(make(tmp_path, [("a", [(1, 1), (101, 1)]), ("b", [(1, 1), (101, 1), (51, 101)]),
                                ("c", [(1, 1), (201, 1), (101, 1), (301, 1), (1, 1)]), ("d", [(1, 1), (2, 2)])]))
    x1, y1, x2, y2, lab = R.segments(z, z["die"], 5.0, 80, 80)
    length = np.abs(x2 - x1) + np.abs(y2 - y1)
    assert [int(length[lab == k].sum()) for k in range(4)] == [20, 40, 60, 0]


def test_obstruction_halves_the_layer_above(tmp_path):
    z = np.load(make(tmp_path, [("a", [(1, 1), (9, 9)])], CORE, obs_top="M5"))
    dens = {n: v[2] for n, v in R.LAYERS.items()}
    h, v, caps = R.supply(z, z["die"], 5.0, 80, 80, "M7", dens)
    inside = (20, 20)
    assert caps["M4"][inside] == 0 and caps["M5"][inside] == 0
    assert caps["M6"][inside] == pytest.approx(0.5 * dens["M6"] * 5)
    assert caps["M7"][inside] == pytest.approx(dens["M7"] * 5)
    assert v[inside] == pytest.approx(dens["M7"] * 5)
