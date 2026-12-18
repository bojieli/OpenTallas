"""GRT-TOOLING (g): M9 cap G0 check and the plan-driven stack13 switch.  python3 -m pytest -q tools/die_plan/test_kit_m9_cap_check.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_m9_cap_check as C
import stack13 as S
def kit(tmp, body):
    (tmp / "config.mk").write_text(body); return tmp
def test_m7_kit_fails_with_hint(tmp_path):
    f = C.kit_findings(kit(tmp_path, "export MAX_ROUTING_LAYER = M7\n"))
    assert len(f) == 1 and "below M9" in f[0] and "m9apply.py" in f[0] and "vertical" in f[0]
def test_m8_cons_signal_max_fails_even_if_max_layer_m9(tmp_path):
    f = C.kit_findings(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M7\n"))
    assert len(f) == 1 and "OT_CONS_SIGNAL_MAX" in f[0]
def test_m9_and_above_pass(tmp_path):
    assert C.kit_findings(kit(tmp_path, "export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M9\n")) == []
    assert C.kit_findings(kit(tmp_path, "export MAX_ROUTING_LAYER = M11\n")) == []
def test_missing_key_or_file(tmp_path):
    assert C.kit_findings(kit(tmp_path, "export X = 1\n"))
    assert C.kit_findings(tmp_path / "nope")
def test_stack13_wanted_by_default():
    assert S.wanted({"stack_layers": 13}, {}) is True
    assert S.wanted({"partition_signal_max": "M7"}, {}) is True        # LAYER-DEFAULT 12-17: the default stack is M1-M9 whatever the plan declares
    assert S.wanted({"stack_layers": 13}, {"OT_GEN_STACK13": "0", "OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "fixture"}) is False
    assert S.wanted({}, {"OT_GEN_STACK13": "1"}) is True
