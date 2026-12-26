#!/usr/bin/env python3
"""bindfresh.py one-type binds (COORD 12-25): every rule once green and once red; each red control breaks exactly one thing in an otherwise passing bind."""
import copy, hashlib, json, os, subprocess, sys, tempfile, unittest
TOOL = os.environ.get("BINDFRESH") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "bindfresh.py")


def world():
    """slice A (built) <-> neighbour N; far type F with an open port, and an unplanned crossing F -> G"""
    plan = dict(partitions=[dict(name=n, type=t) for n, t in (("a0", "A"), ("n0", "N"), ("f0", "F"), ("g0", "G"))],
                ports=[dict(id="l1_0", src=dict(part="a0", bus="o"), dst=dict(part="n0", bus="i")), dict(id="l2_0", src=dict(part="f0", bus="o"), dst=dict(part="g0", bus="i"))],
                lanes=[dict(id="l1", ports=["l1_0"]), dict(id="l2", ports=["l2_0"])], latency=dict(lanes=dict(l1=dict(cycles=2), l2=dict(cycles=2))))
    probe = dict(requested=["A"], emitted=["A"], skipped=3, of=4)
    lane = dict(lane="l1", src="a0", dst="n0", width=8, planned_width=8, bound_stages=2, plan_cycles=2)
    opn = dict(schema="opentallas.bind_open_inputs.v1", undriven=[dict(type="F", partition="f0", path="u_f.u_sx", module="dsdv_svc_sx", port="l_th", bits=[0, 1], n=2, absent=True)],
               unjudged=[], rule_cells=[], nested=[], nested_unjudged=[], n_undriven=2)
    rep = dict(proof=dict(unbound=5, tied=0, undriven=2, multiply_bound=0), probe_only=dict(probe, out_of_scope_warnings=2),
               lanes=dict(unplanned_pairs={"f0->g0": 3}, unplanned_bits=3), plan_sha256=None)
    return dict(plan=plan, probe=probe, lat=[lane, dict(lane, lane="l2", src="f0", dst="g0")], opn=opn, rep=rep, src="module dsdv_svc_sx; endmodule\n", rtl=True)


def run(w, plan=False):
    with tempfile.TemporaryDirectory() as d:
        B, T = d + "/bound", d + "/tree"
        os.makedirs(B + "/rtl"); os.makedirs(T + "/rtl")
        open(T + "/rtl/dsdv_svc_sx.sv", "w").write("module dsdv_svc_sx; endmodule\n")
        raw = json.dumps(w["plan"]).encode(); open(d + "/plan.json", "wb").write(raw)
        if w["rep"]["plan_sha256"] is None:
            w["rep"]["plan_sha256"] = hashlib.sha256(raw).hexdigest()
        J = lambda f, x: x is not None and json.dump(x, open(B + "/" + f, "w"))
        J("bind_report.json", w["rep"]); J("BIND_PROBE_ONLY.json", w["probe"]); J("bind_open_inputs.json", w["opn"]); J("bind_latency.json", dict(buses=w["lat"]))
        J("provenance_bind.json", dict(provenance=dict(plan=d + "/plan.json")))
        J("asbuilt_sources.json", dict(files=[dict(path="rtl/dsdv_svc_sx.sv", sha256=hashlib.sha256(w["src"].encode()).hexdigest())]))
        if w["rtl"]:
            open(B + "/rtl/s81p_A.sv", "w").write("module s81p_A; endmodule\n")
        p = subprocess.run([sys.executable, "-W", "ignore", "-I", TOOL, B, T] + ([d + "/plan.json"] if plan else []), capture_output=True, text=True)
        e = B + "/bind_open_elsewhere.json"
        return p.returncode, p.stdout + p.stderr, json.load(open(e)) if os.path.exists(e) else None


