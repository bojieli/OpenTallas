"""shadow_compile on a small synthetic die tree: a planted unlisted consumer is found, a control is not flagged."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shadow_compile as SC  # noqa: E402

GEN = '''import json, sys
plan = json.load(open(sys.argv[1])); out = sys.argv[2]
cyc = {l["id"]: 2 + l.get("fixed_cycles", 0) for l in plan["lanes"]}
json.dump({"period_ps": plan["die"]["period_ps"], "lanes": {k: {"cycles": v} for k, v in cyc.items()}}, open(out + "/lat.json", "w"))
open(out + "/lat_pkg.sv", "w").write("".join("  localparam int LAT_%s = %d;\\n" % (k.upper(), v) for k, v in cyc.items())
                                     + "  localparam int CHAIN_CYCLES = %d;\\n" % sum(cyc.values()))
'''
BADGEN = '''import sys, json
plan = json.load(open(sys.argv[1]))
if any(l.get("fixed_cycles", 0) > 3 for l in plan["lanes"]): sys.exit(1)
open(sys.argv[2] + "/fragile.sv", "w").write("localparam int LAT_CHB_0 = 5;\\n")
'''


def make_tree(root):
    t = root / "src"
    (t / "plan").mkdir(parents=True)
    (t / "rtl").mkdir()
    lanes = [dict(id=f"chA_{i}", ports=[f"pa_{i}"]) for i in range(4)] + [dict(id="chB_0", ports=["pb_0"], fixed_cycles=3)] \
        + [dict(id=f"chA_{i}", ports=[f"pa_{i}"]) for i in range(4, 8)]
    lat = {l["id"]: dict(cycles=2 + l.get("fixed_cycles", 0)) for l in lanes}
    (t / "plan/plan.json").write_text(json.dumps(dict(die=dict(period_ps=833), lanes=lanes, latency=dict(lanes=lat), slots=[dict(stations=1)])))
    # planted unlisted consumers: a hand schedule, a hand RTL round trip, a period env
    (t / "rtl/hand_sched.json").write_text(json.dumps(dict(return_path_cycles=21, wait=dict(lane="chB_0", latency=5),
                                                           lane_latency_table={"chA_0": 2, "chA_1": 9},
                                                       latency=dict(rows=dict(x_return=21)))))
    (t / "rtl/hand_core.sv").write_text("module m;\n  localparam int RET_DELAY_CHB = 21; // chain\n"
                                        "  foo #(.LAT_CHB_0(5)) u();\nendmodule\n")
    (t / "rtl/run.env").write_text("CLK_PERIOD_PS=833\n")
    # control: numbers equal to lane values / sums under names that are not latency
    (t / "rtl/control.sv").write_text("module c;\n  localparam int WIDTH = 5;\n  localparam int NUM_BANKS = 21;\n"
                                      "  localparam int PORTS = 2;\nendmodule\n")
    (t / "rtl/depth.json").write_text(json.dumps(dict(lane="chB_0", ring_depth=5)))        # weak name: candidate, never LANE
    (t / "rtl/control.json").write_text(json.dumps(dict(chB_0=dict(width=5, rect_um=[0, 0, 5, 21]))))
    (t / "out").mkdir()
    (t / "out/old_lat.json").write_text(json.dumps(dict(period_ps=833, lanes={"chA_0": dict(cycles=7)})))   # stale committed copy
    (t / "copy.py").write_text("import shutil,sys; shutil.copyfile(sys.argv[1], sys.argv[2])")
    (t / "gen.py").write_text(GEN)
    (t / "badgen.py").write_text(BADGEN)
    return t


def config(t):
    return dict(die="SYN", trees=[dict(name="tree", src=str(t), writable=["plan/*", "out/*"])], plan="{tree}/plan/plan.json",
                extra_perturbations=[dict(name="stations", paths=["slots.*.stations"])],
                period=dict(base=833, to=839, edits=[dict(file="{tree}/plan/plan.json", path="die.period_ps")]),
                passes=[dict(name="gen", argv=["{python}", "{tree}/gen.py", "{tree}/plan/plan.json", "{gen}"], outputs=["{gen}/lat.json", "{gen}/lat_pkg.sv"]),
                        dict(name="fragile", argv=["{python}", "{tree}/badgen.py", "{tree}/plan/plan.json", "{gen}"], outputs=["{gen}/fragile.sv"]),
                        dict(name="commit", argv=["{python}", "{tree}/copy.py", "{gen}/lat.json", "{tree}/out/old_lat.json"], outputs=["{tree}/out/old_lat.json"])],
                scan=[dict(root="{tree}", globs=["rtl/*", "out/*"])], watch=[dict(artifact="rtl/control.sv", names="NUM_BANKS", derived_from="hand")],
                tables=[dict(artifact="rtl/hand_sched.json", prefix="latency.rows.", derived_from="path")],
                seeds=[dict(glob="rtl/run.env", kind="period env")], sums=[dict(name="chain", lanes=r"ch[AB]_\d+")],
                source_guard=[dict(root=str(t), globs=["**/*"])])


class ShadowPinsTest(unittest.TestCase):
    def test_s81_adopted_plan_is_used_for_all_edits_and_passes(self):
        cfg = json.loads((HERE / "shadow/s81.json").read_text())
        adopted = json.loads((HERE.parent / "die_plan/adopted_plans.json").read_text())["s81"]
        env = SC.source_env(dict(trees=[t for t in cfg["trees"] if "src" in t]), cfg["vars"])
        self.assertEqual(cfg["plan_sha256"], adopted["sha256"])
        self.assertEqual(SC.subst(cfg["plan"], env), adopted["path"])
        self.assertIn(Path(adopted["path"]).name, next(t for t in cfg["trees"] if t["name"] == "live")["files"])
        self.assertEqual(cfg["period"]["edits"][0]["file"], cfg["plan"])
        self.assertIn(cfg["plan"], cfg["passes"][0]["argv"])

    def test_stale_source_or_bind_fails_before_variants(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cfg = config(make_tree(root))
            plan = root / "src/plan/plan.json"
            cfg["plan_sha256"] = hashlib.sha256(plan.read_bytes()).hexdigest()
            cfg["bind_latency_sha256"] = hashlib.sha256(b"{}").hexdigest()
            env = dict(bind_dir=tmp)
            latency = root / "bind_latency.json"
            latency.write_text("{}")
            prov = root / "provenance_bind.json"
            prov.write_text(json.dumps(dict(provenance=dict(plan_sha256=cfg["plan_sha256"]))))
            SC.check_source_pins(cfg, env)
            for path, message in [(plan, "plan SHA"), (prov, "bind plan SHA"), (latency, "bind latency SHA")]:
                original = path.read_text()
                path.write_text(original.replace(cfg["plan_sha256"], "stale") + " ")
                with self.assertRaisesRegex(SC.ShadowError, message):
                    SC.run(cfg, env, root / "out")
                path.write_text(original)
            (root / "out/variants.json").write_text('[{"name":"base"}]')
            for opts in [dict(analyse_only=True), dict(rerun=["period"])]:
                with self.assertRaisesRegex(SC.ShadowError, "cached variants"):
                    SC.run(cfg, env, root / "out", **opts)
            latency.unlink()
            with self.assertRaisesRegex(SC.ShadowError, "cannot verify"):
                SC.run(cfg, env, root / "out")
            self.assertFalse((root / "out/var").exists())


class ShadowTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        root = Path(cls.tmp.name)
        cls.t = make_tree(root)
        cls.src_plan = (cls.t / "plan/plan.json").read_text()
        cls.rep = SC.run(config(cls.t), dict(python=sys.executable), root / "out", jobs=2)
        cls.out = root / "out"

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def rows(self, artifact, tier=None):
        return [r for r in self.rep["rows"] if r["artifact"] == artifact and (tier is None or r["tier"] == tier)]

    def test_planted_consumers_found(self):
        got = {(r["name"], r["tier"], r["changed"]) for r in self.rows("rtl/hand_sched.json")}
        self.assertIn(("latency", "LANE", "no"), got)
        self.assertIn(("return_path_cycles", "SUM", "no"), got)
        self.assertIn(("x_return", "SUM", "no"), got)                          # latency table ancestor names the number
        got = {(r["name"], r["tier"], r["changed"], r["owner"]) for r in self.rows("rtl/hand_core.sv")}
        self.assertIn(("RET_DELAY_CHB", "SUM", "no", "UNKNOWN"), got)
        self.assertIn(("LAT_CHB_0", "LANE", "no", "UNKNOWN"), got)
        self.assertEqual([r["tier"] for r in self.rows("rtl/run.env")], ["PERIOD"])
        self.assertIn(("chA_1", "STALE"), {(r["name"], r["tier"]) for r in self.rows("rtl/hand_sched.json")})

    def test_weak_name_is_only_a_candidate(self):
        self.assertEqual([r["tier"] for r in self.rows("rtl/depth.json")], ["NAMED"])

    def test_table_and_watch_rows(self):
        self.assertEqual([(r["name"], r["changed"]) for r in self.rows("rtl/hand_sched.json", "TABLE")], [("x_return", "no")])
        self.assertEqual([(r["name"], r["value"], r["changed"]) for r in self.rows("rtl/control.sv", "WATCH")], [("NUM_BANKS", 21, "no")])

    def test_stale_nested_lane_table(self):
        got = SC.classify(self.model(), "cycles", 9, ("latency", "lanes", "chA_0", "cycles"), "rtl/x.json")
        self.assertEqual(got[0], "STALE")
        self.assertIsNone(SC.classify(self.model(), "natural", 1, ("latency", "lanes", "chA_0", "natural"), "rtl/x.json"))

    def model(self):
        return SC.Model(config(self.t), dict(python=sys.executable, tree=str(self.t)))

    def test_seed_file_listed(self):
        self.assertEqual([(x["artifact"], x["changed"]) for x in self.rep["seeds"]], [("rtl/run.env", "no")])

    def test_stale_committed_copy(self):
        rows = self.rows("out/old_lat.json", "STALE")
        self.assertEqual([(r["name"], r["value"]) for r in rows], [("cycles", 7)])

    def test_control_not_flagged(self):
        self.assertEqual([r for r in self.rows("rtl/control.sv") if r["tier"] != "WATCH"], [])
        self.assertEqual(self.rows("rtl/control.json"), [])

    def test_regenerated_marked_moved_not_unlisted(self):
        rows = self.rows("gen/lat_pkg.sv")
        self.assertTrue(rows)
        self.assertEqual({r["tier"] for r in rows}, {"MOVED"})
        a0 = next(r for r in rows if r["name"] == "LAT_CHA_0")
        self.assertEqual((a0["changed"], a0["derived_from"], a0["owner"]), ("yes", "chA_#", "gen"))
        self.assertEqual({r["tier"] for r in self.rows("gen/lat.json")}, {"MOVED"})

    def test_failed_pass_is_not_measured(self):
        # fragile pass fails whenever chB_0 is perturbed (fixed 4 > 3): the two runs that should move it did not produce it
        rows = self.rows("gen/fragile.sv")
        self.assertEqual([(r["tier"], r["changed"]) for r in rows], [("REGEN", "NOT-MEASURED")])
        self.assertIn("fragile", next(v for v in self.rep["variants"] if v["name"] == "all")["failed"])

    def test_variants_and_source_untouched(self):
        self.assertEqual([v["name"] for v in self.rep["variants"]], ["base", "all", "class:chA_#", "class:chB_#", "stations", "period"])
        self.assertEqual((self.t / "plan/plan.json").read_text(), self.src_plan)
        self.assertTrue((self.out / "shadow.tsv").read_text().startswith("tier\tartifact"))

    def test_rerun_one_variant_keeps_the_others(self):
        rep = SC.run(config(self.t), dict(python=sys.executable), self.out, jobs=1, rerun=["period"])
        self.assertEqual([v["name"] for v in rep["variants"]], [v["name"] for v in self.rep["variants"]])
        self.assertEqual(len(rep["rows"]), len(self.rep["rows"]))

    def test_git_extract_and_file_list_tree(self):
        import subprocess
        with tempfile.TemporaryDirectory() as d:
            t = make_tree(Path(d))
            for a in (["init", "-q"], ["add", "-A"], ["-c", "user.email=a@b", "-c", "user.name=a", "commit", "-qm", "x"]):
                subprocess.run(["git", "-C", str(t), *a], check=True)
            cfg = config(t)
            cfg["trees"] = [dict(name="tree", git=["rtl/*", "gen.py", "badgen.py", "copy.py"]), dict(name="live", src=str(t / "plan"), files=["plan.json"])]
            cfg["plan"] = "{live}/plan.json"
            cfg["period"]["edits"][0]["file"] = "{live}/plan.json"
            cfg["passes"] = [dict(name="gen", argv=["{python}", "{tree}/gen.py", "{live}/plan.json", "{gen}"], outputs=["{gen}/lat.json", "{gen}/lat_pkg.sv"])]
            cfg["source_guard"] = []
            rep = SC.run(cfg, dict(python=sys.executable, repo=str(t)), Path(d) / "out", jobs=1, only=["all"])
            self.assertIn(("rtl/hand_core.sv", "LAT_CHB_0"), {(r["artifact"], r["name"]) for r in rep["rows"] if r["changed"] == "no"})
            self.assertFalse((Path(d) / "out/var/all/live/plan.json").exists())      # perturbed input dropped
            self.assertEqual((t / "plan/plan.json").read_text(), (Path(d) / "out/var/base/live/plan.json").read_text())

    def test_source_write_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            t = make_tree(Path(d))
            cfg = config(t)
            cfg["passes"] = [dict(name="w", argv=[sys.executable, "-c", "open(r'%s','a').write('x')" % (t / "rtl/control.sv")])]
            with self.assertRaises(SC.ShadowError):
                SC.run(cfg, dict(python=sys.executable), Path(d) / "out", jobs=1, only=["all"])


if __name__ == "__main__":
    unittest.main()
