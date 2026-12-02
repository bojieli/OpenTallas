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


if __name__ == "__main__":
    unittest.main()
