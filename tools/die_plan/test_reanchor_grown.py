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


def tree3():
    rl = lambda n, d, depth, xy: dict(name=f"u_rrl_{n}", xy=list(xy), d=d, q=f"rst_rl_{n}", depth=depth, tap=None, kind="wire")
    return dict(root=(0.0, 0.0), depth=3, relays=[rl(0, "rst_root_n", 1, (100.0, 0.0)), rl(1, "rst_rl_0", 2, (200.0, 0.0)), rl(2, "rst_rl_1", 3, (300.0, 0.0))],
                max_hop_um=100.0, n_tree=3, n_pad=0)


def plan_s(*landings):
    """landings: (raw name, depth, xy)"""
    ck = dict(landing_local_resets=[dict(consumer=f"c{i}", raw=n) for i, (n, d, xy) in enumerate(landings)],
              reset_tree_anchor=dict(inputs={}, tol_um=300.0, relays={n: dict(depth=d, xy=list(xy)) for n, d, xy in landings}))
    return {"partition_types": {"T": {"clock": ck}}}


class StandIns(unittest.TestCase):
    def run_(self, raw, tr=None, **kw):
        a = dict(standins=True, reach=400.0, outline=(1000.0, 1000.0), clear=8.64, boxes=())
        a.update(kw)
        return R.reanchor(raw, "T", ".", tree=tr or tree3(), ported_fn=NOPORT, **a)

    def raws(self, out): return [x["raw"] for x in out["partition_types"]["T"]["clock"]["landing_local_resets"]]

    def test_a_stand_ins_parent_is_never_a_ported_relay(self):
        raw = plan_s(("rst_rl_9", 3, (650.0, 0.0)))
        kw = dict(standins=True, reach=500.0, outline=(1000.0, 1000.0), clear=8.64, boxes=())
        out, _, err = R.reanchor(raw, "T", ".", tree=tree3(), ported_fn=NOPORT, **kw)             # control: rst_rl_1 (depth 2, 450 um) is the parent
        self.assertIsNone(err); self.assertEqual(out["partition_types"]["T"]["reset"]["extra_relays"][-1]["parent"], "rst_rl_1")
        out, _, err = R.reanchor(raw, "T", ".", tree=tree3(), ported_fn=lambda tr: {"rst_rl_1"}, **kw)
        self.assertIsNone(err)
        rows = out["partition_types"]["T"]["reset"]["extra_relays"]
        self.assertNotIn("rst_rl_1", [r["parent"] for r in rows]); self.assertEqual(rows[0]["parent"], "rst_rl_0")     # a chain from depth 1 instead

    def test_a_relay_of_the_old_name_and_site_but_another_depth_is_not_kept(self):
        out, table, err = self.run_(plan_s(("rst_rl_2", 4, (300.0, 0.0))))                         # the tree's rst_rl_2 now has depth 3
        self.assertIsNone(err); self.assertEqual(table[0]["kind"], "standin"); self.assertEqual(table[0]["new_depth"], 4)
        self.assertNotEqual(self.raws(out), ["rst_rl_2"])

    def test_standing_relay_is_kept_and_no_row_is_added(self):
        out, table, err = self.run_(plan_s(("rst_rl_2", 3, (300.0, 0.0))))
        self.assertIsNone(err); self.assertEqual([t["kind"] for t in table], ["kept"]); self.assertNotIn("extra_relays", out["partition_types"]["T"].get("reset", {}))

    def test_two_landings_that_already_shared_one_relay_still_do(self):
        out, table, err = self.run_(plan_s(("rst_rl_2", 3, (300.0, 0.0)), ("rst_rl_2", 3, (300.0, 0.0))))
        self.assertIsNone(err); self.assertEqual([t["kind"] for t in table], ["kept", "kept"]); self.assertNotIn("extra_relays", out["partition_types"]["T"].get("reset", {}))

    def test_a_ported_relay_is_never_taken_and_existing_extra_rows_stay_in_front(self):
        raw = plan_s(("rst_rl_9", 3, (450.0, 0.0)))
        raw["partition_types"]["T"]["reset"] = dict(extra_relays=[dict(name="rst_rl_1", xy=[1.0, 1.0], depth=1, parent="rst_root_n", reason="old")])
        out, table, err = R.reanchor(raw, "T", ".", tree=tree3(), ported_fn=lambda tr: {"rst_rl_2"}, standins=True, reach=700.0, outline=(1000.0, 1000.0), clear=8.64, boxes=())
        self.assertIsNone(err); self.assertEqual(table[0]["kind"], "standin")                          # rst_rl_2 is ported: not a pick
        rows = out["partition_types"]["T"]["reset"]["extra_relays"]
        self.assertEqual([r["name"] for r in rows], ["rst_rl_1", "rst_rl_3"])

    def test_a_free_same_depth_relay_within_the_tolerance_is_taken(self):
        out, table, err = self.run_(plan_s(("rst_rl_9", 3, (450.0, 0.0))))
        self.assertEqual((self.raws(out), table[0]["kind"]), (["rst_rl_2"], "moved"))

    def test_second_landing_for_the_same_relay_gets_its_own_stand_in_never_shares(self):
        out, table, err = self.run_(plan_s(("rst_rl_8", 3, (400.0, 0.0)), ("rst_rl_9", 3, (420.0, 10.0))))
        self.assertIsNone(err); self.assertEqual([t["kind"] for t in table], ["moved", "standin"])
        self.assertEqual(len(set(self.raws(out))), 2)
        rows = out["partition_types"]["T"]["reset"]["extra_relays"]
        self.assertEqual([(r["name"], r["depth"], r["parent"], r["xy"]) for r in rows], [("rst_rl_3", 3, "rst_rl_1", [420.0, 10.0])])
        self.assertIn("rst_rl_9", rows[0]["reason"])

    def test_far_landing_gets_a_stand_in_at_the_old_site_and_the_rows_pass_the_bind_rule(self):
        import reset_tree as RT
        out, table, err = self.run_(plan_s(("rst_rl_9", 3, (500.0, 300.0)), ("rst_rl_2", 3, (300.0, 0.0))), reach=700.0)
        self.assertIsNone(err); self.assertEqual([t["kind"] for t in table], ["standin", "kept"])
        rows = out["partition_types"]["T"]["reset"]["extra_relays"]
        self.assertEqual([(r["xy"], r["depth"], r["parent"]) for r in rows], [([500.0, 300.0], 3, "rst_rl_1")])
        RT.apply_extra_relays(tree3(), rows, 700.0, (1000.0, 1000.0), 8.64)               # the exact check the bind runs
        a = out["partition_types"]["T"]["clock"]["reset_tree_anchor"]["relays"]
        self.assertEqual(a["rst_rl_3"], dict(depth=3, xy=[500.0, 300.0]))
        self.assertEqual(self.raws(out), ["rst_rl_3", "rst_rl_2"])

    def test_no_relay_one_level_up_in_reach_gives_a_short_chain_of_rising_depth(self):
        import reset_tree as RT
        out, table, err = self.run_(plan_s(("rst_rl_9", 3, (600.0, 300.0))), reach=450.0)
        self.assertIsNone(err); rows = out["partition_types"]["T"]["reset"]["extra_relays"]
        self.assertEqual([(r["depth"], r["parent"]) for r in rows], [(2, "rst_rl_0"), (3, "rst_rl_3")])             # depth 1 -> 2 -> 3
        self.assertEqual(rows[-1]["xy"], [600.0, 300.0]); self.assertEqual(self.raws(out), ["rst_rl_4"])
        RT.apply_extra_relays(tree3(), rows, 450.0, (1000.0, 1000.0), 8.64)
        out, table, err = self.run_(plan_s(("rst_rl_9", 3, (500.0, 300.0))), reach=300.0)                            # only the root is near enough
        rows = out["partition_types"]["T"]["reset"]["extra_relays"]
        self.assertEqual([(r["depth"], r["parent"]) for r in rows], [(1, "rst_root_n"), (2, "rst_rl_3"), (3, "rst_rl_4")])
        RT.apply_extra_relays(tree3(), rows, 300.0, (1000.0, 1000.0), 8.64)

    def test_a_stop_does_not_hide_the_other_landings(self):
        raw = plan_s(("rst_rl_9", 3, (900.0, 900.0)), ("rst_rl_8", 3, (500.0, 300.0)), ("rst_rl_2", 3, (300.0, 0.0)))
        out, table, err = self.run_(raw, reach=300.0)
        self.assertIsNone(out)
        self.assertEqual([(r["old"], r["kind"]) for r in table], [("rst_rl_9", "stop"), ("rst_rl_8", "standin"), ("rst_rl_2", "kept")])
        self.assertIn("1 of 3 landing(s)", err); self.assertIn("rst_rl_9", err); self.assertNotIn("rst_rl_8 (", err)
        self.assertIn("cannot be met", table[0]["stop"]); self.assertIsNone(table[0]["new"])
        self.assertEqual(raw["partition_types"]["T"]["clock"]["landing_local_resets"][0]["raw"], "rst_rl_9")          # input untouched

    def test_main_prints_every_landing_and_writes_the_table_even_when_it_stops(self):
        import io, contextlib
        from unittest import mock
        d = tempfile.mkdtemp(); p, o, tb = (os.path.join(d, n) for n in ("p.json", "o.json", "t.json")); json.dump(plan(), open(p, "w"))
        rows = [dict(path="clock/x/0/raw", old="rst_rl_9", old_depth=3, old_xy=[0, 0], new=None, new_depth=None, new_xy=None, changed=True, kind="stop", stop="depth 3 cannot be met"),
                dict(path="clock/x/1/raw", old="rst_rl_8", old_depth=3, old_xy=[1, 1], new="rst_rl_1", new_depth=3, new_xy=[2, 2], changed=True, kind="moved")]
        buf = io.StringIO()
        with mock.patch.object(R, "reanchor", return_value=(None, rows, "T: 1 of 2 landing(s) cannot keep their depth")), contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(R.main([p, "T", o, f"--table={tb}"]), 1)
        self.assertIn("STOP  depth 3 cannot be met", buf.getvalue()); self.assertIn("MOVED clock/x/1/raw", buf.getvalue()); self.assertFalse(os.path.exists(o))
        self.assertEqual([r["kind"] for r in json.load(open(tb))], ["stop", "moved"])

    def test_a_depth_that_the_distance_cannot_give_says_so_with_the_hop_it_would_need(self):
        out, _, err = self.run_(plan_s(("rst_rl_9", 3, (900.0, 900.0))), reach=300.0)
        self.assertIsNone(out); self.assertIn("cannot be met", err); self.assertIn("> reach 300", err); self.assertIn("rst_rl_9", err)
        self.assertIn("rst_root_n, 3 hop(s)", err); self.assertIn("600.0 um", err)          # the least demanding parent, not the first one tried

    def test_site_is_nudged_off_a_blockage_within_50_um_and_refused_beyond(self):
        raw = plan_s(("rst_rl_9", 3, (500.0, 300.0)))
        out, _, err = self.run_(raw, reach=700.0, boxes=[(490.0, 290.0, 510.0, 310.0)])
        x, y = out["partition_types"]["T"]["reset"]["extra_relays"][0]["xy"]
        self.assertFalse(490.0 < x < 510.0 and 290.0 < y < 310.0); self.assertLessEqual(abs(x - 500.0) + abs(y - 300.0), 50.0)
        out, _, err = self.run_(raw, reach=700.0, boxes=[(400.0, 200.0, 600.0, 400.0)])
        self.assertIsNone(out); self.assertIn("rst_rl_9", err)

    def test_nothing_in_reach_stops_with_the_landing_named(self):
        out, _, err = self.run_(plan_s(("rst_rl_9", 3, (950.0, 950.0))), reach=100.0)
        self.assertIsNone(out); self.assertIn("clock/landing_local_resets/0/raw", err)

    def test_input_plan_not_modified_and_plain_mode_unchanged(self):
        raw = plan_s(("rst_rl_9", 3, (900.0, 900.0))); before = copy.deepcopy(raw); self.run_(raw, reach=2000.0); self.assertEqual(raw, before)
        out, _, err = R.reanchor(raw, "T", ".", tree=tree3(), ported_fn=NOPORT); self.assertIsNone(out); self.assertIn("stand-in", err)

    def test_allow_depth_takes_the_smallest_deeper_level_that_reaches_the_site_and_reports_it(self):
        raw = plan_s(("rst_rl_9", 3, (895.0, 895.0)))
        out, tab, err = self.run_(raw, reach=300.0, allow_depth=8)
        self.assertIsNone(err); self.assertEqual(tab[0]["kind"], "standin")
        self.assertEqual(tab[0]["new_depth"], 6)                        # 1790 um Manhattan / 300 um: depth 6 is the least (a chain point sits on the 0.054 x 0.27 grid, so an exact 300 um fit needs a deeper one)
        self.assertEqual(tab[0]["old_depth"], 3)
        self.assertEqual(out["partition_types"]["T"]["reset"]["extra_relays"][-1]["depth"], 6)

    def test_allow_depth_zero_or_a_depth_that_still_fails_stops_naming_the_limit(self):
        raw = plan_s(("rst_rl_9", 3, (900.0, 900.0)))
        self.assertIn("cannot be met", self.run_(raw, reach=300.0)[2])
        out, _, err = self.run_(raw, reach=300.0, allow_depth=2)
        self.assertIsNone(out); self.assertIn("no depth up to 5 reaches it", err)

    def test_allow_depth_leaves_a_landing_that_already_meets_its_depth_alone(self):
        out, tab, err = self.run_(plan_s(("rst_rl_9", 3, (500.0, 300.0))), reach=300.0, allow_depth=8)
        self.assertIsNone(err); self.assertEqual(tab[0]["new_depth"], 3)

    P0 = "clock/landing_local_resets/0/raw"

    def _prev(self, *rows):
        raw = plan_s(("rst_rl_2", 3, (300.0, 0.0)))                 # rst_rl_2 stands at depth 3 in tree3: kept
        raw["partition_types"]["T"]["clock"]["depth_raised"] = [dict(r) for r in rows]
        out, table, err = self.run_(raw); self.assertIsNone(err); self.assertEqual(table[0]["kind"], "kept")
        return out["partition_types"]["T"]["clock"].get("depth_raised")

    def test_depth_raised_row_is_dropped_when_the_landing_is_back_at_its_original_depth(self):
        self.assertIsNone(self._prev(dict(path=self.P0, old=3, new=5, old_relay="rst_rl_2", new_relay="rst_rl_77", rtl_declared="x")))

    def test_depth_raised_rows_of_landings_this_run_does_not_table_are_preserved(self):
        other = dict(path="clock/landing_local_resets/9/raw", old=2, new=4, old_relay="rst_rl_5", new_relay="rst_rl_88", rtl_declared="d")
        self.assertEqual(self._prev(other), [other])

    def test_a_declaration_is_kept_only_for_the_depth_it_was_written_for(self):
        base = dict(path=self.P0, old=2, new=3, old_relay="rst_rl_1", new_relay="rst_rl_2")
        kept = self._prev(dict(base, rtl_declared="start 2 -> 3"))
        self.assertEqual(kept, [dict(base, rtl_declared="start 2 -> 3")])                    # same depth as before: declaration stays
        moved = self._prev(dict(base, new=4, rtl_declared="start 2 -> 4"))                  # the landing is now at 3, not 4: the declaration no longer fits
        self.assertEqual(moved, [base])


