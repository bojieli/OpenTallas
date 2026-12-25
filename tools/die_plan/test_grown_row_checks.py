"""grown_row_checks: origin shift, die_relays parents, reset anchors of a grown row."""
import copy, json, os, sys, tempfile, types, unittest
from unittest import mock
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grown_row_checks as C


def plans(ax_shift=(0.0, 0.0)):
    base = {"partitions": [{"name": "a", "type": "T", "origin_um": [1000.0, 2000.0]}, {"name": "b", "type": "T", "origin_um": [5000.0, 2000.0]},
                           {"name": "o", "type": "U", "origin_um": [0.0, 0.0]}],
            "partition_types": {"T": {"outline_um": [1000.0, 1000.0]}, "U": {"outline_um": [10.0, 10.0]}}}
    grown = copy.deepcopy(base); grown["partition_types"]["T"]["outline_um"] = [1300.0, 1604.0]
    for p in grown["partitions"]:
        if p["type"] == "T": p["origin_um"] = [p["origin_um"][0] + ax_shift[0], p["origin_um"][1] + ax_shift[1]]
    return base, grown


class Origin(unittest.TestCase):
    def test_expected_shift_per_anchor(self):
        b, g = plans()
        f = lambda ax, ay: C.expected_origin_shift(b["partition_types"]["T"], g["partition_types"]["T"], ax, ay)
        self.assertEqual(f("low", "low"), (0.0, 0.0)); self.assertEqual(f("high", "low"), (-300.0, 0.0))
        self.assertEqual(f("low", "high"), (0.0, -604.0)); self.assertEqual(f("high", "high"), (-300.0, -604.0))

    def test_correct_origins_pass_for_each_anchor(self):
        for ax, ay, s in (("low", "low", (0.0, 0.0)), ("high", "low", (-300.0, 0.0)), ("low", "high", (0.0, -604.0)), ("high", "high", (-300.0, -604.0))):
            b, g = plans(s); self.assertEqual(C.check_origin(b, g, "T", ax, ay), [], (ax, ay))

    def test_unshifted_origin_is_named_with_the_missing_amount(self):          # t7: face windows off by exactly the growth
        b, g = plans((0.0, 0.0)); out = C.check_origin(b, g, "T", "low", "high")
        self.assertEqual(len(out), 2); self.assertIn("-604.0000", out[0]); self.assertTrue(out[0].startswith("ORIGIN a"))

    def test_wrong_direction_and_wrong_axis_fail(self):
        b, g = plans((0.0, 604.0)); self.assertTrue(C.check_origin(b, g, "T", "low", "high"))
        b, g = plans((-604.0, 0.0)); self.assertTrue(C.check_origin(b, g, "T", "low", "high"))

    def test_other_types_are_ignored_and_a_partition_missing_in_base_is_named(self):
        b, g = plans(); g["partitions"][2]["origin_um"] = [99.0, 99.0]
        self.assertEqual(C.check_origin(b, g, "T", "low", "low"), [])
        g["partitions"].append({"name": "new", "type": "T", "origin_um": [0.0, 0.0]})
        self.assertIn("not in the base plan", C.check_origin(b, g, "T", "low", "low")[0])

    def test_apply_origin_fixes_and_leaves_others(self):
        b, g = plans(); n = C.apply_origin(b, g, "T", "high", "high")
        self.assertEqual(n, 2); self.assertEqual(C.check_origin(b, g, "T", "high", "high"), [])
        self.assertEqual(g["partitions"][2]["origin_um"], [0.0, 0.0])


class Relays(unittest.TestCase):
    DECL = {"r1": {"parent": "p1", "site": "s1", "xy": [1, 1]}, "r2": {"parent": "p2", "site": "s2"}, "r3": {"parent": "p3", "site": "s3"}}
    SOLVED = {"r1": ("p1", "s1", 0), "r2": ("pX", "s2", 0), "r3": None}

    def test_mismatching_parent_site_and_unsolved_are_named(self):
        self.assertEqual(C.die_relay_mismatches(self.DECL, self.SOLVED), ["r2", "r3"])
        self.assertEqual(C.die_relay_mismatches({"r1": {"parent": "p1", "site": "sY"}}, {"r1": ("p1", "s1")}), ["r1"])

    def test_merge_replaces_only_mismatches_drops_unneeded_adds_missing(self):
        planned = {"r2": {"parent": "pX", "site": "s2"}, "r9": {"parent": "p9", "site": "s9"}}
        new, fixed = C.merge_die_relays(self.DECL, self.SOLVED, planned)
        self.assertEqual(new["r1"], self.DECL["r1"]); self.assertEqual(new["r2"], planned["r2"]); self.assertNotIn("r3", new); self.assertEqual(new["r9"], planned["r9"])
        self.assertEqual(fixed, ["r2", "r3", "r9"])

    def test_check_die_relays_through_the_reset_tree(self):
        fake_rt = types.SimpleNamespace(wf_solve=lambda P: {"parent": Relays.SOLVED}, plan_die_relays=lambda P: ({"r2": {"parent": "pX", "site": "s2"}}, []))
        fake_schema = types.SimpleNamespace(Plan=lambda raw: object())
        raw = {"reset": {"die_relays": copy.deepcopy(Relays.DECL)}}
        with mock.patch.dict(sys.modules, {"reset_tree": fake_rt, "schema": fake_schema}):
            probs, none = C.check_die_relays(raw); self.assertEqual(len(probs), 2); self.assertIsNone(none)
            probs, new = C.check_die_relays(raw, fix=True); self.assertEqual(sorted(new), ["r1", "r2"])


