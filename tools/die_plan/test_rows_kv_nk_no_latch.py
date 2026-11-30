"""rows_kv_nk_no_latch.py (C-KV-LOCKUP-HALF-CYCLE)"""
import pytest

import rows_kv_nk_no_latch as R


def plan(**extra):
    cfg = {"modules": {"kv3_head_eighth_e0": ["u_kt__gf_in"]}, "types": ["kv3_hg", "kv3_hgi_v4"]}
    cfg.update(extra)
    return {"clock": {"core_input_lockup": cfg}}


def test_lists_only_asked_types_and_keeps_old():
    p = R.apply(plan(no_latch=["kv3_hg"]), ["kv3_hgi_v4"])
    assert p["clock"]["core_input_lockup"]["no_latch"] == ["kv3_hg", "kv3_hgi_v4"]


def test_refuses_a_type_without_lockup():
    with pytest.raises(SystemExit):
        R.apply(plan(), ["kv3_pv_v2"])


def test_default_list_has_no_pv_and_no_signed_base():
    assert R.TYPES and not [t for t in R.TYPES if "_pv" in t or t in ("kv3_hg_v1", "kv3_hg_v1p3")]
