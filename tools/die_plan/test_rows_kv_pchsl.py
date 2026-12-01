"""tests of rows_kv_pchsl.py (KVT-PC-HSL 12-01)"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pchsl as R  # noqa: E402


def _tab(hc):
    x, y = hc["origin_um"]
    north = hc["north"]
    face = y + 268 if north else y
    return {p: {0: (x + dx, fy)} for p, dx, fy in (("pc__hes", 150, face), ("pc__her", 100, face), ("pc__land_es", 290, y + 30),
                                                     ("i_grp_c", 280, face), ("x__est__0_1", 290, y + 2), ("i_grp_f", 80, face))} | {"top": {0: (x, y + 268)}, "bot": {0: (x, y)}}


def _plan(module="qkd_kvs_grp_r2c"):
    cores = [dict(inst="kvpc0", origin_um=[190.0, 246.0], north=True), dict(inst="kvpc1", origin_um=[665.0, 246.0], north=False),
             dict(inst="kvpc2", origin_um=[665.0, 1006.0], north=True), dict(inst="kvpc3", origin_um=[190.0, 1006.0], north=True)]
    cores.append(dict(inst="kvpc3_f", origin_um=[64.0, 1006.0], north=True))
    st = dict(conn="bus:i_idpc_Q_N_y", bit_sites_um=[[[940.0, 140.0]] * 32, [[940.0, 240.0]] * 32])
    return {"partition_types": {"kv3_pc_x": dict(hard_cores=cores, outline_um=[1149.12, 1520.64], internal_stations=[st],
                                                  contents=[dict(inst="slg", module=module)]), "kv3_hg": {}}}


def test_regions_sit_outside_the_controller_face_and_keep_is_set():
    plan = _plan()
    done = R.apply(plan, Path("."), dict(keep=True, bcdc=True, only=None), tab_of=_tab)
    t = plan["partition_types"]["kv3_pc_x"]
    assert t["keep_duplicate_modules"] == ["ot_dp_dly"] and set(done) == {"kv3_pc_x"}
    box = {r["name"]: r["box_um"] for r in t["place_regions"]}
    assert box["pchsl_hsl0"][1] > 514 and box["pchsl_hsl1"][3] < 246 and box["pchsl_hsl2"][1] > 1274
    assert {"pchsl_bcdc2", "pchsl_bcdc3", "pchsl_yest"} <= set(box) and all(r["kind"] == "soft" for r in t["place_regions"])


def test_inst_re_takes_control_ranks_not_the_landing_capture_or_station():
    plan = _plan()
    R.apply(plan, Path("."), dict(keep=True, bcdc=True, only=None), tab_of=_tab)
    rx = re.compile(plan["partition_types"]["kv3_pc_x"]["place_regions"][1]["inst_re"])
    p = "u_bound.u_hsl1."
    for ok in ("u_slice.u_boot.u_boot.u_test.ok$_DFFE_", "u_slice.u_static.out_data[3]$_D", "ctrl_es[4]$_D", "sdo[31]$_D", "hbm_rn$_D"):
        assert rx.search(p + ok), ok
    for no in ("lpc_status[1]$_D", "u_slice.u_static.a[7]$_D", "u_slice.u_station.fdq[1]$_D", "sdi_q[0]$_D", "host_rn$_D"):
        assert not rx.search(p + no), no


def test_chain_head_group_gets_no_yest_region_and_reapply_is_refused():
    plan = _plan("qkd_kvs_grp_h_p")
    R.apply(plan, Path("."), dict(keep=True, bcdc=True, only=None), tab_of=_tab)
    assert "pchsl_yest" not in {r["name"] for r in plan["partition_types"]["kv3_pc_x"]["place_regions"]}
    with pytest.raises(SystemExit):
        R.apply(plan, Path("."), dict(keep=True, bcdc=True, only=None), tab_of=_tab)


def test_slice_cone_stays_between_members_far_relay_boxed_and_id_pad_moved():
    plan = _plan()
    done = R.apply(plan, Path("."), dict(keep=True, bcdc=True, only=None), tab_of=_tab)
    t = plan["partition_types"]["kv3_pc_x"]
    rows = {r["name"]: r for r in t["place_regions"]}
    assert all(rows[f"pchsl_hsl{i}"]["cone"] == "between" for i in range(4))
    rx = re.compile(rows["pchsl_d1pc3"]["inst_re"])
    assert rx.search("u_bound.u_d1_slg_o_pc3.q[104]$_D") and rx.search("u_bound.u_d1_slg_o_pc3.q[71]$_D")
    assert not rx.search("u_bound.u_d1_slg_o_pc3.q[70]$_D") and not rx.search("u_bound.u_d1_slg_o_pc3.q[105]$_D")
    s = t["internal_stations"][0]["bit_sites_um"]
    assert done["kv3_pc_x"]["id_pad_seats"] == 14 and s[1][6] == [1074.6, 959.85] and s[1][7] == [940.0, 240.0]
