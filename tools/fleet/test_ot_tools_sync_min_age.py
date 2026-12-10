"""R37-1210: ot-tools-sync prune never removes a snapshot younger than 48 h (kits and chains pin to their rt)."""
import os, re, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
class MinAge(unittest.TestCase):
    def test_prune_keeps_young_snapshots(self):
        s = open(os.path.join(HERE, "ot-tools-sync")).read()
        self.assertRegex(s, r'RT_MIN_AGE_S = float\(os.environ.get\("OT_RT_MIN_AGE_H", "48"\)\)')
        i = s.index("def _prune_snapshots_locked")
        seg = s[i:i + 1600]
        self.assertIn("RT_MIN_AGE_S", seg)
        self.assertIn("st_mtime < RT_MIN_AGE_S", seg)
if __name__ == "__main__":
    unittest.main()
