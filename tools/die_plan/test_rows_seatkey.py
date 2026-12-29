"""rows_kv_rlyi_selrep_seats.py and rows_restore_relay_keys.py (C-RELAY-SEAT-KEYMISS)"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows_kv_rlyi_selrep_seats as RLYI  # noqa: E402
import rows_restore_relay_keys as REST  # noqa: E402


def _kv(defines):
    rs = {"u_x_r0.s_r": [10.0, 5.0]}
    rs.update({f"u_x_r0.b[{i}]": [float(i), 2.0] for i in range(64)})
    rs["u_y.s_r"] = [1.0, 1.0]
    return {"partition_types": {"t": {"verilog_defines": defines, "relay_sites": rs}}}


def test_rlyi_per_copy_seats():
    p = _kv([RLYI.DEFINE])
    assert RLYI.apply(p) == {"t": {"u_x_r0": [2, 3, 4, 5, 6, 7, 8]}}
    rs = p["partition_types"]["t"]["relay_sites"]
    assert "u_x_r0.s_r" not in rs and rs["u_y.s_r"] == [1.0, 1.0]
    assert rs["u_x_r0.g_s_rc[0].u_cp.q"] == [15.5, 2.0] and rs["u_x_r0.g_s_rc[1].u_cp.q"] == [47.5, 2.0]
    assert rs["u_x_r0.g_s_rc[8].u_cp.q"] == [10.0, 5.0]


def test_rlyi_without_define_is_untouched():
    p = _kv([])
    assert RLYI.apply(p) == {} and "u_x_r0.s_r" in p["partition_types"]["t"]["relay_sites"]


def test_restore_adds_only_missing_matching_keys():
    src = {"partition_types": {"a_st_a_v1": {"relay_sites": {"u.m[0]": [1, 1], "u.m[1]": [2, 2], "u.q": [3, 3]}}}}
    cur = {"partition_types": {"a_st_a_v1": {"outline_um": [10, 10], "relay_sites": {"u.m[1]": [9, 9]}}}}
    assert REST.apply(cur, src, "_st_a_", r"u\.m\[\d+\]") == {"a_st_a_v1": ["u.m[0]"]}
    assert cur["partition_types"]["a_st_a_v1"]["relay_sites"] == {"u.m[1]": [9, 9], "u.m[0]": [1, 1]}


def test_restore_refuses_seat_outside_outline():
    src = {"partition_types": {"t": {"relay_sites": {"k": [20, 1]}}}}
    cur = {"partition_types": {"t": {"outline_um": [10, 10], "relay_sites": {}}}}
    with pytest.raises(SystemExit):
        REST.apply(cur, src, "t", "k")
