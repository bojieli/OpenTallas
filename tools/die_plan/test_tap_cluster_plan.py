"""Unit controls for the offline planner, with synthetic nanometre coordinates."""

import json

import pytest

np = pytest.importorskip("numpy")
pytest.importorskip("scipy")

from tap_cluster_plan import ( # noqa: E402
    check_assignment,
    clearance,
    generate,
    nearest,
    digest,
    read_snapshot,
    FILES,
)
from tap_cluster_solver import redirect # noqa: E402
import tap_cluster_plan as api # noqa: E402


def fixture():
    t = np.array([[12832, 12832], [25632, 12832], [38432, 12832]])
    p = t[[0, 0, 1, 1, 2, 2]]
    old = nearest(p, t)
    hard = np.array([False, False, True, False, False, False])
    loads = np.ones((6, 2))
    return t, p, old, hard, loads, 0, t.copy(), old.copy()


def guards(t):
    pins = np.column_stack((t - [16, 384], t + [16, 384]))
    b = np.array([[180000, 180000, 190000, 190000]])
    return pins, b, b, b


def test_valid():
    counts, initial, trial = check_assignment(*fixture())
    assert counts.tolist() == [2, 2, 2]
    assert np.array_equal(trial, initial)
    t, _, _, _, _, _, q, _ = fixture()
    q[2, 1] += 128
    assert clearance(t, q, *guards(t)).min() > 72


@pytest.mark.parametrize(
    "defect,reason",
    [
        ("root", "root"),
        ("owner", "macro"),
        ("site", "macro"),
        ("minus", "index"),
        ("too_far", "reach"),
        ("duplicate", "unused"),
        ("bad_load", "loads"),
        ("peak_tt", "capacitance"),
        ("peak_ff", "capacitance"),
    ],
)
def test_negative(defect, reason):
    t, p, old, hard, loads, root, q, a = fixture()
    if defect == "root":
        q[0, 0] += 64
    if defect == "owner":
        a[2] = 2
    if defect == "site":
        q[1, 1] += 64
    if defect == "minus":
        a[0] = -1
    if defect == "too_far":
        q[2, 1] += 400064
    if defect == "duplicate":
        a[4:] = 1
    if defect == "bad_load":
        loads[0, 0] = float("nan")
    if defect.startswith("peak_"):
        # Same counts and same total but a larger peak at only one corner.
        loads[[0, 3], int(defect.endswith("ff"))] = 2
        a[0], a[4] = 2, 0
        a[3], a[5] = 2, 1
    with pytest.raises(ValueError, match=reason):
        check_assignment(t, p, old, hard, loads, root, q, a)


def test_capacity_even_if_total_fits():
    t = np.array([[0, 0], [64, 64]])
    a = np.r_[np.zeros(801, dtype=int), 1]
    with pytest.raises(ValueError, match="capacity"):
        check_assignment(
            t, t[a], a, np.zeros(len(a), bool), np.ones((len(a), 2)), 0, t, a
        )


@pytest.mark.parametrize(
    "defect,reason",
    [
        ("pg", "clearance"),
        ("other", "clearance"),
        ("grid", "grid"),
        ("other_tap", "separation"),
        ("macro", "macro"),
        ("edge", "die edge"),
    ],
)
def test_geometry(defect, reason):
    t, _, _, _, _, _, q, _ = fixture()
    pins, others, pg, blocks = guards(t)
    q[2, 0] += 64
    if defect == "pg":
        pg = np.array([pins[2] + [167, 0, 167, 0]])  # 71nm gap
    if defect == "other":
        others = pins[[2]] + [64, 0, 64, 0]
    if defect == "grid":
        q[2, 0] += 1
    if defect == "other_tap":
        q[2] = q[0]
    if defect == "macro":
        blocks = pins[[2]]
    if defect == "edge":
        q[2, 0] = 32
    with pytest.raises(ValueError, match=reason):
        clearance(t, q, pins, others, pg, blocks)


def test_boundary_spill():
    q = np.array([[0, 0], [200000, 0]])
    a = np.r_[np.zeros(801, dtype=int), 1]
    p = q[a].copy()
    hard = np.zeros(len(a), bool)
    hard[0] = True
    p[1] = [130000, 0]
    assert redirect(p, q, a, hard)
    assert a[0] == 0 and a[1] == 1 and np.bincount(a).tolist() == [800, 2]


def test_snapshot_mismatch(tmp_path):
    for item in FILES:
        (tmp_path / item).write_text("example")
    m = dict(
        type="svc_lo_dsdv_svc_rs__t3",
        dbu_per_um=1000,
        die_nm=[0, 0, *api.DIE],
        odb_sha256="1" * 64,
        openroad_sha256="2" * 64,
        liberty_manifest_sha256="3" * 64,
        sha256={f: digest(tmp_path / f) for f in FILES},
    )
    (tmp_path / "snapshot.json").write_text(json.dumps(m))
    (tmp_path / "pg.tsv").write_text("stale")
    with pytest.raises(ValueError, match="snapshot files"):
        read_snapshot(tmp_path)


def test_explicit_assignment_and_fail_before_publication(tmp_path, monkeypatch):
    t, p, _, hard, loads, _, q, a = fixture()
    pins, peer, pg, boxes = guards(t)
    data = (
        {},
        np.array(["clk", "clk_t1", "clk_t2"]),
        t,
        p,
        hard,
        [(f"inst_{i}", "CK") for i in range(6)],
        ["DFF"] * 6,
        loads,
        boxes,
        pins,
        peer,
        pg,
    )
    monkeypatch.setattr(api, "read_snapshot", lambda _: data)
    q[2, 1] += 128
    out = tmp_path / "trial"
    with pytest.raises(ValueError, match="shape"):
        generate(None, out, lambda *_: (q, a[:-1]))
    assert not out.exists()
    result = generate(None, out, lambda *_: (q, a))
    assert result["moved"] == 1
    assert (
        (out / "assignments.tsv")
        .read_text()
        .splitlines()[-1]
        .endswith("clk_t2\tclk_t2")
    )
    with pytest.raises(ValueError, match="already exists"):
        generate(None, out, lambda *_: (q, a))
