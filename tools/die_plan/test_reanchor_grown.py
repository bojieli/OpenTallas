import copy, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reanchor_grown as R

NOPORT = lambda tree: set()


def plan():
    ck = dict(landing_local_resets=[dict(consumer="c", raw="rst_rl_9"), dict(consumer="d", raw="rst_rl_8")],
              reset_tree_anchor=dict(inputs={}, tol_um=300.0, relays={"rst_rl_9": dict(depth=3, xy=[1000.0, 1000.0]), "rst_rl_8": dict(depth=5, xy=[50.0, 50.0])}))
    return {"partition_types": {"T": {"clock": ck}}}


def tree(*rows):
    return {"relays": [dict(q=q, depth=d, xy=list(xy)) for q, d, xy in rows]}


class Re(unittest.TestCase):
    def run_(self, tr, raw=None):
        return R.reanchor(raw or plan(), "T", ".", tree=tr, ported_fn=NOPORT)

    NEAR = tree(("rst_rl_1", 3, (1200.0, 1000.0)), ("rst_rl_8", 5, (50.0, 50.0)))

    def shared_raw(self):
        raw = plan(); raw["partition_types"]["T"]["clock"]["reset_tree_anchor"]["relays"]["rst_rl_8"] = dict(depth=3, xy=[1100.0, 1000.0]); return raw

    def test_relay_of_the_same_depth_within_the_tolerance_is_taken(self):
        out, table, err = self.run_(self.NEAR); self.assertIsNone(err)
        raws = [x["raw"] for x in out["partition_types"]["T"]["clock"]["landing_local_resets"]]
        self.assertEqual(raws, ["rst_rl_1", "rst_rl_8"])                       # 200 um away; the unchanged one kept
        self.assertEqual([(r["changed"], r["moved_um"]) for r in table], [(True, 200.0), (False, 0.0)])

    def test_a_landing_that_moves_more_than_the_tolerance_stops_and_names_the_remedy(self):
        out, table, err = self.run_(tree(("rst_rl_1", 3, (2200.0, 1000.0)), ("rst_rl_8", 5, (50.0, 50.0))))
        self.assertIsNone(out); self.assertIn("move more than 300", err); self.assertIn("stand-in", err)

    def test_exactly_the_tolerance_is_allowed(self):
        out, _, err = self.run_(tree(("rst_rl_1", 3, (1300.0, 1000.0)), ("rst_rl_8", 5, (50.0, 50.0)))); self.assertIsNone(err); self.assertIsNotNone(out)

    def test_two_old_relays_merging_into_one_stop_unless_allowed_with_a_reason(self):
        raw = self.shared_raw(); tr = tree(("rst_rl_1", 3, (1200.0, 1000.0)))
        out, table, err = self.run_(tr, raw); self.assertIsNone(out); self.assertIn("collapse onto a relay", err)
        self.assertEqual([r["shared_with"] for r in table], [["rst_rl_8"], ["rst_rl_9"]])
        paths = [r["path"] for r in table]
        out, _, err = R.reanchor(raw, "T", ".", tree=tr, ported_fn=NOPORT, allow_shared=paths)
        self.assertIsNone(out); self.assertIn("needs --reason", err)
        out, _, err = R.reanchor(raw, "T", ".", tree=tr, ported_fn=NOPORT, allow_shared=paths[:1], reason="why")
        self.assertIsNone(out)                                                                      # the other landing is still unallowed
        out, _, err = R.reanchor(raw, "T", ".", tree=tr, ported_fn=NOPORT, allow_shared=paths, reason="two consumers, one site")
        self.assertIsNone(err); self.assertEqual(out["partition_types"]["T"]["clock"]["reset_tree_anchor_notes"]["allow_shared"], dict(paths=sorted(paths), reason="two consumers, one site"))

    def test_unchanged_relay_is_not_marked_shared(self):
        raw = self.shared_raw()
        out, table, _ = R.reanchor(raw, "T", ".", tree=tree(("rst_rl_8", 3, (1100.0, 1000.0))), ported_fn=NOPORT, allow_shared=["clock/landing_local_resets/0/raw"], reason="r")
        self.assertEqual([(r["old"], r["changed"], r["shared_with"]) for r in table], [("rst_rl_9", True, ["rst_rl_8"]), ("rst_rl_8", False, [])])

    def test_new_anchor_set_is_recorded_with_the_old_tolerance_and_new_names(self):
        out, _, _ = self.run_(self.NEAR)
        a = out["partition_types"]["T"]["clock"]["reset_tree_anchor"]
        self.assertEqual(a["tol_um"], 300.0); self.assertEqual(sorted(a["relays"]), ["rst_rl_1", "rst_rl_8"])
        self.assertEqual(a["relays"]["rst_rl_1"], dict(depth=3, xy=[1200.0, 1000.0]))

    def test_depth_is_kept_stops_when_no_relay_of_that_depth(self):
        out, table, err = self.run_(tree(("rst_rl_1", 4, (1000.0, 1000.0)), ("rst_rl_8", 5, (50.0, 50.0))))      # no depth-3 relay at all
        self.assertIsNone(out); self.assertIn("cannot meet the depth", err)

    def test_input_plan_is_not_modified(self):
        raw = plan(); before = copy.deepcopy(raw)
        self.run_(self.NEAR, raw); self.assertEqual(raw, before)

    def test_no_anchor_is_a_message_not_a_crash(self):
        raw = plan(); del raw["partition_types"]["T"]["clock"]["reset_tree_anchor"]
        out, _, err = self.run_(tree(), raw); self.assertIsNone(out); self.assertIn("no clock.reset_tree_anchor", err)

    def test_main_writes_only_on_success_and_always_says_cross_block_is_unchecked(self):
        from unittest import mock
        import io, contextlib
        d = tempfile.mkdtemp(); p, o = os.path.join(d, "p.json"), os.path.join(d, "o.json"); json.dump(plan(), open(p, "w"))
        rows = [dict(path="clock/x/0/raw", old="rst_rl_9", old_depth=3, old_xy=[0, 0], new="rst_rl_1", new_depth=3, new_xy=[1, 1], changed=True)]
        for res, rc, exists in (((plan(), rows, None), 0, True), ((None, rows, "T: cannot meet the depth"), 1, False)):
            if os.path.exists(o): os.remove(o)
            buf = io.StringIO()
            with mock.patch.object(R, "reanchor", return_value=res), contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(R.main([p, "T", o]), rc)
            self.assertEqual(os.path.exists(o), exists); self.assertIn("CROSS-BLOCK NOT CHECKED", buf.getvalue())

    def test_main_refuses_option_with_a_space(self):
        self.assertEqual(R.main(["p", "T", "o", "--root"]), 2)


if __name__ == "__main__":
    unittest.main()
