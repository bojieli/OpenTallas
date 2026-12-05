"""PIN-NORM: seam pins snap onto the facing core pin on the die track grid, keep the edge distance, default off."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pin_norm as PN  # noqa: E402
import schema as S  # noqa: E402

LAYERS = {L["name"]: L for L in S.ASAP7_LAYERS}


def on_track(layer, c):
    L = LAYERS[layer]
    k = (c - L["offset_um"]) / L["pitch_um"]
    return abs(k - round(k)) < 1e-6


def test_normalise_face_snaps_to_grid_and_target():
    pins = [dict(key=i, layer=("M4", "M6")[i % 2], now=50.0 + i, target=20.012 + 0.192 * i) for i in range(8)]
    got = PN.normalise_face(pins, 100.0, LAYERS, 0.5)
    for q in pins:
        c = got[q["key"]]
        assert on_track(q["layer"], c)
        assert abs(c - q["target"]) <= LAYERS[q["layer"]]["pitch_um"] + 1e-6 or S.pg_blocked_any(LAYERS[q["layer"]], q["layer"], q["target"])
    for ln in ("M4", "M6"):
        cs = [got[q["key"]] for q in pins if q["layer"] == ln]
        assert len(cs) == len(set(cs))


def test_edge_distance_and_collisions():
    pins = [dict(key=i, layer="M4", now=0.1, target=0.024) for i in range(5)]
    pins += [dict(key=9, layer="M4", now=99.99, target=None)]
    got = PN.normalise_face(pins, 100.0, LAYERS, 2.0)
    assert all(2.0 - 1e-9 <= c <= 98.0 + 1e-9 for c in got.values())
    assert len(set(got.values())) == 6


def test_full_face_refused():
    pins = [dict(key=i, layer="M4", now=1.0, target=None) for i in range(10)]
    with pytest.raises(ValueError):
        PN.normalise_face(pins, 1.2, LAYERS, 0.5)


def test_explicit_pins_checked():
    port = dict(id="p", width=2, kind="clock", layers=["M4"], window_um=[10.0, 12.0], pin_um=[10.008, 10.21])
    with pytest.raises(ValueError, match="off the M4 tracks"):
        S.pin_positions(port, LAYERS)
    port["pin_um"] = [10.008, 10.008]
    with pytest.raises(ValueError, match="shares a M4 track"):
        S.pin_positions(port, LAYERS)


LEF = """MACRO core
  CLASS BLOCK ;
  SIZE 20 BY 40 ;
  PIN a[0]
    PORT
      LAYER M4 ;
        RECT 19.916 30.000 20 30.024 ;
    END
  END a[0]
  PIN a[1]
    PORT
      LAYER M4 ;
        RECT 19.916 30.192 20 30.216 ;
    END
  END a[1]
END core
"""


def plan(tmp_path, pin_um=None):
    (tmp_path / "core.lef").write_text(LEF)
    bus = dict(name="a", dir="in", width=2, kind="clock", face="E", layers=["M4"], window_um=[5.0, 15.0], order="lsb_low")
    if pin_um:
        bus["pin_um"] = pin_um
    return {"schema": "x", "die": {"name": "t", "outline_um": [43.2, 43.2], "reach_um": 405.0, "grid_um": 8.64, "period_ps": 833}, "partition_types": {"T": {
        "outline_um": [43.2, 43.2], "buses": [bus], "hard_cores": [{"inst": "u", "module": "core", "lef": "core.lef",
                                                                    "origin_um": [4.32, 0.0], "orient": "R0"}]}},
        "partitions": [{"name": "w0", "type": "T", "origin_um": [0, 0]}], "lanes": [],
        "ports": [{"id": "p_a", "kind": "clock", "width": 2, "src": {"part": "@die", "bus": "a"},
                   "dst": {"part": "w0", "bus": "a"}}]}


def test_type_follows_the_core_pins_and_default_is_unchanged(tmp_path):
    tracks = PN.MGS.tracks_for("".join(f"make_tracks {L['name']} -x_offset {L['offset_um']} -x_pitch {L['pitch_um']} "
                                       f"-y_offset {L['offset_um']} -y_pitch {L['pitch_um']}\n" for L in S.ASAP7_LAYERS if L["name"] != "M2"))
    raw = plan(tmp_path)
    base = S.Plan(plan(tmp_path), None).port_pins("p_a")
    new, rep = PN.normalise_type(raw, "T", tmp_path, 0.5, tracks)
    assert "pin_um" not in raw["partition_types"]["T"]["buses"][0]          # input untouched
    got = S.Plan(new, None).port_pins("p_a")
    assert got != base
    assert S.Plan(plan(tmp_path), None).port_pins("p_a") == base           # no pin_um: unchanged
    f = rep["faces"]["E"]
    assert f["seam_pins"] == 2 and f["jog_um_after"]["max"] <= 0.048 and f["jog_um_before"]["max"] > 10
    assert all(on_track(ln, c) for _b, ln, c in got)


def test_density_preserving_assignment():
    pins = [dict(key=i, layer=layer, now=slot, target=target)
            for i, (layer, slot, target) in enumerate([
                ("M4", 1, 7), ("M4", 3, 6), ("M4", 7, 5), ("M6", 2, None)])]
    got = PN.assign_existing_tracks(pins, 10, 0.5)
    assert got == {0: 7, 1: 3, 2: 1, 3: 2}


def test_scalar_window_has_local_spare_tracks():
    lo, hi = PN.allocated_window([10.008], ["M4", "M6"], LAYERS, 20, 0.6)
    assert lo < 10.008 < hi and hi - lo < 0.5
    assert S.usable_tracks(LAYERS["M4"], "M4", lo, hi) >= 2
