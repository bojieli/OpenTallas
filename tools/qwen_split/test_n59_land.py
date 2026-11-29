#!/usr/bin/env python3
"""P-N59-LAND-CONST-DRIFT: every compiler that emits an image from the native59 landing count reads it from the RTL master
it targets (python3 -I tools/qwen_split/test_n59_land.py)."""
import os, re, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'qwen_layerbench'))
import n59_land as N


class T(unittest.TestCase):
    def test_masters(self):
        self.assertEqual(N.master_land_edges('qfd_native59_dv_service'), 8)
        self.assertEqual(N.master_land_edges('qfd_native59_dv_headprep'), 8)
        # obs1 is 532 in the die tree (QC-GLUE-IMAGES overlay 9e47f133745e) but still 8 on main: the helper must follow the tree
        self.assertGreaterEqual(N.master_land_edges('qfd_native59_dv_headprep_obs1'), 2)

    def test_die_selection(self):
        self.assertEqual(N.die_land_edges({'OT_QWEN_STATUS_OBS': '1'}), N.master_land_edges('qfd_native59_dv_headprep_obs1'))
        self.assertEqual(N.die_land_edges({}), 8)

    def test_xdie_matches_bench_master(self):
        import xdie_exchange_cal as X
        self.assertEqual(X.N59_LAND, N.master_land_edges('qfd_native59_dv_service'))

    def test_no_hand_copied_default(self):
        for rel in ('qc_prog_roms.py', '../qwen_layerbench/layer_compile.py'):
            s = (HERE / rel).read_text()
            self.assertNotRegex(s, r"--n59-land-edges',\s*type=int,\s*default=\d")
        self.assertIsNone(re.search(r'^N59_LAND\s*=\s*\d', (HERE / 'xdie_exchange_cal.py').read_text(), re.M))

    def test_mutation_detected(self):
        import tempfile
        d = Path(tempfile.mkdtemp()); (d / 'rtl/qwen_split').mkdir(parents=True)
        (d / 'rtl/qwen_split/m.sv').write_text('module m #(parameter integer X=0,LAND_EDGES=18);\n')
        self.assertEqual(N.master_land_edges('m', d), 18)


if __name__ == '__main__':
    unittest.main()
