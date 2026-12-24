import copy, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kv_bridge_landing as G

T = 833.0


def fixture():
    """A (root) -> bridge X -> {B, C}; regions start from A with step 2; leg 1 = P*_br (A -> X), leg 2 = P1/P2 (X -> B / C)"""
    X = "kv3_bb_x"
    plan = dict(
        partitions=[dict(name="A", type="tA"), dict(name="B", type="tB"), dict(name="C", type="tB"), dict(name=X, type=X)],
        ports=[dict(id="P1", src=dict(part=X, bus="o"), dst=dict(part="B", bus="i")),
               dict(id="P1_br", src=dict(part="A", bus="o"), dst=dict(part=X, bus="i")),
               dict(id="P2", src=dict(part=X, bus="o2"), dst=dict(part="C", bus="i")),
               dict(id="P2_br", src=dict(part="A", bus="o2"), dst=dict(part=X, bus="i2"))],
        clock=dict(landing_network=dict(count_aligned_cycles={"P1": 2, "P1_br": 3, "P2": 2, "P2_br": 3})))
    counted = dict(ports={"P1": dict(K=3, depth=4, sched_lat=6, tree=False, freg=0), "P2": dict(K=3, depth=4, sched_lat=6, tree=False, freg=0)},
                   regions={}, start_ports={})
    reg = lambda n, parent: dict(parent=parent, tree_port=None if parent is None else "s_" + n, edge_fall=False, pad=0, n_nominal=n_, depth=4) if False else None
    nn = {"A": 0, X: 2, "B": 2, "C": 2}
    regions = {n: dict(parent=None if n == "A" else "A", tree_port=None if n == "A" else "s_" + n, edge_fall=False, pad=0,
                       n_nominal=nn[n], depth=0 if n == "A" else 4) for n in nn}
    start = {"s_" + n: dict(src="A", dst=n, d_ps=150.0, d_lo_ps=100.0, d_hi_ps=200.0, step=2) for n in nn if n != "A"}
    port = lambda s, d, K, sl: dict(src=s, dst=d, K=K, depth=4, sched_lat=sl, freg=0, tree=False, d_lo_ps=100.0, d_hi_ps=200.0, wander_ps=0.0)
    b = dict(period_ps=T, root="A", regions=regions, start_ports=start, start_tree="clock", sync_aperture_ps=26.5,
             ports={"P1": port(X, "B", 1, 2), "P1_br": port("A", X, 0, 3), "P2": port(X, "C", 1, 2), "P2_br": port("A", X, 0, 3)})
    return plan, counted, b


