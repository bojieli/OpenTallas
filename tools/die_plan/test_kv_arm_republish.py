"""test_kv_arm_republish.py -- kv_arm_republish.republish_types with stub solver functions.  python3 -I test_kv_arm_republish.py"""
import copy, json, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kv_arm_republish as R


def plan():
    mk = lambda n: {"clock": {"landing_contract": {"collector_tree": {"relays": [{"q": "r%d" % i} for i in range(n)]}}}, "outline_um": [1, 1]}
    return {"partition_types": {"A": mk(3), "B": mk(2), "C": mk(4)}}


class Rep(unittest.TestCase):
    def run_it(self, raw, types, solved_matches=True):
        def republish(P, r, tn):
            old = r["partition_types"][tn]["clock"]["landing_contract"]["collector_tree"]["relays"]
            new = [{"q": "n%d" % i} for i in range(len(old) + 5)]
            r["partition_types"][tn]["clock"]["landing_contract"]["collector_tree"] = {"relays": new}
            return len(old), len(new), len(new)
        state = {}
        def matches(P, r, tn):
            tree = r["partition_types"][tn]["clock"]["landing_contract"]["collector_tree"]["relays"]
            return solved_matches and tree[0]["q"].startswith("n") or tree[0]["q"] == "never"
        return R.republish_types(raw, types, republish, matches, lambda: None)

    def test_named_types_republished_others_byte_identical(self):
        raw = plan(); before = copy.deepcopy(raw)
        rep, errs = self.run_it(raw, ["A", "C"])
        self.assertEqual(errs, [])
        self.assertEqual(rep["A"], dict(relays_before=3, relays_after=8, relays_changed=8, tree_matches_before=False, tree_matches_after=True))
        self.assertEqual(json.dumps(raw["partition_types"]["B"], sort_keys=True), json.dumps(before["partition_types"]["B"], sort_keys=True))

    def test_mismatch_after_is_an_error(self):
        rep, errs = self.run_it(plan(), ["A"], solved_matches=False)
        self.assertTrue(any("still differs" in e for e in errs))

    def test_unknown_type_and_type_without_tree(self):
        raw = plan(); del raw["partition_types"]["B"]["clock"]["landing_contract"]["collector_tree"]
        rep, errs = self.run_it(raw, ["B", "Z"])
        self.assertEqual(len(errs), 2); self.assertEqual(rep, {})

    def test_change_to_an_unnamed_type_is_caught(self):
        raw = plan()
        def republish(P, r, tn):
            r["partition_types"]["B"]["outline_um"] = [9, 9]          # a republish that touches another type
            return 1, 1, 0
        rep, errs = R.republish_types(raw, ["A"], republish, lambda P, r, tn: True, lambda: None)
        self.assertTrue(any("B: changed although not named" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
