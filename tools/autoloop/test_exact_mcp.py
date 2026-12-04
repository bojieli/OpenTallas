#!/usr/bin/env python3
"""exact_mcp tests: needs yosys (the hub tool); skipped without it."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact_mcp as M  # noqa: E402

try:
    YOSYS = M.find_yosys()
except M.Usage:
    YOSYS = None

# rate-1/2 phase: launch a and capture b advance only when ph is high (every second cycle)
PHASE = """
module top(input wire clk, input wire rst_n, input wire [1:0] d, output wire [1:0] y);
    reg ph; reg [1:0] a, b;
    always @(posedge clk) ph <= rst_n ? ~ph : 1'b0;
    always @(posedge clk) if (ph) a <= d;
    always @(posedge clk) if (ph) b <= {a[0] ^ a[1], a[0] & a[1]};
    assign y = b;
endmodule
"""
FREE = PHASE.replace("if (ph) a <= d;", "a <= d;")
EVERY = PHASE.replace("if (ph) b <=", "b <=")           # capture every cycle, launch phased
LATCHED = """
module top(input wire clk, input wire rst_n, input wire [1:0] d, output wire [1:0] y);
    reg ph; reg [1:0] a, b, l;
    always @(posedge clk) ph <= rst_n ? ~ph : 1'b0;
    always @(posedge clk) if (ph) a <= d;
    always @* if (!clk) l <= a;
    always @(posedge clk) if (ph) b <= l;
    assign y = b;
endmodule
"""
MACRO = """
module top(input wire clk, input wire rst_n, input wire [1:0] d);
    reg [1:0] a;
    always @(posedge clk) a <= d;
    mac u_m(.ck(clk), .wd(a));
endmodule
"""


@unittest.skipUnless(YOSYS, 'no yosys')
class Lint(unittest.TestCase):
    def run_one(self, rtl, c=2, to=('b*',), frm=('a*',), **kw):
        d = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__('shutil').rmtree(d, ignore_errors=True))
        open(os.path.join(d, 't.v'), 'w').write(rtl)
        spec = dict(netlist=['t.v'], top='top', clocks=['clk'], c=c, reset=dict(port='rst_n', active=0, cycles=3),
                    to=list(to), maxsteps=12, **{'from': list(frm)})
        if 'mac u_m' in rtl:
            open(os.path.join(d, 'mac.v'), 'w').write('module mac(input wire ck, input wire [1:0] wd); endmodule\n')
            spec['blackbox'] = ['mac.v']
        spec.update(kw)
        return M.lint(spec, d, os.path.join(d, 'out'))

    def test_phase_passes_and_all_mutations_fail(self):
        r = self.run_one(PHASE)
        self.assertEqual(r['verdict'], 'PASS', r)
        kinds = {m['name'].split(':')[0] for m in r['mutations']}
        self.assertEqual(kinds, {'widen', 'free', 'c-plus-1'})
        self.assertTrue(all(m['verdict'] == 'FAIL' for m in r['mutations']), r['mutations'])
        self.assertTrue(all(c['status'] == 'OBSERVED' for c in r['coverage']))
        self.assertEqual(r['launch_registers_without_enable'], 0)

    def test_c_plus_1_is_refused(self):
        self.assertEqual(self.run_one(PHASE, c=3)['verdict'], 'REFUSED')

    def test_free_running_launch_is_refused(self):
        r = self.run_one(FREE)
        self.assertEqual(r['verdict'], 'REFUSED', r)
        self.assertEqual(r['launch_registers_without_enable'], 2)

    def test_every_cycle_capture_is_refused(self):
        self.assertEqual(self.run_one(EVERY)['verdict'], 'REFUSED')

    def test_latch_in_path_is_blind(self):
        r = self.run_one(LATCHED)
        self.assertEqual(r['verdict'], 'CHECK-BLIND', r)
        self.assertIn('latch', r['reasons'][0])

    def test_free_flop_into_macro_pin_is_refused(self):
        r = self.run_one(MACRO, to=('u_m/wd*',))
        self.assertEqual(r['verdict'], 'REFUSED', r)

    def test_empty_selection_is_blind(self):
        self.assertEqual(self.run_one(PHASE, frm=('nothing*',))['verdict'], 'CHECK-BLIND')

    def test_exit_codes_and_verdict_never_overwritten(self):
        d = tempfile.mkdtemp()
        self.addCleanup(lambda: __import__('shutil').rmtree(d, ignore_errors=True))
        open(os.path.join(d, 't.v'), 'w').write(FREE)
        json.dump(dict(netlist=['t.v'], top='top', clocks=['clk'], c=2, to=['b*'], **{'from': ['a*']}),
                  open(os.path.join(d, 's.json'), 'w'))
        for _ in range(2):
            self.assertEqual(M.main(['lint', '--spec', os.path.join(d, 's.json'), '--out', os.path.join(d, 'o')]), 1)
        self.assertTrue(os.path.exists(os.path.join(d, 'o', 'mcp.1.json')))


if __name__ == '__main__':
    unittest.main()
