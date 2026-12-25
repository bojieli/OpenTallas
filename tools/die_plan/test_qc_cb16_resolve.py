"""CB16 phase re-solve consumer (qc_cb16_resolve.py) on a three-tile miniature tree, standalone and through the QC adapter.

  dvs.u_s -> tap of c16_A.u_t_0_1 (partition p0) and c16_A.u_t_1_1 (p1); node c16_A.u_t_0_0 (p0) adds
  n_a <- u_t_0_1.t_out (inside p0) and n_b <- u_t_1_1.t_out (crossing p1 -> p0, lane lc); root -> dvs.u_r."""
import copy
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "tools/autoloop"), str(ROOT / "tools/autoloop/adapters")]
import land_r8_derive as DR  # noqa: E402
import qc_cb16_resolve as C  # noqa: E402

TOOL = str(HERE / "qc_cb16_resolve.py")
TN = "cbn_q00__x"
MUTS = ("stale-phase-table", "one-leg-not-shifted", "one-lane-missed", "half-word")
S, S1 = "dvs_E0.u_core.u_sub.u_xh0", "dvs_E0.u_core.u_sub.u_xh1"
T01, T11, T00 = "c16_A.u_t_0_1", "c16_A.u_t_1_1", "c16_A.u_t_0_0"
# (lane, sink leaf, port, source pin, as-built, bound, source partition, sink partition)
CROSS = [("la", T01, "tap", S + ".s_d", 1, 2, "src", "p0"), ("lb", T11, "tap", S1 + ".s_d", 1, 3, "src", "p1"),
         ("lc", T00, "n_b", T11 + ".t_out", 2, 3, "p1", "p0"), ("ld", "dvs.u_r", "rs", T00 + ".n_y", 1, 2, "p0", "src")]


def bus(name, d):
    return {"name": name, "dir": d, "width": 2, "kind": "data", "face": "N", "layers": ["M5"], "window_um": [1, 2]}


def plan():
    o = [100, 100]
    types = {"src": {"outline_um": o, "buses": [bus("y_o", "out"), bus("rs_i", "in")], "ft_slots": []},
             "leaf": {"outline_um": o, "buses": [bus("t_i", "in"), bus("y_o", "out")], "ft_slots": []},
             TN: {"outline_um": o, "buses": [bus("t_i", "in"), bus("nb_i00", "in"), bus("y_o", "out")], "ft_slots": []}}
    parts = [{"name": n, "type": t, "origin_um": [0, 0]} for n, t in (("src", "src"), ("p0", TN), ("p1", "leaf"))]
    where = {"la": ("src", "p0", "t_i"), "lb": ("src", "p1", "t_i"), "lc": ("p1", "p0", "nb_i00"), "ld": ("p0", "src", "rs_i")}
    ports, lanes = [], []
    for lid, (s, d, b) in where.items():
        ports.append({"id": lid + "__0", "src": {"part": s, "bus": "y_o"}, "dst": {"part": d, "bus": b}, "width": 2, "kind": "data"})
        lanes.append({"id": lid, "ports": [lid + "__0"], "fixed_cycles": 4})
    p = {"name": "mini", "partition_types": types, "partitions": parts, "ports": ports, "lanes": lanes, "clock": {},
         "latency": {}, "die": {"name": "mini", "outline_um": [2000, 2000], "reach_um": 405, "period_ps": 833}}
    import gen as G
    import schema as Sc
    p["latency"]["lanes"] = G.latency_table(Sc.Plan(p))
    return p


def regen_record(o0=0):
    """param_regen.json of the bind: S_PAD = o0 on column 0 (only non-zero values are listed as changed params)"""
    return {"changed": [{"inst": S, "param": "S_PAD", "asbuilt": "0", "bound": o0}] if o0 else [], "derived": [],
            "record": {"qc_fabric_transport": {"slices": {"E0": {"column_pads": {"S": [o0, 0, 0, 0], "N": [0, 0, 0, 0]},
                                                                  "roots": {}}}}}}


