"""stage_cut: the word closure of an in-partition stage on a leaf port, and its refusals."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_cut as S  # noqa: E402

HEAD = '''module p (input wire clk, input wire [7:0] a_i, input wire [7:0] b_i, output wire [7:0] y);
    wire [7:0] a_q; wire [7:0] b_q; wire [0:0] pd_a; wire [7:0] int_w;
    ot_dp_dly #(.W(8), .D(3)) u_lpad_a_i (.clk(clk), .d(a_i), .q(a_q));  // lane pad
    ot_dp_dly #(.W(8), .D(2)) u_lpad_b_i (.clk(clk), .d(b_i), .q(b_q));
    ot_dp_dly #(.W(1), .D(41)) u_pd41_a_7 (.clk(clk), .d(a_q[7]), .q(pd_a));  // as-built landing pad
    leaf_src u_s (.ck(clk), .o(int_w));
'''
TAIL = 'endmodule\n'


def top(*lines):
    return HEAD + ''.join('    %s\n' % x for x in lines) + TAIL


class Closure(unittest.TestCase):
    def test_word_that_mixes_lanes_takes_every_reader_of_both(self):
        t = top('vrd u_crl (.ck(clk), .d({a_q[3:0], pd_a, b_q[2:0]}), .q(y));',
                'vrd u_crh (.ck(clk), .d({a_q[6:4]}));', 'red u_red (.ck(clk), .l_out(b_q[7:3]));')
        r = S.closure(t, [('u_crl', 'd')])
        self.assertEqual(r['lanes'], ['a_i', 'b_i'])
        self.assertEqual(r['words'], ['u_crh.d', 'u_crl.d', 'u_red.l_out'])
        self.assertEqual([(x['inst'], x['port'], x['side'], x['D']) for x in r['rows']],
                         [('u_crh', 'd', 'sink', 1), ('u_crl', 'd', 'sink', 1), ('u_red', 'l_out', 'sink', 1)])
        # expressible, and still refused: nothing consumes relay_depth cycles
        self.assertEqual((r['verdict'], r['consumer']), ('REFUSED', None))
        self.assertTrue(r['reason'].startswith('NO-CONSUMER'))

    def test_reader_in_flattened_logic_is_a_partial_cut(self):
        for reader in ('assign y = ~a_q;', 'reg [7:0] g; always @(posedge clk) g <= {a_q[7:0]};',
                       'reg h; always @(posedge clk or negedge pd_a) if (!pd_a) h <= 1\'b0; else h <= 1\'b1;',
                       'wire z = pd_a ^ clk;'):
            r = S.closure(top('vrd u_crl (.ck(clk), .d(a_q));', reader), [('u_crl', 'd')])
            self.assertTrue(r['reason'].startswith('INEXACT-AS-ASKED'), (reader, r['reason']))
            self.assertEqual((r['rows'], r['widen_to']), ([], ['lane:a_i']))

    def test_word_with_non_lane_bits_is_refused(self):
        r = S.closure(top('vrd u_crl (.ck(clk), .d({a_q[3:0], int_w[3:0]}));'), [('u_crl', 'd')])
        self.assertTrue(r['reason'].startswith('INEXACT-AS-ASKED'))
        self.assertEqual((r['rows'], r['n_non_lane_words']), ([], 1))

    def test_unknown_port_and_internal_word(self):
        self.assertTrue(S.closure(top(), [('u_x', 'd')])['reason'].startswith('NO-GENERATOR-KNOB'))
        r = S.closure(top('vrd u_crl (.ck(clk), .d(int_w));'), [('u_crl', 'd')])
        self.assertTrue(r['reason'].startswith('NO-CONSUMER'))
        self.assertEqual(r['rows'], [])


if __name__ == '__main__':
    unittest.main()
