"""TIMING-FUNDAMENTAL (12-03): the --station-stage generator option (tools/s81_dv/frame_station_stage.py).

Fast netlist gate (no simulation, < 3 min): the cut puts exactly one relay on every forward output of the column station
and its payload twin, no sink reads around it, an incomplete cut is refused (port subset, xa only, xa/xb/cc without the
x2 payload), the traced element delta and the priced twin schedule agree, and map.json carries the emission delta."""
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import frame_station_stage as F  # noqa: E402

PLAN = HERE.parents[1] / 'rtl/dsrom_sys/s81_dv/frame_lp/plan'
SMALL = """module col_x_l4_lp_r0 (input wire clk);
    wire n1, n2, n3, n4, n5, n6;
    /* a comment u_t0 ( .xa(n99) ) */ ot_s81_sstn_base566 u_t0 (.xai({n5, n6}), .xa({n1, n2}), .so({n3, n4}), .ck(ck), .rs(r0));
    ot_s81_rly #(.W(2), .RSREG(1)) u_y_a (.i({n1, n2}), .o(a), .ck(ck), .rs(r1));
    ot_s81_rly #(.W(1), .RSREG(1)) u_y_b (.i(n2), .o(b), .ck(ck), .rs(r2));
endmodule
"""


class Cut(unittest.TestCase):
    def test_small_every_sink_behind_the_stage(self):
        out, log = F.stage_sv(SMALL, r'col_x_l4_lp_r0', ['u_t0'])
        self.assertEqual([(r['port'], r['width'], r['master']) for r in log], [('xa', 2, 'ot_s81_rly')])
        self.assertEqual(log[0]['sinks'], {'u_y_a.i': 2, 'u_y_b.i': 1})
        ins = F.instances(out)
        self.assertEqual(ins['u_y_stg_t0_xa']['conns']['o'][0], '{n1, n2}')
        self.assertEqual(ins['u_t0']['conns']['so'][0], '{n3, n4}')          # status is not forward: untouched
        self.assertEqual(ins['u_y_a']['conns']['i'][0], '{n1, n2}')          # sinks unchanged, now behind the stage
        self.assertEqual(ins['u_y_b']['conns']['i'][0], 'n2')

    def test_sink_left_undelayed_refused(self):
        out, log = F.stage_sv(SMALL, r'col_x_l4_lp_r0', ['u_t0'])
        new = F.bits_of(F.instances(out)['u_t0']['conns']['xa'][0])
        bad = out.replace('u_y_b (.i(n2)', f'u_y_b (.i({new[1]})')
        with self.assertRaisesRegex(F.StageError, 'sink would be left undelayed'):
            F.check_cut(bad, log)

    def test_port_subset_refused(self):
        with self.assertRaisesRegex(F.StageError, 'incomplete cut'):
            F.stage_sv(SMALL, r'col_x_l4_lp_r0', ['u_t0'], ports={('u_t0', 'xa')})

    def test_double_stage_refused(self):
        out, _ = F.stage_sv(SMALL, r'col_x_l4_lp_r0', ['u_t0'])
        with self.assertRaisesRegex(F.StageError, 'already staged'):
            F.stage_sv(out, r'col_x_l4_lp_r0', ['u_t0'])

    def test_plan_kit_four_relays_per_r0_module(self):
        t = (PLAN / 'col_h9_l4_lp_plan_kit.sv').read_text()
        out, log = F.stage_sv(t, r'col_h9_l4_lp_r\d\w*', ['u_t0'])
        want = {('u_t0', 'xa', 283, 'dsfd_rly_283_EW'), ('u_t0', 'xb', 266, 'dsfd_rly_266_EW'),
                ('u_t0', 'cc', 15, 'dsfd_rly_15_SN'), ('u_t0__payload', 'o', 536, 'dsfd_rly_536_SN')}
        mods = {r['module'] for r in log}
        self.assertEqual(mods, {'col_h9_l4_lp_r0', 'col_h9_l4_lp_r0_nx'})
        for m in mods:
            self.assertEqual({(r['station'], r['port'], r['width'], r['master']) for r in log if r['module'] == m}, want)
        for name, a, b in F.modules(out):
            if name in mods:
                F.check_cut(out[a:b], [r for r in log if r['module'] == name])
        # nothing outside the cut changed: dropping the new lines and restoring the station pins gives the input back
        back = out
        for r in log:
            ins = {n: (x, y) for n, x, y in F.modules(back)}
            a, b = ins[r['module']]
            body = back[a:b]
            i = F.instances(body)
            old = i[r['relay']]['conns']['o'][0]
            _, x, y = i[r['station']]['conns'][r['port']]
            body = body[:x] + old + body[y:]
            body = re.sub(r'    // station stage \(frame_station_stage\.py\): %s\.%s .*\n(?:    wire n.*\n)+.* %s \(.*\n'
                          % (r['station'], r['port'], r['relay']), '', body)
            back = back[:a] + body + back[b:]
        self.assertEqual(back, t)


class Exact(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix='.stg_test_', dir=F.ROOT / 'results'))
        self.addCleanup(shutil.rmtree, self.d)

    def test_full_cut_moves_every_element_once_and_map_carries_it(self):
        m = F.run('col_h9', PLAN / 'col_h9_l4_lp_plan_kit.sv', ['u_t0'], self.d / 'twin', self.d / 'o.sv', self.d / 'm.json')
        d = json.loads((self.d / 'm.json').read_text())['emission_delta']['col_h9']
        self.assertEqual(d['elements'], {f'e{k}': 1 for k in range(15)})
        self.assertEqual(set(d['pair_off'].values()), {1})
        self.assertEqual(len(d['pair_off']), 12)
        self.assertTrue((F.ROOT / d['schedule']).is_file())
        self.assertEqual(m['flop_bits'], 283 + 266 + 15 + 536)

    def refused(self, ports):
        base, mods = F.column_paths(F.COMPILER / 'col_h9_spec.json')
        r = F.twin('col_h9', ['u_t0', 'u_t0__payload'], self.d / 'mut', ports=ports, allow_partial=True, check=False)
        new, _ = F.column_paths(F.ROOT / r['spec'])
        with self.assertRaises(F.StageError) as cm:
            F.check_delta(base, new, mods)
        return str(cm.exception)

    def test_payload_omitted_refused(self):
        msg = self.refused({('u_t0', 'xa'), ('u_t0', 'xb'), ('u_t0', 'cc')})
        self.assertIn('incomplete cut', msg)
        self.assertIn('u_e13', msg)                                          # a BF front: x2 against go / x0

    def test_xb_cc_omitted_refused(self):
        self.assertIn('incomplete cut', self.refused({('u_t0', 'xa'), ('u_t0__payload', 'o')}))

    def test_cc_omitted_refused(self):
        self.assertIn('incomplete cut',
                      self.refused({('u_t0', 'xa'), ('u_t0', 'xb'), ('u_t0__payload', 'o')}))


if __name__ == '__main__':
    unittest.main()
