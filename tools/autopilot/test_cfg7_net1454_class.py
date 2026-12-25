"""CFG7-NET1454 12-16: the wave class of the new gen_lint check.  A GEN_LINT FAIL with no rule lands as UNCLASSIFIED and waits for
a lane to name it by hand; this one is a generator-version failure, so it is FLOW and relaunches after a re-GEN."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

LOG = ("ot-heavy: admitted on epyc7 as oth-ubuntu-1287551 after 2 s\n"
       "GEN_LINT FAIL issues 1 kit_vehicle=PASS pins_vs_plan=PASS cfg7_net1454_obs=FAIL\n"
       "  - GEN_LINT FAIL cfg7_net1454_obs: macros/ot_s81_cfg7_seq_bfp.lef: no M5 OBS over the cfg7 net1454 window "
       "(x 4.476, y 30.204 .. 30.876 um); the counted view 020d5e14 carries RECT 4.464 29.365 15.96 30.899.\n"
       "ot-run: RAN on epyc7 (unit oth-ubuntu-1287551-1797403291): exit 1\n")


def test_gen_lint_cfg7_net1454_obs_is_a_flow_class():
    cls, why = KW.classify("gen_lint", KW.error_lines(LOG) + "\n" + LOG[-3000:])
    assert cls == "FLOW"
    assert "net1454" in why and "re-GEN" in why


def test_the_same_line_at_another_stage_is_not_claimed_by_this_rule():
    """the rule is scoped to gen_lint: the same text in a route log must not be read as a generator-version failure"""
    _, why = KW.classify("route", KW.error_lines(LOG) + "\n" + LOG[-3000:])
    assert "GEN_LINT cfg7_net1454_obs" not in why