class OneType(unittest.TestCase):
    def red(self, w, text):
        rc, out, _ = run(w)
        self.assertEqual(rc, 1, out); self.assertIn("BIND_FRESH FAIL 1:", out, "exactly the one broken thing"); self.assertIn(text, out)

    def open_at(self, w, **k):
        e = dict(w["opn"]["undriven"][0], **{**dict(path="u_x", port="d", bits=[0], n=1), **k})
        w["opn"]["undriven"].append(e); w["opn"]["n_undriven"] += 1; w["rep"]["proof"]["undriven"] += 1; w["rep"]["proof"]["unbound"] += 1

    def test_green_lists_and_records_the_others(self):
        rc, out, rec = run(world())
        self.assertEqual(rc, 0, out); self.assertIn("BIND_FRESH OK", out); self.assertIn("ELSEWHERE F 2", out)
        self.assertEqual((rec["bits"], len(rec["entries"]), rec["built"]), (5, 2, ["A"]))

    def test_red_open_bit_on_the_type(self):
        w = world(); self.open_at(w, type="A", partition="a0"); self.red(w, "of the built type A")

    def test_red_neighbour_end_partly_open(self):
        w = world(); self.open_at(w, type="N", partition="n0", absent=False); self.red(w, "OPEN neighbour n0")

    def test_red_far_port_partly_driven(self):
        w = world(); self.open_at(w, type="F", partition="f0", absent=False); self.red(w, "partly driven port")

    def test_neighbour_end_open_port(self):
        w = world(); self.open_at(w, type="N", partition="n0", absent=True); self.red(w, "open only beside the built type")
        w = world(); self.open_at(w, type="N", partition="n0", absent=True, port="l_th")      # the same port is open on the far type F too
        rc, out, _ = run(copy.deepcopy(w)); self.assertEqual(rc, 0, out)          # no wire reaches it and every lane is complete
        a = copy.deepcopy(w); a["lat"][0]["width"] = 7; self.red(a, "lanes to it not complete")
        b = copy.deepcopy(w); b["lat"] = b["lat"][1:]; self.red(b, "planned lane that carries nothing")

    def test_red_unplanned_crossing_at_the_type(self):
        for pair in ("a0->g0", "g0->a0"):
            w = world(); w["rep"]["lanes"]["unplanned_pairs"] = {pair: 3}; self.red(w, "unplanned crossing " + pair)

    def test_red_bits_without_a_type(self):
        w = world(); w["rep"]["proof"]["undriven"] += 1; w["rep"]["proof"]["unbound"] += 1; self.red(w, "attributed to a type")
        w = world(); w["rep"]["proof"]["unbound"] += 1; self.red(w, "unbound bits, only")
        w = world(); w["rep"]["proof"]["multiply_bound"] = 1; self.red(w, "multiply bound")

    def test_red_uncounted_lists(self):
        for k in ("rule_cells", "nested"):
            w = world(); w["opn"][k] = [dict(type="A", port="clk")]; self.red(w, k + " of the built type")
            w = world(); w["opn"][k] = [dict(type="F", port="clk")]; self.assertEqual(run(w)[0], 0)
        w = world(); w["opn"]["unjudged"] = [dict(type="F")] * 5000; self.red(w, "cut at 5000")
        w = world(); w["opn"]["unjudged"] = [dict(type="A", port="q")]; rc, out, _ = run(w); self.assertEqual(rc, 0); self.assertIn("NOT JUDGED unjudged: 1", out)

    def test_red_source_difference(self):
        w = world(); w["src"] += "// old\n"; self.red(w, "OLD rtl/dsdv_svc_sx.sv")

    def test_released_plan_argument(self):
        w = world(); w["lat"].append(dict(w["lat"][1], lane=None, dst="g0"))       # the unplanned crossing f0 -> g0 has no lane name
        rc, out, _ = run(copy.deepcopy(w), plan=True); self.assertEqual(rc, 0, out); self.assertIn("judged above 1", out)
        for f in (dict(src="a0"), dict(src="n0", dst="f0")):                      # no lane name, and not one of the unplanned pairs
            a = copy.deepcopy(w); a["lat"][2].update(f); rc, out, _ = run(a, plan=True); self.assertEqual(rc, 1, out); self.assertIn("LANES 1", out)
        a = copy.deepcopy(w); a["lat"][1]["bound_stages"] = 3; rc, out, _ = run(a, plan=True); self.assertIn("LANES 1", out)

    def test_whole_die_stays_strict(self):
        w = world(); w["probe"] = None; del w["rep"]["probe_only"]; rc, out, _ = run(w)
        self.assertEqual(rc, 1); self.assertIn("['unbound', 'undriven']", out)
        w["rep"]["proof"].update(unbound=0, undriven=0); self.assertEqual(run(w)[0], 0)

    def test_red_record_must_say_one_type(self):
        w = world(); w["probe"] = None; self.red(w, "SCOPE")
        w = world(); del w["rep"]["probe_only"]; self.red(w, "SCOPE")
        w = world(); w["rep"]["probe_only"]["emitted"] = ["B"]; self.red(w, "SCOPE")
        for p in (w0 := world()["probe"], ):
            w = world(); q = dict(p, skipped=0, of=1); w["probe"] = q; w["rep"]["probe_only"] = dict(q); self.red(w, "SCOPE")
        w = world(); w["opn"] = None; self.red(w, "SCOPE"); w = world(); w["opn"]["schema"] = "v2"; self.red(w, "SCOPE")
        w = world(); w["rtl"] = False; self.red(w, "no module written"); w = world(); w["rep"]["plan_sha256"] = "0" * 64; self.red(w, "plan file changed")


if __name__ == "__main__":
    unittest.main()
