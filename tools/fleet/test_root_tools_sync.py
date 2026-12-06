import os, pathlib, subprocess, tempfile, unittest

SH = str(pathlib.Path(__file__).with_name("root_tools_sync.sh"))


class RootSync(unittest.TestCase):
    def mk(self, body="#!/bin/bash\necho new\n"):
        t = tempfile.mkdtemp(); rt = t + "/rt"; os.makedirs(rt + "/aaa/tools/fleet"); os.symlink(rt + "/aaa", rt + "/current")
        open(rt + "/aaa/tools/fleet/ot-heavy", "w").write(body)
        return t, rt

    def run_sync(self, t, rt, *a):
        env = dict(os.environ, RT_ROOT=rt, DEST_PREFIX=t + "/root", SRC_OWNER="", LOG=t + "/log")
        return subprocess.run(["bash", SH, *a], capture_output=True, text=True, env=env)

    def test_install_backup_and_idempotent(self):
        t, rt = self.mk()
        os.makedirs(t + "/root/usr/local/bin"); open(t + "/root/usr/local/bin/ot-heavy", "w").write("old\n")
        r = self.run_sync(t, rt, "--dry"); self.assertIn("DRY install", r.stdout)
        self.assertEqual(open(t + "/root/usr/local/bin/ot-heavy").read(), "old\n")
        r = self.run_sync(t, rt); self.assertIn("installed", r.stdout, r.stderr)
        self.assertEqual(open(t + "/root/usr/local/bin/ot-heavy").read(), "#!/bin/bash\necho new\n")
        self.assertTrue([f for f in os.listdir(t + "/root/usr/local/bin") if f.startswith("ot-heavy.bak-")])
        self.assertNotIn("installed", self.run_sync(t, rt).stdout)          # same sha: nothing to do

    def test_refuses_bad_syntax_and_outside_root(self):
        t, rt = self.mk("#!/bin/bash\nif then\n")
        r = self.run_sync(t, rt); self.assertIn("fails bash -n", r.stdout); self.assertEqual(r.returncode, 4)
        self.assertFalse(os.path.exists(t + "/root/usr/local/bin/ot-heavy"))
        other = tempfile.mkdtemp(); os.symlink(other, other + "/current")
        r = subprocess.run(["bash", SH], capture_output=True, text=True, env=dict(os.environ, RT_ROOT=rt, CUR=other + "/current", DEST_PREFIX=t, SRC_OWNER=""))
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
