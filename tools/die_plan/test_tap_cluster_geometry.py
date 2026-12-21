"""Synthetic explicit-tap controls for the parent geometry study."""

import copy

import pytest

np = pytest.importorskip("numpy")
pytest.importorskip("scipy")

import tap_cluster_geometry as geo  # noqa: E402


def design():
    core = [
        dict(kind="core", name=f"clk_c{i}", xy=[300 + 12 * i, 120]) for i in range(32)
    ]
    taps = [dict(name="clk", xy=[20, 20]), dict(name="clk_t1", xy=[40, 20])]
    return dict(
        outline_um=[1512, 2980.8],
        clock=dict(
            tap_mode="explicit",
            core_taps="early",
            taps=taps + core,
            keepouts_um=[[55, 10, 65, 50]],
        ),
    )


def view(typ, trial, clear=4320, src=40000):
    return geo.check_view(
        typ,
        ["clk", "clk_t1"],
        np.array([[20000, 20000], [src, 20000]]),
        np.array([[20000, 20000], trial]),
        clear,
    )


def test_explicit_alternate_is_required_and_frozen_reset_uses_original_sites():
    typ = design()
    original = copy.deepcopy(typ)
    with pytest.raises(ValueError, match="halo"):
        view(typ, [50000, 20000], 8640)
    assert view(typ, [50000, 20000]) == [("clk", 20.0, 20.0), ("clk_t1", 40.0, 20.0)]
    assert typ == original


@pytest.mark.parametrize(
    "position", [(51000, 20000), (22000, 20000), (302000, 120000), (123, 15000)]
)
def test_occupied(position):
    with pytest.raises(ValueError, match="halo"):
        view(design(), position)


def test_bad_inputs():
    with pytest.raises(ValueError, match="source tap"):
        view(design(), [50000, 20000], src=40500)
    with pytest.raises(ValueError, match="clearance"):
        view(design(), [50000, 20000], 2000)
    with pytest.raises(ValueError, match="reset freeze"):
        view(
            dict(design(), reset=dict(consumer_sites_um=[["clk", 0, 0]])),
            [50000, 20000],
        )


def test_matching_rejects_reach_and_shared_site():
    g = np.array([0, 0, 1])
    t = np.array([[0, 0], [10, 10]])
    ids = np.array([0, 1])
    p = np.array([[0, 0], [200000, 200000], [600000, 600000]])
    assert geo.match(p, g, t, ids, np.array([[400000, 400000]])) is None
    assert (
        geo.match(p, g, t, ids, np.array([[200000, 200001], [400000, 400000]])) is None
    )
    sites = np.array([[400000, 400000], [200000, 200000]])
    assert np.array_equal(geo.match(p, g, t, ids, sites), sites[::-1])


def test_hash_control_and_no_clobber(tmp_path):
    (tmp_path / "snapshot.json").write_text("{}")
    child = tmp_path / "child"
    child.write_text("{}")
    out = tmp_path / "out"
    with pytest.raises(ValueError, match="unexpected snapshot"):
        geo.run(tmp_path, child, out, "", "", 8640)
    with pytest.raises(ValueError, match="unexpected parent"):
        geo.run(tmp_path, child, out, geo.study.digest(child), "", 8640)
    assert not out.exists()
    out.mkdir()
    with pytest.raises(ValueError, match="output already"):
        geo.run(tmp_path, child, out, "", "", 8640)


def test_early_core_pin_cross_check(tmp_path):
    typ = design()
    rows = []
    for i in range(32):
        x = 300000 + i * 12000
        x = x // 64 * 64 + 32
        rows.append(f"clk_c{i}\tSIGNAL\tM7\t{x - 16}\t119584\t{x + 16}\t120352\n")
    path = tmp_path / "pins.tsv"
    path.write_text("".join(rows))
    assert geo.snapped_cores(typ, tmp_path).shape == (32, 2)
    path.write_text("".join(rows[:-1]))
    with pytest.raises(ValueError, match="missing early"):
        geo.snapped_cores(typ, tmp_path)
    path.write_text("".join(rows + [rows[0]]))
    with pytest.raises(ValueError, match="invalid early"):
        geo.snapped_cores(typ, tmp_path)
    path.write_text("".join(rows).replace("119584", "119456"))
    with pytest.raises(ValueError, match="center mismatch"):
        geo.snapped_cores(typ, tmp_path)
