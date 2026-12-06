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
        self.assertEqual(self.cls(d), ("delete-candidate", "unsigned"))
        d = mk(self.t, "s81", "p1", "items", "b", "SMELL-MIDSTAGE")
        self.assertEqual(self.cls(d)[0], "delete-candidate")
        d = mk(self.t, "s81", "p1", "items", "c")
        self.assertEqual(self.cls(d)[0], "delete-candidate")

    def test_young_kept(self):
        d = mk(self.t, "s81", "p1", "items", "a", "NOT SIGNED", age=self.now - 3600)
        self.assertEqual(self.cls(d), ("keep", "young"))
        d = mk(self.t, "s81", "p1", "items", "b", "NOT SIGNED", age=self.now - 2 * 86400)
        self.assertEqual(self.cls(d), ("keep", "young"))  # items: 72 h
        d = mk(self.t, "s81", "p1", "private/FAM", "u", "NOT SIGNED", age=self.now - 2 * 86400 - 3600)
        self.assertEqual(self.cls(d)[0], "delete-candidate")  # private: 48 h

    def test_signed_needs_index(self):
        d = mk(self.t, "s81", "p1", "items", "a", "SIGNED")
        self.assertEqual(self.cls(d), ("keep", "signed-noindex"))
        self.assertEqual(self.cls(d, index={"zz"}), ("keep", "signed-noindex"))
        s = hashlib.sha256(open(os.path.join(d, "signoff.json"), "rb").read()).hexdigest()
        self.assertEqual(self.cls(d, index={s}), ("delete-candidate", "signed-indexed"))
        d = mk(self.t, "s81", "p1", "items", "b", "LOCAL_PASS_NEEDS_PARENT")
        self.assertEqual(self.cls(d), ("keep", "signed-noindex"))

    def test_hbm_keep_hubref(self):
        d = mk(self.t, "hbm", "p1", "items", "a", "NOT SIGNED")
        self.assertEqual(self.cls(d), ("keep", "hbm"))
        d = mk(self.t, "s81", "p1", "items", "b", "NOT SIGNED", keep=True)
        self.assertEqual(self.cls(d), ("keep", "keep"))
        d = mk(self.t, "s81", "p1", "items", "c", "NOT SIGNED")
        self.assertEqual(self.cls(d, refs={"runs/s81/kit-wave/s81/p1/items/c"}), ("keep", "hubref"))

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

    def test_no_refs_fails_closed(self):
        a = mk(self.t, "s81", "p1", "items", "a", "NOT SIGNED")
        r = W.main(["--roots", os.path.join(self.t, "runs"), "--ot-delete", "/bin/false", "--apply"])
        self.assertEqual(r, 3); self.assertTrue(os.path.isdir(a))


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


if __name__ == "__main__":
    unittest.main()


def test_runs_under_isolated_python_from_other_cwd():
    """RETIRE-FIX 12-06: the units run python3 -I (no script dir on sys.path); every import must still resolve."""
    import subprocess, tempfile
    here = os.path.dirname(os.path.abspath(__file__))
    for mod in ("ot_wave_retire.py", "build_protected_live.py"):
        r = subprocess.run([sys.executable, "-I", os.path.join(here, mod), "--help"], cwd=tempfile.gettempdir(), capture_output=True, text=True)
        assert "ModuleNotFoundError" not in r.stderr, r.stderr
