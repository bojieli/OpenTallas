import hashlib, importlib.util, json, os, shutil, subprocess, tempfile, unittest
import importlib.machinery
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-tree-replicate")
if not os.path.exists(_p):
    _p += ".py"
spec = importlib.util.spec_from_loader("otr", importlib.machinery.SourceFileLoader("otr", _p))
otr = importlib.util.module_from_spec(spec); spec.loader.exec_module(otr)
PATH = "/srv/x/claude/kw45/tree"


def mk(root, manifest=True, extra=b""):
    os.makedirs(root + "/rtl/sub")
    files = {}
    for i in range(5):
        p = f"rtl/sub/f{i}.v"; data = (b"x%d" % i) * 100 + extra
        open(os.path.join(root, p), "wb").write(data); files[p] = hashlib.sha256(data).hexdigest()
    os.link(root + "/rtl/sub/f0.v", root + "/rtl/hl.v")
    if manifest:
        json.dump({"files": files, "manifest_hash": "abc123", "version": 1}, open(root + "/.src-manifest.json", "w"))
    for d, ds, fs in os.walk(root, topdown=False):
        for f in fs:
            os.chmod(os.path.join(d, f), 0o444)
        os.chmod(d, 0o555)


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.A, self.B = "local:" + self.t + "/A", "local:" + self.t + "/B"
        os.makedirs(self.t + "/A" + os.path.dirname(PATH)); os.makedirs(self.t + "/B" + os.path.dirname(PATH))
        self.a, self.b = self.t + "/A" + PATH, self.t + "/B" + PATH
        self.log = []

    def tearDown(self):
        for d, ds, fs in os.walk(self.t):
            os.chmod(d, 0o755)
        shutil.rmtree(self.t, ignore_errors=True)

    def rep(self, floor=0):
        return otr.replicate(self.A, self.B, PATH, floor, 200, False, self.log.append)

    def _holders(self, stage):
        out = []
        for p in os.listdir("/proc"):
            if p.isdigit():
                try:
                    if os.readlink("/proc/%s/cwd" % p) == stage:
                        out.append(int(p))
                except OSError:
                    pass
        return out

    def test_a_running_process_holds_the_stage_dir_from_mkdir_to_the_rename(self):
        """#307 review finding 1: the delete guard's holder scan must see the partial between rsync exit, the digest check and the rename"""
        mk(self.a)
        seen = {}
        real = otr.py_on

        def spy(host, script, *args):
            if args and ".replicating-" in str(args[0]):
                seen.setdefault("n", []).append(len(self._holders(str(args[0]))))
            return real(host, script, *args)
        otr.py_on = spy
        try:
            self.assertEqual(self.rep(), 0, self.log)
        finally:
            otr.py_on = real
        self.assertTrue(seen.get("n"), "the stage dir was never digested")
        self.assertTrue(all(n >= 1 for n in seen["n"]), seen)         # held at every check of the partial
        self.assertEqual(self._holders(self.b), [])                    # and released when the tool is done

    def test_the_holder_is_up_before_the_first_rsync_starts(self):
        mk(self.a)
        seen = []
        real = otr.rsync_cmd

        def spy(src_host, dst_host, src, st):
            seen.append(len(self._holders(otr.hp(dst_host, st))))
            return real(src_host, dst_host, src, st)
        otr.rsync_cmd = spy
        try:
            self.assertEqual(self.rep(), 0, self.log)
        finally:
            otr.rsync_cmd = real
        self.assertEqual(seen, [1])

    def test_the_holder_is_released_when_replicate_raises(self):
        mk(self.a)
        real = otr.py_on
        calls = []

        def boom(host, script, *args):
            calls.append(args)
            if len(calls) >= 3:                                         # src digest, dst-exists check passed, now the stage digest
                raise ValueError("boom")
            return real(host, script, *args)
        otr.py_on = boom
        try:
            with self.assertRaises(ValueError):
                self.rep()
        finally:
            otr.py_on = real
        self.assertEqual(self._holders(self.b + ".replicating-%d" % os.getpid()), [])

    def test_a_holder_that_cannot_start_stops_the_copy_loudly(self):
        mk(self.a)
        real = otr.hold_stage

        def nope(host, stage, wait_s=10.0):
            raise otr.HolderError("no cat today")
        otr.hold_stage = nope
        try:
            self.assertEqual(self.rep(), 4)
        finally:
            otr.hold_stage = real
        self.assertTrue(any("HOLDER-FAIL" in m for m in self.log), self.log)
        self.assertFalse(os.path.exists(self.b))                      # nothing was copied

    def test_the_remote_holder_uses_keepalive_and_batch_mode(self):
        seen = []
        real = otr.subprocess.Popen

        def fake(argv, **kw):
            seen.append(argv)
            raise OSError("no ssh in the test")
        otr.subprocess.Popen = fake
        try:
            with self.assertRaises(otr.HolderError):
                otr.hold_stage("epyc99", "/srv/x/claude/k/tree.replicating-1")
        finally:
            otr.subprocess.Popen = real
        argv = seen[0]
        self.assertEqual(argv[0], "ssh")
        for o in ("BatchMode=yes", "ServerAliveInterval=15", "ServerAliveCountMax=3"):
            self.assertIn(o, argv)
        self.assertTrue(argv[-1].endswith("exec cat"))

    def test_a_holder_that_never_shows_up_in_the_stage_dir_raises(self):
        real = otr._holder_cwd_ok
        otr._holder_cwd_ok = lambda host, stage: False
        os.makedirs(self.t + "/stg")
        try:
            with self.assertRaises(otr.HolderError):
                otr.hold_stage("local", self.t + "/stg", wait_s=0.6)
        finally:
            otr._holder_cwd_ok = real
        self.assertEqual(self._holders(self.t + "/stg"), [])          # and the cat it started is gone

    def test_hold_stage_raises_when_the_stage_dir_is_missing(self):
        with self.assertRaises(otr.HolderError):
            otr.hold_stage("local", self.t + "/does/not/exist", wait_s=1.0)

    def test_the_holder_is_released_when_rsync_fails(self):
        mk(self.a)
        stage = []
        real = otr.rsync_cmd

        def bad(src_host, dst_host, src, st):
            stage.append(otr.hp(dst_host, st))
            return "local", "false"
        otr.rsync_cmd = bad
        try:
            self.assertEqual(self.rep(), 4)
        finally:
            otr.rsync_cmd = real
        self.assertEqual(self._holders(stage[0]), [])

    def test_copy_sealed_receipt_and_skip(self):
        mk(self.a)
        self.assertEqual(self.rep(), 0, self.log)
        self.assertFalse(os.stat(self.b).st_mode & 0o222)            # still sealed
        self.assertEqual(os.stat(self.b + "/rtl/hl.v").st_ino, os.stat(self.b + "/rtl/sub/f0.v").st_ino)  # hard link kept
        rec = json.load(open(self.b + ".replica.json"))
        self.assertEqual((rec["sha"], rec["verified_files"], rec["src_host"]), ("abc123", 7, self.A))
        self.assertFalse(os.path.exists(self.b + "/.replica.json"))  # receipt next to, not inside
        self.log.clear()
        self.assertEqual(self.rep(), 0)
        self.assertTrue(any("IDENTICAL" in l for l in self.log))

    def test_no_room(self):
        mk(self.a, manifest=False)
        self.assertEqual(self.rep(floor=10**9), 5, self.log)
        self.assertFalse(os.path.exists(self.b))

    def test_existing_differs_not_overwritten(self):
        mk(self.a); mk(self.b, manifest=False, extra=b"z")
        self.assertEqual(self.rep(), 3, self.log)

    def test_detects_corrupt_copy(self):
        mk(self.a)
        real = otr.rsync_cmd
        def bad(sh_, dh_, src, stage):  # a runner that corrupts one file after copying
            h, c = real(sh_, dh_, src, stage)
            d = otr.hp(dh_, stage)
            return h, c + f"; chmod -R u+w {d}; echo corrupt > {d}/rtl/sub/f1.v"
        otr.rsync_cmd = bad
        try:
            self.assertEqual(self.rep(), 4, self.log)
        finally:
            otr.rsync_cmd = real
        self.assertFalse(os.path.exists(self.b))


if __name__ == "__main__":
    unittest.main()
