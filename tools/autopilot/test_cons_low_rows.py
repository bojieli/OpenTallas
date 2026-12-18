"""cons_low_rows: classification of the OT_CONS_KIT=1 rows of a kit_wave.json under the default-stack rule (stack13.resolve), checked against the real rule."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import cons_low_rows as C   # noqa: E402
import stack13 as S         # noqa: E402

LOW = {"OT_ALLOW_LOW_STACK": "1", "OT_ALLOW_LOW_STACK_REASON": "owner accepted: fixture"}
CASES = [
    ({"OT_CONS_KIT": "1"}, ("M6", "REFUSE-CERTAIN")),
    ({"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M7"}, ("M7", "REFUSE-CERTAIN")),
    ({"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9"}, ("M9", "M9")),
    ({"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M8", **LOW}, ("M8", "OVERRIDE")),
    ({"OT_CONS_KIT": "1", "OT_ALLOW_LOW_STACK": "1"}, ("M6", "BAD-OVERRIDE")),
    ({"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9", "OT_GEN_STACK13": "0"}, ("M9", "REFUSE-CERTAIN")),
    ({"OT_CONS_KIT": "0"}, None),
    ({"OT_GEN_M8_GRANT": "1"}, None),
]


@pytest.mark.parametrize("env,want", CASES)
def test_classification(env, want):
    assert C.classify(env) == want


@pytest.mark.parametrize("env,want", [c for c in CASES if c[1]])
def test_classification_agrees_with_the_generator_rule(env, want):
    """REFUSE-CERTAIN / BAD-OVERRIDE rows are exactly the ones stack13.resolve refuses (cap judged as requested, plan_known False); the others pass"""
    try:
        S.resolve({}, env, plan_known=False)
        refused = False
    except S.StackCeilingRefused:
        refused = True
    assert refused == (want[1] in ("REFUSE-CERTAIN", "BAD-OVERRIDE"))


def test_report_reads_live_and_archived_containers(tmp_path):
    cfg = {"dies": {"qc": {"die_gen_env": {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9"},
                           "item_env": {"a": {"OT_CONS_KIT": "1"}, "b": {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9"}, "c": {"X": "1"}},
                           "item_env_prev_kw43x": {"a": {"OT_CONS_KIT": "1"}}},
                   "s81": {"item_env": {"leaf": {"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": "M9"}}}, "none": "x"}}
    r = C.report(cfg)
    assert [(x["die"], x["item"], x["live"], x["klass"]) for x in r] == [
        ("qc", "*", True, "M9"), ("qc", "a", True, "REFUSE-CERTAIN"), ("qc", "b", True, "M9"), ("qc", "a", False, "REFUSE-CERTAIN"), ("s81", "leaf", True, "M9")]
    p = tmp_path / "kw.json"
    p.write_text(json.dumps(cfg))
    assert C.main([str(p)]) == 0
