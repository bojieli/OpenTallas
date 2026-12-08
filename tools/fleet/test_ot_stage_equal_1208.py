"""OWNER 12-08: stage 2/3 jobs get the same CPU priority as builds"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_fairshare as F
import ot_stage_shares as S


def test_only_the_old_stage_weight_is_raised():
    calls = []

    def run(*a, **kw):
        calls.append(a)
        if a[1] == "ps":
            return 0, "i1 i2 i3 i4", ""
        if a[1] == "inspect":
            return 0, "128 /stage2\n2 /pdlint-x\n0 /build\n17600 /die\n", ""
        return 0, "", ""
    assert F.raise_stage_shares(run) == ["stage2"]


def test_the_stage_tool_never_lowers():
    rows = [("a", "so_1_tt_x", 17600, []), ("b", "so_2_ff_x", 0, []), ("c", "so_3_tt_x", 128, [])]
    assert [o[1] for o in S.plan(rows, {})] == ["c"] and S.LOW == 1024
