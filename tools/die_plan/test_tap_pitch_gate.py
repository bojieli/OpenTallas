import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tap_pitch_gate as G  # noqa: E402


def plan(taps, landing=None, w=1000.0, h=1000.0):
    ty = {"outline_um": [w, h], "clock": {"edge_clocks": [{"port": n, "tap_um": [x, y]} for n, x, y in taps]}}
    if landing is not None:
        ty["clock"]["landing_contract"] = {"pins": [{"name": n, "xy_um": [x, y]} for n, x, y in landing]}
    return {"partition_types": {"t": ty}}


class TapPitchGate(unittest.TestCase):
    def test_coincident_taps_are_a_dup_site(self):
        # the KV case: cland_dn_1 and cland_dn_2 on one site of the S face
        h = G.check_plan(plan([("a", 979.104, 2.656), ("b", 979.104, 2.656)]))
        self.assertEqual([x["kind"] for x in h], ["dup_site"])

    def test_closer_than_080_fails_and_exactly_080_passes(self):
        self.assertEqual([x["kind"] for x in G.check_plan(plan([("a", 2.144, 100.0), ("b", 2.144, 100.79)]))], ["pitch"])
        self.assertEqual(G.check_plan(plan([("a", 2.144, 100.0), ("b", 2.144, 100.80)])), [])

    def test_same_name_in_both_lists_is_one_point(self):
        p = plan([("a", 2.144, 100.0)], landing=[("a", 2.144, 100.0)])
        self.assertEqual(G.check_plan(p), [])

    def test_inconsistent_positions_are_reported(self):
        p = plan([("a", 2.144, 100.0)], landing=[("a", 2.144, 104.0)])
        self.assertEqual([x["kind"] for x in G.check_plan(p)], ["inconsistent"])

    def test_side_by_side_pins_on_ns_faces_are_not_a_column_conflict(self):
        # 0.448 apart in x on the S face: different tracks, M7 pins are vertical
        p = plan([("a", 124.192, 2.656), ("b", 124.640, 2.656), ("c", 500.0, 500.0), ("d", 500.4, 500.2)])
        self.assertEqual(G.check_plan(p), [])

    def test_same_column_close_in_y_fails_on_any_face(self):
        p = plan([("a", 124.192, 2.656), ("b", 124.192, 3.232)])
        self.assertEqual([x["kind"] for x in G.check_plan(p)], ["pitch"])

    def test_sources_option_restricts_the_points(self):
        p = plan([("a", 2.144, 100.0)], landing=[("b", 2.144, 100.0)])
        self.assertEqual([x["kind"] for x in G.check_plan(p)], ["dup_site"])
        self.assertEqual(G.check_plan(p, sources=("edge_clocks",)), [])

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            bad = os.path.join(d, "bad.json")
            ok = os.path.join(d, "ok.json")
            with open(bad, "w") as f:
                json.dump(plan([("a", 2.144, 100.0), ("b", 2.144, 100.0)]), f)
            with open(ok, "w") as f:
                json.dump(plan([("a", 2.144, 100.0), ("b", 2.144, 101.0)]), f)
            run = lambda f: subprocess.run([sys.executable, "-I", os.path.join(HERE, "tap_pitch_gate.py"), "--raw", f], capture_output=True).returncode
            self.assertEqual((run(bad), run(ok), run(os.path.join(d, "none.json"))), (1, 0, 2))


QC = os.path.join(HERE, "..", "..", "physical/die_plan/qwen_compute/plan_of_record/plan_qc52.json")


class EffectivePlan(unittest.TestCase):
    """PR-REVIEW-2: the verdict is on the plan as schema.Plan loads it (separate_pins slides overlapping landing pins), not on the JSON text."""

    def test_default_loads_through_schema_plan_and_raw_is_opt_in(self):
        from types import SimpleNamespace
        import landing_contract as LC
        p = plan([], landing=[("a", 20.064, 50.0), ("b", 20.064, 50.0)], w=777.6, h=518.4)
        for q in p["partition_types"]["t"]["clock"]["landing_contract"]["pins"]:
            q.update(dir="out", kind="ctl", layer="M7", epoch=False)
        P = SimpleNamespace(types=p["partition_types"], layers={"M7": {"dir": "V", "pitch_um": 0.064, "offset_um": 0.032}}, layer_budget={"partition_signal_max": "M7"})
        slid = LC.separate_pins(P, "t")
        self.assertIsNotNone(slid)
        old = G.load_effective
        G.load_effective = lambda path: {"partition_types": {"t": slid}}
        try:
            with tempfile.TemporaryDirectory() as d:
                f = os.path.join(d, "p.json")
                json.dump(p, open(f, "w"))
                self.assertEqual(G.main([f, "--sources", "landing_contract"]), 0)           # effective: the loader already separated them
                self.assertEqual(G.main([f, "--sources", "landing_contract", "--raw"]), 1)   # the text still has the two on one site
        finally:
            G.load_effective = old

    @unittest.skipUnless(os.path.exists(QC), "QC plan of record not in this checkout")
    def test_real_qc_plan_text_has_more_hits_than_the_plan_the_kit_sees(self):
        raw = G.check_plan(json.load(open(QC)), sources=("edge_clocks",))
        eff = G.check_plan(G.load_effective(QC), sources=("edge_clocks",))
        self.assertGreater(len(raw), len(eff))


if __name__ == "__main__":
    unittest.main()
