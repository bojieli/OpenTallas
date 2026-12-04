#!/usr/bin/env python3
"""tools/diecomp: pair_regen.py / kv_lag.py (stdlib unittest, no compile tree)"""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
import kv_lag as L          # noqa: E402
import pair_regen as P      # noqa: E402

PROFILE = json.loads((HERE / "pair_profile.json").read_text())
RV = dict(KST="95,95,93,93,93,77,77", HRT="158", EMBRT="152", F="5", SERVICE_PAD="152")


def lag(*es):
    return {"schema": "autoloop.lag.v1", "die": "KV", "plan": "", "entries": [
        dict(type="t", scope=s, delta_cycles=d, rate=r, access_cycles=1, request="t/0/%d" % i, generator_args=[])
        for i, (s, d, r) in enumerate(es)]}


def bg(*members):
    return {"landing": [{"sink": "s", "members": [
        dict(sink_port=p, source="src", sink_bits=None, source_bits=None, lane=l, asbuilt_stages=1, bound_stages=n,
             landed_stages=n) for p, l, n in members]}]}


class Lag(unittest.TestCase):
    def test_entries_refuse_what_nobody_consumes(self):
        self.assertEqual(L.entries(None), [])
        self.assertEqual(L.entries(lag(("t|bundle", 0, 1))), [])
        self.assertEqual(len(L.entries(lag(("lane:t:b", 1, 1), ("pair:CST3", 1, 1)))), 2)
        for bad in (("t|bundle", 1, 1), ("lane:t:b", 1, 2), ("pair:T", 1, 1)):
            with self.assertRaises(L.LagError):
                L.entries(lag(bad))

    def test_pair_knobs(self):
        k = L.pair_knobs(PROFILE["knobs"], L.entries(lag(("pair:CST3", 2, 1), ("pair:CAL_OFS", 1, 1))))
        self.assertEqual(k["CST"], [7, 7, 7, 10, 8, 8])
        self.assertEqual(k["CAL_OFS"], PROFILE["knobs"]["CAL_OFS"] + 1)
        self.assertEqual(PROFILE["knobs"]["CST"][3], 8)

    def test_bind_check_every_member_of_every_lane(self):
        base = bg(("a", "L1", 5), ("b", "L2", 5), ("c", "L3", 9))
        on = bg(("a", "L1", 6), ("b", "L2", 6), ("c", "L3", 9))
        delta = {"L1": 1, "L2": 1}
        self.assertEqual(L.bind_check(base, on, delta)[0], [])
        for lane in delta:
            self.assertTrue(L.bind_check(base, L.revert_lane(base, on, lane), delta)[0], lane)
        self.assertTrue(L.bind_check(base, base, delta)[0])
        self.assertTrue(L.bind_check(base, on, {"L9": 1})[0])
        pad = bg(("a", "L1", 6), ("b", "L2", 6), ("c", "L3", 10))
        bad, facts = L.bind_check(base, pad, delta)
        self.assertEqual((bad, facts["compensated"][0]["lane"]), ([], "L3"))
        self.assertEqual(L.changed_lanes(base, pad), {"L1": 1, "L2": 1, "L3": 1})
        late = bg(("a", "L1", 5), ("b", "L2", 5), ("c", "L3", 9))
        late["landing"][0]["members"][0]["landed_stages"] = 7
        soaked = bg(("a", "L1", 6), ("b", "L2", 6), ("c", "L3", 9))
        soaked["landing"][0]["members"][0]["landed_stages"] = 7
        bad, facts = L.bind_check(late, soaked, delta)
        self.assertEqual((bad, facts["absorbed"][0]["lane"]), ([], "L1"))
        self.assertTrue(L.bind_check(late, L.revert_lane(late, soaked, "L1"), delta)[0])


class Readback(unittest.TestCase):
    def test_measured_not_predicted(self):
        base = bg(("a", "L1", 5), ("c", "L3", 9), ("d", "L4", 2))
        on = bg(("a", "L1", 6), ("c", "L3", 10), ("d", "L4", 2))
        got = L.readback(base, on, {"L1": 1})["lanes"]
        self.assertEqual({k: v["moved"] for k, v in got.items()}, {"L1": "requested", "L3": "compensated", "L4": ""})
        self.assertEqual((got["L3"]["requested"], got["L3"]["members"][0]["landed"], got["L3"]["members"][0]["base_landed"]), (0, 10, 9))
        predicted = L.readback(base, bg(("a", "L1", 6), ("c", "L3", 9), ("d", "L4", 2)), {"L1": 1})["lanes"]
        self.assertNotEqual(got, predicted)


class Regen(unittest.TestCase):
    def test_gen_script_off_is_byte_identical_and_on_moves_the_value(self):
        text = (REPO / PROFILE["gen_script"]).read_text()
        self.assertEqual(P.gen_script(text, PROFILE["knobs"], RV, 293439), text)
        on = P.gen_script(text, PROFILE["knobs"], dict(RV, KST="96,95,93,93,93,77,77"), 293475)
        env = P.script_env(on)
        self.assertEqual(env["D2D_TOKEN_PERIOD"], "293475")
        self.assertEqual(env["D2D_DIE_STAGES"], "7,7,7,8,8,8/96,95,93,93,93,77,77")

    def test_image_env_gives_no_period_and_no_pad(self):
        e = P.image_env(PROFILE, PROFILE["knobs"], "/t")
        self.assertNotIn("OT_KV_TOKEN_PERIOD", e)
        self.assertNotIn("OT_KV_ATTN_SERVICE_PAD", e)
        self.assertEqual(e["CST"], "7,7,7,8,8,8")

    def test_rebind_argv_and_compose(self):
        import kv_rebind_head as H
        argv = P.rebind_cmd(PROFILE, "/x/lag.json", Path("/o"), "/b")
        a = H.parser().parse_args(argv[2:])
        self.assertEqual((a.lag, a.base_bind, a.out, len(a.pre_row)), ("/x/lag.json", "/b", "/o", 1))
        head = {"landing": [1], "summary": {"x": 1}}
        got = H.compose(head, {"landing": [2], "internal": [3, 4]})
        self.assertEqual((got["landing"], got["internal"], got["summary"]["internal_changed_edges"]), ([1], [3, 4], 2))
        self.assertEqual(H.compose(head, {"landing": [2]}), head)


if __name__ == "__main__":
    unittest.main()
