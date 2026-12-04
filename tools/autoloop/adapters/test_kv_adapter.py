#!/usr/bin/env python3
"""tools/autoloop/adapters/kv.py + tools/die_plan/rows_kv_autoloop.py (stdlib unittest, tiny plan)"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(REPO / "tools/die_plan"))
import cutreq as C                 # noqa: E402
import kv                          # noqa: E402
import rows_kv_autoloop as ROW     # noqa: E402

T = "kv3_pv_v9"
LATCH = "u_fl_pd4_x_0_t_29_i"


import test_kit_dly_lockup as TK     # noqa: E402  (its tiny delay-line netlist)


def plan():
    return {"budgets": {"r_dly_lockup": {"kv3_pv": {"seg": 8, "tail_groups": 2}}}, "clock": {},
            "partition_types": {T: {"relay_sites": {"a.q[0]": [1, 2]}, "hard_cores": [{"module": "core"}]}}, "partitions": [], "ports": [],
            "lanes": [{"id": "L0"}], "latency": {"lanes": {"L0": {"cycles": 3}}}}


def request(construct="reseat", ask=None, family="RESEAT", frm=LATCH, sha="", names=None):
    return {"schema": C.REQUEST_SCHEMA, "die": "KV", "type": T, "plan": sha, "iter": 0,
            "kit": {"host": "h", "dir": "/k", "stage": "cts", "db": "x.odb", "db_sha": "", "rt": ""},
            "clock": {"period_ps": 833, "limit_ps": -42, "propagated": True},
            "summary": {"wns_ps": -100, "tns_ps": -100, "n_endpoints": 1,
                        "by_family": {f: int(f == family) for f in C.FAMILIES}},
            "requests": [{"id": "r001", "family": family, "construct": construct,
                          "bundle": {"name": "owner_resp", "from": {"inst": "u_bound." + frm + "/q$_DLATCH_N_", "module": "", "pin_or_port": "Q"},
                                     "to": {"inst": "u_bound.u_pvg1_p1", "module": "", "pin_or_port": "s1__pe2"}, "bits": 256, "rtl_hint": ""},
                          "evidence": {"wns_ps": -100, "n_endpoints": 1, "need_cycles": 2, "path_um": 0, "dist_um": 0, "cells": 0,
                                       "loop_k": None, "loop_true": False, "worst_path": []},
                          "ask": ask if ask is not None else {"reseat": {}}, "alternatives": []}]}


class Row(unittest.TestCase):
    def test_empty_spec_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "in.json").write_text('{"a":  1}\n')
            (d / "s.json").write_text(json.dumps({"schema": ROW.SPEC_SCHEMA, "ops": []}))
            self.assertEqual(ROW.main([str(d / "in.json"), str(d / "out.json"), str(d / "r.json"), str(d / "s.json")]), 0)
            self.assertEqual((d / "out.json").read_bytes(), (d / "in.json").read_bytes())

    def test_no_latch_is_exact_type_and_zero_cycle(self):
        spec = {"schema": ROW.SPEC_SCHEMA, "ops": [{"op": "dly_no_latch", "type": T, "latches": [LATCH]}]}
        new, _ = ROW.apply(plan(), spec)
        self.assertEqual(new["budgets"]["r_dly_lockup"]["kv3_pv"]["no_latch"], {T: [LATCH]})
        self.assertEqual(ROW.check(plan(), new, spec), [])
        self.assertEqual(ROW.rtl_check(new, T, TK.RTL), [])
        self.assertTrue(ROW.rtl_check(new, T, TK.RTL, mutate=True))
        new["latency"]["lanes"]["L0"]["cycles"] += 1
        self.assertTrue(ROW.check(plan(), new, spec))

    def test_out_latch_refused(self):
        with self.assertRaises(ROW.RowError):
            ROW.apply(plan(), {"schema": ROW.SPEC_SCHEMA, "ops": [{"op": "dly_no_latch", "type": T, "latches": ["u_fl_x_o"]}]})

    def test_seat_is_never_overwritten(self):
        with self.assertRaises(ROW.RowError):
            ROW.apply(plan(), {"schema": ROW.SPEC_SCHEMA, "ops": [{"op": "relay_sites", "type": T, "sites": {"a.q[0]": [9, 9]}}]})


class Adapter(unittest.TestCase):
    def run_apply(self, req, bound=True):
        d = Path(tempfile.mkdtemp())
        (d / "plan.json").write_text(json.dumps(plan()))
        (d / "bound.sv").write_text(TK.RTL)
        resp = kv.apply(req, d / "out", d / "plan.json", d / "lag.json", d / "bound.sv" if bound else None)
        C.validate(resp, C.RESPONSE_SCHEMA)
        self.assertEqual(C.check_response(resp, req), [])
        return d, resp

    def test_latch_wired_through_with_failing_mutations(self):
        d, resp = self.run_apply(request())
        self.assertEqual(resp["results"][0]["status"], "APPLIED")
        got = json.loads((d / "out/plan_autoloop.json").read_text())["budgets"]["r_dly_lockup"]["kv3_pv"]["no_latch"][T]
        self.assertEqual(got, [LATCH])
        for key in ("bench_off", "bench_on"):
            r = subprocess.run(resp["exact"][key], cwd=REPO, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, key + r.stdout + r.stderr)
        self.assertEqual(len(resp["exact"]["mutations"]), 2)
        for m in resp["exact"]["mutations"]:
            self.assertEqual(subprocess.run(m["argv"], cwd=REPO, capture_output=True).returncode, 1, m["name"])
        self.assertEqual(C.load_lag(str(d / "lag.json"))["entries"][0]["delta_cycles"], 0)
        again = kv.apply(request(), d / "out2", d / "out/plan_autoloop.json", d / "lag.json", d / "bound.sv")
        self.assertEqual(again["results"][0]["status"], "ALREADY")

    def test_no_bound_rtl_or_stale_latch_refused(self):
        kv.KIT_WAVE = "/nonexistent"
        _, resp = self.run_apply(request(), bound=False)
        self.assertEqual(resp["results"][0]["status"], "REFUSED")
        _, resp = self.run_apply(request(frm="u_fl_gone_9_i"))
        self.assertEqual(resp["results"][0]["status"], "REFUSED")

    def test_stage_ask_on_latch_is_widened(self):
        _, resp = self.run_apply(request("stage", {"stages": 1}, "FF"))
        self.assertEqual(resp["results"][0]["status"], "WIDENED")

    def test_stage_is_refused_without_consumer(self):
        _, resp = self.run_apply(request("stage", {"stages": 1}, "FF", frm="u_d2_x"))
        self.assertTrue(resp["results"][0]["reason"].startswith("NO-CONSUMER"))
        self.assertEqual(resp["outputs"], [])

    def test_wrong_plan_sha_refused(self):
        _, resp = self.run_apply(request(sha="deadbeef0000"))
        self.assertEqual(resp["results"][0]["status"], "REFUSED")

    def test_probe(self):
        p = kv.probe(T, plan())
        self.assertTrue(p["hop_latch_form"])
        self.assertEqual(p["families"]["RESEAT"]["support"], "PARTIAL")


if __name__ == "__main__":
    unittest.main()
