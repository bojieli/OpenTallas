import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply_ops as A


class T(unittest.TestCase):
    def plan(self):
        return {"partition_types": {"a": {"x": 1}, "b": {"internal_stations": [{"k": 0}]}}}

    def test_add_creates_missing_internal_stations(self):
        P = self.plan()
        r = A.apply(P, [{"op": "add", "path": "/partition_types/a/internal_stations/0", "value": {"k": 1}},
                        {"op": "add", "path": "/partition_types/a/internal_stations/1", "value": {"k": 2}}])
        self.assertEqual(r[0], 2); self.assertEqual(r[2], 0)
        self.assertEqual(P["partition_types"]["a"]["internal_stations"], [{"k": 1}, {"k": 2}])

    def test_add_existing_list_appends_and_is_idempotent(self):
        P = self.plan()
        op = {"op": "add", "path": "/partition_types/b/internal_stations/1", "value": {"k": 9}}
        A.apply(P, [op]); r = A.apply(P, [op])
        self.assertEqual(P["partition_types"]["b"]["internal_stations"], [{"k": 0}, {"k": 9}]); self.assertEqual(r[0], 1)

    def test_add_gap_is_stale(self):
        P = self.plan()
        r = A.apply(P, [{"op": "add", "path": "/partition_types/b/internal_stations/5", "value": 1}])
        self.assertEqual(r[2], 1)

    def test_replace_old_check_and_missing_key(self):
        P = self.plan()
        r = A.apply(P, [{"path": "/partition_types/a/x", "old": 1, "value": 2},
                        {"path": "/partition_types/a/x", "old": 7, "value": 3},
                        {"path": "/partition_types/zz/internal_stations/0", "old": 1, "value": 2}])
        self.assertEqual((r[0], r[2]), (1, 2)); self.assertEqual(P["partition_types"]["a"]["x"], 2)

    def test_skip_type_and_remove_absent(self):
        P = self.plan()
        r = A.apply(P, [{"op": "remove", "path": "/partition_types/a/nokey"},
                        {"op": "add", "path": "/partition_types/a/y", "value": 1}], skip="^a$")
        self.assertEqual(r[1], 2)

    def test_testop_len_and_value_tap_split_guards(self):
        # C-TESTOP-KEYERR 11-29: tap_split.explicit_type_ops emits {"op":"test","len":N}; apply raised KeyError 'value'
        import tap_split
        P = {"partition_types": {"T": {"clock": {"tap_mode": "explicit", "taps": [{"name": "clk_t1", "xy": [1, 1]}, {"name": "clk_t4", "xy": [2, 2]}]}}}}
        ops = tap_split.explicit_type_ops("T", P["partition_types"]["T"]["clock"], [(5.0, 6.0)], 800)
        assert any(o["op"] == "test" and "len" in o for o in ops)
        ap, sk, st, stale = A.apply(P, ops)
        self.assertEqual((st, stale), (0, []))
        taps = P["partition_types"]["T"]["clock"]["taps"]
        self.assertEqual([t["name"] for t in taps], ["clk_t1", "clk_t4", "clk_t5"])
        self.assertEqual(P["partition_types"]["T"]["clock"]["tap_max_sinks"], 800)
        # a guard that no longer holds is reported stale, not silently applied
        ap, sk, st, stale = A.apply(P, [dict(op="test", path="/partition_types/T/clock/taps", len=2),
                                                dict(op="test", path="/partition_types/T/clock/tap_mode", value="grid"),
                                                dict(op="test", path="/partition_types/T/clock/nope", value=1)])
        self.assertEqual(st, 3)

    def test_plan_patch_accepts_len_test(self):
        import plan_patch, tap_split
        P = {"partition_types": {"T": {"clock": {"tap_mode": "explicit", "taps": [{"name": "clk_t2", "xy": [1, 1]}]}}}}
        ops = tap_split.explicit_type_ops("T", P["partition_types"]["T"]["clock"], [(5.0, 6.0)], 800)
        out = plan_patch.apply_row(P, {"row": "r", "ops": ops})
        self.assertEqual(len(out["partition_types"]["T"]["clock"]["taps"]), 2)
        with self.assertRaises(plan_patch.PatchError):
            plan_patch.apply_row(out, {"row": "r", "ops": ops[:1]})


if __name__ == "__main__":
    unittest.main()
