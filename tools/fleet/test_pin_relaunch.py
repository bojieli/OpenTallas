import unittest
import pin_relaunch as R

A = ["python3", "/x/ot-run", "--mem", "48", "--hosts", "epyc9", "--no-spill", "--dir", "/d", "--", "bash", "-c", "x --hosts y"]


class T(unittest.TestCase):
    def test_unpinned_keeps_command_after_dashes(self):
        n = R.unpinned(A)
        self.assertEqual(n, ["python3", "/x/ot-run", "--mem", "48", "--dir", "/d", "--", "bash", "-c", "x --hosts y"])

    def test_opt(self):
        self.assertEqual(R.opt(A, "--hosts"), "epyc9")
        self.assertEqual(R.opt(A, "--dir"), "/d")
        self.assertEqual(R.opt(A, "--nothing"), "")

    def test_candidate(self):
        c = dict(argv=A, pdet=True, fd1="/x/log")
        self.assertEqual(R.candidate(c, {"epyc9", "epyc7"}), (True, "ok"))
        self.assertFalse(R.candidate(c, {"epyc9"})[0])
        self.assertFalse(R.candidate(dict(c, pdet=False), {"a", "b"})[0])
        self.assertFalse(R.candidate(dict(c, fd1="pipe:[1]"), {"a", "b"})[0])
        self.assertFalse(R.candidate(dict(c, argv=A[:4] + ["--hosts", "a,b", "--", "x"]), {"a", "b"})[0])
        self.assertFalse(R.candidate(dict(c, argv=["p", "ot-run", "--mem", "1", "--", "x"]), {"a", "b"})[0])


if __name__ == "__main__":
    unittest.main()
