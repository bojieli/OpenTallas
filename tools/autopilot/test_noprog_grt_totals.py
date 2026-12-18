"""Only actual router messages can supply congestion or dropped-NDR evidence."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw


def sample(n, h, v):
    code = 9130 if n else 9132
    return f"[INFO GRT-{code}] OT congestion iteration {n}/10: 2D overflow {h+v} (H {h} V {v}) max 13 on 121128 edges.\n"


def test_t2_failed_hook_help_is_not_a_warning():
    text = 'OT_CONG_MACROS hook failed:\ncongestion" 3-15 rounds, GRT-0273 "Disabled NDR"; DRT at pass 27\n'
    text += sample(4, 233275, 1072) + sample(5, 199312, 617)
    rounds = nw.grt_overflow_samples(text, [(5, 18811)])
    assert rounds == [(4, 234347), (5, 199929)]
    assert nw.grt_falling(rounds)
    assert nw.judge_grt_rounds(rounds, text) is None
    assert nw.grt_early([(5, 2500)], text)
    warning = text + "[WARNING GRT-0273] Disabled NDR for net: clk\n"
    assert nw.judge_grt_rounds(rounds, warning)[0] == "DESIGN-FAIL"
    assert not nw.grt_early([(5, 2500)], warning)


def test_grt_attempt_boundary_and_legacy_fallback():
    old = [(5, 300), (10, 210)]
    assert nw.grt_overflow_samples("old build", old) == old
    text = sample(10, 10000, 25) + sample(0, 8, 3) + sample(1, 4, 2)
    assert nw.grt_overflow_samples(text, old) == [(0, 11), (1, 6)]
    assert nw.grt_overflow_samples(sample(1, 4, 2).replace("H 4", "H 9"), old) == old
    assert nw.grt_overflow_samples(text + sample(1, 0, 0), old) == [(1, 0)]

