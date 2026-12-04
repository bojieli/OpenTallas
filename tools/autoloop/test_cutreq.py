import copy
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutreq as C  # noqa: E402


def request():
    end = {"inst": "u_t0", "module": "m", "pin_or_port": "xa"}
    return {"schema": C.REQUEST_SCHEMA, "die": "S81", "type": "col_x", "plan": "abc", "iter": 0,
            "kit": {"host": "epyc8", "dir": "/k", "stage": "route", "db": "/k/6.odb", "db_sha": "00", "rt": "11"},
            "clock": {"period_ps": 833, "limit_ps": -42, "propagated": True},
            "summary": {"wns_ps": -148.7, "tns_ps": -900.0, "n_endpoints": 18,
                        "by_family": {"FF": 18, "PORT": 0, "MACRO": 0, "LOOP": 0, "RESET": 0, "RESEAT": 0}},
            "requests": [{"id": "r001", "family": "FF", "construct": "stage",
                          "bundle": {"name": "u_t0.xa", "from": dict(end), "to": dict(end), "bits": 283, "rtl_hint": "u_t0/xa"},
                          "evidence": {"wns_ps": -148.7, "n_endpoints": 18, "need_cycles": 2, "path_um": 0, "dist_um": 0,
                                       "cells": 0, "loop_k": None, "loop_true": False, "worst_path": ["a", "b"]},
                          "ask": {"stages": 1}, "alternatives": [{"construct": "multicycle", "ask": {"access_cycles": 2}}]}]}


def response(req, status="APPLIED"):
    res = {"id": "r001", "status": status, "reason": ""}
    if status != "REFUSED":
        res.update(generator={"tool": "t.py", "args": ["--station-stage", "u_t0"]},
                   cut={"bundles": [{"name": "u_t0.xa", "bits": 283}], "instances": "all instances of the type"},
                   lag=[{"scope": "col_x|u_t0.xa", "delta_cycles": 1, "rate": 1, "access_cycles": 1}],
                   price={"tok_s_pct": -0.03, "basis": "DERIVED"})
    else:
        res["reason"] = "NO-GENERATOR-KNOB: none"
    done = status in ("APPLIED", "WIDENED")
    return {"schema": C.RESPONSE_SCHEMA, "die": "S81", "type": "col_x", "iter": 0, "request_sha": C.request_sha(req),
            "results": [res], "outputs": [], "new_plan": "",
            "exact": {"bench_off": ["a"], "bench_on": ["b"], "mutations": [{"name": "drop", "argv": ["c"], "expect": "FAIL"}],
                      "lag_table": "lag.json"} if done else {},
            "rebuild": {"types": ["col_x"], "spec": "s"} if done else {}}


