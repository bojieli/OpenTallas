"""RESET-HOLD: the gate refuses a die whose guaranteed reset is shorter than its reset-less lanes need."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_gate_pre as G  # noqa: E402


def plan(hold, extra=None):
    src = {"bus": "rst_n", "part": "@die"}
    if hold is not None:
        src["hold"] = {"stable_cycles": hold}
    return {"die": {"name": "s81"}, "reset": dict({"release": "wavefront", "source": src}, **(extra or {}))}


def level(p):
    return [f.split()[0] for f in G.check_resethold("unused", raw=p)]


def test_reset_hold():
    assert level(plan(2047)) == ["PASS"]
    assert level(plan(None)) == ["FAIL"]                      # red control: no root counter
    assert level(plan(50)) == ["FAIL"]                        # red control: shorter than the floor
    assert level(plan(125)) == ["PASS"]                       # 125 + 3 = 128
    assert level(plan(2047, {"reset_min_cycles": 4000})) == ["FAIL"]   # the plan may raise the need
    assert level(plan(None, {"reset_min_cycles": 1})) == ["FAIL"]      # ... never lower the die floor
    assert level({"die": {"name": "kv"}, "reset": {"release": "wavefront"}}) == []
    assert level({"die": {"name": "s81_head"}, "reset": {"release": "wavefront"}}) == []   # exact name only


if __name__ == "__main__":
    test_reset_hold()
    print("OK")
