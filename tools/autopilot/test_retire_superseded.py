import os, sys, tempfile, unittest
import hold_records as HR
import retire_superseded as RS


class RetireAtSwitch(unittest.TestCase):
    def test_switch_records_the_old_tree(self):
        cfg = {"dies": {"s81": {"src": "/x/old", "hold_records": [{"release": ["tree_ready:s81:/x/new"]}]}}}
        ctx = type("C", (), {"tree_fn": staticmethod(lambda d, t: True), "marker_fn": staticmethod(lambda d: {})})()
        HR.apply_tree_switches(cfg, ctx)
        self.assertEqual(cfg["dies"]["s81"]["src"], "/x/new")
        self.assertEqual(cfg["dies"]["s81"]["superseded_trees"], ["/x/old"])
        HR.apply_tree_switches(cfg, ctx)                         # idempotent
        self.assertEqual(cfg["dies"]["s81"]["superseded_trees"], ["/x/old"])

    def test_retire_only_what_guard_allows_and_no_die_names(self):
        d = tempfile.mkdtemp(); a, b, c, e = (os.path.join(d, n) for n in "abce")
        for p in (a, b, c):
            os.makedirs(p); open(os.path.join(p, "f"), "w").write("x")
        cfg = {"dies": {"s81": {"src": c, "superseded_trees": [a, b, c, e], "item_inputs": {}}}}
        log = []
        refuse = lambda t: "protected" if t == b else None
        r = RS.run(cfg, refuse, lambda t: __import__("shutil").rmtree(t), log.append, apply=True)
        res = {os.path.basename(x["tree"]): x["result"] for x in r}
        self.assertEqual(res["a"], "DELETED"); self.assertTrue(res["b"].startswith("KEEP guard"))
        self.assertTrue(res["c"].startswith("KEEP named")); self.assertEqual(res["e"], "absent")
        self.assertFalse(os.path.exists(a)); self.assertTrue(os.path.exists(b) and os.path.exists(c))
        r = RS.run({"dies": {"s81": {"src": c, "superseded_trees": [b]}}}, refuse, lambda t: 1 / 0, log.append, apply=False)
        self.assertTrue(os.path.exists(b))                       # dry run deletes nothing

    def test_recipe_reference_keeps_tree(self):
        d = tempfile.mkdtemp(); a, b = (os.path.join(d, n) for n in ("kv_pub", "kv_pub_old"))
        for p in (a, b):
            os.makedirs(p)
        cfg = {"dies": {"kv": {"src": "/n", "superseded_trees": [a, b], "kit_rtl": {"cmd": "python3 " + a + "/tools/x.py"}}}}
        r = RS.run(cfg, lambda t: None, lambda t: __import__("shutil").rmtree(t), lambda r: None, apply=True)
        self.assertTrue(r[0]["result"].startswith("KEEP referenced")); self.assertTrue(os.path.exists(a))
        self.assertEqual(r[1]["result"], "DELETED")               # a name prefix of a referenced tree is not a reference

    def test_protect_d_listed_tree_is_refused(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
        import ot_delete_guard as G
        d = os.path.realpath(tempfile.mkdtemp()); pd = os.path.join(d, "protect.d"); os.makedirs(pd)
        t = os.path.join(d, "tree"); sub = os.path.join(t, "plan"); other = os.path.join(d, "other")
        os.makedirs(sub); os.makedirs(other)
        old = os.environ.get("OT_PROTECT_D"); os.environ["OT_PROTECT_D"] = pd
        try:
            self.assertEqual(G.protect_d_lists(), [])
            with open(os.path.join(pd, "protected-dbs.txt"), "w") as f:
                f.write(other + "\n")                           # the self-fed union is not a source
            with open(os.path.join(pd, "hub-kit_wave.txt"), "w") as f:
                f.write("# header\n" + t + "\n")
            self.assertIn("protect.d/hub-kit_wave.txt", G.protect_d_refusal(t))
            self.assertIsNotNone(G.protect_d_refusal(d))        # holds a listed path
            self.assertIsNone(G.protect_d_refusal(other))
            self.assertIn("protect.d", G.refuse(t, protected=set(), ptext=""))
        finally:
            os.environ.pop("OT_PROTECT_D", None)
            if old is not None:
                os.environ["OT_PROTECT_D"] = old

    def test_dry_run_default(self):
        d = tempfile.mkdtemp(); a = os.path.join(d, "a"); os.makedirs(a)
        r = RS.run({"dies": {"s81": {"src": "/n", "superseded_trees": [a]}}}, lambda t: None, lambda t: 1 / 0, lambda r: None)
        self.assertEqual(r[0]["result"], "WOULD-DELETE"); self.assertTrue(os.path.exists(a))
