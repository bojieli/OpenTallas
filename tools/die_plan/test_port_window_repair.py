"""Tests for the PIN-GAP window-gap refusal in port_window_repair (pure functions: no plan, no rt needed).
Run: python3 -I tools/die_plan/test_port_window_repair.py"""
import copy, importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("port_window_repair", os.path.join(HERE, "port_window_repair.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def typ(w_a, w_b, layers_b=("M7",), face_b="N"):
    return {"buses": [{"name": "a", "face": "N", "layers": ["M7"], "window_um": list(w_a)},
                      {"name": "b", "face": face_b, "layers": list(layers_b), "window_um": list(w_b)}]}


def refuse(old, new):
    raw = {"partition_types": {"T": new}}
    return m.pin_gap_refuse(raw, {"T": old})


def test_narrowing_below_72nm_is_refused():
    r = refuse(typ((0, 1.0), (1.2, 2.0)), typ((0, 1.0), (1.05, 2.0)))   # 200 nm -> 50 nm
    assert r and "50.0 nm" in r, r


def test_gap_of_80nm_is_allowed():
    assert refuse(typ((0, 1.0), (1.2, 2.0)), typ((0, 1.0), (1.08, 2.0))) is None


def test_other_layer_or_face_is_not_checked():
    assert refuse(typ((0, 1.0), (1.2, 2.0)), typ((0, 1.0), (1.05, 2.0), layers_b=("M3",))) is None
    assert refuse(typ((0, 1.0), (1.2, 2.0)), typ((0, 1.0), (1.05, 2.0), face_b="S")) is None


def test_gap_already_below_72nm_and_not_narrowed_is_not_blamed():
    old = typ((0, 1.0), (1.05, 2.0))
    assert refuse(old, copy.deepcopy(old)) is None


if __name__ == "__main__":
    fails = 0
    for k, f in sorted(globals().items()):
        if k.startswith("test_"):
            try:
                f(); print("ok  ", k)
            except AssertionError as e:
                fails += 1; print("FAIL", k, e)
    sys.exit(1 if fails else 0)
