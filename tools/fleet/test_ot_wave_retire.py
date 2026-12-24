import hashlib, json, os, sys, tempfile, time, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_wave_retire as W

OLD = time.time() - 30 * 86400


def mk(root, die, plan, kind, name, verdict=None, age=OLD, keep=False):
    d = os.path.join(root, "runs", die, "kit-wave", die, plan, *kind.split("/"), name)
    os.makedirs(os.path.join(d, "logs"))
    open(os.path.join(d, "logs", "x"), "w").write("x")
    paths = [d, os.path.join(d, "logs")]
    if verdict is not None:
        p = os.path.join(d, "signoff.json")
        json.dump({"verdict": verdict}, open(p, "w"))
        paths.append(p)
    if keep:
        open(os.path.join(d, ".keep"), "w").close()
    for p in paths:
        os.utime(p, (age, age))
    return d


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.now = time.time()

    def cls(self, d, index=(), refs=()):
        return W.classify(d, set(index), set(refs), self.now)

    def test_unsigned_old_deleted(self):
        d = mk(self.t, "s81", "p1", "items", "a", "NOT SIGNED")
        self.assertEqual(self.cls(d), ("delete-candidate", "running-only"))
        d = mk(self.t, "s81", "p1", "items", "b", "SMELL-MIDSTAGE")
        self.assertEqual(self.cls(d)[0], "delete-candidate")
        d = mk(self.t, "s81", "p1", "items", "c")
        self.assertEqual(self.cls(d)[0], "delete-candidate")

    def test_no_hold_back_rule(self):
        # OWNER 12-06: only a running process / container protects (checked by ot-delete); hbm, .keep, hubref, young, signed all go
        # (TOOLFIX 12-23: .keep is honoured again by pre_delete, see class K; classify itself still decides nothing)
        for kind, kw in (("hbm", {}), ("s81", {"keep": True})):
            d = mk(self.t, kind, "p1", "items", "k" + kind, "SIGNED", **kw)
            self.assertEqual(self.cls(d, refs={"x"})[0], "delete-candidate")
        d = mk(self.t, "s81", "p1", "items", "y", "NOT SIGNED", age=self.now - 60)
        self.assertEqual(self.cls(d)[0], "delete-candidate")

    def test_candidates_and_run(self):
        a = mk(self.t, "s81", "p1", "items", "a", "NOT SIGNED")
        b = mk(self.t, "s81", "p1", "private/FAM", "u")
        fake = os.path.join(self.t, "fake-delete")
        open(fake, "w").write("import sys,shutil\nif '--dry' in sys.argv: sys.exit(0)\nshutil.rmtree(sys.argv[-1])\n")
        refs = os.path.join(self.t, "refs"); open(refs, "w").write("other\n")
        log = os.path.join(self.t, "log")
        r = W.main(["--roots", os.path.join(self.t, "runs"), "--refs", refs, "--ot-delete", fake, "--log", log])
        self.assertEqual(r, 0); self.assertTrue(os.path.isdir(a))  # dry run
        W.main(["--roots", os.path.join(self.t, "runs"), "--refs", refs, "--ot-delete", fake, "--log", log, "--apply"])
        self.assertFalse(os.path.exists(a)); self.assertFalse(os.path.exists(b))


class R(unittest.TestCase):
    def test_emit_refs_exact_and_filters(self):
        hc = tempfile.mkdtemp()
        for d in ("lanes/posts", "lanes/handoff", "autopilot/private_specs"):
            os.makedirs(os.path.join(hc, d))
        item = "kw43-wave-1109n/runs/s81/kit-wave/s81/p1/items/a"
        w = lambda rel, txt, age=0: (open(os.path.join(hc, rel), "w").write(txt), os.utime(os.path.join(hc, rel), (time.time() - age, time.time() - age)))
        w("lanes/posts/X.md", "see " + item + "/gen/x done\n")
        w("lanes/posts/OLD.md", "kw43-wave-1109n/runs/s81/kit-wave/s81/p1/items/old\n", age=3 * 86400)
        w("lanes/CENSUS.tsv", "x\n")
        w("lanes/posts/TYPE-STATUS.md", "kw43-wave-1109n/runs/s81/kit-wave/s81/p1/items/census\n")
        w("lanes/posts/BIG.md", "\n".join("kw43-wave-1109n/runs/s81/kit-wave/s81/p1/items/b%d" % i for i in range(250)))
        w("autopilot/private_specs/spec.json", "kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/P/private/FAM/u1/logs\n")
        got = W.emit_refs(hc)
        self.assertEqual(got, sorted([item, "kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/P/private/FAM/u1"]))


