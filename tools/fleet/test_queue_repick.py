import os, tempfile, unittest
import queue_repick as Q

A = ["python3", "/x/ot-run", "--mem", "10", "--hosts", "epyc13", "--no-spill", "--dir", "/d", "--", "bash", "-c", "echo $X"]


class T(unittest.TestCase):
    def test_new_argv_pins_target_wraps_and_keeps_command(self):
        n = Q.new_argv(A, "epyc7", "epyc13", "/d")
        i = n.index("--")
        self.assertEqual(n[:i], ["python3", "/x/ot-run", "--mem", "10", "--dir", "/d", "--hosts", "epyc7", "--no-spill"])
        self.assertIn("OT_REPICK_SRC=epyc13", n); self.assertIn("rsync", n[n.index("-c") + 1])
        self.assertEqual(n[-3:], ["bash", "-c", "echo $X"])             # the original command is the wrapper's "$@"
        self.assertEqual(n.count("--hosts"), 1)

    def test_wrapper_keeps_exit_status(self):
        import subprocess
        w = Q.wrap_cmd(["bash", "-c", "exit 7"], "nohost", "/nonexistent")
        r = subprocess.run(w, capture_output=True)
        self.assertEqual(r.returncode, 7)

    def test_choose_target(self):
        st = {"epyc7": dict(admits=30, waiters=0, refusing=False), "epyc10": dict(admits=170, waiters=0, refusing=False),
              "intel2": dict(admits=380, waiters=2, refusing=False), "epyc9": dict(admits=500, waiters=0, refusing=True)}
        self.assertEqual(Q.choose_target(st, "epyc13", 10), "epyc10")          # epyc7 has 30 < 10 + 24 ... 34
        self.assertEqual(Q.choose_target(st, "epyc10", 10), None)               # hub has waiters, epyc9 refuses, epyc7 too small
        self.assertIsNone(Q.choose_target(st, "epyc13", 300))

    def test_kill_switch(self):
        t = tempfile.mkdtemp(); p = t + "/repick.off"
        self.assertFalse(Q.kill_switch(p)); open(p, "w").close(); self.assertTrue(Q.kill_switch(p))


if __name__ == "__main__":
    unittest.main()
