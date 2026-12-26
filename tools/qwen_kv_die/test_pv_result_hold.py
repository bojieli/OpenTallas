"""pv_result_hold: the hold time of a PV result word follows the lanes of the V result trunk (numbers of KV-HG's simulation on n30t5)."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools.qwen_kv_die import pv_result_hold as H

# added cycles per trunk on n30t5: pair 0 fails at 225 and passes at 230, pair 1 fails at 205 and passes at 210
ADDED = {(0, 0): 118, (0, 1): 98, (1, 0): 91, (1, 1): 90}


SEEN = (6, 12, 18, 24, 30, 36, 45)                      # 7 nodes per half, the last one of the trunk among them


def table(added, port='a', half_less=6, nodes=SEEN, src='b'):
    """half `half_less` & 1 is the shorter one: positive -> half 1, negative -> half 0"""
    out = []
    for (p, t), a in added.items():
        for q in (0, 1):
            less = abs(half_less) if q == (half_less > 0) else 0
            for i, n in enumerate(nodes):
                d = a - 10 * (len(nodes) - 1) - less if i == 0 else 10
                s = f'pvw_{p}__u_T{t}Q{q}_{n - 3}_r0.{src}'
                out.append(dict(sink=f'pvw_{p}__u_T{t}Q{q}_{n}_r0', members=[
                    dict(sink_port=port, source=s, asbuilt_stages=2, landed_stages=2 + d),
                    dict(sink_port='y', source=s, asbuilt_stages=3, landed_stages=900)]))
    return dict(landing=out)


def longer(bg, pair, trunk, half, node, d, **kw):
    """one more bit range of a node, d cycles longer than its others"""
    g = next(x for x in bg['landing'] if x['sink'] == f'pvw_{pair}__u_T{trunk}Q{half}_{node}_r0')
    m = next(x for x in g['members'] if x['sink_port'] == 'a')
    g['members'].insert(0, dict(m, landed_stages=m['landed_stages'] + d, **kw))
    return bg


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
        with self.assertRaisesRegex(ValueError, 'trunk 1 half 0 of pair 1: 0 nodes'):
            H.hold(table({k: v for k, v in ADDED.items() if k != (1, 1)}))
        with self.assertRaisesRegex(ValueError, 'PV_RESULT_HOLD'):
            H.hold(table(ADDED, port='b'))

    def test_renamed_nodes_stop(self):
        H.hold(table(ADDED, nodes=SEEN))
        with self.assertRaisesRegex(ValueError, r'trunk 0 half 0 of pair 0: 6 nodes in the table \[6, 12, 18, 24, 30, 36\]'):
            H.hold(table(ADDED, nodes=SEEN[:-1]))
        bg = table(ADDED)
        bg['landing'] = [x for x in bg['landing'] if x['sink'] != 'pvw_1__u_T0Q1_45_r0']        # one half of one trunk is enough
        with self.assertRaisesRegex(ValueError, 'trunk 0 half 1 of pair 1: 6 nodes'):
            H.hold(bg)

    def test_slowest_bit_of_every_node_counts(self):
        for n in SEEN:                                                                          # node 45 included
            self.assertEqual(H.hold(longer(table(ADDED), 0, 0, 0, n, 3)), {0: 233, 1: 210})
            self.assertEqual(H.hold(longer(table(ADDED), 1, 1, 0, n, 3)), {0: 230, 1: 213})     # pair 1, trunk 1

    def test_both_halves_count(self):
        self.assertEqual(H.hold(table(ADDED, half_less=-6)), {0: 230, 1: 210})                  # the longer half is half 1

    def test_only_the_trunk_neighbour_is_a_source(self):
        for kw in (dict(source='pvw_0__u_T0Q0_3_r0.y'), dict(source='pvw_0__u_T0Q1_3_r0.b'), dict(source='pvw_1__u_T0Q0_3_r0.b'), dict(sink_port='c')):
            self.assertEqual(H.hold(longer(table(ADDED), 0, 0, 0, 6, 50, **kw)), {0: 230, 1: 210})
        with self.assertRaisesRegex(ValueError, '0 nodes'):
            H.hold(table(ADDED, src='y'))


class Compile(unittest.TestCase):
    """the frame of the compile calls the check with its own lane table and its closest two services"""
    def frame(self, bg, closest):
        from tools.qwen_kv_die import kv_static_programme as C
        from tools.qwen_static_schedule import mu_calendar as MC

        class Reached(Exception):
            """the ownership roots come right after the check"""
        rec, cal = dict(closest=closest), (dict(H=1), [], [], None, None)
        with tempfile.TemporaryDirectory() as t, mock.patch.dict(os.environ), mock.patch.multiple(
                MC, kv_rows_from_image=mock.DEFAULT, kv_frame_search=lambda *a, **k: ((), None), kv_frame_of_record=lambda *a, **k: cal,
                kv_ownership_roots_mu=mock.Mock(side_effect=Reached)), mock.patch.object(C, 'controller_frame_check', lambda *a, **k: rec):
            os.environ.pop('OT_KV_BUS_GROUPS', None)
            if bg:
                f = Path(t) / 'bg.json'
                f.write_text(json.dumps(bg))
                os.environ['OT_KV_BUS_GROUPS'] = str(f)
            with self.assertRaises(Reached):
                C._mu_images([], [], ctl=dict(any=1))
        return rec

    def test_frame_is_checked(self):
        self.assertEqual(self.frame(table(ADDED), 238)['pv_result_hold'], dict(hold={'0': 230, '1': 210}, margin=8, closest_jobs=238))
        with self.assertRaisesRegex(ValueError, 'two V jobs 237 cycles apart'):
            self.frame(table(ADDED), 237)
        self.assertNotIn('pv_result_hold', self.frame(None, 237))          # historical compile without a lane table


if __name__ == '__main__':
    unittest.main()
