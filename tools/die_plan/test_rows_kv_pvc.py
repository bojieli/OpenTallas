from collections import defaultdict
import copy
import unittest

from bind import Binder
import r8_regen_pvc
import rows_kv_pvc


class PvcRowsTest(unittest.TestCase):
    def test_join_trunk_replacement_is_exact_and_idempotent(self):
        prior = {"side": "sink", "inst": "join", "port": "go", "D": 2, "bits": [0, 0]}
        next_row = dict(prior, D=1)
        extra = dict(prior, inst="trunk", D=18)
        kept = dict(prior, inst="unrelated")
        plan = {"partition_types": {"pv": {"relay_depth": [prior, kept]}}}
        ledger = {"type_rows": {"pv": {
            "replace_exact_rows": [prior], "insert_rows": [next_row, extra],
            "added_register_bits_per_instance": 17,
        }}}
        for _ in range(2):
            rows_kv_pvc.relay_rows(plan, ledger, {"pv"})
            self.assertEqual(plan["partition_types"]["pv"]["relay_depth"], [kept, next_row, extra])
        plan["partition_types"]["pv"]["relay_depth"][1] = dict(prior, D=3)
        with self.assertRaisesRegex(ValueError, "unexpected relay row"):
            rows_kv_pvc.relay_rows(plan, ledger, {"pv"})

    def setUp(self):
        self.local = {
            "id": "INNER:local", "sink": "bank0", "sink_part": "local",
            "src_part": "local", "sink_port": "s0__pv2", "sink_bits": [[128, 255]],
            "source": "vp0", "source_port": "out_v_hi", "asbuilt": 60, "landed": 55,
        }
        self.target = {
            "id": "stale", "sink": "bank0", "sink_part": "local", "src_part": "east",
            "sink_port": "s0__pv2", "sink_bits": [[0, 127]], "source": "vp1.out_v_lo",
            "asbuilt": 60, "bound": 43, "landed": 97, "lane": "OLD",
        }
        path = {
            "sink": "bank0", "port": "s0__pv2", "lo": 128, "hi": 255,
            "source": "vp0.out_v_hi", "target": 59, "pipe_v": 4, "intra": True,
            "source_lo": 384,
        }
        self.recipe = rows_kv_pvc.v_recipe(
            {"schema": "r8-test", "die": "qwen_kvsys", "members": [self.target, self.local]},
            {"local"}, [path],
        )
        self.groups = {"die": "qwen_kvsys", "landing": [{
            "sink": "bank0", "sink_part": "local", "src_part": "east", "members": [
                self.member(0, 47, 44, "A"), self.member(48, 127, 46, "B"),
            ],
        }]}

    @staticmethod
    def member(lo, hi, bound, lane):
        return {"sink_port": "s0__pv2", "source": "vp1.out_v_lo", "sink_bits": [[lo, hi]],
                "asbuilt_stages": 60, "bound_stages": bound, "lane": lane}

    def test_inner_rows_check_exact_source_pin_and_requested_bit_range(self):
        local = self.recipe["inner_targets"][0]
        binder = Binder.__new__(Binder)
        binder.cpart = {0: "local"}
        binder.intra_dly = defaultdict(set)
        binder.errors = []
        binder.sinks = {
            (0, "s0__pv2", bit): ("int", 1, "out_v_hi", 384 + bit - 128, 60)
            for bit in range(128, 256)
        }
        binder.sinks[0, "s0__pv2", 127] = ("int", 1, "out_v_hi", 383, 60)
        binder.sinks[0, "s0__pv2", 255] = ("int", 1, "out_v_lo", 511, 60)
        stats = {"stale": 0}
        binder._apply_inner([local], {"bank0": 0, "vp0": 1}, stats)
        self.assertEqual(stats["stale"], 1)
        self.assertEqual(binder.sinks[0, "s0__pv2", 127][-1], 60)
        self.assertEqual(binder.sinks[0, "s0__pv2", 128][-1], 55)
        self.assertEqual(binder.sinks[0, "s0__pv2", 255][-1], 60)
        self.assertEqual(binder.pv_shared_v_ports, {(1, "out_v_hi")})
        self.assertEqual(binder.intra_dly["local"],
                         {(1, "out_v_hi", 60), (1, "out_v_hi", 55), (1, "out_v_lo", 60)})

    def test_regeneration_rekeys_split_crossings_and_preserves_age(self):
        table = r8_regen_pvc.regenerate(self.recipe, self.groups, "a" * 64)
        local, a, b = table["members"]
        self.assertEqual(local, dict(self.local, source_lo=384, share_source_taps=True))
        self.assertEqual(a["id"], "bank0.s0__pv2[0:47]<-vp1.out_v_lo@60")
        self.assertEqual((a["lane"], b["lane"]), ("A", "B"))
        self.assertEqual((a["pad"], b["pad"]), (53, 51))
        self.assertEqual((a["landed"], b["landed"]), (97, 97))
        self.assertEqual(table, r8_regen_pvc.regenerate(table, self.groups, "a" * 64))

    def test_regeneration_rejects_missing_source_bits_and_unreachable_target(self):
        groups = copy.deepcopy(self.groups)
        groups["landing"][0]["members"][1]["source"] = "different_vport.out_v_lo"
        with self.assertRaisesRegex(ValueError, "missing from fresh"):
            r8_regen_pvc.regenerate(self.recipe, groups, "census")
        groups["landing"][0]["members"][0]["bound_stages"] = 98
        with self.assertRaisesRegex(ValueError, "precedes bound"):
            r8_regen_pvc.regenerate(self.recipe, groups, "census")

    def test_regeneration_rejects_duplicate_recipe_destination(self):
        self.recipe["receiver_targets"] *= 2
        with self.assertRaisesRegex(ValueError, "Duplicate PV V target"):
            r8_regen_pvc.regenerate(self.recipe, self.groups, "census")


if __name__ == "__main__":
    unittest.main()
