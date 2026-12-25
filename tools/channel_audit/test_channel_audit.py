import json, os, sys, subprocess, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arm_line, analyze
H = os.path.dirname(os.path.abspath(__file__))
def M(n, b, st='PLACED', m='ram', o='R0'): return {'n': n, 'm': m, 'o': o, 'st': st, 'b': b}
class T(unittest.TestCase):
    def test_row_gaps_rank_and_gap(self):
        rows = [{'b': [0, 0, 10, 1]}, {'b': [30, 0, 60, 1]}, {'b': [0, 1, 20, 2]}, {'b': [45, 1, 60, 2]}, {'b': [0, 2, 5, 3]}, {'b': [9, 2, 60, 3]}]
        g = analyze.row_gaps(rows, (0, 1))
        self.assertEqual([(x[0], x[3]) for x in g], [(20.0, 0), (25.0, 1)])   # R2 (idx 2) excluded
    def test_rows_claim_needs_rows(self):
        d = {'macros': [M('a', [0, 0, 50, 50]), M('b', [100, 0, 150, 50])]}
        s = arm_line.render('PVG_A (R0/R1 horizontal gaps)', d, 34.56, 'svc', '/x/4_1_cts.odb')
        self.assertIn('NOT MEASURED', s); self.assertNotIn('PASS', s)
    def test_rows_claim_extracted(self):
        d = {'macros': [M('a', [0, 0, 50, 50])], 'rows': [{'b': [0, 0, 10, 1]}, {'b': [50, 0, 90, 1]}, {'b': [0, 1, 10, 2]}, {'b': [80, 1, 90, 2]}]}
        s = arm_line.render('PVG_A (R0/R1 x)', d, 40, 'svc', '/x/o.odb')
        self.assertIn('40', s); self.assertIn('EXTRACTED', s); self.assertIn('PASS', s)
        s = arm_line.render('PVG_A (R0/R1 x)', d, 41, 'svc', '/x/o.odb'); self.assertIn('MISS', s)
    def test_unplaced_is_not_measured_without_plan_and_estimate_with(self):
        d = {'macros': [M('x_g_ln_0', [0, 0, 50, 50], st='NONE'), M('y_mem', [0, 0, 50, 50], st='NONE')]}
        self.assertIn('NOT MEASURED', arm_line.render('t', d, 20, 'leaf', 'o.odb'))
        txt = '-macro_name {x_g_ln_0} -location {0 0} -orientation R0 -macro_name {y_mem} -location {80 0} -orientation R0'
        s = arm_line.render('t', d, 20, 'leaf', 'o.odb', macro_place_text=txt)
        self.assertIn('ESTIMATE', s); self.assertIn('PASS-ESTIMATE', s); self.assertNotIn('EXTRACTED', s)
    def test_no_channel_is_not_pass(self):
        d = {'macros': [M('a', [0, 0, 50, 50]), M('b', [500, 500, 550, 550])]}
        s = arm_line.render('t', d, 20, 'leaf', 'o.odb'); self.assertIn('NOT MEASURED', s); self.assertNotIn('PASS', s)
    def test_leaf_extracted_miss(self):
        d = {'macros': [M('u_g_ln_0', [0, 0, 50, 50]), M('mem', [70, 0, 120, 50])]}
        s = arm_line.render('t', d, 30, 'leaf', 'o.odb'); self.assertIn('| 20 (', s); self.assertIn('MISS', s); self.assertIn('EXTRACTED', s)
    def test_poll_key_has_no_slash(self):
        arm = 'PVG_A (R0/R1 horizontal gaps claimed; whole-row min shown)'
        out = subprocess.check_output(['bash', '-c', "printf '%s' \"$1\" | tr -c 'A-Za-z0-9._-' '_'", 'x', arm]).decode()
        self.assertNotRegex(out, r'[/ ();]')
        self.assertIn("tr -c 'A-Za-z0-9._-' '_'", open(os.path.join(H, 'arm_poll.sh')).read())
    def test_real_pvg_json_if_present(self):
        p = os.environ.get('CHAN_AUDIT_SAMPLE')
        if not p: self.skipTest('no sample')
        print(arm_line.render('PVG_D', json.load(open(p)), 43.2, 'svc', 'x/4_1_cts.odb'))
if __name__ == '__main__': unittest.main()
