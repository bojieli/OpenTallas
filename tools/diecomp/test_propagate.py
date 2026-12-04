"""DIECOMP/T2: propagate.py on the S81 column representative fragment (lock mapping, declared word vs generated cut,
bench verdict patterns, out-of-date detection)."""
import argparse
import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import propagate as P  # noqa: E402

D = ROOT / 'physical/die_plan/s81/diecomp'
INP, EMPTY, PLUS1 = D / 'col_h9_r0_p4.input.json', D / 'e2/die_lock_empty.json', D / 'e2/die_lock_plus1.json'


class Propagate(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix='.diecomp_test_', dir=ROOT / 'results'))
        self.addCleanup(shutil.rmtree, self.d, True)

    def ctx(self, lock=PLUS1, inp=INP):
        return P.Ctx(argparse.Namespace(input=str(inp), lock=str(lock), out=str(self.d / 'out')))

    def test_lock_maps_to_one_dataflow_word(self):
        self.assertEqual(P.knobs(self.ctx(EMPTY)), {})
        self.assertEqual(P.knobs(self.ctx()), {'colword_t0': 1})

    def test_unmapped_or_second_stage_is_refused(self):
        for field, value in (('lag_scope', 'frame:col_h9:station:u_t9'), ('min_stages', 2), ('rate', 2)):
            c = self.ctx()
            next(iter(c.lock['entries'].values()))[field] = value
            self.assertRaises(P.Refused, P.knobs, c)

    def test_partial_declared_word_is_refused(self):
        j = json.loads(INP.read_text())
        j['dataflow'][0]['words'] = j['dataflow'][0]['words'][:3]          # x2 payload member omitted
        p = self.d / 'partial.input.json'
        p.write_text(json.dumps(j))
        c = self.ctx(inp=p)
        c.out.mkdir()
        with self.assertRaisesRegex(P.Refused, 'WORD-DIFFERS'):
            P.generate(c, P.knobs(c))

    def test_verdict_needs_a_real_result(self):
        m = json.loads(INP.read_text())['exact']['modes']
        self.assertEqual(P.verdict(m['lock'], 'stg', 'STAGE_LOCKSTEP PASS edges=1 compared_pins=2 mismatch_samples=0 quiet=0\n')[0], 'PASS')
        self.assertEqual(P.verdict(m['lock'], 'x', 'STAGE_LOCKSTEP FAIL edges=1 compared_pins=2 mismatch_samples=7 quiet=0\n')[0], 'FAIL')
        self.assertEqual(P.verdict(m['lock'], 'x', 'BUILD_FAILED x\n')[0], 'ERROR')
        two = ('SEAM_BENCH h9 base: FRAME_SET pass=1 fail=0 seam_mismatch_lines=0\nSEAM_EXIT stg 0\n'
               'SEAM_BENCH h9 base: FRAME_SET pass=0 fail=1 seam_mismatch_lines=0 PLAN_MISMATCH\nSEAM_EXIT stale 1\n')
        self.assertEqual(P.verdict(m['seam'], 'stg', two)[0], 'PASS')
        self.assertEqual(P.verdict(m['seam'], 'stale', two)[0], 'FAIL')
        self.assertEqual(P.verdict(m['seam'], 'stale', 'SEAM_BENCH h9 base: NO_RESULT\nSEAM_EXIT stale 1\n')[0], 'ERROR')

    def test_changed_lock_changes_the_recorded_hash(self):
        a, b = self.ctx(EMPTY), self.ctx()
        self.assertNotEqual(a.lock_sha, b.lock_sha)
        self.assertEqual(a.input_sha, b.input_sha)


if __name__ == '__main__':
    unittest.main()