class AsScript(unittest.TestCase):
    def test_every_function_the_script_calls_exists_before_main_runs(self):
        import ast
        src = open(R.__file__).read(); tree_ = ast.parse(src)
        guard = next(n.lineno for n in tree_.body if isinstance(n, ast.If) and "__name__" in ast.dump(n.test))
        later = [n.name for n in tree_.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.lineno > guard]
        self.assertEqual(later, [])                                  # a def after the main guard does not exist when the script runs

    def test_standins_end_to_end_as_a_script_on_a_real_wavefront_plan(self):
        import subprocess
        import reset_tree as RT, schema as S
        from pathlib import Path
        p = json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())
        p["reset"].update(release="wavefront", start="broadcast")
        for ty in p["partition_types"].values(): ty.pop("sources", None)
        ck = p["partition_types"]["mid"]["clock"]
        ck["landing_local_resets"] = [dict(consumer="c0", raw="rst_rl_12")]
        ck["reset_tree_anchor"] = dict(inputs={}, tol_um=100.0, relays={"rst_rl_12": dict(depth=4, xy=[250.0, 780.0])})     # nothing of depth 4 within 100 um
        d = tempfile.mkdtemp(); src, dst, tab = (os.path.join(d, n) for n in ("p.json", "o.json", "t.json")); json.dump(p, open(src, "w"))
        r = subprocess.run([sys.executable, "-I", R.__file__, "--standins", f"--table={tab}", src, "mid", dst], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr); self.assertIn("CROSS-BLOCK NOT CHECKED", r.stdout)
        out = json.load(open(dst)); rows = out["partition_types"]["mid"]["reset"]["extra_relays"]
        self.assertTrue(rows); self.assertEqual(rows[-1]["depth"], 4)
        self.assertLessEqual(abs(rows[-1]["xy"][0] - 250.0) + abs(rows[-1]["xy"][1] - 780.0), 50.0)
        new_raw = out["partition_types"]["mid"]["clock"]["landing_local_resets"][0]["raw"]; self.assertEqual(new_raw, rows[-1]["name"])
        tr = RT.for_type(S.Plan(json.loads(json.dumps(out))), "mid")                          # what the bind builds from the written plan
        self.assertEqual([x["q"] for x in tr["relays"] if x["kind"] == "stand_in"], [x["name"] for x in rows])
        self.assertEqual(RT.verify(tr), [])
        self.assertEqual(json.load(open(tab))[0]["kind"], "standin")
        r2 = subprocess.run([sys.executable, "-I", R.__file__, src, "mid", os.path.join(d, "o2.json")], capture_output=True, text=True)
        self.assertEqual(r2.returncode, 1); self.assertFalse(os.path.exists(os.path.join(d, "o2.json")))       # without --standins the same row stops

    def _tiny(self):
        from pathlib import Path
        p = json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())
        p["reset"].update(release="wavefront", start="broadcast")
        for ty in p["partition_types"].values(): ty.pop("sources", None)
        ck = p["partition_types"]["mid"]["clock"]
        ck["landing_local_resets"] = [dict(consumer="c0", raw="rst_rl_12")]
        ck["reset_tree_anchor"] = dict(inputs={}, tol_um=100.0, relays={"rst_rl_12": dict(depth=1, xy=[100.0, 100.0])})     # depth 1 is 1195 um from the root: needs depth 4+
        d = tempfile.mkdtemp(); src = os.path.join(d, "p.json"); json.dump(p, open(src, "w"))
        return d, src

    def test_allow_depth_as_a_script_default_8_writes_depth_raised_and_the_bind_check_refuses_until_declared(self):
        import subprocess
        import reset_anchor as RA, reset_tree as RT, schema as S
        d, src = self._tiny(); dst = os.path.join(d, "o.json")
        r0 = subprocess.run([sys.executable, "-I", R.__file__, "--standins", src, "mid", dst], capture_output=True, text=True)
        self.assertEqual(r0.returncode, 1)                                                   # without --allow-depth the depth cannot be met
        r = subprocess.run([sys.executable, "-I", R.__file__, "--allow-depth", src, "mid", dst], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr); self.assertIn("DEPTH RAISED", r.stdout)
        out = json.load(open(dst)); ck = out["partition_types"]["mid"]["clock"]
        dr = ck["depth_raised"]; self.assertEqual(len(dr), 1); self.assertEqual((dr[0]["old"], dr[0]["path"]), (1, "clock/landing_local_resets/0/raw")); self.assertGreater(dr[0]["new"], 1)
        self.assertEqual([e for e in S.validate_structure(json.loads(json.dumps(out))) if "depth_raised" in e], [])                  # the new clock key is in the closed schema
        tree = RT.for_type(S.Plan(json.loads(json.dumps(out))), "mid")
        with self.assertRaises(RA.AnchorError) as cm: RA.resolve("mid", out["partition_types"]["mid"], tree, ".")
        self.assertIn("rtl_declared", str(cm.exception))
        ck["depth_raised"][0]["rtl_declared"] = "c0 start depth 1 -> %d" % dr[0]["new"]
        self.assertIsNotNone(RA.resolve("mid", out["partition_types"]["mid"], tree, "."))

    def test_a_second_run_keeps_the_depth_raised_row_and_its_declaration_and_resolve_still_refuses(self):
        import subprocess
        import reset_anchor as RA, reset_tree as RT, schema as S
        d, src = self._tiny(); o1, o2, o3, o4 = (os.path.join(d, n) for n in ("o1.json", "o2.json", "o3.json", "o4.json"))
        run = lambda *a: subprocess.run([sys.executable, "-I", R.__file__, *a], capture_output=True, text=True)
        self.assertEqual(run("--allow-depth", src, "mid", o1).returncode, 0)
        r1 = json.load(open(o1))["partition_types"]["mid"]["clock"]["depth_raised"][0]
        def refuses(path):
            out = json.load(open(path)); tr = RT.for_type(S.Plan(json.loads(json.dumps(out))), "mid")
            try: RA.resolve("mid", out["partition_types"]["mid"], tr, "."); return False
            except RA.AnchorError: return True
        for flag, src_, dst in (("--allow-depth", o1, o2), ("--standins", o2, o3)):          # run 2 and a --standins run: the row survives with the ORIGINAL old
            self.assertEqual(run(flag, src_, "mid", dst).returncode, 0)
            got = json.load(open(dst))["partition_types"]["mid"]["clock"].get("depth_raised")
            self.assertEqual(got, [r1]); self.assertTrue(refuses(dst))
        p = json.load(open(o3)); p["partition_types"]["mid"]["clock"]["depth_raised"][0]["rtl_declared"] = "c0 start depth 1 -> %d" % r1["new"]; json.dump(p, open(o3, "w"))
        self.assertEqual(run("--allow-depth", o3, "mid", o4).returncode, 0)
        got = json.load(open(o4))["partition_types"]["mid"]["clock"]["depth_raised"][0]
        self.assertEqual(got["rtl_declared"], p["partition_types"]["mid"]["clock"]["depth_raised"][0]["rtl_declared"]); self.assertFalse(refuses(o4))

    def test_allow_depth_value_must_be_a_whole_number_not_negative(self):
        import subprocess
        d, src = self._tiny()
        for bad in ("--allow-depth=-1", "--allow-depth=x"):
            r = subprocess.run([sys.executable, "-I", R.__file__, bad, src, "mid", os.path.join(d, "o.json")], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2, bad); self.assertNotIn("Traceback", r.stderr)
        r = subprocess.run([sys.executable, "-I", R.__file__, "--allow-depth=0", src, "mid", os.path.join(d, "o.json")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)                                                    # 0 extra levels = plain --standins
        with self.assertRaises(ValueError): R.reanchor(plan_s(("rst_rl_9", 3, (900.0, 900.0))), "T", ".", tree=tree3(), ported_fn=NOPORT, standins=True, reach=300.0, outline=(1000.0, 1000.0), allow_depth=-1)


    def test_the_standins_path_runs_from_the_command_line_until_it_needs_a_plan(self):
        import subprocess
        d = tempfile.mkdtemp(); p = os.path.join(d, "p.json"); json.dump(plan(), open(p, "w"))
        r = subprocess.run([sys.executable, "-I", R.__file__, "--standins", p, "T", os.path.join(d, "o.json")], capture_output=True, text=True)
        self.assertNotIn("NameError", r.stderr)                      # it gets as far as building the reset tree of a stub plan (KeyError 'die'), never a missing function


if __name__ == "__main__":
    unittest.main()
