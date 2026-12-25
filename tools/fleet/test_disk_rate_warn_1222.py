import json, os, sys, tempfile, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import disk_rate as D

GB = 1e9
T = 1_800_000_000
K = "epyc8|/s2"


def w(h, free, t):
    return D.warn_low(h, K, "epyc8", "/s2", free * GB, t)


class Warn(unittest.TestCase):
    def test_posts_on_each_crossing_150_100_75(self):
        h = {}
        self.assertIn("DISK-WARN epyc8", w(h, 140, T))
        self.assertIsNone(w(h, 130, T + 600))                 # same level
        self.assertIsNotNone(w(h, 95, T + 1200))              # crossed below 100
        self.assertIsNone(w(h, 90, T + 1800))
        self.assertIsNotNone(w(h, 70, T + 2400))              # crossed below 75
        self.assertIsNone(w(h, 60, T + 3000))

    def test_otherwise_at_most_once_a_day_not_hourly(self):
        h = {}
        self.assertIsNotNone(w(h, 95, T))
        self.assertIsNone(w(h, 94, T + 3700))                 # an hour later: silent
        self.assertIsNone(w(h, 94, T + 80000))
        self.assertIsNotNone(w(h, 94, T + 86500))             # a day later

    def test_recovery_rearms_and_fall_back_then_recross_posts(self):
        h = {}
        self.assertIsNotNone(w(h, 95, T))
        self.assertIsNone(w(h, 200, T + 300))                 # recovered
        self.assertIsNotNone(w(h, 100, T + 600))              # low again inside the day: re-armed
        h2 = {}
        w(h2, 70, T); w(h2, 120, T + 60)                      # rose to the 150 band, still low
        self.assertIsNotNone(w(h2, 90, T + 120))              # fell below 100 again: new crossing

    def test_no_warning_at_or_above_150_gb(self):
        self.assertIsNone(w({}, 150, 0))
        self.assertIsNone(w({}, 214, 0))

    def test_the_50_gb_floor_alert_is_unchanged(self):
        self.assertEqual(D.FLOOR_GB, 50.0)


class MainPath(unittest.TestCase):
    def run_main(self, free, now, post, hist):
        calls = []
        self.saved = []

        def fake_run(*a, **k):
            if not any('post.sh' in str(x) for x in a[0]):
                return mock.Mock(returncode=0, stdout='', stderr='')
            calls.append(a[0]); self.saved.append(json.load(open(hist)).get('warned', {}).get('epyc8|/srv/s2', {}).get('lvl'))
            return mock.Mock(returncode=0)
        with mock.patch.object(D, "HIST", hist), mock.patch.object(D, "HOSTS", ["epyc8"]), \
                mock.patch.object(D, "sample", lambda host: {"/srv/s2": free * GB}), \
                mock.patch.object(D.subprocess, "run", fake_run):
            D.main(post=post, now=now, pusher=lambda *a: None, clearer=lambda *a: None, stopper=lambda *a: "", holder=lambda *a: "", writers=lambda *a: "")
        return calls

    def test_main_posts_after_history_is_saved_and_not_with_post_false(self):
        with tempfile.TemporaryDirectory() as d:
            hist = os.path.join(d, "h.json")
            self.assertEqual(self.run_main(95, T, False, hist), [])                  # post=False: no post at all
            c = self.run_main(95, T + 60, True, hist)                                 # ... and it did NOT record the warning as sent: the real run still posts
            self.assertEqual(len(c), 1)
            self.assertEqual(self.run_main(95, T + 120, True, hist), [])             # now recorded: silent
            self.assertEqual(self.run_main(80, T + 180, True, hist), [])             # still inside 100..75, no new crossing
            c = self.run_main(60, T + 240, True, hist)                                # crossed below 75
            self.assertEqual(len(c), 1); self.assertIn("DISK-WARN", c[0][-1])
            self.assertEqual(self.saved, [3])                                         # the history was on disk when the post ran

    def test_now_zero_is_respected(self):
        with tempfile.TemporaryDirectory() as d:
            hist = os.path.join(d, "h.json")
            c = self.run_main(95, 0, True, hist)
            self.assertEqual(len(c), 1)                                                # first run at now=0 posts (was inert: 0 became time.time())
            self.assertEqual(json.load(open(hist))["warned"]["epyc8|/srv/s2"]["t"], 0)


if __name__ == "__main__":
    unittest.main()
