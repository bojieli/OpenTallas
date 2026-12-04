#!/usr/bin/env python3
"""tools/autoloop/adapters/kv_consumer.py through kv.py (tiny plan, fake calendar probe)"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
for p in (HERE, HERE.parent, REPO / "tools/die_plan", REPO / "tools/diecomp"):
    sys.path.insert(0, str(p))
import cutreq as C                 # noqa: E402
import kv                          # noqa: E402
import kv_consumer as KC           # noqa: E402
import rows_autoloop_lane as LANE  # noqa: E402
import test_kv_adapter as T        # noqa: E402


def plan():
    p = T.plan()
    p["partitions"] = [{"name": "a", "type": T.T}, {"name": "b", "type": T.T}]
    p["ports"] = [{"id": "P%d" % i, "src": {"part": "x", "bus": "o"}, "dst": {"part": n, "bus": "i_q"}, "width": 8}
                  for i, n in enumerate("ab")]
    p["lanes"] = [{"id": "L%d" % i, "ports": ["P%d" % i]} for i in range(2)]
    p["latency"] = {"lanes": {"L0": {"cycles": 3}, "L1": {"cycles": 3}}}
    return p


def request():
    q = T.request("stage", {"stages": 1}, "FF")
    q["requests"][0]["bundle"]["from"]["inst"] = "u_bin_i_q.q"
    q["requests"][0]["bundle"]["to"]["inst"] = "u_lpad_i_q.r[0]"
    return q


def fake_table(raw):
    return {x["id"]: {"cycles": max(3, x.get("min_cycles", 0))} for x in raw["lanes"]}


class Consumer(unittest.TestCase):
    def run_apply(self, blind=()):
        d = Path(tempfile.mkdtemp())
        (d / "plan.json").write_text(json.dumps(plan()))
        bg = {"landing": [{"sink": "s", "members": [dict(sink_port="p%d" % i, source="x", lane="L%d" % i, asbuilt_stages=1,
                                                         bound_stages=3, landed_stages=3) for i in range(2)]}]}
        (d / "bus_groups.json").write_text(json.dumps(bg))
        (d / "conf.json").write_text(json.dumps({"schema": "autoloop.kv_consumer.v1", "tree": str(d), "bind": str(d),
                                                 "regen": str(d), "nc32": "n"}))

        def probe(path, out):       # a calendar that reads every lane except the blind ones
            g = json.loads(Path(path).read_text())
            return {m["lane"]: m["landed_stages"] for m in g["landing"][0]["members"] if m["lane"] not in blind}
        with mock.patch.object(LANE, "_table", fake_table), mock.patch.object(KC, "kst_changes", lambda *a: False):
            resp = kv.apply(request(), d / "out", d / "plan.json", d / "lag.json", None, d / "conf.json", probe)
        self.assertEqual(C.check_response(resp, request()), [])
        return d, resp

    def test_stage_applied_on_every_lane_with_a_mutation_per_lane(self):
        d, resp = self.run_apply()
        r = resp["results"][0]
        self.assertEqual((r["status"], r["lag"][0]["scope"], r["lag"][0]["delta_cycles"]), ("WIDENED", "lane:%s:i_q" % T.T, 1))
        self.assertEqual((r["x_predicted"], r["x_exact"], resp["exact"]["x_measured_lag"]), (True, False, "{out}/on/lag.json"))
        new = json.loads((d / "out/plan_autoloop.json").read_text())
        self.assertEqual([x["min_cycles"] for x in new["lanes"]], [4, 4])
        names = [m["name"] for m in resp["exact"]["mutations"]]
        self.assertEqual(names, ["stale-calendar", "lane-not-shifted:L0", "lane-not-shifted:L1"])
        self.assertEqual(C.load_lag(str(d / "lag.json"))["entries"][0]["delta_cycles"], 1)

    def test_one_unobserved_lane_refuses_the_whole_word(self):
        d, resp = self.run_apply(blind=("L1",))
        self.assertTrue(resp["results"][0]["reason"].startswith("NO-CONSUMER"), resp["results"][0]["reason"])
        self.assertEqual(resp["outputs"], [])
        self.assertFalse((d / "lag.json").exists())

    def test_without_consumer_unchanged_refusal(self):
        d = Path(tempfile.mkdtemp())
        (d / "plan.json").write_text(json.dumps(plan()))
        resp = kv.apply(request(), d / "out", d / "plan.json", d / "lag.json", None)
        self.assertTrue(resp["results"][0]["reason"].startswith("NO-CONSUMER"))


if __name__ == "__main__":
    unittest.main()
