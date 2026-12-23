"""FLEET-FIX 12-23: ot_input_holder.py check = dead-man for the holder (epyc7 unprotected 12-17..12-23, intel2 dead since 12-16, nobody saw it)."""
import json, os, pathlib, sys, tempfile, time, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ot_input_holder as H


def state(pid, age, now):
    d = tempfile.mkdtemp()
    json.dump({"t": now - age, "pid": pid, "held": ["a"], "absent": []}, open(os.path.join(d, "status.json"), "w"))
    return d


class Deadman(unittest.TestCase):
    NOW = 1_800_000_000.0

    def test_alive_and_fresh_is_ok(self):
        ok, msg = H.check(state(os.getpid(), 20, self.NOW), now=self.NOW)
        self.assertTrue(ok, msg)

    def test_stale_status_is_dead_even_if_pid_lives(self):
        ok, msg = H.check(state(os.getpid(), 3600, self.NOW), now=self.NOW)
        self.assertFalse(ok); self.assertIn("HOLDER-DEAD", msg)

    def test_dead_pid_is_dead_even_if_status_fresh(self):
        ok, msg = H.check(state(2 ** 22 + 12345, 5, self.NOW), now=self.NOW)
        self.assertFalse(ok); self.assertIn("DEAD", msg)

    def test_missing_status_is_dead(self):
        ok, msg = H.check(tempfile.mkdtemp(), now=self.NOW)
        self.assertFalse(ok); self.assertIn("no readable status.json", msg)

    def test_restart_runs_the_unit_only_when_dead(self):
        calls = []
        H.check(state(os.getpid(), 20, self.NOW), now=self.NOW, restart=True, runner=lambda c: calls.append(c) or 0)
        self.assertEqual(calls, [])
        ok, msg = H.check(state(2 ** 22 + 1, 20, self.NOW), now=self.NOW, restart=True, runner=lambda c: calls.append(c) or 0)
        self.assertEqual(calls, [["systemctl", "--user", "start", "ot-input-holder.service"]])
        self.assertIn("restart rc=0", msg)


if __name__ == "__main__":
    unittest.main()
