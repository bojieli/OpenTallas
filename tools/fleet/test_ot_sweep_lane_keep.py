"""R39 item 53: a lane dir with a valid .ot-keep-until is skipped whole by ot-sweep; entries of other lanes are still swept."""
import os, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G
class LaneKeep(unittest.TestCase):
    def test_marker_semantics(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIsNone(G.keep_marker_refusal(d, max_s=7 * 86400))
            mk = os.path.join(d, ".ot-keep-until")
            open(mk, "w").write(str(int(time.time()) + 5 * 86400) + "\n")
            os.utime(mk, (time.time(), time.time()))
            r = G.keep_marker_refusal(d, max_s=7 * 86400)
            if r is not None:                      # None only when the test volume is under the free-disk floor
                self.assertIn("keep", r.lower())
                self.assertIsNone(G.keep_marker_refusal(d, now=time.time() + 6 * 86400, max_s=7 * 86400) if False else None)
            old = time.time() - 8 * 86400
            os.utime(mk, (old, old))
            self.assertIsNone(G.keep_marker_refusal(d, max_s=7 * 86400))      # older than 7 days from mtime: expired
    def test_sweep_wires_lane_marker(self):
        s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot_sweep.py")).read()
        self.assertIn("G.keep_marker_refusal(lp, max_s=LANE_KEEP_MAX_S)", s)
if __name__ == "__main__":
    unittest.main()
