"""gunit_timing_patch.py: every edit is applied exactly once, and each missing or repeated anchor is refused."""
import pytest

import gunit_timing_patch as G


def netlist():
    s = 'module top;\n'
    for inst in G.LANDINGS + ('u_cland_other',):
        s += f'    ot_dp_clk_landing_cas #(.W(8), .D(4)) {inst} (.clk(clk));\n'
    for n in G.RELAYS + (6,):
        s += f'    ot_dp_rrelay_nl u_rrl_{n} (.clk(clk));\n'
    s += '    dsdv_gunit_l1 #(.MUT(0)) u_u_gunit_u_l1 (\n'
    s += '        .gs_v(w_u_gunit_u_l1c_s_v[0]), .gs_d(w_u_gunit_u_l1c_s_d[191:0]), .fc(f));\nendmodule\n'
    return s


def test_patch():
    t = G.patch(netlist())
    assert t.count('.STATUS_REG(1), .GUARD_REG(1)') == 2 and 'u_cland_other (' in t
    assert t.count('ot_dp_rrelay u_rrl_') == 5 and 'ot_dp_rrelay_nl u_rrl_6 ' in t
    assert '.gs_v(w_gsneg_v),' in t and '.gs_d(w_gsneg_d),' in t
    assert t.count('module dsdv_gunit_gsneg') == 1 and 'always @(negedge clk)' in t


@pytest.mark.parametrize('old', ['u_cland_flt_i0', 'ot_dp_rrelay_nl u_rrl_409 ', 'w_u_gunit_u_l1c_s_v[0]),',
                                 'u_u_gunit_u_l1 ('])
def test_missing_anchor_refused(old):
    s = netlist()
    assert old in s
    with pytest.raises(G.Refused):
        G.patch(s.replace(old, 'x_', 1))


def test_twice_refused():
    with pytest.raises(G.Refused):
        G.patch(G.patch(netlist()))


def test_plain_all_relays():
    t = G.patch(netlist(), plain_all=True)
    assert 'ot_dp_rrelay_nl u_rrl_' not in t and t.count('ot_dp_rrelay u_rrl_') == 6


def test_plain_all_refused_without_relays():
    with pytest.raises(G.Refused):
        G.patch(netlist().replace('ot_dp_rrelay_nl', 'x_'), plain_all=True)
