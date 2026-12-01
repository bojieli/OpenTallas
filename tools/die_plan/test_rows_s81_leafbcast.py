"""rows_s81_leafbcast: leaf / kv_leaf types only, guarded ops, idempotent."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_ops  # noqa: E402
import rows_s81_leafbcast as R  # noqa: E402

PLAN = {"partition_types": {
    "ot_s81sl_leaf__t1": {"verilog_defines": ["OT_S81SL_VP_CFX"]},
    "ot_s81sl_kv_leaf__t2": {},
    "col_h9_r0": {},
}}


def test_ops_apply_and_are_idempotent():
    import copy
    ops, types = R.ops_for(PLAN)
    assert types == ["ot_s81sl_kv_leaf__t2", "ot_s81sl_leaf__t1"] and len(ops) == 4
    P = copy.deepcopy(PLAN)
    n = apply_ops.apply(P, ops)
    assert n[0] == 4 and not n[3]
    t = P["partition_types"]["ot_s81sl_leaf__t1"]
    assert t["reset_relay_full"] is True and t["verilog_defines"] == ["OT_S81SL_VP_CFX", "OT_S81SL_VP_XSWPRE"]
    assert P["partition_types"]["col_h9_r0"] == {}
    assert R.ops_for(P) == ([], [])


def test_stale_define_list_is_refused():
    ops, _ = R.ops_for(PLAN, only="xswpre")
    P = {"partition_types": {"ot_s81sl_leaf__t1": {"verilog_defines": ["OTHER"]}, "ot_s81sl_kv_leaf__t2": {}}}
    assert apply_ops.apply(P, ops)[3]


def test_skip_and_only():
    ops, types = R.ops_for(PLAN, only="relay", skip={"ot_s81sl_kv_leaf__t2"})
    assert types == ["ot_s81sl_leaf__t1"] and [o["path"].rsplit("/", 1)[1] for o in ops] == ["reset_relay_full"]
