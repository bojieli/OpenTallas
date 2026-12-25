"""frame_schedule_asb depth accounting (TOKEN 12-08): seam crossings bit for bit, split-ROM / lockup / flattened-cell sink
rows, side-less xo rows, seam reader rows, and stage depths read from the emitted bound wrappers.  Each has a control that
must be reported differently."""
import sys
from pathlib import Path

import pytest

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[1] / 'die_plan')]

import emitted_depth as E  # noqa: E402
import frame_schedule_asb as F  # noqa: E402


def test_cross_depths_is_per_bit_when_widths_match():
    nn = {'d': dict(bits=[1, 2]), 'q': dict(bits=[3, 4])}
    labels = {1: {('cf', 13)}, 2: {('cf', 14)}, 3: {('cf', 25)}, 4: {('cf', 26)}}
    assert F.cross_depths(nn, labels, 'd', 'q') == [12]          # pooled bits would give [11, 12, 13]
    labels[4] = {('cf', 27)}                                    # control: one bit really one edge longer
    assert F.cross_depths(nn, labels, 'd', 'q') == [12, 13]


def rows(*r):
    return [('col_h10_r1__t1', x) for x in r]


def half(h, d, port='xs_q0'):
    return dict(inst=f'u_e8_u_{h}', port=port, side='sink', D=d)


def test_split_rom_pair_is_scheduled_at_the_element_pin():
    out = F.relay_depth_extra(rows(half('w', 2), half('e', 2)), 'col_h10')
    assert out == {'u_r1': {('u_e8', 'xs_q0', 'sink', 0, None): 2}}
    assert F.SPLIT_PORTS == [('u_r1', 'u_e8', 'xs_q0', 2, {'w': 0, 'e': 0})]
    w = dict(half('w', 1), lockup=True, lockup_cycles=1)             # one half ends in a lockup latch, same total
    assert F.relay_depth_extra(rows(w, half('e', 2)), 'col_h10') == out
    assert F.SPLIT_PORTS == [('u_r1', 'u_e8', 'xs_q0', 2, {'w': 1, 'e': 0})]


@pytest.mark.parametrize('bad', [(half('w', 2),), (half('w', 2), half('e', 3))])
def test_split_rom_halves_without_one_depth_raise(bad):
    with pytest.raises(ValueError, match='split-ROM'):
        F.relay_depth_extra(rows(*bad), 'col_h10')


def test_lockup_cycles_add_and_only_on_sink_lockups():
    r = dict(inst='u_a', port='i', side='sink', D=1, lockup=True, lockup_cycles=1)
    assert F.schedulable_rows(rows(r), 'col_h10')[0][1]['D'] == 2
    with pytest.raises(ValueError, match='lockup'):
        F.schedulable_rows(rows(dict(r, side='source')), 'col_h10')


def flat_netlist(flat_name):
    """x -> flop (a flattened station cell u_r0.u_st) -> y"""
    cell = dict(type='$dff', port_directions=dict(CLK='input', D='input', Q='output'),
                connections=dict(CLK=[9], D=[2], Q=[3]))
    return dict(modules=dict(top=dict(ports=dict(x=dict(direction='input', bits=[2])), cells={flat_name: cell},
                                      netnames={'u_r0.u_st.d': dict(bits=[2]), 'u_r0.u_st.q': dict(bits=[3])})))


def test_sink_row_applies_to_flattened_station_cells():
    extra = {'u_r0': {('u_st', 'd', 'sink', 0, None): 2}}
    yj = flat_netlist('$flatten\\u_r0.\\u_st.$procdff$1')
    assert F.trace(yj, 'top', rd_extra=extra)[3][3] == {('x', 3)}      # 1 flop + 2 declared
    assert F.trace(yj, 'top')[3][3] == {('x', 1)}                      # control: no row
    assert F.trace(flat_netlist('u_r1.u_other.$ff'), 'top', rd_extra=extra)[3][3] == {('x', 1)}   # control: other cell


