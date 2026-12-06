import subprocess, unittest
import gate_venv as G


class R:
    def __init__(self, rc): self.returncode = rc


class T(unittest.TestCase):
    def test_copies_from_a_donor_only_to_hosts_without_it(self):
        have = {"epyc8": True, "epyc9": False, "epyc13": False}
        calls = []
        def run(h, cmd, timeout=300):
            calls.append((h, cmd))
            if "import pytest, xdist" in cmd:
                return R(0 if have[h] else 1)
            if "tar -C" in cmd:                      # the copy, run on the donor
                target = cmd.split("ControlPath=none ")[1].split()[0]
                have[target] = True
                return R(0)
            return R(1)
        out = G.ensure(["epyc8", "epyc9", "epyc13"], run=run, log=lambda *_: None)
        self.assertEqual(out, [("epyc9", "copied from epyc8"), ("epyc13", "copied from epyc8")])
        self.assertTrue(all(c[0] == "epyc8" for c in calls if "tar -C" in c[1]))

    def test_no_donor_and_dry(self):
        run = lambda h, cmd, timeout=300: R(1)
        self.assertEqual(G.ensure(["a", "b"], run=run, log=lambda *_: None), [("a", "NO-DONOR"), ("b", "NO-DONOR")])
        have = {"a": 0, "b": 1}
        run2 = lambda h, cmd, timeout=300: R(have[h])
        self.assertEqual(G.ensure(["a", "b"], dry=True, run=run2, log=lambda *_: None), [("b", "would copy from a")])


if __name__ == "__main__":
    unittest.main()
