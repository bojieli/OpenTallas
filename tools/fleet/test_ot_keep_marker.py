"""R34-1209: .ot-keep-until marker honored by the guard and the sweep (bounded, never blocks a nearly full disk)."""
import os, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G


class KeepMarker(unittest.TestCase):
    def mk(self, root, text=None, age=0):
        t = os.path.join(root, "a", "b", "c", "d", "result")
        os.makedirs(t)
        if text is not None:
            m = os.path.join(t, G.KEEP_MARK)
            open(m, "w").write(text)
            if age:
                os.utime(m, (time.time() - age, time.time() - age))
        return t

    def test_valid_marker_refuses(self):
        with tempfile.TemporaryDirectory() as r:
            t = self.mk(r, "%d owner exports tonight\n" % (time.time() + 3600))
            self.assertIn("keep marker", G.keep_marker_refusal(t) or "")

    def test_expired_or_absent_or_garbage_allows(self):
        with tempfile.TemporaryDirectory() as r:
            self.assertIsNone(G.keep_marker_refusal(self.mk(r)))
        with tempfile.TemporaryDirectory() as r:
            self.assertIsNone(G.keep_marker_refusal(self.mk(r, "%d\n" % (time.time() - 5))))
        with tempfile.TemporaryDirectory() as r:
            self.assertIsNone(G.keep_marker_refusal(self.mk(r, "not-a-number\n")))

    def test_capped_at_48h_from_mtime(self):
        with tempfile.TemporaryDirectory() as r:
            t = self.mk(r, "%d\n" % (time.time() + 99 * 86400), age=49 * 3600)
            self.assertIsNone(G.keep_marker_refusal(t))

    def test_disk_floor_ignores_marker(self):
        with tempfile.TemporaryDirectory() as r:
            t = self.mk(r, "%d\n" % (time.time() + 3600))
            old = G.KEEP_DISK_FLOOR_GB
            G.KEEP_DISK_FLOOR_GB = 10 ** 9
            try:
                self.assertIsNone(G.keep_marker_refusal(t))
            finally:
                G.KEEP_DISK_FLOOR_GB = old

    def test_marker_wins_on_a_nearly_full_but_not_empty_disk(self):
        # OPS-LANE 12-14: 125-152 GB free (epyc7/epyc8 at 87-98 % used) must NOT void a valid marker; only < 20 GB does
        import types
        with tempfile.TemporaryDirectory() as r:
            t = self.mk(r, "%d\n" % (time.time() + 3600))
            real = G.os.statvfs
            try:
                G.os.statvfs = lambda p: types.SimpleNamespace(f_bavail=125 * 2**30 // 4096, f_frsize=4096)
                self.assertIn("keep marker", G.keep_marker_refusal(t) or "")
                G.os.statvfs = lambda p: types.SimpleNamespace(f_bavail=10 * 2**30 // 4096, f_frsize=4096)
                self.assertIsNone(G.keep_marker_refusal(t))
            finally:
                G.os.statvfs = real


if __name__ == "__main__":
    unittest.main()
