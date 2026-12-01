"""ot-tmpfs-clean: idle, unused top-level tmpfs dirs go; recent, in-use and protected ones stay"""
import importlib.machinery, importlib.util, os, pathlib, subprocess, tempfile, time, unittest

P = str(pathlib.Path(__file__).with_name("ot-tmpfs-clean"))
loader = importlib.machinery.SourceFileLoader("ot_tmpfs_clean", P)
M = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_tmpfs_clean", loader))
loader.exec_module(M)


def mk(root, name, age_h, size=2048):
    d = os.path.join(root, name); os.makedirs(os.path.join(d, "sub"))
    f = os.path.join(d, "sub", "data"); open(f, "wb").write(b"x" * size)
    t = time.time() - age_h * 3600
    for p in (f, os.path.join(d, "sub"), d):
        os.utime(p, (t, t))
    return d


class Clean(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()

    def test_idle_dir_is_a_candidate_recent_and_protected_are_not(self):
        mk(self.root, "rm57", 40); mk(self.root, "recent", 2); mk(self.root, "systemd-private-abc", 99); mk(self.root, ".X11-unix", 99)
        open(os.path.join(self.root, "loosefile"), "w").write("x")
        names = [os.path.basename(p) for p, _ in M.candidates([self.root], time.time(), 24 * 3600)]
        self.assertEqual(names, ["rm57"])

    def test_a_fresh_file_deep_inside_keeps_the_dir(self):
        d = mk(self.root, "busy", 40)
        open(os.path.join(d, "sub", "new"), "w").write("y")                       # written now
        self.assertEqual(M.candidates([self.root], time.time(), 24 * 3600), [])

    def test_in_use_by_cwd_or_open_file(self):
        d = mk(self.root, "held", 40)
        p = subprocess.Popen(["sleep", "30"], cwd=os.path.join(d, "sub"))
        try:
            self.assertTrue(M.in_use(d))
        finally:
            p.kill(); p.wait()
        self.assertFalse(M.in_use(d))
        fh = open(os.path.join(d, "sub", "data"), "rb")
        try:
            self.assertTrue(M.in_use(d))
        finally:
            fh.close()

    def test_run_removes_only_the_idle_unused_dir(self):
        a, b = mk(self.root, "old", 50), mk(self.root, "new", 1)
        M.LOG = os.path.join(self.root, "log.txt")
        M.main(["--root", self.root])
        self.assertFalse(os.path.exists(a)); self.assertTrue(os.path.exists(b))
        self.assertIn("REMOVED", open(M.LOG).read())

    def test_dry_run_removes_nothing(self):
        a = mk(self.root, "old", 50)
        M.main(["--dry-run", "--root", self.root])
        self.assertTrue(os.path.exists(a))


    def test_path_named_in_a_waiter_command_line_or_a_unit_is_kept(self):
        d = mk(self.root, "queued", 50)
        p = subprocess.Popen(["python3", "-c", "import time; time.sleep(30)", d])                                    # stands in for an ot-heavy waiter naming the dir
        time.sleep(0.2)
        try:
            self.assertTrue(M.in_use(d))
        finally:
            p.kill(); p.wait()
        units = tempfile.mkdtemp()
        open(os.path.join(units, "job.service"), "w").write(f"[Service]\nExecStart=/bin/true {d}\n")
        self.assertTrue(M.named_in_units(d, dirs=(units,)))
        self.assertFalse(M.named_in_units("/nonexistent/zzz", dirs=(units,)))

    def _pyt(self):
        tmp = tempfile.mkdtemp(); u = os.path.join(tmp, "pytest-of-bob"); os.makedirs(u)
        for n, age in (("pytest-1", 20), ("pytest-2", 8), ("pytest-3", 1), ("garbage-ab12", 9), ("garbage-new", 0.1), ("keepme", 99)):
            mk(u, n, age)
        os.symlink(os.path.join(u, "pytest-1"), os.path.join(u, "pytest-current"))
        mk(tmp, "other-old", 99)                                                  # a non-pytest /tmp dir: never touched
        return tmp, u

    def test_pytest_old_sessions_and_garbage_go_new_and_other_stay(self):
        tmp, u = self._pyt()
        M.LOG = os.path.join(self.root, "log.txt")
        M.main(["--root", self.root, "--pytest-tmp", tmp])
        self.assertEqual(sorted(os.listdir(u)), ["garbage-new", "keepme", "pytest-3", "pytest-current"])
        self.assertTrue(os.path.isdir(os.path.join(tmp, "other-old")))
        self.assertIn("pytest-2", open(M.LOG).read())

    def test_pytest_dir_used_by_a_process_is_protected(self):
        tmp, u = self._pyt()
        M.LOG = os.path.join(self.root, "log.txt")
        p = subprocess.Popen(["sleep", "30"], cwd=os.path.join(u, "pytest-1", "sub"))
        try:
            M.main(["--root", self.root, "--pytest-tmp", tmp])
        finally:
            p.kill(); p.wait()
        self.assertTrue(os.path.isdir(os.path.join(u, "pytest-1")))
        self.assertFalse(os.path.exists(os.path.join(u, "pytest-2")))

    def test_pytest_dry_run_and_root_flag_alone_touch_nothing(self):
        tmp, u = self._pyt()
        M.main(["--dry-run", "--root", self.root, "--pytest-tmp", tmp])
        self.assertTrue(os.path.isdir(os.path.join(u, "pytest-1")))
        M.main(["--root", self.root])                                             # --root without --pytest-tmp: pytest pass off (never the real /tmp)
        self.assertTrue(os.path.isdir(os.path.join(u, "pytest-1")))

    def test_pytest_age_threshold(self):
        tmp, u = self._pyt()
        names = sorted(os.path.basename(p) for p, _ in M.pytest_candidates(tmp, time.time(), 6 * 3600))
        self.assertEqual(names, ["garbage-ab12", "pytest-1", "pytest-2"])


if __name__ == "__main__":
    unittest.main()
