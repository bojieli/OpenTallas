"""exact_lockup: the wired-through lockup rule passes the real shape and fails every violated condition (needs yosys)."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exact_check as XC  # noqa: E402
import exact_lockup as EL  # noqa: E402

CELLS = '''module ot_dp_dly #(parameter integer W = 1, parameter integer D = 1) (input wire clk, input wire [W-1:0] d, output wire [W-1:0] q);
    reg [W-1:0] r [0:D-1]; integer i;
    always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i-1]; end
    assign q = r[D-1];
endmodule
module ot_dp_lk #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
    always @(*) if (!clk) q = d;
endmodule
module ot_dp_hd #(parameter integer W = 1, parameter integer N = 1) (input wire [W-1:0] a, output wire [W-1:0] y);
`ifdef SYNTHESIS
    HB4xp67_ASAP7_75t_R u_hb (.A(a[0]), .Y(y[0]));
`else
    assign y = a;
`endif
endmodule
module ot_dp_rgate (input wire clk, input wire d, input wire run, output reg q);
    always @(posedge clk) q <= d & run;
endmodule
'''
BOUND = '''module p (input wire clk, input wire other, input wire [3:0] d0, input wire a, input wire b);
    wire [3:0] pq; wire [2:0] lk; wire pad; wire rq; wire lk_rst;
    wire ck_mid; wire clk_c0;
    BUFx2_ASAP7_75t_R u_cb0 (.A(clk), .Y(ck_mid));
    BUFx4_ASAP7_75t_R u_cb1 (.A(ck_mid), .Y(clk_c0));
    ot_dp_rgate u_rrl_1 (.clk(clk), .d(a), .run(b), .q(rq));  // relay
    ot_dp_dly #(.W(4), .D(1)) u_pc_nk_t_n_a (.clk(clk), .d(d0[3:0]), .q(pq));
    ot_dp_lk #(.W(3)) u_lk_nk_t_n_a (.clk(clk), .d({pq[3:2], pq[0]}), .q(lk));  // lockup
    ot_dp_hd #(.W(1), .N(3)) u_hdly_lk_t_n_a_1 (.a(pq[1]), .y(pad));
    ot_dp_lk #(.W(1)) u_lk_nk_t_rst_n (.clk(clk), .d(rq), .q(lk_rst));
    qfd_tile_x u_t20 (
        .ck(clk_c0),
        .n_a({lk[2:1], pad, lk[0]}),
        .rst_n(lk_rst),
        .n_y()
    );
endmodule
'''
SDC = 'create_clock -name clk -period 833.0000 [get_ports {clk clk_c0}]\ncreate_clock -name vclk -period 833.0\n'


def lib(extra=''):
    arc = lambda t: 'timing() { related_pin : "ck"; timing_type : %s; } ' % t
    pin = lambda n: 'pin("%s") { direction : input; %s%s%s}\n' % (n, arc('setup_rising'), arc('hold_rising'), extra)
    return 'cell(qfd_tile_x) {\n pin(ck) { clock : true; direction : input; }\n' + ''.join(
        pin('n_a[%d]' % i) for i in range(4)) + pin('rst_n') + '}\n'


class Lockup(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix='allk_'))
        self.addCleanup(shutil.rmtree, str(self.d), True)
        XC.find_yosys()          # no silent skip: without yosys these tests FAIL

    def run_check(self, bound=BOUND, sdc=SDC, libtext=None, on_bound=None, top=None, trace='enforce'):
        for n, t in (('b.sv', bound), ('c.sv', CELLS), ('k.sdc', sdc), ('l.lib', libtext or lib())):
            (self.d / n).write_text(t)
        spec = dict(bound=str(self.d / 'b.sv'), cells=str(self.d / 'c.sv'), sdc=str(self.d / 'k.sdc'),
                    libs={'qfd_tile_x': str(self.d / 'l.lib')}, match='u_lk_nk_', clock_port='clk')
        spec['type'] = 'p'
        if top:
            (self.d / 'top.sv').write_text(top)
            spec['top'] = str(self.d / 'top.sv')
        if trace == 'report':
            spec['clock_trace'] = 'report'
        if on_bound:
            (self.d / 'on.sv').write_text(on_bound)
            spec['on_bound'] = str(self.d / 'on.sv')
        out = self.d / ('o%d' % len(list(self.d.glob('o*'))))
        resp = self.d / 'r.json'
        resp.write_text(json.dumps(dict(schema='autoloop.cut_response.v1', die='QC', type='p', iter=0, results=[], outputs=[],
                                        exact=dict(x_structural=dict(lockups=spec)))))
        ctx = XC.Ctx(str(resp), str(out), HERE, 'local')
        try:
            return XC.structural(ctx, {})
        except (EL.LockupError, XC.CheckError) as e:
            return dict(verdict='FAIL', errors=[str(e)]), []

    def refused(self, why, **kw):
        res, _ = self.run_check(**kw)
        self.assertEqual(res['verdict'], 'FAIL', why)
        self.assertIn(why, ' '.join(res['errors']), res['errors'][:3])

    def test_legal_shape_passes_with_failing_mutations_and_matrix(self):
        res, muts = self.run_check()
        self.assertEqual(res['verdict'], 'PASS', res['errors'])
        self.assertEqual(res['lockups']['latches_bypassed'], 4)
        self.assertEqual(sorted(res['lockups']['matrix']), ['u_lk_nk_t_n_a | s_u_t20_n_a', 'u_lk_nk_t_rst_n | s_u_t20_rst_n'])
        self.assertIn('NOT PROVEN', res['lockups']['hold'])
        names = [m['name'] for m in muts]
        for n in ('latch-transparent-high', 'latch-other-clock-net', 'latch-fed-by-input-port', 'sink-without-contract',
                  'unlisted-register-dropped'):
            self.assertIn(n, names)
        self.assertEqual({m['verdict'] for m in muts}, {'FAIL'}, muts)
        res, _ = self.run_check()
        self.assertEqual(res['verdict'], 'PASS')

    def test_whole_check_reports_the_latch_sink_matrix_as_observed(self):
        for n, t in (('b.sv', BOUND), ('c.sv', CELLS), ('k.sdc', SDC), ('l.lib', lib())):
            (self.d / n).write_text(t)
        spec = dict(bound=str(self.d / 'b.sv'), cells=str(self.d / 'c.sv'), sdc=str(self.d / 'k.sdc'),
                    libs={'qfd_tile_x': str(self.d / 'l.lib')}, match='u_lk_nk_', clock_port='clk')
        (self.d / 'x.py').write_text('')
        resp = self.d / 'r.json'
        resp.write_text(json.dumps(dict(schema='autoloop.cut_response.v1', die='QC', type='p', iter=0, outputs=[],
                                        results=[dict(id='r', status='WIDENED', lag=[dict(scope='latch:p', delta_cycles=0, rate=1, access_cycles=1)])],
                                        exact=dict(x_structural=dict(lockups=spec)))))
        ctx = XC.Ctx(str(resp), str(self.d / 'full'), HERE, 'local')
        r = XC.check(ctx, only=['structural'])
        self.assertEqual(r['layers']['structural']['verdict'], 'PASS', r['layers'])
        self.assertEqual([c['status'] for c in r['coverage']], ['OBSERVED', 'OBSERVED'])
        self.assertEqual(r['unobserved'], [])

    def test_different_clock_net(self):
        self.refused('L2 source clock', bound=BOUND.replace('u_lk_nk_t_rst_n (.clk(clk)', 'u_lk_nk_t_rst_n (.clk(other)'))

    def test_gated_clock(self):
        b = BOUND.replace('wire lk_rst;', 'wire lk_rst; wire gck; assign gck = clk & b;').replace(
            'u_lk_nk_t_rst_n (.clk(clk)', 'u_lk_nk_t_rst_n (.clk(gck)')
        self.refused('L1 gated', bound=b)
        self.refused('L1 gated', bound=b.replace('u_rrl_1 (.clk(clk)', 'u_rrl_1 (.clk(gck)'))
        self.refused('neither an input port', bound=BOUND.replace('u_lk_nk_t_rst_n (.clk(clk)', 'u_lk_nk_t_rst_n (.clk(ghost)').replace(
            'wire lk_rst;', 'wire lk_rst; wire ghost;'))

    def test_falling_edge_macro_arc_and_unknown_arc(self):
        self.refused('not exactly rising-edge', libtext=lib().replace('setup_rising', 'setup_falling'))
        self.refused('not exactly rising-edge', libtext=lib('timing() { related_pin : "ck"; timing_type : recovery_rising; } '))

    # ------------------------------------------------------------ the structural clock trace (DIECOMP ruling 12-03)
    PORTS = BOUND.replace('input wire other,', 'input wire clk_c0, input wire other,').replace(
        'wire ck_mid; wire clk_c0;', '').replace('    BUFx2_ASAP7_75t_R u_cb0 (.A(clk), .Y(ck_mid));\n', '').replace(
        '    BUFx4_ASAP7_75t_R u_cb1 (.A(ck_mid), .Y(clk_c0));\n', '')

    def test_trace_path_is_recorded_and_sdc_alone_passes_nothing(self):
        res, _ = self.run_check()
        t = res['lockups']['clock_trace']['clk_c0']
        self.assertEqual(t['verdict'], 'PASS')
        self.assertEqual(t['sink_path'][0], 'clk_c0')
        self.assertEqual(len(t['sink_path']), 3)
        self.refused('different ports', bound=self.PORTS)                  # SDC still groups clk and clk_c0

    def test_inverted_gated_muxed_divided_and_undriven_branches_fail(self):
        good = 'BUFx4_ASAP7_75t_R u_cb1 (.A(ck_mid), .Y(clk_c0));'
        for why, bad in (('inverter on the clock', 'INVx2_ASAP7_75t_R u_cb1 (.A(ck_mid), .Y(clk_c0));'),
                         ('inverter on the clock', 'assign clk_c0 = ~ck_mid;'),
                         ('gate on the clock', 'ICGx1_ASAP7_75t_R u_cb1 (.CLK(ck_mid), .ENA(b), .GCLK(clk_c0));'),
                         ('gate on the clock', 'assign clk_c0 = ck_mid & b;'),
                         ('mux on the clock', 'assign clk_c0 = b ? ck_mid : other;'),
                         ('divider / register on the clock', 'DFFHQNx1_ASAP7_75t_R u_cb1 (.CLK(ck_mid), .D(b), .QN(clk_c0));'),
                         ('no driver of clk_c0', '')):
            self.refused(why, bound=BOUND.replace(good, bad))

    def test_untraced_sink_gives_check_blind_with_unobserved_matrix_rows(self):
        for bad in ('INVx2_ASAP7_75t_R u_cb1 (.A(ck_mid), .Y(clk_c0));', 'assign clk_c0 = ck_mid & b;'):
            for n, t in (('b.sv', BOUND.replace('BUFx4_ASAP7_75t_R u_cb1 (.A(ck_mid), .Y(clk_c0));', bad)), ('c.sv', CELLS),
                         ('k.sdc', SDC), ('l.lib', lib())):
                (self.d / n).write_text(t)
            spec = dict(bound=str(self.d / 'b.sv'), cells=str(self.d / 'c.sv'), sdc=str(self.d / 'k.sdc'),
                        libs={'qfd_tile_x': str(self.d / 'l.lib')}, match='u_lk_nk_', clock_port='clk')
            resp = self.d / 'r.json'
            resp.write_text(json.dumps(dict(schema='autoloop.cut_response.v1', die='QC', type='p', iter=0, outputs=[],
                                            results=[dict(id='r', status='WIDENED', lag=[dict(scope='latch:p', delta_cycles=0, rate=1, access_cycles=1)])],
                                            exact=dict(x_structural=dict(lockups=spec)))))
            r = XC.check(XC.Ctx(str(resp), str(self.d / 'full'), HERE, 'local'), only=['structural'])
            self.assertEqual(r['verdict'], 'CHECK-BLIND', r['errors'])
            self.assertEqual([(c['consumer'], c['status']) for c in r['coverage']],
                             [('s_u_t20_n_a', 'UNOBSERVED'), ('s_u_t20_rst_n', 'UNOBSERVED')])

    def test_different_partition_ports_need_the_die_netlist_to_join_them(self):
        top = lambda body, conns: 'module die (input wire root, input wire other_root);\n%s\n    p u0 (%s);\nendmodule\n' % (body, conns)
        joined = top('    wire a; wire c;\n    BUFx2_ASAP7_75t_R b0 (.A(root), .Y(a));\n    BUFx2_ASAP7_75t_R b1 (.A(root), .Y(c));',
                     '.clk(a), .clk_c0(c)')
        res, _ = self.run_check(bound=self.PORTS, top=joined)
        self.assertEqual(res['verdict'], 'PASS', res['errors'])
        self.refused('is not connected in the die netlist', bound=self.PORTS, top=top('', '.clk(root)'))
        self.refused('different die sources', bound=self.PORTS, top=top('', '.clk(root), .clk_c0(other_root)'))
        self.refused('inverter on the clock', bound=self.PORTS,
                     top=top('    wire c;\n    assign c = ~root;', '.clk(root), .clk_c0(c)'))

    def test_post_gate_comparison_records_the_trace_without_judging_it(self):
        res, _ = self.run_check(bound=self.PORTS, trace='report')
        self.assertEqual(res['verdict'], 'PASS', res['errors'])
        self.assertEqual(res['lockups']['clock_trace']['clk_c0']['verdict'], 'FAIL')

    def test_falling_edge_flop_source_is_refused(self):
        cells = CELLS.replace('always @(posedge clk) q <= d & run;', 'always @(negedge clk) q <= d & run;')
        global CELLS_SAVE
        old = globals()['CELLS']
        globals()['CELLS'] = cells
        try:
            self.refused('L2 source')
        finally:
            globals()['CELLS'] = old

    def test_latch_feeding_a_reset_or_logic_and_port_without_contract(self):
        import exact_netlist as EN
        res, _ = self.run_check()
        off = EN.load(str(self.d / 'o0' / 'yosys_off' / 'netlist.json'), 'lk_slice') if (self.d / 'o0/yosys_off/netlist.json').exists() else None
        if off is None:
            os.environ['OT_EXACT_KEEP'] = '1'
            self.addCleanup(os.environ.pop, 'OT_EXACT_KEEP', None)
            self.run_check()
            off = EN.load(str(sorted(self.d.glob('o*/yosys_off/netlist.json'))[-1]), 'lk_slice')
        facts = res['lockups']['sink_contracts']
        ports = {p: 'x' for p in facts}
        _, rows, errs = EL.check_latches(off, 'u_lk_nk_', ports, {})
        self.assertFalse(errs)
        key = next(r['latch'] for r in rows if 'rst_n' in r['latch'])
        q = off.cells[off.regs[key]]['conn']['Q'][0]
        flop = next(n for k, n in sorted(off.regs.items()) if off.cells[n]['type'].startswith('$_DFF'))
        for pin in ('R', 'E', 'C'):           # reset / enable / clock of a flop fed by the latch
            nl = off.copy()
            nl.cells['x'] = dict(type='$_DFF_PP0_', dirs=dict(C='input', R='input', D='input', Q='output'), params={},
                                 conn=dict(nl.cells[flop]['conn'], R=[q] if pin != 'C' else ['0'], Q=[10 ** 8],
                                           **({'C': [q]} if pin == 'C' else {})))
            nl._reindex()
            self.assertIn('L3', ' '.join(EL.check_latches(nl, 'u_lk_nk_', ports, {})[2]))
        del ports['s_u_t20_rst_n']
        self.assertIn('without a sink contract', ' '.join(EL.check_latches(off, 'u_lk_nk_', ports, {})[2]))

    def test_rebound_check_passes_without_the_latches_and_fails_on_a_difference(self):
        on = BOUND.replace('ot_dp_lk #(.W(3)) u_lk_nk_t_n_a (.clk(clk), .d({pq[3:2], pq[0]}), .q(lk));  // lockup', 'assign lk = {pq[3:2], pq[0]};')
        on = on.replace('ot_dp_lk #(.W(1)) u_lk_nk_t_rst_n (.clk(clk), .d(rq), .q(lk_rst));', 'assign lk_rst = rq;')
        res, _ = self.run_check(on_bound=on)
        self.assertEqual(res['verdict'], 'PASS', res['errors'])
        res, _ = self.run_check(on_bound=on.replace('{pq[3:2], pq[0]}', '{pq[2], pq[3], pq[0]}'))
        self.assertEqual(res['verdict'], 'FAIL')
        res, _ = self.run_check(on_bound=on.replace('ot_dp_dly #(.W(4), .D(1))', 'ot_dp_dly #(.W(4), .D(2))'))
        self.assertEqual(res['verdict'], 'FAIL')


if __name__ == '__main__':
    unittest.main()
