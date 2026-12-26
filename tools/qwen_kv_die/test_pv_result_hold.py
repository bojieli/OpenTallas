"""pv_result_hold: the hold time of a PV result word follows the lanes of the V result trunk (numbers of KV-HG's simulation on n30t5)."""
import unittest

from tools.qwen_kv_die import pv_result_hold as H

# added cycles per trunk on n30t5: pair 0 fails at 225 and passes at 230, pair 1 fails at 205 and passes at 210
ADDED = {(0, 0): 118, (0, 1): 98, (1, 0): 91, (1, 1): 90}


def table(added, port='a', half_less=6):
    out = []
    for (p, t), a in added.items():
        for q in (0, 1):
            for n, d in ((6, a - 40), (24, 40 - (half_less if q else 0))):
                out.append(dict(sink=f'pvw_{p}__u_T{t}Q{q}_{n}_r0', members=[
                    dict(sink_port=port, source=f'pvw_{p}__u_T{t}Q{q}_{n - 3}_r0.b', asbuilt_stages=2, landed_stages=2 + d),
                    dict(sink_port='y', source=f'pvw_{p}__u_T{t}Q{q}_{n - 3}_r0.b', asbuilt_stages=3, landed_stages=900)]))
    return dict(landing=out)


class T(unittest.TestCase):
    def test_simulated_limits(self):
        self.assertEqual(H.hold(table(ADDED)), {0: 230, 1: 210})

    def test_each_trunk_counts(self):
        self.assertEqual(H.hold(table({**ADDED, (0, 1): 120}))[0], 240)

    def test_close_jobs_stop(self):
        bg = table(ADDED)
        self.assertEqual(H.check(bg, 3232)['hold'], {'0': 230, '1': 210})
        H.check(bg, 238)
        with self.assertRaisesRegex(ValueError, 'PV_RESULT_HOLD'):
            H.check(bg, 237)

    def test_longer_lanes_raise_the_limit(self):
        with self.assertRaisesRegex(ValueError, 'need 239'):
            H.check(table({**ADDED, (0, 0): 119}), 238)

    def test_missing_trunk_is_named(self):
        with self.assertRaisesRegex(ValueError, 'trunk 1 of pair 1'):
            H.hold(table({k: v for k, v in ADDED.items() if k != (1, 1)}))
        with self.assertRaisesRegex(ValueError, 'PV_RESULT_HOLD'):
            H.hold(table(ADDED, port='b'))


if __name__ == '__main__':
    unittest.main()
