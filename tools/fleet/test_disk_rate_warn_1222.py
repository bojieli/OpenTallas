import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import disk_rate as D

GB = 1e9
T = 1_800_000_000


class Warn(unittest.TestCase):
    def test_warns_below_150_gb_once_per_hour_and_rearms(self):
        h = {}
        self.assertIn("DISK-WARN epyc8", D.warn_low(h, "epyc8|/s2", "epyc8", "/s2", 95 * GB, T))
        self.assertIsNone(D.warn_low(h, "epyc8|/s2", "epyc8", "/s2", 94 * GB, T + 600))      # inside the hour
        self.assertIsNotNone(D.warn_low(h, "epyc8|/s2", "epyc8", "/s2", 90 * GB, T + 3700))   # next hour
        h2 = {}
        self.assertIsNotNone(D.warn_low(h2, "k", "epyc8", "/s2", 95 * GB, T))
        self.assertIsNone(D.warn_low(h2, "k", "epyc8", "/s2", 200 * GB, T + 300))                      # recovered
        self.assertIsNotNone(D.warn_low(h2, "k", "epyc8", "/s2", 100 * GB, T + 600))                   # low again inside the hour: re-armed

    def test_no_warning_at_or_above_150_gb(self):
        self.assertIsNone(D.warn_low({}, "k", "epyc10", "/s2", 150 * GB, 0))
        self.assertIsNone(D.warn_low({}, "k", "epyc10", "/s2", 214 * GB, 0))

    def test_the_50_gb_floor_alert_is_unchanged(self):
        self.assertEqual(D.FLOOR_GB, 50.0)


if __name__ == "__main__":
    unittest.main()