def test_row_leaf_names_are_matched_in_bind_form():
    extra = {'u_r0': {('u_t6__payload', 'd', 'sink', 0, None): 2}}
    yj = flat_netlist('$flatten\\u_r0.\\u_t6__payload.$procdff$1')
    yj['modules']['top']['netnames'] = {'u_r0.u_t6__payload.d': dict(bits=[2]), 'u_r0.u_t6__payload.q': dict(bits=[3])}
    assert F.trace(yj, 'top', rd_extra=extra)[3][3] == {('x', 3)}
    with pytest.raises(ValueError, match='no such instance'):
        F.trace(yj, 'top', rd_extra={'u_r0': {('u_t7__payload', 'd', 'sink', 0, None): 2}})


def test_xo_rows_without_side_count_and_sink_rows_do_not():
    r = [('t', dict(inst=f'u_y_xo{i}_1', port='o', D=3)) for i in range(4)]
    assert F.declared_xo_depth(r) == 3
    assert F.declared_xo_depth([('t', dict(r[0][1], side='source', D=4))]) == 4
    assert F.declared_xo_depth([('t', dict(r[0][1], side='sink'))]) == 0
    with pytest.raises(ValueError, match='disagree'):
        F.declared_xo_depth(r + [('t', dict(r[0][1], D=2))])


def test_seam_reader_rows_are_per_band_and_lpl():
    r = [('col_h10_r1__t1', dict(inst='u_lpl_7_r', port='d', side='sink', D=2))]
    assert F.declared_seam_sink(r, 'col_h10', 'r1', '7') == 2
    assert F.declared_seam_sink(r, 'col_h10', 'r2', '7') == 0
    assert F.declared_seam_sink(r, 'col_h10', 'r1', '70') == 0


WRAPPER = """module col_h10_r0__t (
    input  wire clk,
    input  wire [3:0] frame_int_i0_q,
    output wire [4:0] xo_o0
);
    wire [1:0] w_u_r0_u_y_xo0_1_o;
    wire [1:0] w_u_r0_u_y_xo1_1_o;
    wire [3:0] w_4_Y;
    wire [3:0] lp_4_s0;
    wire [3:0] lp_4_s1;
    wire [3:0] lp_4;
    wire [3:0] lp_unused;
    wire [1:0] w_29_Y;
    wire [1:0] lp_7;
    wire [3:0] seam_q;
    ot_dp_st #(.W(4)) u_bout_xo_o0 (.clk(clk), .rst_n(clk), .d(w_4_Y[3:0]), .ea(clk), .q(xo_o0[3:0]), .eq(xo_o0[4]));
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_0 (.clk(clk), .d({w_u_r0_u_y_xo1_1_o[1:0], w_u_r0_u_y_xo0_1_o[1:0]}), .q(lp_4_s0));  // 1/3
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_1 (.clk(clk), .d(lp_4_s0), .q(lp_4_s1));
    ot_dp_dly #(.W(4), .D(1)) u_y_xd_2 (.clk(clk), .d(lp_4_s1), .q(lp_4));
    assign w_4_Y = lp_4[3:0];
    ot_dp_dly #(.W(4), .D(5)) u_st_chain (.clk(clk), .d(frame_int_i0_q), .q(seam_q));
    assign w_29_Y = seam_q[3:2];
    ot_dp_dly #(.W(2), .D(2)) u_y_xd_7 (.clk(clk), .d(w_29_Y[1:0]), .q(lp_7));
    // as-built u_f_0L01.u_r0.u_lpl_7_r
    ot_pl_seam_r_plq #(.CHUNKS(1), .W(2)) u_u_lpl_7_r (
        .ck(clk),
        .d(lp_7[1:0]),
        .o(w_u_r0_u_y_xo0_1_o)
    );
    // as-built u_f_0L01.u_r0.u_e8.u_w
    half u_w (
        .ck(clk),
        .xs_q0(lp_7[1:0])
    );
    // as-built u_f_0L01.u_r0.u_e8.u_e
    half u_e (
        .ck(clk),
        .xs_q0(w_29_Y[1:0])
    );
endmodule
"""


