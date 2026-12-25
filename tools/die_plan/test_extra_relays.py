import copy, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reset_tree as RT


def tree():
    rl = lambda n, d, depth, xy: dict(name=f"u_rrl_{n}", xy=list(xy), d=d, q=f"rst_rl_{n}", depth=depth, tap=None, kind="wire")
    return dict(root=(0.0, 0.0), depth=3, relays=[rl(0, "rst_root_n", 1, (100.0, 0.0)), rl(1, "rst_rl_0", 2, (200.0, 0.0)), rl(2, "rst_rl_1", 3, (300.0, 0.0))],
                max_hop_um=100.0, n_tree=3, n_pad=0)


def row(**kw):
    r = dict(name="rst_rl_9", xy=[250.0, 100.0], depth=3, parent="rst_rl_1", reason="stand-in at the old site"); r.update(kw); return r


def apply(rows, reach=300.0, outline=(1000.0, 1000.0)):
    return RT.apply_extra_relays(tree(), rows, reach, outline, 8.64)


class Extra(unittest.TestCase):
    def test_no_rows_is_the_same_tree(self):
        self.assertEqual(apply(None), tree()); self.assertEqual(apply([]), tree())

    def test_row_is_appended_as_given_and_nothing_else_moves(self):
        t = apply([row()]); old = tree()
        self.assertEqual(t["relays"][:3], old["relays"])
        r = t["relays"][3]; self.assertEqual((r["q"], r["d"], r["depth"], r["xy"], r["kind"], r["tap"]), ("rst_rl_9", "rst_rl_1", 3, [250.0, 100.0], "stand_in", None))
        self.assertEqual(r["name"], "u_rrl_9"); self.assertEqual(t["n_tree"], 4)

    def test_a_stand_in_never_takes_the_name_of_a_tap_relay(self):
        tr = tree()
        tr["relays"].append(dict(name="u_rrl_9", xy=[50.0, 50.0], d="rst_rl_0", q="rst_n_t5", depth=2, tap=0, kind="tap"))       # a tap relay is named by its index, not its net
        t = RT.apply_extra_relays(tr, [row(), row(name="rst_rl_10", parent="rst_rl_9", depth=4, xy=[260.0, 100.0])], 300.0, (1000.0, 1000.0), 8.64)
        names = [r["name"] for r in t["relays"]]
        self.assertEqual(len(set(names)), len(names)); self.assertEqual(len({r["q"] for r in t["relays"]}), len(t["relays"]))
        self.assertEqual(names[-2:], ["u_rrl_10", "u_rrl_11"])         # the second row's own number (10) is taken by the first, so it moves on again
        self.assertEqual(apply([row()])["relays"][3]["name"], "u_rrl_9")  # no clash: the name stays u_rrl_<k> as before

    def test_depth_one_hangs_off_the_root(self):
        t = apply([row(depth=1, parent="rst_root_n", xy=[100.0, 100.0])]); self.assertEqual(t["relays"][3]["d"], "rst_root_n")

    def test_max_hop_is_recomputed_from_the_new_relay(self):
        self.assertEqual(apply([row(xy=[200.0, 250.0])])["max_hop_um"], 250.0)

    def test_input_tree_is_not_modified(self):
        t = tree(); before = copy.deepcopy(t); RT.apply_extra_relays(t, [row()], 300.0, (1000.0, 1000.0)); self.assertEqual(t, before)

    def test_refusals(self):
        for case in ((row(name="rst_rl_2"), "beyond every generated"), (row(name="rst_rl_1"), "beyond every generated"),
                          (row(parent="rst_rl_77"), "not a relay"), (row(depth=4), "depth 4 but parent"),
                          (row(xy=[250.0, 400.0]), "exceeds the reach"), (row(xy=[250.0, 1200.0]), "outside the outline", 5000.0),
                          (row(xy=[2.0, 100.0], parent="rst_rl_0", depth=3), "depth 3 but parent")):
            bad, text = case[0], case[1]; reach = case[2] if len(case) > 2 else 300.0
            with self.assertRaises(RT.ResetError, msg=text) as cm: apply([bad], reach=reach, outline=(1000.0, 1000.0))
            self.assertIn(text, str(cm.exception))

    def test_two_rows_cannot_share_a_name_and_a_row_can_hang_off_an_earlier_row(self):
        with self.assertRaises(RT.ResetError): apply([row(), row()])
        t = apply([row(), row(name="rst_rl_10", depth=4, parent="rst_rl_9", xy=[250.0, 200.0])]); self.assertEqual(t["relays"][4]["d"], "rst_rl_9")

    def test_a_name_inside_the_generated_range_is_refused_even_if_unused(self):
        t = tree(); t["relays"][2]["q"] = "rst_rl_5"; t["relays"][2]["name"] = "u_rrl_5"
        with self.assertRaises(RT.ResetError) as cm: RT.apply_extra_relays(t, [row(name="rst_rl_3", parent="rst_rl_1")], 300.0, (1000.0, 1000.0), 8.64)
        self.assertIn("beyond every generated", str(cm.exception))

    def test_the_bind_builds_the_declared_relay_into_the_type_tree_and_schema_accepts_the_row(self):
        import json
        from pathlib import Path
        import schema as S
        p = json.loads((Path(__file__).parent / "examples/tiny_plan.json").read_text())
        p["reset"].update(release="wavefront", start="broadcast")
        for ty in p["partition_types"].values(): ty.pop("sources", None)
        base = RT.for_type(S.Plan(json.loads(json.dumps(p))), "mid")
        r0 = base["relays"][0]; top = max(int(r["q"].rsplit("_", 1)[1]) for r in base["relays"] if r["q"].startswith("rst_rl_"))
        w, h = p["partition_types"]["mid"]["outline_um"]
        xy = [min(max(r0["xy"][0] + 20.0, 10.0), w - 10.0), min(max(r0["xy"][1] + 20.0, 10.0), h - 10.0)]
        p["partition_types"]["mid"]["reset"]["extra_relays"] = [dict(name=f"rst_rl_{top + 1}", xy=xy, depth=r0["depth"] + 1, parent=r0["q"], reason="test")]
        self.assertEqual([e for e in S.validate(json.loads(json.dumps(p))) if "extra_relays" in str(e)], [])
        t = RT.for_type(S.Plan(p), "mid")
        got = [r for r in t["relays"] if r["q"] == f"rst_rl_{top + 1}"]
        self.assertEqual(len(got), 1); self.assertEqual((got[0]["d"], got[0]["kind"], got[0]["depth"]), (r0["q"], "stand_in", r0["depth"] + 1))
        self.assertEqual([r for r in t["relays"] if r["kind"] != "stand_in"], base["relays"])           # the generated relays are untouched
        del p["partition_types"]["mid"]["reset"]["extra_relays"][0]["reason"]
        self.assertTrue([e for e in S.validate(json.loads(json.dumps(p))) if "extra_relays" in str(e) or "reason" in str(e)])
        p["partition_types"]["mid"]["reset"]["extra_relays"][0].update(reason="x", bogus=1)
        self.assertTrue([e for e in S.validate(json.loads(json.dumps(p))) if "extra_relays" in str(e) or "bogus" in str(e)])


if __name__ == "__main__":
    unittest.main()
