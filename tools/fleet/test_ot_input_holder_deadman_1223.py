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
        ok, msg = H.check(state(os.getpid(), 3600, self.NOW), now=self.NOW, procs=[])
        self.assertFalse(ok); self.assertIn("HOLDER-DEAD", msg)

    def test_dead_pid_is_dead_even_if_status_fresh(self):
        ok, msg = H.check(state(2 ** 22 + 12345, 5, self.NOW), now=self.NOW, procs=[])
        self.assertFalse(ok); self.assertIn("DEAD", msg)

    def test_missing_status_is_dead(self):
        ok, msg = H.check(tempfile.mkdtemp(), now=self.NOW, procs=[])
        self.assertFalse(ok); self.assertIn("no readable status.json", msg)

    def test_restart_runs_the_unit_only_when_dead(self):
        calls = []
        H.check(state(os.getpid(), 20, self.NOW), now=self.NOW, restart=True, runner=lambda c: calls.append(c) or 0, procs=[])
        self.assertEqual(calls, [])
        ok, msg = H.check(state(2 ** 22 + 1, 20, self.NOW), now=self.NOW, restart=True, runner=lambda c: calls.append(c) or 0, procs=[])
        self.assertEqual(calls, [["systemctl", "--user", "start", "ot-input-holder.service"]])
        self.assertIn("restart rc=0", msg)

    def test_running_holder_process_gives_stale_and_no_restart(self):
        calls = []
        ok, msg = H.check(state(2 ** 22 + 1, 9999, self.NOW), now=self.NOW, restart=True, runner=lambda c: calls.append(c) or 0, procs=[4321])
        self.assertFalse(ok); self.assertIn("HOLDER-STALE", msg); self.assertIn("4321", msg); self.assertEqual(calls, [])

    def test_holder_procs_scans_proc(self):
        d = tempfile.mkdtemp()
        for pid, cmd in ((7001, b"/usr/bin/python3\0-I\0/x/ot_input_holder.py\0hold\0"), (7002, b"/usr/bin/python3\0/x/ot_input_holder.py\0status\0"), (7003, b"sleep\0hold\0")):
            os.makedirs(os.path.join(d, str(pid))); open(os.path.join(d, str(pid), "cmdline"), "wb").write(cmd)
        self.assertEqual(H.holder_procs(d), [7001])


if __name__ == "__main__":
    unittest.main()