def fixture(d, na_pad=1, o0=0):
    """a finished bind + die tree.  Shifts: tap p0 +1, tap p1 +2, lc +1: n_b arrives at +3, n_a at +1 + na_pad.
    na_pad=2 is the coherent base; na_pad=1 is the stale table."""
    d = Path(d)
    bind, tree = d / "bind", d / "src"
    bind.mkdir(parents=True)
    (tree / "rt").mkdir(parents=True)
    sinks = {}

    def pin(leaf, port, src, depth):
        for b in range(2):
            sinks["%s.%s[%d]" % (leaf, port, b)] = ["pin", "%s[%d]" % (src, b), depth, False]
    land = {}
    for lane, leaf, port, src, asb, bound, sp, dp in CROSS:
        if leaf.startswith("c16_"):
            pin(leaf, port, src, bound)
        land.setdefault((leaf, sp, dp), []).append(dict(sink_port=port, sink_bits=[[0, 1]], source=src, source_bits=[[0, 1]],
                                                        asbuilt_stages=asb, bound_stages=bound, landed_stages=bound, lane=lane))
    pin(T00, "n_a", T01 + ".t_out", 1 + na_pad)
    bg = dict(schema="opentallas.die_plan.bus_groups.v1", die="mini", replica=[],
              landing=[dict(sink=k[0], src_part=k[1], sink_part=k[2], members=v) for k, v in sorted(land.items())],
              internal=[dict(sink=T00, sink_port="n_a", source=T01 + ".t_out", asbuilt_stages=1, landed_stages=1 + na_pad)])
    (bind / "bind_sinks.json").write_text(json.dumps(sinks))
    (bind / "param_regen.json").write_text(json.dumps(regen_record(o0)))
    (bind / "bus_groups.json").write_text(json.dumps(bg))
    (bind / "bind_names.json").write_text(json.dumps({"p0.a": T00, "p0.b": T01, "p1.a": T11}))
    p = plan()
    (tree / "plan.json").write_text(json.dumps(p, indent=1) + "\n")
    (bind / "provenance_bind.json").write_text(json.dumps({"provenance": {"plan_sha256": hashlib.sha256((tree / "plan.json").read_bytes()).hexdigest()}}))
    text, _ = DR.derive(p, bg, DR.options({}))
    (tree / "rt/r8.json").write_text(text)
    inner = dict(id="INNER:p0:%s.n_a<-%s@1" % (T00, T01), sink=T00, sink_part="p0", src_part="p0", sink_port="n_a",
                 sink_bits=[], source=T01, asbuilt=1, bound=1, pad=na_pad, landed=1 + na_pad, lane=None, tree_align=na_pad)
    (tree / "rt/cb16.json").write_text(json.dumps(dict(die="mini", kind="cb16_tree_align_pads", members=[inner]), indent=1))
    # a second extra table of the live form: INNER members with `landed` only, no pad (qc zz_extra_red_plus2_c4)
    other = dict(id="INNER:src:dvs.u_x.f<-dvs.u_y@0", sink="dvs.u_x", sink_port="f", source="dvs.u_y", asbuilt=0, landed=2)
    (tree / "rt/other.json").write_text(json.dumps(dict(members=[other])))
    (tree / "rt/ab.json").write_text(json.dumps(dict(land_r8="rt/r8.json", land_r8_extra=["rt/cb16.json", "rt/other.json"])))
    return str(bind), str(tree)


def lag(path, entries=True):
    e = [dict(type=TN, scope="lane:%s:nb_i00" % TN, delta_cycles=1, rate=1, access_cycles=1, request=TN + "/0/r1")]
    Path(path).write_text(json.dumps(dict(schema="autoloop.lag.v1", die="QC", plan="", entries=e if entries else [])))
    return str(path)


def tool(*args):
    return subprocess.run([sys.executable, "-B", TOOL, *args], capture_output=True, text=True, cwd=str(ROOT))


