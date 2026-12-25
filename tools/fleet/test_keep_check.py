import os, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import keep_check as K
class KC(unittest.TestCase):
    def test_wrong_level_marker_reported(self):
        with tempfile.TemporaryDirectory() as d:
            e = os.path.join(d, "lane", "entry", "sub"); os.makedirs(e)
            open(os.path.join(e, ".ot-keep-until"), "w").write(str(int(time.time()) + 3600) + "\n")
            import io, contextlib
            b = io.StringIO()
            with contextlib.redirect_stdout(b):
                rc = K.main(["--root", d, "--markers"])
            self.assertEqual(rc, 1)
            self.assertIn("WRONG-LEVEL", b.getvalue())
    def test_right_level_not_reported(self):
        with tempfile.TemporaryDirectory() as d:
            e = os.path.join(d, "lane", "entry"); os.makedirs(e)
            open(os.path.join(e, ".ot-keep-until"), "w").write(str(int(time.time()) + 3600) + "\n")
            self.assertEqual(K.main(["--root", d, "--markers"]), 0)
if __name__ == "__main__":
    unittest.main()