class Anchors(unittest.TestCase):
    def run_(self, receipt, exc=None, limit=None, anchored=True):
        class AnchorError(ValueError): pass
        def resolve(tn, t, tree, root):
            if exc: raise AnchorError(exc)
            return receipt
        fake = types.SimpleNamespace(resolve=resolve, KEY="reset_tree_anchor", AnchorError=AnchorError)
        raw = {"partition_types": {"T": {"clock": ({"reset_tree_anchor": {"relays": {"r": 1}}} if anchored else {})}}}
        with mock.patch.dict(sys.modules, {"reset_anchor": fake, "reset_tree": types.SimpleNamespace(for_type=lambda P, tn: {}), "schema": types.SimpleNamespace(Plan=lambda r: object())}):
            return C.check_reset_anchors(raw, "/root", "T", limit)

    def test_errors_and_remaps_are_reported(self):
        rc = dict(type="T", anchored=5, remaps=[dict(moved_um=109.0), dict(moved_um=3.0)], changed_inputs=["taps"])
        out = self.run_(rc); self.assertEqual(len(out), 1); self.assertIn("max 109.0 um", out[0])
        out = self.run_(None, exc="T: no relay within tol"); self.assertEqual(len(out), 1); self.assertIn("RESET_ANCHOR T: no relay", out[0])

    def test_small_remaps_pass_with_a_limit_and_clean_or_unanchored_type_is_clean(self):
        rc = dict(type="T", anchored=5, remaps=[dict(moved_um=3.0)], changed_inputs=[])
        self.assertEqual(self.run_(rc, limit=10.0), []); self.assertEqual(self.run_(dict(type="T", anchored=1, remaps=[], changed_inputs=[])), [])
        self.assertEqual(self.run_(rc, anchored=False), [])


class Report(unittest.TestCase):
    def test_origin_fault_blocks_the_relay_and_anchor_checks(self):
        b, g = plans((0.0, 0.0))
        with mock.patch.object(C, "check_die_relays", side_effect=AssertionError("must not run")), mock.patch.object(C, "check_reset_anchors", side_effect=AssertionError):
            self.assertTrue(C.grown_row_report(b, g, "T", "low", "high", "/r"))

    def test_clean_origin_runs_relays_and_anchors(self):
        b, g = plans((0.0, -604.0))
        with mock.patch.object(C, "check_die_relays", return_value=(["RELAYS x"], None)), mock.patch.object(C, "check_reset_anchors", return_value=["ANCHOR y"]):
            self.assertEqual(C.grown_row_report(b, g, "T", "low", "high", "/r"), ["RELAYS x"])        # anchors only when nothing else failed
        with mock.patch.object(C, "check_die_relays", return_value=([], None)), mock.patch.object(C, "check_reset_anchors", return_value=["ANCHOR y"]):
            self.assertEqual(C.grown_row_report(b, g, "T", "low", "high", "/r"), ["ANCHOR y"])


class Cli(unittest.TestCase):
    def test_requires_anchors_and_returns_exit_codes(self):
        d = tempfile.mkdtemp(); b, g = plans((0.0, -604.0)); bp, gp = os.path.join(d, "b.json"), os.path.join(d, "g.json")
        json.dump(b, open(bp, "w")); json.dump(g, open(gp, "w"))
        self.assertEqual(C.main(["check", bp, gp, "T"]), 2)
        with mock.patch.object(C, "check_die_relays", return_value=([], None)), mock.patch.object(C, "check_reset_anchors", return_value=[]):
            self.assertEqual(C.main(["check", bp, gp, "T", "--anchor-x=low", "--anchor-y=high"]), 0)
            json.dump(plans((0.0, 0.0))[1], open(gp, "w"))
            self.assertEqual(C.main(["check", bp, gp, "T", "--anchor-x=low", "--anchor-y=high"]), 1)
            out = os.path.join(d, "fixed.json")
            with mock.patch.object(C, "check_die_relays", return_value=([], {"r": {"parent": "p", "site": "s"}})):
                C.main(["check", bp, gp, "T", "--anchor-x=low", "--anchor-y=high", f"--fix={out}"])
            f = json.load(open(out)); self.assertEqual(f["partitions"][0]["origin_um"], [1000.0, 2000.0 - 604.0]); self.assertIn("r", f["reset"]["die_relays"])

    def test_option_with_a_space_instead_of_equals_is_an_error_not_silently_ignored(self):
        d = tempfile.mkdtemp(); b, g = plans((0.0, 0.0)); bp, gp, out = (os.path.join(d, n) for n in ("b.json", "g.json", "o.json"))
        json.dump(b, open(bp, "w")); json.dump(g, open(gp, "w"))
        with mock.patch.object(C, "check_die_relays", return_value=([], None)), mock.patch.object(C, "check_reset_anchors", return_value=[]):
            self.assertEqual(C.main(["check", bp, gp, "T", "--anchor-x=low", "--anchor-y=high", "--fix", out]), 2)
            self.assertFalse(os.path.exists(out))
            self.assertEqual(C.main(["check", bp, gp, "T", "--anchor-x=low", "--anchor-y=high", "--fix"]), 2)
            self.assertEqual(C.main(["check", bp, gp, "--anchor-x=low", "--anchor-y=high"]), 2)


if __name__ == "__main__":
    unittest.main()