def fake_delete(t):
    f = os.path.join(t, "fake-delete")
    open(f, "w").write("import sys,shutil\nif '--dry' in sys.argv: sys.exit(0)\nshutil.rmtree(sys.argv[-1])\n")
    return f


def odb(d, name, data):
    p = os.path.join(d, "gen", name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(data)
    return hashlib.sha256(data).hexdigest()


class K(unittest.TestCase):
    """TOOLFIX 12-23 (COORD): .keep in folder / parent up to the lane root / child; odb sha256 manifest before removal; counted unit needs sha equality."""
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.fd = fake_delete(self.t)
        self.log = os.path.join(self.t, "log")
        self.man = self.log + ".manifest.jsonl"

    def go(self, shas=(), apply=True):
        sf = os.path.join(self.t, "shas")
        open(sf, "w").write("".join(s + "  file\n" for s in shas))
        a = ["--roots", os.path.join(self.t, "runs"), "--ot-delete", self.fd, "--log", self.log, "--archive-shas", sf]
        W.main(a + (["--apply"] if apply else []))

    def test_keep_in_folder_child_and_parent(self):
        d1 = mk(self.t, "s81", "p4", "items", "own", "NOT SIGNED", keep=True)
        d2 = mk(self.t, "s81", "p2", "items", "child", "NOT SIGNED")
        os.makedirs(os.path.join(d2, "deep/er")); open(os.path.join(d2, "deep/er/.keep"), "w").close()
        d3 = mk(self.t, "s81", "p3", "items", "par", "NOT SIGNED")
        open(os.path.join(os.path.dirname(os.path.dirname(d3)), ".keep"), "w").close()      # in .../p1, above items/
        d4 = mk(self.t, "s81", "p3", "private/FAM", "free", "NOT SIGNED")
        self.go()
        for d in (d1, d2, d3):
            self.assertTrue(os.path.isdir(d), d)
        # d4 sits under p3 too: kept by the parent marker
        self.assertTrue(os.path.isdir(d4))
        d5 = mk(self.t, "s81", "p5", "items", "free", "NOT SIGNED")      # control: an unmarked sibling plan goes
        self.go()
        self.assertFalse(os.path.exists(d5))

    def test_unmarked_goes_and_manifest_has_odb_sha(self):
        d = mk(self.t, "s81", "p1", "items", "u", "NOT SIGNED")
        h = odb(d, "x.odb", b"abc")
        self.go()
        self.assertFalse(os.path.exists(d))
        rec = [json.loads(l) for l in open(self.man)]
        self.assertEqual(rec[0]["path"], d)
        self.assertEqual(rec[0]["odb_sha256"], {"gen/x.odb": h})

    def test_manifest_written_before_removal(self):
        d = mk(self.t, "s81", "p1", "items", "u", "NOT SIGNED")
        odb(d, "x.odb", b"abc")
        f = os.path.join(self.t, "fake2")
        open(f, "w").write("import sys,shutil,os\nif '--dry' in sys.argv: sys.exit(0)\n"
                           "assert os.path.getsize(%r) > 0, 'manifest empty at removal'\nshutil.rmtree(sys.argv[-1])\n" % self.man)
        self.fd = f
        self.go()
        self.assertFalse(os.path.exists(d))

    def test_counted_needs_archive_sha_not_size(self):
        d = mk(self.t, "s81", "p1", "items", "c", "SIGNED")
        h = odb(d, "x.odb", b"abc")
        other = hashlib.sha256(b"abd").hexdigest()          # same size, other content
        self.go(shas=[other]); self.assertTrue(os.path.isdir(d))
        self.go(shas=[]); self.assertTrue(os.path.isdir(d))
        self.go(shas=[h]); self.assertFalse(os.path.exists(d))

    def test_counted_without_odb_and_unwritable_manifest_kept(self):
        d = mk(self.t, "s81", "p1", "items", "c", "LOCAL_PASS")
        self.go(shas=["x"]); self.assertTrue(os.path.isdir(d))
        u = mk(self.t, "s81", "p1", "items", "u", "NOT SIGNED")
        self.man = os.path.join(self.t, "nodir", "m"); self.log = os.path.join(self.t, "log")
        W.main(["--roots", os.path.join(self.t, "runs"), "--ot-delete", self.fd, "--log", self.log, "--manifest", self.man, "--apply"])
        self.assertTrue(os.path.isdir(u))

    def test_keep_x_marker_above_folder_directory_and_dangling_symlink(self):
        d1 = mk(self.t, "s81", "q1", "items", "a", "NOT SIGNED")
        open(os.path.join(os.path.dirname(os.path.dirname(d1)), ".keep_x"), "w").close()          # .keep_x in the plan dir above items/
        d2 = mk(self.t, "s81", "q2", "items", "b", "NOT SIGNED")
        os.makedirs(os.path.join(d2, ".keep"))                                                   # a directory named .keep in the folder
        d3 = mk(self.t, "s81", "q3", "items", "c", "NOT SIGNED")
        os.symlink("/nonexistent/target", os.path.join(d3, ".keep"))                              # dangling symlink in the folder
        d4 = mk(self.t, "s81", "q4", "items", "d", "NOT SIGNED")
        os.symlink("/nonexistent/target", os.path.join(os.path.dirname(os.path.dirname(d4)), ".keep"))   # dangling symlink in a parent
        d5 = mk(self.t, "s81", "q5", "items", "e", "NOT SIGNED")
        os.makedirs(os.path.join(d5, "sub", ".keep_dir"))                                         # directory below
        d6 = mk(self.t, "s81", "q6", "items", "free", "NOT SIGNED")
        self.go()
        for d in (d1, d2, d3, d4, d5):
            self.assertTrue(os.path.isdir(d), d)
        self.assertFalse(os.path.exists(d6))

    def test_lane_root_scan_stops_at_the_lane_root(self):
        lane = os.path.join(self.t, "kw9-wave-x")
        d1 = mk(lane, "s81", "p1", "items", "a", "NOT SIGNED")
        d2 = mk(lane, "s81", "p2", "items", "b", "NOT SIGNED")
        open(os.path.join(lane, ".keep"), "w").close()                      # at the lane root: keeps everything under it
        self.go_roots([os.path.join(lane, "runs")])
        self.assertTrue(os.path.isdir(d1) and os.path.isdir(d2))
        os.remove(os.path.join(lane, ".keep"))
        open(os.path.join(self.t, ".keep"), "w").close()                    # ABOVE the lane root: not in scope
        self.go_roots([os.path.join(lane, "runs")])
        self.assertFalse(os.path.exists(d1) or os.path.exists(d2))

    def go_roots(self, roots):
        W.main(["--roots", ",".join(roots), "--ot-delete", self.fd, "--log", self.log, "--apply"])

    def test_corrupt_or_unreadable_signoff_keeps(self):
        for i, (name, body) in enumerate((("signoff.json", '{"verdict": "SIGN'), ("SIGNOFF.json", '{"verdict": "SIGN'),
                                          ("signoff_x.json", "[1, 2]"), ("Signoff.JSON", '{"verdict": 3}'), ("signoff.json", ""))):
            d = mk(self.t, "s81", "c%d" % i, "items", "x", None)
            open(os.path.join(d, name), "w").write(body)
            self.go()
            self.assertTrue(os.path.isdir(d), (name, body))
        u = mk(self.t, "s81", "ok", "items", "x", "NOT SIGNED")             # a readable NOT SIGNED unit still goes
        self.go()
        self.assertFalse(os.path.exists(u))

    def test_capital_SIGNOFF_counts_as_counted(self):
        d = mk(self.t, "s81", "cap", "items", "x", None)
        json.dump({"verdict": "SIGNED"}, open(os.path.join(d, "SIGNOFF.json"), "w"))
        h = odb(d, "x.odb", b"abc")
        self.go(shas=[]); self.assertTrue(os.path.isdir(d))
        self.go(shas=[h]); self.assertFalse(os.path.exists(d))

    def test_two_signoff_files_every_file_is_read(self):
        # first (sorted) file corrupt, second SIGNED with an unlisted odb: kept either way; first fine NOT SIGNED, second SIGNED: counted -> needs the sha
        d = mk(self.t, "s81", "ts1", "items", "x", None)
        open(os.path.join(d, "signoff_a.json"), "w").write('{"verdict": "SIGN')
        json.dump({"verdict": "SIGNED"}, open(os.path.join(d, "signoff_b.json"), "w"))
        h = odb(d, "x.odb", b"abc")
        self.go(shas=[h]); self.assertTrue(os.path.isdir(d))            # the corrupt first file keeps it even though the odb is listed
        e = mk(self.t, "s81", "ts2", "items", "x", None)
        json.dump({"verdict": "NOT SIGNED"}, open(os.path.join(e, "signoff_a.json"), "w"))
        json.dump({"verdict": "SIGNED"}, open(os.path.join(e, "signoff_b.json"), "w"))
        he = odb(e, "y.odb", b"zzz")
        self.go(shas=[]); self.assertTrue(os.path.isdir(e))            # second file SIGNED counts the unit: odb not listed -> kept
        self.go(shas=[he]); self.assertFalse(os.path.exists(e))

    def test_two_databases_only_one_listed_keeps(self):
        d = mk(self.t, "s81", "two", "items", "x", "SIGNED")
        h1 = odb(d, "a.odb", b"aaa"); h2 = odb(d, "b.odb", b"bbb")
        self.go(shas=[h1]); self.assertTrue(os.path.isdir(d))
        self.go(shas=[h2]); self.assertTrue(os.path.isdir(d))
        self.go(shas=[h1, h2]); self.assertFalse(os.path.exists(d))

    def test_routed_odb_without_archive_copy_is_kept_and_listed_uncounted_too(self):
        # COORD 12-23: 5_route / 6_1_fill / 6_final without an archive sha never go, counted or not; other odbs of uncounted units still go
        for i, name in enumerate(("5_route.odb", "6_1_fill.odb", "6_final.odb")):
            d = mk(self.t, "s81", "r%d" % i, "items", "u", "NOT SIGNED")
            h = odb(d, "out/" + name, b"routed" + name.encode())
            self.go(shas=[]); self.assertTrue(os.path.isdir(d), name)
            rec = [r for r in map(json.loads, open(self.log)) if "path" in r and "kept" in r]
            self.assertTrue(any(r["path"] == d and r["kept"].startswith("routed-odb-no-archive-copy:") for r in rec), name)
            self.go(shas=[h]); self.assertFalse(os.path.exists(d), name)         # archived copy present: goes
        c = mk(self.t, "s81", "rc", "items", "u", "SIGNED")
        odb(c, "out/6_final.odb", b"counted-routed")
        self.go(shas=[]); self.assertTrue(os.path.isdir(c))
        o = mk(self.t, "s81", "ro", "items", "u", "NOT SIGNED")
        odb(o, "out/other.odb", b"not routed")                                   # control: an uncounted non-routed odb is not covered by this rule
        self.go(shas=[]); self.assertFalse(os.path.exists(o))

    def test_dry_run_deletes_nothing_and_apply_needs_manifest(self):
        d = mk(self.t, "s81", "p1", "items", "u", "NOT SIGNED")
        self.go(apply=False); self.assertTrue(os.path.isdir(d)); self.assertFalse(os.path.exists(self.man))
        self.assertEqual(W.main(["--roots", os.path.join(self.t, "runs"), "--ot-delete", self.fd, "--apply"]), 2)


if __name__ == "__main__":
    unittest.main()


def test_runs_under_isolated_python_from_other_cwd():
    """RETIRE-FIX 12-06: the units run python3 -I (no script dir on sys.path); every import must still resolve."""
    import subprocess, tempfile
    here = os.path.dirname(os.path.abspath(__file__))
    for mod in ("ot_wave_retire.py", "build_protected_live.py"):
        r = subprocess.run([sys.executable, "-I", os.path.join(here, mod), "--help"], cwd=tempfile.gettempdir(), capture_output=True, text=True)
        assert "ModuleNotFoundError" not in r.stderr, r.stderr
