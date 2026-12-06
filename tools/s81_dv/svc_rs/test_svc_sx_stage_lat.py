import copy, sys, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import svc_rs_embed as E
import svc_sx_stage_lat as S
from test_svc_sched_lat import table


class T(unittest.TestCase):
    def test_gather_depth_equals_link_extra(self):
        """lat-table route == --link-extra route (what sx_bench.sh builds): same role words and offsets for every slice"""
        for x in (1, 2, 3):
            a = E.roles(E.balanced(0, 15), E.NODE, 1, 5, x, None)
            b = E.roles(E.balanced(0, 15), E.NODE, 1, 5, 0, S.bump(table(), xg=x))
            self.assertEqual(E.sx_words(E.svh(a, 'sx_role')), E.sx_words(E.svh(b, 'sx_role')))
            self.assertEqual(a['t_root'], b['t_root'])
            self.assertEqual({s: r.get('off') for s, r in a['roles'].items()}, {s: r.get('off') for s, r in b['roles'].items()})

    def test_scatter_depth_moves_no_gather_offset(self):
        base = E.roles(E.balanced(0, 15), E.NODE, 1, 5, 0, table())
        sc = E.roles(E.balanced(0, 15), E.NODE, 1, 5, 0, S.bump(table(), xs=4))
        self.assertEqual(E.svh(base, 'sx_role'), E.svh(sc, 'sx_role'))          # the sx role ROM does not depend on scatter depth

    def test_only_sx_classes_and_not_twice(self):
        t = table(); u = S.bump(copy.deepcopy(t), 2, 3)
        self.assertEqual(u['edges']['dn'], t['edges']['dn']); self.assertEqual(u['edges']['up'], t['edges']['up'])
        self.assertTrue(all(e['delta'] == 2 for e in u['edges']['gather'].values()))
        self.assertTrue(all(e['delta'] == 3 for e in u['edges']['scatter'].values()))
        with self.assertRaises(SystemExit):
            S.bump(u, 1, 1)


if __name__ == "__main__":
    unittest.main()