class T_(unittest.TestCase):
    def test_ok_and_values(self):
        plan, counted, b = fixture()
        patch, errs = G.build(plan, counted, b)
        self.assertEqual(errs, [])
        self.assertEqual(patch["ports"]["P1"]["K"], 2 - 1 - (2 - 2))        # K2 = s2 - 1 - (N_dst - N_bb)
        self.assertEqual(patch["ports"]["P1_br"]["K"], 3 - 1 - (2 - 0))     # K1 = s1 - 1 - (N_bb - N_src)
        row = [t for t in patch["pieces"] if t["leg2"] == "P1"][0]
        self.assertEqual(row["margins_leg2"], (516.5, 1882.5))               # L = 1*833 + d: lo 833+100-416.5, hi 3.5*833-(833+200)
        out = G.merge(counted, patch)
        self.assertEqual(out["ports"]["P1"]["sched_lat"], 2)

    def test_window_violation(self):
        plan, counted, b = fixture()
        b["ports"]["P1"]["d_hi_ps"] = 3000.0
        self.assertTrue(any("no legal origin" in e for e in G.build(plan, counted, b)[1]))

    def test_missing_start_edge(self):
        plan, counted, b = fixture()
        b["regions"]["kv3_bb_x"]["tree_port"] = None
        self.assertTrue(any("start-tree edge" in e for e in G.build(plan, counted, b)[1]))

    def test_missing_d_interval(self):
        plan, counted, b = fixture()
        del b["ports"]["P2_br"]
        self.assertTrue(G.build(plan, counted, b)[1])

    def test_verify_catches_mutated_patch(self):
        plan, counted, b = fixture()
        patch, _ = G.build(plan, counted, b)
        bad = copy.deepcopy(patch)
        bad["ports"]["P1"]["K"] += 1
        self.assertTrue(any("identity" in e for e in G.verify(plan, counted, bad, b)))
        bad = copy.deepcopy(patch)
        bad["ports"]["P1"]["depth"] = 8
        self.assertTrue(any("depth changed" in e for e in G.verify(plan, counted, bad, b)))
        bad = copy.deepcopy(patch)
        bad["ports"]["P1"]["sched_lat"] += 1
        self.assertTrue(any("count_aligned_cycles" in e for e in G.verify(plan, counted, bad, b)))

    def test_verify_window_after_the_fact(self):
        plan, counted, b = fixture()
        patch, _ = G.build(plan, counted, b)
        b["ports"]["P1"].update(d_lo_ps=2500.0, d_hi_ps=2600.0)
        self.assertTrue(any("count_align_bind.verify: window" in e for e in G.verify(plan, counted, patch, b)))

    def test_margin_sign_and_values(self):
        plan, counted, b = fixture()
        b["ports"]["P1"]["d_hi_ps"] = 2000.0            # hi margin 82.5 < 100
        self.assertTrue(G.build(plan, counted, b)[1])
        b["ports"]["P1"]["d_hi_ps"] = 1900.0            # hi 182.5
        self.assertEqual(G.build(plan, counted, b)[1], [])
        b["ports"]["P1"]["d_lo_ps"] = -300.0            # lo 116.5 ok ; -330 -> 86.5 fails
        self.assertEqual(G.build(plan, counted, b)[1], [])
        b["ports"]["P1"]["d_lo_ps"] = -330.0
        self.assertTrue(G.build(plan, counted, b)[1])

    def test_window_margins_formula(self):
        lo, hi = G.window_margins(1, 2, 2, 4, 100.0, 200.0, T, 0.0)
        self.assertEqual((lo, hi), (T + 100 - 0.5 * T, 3.5 * T - (T + 200)))
        lo2, hi2 = G.window_margins(1, 2, 2, 4, 100.0, 200.0, T, 50.0)
        self.assertEqual((lo2, hi2), (lo - 50, hi - 50))                      # wander widens the interval both ways
        lo3, hi3 = G.window_margins(1, 2, 2, 4, 100.0, 200.0, T, 0.0, fall=True)
        self.assertEqual((lo3, hi3), (lo + 0.5 * T, hi - 0.5 * T))            # falling-edge writer: L + T/2
        lo4, hi4 = G.window_margins(1, 2, 2, 8, 100.0, 200.0, T, 0.0)
        self.assertEqual(hi4, hi + 4 * T)                                      # depth enters (depth - 0.5) T

    def test_wander_counts_and_is_required(self):
        plan, counted, b = fixture()
        b["ports"]["P1"]["wander_ps"] = 300.0
        self.assertEqual(G.build(plan, counted, b)[1], [])
        b["ports"]["P1"]["wander_ps"] = 450.0
        self.assertTrue(G.build(plan, counted, b)[1])
        del b["ports"]["P1"]["wander_ps"]
        self.assertTrue(any("wander_ps" in e for e in G.build(plan, counted, b)[1]))

    def test_counted_freg_required_and_in_identity(self):
        plan, counted, b = fixture()
        del counted["ports"]["P1"]["freg"]
        self.assertTrue(any("no freg" in e for e in G.build(plan, counted, b)[1]))
        plan, counted, b = fixture()
        counted["ports"]["P1"]["freg"] = 1
        b["ports"]["P1"].update(freg=1, K=0, d_lo_ps=600.0, d_hi_ps=700.0)     # K lower by freg: L moves down one period
        patch, errs = G.build(plan, counted, b)
        self.assertEqual(errs, [])
        self.assertEqual((patch["ports"]["P1"]["K"], patch["ports"]["P1"]["freg"]), (2 - 1 - 0 - 1, 1))

    def test_fall_writer_shifts_window(self):
        plan, counted, b = fixture()
        b["ports"]["P1"].update(d_lo_ps=-400.0, d_hi_ps=-300.0)   # lo = 833-400-416.5 = 16.5 < 100 rising ; fall writer: +416.5
        self.assertTrue(G.build(plan, counted, b)[1])
        self.assertEqual(G.build(plan, counted, b, fall={"P1"})[1], [])

    def test_frame_shift_in_identity(self):
        plan, counted, b = fixture()
        import count_frame  # noqa: F401  (frame needs the repo module)
        # a frame-less bind has shift 0; a stub frame object proves the term is used
        for p in ("P1", "P2"):
            b["ports"][p].update(d_lo_ps=600.0, d_hi_ps=700.0)
        b["frame"] = {"stub": 1}
        b["_frame_obj"] = type("F", (), {"shift": lambda self, s, d: 1})()
        n, rows, _, errs = G.choose_origin(plan, counted, b, "kv3_bb_x", G.bridge_pieces(plan), [2])
        self.assertEqual(errs, [])
        self.assertEqual(rows["P1"]["K"], 2 - 1 - 0 - 1)
        self.assertEqual(rows["P1_br"]["K"], 3 - 1 - 2 - 1)
        # the loop sums of count_align_bind.verify see the same shift: a frame the start edges do not carry is an error
        self.assertTrue(any("loop" in e for e in G.build(plan, counted, b)[1]))

    def test_best_origin_prefers_unchanged_destination_k(self):
        plan, counted, b = fixture()
        pcs = G.bridge_pieces(plan)
        n, rows, table, errs = G.choose_origin(plan, counted, b, "kv3_bb_x", pcs, [2, 4])
        self.assertEqual((n, errs), (4, []))                          # K2 = s2 - 1 - (N_dst - n) = n - 1: n = 4 keeps the counted K 3
        self.assertEqual(rows["P1"]["K"], 3)
        n, *_ = G.choose_origin(plan, counted, b, "kv3_bb_x", pcs, [2])
        self.assertEqual(n, 2)

    def test_other_origin_needs_rebind(self):
        plan, counted, b = fixture()
        _, errs = G.build(plan, counted, b, candidates={"kv3_bb_x": [4]})
        self.assertTrue(any("needs N_bb 4 but the bind has 2" in e for e in errs), errs)

    def test_no_counted_row_and_prefix(self):
        plan, counted, b = fixture()
        del counted["ports"]["P1"]
        patch, errs = G.build(plan, counted, b)
        self.assertTrue(any("P1: no counted row" in e for e in errs))
        self.assertNotIn("P1", patch["ports"])

    def test_sched_lat_below_one(self):
        plan, counted, b = fixture()
        plan["clock"]["landing_network"]["count_aligned_cycles"]["P1"] = 0
        self.assertTrue(any("sched_lat 0 < 1" in e for e in G.build(plan, counted, b)[1]))

    def test_ring_lite_changes_in_build(self):
        plan, counted, b = fixture()
        plan["ports"] += [dict(id="Q1", src=dict(part="kv3_bb_x", bus="oq"), dst=dict(part="B", bus="j")),
                          dict(id="Q2", src=dict(part="kv3_bb_x", bus="oq"), dst=dict(part="C", bus="j"))]
        for q in ("Q1", "Q2"):
            counted["ports"][q] = dict(K=3, depth=4, sched_lat=6, tree=False, freg=0)
        counted["ports"]["P1"]["K"] = counted["ports"]["P2"]["K"] = 1   # i and j agree in the counted rows ... Q = 3: no; align:
        counted["ports"]["Q1"]["K"] = counted["ports"]["Q2"]["K"] = 1
        # counted: buses i (P1,P2: bb, K1) and j (Q1,Q2: bb, K1) group together; the patch gives i K1 -> 1? keep it different
        counted["ports"]["Q1"]["K"] = counted["ports"]["Q2"]["K"] = 7
        counted["ports"]["P1"]["K"] = counted["ports"]["P2"]["K"] = 7
        _, errs = G.build(plan, counted, b)
        self.assertTrue(any("ring-lite grouping changes" in e for e in errs), errs)

    def test_ring_lite_groups_and_keys(self):
        plan = dict(partitions=[dict(name="B", type="tB"), dict(name="C", type="tB"), dict(name="S", type="tS")],
                    ports=[dict(id=f"{x}{q}", src=dict(part="S", bus="o"), dst=dict(part=q, bus=x)) for x in "ij" for q in "BC"])
        old = {f"{x}{q}": dict(K=4, depth=4) for x in "ij" for q in "BC"}
        self.assertEqual(G.ring_lite_groups(plan, old)["tB"], [["i", "j"]])
        same = {"iB": dict(K=5, depth=4), "iC": dict(K=5, depth=4), "jB": dict(K=4, depth=4), "jC": dict(K=4, depth=4)}
        self.assertEqual(G.ring_lite_changes(plan, old, same), ["tB"])
        both = {k: dict(K=7, depth=4) for k in old}
        self.assertEqual(G.ring_lite_changes(plan, old, both), [])
        plan2 = dict(partitions=[dict(name="B", type="tB"), dict(name="S1", type="tS"), dict(name="S2", type="tS")],
                     ports=[dict(id="i", src=dict(part="S1", bus="o"), dst=dict(part="B", bus="i")),
                            dict(id="j", src=dict(part="S2", bus="o"), dst=dict(part="B", bus="j"))])
        eq = {"i": dict(K=4, depth=4), "j": dict(K=4, depth=4)}
        self.assertEqual(G.ring_lite_groups(plan2, eq)["tB"], [["i"], ["j"]])           # source part is in the key
        plan2["ports"][1]["src"]["part"] = "S1"
        self.assertEqual(G.ring_lite_groups(plan2, eq)["tB"], [["i", "j"]])
        self.assertEqual(G.ring_lite_groups(plan2, {"i": dict(K=4, depth=4), "j": dict(K=4, depth=8)})["tB"], [["i"], ["j"]])

    def test_merge_guards(self):
        plan, counted, b = fixture()
        patch, _ = G.build(plan, counted, b)
        c2 = copy.deepcopy(counted)
        c2["regions"]["kv3_bb_x"] = dict(n=1)
        with self.assertRaises(G.BridgeError):
            G.merge(c2, patch)
        c3 = copy.deepcopy(counted)
        c3["ports"]["Z"] = dict(K=1, depth=4, sched_lat=2, tree=False, freg=0)
        p3 = copy.deepcopy(patch)
        p3["ports"]["Z"] = dict(K=2, depth=4, sched_lat=3, tree=False, freg=0)
        with self.assertRaises(G.BridgeError):
            G.merge(c3, p3)

    def test_strap_false_path(self):
        v = "// strap_ca_zz[3]\nmodule m(input wire [1:0] strap_ca_k_a, input logic strap_ca_efall, input x);"
        full = "set_false_path\\\n -from [list [get_ports {strap_ca_k_a[0]}] [get_ports {strap_ca_k_a[1]}] [get_ports {strap_ca_efall[0]}]]\n"
        self.assertEqual(G.strap_false_path_check(v, full), ([], [], 1))
        whole = "set_false_path -from [get_ports {strap_ca_k_a strap_ca_efall}]\n"
        self.assertEqual(G.strap_false_path_check(v, whole), ([], [], 1))
        self.assertEqual(G.strap_false_path_check(v, full.replace("[get_ports {strap_ca_k_a[1]}]", ""))[0], ["strap_ca_k_a[1]"])
        miss, extra, n = G.strap_false_path_check(v, "# " + whole)
        self.assertEqual((len(miss), n), (3, 0))
        miss, extra, n = G.strap_false_path_check(v, whole + "set_false_path -from [get_ports {strap_ca_zz[0]}]\n")
        self.assertEqual((extra, n), (["strap_ca_zz[0]"], 2))

    def _files(self, plan, counted, b):
        d = tempfile.mkdtemp()
        for n, o in (("plan", plan), ("side", dict(count_aligned=counted)), ("bind", b)):
            with open(f"{d}/{n}.json", "w") as f:
                json.dump(o, f)
        return d

    def test_out_not_written_on_error(self):
        plan, counted, b = fixture()
        b["ports"]["P1"]["d_hi_ps"] = 9000.0
        d = self._files(plan, counted, b)
        self.assertEqual(G.main([f"{d}/plan.json", f"{d}/side.json", f"{d}/bind.json", "--out", f"{d}/o.json"]), 1)
        self.assertFalse(os.path.exists(f"{d}/o.json"))

    def test_main_strap_check(self):
        plan, counted, b = fixture()
        d = self._files(plan, counted, b)
        open(f"{d}/n.v", "w").write("module m(input wire [1:0] strap_ca_k_a);")
        open(f"{d}/s.sdc", "w").write("set_false_path -from [get_ports {strap_ca_k_a[0]}]\n")
        args = [f"{d}/plan.json", f"{d}/side.json", f"{d}/bind.json", "--out", f"{d}/o.json", "--strap-check", f"{d}/n.v", f"{d}/s.sdc"]
        self.assertEqual(G.main(args), 1)
        self.assertFalse(os.path.exists(f"{d}/o.json"))
        open(f"{d}/s.sdc", "w").write("set_false_path -from [get_ports {strap_ca_k_a}]\n")
        self.assertEqual(G.main(args), 0)
        # a second statement (reset-pad exception) is fine when every strap bit is covered; commented lines do not count
        open(f"{d}/s.sdc", "w").write("# set_false_path -from [get_ports {strap_ca_zz}]\nset_false_path -from [get_ports {strap_ca_k_a}]\n"
                                      "set_false_path -from [get_ports {rst_pad}]\n")
        self.assertEqual(G.main(args), 0)
        open(f"{d}/n.v", "w").write("module m(input wire [1:0] strap_ca_k_a, /* input strap_ca_hid, */ input x);")
        self.assertEqual(G.main(args), 0)

    def test_main_passes_fall_ports(self):
        plan, counted, b = fixture()
        b["ports"]["P1"].update(d_lo_ps=-400.0, d_hi_ps=-300.0)   # legal only for a falling-edge writer
        d = self._files(plan, counted, b)
        args = [f"{d}/plan.json", f"{d}/side.json", f"{d}/bind.json", "--out", f"{d}/o.json"]
        cab = G._cab()
        old = cab.write_fall_ports
        try:
            cab.write_fall_ports = lambda b_, p_: set()
            self.assertEqual(G.main(args), 1)
            cab.write_fall_ports = lambda b_, p_: {"P1"}
            self.assertEqual(G.main(args), 0)
        finally:
            cab.write_fall_ports = old



