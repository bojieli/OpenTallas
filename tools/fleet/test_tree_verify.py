import json, os, stat, tempfile, unittest
import tree_verify as V


def mk(root, files):
    for rel, c in files.items():
        p = os.path.join(root, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(c)
    json.dump({"files": {r: "x" for r in files}}, open(os.path.join(root, ".src-manifest.json"), "w"))


class TV(unittest.TestCase):
    def test_scan_and_donor(self):
        t = tempfile.mkdtemp()
        full, dmg = os.path.join(t, "a/claude/tree"), os.path.join(t, "b/claude/tree")
        files = {"rtl/x.v": "1", "results/attempt_1/g.gr": "2", "results/attempt_1/h.log": "3"}
        mk(full, files); mk(dmg, files)
        os.remove(dmg + "/results/attempt_1/g.gr"); os.remove(dmg + "/results/attempt_1/h.log")
        sc = {"A": V.scan("local", [t + "/a/claude"]), "B": V.scan("local", [t + "/b/claude"])}
        self.assertEqual(sc["A"][full], [])
        self.assertEqual(sorted(sc["B"][dmg]), ["results/attempt_1/g.gr", "results/attempt_1/h.log"])
        self.assertEqual(V.pick_donor(full, {"A": {full: []}, "B": {full: ["x"]}}, "B"), "A")
        self.assertIsNone(V.pick_donor(full, {"B": {full: ["x"]}}, "B"))

    def test_restore_function(self):
        t = tempfile.mkdtemp()
        tree = os.path.join(t, "claude/tree")
        mk(tree, {"rtl/x.v": "1", "results/a/g.gr": "22", "results/a/h.log": "333"})
        snap = tempfile.mkdtemp()
        import shutil; shutil.copytree(tree, snap + "/t")
        for f in ("results/a/g.gr", "results/a/h.log"): os.remove(os.path.join(tree, f))
        os.chmod(tree + "/results/a", 0o555)
        # donor == host == "local" with the same path: put the files back from the snapshot via a path-rewriting tar (the function copies donor:tree -> host:tree)
        orig = V.sh
        sd = snap + "/t"
        def fake(host, cmd, inp=None, timeout=3000):
            if host == "D":
                cmd = cmd.replace(f"tar -C {tree} --null", f"tar -C {sd} --null").replace(f"cd {tree}", f"cd {sd}")
                host = "local"
            return orig(host, cmd, inp, timeout)
        V.sh = fake
        try:
            ok, sha = V.restore(tree, ["results/a/g.gr", "results/a/h.log"], "D", "local")
        finally:
            V.sh = orig
        self.assertTrue(ok)
        self.assertEqual(open(tree + "/results/a/g.gr").read(), "22")
        self.assertTrue(sha)
        self.assertEqual(stat.S_IMODE(os.stat(tree + "/results/a").st_mode), stat.S_IMODE(os.stat(sd + "/results/a").st_mode))   # sealed mode put back


if __name__ == "__main__":
    unittest.main()


class Required(unittest.TestCase):
    def test_required_file_restored_from_donor(self):
        import hashlib
        t = tempfile.mkdtemp(); f = t + "/ref/kit_env_provenance.json"
        os.makedirs(t + "/ref"); open(f, "w").write("{}")
        sha = hashlib.sha256(b"{}").hexdigest()
        lst = t + "/req.tsv"; open(lst, "w").write(f"{sha}\t{f}\nbad\tline\n")
        self.assertEqual(V.required_files(lst), [(sha, f)])
        self.assertEqual(V.check_required(["local"], [(sha, f)], log=lambda *_: None), [])          # present with the right sha: nothing to do
        os.remove(f)
        r = V.check_required(["local"], [(sha, f)], dry=True, log=lambda *_: None)
        self.assertEqual(r, [("local", f, "NO-DONOR")])                                               # no host holds it: reported, never invented