def test_emitted_wrapper_depths_and_dropped_stage_is_seen():
    w = E.Wrapper(WRAPPER)
    assert w.xo_stages() == {3}
    assert w.leaf_stages('u_r0.u_lpl_7_r', 'd') == {2}
    cut = E.Wrapper(WRAPPER.replace(".d(lp_4_s1), .q(lp_4)", ".d(lp_4_s1), .q(lp_unused)")
                    .replace("assign w_4_Y = lp_4[3:0];", "assign w_4_Y = lp_4_s1[3:0];"))
    assert cut.xo_stages() == {2}                                # control: one stage removed from the hardware
    with pytest.raises(ValueError, match='0 emitted instances'):
        w.leaf_stages('u_r1.u_lpl_7_r', 'd')


XO_RELAY = """module r0 (
    input  wire clk,
    input  wire [1:0] x,
    output wire [2:0] xo_o0
);
    wire [1:0] w_a;
    wire [1:0] lp_s0;
    wire [1:0] lp_i;
    wire [1:0] w_o;
    wire [1:0] lp_unused;
    ot_dp_st #(.W(2)) u_bout_xo_o0 (.clk(clk), .rst_n(clk), .d(w_o[1:0]), .ea(clk), .q(xo_o0[1:0]), .eq(xo_o0[2]));
    ot_dp_dly #(.W(2), .D(1)) u_y_xd_a_0 (.clk(clk), .d(w_a[1:0]), .q(lp_s0));
    ot_dp_dly #(.W(2), .D(1)) u_y_xd_a_1 (.clk(clk), .d(lp_s0), .q(lp_i));
    // as-built u_f_0L02.u_r0.u_y_xo0_1
    ot_s81_rly #(.RSREG(1), .W(2)) u_u_r0_u_y_xo0_1 (
        .ck(clk),
        .i(lp_i[1:0]),
        .o(w_o)
    );
    // as-built u_f_0L02.u_r0.u_y_xo0_0
    ot_s81_rly #(.RSREG(1), .W(2)) u_u_r0_u_y_xo0_0 (
        .ck(clk),
        .i(x),
        .o(w_a)
    );
endmodule
"""


def test_xo_stages_placed_before_the_last_relay_are_counted():
    assert E.Wrapper(XO_RELAY).xo_stages() == {2}
    assert E.Wrapper(XO_RELAY.replace('.d(lp_s0), .q(lp_i)', '.d(lp_s0), .q(lp_unused)')
                     .replace('.i(lp_i[1:0])', '.i(lp_s0[1:0])')).xo_stages() == {1}     # control: a stage removed
    assert E.Wrapper(XO_RELAY.replace('u_y_xo', 'u_y_xa')).xo_stages() == {0}            # only the xo relays are crossed


def test_emitted_split_halves_must_both_match_the_row():
    em = {'u_r0': E.Wrapper(WRAPPER)}
    bad = F.emitted_split_check(em, [('u_r0', 'u_e8', 'xs_q0', 2, {'w': 0, 'e': 0})])
    assert bad == ['u_r0.u_e8.u_e.xs_q0 emitted (flops, pin latch) [(0, 0)] declared flops 2 lockup edge 0']


def test_emitted_relay_lockup_latches():
    lk = WRAPPER.replace('assign w_29_Y = seam_q[3:2];', '''assign w_29_Y = seam_q[3:2];
    ot_dp_dly #(.W(2), .D(1)) u_y_xd_go (.clk(clk), .d(w_29_Y), .q(go_f));
    ot_dp_lk #(.W(2)) u_lk_xd_go (.clk(clk), .d(go_f), .q(go_q));''').replace(
        '    wire [3:0] seam_q;\n', '    wire [3:0] seam_q;\n    wire [1:0] go_f;\n    wire [1:0] go_q;\n')
    w = E.Wrapper(lk)
    assert w.counts('go_q') == {(1, 1)} and w.stages('go_q') == {1}      # latch drives the pin
    two = lk.replace('.q(go_q));', '''.q(go_q));
    ot_dp_dly #(.W(2), .D(1)) u_y_xd_go2 (.clk(clk), .d(go_q), .q(go2_f));
    ot_dp_lk #(.W(2)) u_lk_xd_go2 (.clk(clk), .d(go2_f), .q(go2_q));''').replace(
        '    wire [1:0] go_q;\n', '    wire [1:0] go_q;\n    wire [1:0] go2_f;\n    wire [1:0] go2_q;\n')
    assert E.Wrapper(two).counts('go2_q') == {(2, 1)}                    # a latch between flops adds nothing
    assert E.Wrapper(two).counts('go2_f') == {(2, 0)}                    # control: no latch on the pin
    assert E.Wrapper(lk.replace('u_lk_xd_go', 'u_other_latch')).counts('go_q') == {(0, 0)}     # control: not a relay latch
    em = {'u_r0': E.Wrapper(WRAPPER)}
    assert F.emitted_split_check(em, [('u_r0', 'u_e8', 'xs_q0', 3, {'w': 1, 'e': 1})])  # a declared lockup edge needs the latch


