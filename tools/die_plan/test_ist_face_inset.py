"""P3-OVERFLOW: OT_IST_FACE_INSET_UM moves a wide station row off the outline edge; unset leaves the output unchanged."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import kit_istations as K

ARGS = ("u_ist_x_0", 1167, 920.859, 1278.72, "x", "N", [1442.88, 1278.72])


def ys(lines):
    return {float(ln.split()[-2]) for ln in lines if ln.startswith("is_place")}


def test_default_unchanged(monkeypatch):
    monkeypatch.delenv("OT_IST_FACE_INSET_UM", raising=False)
    assert ys(K.ordered_station_row(*ARGS)) == {1278.72}


def test_inset_moves_only_rows_near_the_face(monkeypatch):
    monkeypatch.setenv("OT_IST_FACE_INSET_UM", "49")
    assert ys(K.ordered_station_row(*ARGS)) == {1229.72}
    assert ys(K.ordered_station_row("u", 1167, 920.0, 974.277, "x", "N", [1442.88, 1278.72])) == {974.277}
    assert ys(K.ordered_station_row("u", 1167, 920.0, 0.0, "x", "S", [1442.88, 1278.72])) == {49.0}
