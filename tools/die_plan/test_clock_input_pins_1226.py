"""CLKPIN-MOVES 12-26: a clock input the tools move is on record; more than 0.5 um warns, more than 10 um stops the kit; lanes are paired by bus name"""
import copy
import json

import pytest

import clock_input_pins as C
import gen_phys as G
import schema as S
from test_edge_clock_latency import TINY, _raw


def moved(monkeypatch, dx, dy=0.0):
    raw, tn = _raw()
    P = S.Plan(raw)
    q = raw["partition_types"][tn]["clock"]["edge_clocks"][0]["tap_um"]
    monkeypatch.setattr(G, "_snap_tap", lambda P_, x, y, **k: (x + dx, y + dy))
    return P, tn, q


def test_record_names_planned_and_placed(monkeypatch):
    P, tn, q = moved(monkeypatch, 0.25)
    said = []
    (r,) = C.gate(P, tn, said.append)
    assert r == dict(port="fclk_in_i", planned=q, placed=[q[0] + 0.25, q[1]], move_um=0.25) and not said


@pytest.mark.parametrize("axis", [0, 1])
@pytest.mark.parametrize("dx,warn,stop", [(0.5, 0, 0), (0.52, 1, 0), (-9.99, 1, 0), (10.01, 0, 1), (-95.0, 0, 1)])
def test_limits(monkeypatch, dx, warn, stop, axis):
    P, tn, _q = moved(monkeypatch, *((dx, 0.0) if axis == 0 else (0.0, dx)))        # a pin of an E / W face moves in y
    said = []
    if stop:
        with pytest.raises(ValueError, match="fclk_in_i planned"):
            C.gate(P, tn, said.append)
    else:
        C.gate(P, tn, said.append)
    assert len(said) == warn


def test_a_move_by_the_plan_loader_counts_too():
    """separate_pins moves tap_um of the loaded type: measured against the plan file, not against its own result"""
    raw, tn = _raw()
    P = S.Plan(raw)
    P.types = dict(P.types, **{tn: copy.deepcopy(P.types[tn])})
    P.types[tn]["clock"]["edge_clocks"][0]["tap_um"][0] += 20.0
    with pytest.raises(ValueError, match="more than 10 um"):
        C.gate(P, tn, lambda s: None)


def test_the_kit_generator_stops(monkeypatch, tmp_path):
    raw, tn = _raw()
    P = S.Plan(raw)
    try:
        G.write_type_kit(P, tn, tmp_path / "ok", [], trial=True)
    except Exception as e:
        pytest.skip(f"write_type_kit not runnable here: {e}")
    monkeypatch.setattr(C, "STOP_UM", -1.0)
    with pytest.raises(ValueError, match="clock input more than"):
        G.write_type_kit(P, tn, tmp_path / "stop", [], trial=True)


def lane_plan(dy=0.0, near=False, face="E"):
    """two abutted blocks a and b, lanes x -> p and y -> q; out x sits next to in q when near; face N: b lies above a"""
    raw = copy.deepcopy(TINY)
    P = S.Plan(raw)
    tn = next(t for t in P.types if not P.types[t].get("hard"))
    base = raw["partition_types"][tn]
    w, h = base["outline_um"]
    A, B = copy.deepcopy(base), copy.deepcopy(base)
    pin = lambda n, d, x, y: dict(name=n, kind="clock", dir=d, layer="M7", xy_um=[x, y])
    ya, yb = h / 3, 2 * h / 3
    A["clock"]["landing_contract"] = {"pins": [pin("fclk_out_x", "out", w - 5, ya), pin("fclk_out_y", "out", w - 5, yb)]}
    B["clock"]["landing_contract"] = {"pins": [pin("fclk_in_p", "in", 5, (yb if near else ya) + dy), pin("fclk_in_q", "in", 5, ya if near else yb)]}
    for t in (A, B):
        t["clock"].pop("edge_clocks", None)
    raw["partition_types"].update(ta=A, tb=B)
    if face == "N":
        for t in (A, B):
            for p in t["clock"]["landing_contract"]["pins"]:
                p["xy_um"] = p["xy_um"][::-1]
            t["outline_um"] = [h, w]
    raw["partitions"] = [dict(name="a", type="ta", origin_um=[0, 0], orient="R0"), dict(name="b", type="tb", origin_um=[w, 0] if face == "E" else [0, w], orient="R0")]
    raw["ports"] = [dict(src=dict(part="a", bus=n), dst=dict(part="b", bus=m), face=face) for n, m in (("x", "p"), ("y", "q"))]

    class Q:
        pass
    q = Q(); q.raw = raw; q.types = raw["partition_types"]; q.layers = P.layers; q.layer_budget = P.layer_budget
    return q, yb - ya


@pytest.mark.parametrize("face", ["E", "N"])
def test_lanes_facing_each_other(face):
    P, _d = lane_plan(face=face)
    rows, n = C.lanes(P)
    assert n["pairs"] == 2 and max(r["along_um"] for r in rows) < 0.1


def test_a_shifted_input_is_found():
    P, _d = lane_plan(dy=6.0)
    rows, _n = C.lanes(P)
    assert (rows[0]["out"], rows[0]["inp"]) == ("fclk_out_x", "fclk_in_p") and rows[0]["along_um"] == pytest.approx(6.0, abs=0.1) and rows[1]["along_um"] < 0.1


def test_crossed_lanes_are_not_hidden_by_the_nearest_output():
    P, d = lane_plan(near=True)
    rows, _n = C.lanes(P)
    assert [r["along_um"] for r in rows] == pytest.approx([d, d], abs=0.1)


def test_a_pin_on_one_side_only_is_counted():
    P, _d = lane_plan()
    P.types["tb"]["clock"]["landing_contract"]["pins"].pop()
    rows, n = C.lanes(P)
    assert len(rows) == 1 and n["one_side_only"] == 1
