import os, tempfile, unittest
import fleet_util as U

SAR = """Linux 6 (h) 12/06/26 _x86_64_ (96 CPU)

07:00:00        CPU     %user     %nice   %system   %iowait    %steal     %idle
07:10:00        all     40.00      0.00     10.00      0.00      0.00     50.00
07:20:00        all     60.00      0.00     10.00      0.00      0.00     30.00
Average:        all     50.00      0.00     10.00      0.00      0.00     40.00
"""


class Util(unittest.TestCase):
    def test_cpu_mean(self):
        self.assertAlmostEqual(U.cpu_mean(SAR), 60.0)       # (50 + 70) / 2; the Average line is not a sample
        self.assertIsNone(U.cpu_mean(""))

    def test_flag_needs_two_consecutive(self):
        r = lambda *v: [{"fleet": x} for x in v]
        self.assertFalse(U.flag(r(90, 60)))
        self.assertTrue(U.flag(r(90, 60, 65)))
        self.assertFalse(U.flag(r(60, 65, 71)))
        self.assertFalse(U.flag(r(60, None)))

    def test_hourly_flag_file_and_daily(self):
        t = tempfile.mkdtemp(); U.L = t
        cpu = lambda v: {h: v for h in U.BUILD + [U.HUB]}
        U.hourly(cpu=cpu(95), waiters=3, now=1796560000)
        self.assertFalse(os.path.exists(t + "/FLEET-UTIL-FLAG.txt"))
        U.hourly(cpu=cpu(50), waiters=0, now=1796563600)
        self.assertFalse(os.path.exists(t + "/FLEET-UTIL-FLAG.txt"))
        U.hourly(cpu=cpu(40), waiters=0, now=1796567200)
        self.assertTrue(os.path.exists(t + "/FLEET-UTIL-FLAG.txt"))
        U.hourly(cpu=cpu(99), waiters=5, now=1796570800)          # recovered -> flag cleared
        self.assertFalse(os.path.exists(t + "/FLEET-UTIL-FLAG.txt"))
        line = U.daily("2026-12-06")
        self.assertIn("build-fleet CPU", line); self.assertIn("hours <70%: 2", line)
        self.assertEqual(U.waiters_total("a waiters 4:280 GB | b waiters 23:486 GB"), 27)


if __name__ == "__main__":
    unittest.main()
