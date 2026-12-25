import json, os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grow_chain as GC


class Fake:
    """stands for subprocess.run: records the script name, copies the plan argument to the output argument, returns the planned exit code"""
    def __init__(self, fail=None, say=None):
        self.calls, self.fail, self.say = [], fail or {}, say or {}

    def __call__(self, cmd, capture_output=True, text=True):
        script = next(os.path.basename(c) for c in cmd if c.endswith(".py"))
        self.cmds = getattr(self, 'cmds', []) + [cmd]
        if script == 'growth_tap_check.py' and 'far' in cmd: open(next(x[6:] for x in cmd if x.startswith('--out=')), 'w').write('{"sinks": []}')
        self.calls.append(script); rc = self.fail.get(script, 0) or self.fail.get(len(self.calls) - 1, 0)
        js = [c for c in cmd if c.endswith(".json") and not c.startswith("--")]
        if rc == 0 and script not in ("growth_tap_check.py", "relay_names_check.py"):
            src, out = (js[0], js[1]) if script == "fstart_depth_fix.py" else (js[-2], js[-1])
            shutil.copyfile(src, out)
        return type("R", (), dict(returncode=rc, stdout=self.say.get(len(self.calls) - 1, "") if rc else "", stderr=""))()


PLAN = {"partition_types": {"T": {"outline_um": [100, 100], "clock": {"tap_mode": "explicit", "reset_tree_anchor": {"relays": {}}}}}, "partitions": []}


class ChainTest(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp(); self.base = os.path.join(self.d, "base.json"); json.dump(PLAN, open(self.base, "w"))
        self.out = os.path.join(self.d, "out.json")

    def args(self, **kw):
        a = dict(base=self.base, type="T", fx="1", fy="2", out=self.out, ax="low", ay="high", workdir=os.path.join(self.d, "w"), asbuilt="AB", tree=None,
                 root=None, grow=None, no_fstart=False, skip=["origin", "relays"], dry_run=False)
        a.update(kw); return a

    def run_chain(self, fake, **kw):
        c = GC.Chain(self.args(**kw), run=fake, log=lambda *_: None); return c.go()

    def test_order_and_out_written_on_success(self):
        f = Fake(); self.assertEqual(self.run_chain(f), 0)
        self.assertEqual(f.calls, ["grow.py", "reset_anchor.py", "fstart_depth_fix.py", "growth_tap_check.py", "explicit_tap_append.py", "relay_names_check.py", "growth_tap_check.py"])
        self.assertTrue(os.path.exists(self.out)); self.assertIn("grow", open(os.path.join(self.d, "w", "chain.log")).read())

    def test_anchor_out_of_tolerance_falls_back_to_reanchor_grown_and_says_the_cross_block_is_unchecked(self):
        f = Fake({1: 1}, say={1: "AnchorError: 5 anchored relay(s) have no relay within the recorded site tolerance"})
        self.assertEqual(self.run_chain(f), 0)
        self.assertEqual(f.calls[1:3], ["reset_anchor.py", "reanchor_grown.py"])
        self.assertIn("--repick", f.cmds[1]); self.assertTrue(any(x.endswith("reanchor_grown.py") for x in f.cmds[2])); self.assertIn("--standins", f.cmds[2]); self.assertNotIn("--repick", f.cmds[2])
        self.assertIn("cross-block landings NOT checked", open(os.path.join(self.d, "w", "chain.log")).read())

    def test_any_other_anchor_failure_stops_without_the_fallback(self):
        f = Fake({1: 1}, say={1: "something else"}); self.assertEqual(self.run_chain(f), 1); self.assertEqual(f.calls, ["grow.py", "reset_anchor.py"])
        f = Fake({1: 1, 2: 1}, say={1: "no relay within the recorded site tolerance"}); self.assertEqual(self.run_chain(f), 1)
        self.assertEqual(f.calls, ["grow.py", "reset_anchor.py", "reanchor_grown.py"])

    def test_far_list_goes_to_the_appender(self):
        f = Fake(); self.assertEqual(self.run_chain(f), 0)
        app = [c for c in f.cmds if any(x.endswith('explicit_tap_append.py') for x in c)][0]
        self.assertTrue(any(x.startswith('--far-list=') and x.endswith('far_sinks.json') for x in app))

    def test_each_failing_step_stops_the_chain_and_writes_no_out(self):
        order = ["grow.py", "reset_anchor.py", "fstart_depth_fix.py", "growth_tap_check.py", "explicit_tap_append.py", "relay_names_check.py", "growth_tap_check.py"]
        for i, s in enumerate(order):
            if os.path.exists(self.out): os.remove(self.out)
            f = Fake({i: 1}); self.assertEqual(self.run_chain(f), 1, s)
            self.assertEqual(f.calls, order[:i + 1], s); self.assertFalse(os.path.exists(self.out), s)

    def test_fstart_needs_asbuilt_unless_explicitly_skipped(self):
        f = Fake(); self.assertEqual(self.run_chain(f, asbuilt=None), 1); self.assertNotIn("explicit_tap_append.py", f.calls)
        f = Fake(); self.assertEqual(self.run_chain(f, asbuilt=None, no_fstart=True), 0); self.assertNotIn("fstart_depth_fix.py", f.calls)

    def test_grid_explicit_type_is_materialized_before_anchors_and_then_gets_taps(self):
        p = json.loads(json.dumps(PLAN)); p["partition_types"]["T"]["clock"]["tap_mode"] = "grid+explicit"; json.dump(p, open(self.base, "w"))
        class F2(Fake):
            def __call__(s, cmd, **kw):
                r = Fake.__call__(s, cmd, **kw)
                if any(x.endswith("tap_materialize.py") for x in cmd):         # what the real tool does to the plan
                    out = [x for x in cmd if x.endswith(".json")][-1]; d = json.load(open(out)); d["partition_types"]["T"]["clock"]["tap_mode"] = "explicit"; json.dump(d, open(out, "w"))
                return r
        f = F2(); self.assertEqual(self.run_chain(f), 0)
        self.assertEqual(f.calls[:3], ["grow.py", "tap_materialize.py", "reset_anchor.py"]); self.assertIn("explicit_tap_append.py", f.calls)
        f = Fake({"tap_materialize.py": 1}); self.assertEqual(self.run_chain(f), 1); self.assertEqual(f.calls, ["grow.py", "tap_materialize.py"])

    def test_duplicate_relay_name_stops_the_chain_before_the_tap_check(self):
        f = Fake({"relay_names_check.py": 1}); self.assertEqual(self.run_chain(f), 1)
        self.assertEqual(f.calls[-1], "relay_names_check.py"); self.assertFalse(os.path.exists(self.out))

    def test_explicit_type_is_not_materialized(self):
        f = Fake(); self.run_chain(f); self.assertNotIn("tap_materialize.py", f.calls)

    def test_append_skipped_for_a_non_explicit_type(self):
        p = json.loads(json.dumps(PLAN)); p["partition_types"]["T"]["clock"]["tap_mode"] = "grid"; json.dump(p, open(self.base, "w"))
        f = Fake(); self.assertEqual(self.run_chain(f), 0); self.assertNotIn("explicit_tap_append.py", f.calls)

    def test_parse_requires_both_anchors(self):
        self.assertIsNone(GC.parse(["b", "T", "1", "1", "o", "--anchor-x=low"]))
        self.assertEqual(GC.parse(["b", "T", "1", "1", "o", "--anchor-x=low", "--anchor-y=high"])["ay"], "high")


if __name__ == "__main__":
    unittest.main()