class Resolve(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix="cb16_"))
        self.addCleanup(shutil.rmtree, self.d, True)

    def regen(self, na_pad=2, entries=True, extra=(), sub="x"):
        bind, tree = fixture(self.d / sub, na_pad)
        out = self.d / sub / "out"
        r = tool("regen", "--bind", bind, "--tree", tree, "--asbuilt", "rt/ab.json", "--plan", "plan.json",
                 "--lag", lag(self.d / sub / "lag.json", entries), "--out", str(out), *extra)
        return r, out, Path(tree)

    def test_empty_lag_is_byte_identical(self):
        r, out, tree = self.regen(entries=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual((out / "tables/rt/cb16.json").read_bytes(), (tree / "rt/cb16.json").read_bytes())

    def test_one_leg_staged_pads_the_other_and_moves_the_root(self):
        r, out, tree = self.regen()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        rep = json.loads((out / "resolve.json").read_text())
        self.assertEqual(rep["lanes"], {"lc": 1})
        self.assertEqual(rep["adds"], {T00 + " n_a": 1})
        self.assertEqual(rep["root_added"], {"c16_A": 1})
        self.assertEqual(rep["types_pads_changed"], [TN])
        self.assertEqual(len(rep["root_calendar_open"]), 1)
        m = json.loads((out / "tables/rt/cb16.json").read_text())["members"][0]
        self.assertEqual((m["pad"], m["landed"], m["tree_align"]), (3, 4, 3))
        for side in ("ref", "on"):
            self.assertEqual(tool("check", "--dir", str(out), "--side", side).returncode, 0, side)
        for name in MUTS:
            c = tool("check", "--dir", str(out), "--mutate", name)
            self.assertEqual(c.returncode, 1, name + c.stdout)
            self.assertIn("FAIL", c.stdout)

    def test_stale_base_is_refused_then_repaired_on_request(self):
        r, _, _ = self.regen(na_pad=1, sub="a")
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("BASE-INCOHERENT", r.stdout)
        bind, tree = str(self.d / "a/bind"), str(self.d / "a/src")
        a = tool("audit", "--bind", bind, "--tree", tree, "--asbuilt", "rt/ab.json")
        self.assertEqual(a.returncode, 1, a.stdout)
        r, out, _ = self.regen(na_pad=1, extra=("--repair-base",), sub="b")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        rep = json.loads((out / "resolve.json").read_text())
        self.assertEqual(rep["base_repair"]["edges_changed"], {T00 + " n_a": 1})
        self.assertEqual(rep["adds"], {T00 + " n_a": 1})
        self.assertEqual(tool("check", "--dir", str(out)).returncode, 0)

    def test_plan_row_installs_the_resolved_table_only_on_request(self):
        for sub, extra, pad in (("off", (), 2), ("on", ("--cb16-asbuilt", "rt/ab.json"), 3)):
            bind, tree = fixture(self.d / sub, 2)
            args = [sys.executable, "-B", str(HERE / "rows_autoloop_lane.py"), "plan.json", str(self.d / sub / "out.json"),
                    str(self.d / sub / "rep.json"), "--die", "QC", "--lag", lag(self.d / sub / "lag.json")]
            if extra:
                args += ["--cb16-bind", bind, *extra]
            r = subprocess.run(args, capture_output=True, text=True, cwd=tree)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(json.loads(Path(tree, "rt/cb16.json").read_text())["members"][0]["pad"], pad, sub)

    def test_column_head_pad_is_read_from_the_bind_and_never_assumed(self):
        bind, tree = fixture(self.d / "h", 1, o0=1)             # S_PAD 1 on column 0: coherent with the 1-cycle table
        audit = lambda: tool("audit", "--bind", bind, "--tree", tree, "--asbuilt", "rt/ab.json")
        a = audit()
        self.assertEqual(a.returncode, 0, a.stdout + a.stderr)
        p = Path(bind, "param_regen.json")
        p.write_text(json.dumps(regen_record(0)))               # the offset dropped: the old (false) verdict
        self.assertEqual(audit().returncode, 1)
        p.write_text(json.dumps(dict(regen_record(1), changed=[])))      # entry missing, record says 1
        a = audit()
        self.assertEqual(a.returncode, 3, a.stdout)
        self.assertIn("lacks the S_PAD entry", a.stdout)
        p.write_text("{}")
        self.assertIn("SOURCE-OFFSET", audit().stdout)
        p.unlink()
        a = audit()
        self.assertEqual(a.returncode, 3, a.stdout)
        self.assertIn("param_regen.json is absent", a.stdout)

    def test_tables_that_do_not_reproduce_the_bind_are_refused(self):
        bind, tree = fixture(self.d / "m", 2)
        s = json.loads(Path(bind, "bind_sinks.json").read_text())
        for k in list(s):
            if k.startswith(T00 + ".n_a"):
                s[k][2] += 1
        Path(bind, "bind_sinks.json").write_text(json.dumps(s))
        r = tool("regen", "--bind", bind, "--tree", tree, "--asbuilt", "rt/ab.json", "--plan", "plan.json",
                 "--lag", lag(self.d / "lag.json"), "--out", str(self.d / "o"))
        self.assertEqual(r.returncode, 3)
        self.assertIn("BASE-MODEL", r.stdout)


class LiveR002m(unittest.TestCase):
    """the CB16 timing graph of the live QC bind r002m (depths, as-built depths, head pads, roots record), pinned in
    fixtures/qc_cb16_r002m.json.gz.  Controls are lane QC-CB16's bench strap cases (claude/qc-cb16-bench-1203:
    runs.sh C1 +SBF=2, C2 +STN=0), which FAILED in simulation while the bound straps (1) PASSED."""

    @classmethod
    def setUpClass(cls):
        with gzip.open(HERE / "fixtures/qc_cb16_r002m.json.gz", "rt") as f:
            cls.fx = json.load(f)

    def graph(self):
        edges = {"%s %s" % (l, p): dict(leaf=l, port=p, src=s, sport=sp, depth=d, asbuilt=a)
                 for l, p, s, sp, d, a in self.fx["edges"]}
        g = dict(edges=edges)
        g["source_offsets"] = C.source_offsets(g, self.fx["param_regen"])
        return g

    def run_model(self, g, strap=None):
        dep = {k: [(None, e["depth"])] for k, e in g["edges"].items()}
        for key, new in (strap or {}).items():
            dep[key] = [(None, g["edges"][key]["depth"] + new - 1)]          # bound strap value is 1
        sig, legs = C.arrivals(g, C.shifts(g, dep))
        return sig, legs, [n for n, _ in C.misaligned(legs)]

    def test_all_nodes_aligned_and_roots_match_the_bind_record(self):
        g = self.graph()
        sig, legs, bad = self.run_model(g)
        self.assertEqual((len(legs), bad), (720, []))
        self.assertEqual(C.record_roots(g, sig, self.fx["param_regen"]), (48, 48))

    def test_without_the_head_pads_the_old_false_192_returns(self):
        g = self.graph()
        g["source_offsets"] = {}
        sig, legs, bad = self.run_model(g)
        self.assertEqual(len(bad), 192)
        self.assertIn("c16_E0_0.u_t_0_1", bad)
        self.assertLess(C.record_roots(g, sig, self.fx["param_regen"])[0], 48)

    def test_bench_strap_controls_are_flagged(self):
        _, legs, bad = self.run_model(self.graph(), {"c16_E0_0.u_t_0_1 n_a": 2})          # C1
        self.assertIn("c16_E0_0.u_t_0_1", bad)
        self.assertEqual(legs["c16_E0_0.u_t_0_1"]["n_a"] - legs["c16_E0_0.u_t_0_1"]["n_b"], 1)
        _, legs, bad = self.run_model(self.graph(), {"c16_E0_2.u_t_0_1 n_a": 0})          # C2
        self.assertIn("c16_E0_2.u_t_0_1", bad)
        self.assertEqual(legs["c16_E0_2.u_t_0_1"]["n_a"] - legs["c16_E0_2.u_t_0_1"]["n_b"], -1)


@unittest.skipUnless(shutil.which("iverilog"), "iverilog needed for the plan bench")
class Adapter(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix="cb16a_"))
        self.addCleanup(shutil.rmtree, self.d, True)
        self.bind, self.tree = fixture(self.d / "f", 2)
        cfg = {"dies": {"qwen_compute": {"src": self.tree, "plan": self.tree + "/plan.json",
                                         "kit_rtl": {"bind_out": self.bind, "asbuilt": self.tree + "/rt/ab.json"}}}}
        (self.d / "cfg.json").write_text(json.dumps(cfg))
        self.env = dict(os.environ)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(self.env)))

    def apply(self, config, name):
        import dieplan
        import qc
        from test_qc_head import one, request
        os.environ["AUTOLOOP_CB16_CONFIG"] = config
        req = request("QC", TN, [one("r1", "u_bin_nb_i00.q", "u_lpad_nb_i00.r[0]")])
        out = self.d / name
        return req, out, dieplan.run_apply(qc.DIE, req, json.loads(Path(self.tree, "plan.json").read_text()),
                                           self.tree + "/plan.json", str(out), str(ROOT), lag_table=False)

    def test_without_consumer_config_refused_as_before(self):
        _, _, resp = self.apply(str(self.d / "absent.json"), "n")
        self.assertEqual(resp["results"][0]["status"], "REFUSED")
        self.assertTrue(resp["results"][0]["reason"].startswith("NO-CONSUMER: %s.nb_i00 is a leg" % TN))
        self.assertEqual(resp["exact"], {})

    def test_applied_with_consumer_exact_layers_pass_and_lag_is_predicted(self):
        import exact_check
        _, out, resp = self.apply(str(self.d / "cfg.json"), "y")
        self.assertEqual(resp["results"][0]["status"], "WIDENED", resp["results"][0]["reason"])
        self.assertEqual(resp["x_cb16"]["cluster_root_added"], {"c16_A": 1})
        self.assertFalse(resp["x_cb16"]["repair_base"])
        v = exact_check.check_response(str(out / "cut_response.json"), str(self.d / "exact"), root=str(ROOT), runner="local")
        # every layer the consumer can show passes; the lag itself is PREDICTED (no re-bound die read back yet), which
        # exact_check judges CHECK-BLIND (INPUT-SCHEMA v1.4) -- and that is the only unobserved cell
        self.assertEqual({k: x["verdict"] for k, x in v["layers"].items() if x["verdict"] != "PASS"}, {}, json.dumps(v)[:4000])
        self.assertEqual(v["verdict"], "CHECK-BLIND")
        self.assertFalse(v["blind"])
        self.assertEqual([u.split(" | ")[2].split(" ")[0] for u in v["unobserved"]], ["PREDICTED-LAG"])

    def test_lane_stage_with_lockup_removal_is_check_blind_not_fail_or_pass(self):
        """the shape of the live cbn_q00__cldbcda913 request: a lane stage, a core-input lockup and a reset-start hop"""
        import dieplan
        import exact_check
        import qc
        from test_qc_head import one, request
        pf = Path(self.tree, "plan.json")
        p = json.loads(pf.read_text())
        p["clock"] = {"core_input_lockup": {"no_latch": [], "latch_except_hb4": {"m": {"n_a": 2}},
                                            "latch_except_hb4_by_type": {TN: {"m": {"n_b": 3}}}}}
        pf.write_text(json.dumps(p, indent=1) + "\n")
        Path(self.bind, "provenance_bind.json").write_text(
            json.dumps({"provenance": {"plan_sha256": hashlib.sha256(pf.read_bytes()).hexdigest()}}))
        os.environ["AUTOLOOP_CB16_CONFIG"] = str(self.d / "cfg.json")
        req = request("QC", TN, [one("r1", "u_bin_nb_i00.q", "u_lpad_nb_i00.r[0]"),
                                 one("r2", "u_bound.u_lk_nk_u_t_0_0_n_b/q[1]$_DLATCH_N_", "u_bound.u_t00", family="MACRO"),
                                 one("r3", "/cland_fstart_in_na_i00", "u_bound.u_cland_na_i00/t_rst_n")])
        out = self.d / "mixed"
        resp = dieplan.run_apply(qc.DIE, req, json.loads(pf.read_text()), str(pf), str(out), str(ROOT), lag_table=False)
        self.assertEqual([r["status"] for r in resp["results"]], ["WIDENED", "WIDENED", "REFUSED"])
        v = exact_check.check_response(str(out / "cut_response.json"), str(self.d / "exact"), root=str(ROOT), runner="local")
        self.assertEqual({k: x["verdict"] for k, x in v["layers"].items() if x["verdict"] != "PASS"}, {}, json.dumps(v)[:4000])
        self.assertEqual(v["verdict"], "CHECK-BLIND")
        self.assertFalse(v["blind"])
        # the lockup removal stays unproven in its own right, not merely behind the predicted lag
        latch = [c for c in v["coverage"] if c["entry"] == "latch:" + TN]
        self.assertTrue(latch)
        self.assertEqual({c["status"] for c in latch}, {"UNOBSERVED"}, latch)

    def test_stale_live_table_refuses_the_cut(self):
        shutil.rmtree(self.d / "f")
        self.bind, self.tree = fixture(self.d / "f", 1)
        _, out, resp = self.apply(str(self.d / "cfg.json"), "s")
        self.assertEqual(resp["results"][0]["status"], "REFUSED")
        self.assertIn("BASE-INCOHERENT", resp["results"][0]["reason"])
        self.assertFalse((out / "plan.json").exists())


if __name__ == "__main__":
    unittest.main()
