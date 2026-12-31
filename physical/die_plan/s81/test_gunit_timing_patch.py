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


def netlist2():
    s = netlist().replace('.fc(f));', '.fc(w_u_gunit_u_l1c_fault[0]),\n        .i_ids(w_u_gunit_u_l1c_i_ids[53:0]),'
                          '\n        .i_v(w_u_gunit_u_l1c_i_v[0]),\n        .x(y));')
    relays = ''.join(f'    ot_dp_dly_keep g{q}{n} (.d(w_u_gunit_u_l1c_g_{n}[{w - 1}:0]), .q());\n'
                     for q in range(4) for n, w in (('a', 42), ('go', 1), ('hit', 6)))
    return s.replace('endmodule\n', relays + '    dsdv_gunit_l1c u_c (.g_a(w_u_gunit_u_l1c_g_a), .g_go(w_u_gunit_u_l1c_g_go));\nendmodule\n')


def test_greq_l1in():
    t = G.patch(netlist2(), greq_on=True, l1in_on=True)
    assert t.count('.d(w_greq_g_') == 12 and '.g_a(w_u_gunit_u_l1c_g_a)' in t
    assert t.count('module dsdv_gunit_gsneg') == 0 and t.count('module dsdv_gunit_f2r') == 1
    assert t.count('dsdv_gunit_f2r #(.W(67)) u_u_gunit_u_greq (') == 1
    assert '.gs_d(w_l1in_gs_d),' in t and '.fc(w_l1in_fc),' in t and 'u_u_gunit_u_gsneg' not in t


def test_greq_with_gsneg():
    t = G.patch(netlist2(), greq_on=True)
    assert t.count('module dsdv_gunit_gsneg') == 1 and t.count('module dsdv_gunit_f2r') == 1


def test_greq_refused_on_missing_relay():
    with pytest.raises(G.Refused):
        G.patch(netlist2().replace('.d(w_u_gunit_u_l1c_g_go[0:0]), .q());', '.d(x), .q());', 1), greq_on=True)


def test_sv_pad_and_nopad():
    w = ('    wire [255:0] sv_lo, sv_hi;\n    wire [13:0]  ctl_lo, ctl_hi;\n'
         '    x u_alo (.sv(sv_lo), .ctl(ctl_lo), .q());\n')
    t = G.l1f_sv_pad(w, 2)
    assert '.sv(sv_lo_hd), .ctl(ctl_lo_hd),' in t and t.count('.N(2)) u_hdly_gunit_') == 2
    for bad in (t, 'x'):
        with pytest.raises(G.Refused):
            G.l1f_sv_pad(bad, 2)
    tcl = 'proc ot_abut_dont_touch {tag} {\n}\n'
    assert 'setDoNotTouch' in G.bwd_nopad(tcl)
    for bad in (G.bwd_nopad(tcl), 'x'):
        with pytest.raises(G.Refused):
            G.bwd_nopad(bad)
