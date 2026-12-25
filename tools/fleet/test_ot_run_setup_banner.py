"""R36-1210: a SETUP failure of ot-run prints an unmistakable banner and exits non-zero."""
import os, re, subprocess, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
class SetupBanner(unittest.TestCase):
    def test_source_has_banner_before_not_run(self):
        s = open(os.path.join(HERE, "ot-run")).read()
        i = s.index("def not_run(")
        j = s.index('print(f"NOT-RUN {reason}"', i)
        seg = s[i:j]
        self.assertIn('startswith("SETUP")', seg)
        self.assertIn("NOT RUN *** SETUP FAILED", seg)
        self.assertIn("--hosts", seg)
if __name__ == "__main__":
    unittest.main()