class T(unittest.TestCase):
    def test_need_cycles(self):
        for slack, c in [(10, 1), (900, 1), (-42, 1), (-42.1, 2), (-148.7, 2), (-875, 2), (-875.5, 3), (-1727.8, 4)]:
            self.assertEqual(C.need_cycles(slack), c, slack)

    def test_request_ok_and_roundtrip(self):
        r = request()
        # -148.7 needs 2 clock edges
        self.assertEqual(C.check_request(r), [])
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "r.json")
            C.dump(r, p)
            self.assertEqual(C.load_request(p), r)
        r2 = json.loads(json.dumps(r, sort_keys=True))
        self.assertEqual(C.request_sha(r), C.request_sha(r2))
        r2["iter"] = 1
        self.assertNotEqual(C.request_sha(r), C.request_sha(r2))

    def bad(self, mut, needle):
        r = request()
        mut(r)
        errs = C.check_request(r)
        self.assertTrue(any(needle in e for e in errs), (needle, errs))
        self.assertRaises(C.CutError, C.validate, r)

    def test_request_bad_fields(self):
        q = lambda r: r["requests"][0]
        self.bad(lambda r: r.pop("die"), "die: missing")
        self.bad(lambda r: r.update(die="HBM"), "die: must be one of")
        self.bad(lambda r: r.update(zzz=1), "zzz: unknown key")
        self.bad(lambda r: r["kit"].update(stage="synth"), "kit.stage")
        self.bad(lambda r: r["clock"].update(propagated=False), "clock.propagated")
        self.bad(lambda r: r["clock"].update(limit_ps=-100), "clock.limit_ps")
        self.bad(lambda r: r["summary"].update(n_endpoints=17), "summary.by_family: sums")
        self.bad(lambda r: q(r).update(family="LATCH"), "requests[0].family")
        self.bad(lambda r: q(r)["evidence"].update(need_cycles=3), "evidence.need_cycles")
        self.bad(lambda r: q(r)["evidence"].update(loop_true="no"), "evidence.loop_true")
        self.bad(lambda r: q(r)["evidence"].update(wns_ps=True), "evidence.wns_ps")
        self.bad(lambda r: q(r).update(ask={"stages": 0}), "ask.stages")
        self.bad(lambda r: q(r).update(construct="retime"), "construct: must be one of")
        self.bad(lambda r: q(r).update(family="RESET"), "family RESET cannot ask")
        self.bad(lambda r: q(r).update(family="PORT"), "ask.side: missing")
        self.bad(lambda r: r["requests"].append(copy.deepcopy(q(r))), "duplicate")
        self.bad(lambda r: q(r)["alternatives"][0].update(ask={}), "alternatives[0].ask.access_cycles")

    def test_extension_keys_allowed(self):
        r = request()
        r["x_note"] = 1
        r["requests"][0]["evidence"]["x_latch"] = True
        self.assertEqual(C.check_request(r), [])

    def test_response(self):
        r = request()
        for st in ("APPLIED", "ALREADY", "REFUSED"):
            self.assertEqual(C.check_response(response(r, st), r), [], st)
        p = response(r)
        p["exact"]["mutations"] = []
        self.assertTrue(any("exact.mutations" in e for e in C.check_response(p)))
        p = response(r)
        p["exact"]["mutations"][0]["expect"] = "PASS"
        self.assertTrue(any("expect" in e for e in C.check_response(p)))
        p = response(r, "REFUSED")
        p["results"][0]["reason"] = "dunno"
        self.assertTrue(any("results[0].reason" in e for e in C.check_response(p)))
        p["results"][0]["reason"] = "INEXACT-AS-ASKED"
        self.assertTrue(any("widen_to" in e for e in C.check_response(p)))
        p["results"][0]["widen_to"] = "u_t0 whole word"
        self.assertEqual(C.check_response(p, r), [])
        p = response(r)
        p["request_sha"] = "0"
        self.assertTrue(any("request_sha" in e for e in C.check_response(p, r)))
        p = response(r)
        p["results"][0]["id"] = "r009"
        es = C.check_response(p, r)
        self.assertTrue(any("not answered" in e for e in es) and any("not in the request" in e for e in es))
        p = response(r)
        del p["results"][0]["lag"]
        self.assertTrue(any("results[0].lag: missing" in e for e in C.check_response(p)))

    def test_lag_merge_idempotent(self):
        r = request()
        es = C.response_lag_entries(r, response(r))
        t, ch = C.merge_lag(C.empty_lag("S81"), es)
        self.assertTrue(ch)
        t2, ch = C.merge_lag(t, es)
        self.assertFalse(ch)
        self.assertEqual(t, t2)
        es[0]["delta_cycles"] = 2
        t3, ch = C.merge_lag(t2, es)
        self.assertTrue(ch)
        self.assertEqual(len(t3["entries"]), 1)
        r1 = dict(r, iter=1)
        t4, _ = C.merge_lag(t3, C.response_lag_entries(r1, response(r1)))
        self.assertEqual(len(t4["entries"]), 2)
        self.assertEqual(C.total_lag(t4, "col_x", "col_x|u_t0.xa"), (3, 1, 1))
        with tempfile.TemporaryDirectory() as d:
            p = C.lag_path(d, "S81")
            self.assertEqual(C.load_lag(p, "S81")["entries"], [])
            C.dump(t4, p)
            self.assertEqual(C.load_lag(p, "S81"), t4)
            self.assertRaises(C.CutError, C.load_lag, p, "KV")

    def test_applied_without_a_proof_block_is_legal_but_a_partial_block_is_not(self):
        r = request()
        p = response(r)
        p["exact"] = {}
        self.assertEqual(C.check_response(p, r), [])
        p["exact"] = {"bench_off": ["a"]}
        self.assertTrue(any("exact." in e for e in C.check_response(p, r)))

    def test_lock(self):
        r = request()
        p = response(r)
        with tempfile.TemporaryDirectory() as d:
            path, ch = C.record_lock(d, r, p)
            self.assertTrue(ch and path.endswith("physical/die_plan/s81/die_lock.json"))
            first = open(path).read()
            self.assertEqual(C.record_lock(d, r, p), (path, False))          # replay changes nothing
            self.assertEqual(open(path).read(), first)
            t = C.load_lock(path, "S81")
            self.assertEqual(json.loads(C.lock_text(t)), t)
            self.assertEqual(len(first.splitlines()), 3)                     # header, one entry line, closer
            e = t["entries"]["col_x|col_x|u_t0.xa"]
            self.assertEqual((e["min_stages"], e["access_cycles"], e["rate"], e["reset_stages"], e["reseat"], e["dataflow"], e["scope"]),
                             (1, 1, 1, 0, None, None, "edge"))
            r1 = dict(r, iter=1)
            C.record_lock(d, r1, response(r1))                               # a later iteration adds its stages
            e = C.load_lock(path, "S81")["entries"]["col_x|col_x|u_t0.xa"]
            self.assertEqual((e["min_stages"], [s["iter"] for s in e["sources"]]), (2, [0, 1]))
            for st in ("REFUSED", "ALREADY"):
                r2 = dict(r, iter=2)
                self.assertFalse(C.record_lock(d, r2, response(r2, st))[1])
            seat = copy.deepcopy(r)
            seat["iter"] = 3
            seat["requests"][0].update(family="RESEAT", construct="reseat", ask={"reseat": {"from": "a", "to": "b"}}, alternatives=[])
            p3 = response(seat)
            p3["results"][0]["lag"] = [{"scope": "col_x|seat", "delta_cycles": 0, "rate": 1, "access_cycles": 1}]
            C.record_lock(d, seat, p3)
            e = C.load_lock(path, "S81")["entries"]["col_x|col_x|seat"]
            self.assertEqual((e["scope"], e["reseat"], e["min_stages"]), ("region", {"from": "a", "to": "b"}, 0))
            self.assertRaises(C.CutError, C.load_lock, path, "KV")
            ra = dict(r, iter=4, x_source={"report_sha": "rr"})
            pa = response(ra)
            pa["results"][0]["x_abs"] = {"stages": 3}
            C.record_lock(d, ra, pa)
            e = C.load_lock(path, "S81")["entries"]["col_x|col_x|u_t0.xa"]
            self.assertEqual((e["abs"], e["min_stages"]), ({"stages": 3, "tool_sha": "", "report_sha": "rr"}, 3))
            self.assertFalse(C.record_lock(d, ra, pa)[1])

    def test_families(self):
        self.assertIsInstance(C.load_families()["families"], list)
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "f.json")
            e = {"type": r"kv3_pv.*", "die": "KV", "family": "kvpv", "adapter": ["python3", "a.py"]}
            C.write_json({"schema": C.FAMILIES_SCHEMA, "families": [e]}, p)
            self.assertEqual(C.lookup_family("KV", "kv3_pv_v2", p)["family"], "kvpv")
            self.assertIsNone(C.lookup_family("S81", "kv3_pv_v2", p))
            self.assertIsNone(C.lookup_family("KV", "xkv3_pv", p))
            e2 = dict(e, family="other", type=r"kv3_.*")
            C.write_json({"schema": C.FAMILIES_SCHEMA, "families": [e, e2]}, p)
            self.assertRaises(C.CutError, C.lookup_family, "KV", "kv3_pv", p)
            e2["priority"] = -1
            C.write_json({"schema": C.FAMILIES_SCHEMA, "families": [e, e2]}, p)
            self.assertEqual(C.lookup_family("KV", "kv3_pv", p)["family"], "kvpv")


if __name__ == "__main__":
    unittest.main()
