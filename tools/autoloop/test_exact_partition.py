"""exact_partition on a small partition: a pure write word (real lag), a word mixing it with a busy-derived bit
(REFUSED), an elastic case, the cone of influence, and the three not-delayed controls.  Needs yosys + verilator;
missing tools FAIL (OT_EXACT_ALLOW_SKIP=1 to skip explicitly)."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import exact_check as C  # noqa: E402
import exact_partition as P  # noqa: E402
import exact_stage as ST  # noqa: E402

LEAF = '''module wl #(parameter integer IN_STAGES = 2) (input wire ck, input wire rst_n, input wire v, input wire [3:0] a,
        input wire [3:0] d, output wire we, output wire [3:0] addr, output wire [3:0] data, output wire busy);
    reg [8:0] ir [0:IN_STAGES-1]; reg [IN_STAGES-1:0] bv; integer j;
    always @(posedge ck) begin ir[0] <= {v, a, d}; for (j = 1; j < IN_STAGES; j = j + 1) ir[j] <= ir[j-1]; end
    always @(posedge ck or negedge rst_n) if (!rst_n) bv <= {IN_STAGES{1'b0}}; else bv <= {bv, v};
    reg owe; reg [3:0] oaddr, odata;
    always @(posedge ck) begin owe <= ir[IN_STAGES-1][8]; oaddr <= ir[IN_STAGES-1][7:4]; odata <= ir[IN_STAGES-1][3:0]; end
    reg we2; reg [3:0] addr2, data2;
    always @(posedge ck) begin we2 <= owe; addr2 <= oaddr; data2 <= odata; end
    assign we = we2;
    assign addr = addr2;
    assign data = data2;
    assign busy = |bv | owe | we2;
endmodule
'''
PART = '''module ot_dp_st #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
    always @(posedge clk) q <= d;
endmodule
module part(input wire clk, input wire arst_n, input wire v, input wire [3:0] a, input wire [3:0] d, input wire other,
            output wire [8:0] x_sc_o, output wire [1:0] x_ctl_o);
    wire w_we; wire [3:0] w_addr; wire [3:0] w_data; wire w_busy;
    wl u_red (.ck(clk), .rst_n(arst_n), .v(v), .a(a), .d(d), .we(w_we), .addr(w_addr), .data(w_data), .busy(w_busy));
    ot_dp_st #(.W(9)) u_sc (.clk(clk), .d({w_we, w_addr[3:0], w_data[3:0]}), .q(x_sc_o));
    ot_dp_st #(.W(2)) u_ctl (.clk(clk), .d({%s, other}), .q(x_ctl_o));
endmodule
'''
BB = '''module ot_dp_st #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
    always @(posedge clk) q <= d;
endmodule
'''
ALLOW_SKIP = os.environ.get('OT_EXACT_ALLOW_SKIP') == '1'


def tools():
    try:
        C.find_yosys()
        ST.find_verilator()
        return True
    except (C.CheckError, ST.StageError):
        return False


class Classify(unittest.TestCase):
    def test_masks(self):
        m = ('11', '01', '10')                  # bit0: toggles, equal at 0; bit1: differs at 0, equal at k
        self.assertEqual([P.classify(m, [0]), P.classify(m, [1]), P.classify(m, [0, 1])], ['k0', 'lag', 'mixed'])
        self.assertEqual(P.classify(('1', '1', '1'), [0]), 'no-fixed-k')
        self.assertEqual(P.classify(('0', '0', '0'), [0]), 'constant')

    def test_unfinished_run_is_an_error(self):
        with self.assertRaises(ST.StageError):
            P.parse_run('PART x 1 0 0\n')


@unittest.skipUnless(tools() or not ALLOW_SKIP, 'OT_EXACT_ALLOW_SKIP=1 and no yosys / verilator')
class Partition(unittest.TestCase):
    def run_part(self, ctl_bit, mask=False):
        d = Path(tempfile.mkdtemp(prefix='exact_part_'))
        self.addCleanup(shutil.rmtree, str(d), True)
        for n, t in (('leaf.sv', LEAF), ('part.sv', PART.split('endmodule\n', 1)[1] % ctl_bit), ('cells.sv', BB)):
            (d / n).write_text(t)
        controls = {s + '_not_delayed': [s, 'assign %s = %s2;' % (s, s), 'assign %s = @F@ ? o%s : %s2;' % (s, s, s)]
                    for s in ('we', 'addr', 'data')}
        cfg = dict(bound=str(d / 'part.sv'), top='part', inst='u_red', leaf='wl', leaf_file=str(d / 'leaf.sv'),
                   param='IN_STAGES', off=2, on=3, clock_re=r'^(clk|ck)$', reset=['arst_n'], sources=[str(d / 'cells.sv')],
                   cone_sources=[str(d / 'cells.sv')], fields={'x_sc_o': 'u_sc', 'x_ctl_o': 'u_ctl'},
                   legal={'v': [[1, 1], [1, 0]]}, controls=controls, cycles=800, warm=100)
        out = d / 'run'
        out.mkdir()
        self.assertEqual(P.cmd_cone(cfg, out), 0)
        self.assertEqual(P.cmd_lockstep(cfg, out, 4), 0, (out / 'build.log').read_text()[-1500:])
        P.cmd_judge(cfg, out)
        return json.loads((out / 'verdict.json').read_text())

    def test_real_lag_when_every_word_is_whole(self):
        r = self.run_part("1'b0")
        self.assertEqual(r['verdict'], 'LAG', json.dumps(r['modes'])[:3000])
        self.assertEqual({c['verdict'] for c in r['controls'].values()}, {'FAIL'}, r['controls'])
        self.assertEqual(len(r['controls']), 3)
        self.assertEqual(r['modes']['free']['words']['x_sc_o']['verdict'], 'k=1')
        self.assertNotIn('x_ctl_o', r['cone']['cone']['we'])

    def test_word_mixing_a_busy_bit_is_refused(self):
        r = self.run_part('w_busy')
        self.assertEqual(r['verdict'], 'REFUSED', json.dumps(r['modes'])[:3000])
        self.assertIn(r['modes']['legal']['words']['x_ctl_o']['verdict'], ('NO FIXED LAG', 'MIXED k=0 and k=1'))
        self.assertEqual(r['cone']['cone']['busy'], {'x_ctl_o': [1]})
        self.assertEqual(r['modes']['free']['mismatch_outside_cone'], [])


if __name__ == '__main__':
    unittest.main()
