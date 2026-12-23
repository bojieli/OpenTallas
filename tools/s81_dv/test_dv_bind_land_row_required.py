"""dv_bind: a landing without a land-plan row stops the bind (it used to get K 1 silently and skip every E check)."""
import inspect
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dv_bind as B  # noqa: E402

ROWS = {'a': {'E': 5, 'K': 5}, 'b': {'E': 2}, 'c': {'K': 3}}


class LandRowRequired(unittest.TestCase):
    def test_all_rows_present_passes(self):
        self.assertEqual(B.land_rows_required(['a', 'b', 'c'], ROWS), [])

    def test_missing_row_is_an_error(self):
        with self.assertRaises(SystemExit) as cm:
            B.land_rows_required(['a', 'q_E_l0'], ROWS)
        self.assertIn('q_E_l0', str(cm.exception))

    def test_row_without_E_and_K_is_an_error(self):
        with self.assertRaises(SystemExit):
            B.land_rows_required(['x'], {'x': {'master': 'dsfd_dvland_276'}})

    def test_no_plan_at_all_is_an_error(self):
        with self.assertRaises(SystemExit):
            B.land_rows_required(['a'], {})

    def test_opt_out_only_by_name(self):
        self.assertEqual(B.land_rows_required(['a', 'q_E_l0'], ROWS, ['q_E_l0']), ['q_E_l0'])
        with self.assertRaises(SystemExit):
            B.land_rows_required(['a', 'q_E_l0', 'q_W_l0'], ROWS, ['q_E_l0'])
        with self.assertRaises(SystemExit):
            B.land_rows_required(['q_E_l0'], ROWS, ['*'])        # no wildcard

    def test_emit_calls_the_check_before_the_landing_loop(self):
        src = inspect.getsource(B.emit)
        self.assertIn('land_rows_required(', src)
        self.assertLess(src.index('land_rows_required('), src.index('for j, (n, nm, b, *ad) in enumerate(landings)'))
        self.assertIn('placeholder_k1', inspect.signature(B.emit).parameters)


if __name__ == '__main__':
    unittest.main()