def test_every_pipe_record_bit_against_the_emitted_hardware():
    w = E.Wrapper(WRAPPER)
    good = {'u_lpl_7_r.d[0]': 2, 'u_lpl_7_r.d[1]': 2, 'u_e8.u_w.xs_q0': 2}
    r = E.check_band(w, good, 'u_r0', set())
    assert r == dict(bits_checked=4, bits_glue_not_verified=0, mismatches=[])
    assert E.check_band(w, dict(good, **{'u_lpl_7_r.d[0]': 3}), 'u_r0', set())['mismatches']      # record too deep
    assert E.check_band(w, {k: v for k, v in good.items() if k != 'u_lpl_7_r.d[1]'}, 'u_r0',
                        set())['mismatches'] == ['u_r0.u_lpl_7_r.d[1] has emitted relay flops and no record']
    cut = E.Wrapper(WRAPPER.replace('.D(2)) u_y_xd_7', '.D(1)) u_y_xd_7'))                      # hardware one stage short
    assert len(E.check_band(cut, good, 'u_r0', set())['mismatches']) == 4
    assert E.check_band(w, dict(good, **{'$9.A[0]': 1}), 'u_r0', set())['bits_glue_not_verified'] == 1
    # a stage recorded on flattened glue $5 (output net w_u_r0_5_Y) that feeds a leaf pin
    g_text = (WRAPPER.replace('.d(lp_7[1:0]),', '.d(w_u_r0_5_Y),').replace(
        '    wire [1:0] lp_7;\n', '    wire [1:0] lp_7;\n    wire [1:0] w_u_r0_5_Y;\n    wire [1:0] lp_g;\n').replace(
        'endmodule', '''    ot_dp_dly #(.W(2), .D(1)) u_y_xd_g (.clk(clk), .d(lp_7), .q(lp_g));
    assign w_u_r0_5_Y = lp_g[1:0];
endmodule'''))
    g = E.Wrapper(g_text)
    rec = {'$5.A': 1, 'u_lpl_7_r.d': 0, 'u_e8.u_w.xs_q0': 2}
    rec = {k: v for k, v in rec.items() if v}
    assert E.check_band(g, rec, 'u_r0', set())['mismatches'] == ['u_r0.$5.A[0] emitted 3 record 1', 'u_r0.$5.A[1] emitted 3 record 1']
    assert E.check_band(g, dict(rec, **{'$5.A': 3}), 'u_r0', set())['mismatches'] == []
    plain = E.Wrapper(g_text.replace('w_u_r0_5_Y', 'w_5_Y'))                                     # glue net without the band
    assert E.check_band(plain, dict(rec, **{'$5.A': 3}), 'u_r0', set()) == dict(bits_checked=4, bits_glue_not_verified=0, mismatches=[])
    assert E.check_band(g, {k: v for k, v in rec.items() if k != '$5.A'}, 'u_r0', set())['mismatches']     # unrecorded


def test_manifest_relative_map_file(tmp_path):
    (tmp_path / 'a/b').mkdir(parents=True)
    (tmp_path / 'a/map.json').write_text('{}')
    got = F.root_relative_map(dict(map_file='../map.json'), tmp_path / 'a/b/m.json', tmp_path)
    assert got['map_file'] == 'a/map.json'
    with pytest.raises(ValueError):
        F.root_relative_map(dict(map_file='../nope.json'), tmp_path / 'a/b/m.json', tmp_path)
