"""start_pass: ops round trip through row_gate.apply_ops; shared physical START origin in the stage emitter."""
import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[0] / "die_plan"), str(HERE.parents[0] / "s81_head")]

import pytest  # noqa: E402
import row_gate  # noqa: E402
import start_pass  # noqa: E402
import start_stage_emit as E  # noqa: E402


def test_replace_ops_round_trip():
    old = dict(a=dict(b=[1, dict(c=2)], d={}), e=[1], f=0)
    new = dict(a=dict(b=[1, dict(c=3)], d=dict(g=1)), e=[1, 2], f=0)
    got = copy.deepcopy(old)
    ops = start_pass.replace_ops(old, new)
    assert row_gate.apply_ops(got, ops) == (len(ops), []) and got == new


def test_shared_origin_rejects_conflicting_drivers():
    stage = dict(id="s0", region="r0", reset_relays=[])
    doc = dict(stages=[stage], die_outputs=[dict(net="pst_a", stage="s0", launch="fall"),
                                            dict(net="pst_a", logical_net="pst_b", stage="s0", launch="rise")])
    with pytest.raises(E.StageError, match="conflicting drivers"):
        E.manifest_sv(doc)
