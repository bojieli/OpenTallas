import os, tempfile, unittest
import ot_fanout as F


class Fanout(unittest.TestCase):
    def mk(self):
        t = tempfile.mkdtemp()
        src = os.path.join(t, "src"); os.makedirs(src + "/a/b")
        for i in range(40):
            open(f"{src}/a/b/f{i}", "w").write("x" * (i * 100))
        open(src + "/top", "w").write("hello")
        os.symlink("top", src + "/lnk")
        return t, src

    def test_chunks_cover_all_once(self):
        files = [(i * 10, f"p{i}") for i in range(101)]
        cs = F.chunks(files, 7)
        self.assertEqual(sorted(p for c in cs for p in c), sorted(p for _, p in files))
        self.assertLessEqual(len(cs), 7)

    def test_roundtrip_local(self):
        t, src = self.mk()
        # same absolute path on a "remote" is impossible locally: use dst path alias via copying into a second root
        dst_root = os.path.join(t, "dst"); os.makedirs(dst_root)
        stage = os.path.join(dst_root, "stage")
        files = F.list_tree("local", src)
        self.assertEqual(len(files), 42)
        parts = F.chunks(files, 4)
        for i, c in enumerate(parts):
            lf = os.path.join(t, f"l{i}")
            open(lf, "w").write("\0".join(c) + "\0")
            r = F.run_on("local", F.pipe_cmd("local", "local", src, stage, lf))
            self.assertEqual(r.returncode, 0, r.stderr)
        got = F.list_tree("local", stage)
        self.assertEqual(got, files)
        pick = F.sample(files, 10)
        self.assertEqual(F.sums("local", src, pick), F.sums("local", stage, pick))

    def test_dry_and_skip(self):
        t, src = self.mk()
        rc, info = F.fanout("local", "local", src, streams=3, dry=True)
        self.assertEqual((rc, info["files"], sum(info["chunks"])), (0, 42, 42))
        rc, info = F.fanout("local", "local", src, streams=3)   # same path on same machine: identical -> skipped
        self.assertEqual(rc, 0); self.assertIn("skipped", info)

    def test_no_room(self):
        t, src = self.mk()
        import shutil
        shutil.rmtree(src + "/a")
        orig = F.list_tree
        calls = []
        def fake(host, path):
            calls.append(path)
            if len(calls) == 2:
                raise RuntimeError("dst missing")
            return orig(host, path)
        F.list_tree = fake
        try:
            rc, info = F.fanout("local", "local", src, streams=2, floor_gb=10**9)
        finally:
            F.list_tree = orig
        self.assertEqual(rc, 5)
        self.assertIn("no room", info["error"])


if __name__ == "__main__":
    unittest.main()
