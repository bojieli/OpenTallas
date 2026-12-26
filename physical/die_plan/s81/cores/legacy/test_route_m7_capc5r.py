"""S81-CAPC5R 12-25: recipe route_m7 (signal routing up to M7) is only for ot_s81sl_capc5r and off by default.
    python3 -m pytest -q -p no:cacheprovider --noconftest physical/die_plan/s81/cores/legacy/test_route_m7_capc5r.py"""
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_core_kit_legacy as G  # noqa: E402

HC = dict(module="ot_s81sl_capc5r", pins_file="p.json", outline_um=[336.96, 414.72], orient="R0", origin_um=[34.56, 69.12],
          track_offset_um=[0.108, 0.012], obs_max="M7", inst="u_c.u_cap")


def _plan(*insts):
    return {"partition_types": {f"t{i}": {"hard_cores": [c]} for i, c in enumerate(insts)}}


def _old(rec, m6_off, rf1_m9):
    # the expression this change replaced
    return "M9" if rf1_m9 else "M5" if m6_off is None and not bool(rec.get("route_m6")) else "M6"


@pytest.mark.parametrize("module", ["ot_s81sl_capc5r", "ot_s81sl_xrt3", "dsdv_gunit_l1"])
@pytest.mark.parametrize("rec", [{}, {"route_m7": False}, {"route_m6": True}, {"route_m6": False}])
@pytest.mark.parametrize("m6_off", [None, 0.0, 0.004])
@pytest.mark.parametrize("rf1", [False, True])
def test_default_ceiling_unchanged(module, rec, m6_off, rf1):
    assert G.signal_ceiling(rec, dict(HC, module=module), m6_off, rf1_m9=rf1) == _old(rec, m6_off, rf1)


def test_capc5r_m7():
    assert G.signal_ceiling({"route_m7": True}, HC, None) == "M7"


@pytest.mark.parametrize("rec,hc,kw,why", [
    ({"route_m7": True}, dict(HC, module="ot_s81sl_xrt3"), {}, "only for"),
    ({"route_m7": True}, dict(HC, obs_max="M6"), {}, "plan grants"),
    ({"route_m7": True}, dict(HC, obs_max=None), {}, "plan grants"),
    ({"route_m7": True, "route_m6": True}, HC, {}, "excludes"),
    ({"route_m7": True}, HC, {"rf1_m9": True}, "excludes"),
    ({"route_m7": True}, HC, {"native_roots": {"ck": 1}}, "excludes"),
    ({"route_m7": 1}, HC, {}, "true or false"),
    ({"route_m7": "false"}, HC, {}, "true or false"),
])
def test_refusals(rec, hc, kw, why):
    with pytest.raises(SystemExit, match=why):
        G.signal_ceiling(rec, hc, None, **kw)


def test_m7_tracks_on_die_lattice():
    off = G.route_m7_phase(HC, _plan(HC))
    # a core-frame track plus the core's origin and offset must be a die M7 track
    assert (round((off + 34.56 + 0.108) * 1000) - 32) % 64 == 0
    t = G.kit_tracks(None, off, m7_signal=True)
    assert f"make_tracks M7 -x_offset {off:.3f} -x_pitch 0.064" in t and "recipe route_m7" in t
    strip = lambda s: [ln for ln in s.splitlines() if not ln.startswith("make_tracks M7")]
    assert strip(t) == strip(G.TRACKS)


def test_every_placement_needs_the_grant():
    with pytest.raises(SystemExit, match="1 placements lack"):
        G.route_m7_phase(HC, _plan(HC, dict(HC, obs_max="M6", inst="u_c.other")))


def test_placements_must_agree_on_the_lattice():
    with pytest.raises(SystemExit, match="lattice at"):
        G.route_m7_phase(HC, _plan(HC, dict(HC, origin_um=[34.58, 69.12])))


def test_native_m7_text_unchanged():
    assert "exact native M7 clock terminal phase; no routing-ceiling change" in G.kit_tracks(None, 0.02)


def test_generator_uses_the_ceiling():
    s = Path(G.__file__).read_text()
    assert s.count('f"export MAX_ROUTING_LAYER = {max_layer}"') == 1 and s.count("max_layer = signal_ceiling(rec, hc, m6_off,") == 1
