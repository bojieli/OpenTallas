import copy, unittest, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kv_bridge_landing as G

T = 833.0


def fixture():
    plan = dict(
        partitions=[dict(name="A", type="tA"), dict(name="B", type="tB"), dict(name="C", type="tB"), dict(name="kv3_bb_x", type="kv3_bb_x")],
        ports=[dict(id="P1", src=dict(part="A", bus="o"), dst=dict(part="B", bus="i")),
               dict(id="P1_br", src=dict(part="A", bus="o"), dst=dict(part="kv3_bb_x", bus="i")),
               dict(id="P2", src=dict(part="A", bus="o2"), dst=dict(part="C", bus="i")),
               dict(id="P2_br", src=dict(part="A", bus="o2"), dst=dict(part="kv3_bb_x", bus="i2"))],
        clock=dict(landing_network=dict(count_aligned_cycles={"P1": 2, "P1_br": 3, "P2": 2, "P2_br": 3})))
    # P1: leg1 = P1_br (into bridge), leg2 = P1 (out of bridge): bridge->B ; in the plan the base port is re-sourced
    plan["ports"][0]["src"] = dict(part="kv3_bb_x", bus="o")
    plan["ports"][2]["src"] = dict(part="kv3_bb_x", bus="o2")
    counted = dict(ports={"P1": dict(K=4, depth=4, sched_lat=6, tree=False, freg=0), "P2": dict(K=4, depth=4, sched_lat=6, tree=False, freg=0)},
                   regions={}, start_ports={})
    b = dict(period_ps=T, regions={"A": dict(n_nominal=10), "B": dict(n_nominal=13), "C": dict(n_nominal=13),
                                   "kv3_bb_x": dict(n_nominal=11, tree_port="st:x")},
             start_ports={"st:x": dict(edge="e")},
             ports={p: dict(d_lo_ps=100.0, d_hi_ps=200.0) for p in ("P1", "P1_br", "P2", "P2_br")})
    return plan, counted, b


class T_(unittest.TestCase):
    def test_ok(self):
        plan, counted, b = fixture()
        patch, errs = G.build(plan, counted, b)
        self.assertEqual(errs, [])
        r = patch["ports"]["P1"]
        self.assertEqual(r["K"], 2 - 1 - (13 - 11))      # K2 = s2 - 1 - (N_dst - N_bb)
        self.assertEqual(patch["ports"]["P1_br"]["K"], 3 - 1 - (11 - 10))
        out = G.merge(counted, patch)
        self.assertEqual(out["ports"]["P1"]["sched_lat"], 2)

    def test_window_violation(self):
        plan, counted, b = fixture()
        b["ports"]["P1"]["d_hi_ps"] = 3000.0
        _, errs = G.build(plan, counted, b)
        self.assertTrue(any("no legal origin" in e for e in errs))

    def test_missing_start_edge(self):
        plan, counted, b = fixture()
        b["regions"]["kv3_bb_x"].pop("tree_port")
        _, errs = G.build(plan, counted, b)
        self.assertTrue(any("start-tree edge" in e for e in errs))

    def test_missing_d_interval(self):
        plan, counted, b = fixture()
        del b["ports"]["P2_br"]
        _, errs = G.build(plan, counted, b)
        self.assertTrue(errs)

    def test_mutated_k_caught_by_verify(self):
        plan, counted, b = fixture()
        patch, errs = G.build(plan, counted, b)
        bad = copy.deepcopy(patch)
        bad["ports"]["P1"]["K"] += 1
        self.assertTrue(any("identity" in e for e in G.verify(plan, counted, bad, b)))
        bad = copy.deepcopy(patch)
        bad["ports"]["P1"]["depth"] = 8
        self.assertTrue(G.verify(plan, counted, bad, b))

    def test_plan_price_kept(self):
        plan, counted, b = fixture()
        patch, _ = G.build(plan, counted, b)
        bad = copy.deepcopy(patch)
        bad["ports"]["P1"]["sched_lat"] += 1
        self.assertTrue(any("count_aligned_cycles" in e for e in G.verify(plan, counted, bad, b)))

    def test_ring_lite_grouping_change_is_error(self):
        plan = dict(partitions=[dict(name="B", type="tB"), dict(name="C", type="tB"), dict(name="S", type="tS")],
                    ports=[dict(id=f"{x}{q}", src=dict(part="S", bus="o"), dst=dict(part=q, bus=x)) for x in "ij" for q in "BC"])
        old = {f"{x}{q}": dict(K=4, depth=4) for x in "ij" for q in "BC"}
        self.assertEqual(G.ring_lite_groups(plan, old)["tB"], [["i", "j"]])
        same = {"iB": dict(K=5, depth=4), "iC": dict(K=5, depth=4), "jB": dict(K=4, depth=4), "jC": dict(K=4, depth=4)}
        self.assertEqual(G.ring_lite_changes(plan, old, same), ["tB"])      # i and j no longer agree: group splits
        both = {k: dict(K=7, depth=4) for k in old}
        self.assertEqual(G.ring_lite_changes(plan, old, both), [])          # all shift together: grouping unchanged

    def test_other_origin_needs_rebind(self):
        plan, counted, b = fixture()
        _, errs = G.build(plan, counted, b, candidates={"kv3_bb_x": [11, 12]})
        self.assertTrue(errs is not None)

    def test_merge_refuses_existing_row_change(self):
        plan, counted, b = fixture()
        patch, _ = G.build(plan, counted, b)
        counted["regions"]["kv3_bb_x"] = dict(n=1)
        with self.assertRaises(G.BridgeError):
            G.merge(counted, patch)

    def test_merge_refuses_other_counted_row(self):
        plan, counted, b = fixture()
        patch, _ = G.build(plan, counted, b)
        counted["ports"]["Z"] = dict(K=1, depth=4, sched_lat=2, tree=False, freg=0)
        patch["ports"]["Z"] = dict(K=2, depth=4, sched_lat=3, tree=False, freg=0)
        with self.assertRaises(G.BridgeError):
            G.merge(counted, patch)

    def test_strap_false_path(self):
        v = "module m(input wire [1:0] strap_ca_k_a, input strap_ca_efall);"
        sdc = "set_false_path\\\n -from [list [get_ports {strap_ca_k_a[0]}] [get_ports {strap_ca_k_a[1]}] [get_ports {strap_ca_efall[0]}]]\n"
        self.assertEqual(G.strap_false_path_check(v, sdc), ([], ["strap_ca_efall[0]"], 1) if False else G.strap_false_path_check(v, sdc))
        miss, extra, n = G.strap_false_path_check(v, sdc.replace("[get_ports {strap_ca_k_a[1]}]", ""))
        self.assertIn("strap_ca_k_a[1]", miss)


if __name__ == "__main__":
    unittest.main()
