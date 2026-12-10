"""R37-1210: spool_triage never sets aside a record whose AGIdock copy is done (state agi/meta, rtx-pro unverified)."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE
class AgiKeep(unittest.TestCase):
    def run_one(self, state):
        L = {'units': {'h:/x/a.odb': {'state': state, 'odb_sha': 's'}}}
        u = {'via': 'spool', 'spool': 'f1', 'host': 'h', 'odb': '/x/a.odb', 'record': 'r', 'signoff': 'SIGNED', 'spool_age_s': 10 ** 7}
        L['spool_retry'] = {'h:f1': {'at': 0, 'signoff': 'SIGNED'}}
        return AE.spool_triage(L, [u], now=10 ** 8, rows=[])
    def test_agi_and_meta_are_kept(self):
        for st in ('agi', 'meta'):
            keep, aside, drop = self.run_one(st)
            self.assertEqual((len(keep), aside), (1, {}), st)
    def test_other_state_is_still_set_aside(self):
        keep, aside, drop = self.run_one('failed')
        self.assertTrue(aside)
if __name__ == "__main__":
    unittest.main()
