#!/usr/bin/env python3
"""KV-HG-RNSPLIT (K3 12-01): the hand-maintained ep plan variants must not fan one rn_q over the whole module.
Every reset site (async always block, .rn(...)/.rst_n(...) connection) has its own keep reset flop rn_q<k> fed by rst_n
(same latency as rn_q); rn_q itself only feeds the debug display."""
import re, pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
D = ROOT / 'rtl/qwen_sys/kv_plan_leaves_1023'
FILES = ['qkd_astk_ep_s_e.sv', 'qkd_astk_ep_s_head_e.sv']

class T(unittest.TestCase):
    def test_split(self):
        for f in FILES:
            t = (D / f).read_text()
            code = '\n'.join(l.split('//')[0] for l in t.split('\n'))
            self.assertIn('KV-HG-RNSPLIT', t, f)
            decl = re.findall(r'\(\* keep \*\) reg (rn_q\d+);\s*always @\(posedge ck\) \1 <= rst_n;', code)
            self.assertGreaterEqual(len(decl), 13, f)
            self.assertEqual(len(decl), len(set(decl)), f)
            used = set(re.findall(r'negedge (rn_q\d+)\)', code)) | set(re.findall(r'\.(?:rn|rst_n)\((rn_q\d+)\)', code))
            self.assertEqual(used, set(decl), f)
            self.assertNotRegex(code, r'\brn_q\b', f)
            # no direct load of the old module-wide net
            self.assertIsNone(re.search(r'negedge rn_q\)|\.(?:rn|rst_n)\(rn_q\)|if \(!rn_q\)', code), f)
            # every async block tests the same replica it is sensitive to
            for m in re.finditer(r'negedge (rn_q\d+)\)\s*if \(!(rn_q\d+)\)', code):
                self.assertEqual(m.group(1), m.group(2), f)

    def test_sq_split(self):
        for f in FILES:
            code = '\n'.join(l.split('//')[0] for l in (D / f).read_text().split('\n'))
            self.assertIn('KV-HG-SQSPLIT', (D / f).read_text(), f)
            self.assertNotRegex(code, r'\bsq_q\b', f)     # the single 5-bit sq_q fan-out is gone
            self.assertNotRegex(code, r'(?<![\w.])[SQ](?![\w(])', f)  # no module-wide S / Q wires left (declared copies are S<k>/Q<k>)
            self.assertGreaterEqual(len(re.findall(r'\(\* keep \*\) reg \[\d:0\] sq_q\d', code)), 8, f)
            self.assertIn('qsel_q', code, f)

if __name__ == '__main__':
    unittest.main()