class StartTopology(unittest.TestCase):
    def mk(self, pin):
        plan, _, _ = fixture()
        pins = [dict(name="cland_tstart_out")] if pin else []
        plan["partition_types"] = {"tA": dict(clock=dict(landing_contract=dict(pins=pins))), "tB": {}, "kv3_bb_x": {}}
        ca = dict(parts={"A": dict(region="RA", role="origin", src=None, stages=0)},
                  regions={"RA": dict(parent="st:h0", tree_port="start:st:h0->RA", edge_fall=True, pad=0, origin_part="A"),
                           "st:h0": dict(parent=None, tree_port=None, edge_fall=False, pad=0, origin_part="st:h0")},
                  start_ports={})
        return plan, ca

    def test_real_edge_when_origin_type_has_launch_pin(self):
        plan, ca = self.mk(True)
        rows, rep = G.start_topology(plan, ca)
        self.assertEqual(rep["kv3_bb_x"]["mode"], "real")
        sp = rows["start_ports"]["start:RA->kv3_bb_x"]
        self.assertEqual((sp["src"], sp["launch_part"], sp["capture_part"], sp["src_part"]), ("RA", "A", None, "A"))
        self.assertEqual(rows["regions"]["kv3_bb_x"]["parent"], "RA")
        self.assertEqual(rows["parts"]["kv3_bb_x"]["role"], "origin")

    def test_stage_edge_when_origin_type_lacks_pin(self):
        plan, ca = self.mk(False)
        rows, rep = G.start_topology(plan, ca)
        self.assertEqual(rep["kv3_bb_x"]["mode"], "stage")
        sp = rows["start_ports"]["start:st:h0->kv3_bb_x"]
        self.assertEqual((sp["src"], sp["launch_part"], sp["capture_part"], sp["src_part"]), ("st:h0", None, "kv3_bb_x", "st:h0"))
        self.assertEqual(rows["regions"]["kv3_bb_x"]["parent"], "st:h0")

    def test_no_stage_parent_is_an_error(self):
        plan, ca = self.mk(False)
        ca["regions"]["RA"]["parent"] = "RB"
        ca["regions"]["RB"] = dict(parent=None, origin_part="B")
        with self.assertRaises(G.BridgeError) as cm:
            G.start_topology(plan, ca)
        self.assertIn("no virtual start-stage parent", str(cm.exception))

    def test_existing_role_is_an_error_and_input_untouched(self):
        plan, ca = self.mk(True)
        ca["parts"]["kv3_bb_x"] = dict(region="kv3_bb_x", role="origin", src=None, stages=0)
        before = copy.deepcopy(ca)
        with self.assertRaises(G.BridgeError):
            G.start_topology(plan, ca)
        self.assertEqual(ca, before)

if __name__ == "__main__":
    unittest.main()
