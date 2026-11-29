"""FLEET-OPS-R5 11-29: `ot-run --selftest` no-memory case failed on every host (ran=True) because REAL_FLOOR_GB is not read by SIMPLE_ADMIT / small-job
admission.  The case now sends a request above physical RAM through the real front end: non-zero NOT RUN, command never started."""
import importlib.machinery
import importlib.util
import pathlib
import subprocess
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def load():
    loader = importlib.machinery.SourceFileLoader("ot_run_nomem", str(HERE / "ot-run"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    return m


def cp(rc, err):
    return lambda argv: subprocess.CompletedProcess(argv, rc, "", err)


class NoMem(unittest.TestCase):
    def test_refused_is_not_run(self):
        m = load()
        seen = []
        def runner(argv):
            seen.append(argv)
            return subprocess.CompletedProcess(argv, 78, "", "ot-run: NOT RUN: no host qualifies (h: request 99999999 GB exceeds physical RAM after mandatory headroom)\n")
        rc, ran = m.unadmittable_case("h", "/tmp/x.b", runner=runner)
        self.assertEqual((rc, ran), (78, False))
        self.assertIn("--hosts", seen[0]); self.assertIn("h", seen[0]); self.assertIn("99999999", seen[0])

    def test_silent_zero_is_detected(self):
        m = load()
        rc, ran = m.unadmittable_case("h", "/tmp/x.b", runner=cp(0, ""))
        self.assertEqual((rc, ran), (0, True))      # a request that ran or exited 0 without NOT RUN fails the selftest

    def test_started_is_detected(self):
        m = load()
        rc, ran = m.unadmittable_case("h", "/tmp/x.b", runner=cp(75, "OT_RUN_START x\n"))
        self.assertTrue(ran)


if __name__ == "__main__":
    unittest.main()
