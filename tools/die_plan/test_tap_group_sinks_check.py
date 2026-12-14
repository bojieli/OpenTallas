"""GRT-TOOLING (d): kv3_pv_v6 shape: regex expects '_sg0[/.]q', the netlist register is 'r[..]'.  python3 -m pytest -q tools/die_plan/test_tap_group_sinks_check.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tap_group_sinks_check as T
G = "u_pd3_i_astk_E_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_2"
def cfg(tail):
    return f"export OT_TAP_GROUP_RE = ({G})_(?:51[2-9]|5[2-9][0-9]|6[0-2][0-9]|63[0-9])_pvg2_p3_67_sg0{tail}\nexport OT_TAP_GROUP_FIXED = {G}:clk_c7\n"
NAMES = {f"u_bound.{G}_{i}_pvg2_p3_67_sg0.r[0]" for i in (512, 513, 600)} | {f"u_bound.{G}_0_pvg0_p0_98_sg0.r[0]"}
def test_regex_expecting_q_when_netlist_has_r_is_reported():
    f = T.findings(cfg("[/.]q"), NAMES)
    assert len(f) == 1 and G in f[0] and "no sink" in f[0] and "pvg2_p3_67_sg0.r[0]" in f[0]
def test_matching_regex_passes():
    assert T.findings(cfg("[/.]r"), NAMES) == []
def test_no_fixed_group_nothing_checked():
    assert T.findings("export OT_TAP_GROUP_RE = (x)_y\n", NAMES) == []
def test_names_of_reads_hdlname():
    t = '  (* hdlname = "u_bound grp_1_sg0 r[0]" *)\n'
    assert "u_bound.grp_1_sg0.r[0]" in T.names_of(t)
