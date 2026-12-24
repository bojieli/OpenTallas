"""subst_grown_row: a grown row substituted into a plan keeps every face window where it was in the die frame (origin + window)."""
import copy, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import subst_grown_row as S

GX, GY = 751.68, 613.44          # t3 / t5 style growth


def base_plan():
    row = {"outline_um": [1000.0, 1200.0], "buses": [{"name": "n", "face": "N", "window_um": [100.0, 200.0]}, {"name": "e", "face": "E", "window_um": [300.0, 400.0]}]}
    return {"partitions": [{"name": "a", "type": "T", "orient": "R0", "origin_um": [5000.0, 6000.0]},
                           {"name": "b", "type": "T", "orient": "MY", "origin_um": [9000.0, 6000.0]},
                           {"name": "o", "type": "U", "orient": "R0", "origin_um": [0.0, 0.0]}],
            "partition_types": {"T": row, "U": {"outline_um": [10.0, 10.0]}}}


def grown_row(ax, ay):
    """what grow.py --mode=extend makes of the row: outline grows, a window on a MOVING face follows it (high anchor: translation by the growth)"""
    r = copy.deepcopy(base_plan()["partition_types"]["T"]); r["outline_um"] = [1000.0 + GX, 1200.0 + GY]
    for b in r["buses"]:
        sft = (GY if ay == "high" else 0.0) if b["face"] in ("E", "W") else (GX if ax == "high" else 0.0)
        b["window_um"] = [round(v + sft, 4) for v in b["window_um"]]
    return r


def die_windows(plan, name):
    p = next(p for p in plan["partitions"] if p["name"] == name); t = plan["partition_types"][p["type"]]
    along = {"N": 0, "S": 0, "E": 1, "W": 1}
    return {b["name"]: [round(p["origin_um"][along[b["face"]]] + v, 4) for v in b["window_um"]] for b in t["buses"]}


def row_only(base, grown, tn):          # the substitution that was wrong
    o = copy.deepcopy(base); o["partition_types"][tn] = grown["partition_types"][tn]; return o


class Subst(unittest.TestCase):
    def setUp(self):
        self.base = base_plan()

    def grown(self, ax, ay):
        g = copy.deepcopy(self.base); g["partition_types"]["T"] = grown_row(ax, ay); return g

    def test_row_only_substitution_moves_the_windows_in_the_die_frame(self):      # the fault: this must stay visible
        g = self.grown("high", "high"); o = row_only(self.base, g, "T")
        self.assertNotEqual(die_windows(o, "a"), die_windows(self.base, "a"))

    def test_substitution_keeps_die_frame_windows_for_every_anchor(self):
        for ax in ("low", "high"):
            for ay in ("low", "high"):
                with self.subTest(ax=ax, ay=ay):
                    out, moved = S.substitute(self.base, self.grown(ax, ay), "T", ax, ay)
                    for n in ("a", "b"): self.assertEqual(die_windows(out, n), die_windows(self.base, n), n)
                    self.assertEqual(len(moved), 2)
                    self.assertEqual(next(p for p in out["partitions"] if p["name"] == "o")["origin_um"], [0.0, 0.0])      # other types untouched
                    self.assertEqual(out["partition_types"]["T"], grown_row(ax, ay))

    def test_high_anchor_moves_origin_by_minus_growth(self):
        out, moved = S.substitute(self.base, self.grown("high", "low"), "T", "high", "low")
        self.assertEqual(moved[0], ("a", [5000.0, 6000.0], [round(5000.0 - GX, 4), 6000.0]))

    def test_already_grown_base_row_is_not_moved_again(self):
        g = self.grown("high", "high"); once, _ = S.substitute(self.base, g, "T", "high", "high")
        twice, moved = S.substitute(once, g, "T", "high", "high")
        self.assertEqual(twice, once); self.assertTrue(all(o == n for _, o, n in moved))

    def test_refusals(self):
        g = self.grown("high", "high")
        with self.assertRaises(ValueError): S.substitute(self.base, g, "Q", "high", "high")
        b = copy.deepcopy(self.base); del b["partitions"][0]["origin_um"]
        with self.assertRaises(ValueError): S.substitute(b, g, "T", "high", "high")

    def test_cli_writes_the_file_and_refuses_without_anchors(self):
        d = tempfile.mkdtemp(); bp, gp, op = (os.path.join(d, n) for n in ("b.json", "g.json", "o.json"))
        json.dump(self.base, open(bp, "w")); json.dump(self.grown("high", "low"), open(gp, "w"))
        run = lambda *a: subprocess.run([sys.executable, "-I", os.path.join(HERE, "subst_grown_row.py"), *a], capture_output=True, text=True)
        r = run(bp, gp, "T", op, "--anchor-x=high", "--anchor-y=low"); self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(die_windows(json.load(open(op)), "a"), die_windows(self.base, "a")); self.assertIn("SUBST-ORIGIN a", r.stdout)
        self.assertEqual(run(bp, gp, "T", op).returncode, 2)


if __name__ == "__main__":
    unittest.main()
