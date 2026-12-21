"""Small controls for the planning-only selector utility."""
import pytest

import s81_selector_relay as tool


def test_reseat_follower():
    control = {"m": (4320, 540), "f": (6480, 1080), "same": (8640, 1080)}
    moves = {"m": (10800, 1620)}

    def simulate(patch):
        result = control.copy()
        if "m" in patch:
            result.update(moves)
            if "f" not in patch:
                result["f"] = control["m"]
        return result

    patch, followers = tool.stabilize(control, moves, simulate)
    assert followers == ["f"]
    assert set(patch) == {"m", "f"}
    assert patch["f"] == pytest.approx([6.49, 1.09])
    assert patch["m"] == [10.8, 1.62]
    assert simulate(patch) == control | moves


@pytest.mark.parametrize("why", ["control", "changed", "missing", "follower", "unknown"])
def test_rejects_unproven_seat(why):
    control = {"m": (4320, 540), "f": (6480, 1080)}
    moves = {"unknown" if why == "unknown" else "m": (10800, 1620)}

    def simulate(patch):
        if not patch:
            return {} if why == "control" else control
        if why == "missing":
            return moves
        if why == "changed":
            return control
        return moves | {"f": control["m"]}

    with pytest.raises(ValueError):
        tool.stabilize(control, moves, simulate)


def test_rectangles_include_non_grid_neighbors():
    tool.check_rectangles([(3240, 540), (4320, 270)], {"a": (4320, 540)})
    for fixed in [(3241, 540), (4320, 271)]:
        with pytest.raises(ValueError, match="overlapping"):
            tool.check_rectangles([fixed], {"a": (4320, 540)})
    with pytest.raises(ValueError, match="overlapping"):
        tool.check_rectangles([], {"a": (4320, 540), "b": (4320, 540)})
    with pytest.raises(ValueError, match="off-grid"):
        tool.check_rectangles([], {"a": (4320, 541)})


def test_tampered_evidence_refused_before_staging(tmp_path):
    target = tmp_path / tool.PLAN
    target.parent.mkdir()
    target.write_bytes(b"{}")
    with pytest.raises(ValueError, match="input changed"):
        tool.stage(tmp_path, tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_duplicate_relay_is_not_silently_collapsed(tmp_path):
    line = "u_bound.foo$_DFF_P_\trelay\t4.32\t6.48\n"
    with pytest.raises(ValueError, match="duplicate"):
        tool.occupancy(line * 2, {"foo"}, tmp_path / "seats.in")
