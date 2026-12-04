import json
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autoloop as A  # noqa: E402
import cutreq as C  # noqa: E402
from test_cutreq import request, response  # noqa: E402


class FakeWorld(A.World):
    """jobs finish at submit time; each step's behaviour is scripted"""

    def __init__(self):
        self.n = 2                      # endpoints the next measure reports
        self.refuse = set()             # constructs the adapter refuses
        self.exact = "PASS"
        self.state = "done"
        self.calls = []
        self.rcs = {}
        self.pending = False

    def submit(self, d, unit):
        step = d.name.rstrip("0123456789")
        self.calls.append(step)
        rc = 0
        if step == "measure":
            r = request()
            it = int(d.parent.name[2:])
            r["iter"] = it
            if not self.n:
                r["requests"] = []
                r["summary"] = {"wns_ps": 0.0, "tns_ps": 0.0, "n_endpoints": 0, "by_family": {f: 0 for f in C.FAMILIES}}
            else:
                r["summary"].update(n_endpoints=self.n, by_family=dict(r["summary"]["by_family"], FF=self.n))
            C.dump(r, str(d / "cut_request.json"))
        elif step == "apply":
            req = C.load_request(str(d / "cut_request.json"))
            if req["requests"][0]["construct"] in self.refuse:
                resp, rc = response(req, "REFUSED"), 3
                resp["results"][0]["reason"] = getattr(self, "reason", resp["results"][0]["reason"])
            else:
                resp = response(req)
            resp["iter"] = req["iter"]
            resp["rebuild"] = {"types": ["col_x"], "spec": getattr(self, "spec", "bash rebuild.sh")} if rc == 0 else {}
            decl = getattr(self, "asbuilt", {"leaf_internal": "test unit: no die lane"})
            if decl and rc == 0:
                resp["x_asbuilt"] = decl
            C.write_json(resp, str(d / "cut_response.json"))
            tree_out = re.search(r"--out (\S+)", (d / "apply.sh").read_text()).group(1).strip("'")
            C.write_json(resp, tree_out + "/cut_response.json")
        elif step == "exact":
            layer = getattr(self, "layer", {"mode": "leaf-internal"})
            (d / "exact.json").write_text(json.dumps({"verdict": self.exact, "layers": {"asbuilt": layer}}))
            rc = 0 if self.exact == "PASS" else 1
        elif step == "rebuild":
            rc = getattr(self, "rebuild_rc", 0)
            out = "AUTOLOOP_KIT h2 /new/kit%s\nAUTOLOOP_UNIT u1\n" % d.parent.name if rc == 0 else getattr(self, "rebuild_out", "no free host\n")
            (d / "rebuild.out").write_text(out)
        self.rcs[unit] = rc

    def poll(self, d, unit):
        return None if self.pending else self.rcs[unit]

    def kit_state(self, host, kit):
        return self.state

    def unit_state(self, unit):
        return getattr(self, "unit", "inactive")

    def kit_reports(self, host, kit):
        return getattr(self, "reports", True)

    def run_spec(self, tree, spec):
        return getattr(self, "spec_rc", 0), getattr(self, "spec_out", "")

    def mirror(self, *a):
        pass


# stand-in for ot-run: the --dir / --stage path rule of ot-run-lane-declare, then run the command
FAKE_OTRUN = r'''#!/usr/bin/env python3
import os, re, shlex, subprocess, sys
a = sys.argv[1:]
i = a.index("--")
head, cmd = a[:i], a[i + 1:]
roots = [head[j + 1] for j, w in enumerate(head) if w in ("--dir", "--stage")]
rx = re.compile(r"/(?:srv|home|mnt|archive|media|tmp)/[A-Za-z0-9_.+@%=,:/-]+")
words = []
for w in cmd:
    words += [w] + (shlex.split(w) if " " in w else [])
refs = [p for w in words for p in rx.findall(w)]
for p in list(refs):
    if p.endswith(".sh") and os.path.isfile(p):
        refs += [q for ln in open(p) if not ln.lstrip().startswith("#") for q in rx.findall(ln)]
bad = [p for p in refs if not any(p == r.rstrip("/") or p.startswith(r.rstrip("/") + "/") for r in roots)]
if bad:
    print("ot-run: REFUSED (ISOLATION step 3): %s" % sorted(set(bad)), file=sys.stderr)
    sys.exit(96)
sys.exit(subprocess.run(cmd, cwd=head[head.index("--dir") + 1]).returncode)
'''


class Isolation(unittest.TestCase):
    """the job scripts really run, against the stand-in: a path outside --dir / --stage fails here, not on the fleet"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir="/tmp")
        r = self.root = Path(self.tmp.name).resolve()
        self.tree, self.state, bin_ = r / "tree", r / "coord_state/apply1", r / "bin"
        for d in (self.tree / "tools/autoloop", self.state, bin_):
            d.mkdir(parents=True)
        for name, text in (("ot-run", FAKE_OTRUN), ("git", "#!/bin/sh\nexit 0\n"), ("systemctl", "#!/bin/sh\nexit 0\n")):
            (bin_ / name).write_text(text)
            (bin_ / name).chmod(0o755)
        self.env = dict(os.environ, PATH="%s:%s" % (bin_, os.environ["PATH"]))
        (self.tree / "tools/a.py").write_text("import sys,shutil\na=sys.argv\nshutil.copy(a[a.index('--request')+1], a[a.index('--out')+1]+'/cut_response.json')\n")
        (self.tree / "tools/autoloop/exact_check.py").write_text(
            "import sys,pathlib\na=sys.argv\nout=pathlib.Path(a[a.index('--out')+1])\nassert pathlib.Path(a[a.index('--response')+1]).is_file()\n"
            "(out/'exact.json').write_text(__import__('json').dumps(dict(verdict='PASS', evidence=int('--evidence' in a))))\n")
        (self.tree / "tools/autoloop/exact_s81col.py").write_text("import sys,pathlib\na=sys.argv\npathlib.Path(a[a.index('--out')+1]).write_text('{}')\n")
        (self.state / "cut_request.json").write_text("{}")

    def tearDown(self):
        self.tmp.cleanup()

    def sh(self, script):
        import subprocess
        return subprocess.run(["bash"], input=script, text=True, capture_output=True, env=self.env)

    def test_apply_then_exact(self):
        out = self.tree / "results/autoloop_out/S81/t/it0_apply1"
        r = self.sh(A.apply_script(self.tree, ["python3", "tools/a.py"], self.state / "cut_request.json", "results/autoloop_out/S81/t/it0_apply1", self.state))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.state / "cut_response.json").is_file())
        theirs = self.root / "other_lane"
        adopt = dict(source="other lane", their_root=str(theirs / "wt"), their_out=str(theirs / "out"), their_twin=str(theirs / "wt/twin"),
                     their_logs=str(theirs / "logs"))
        for n, ad in (("exact1", None), ("exact2", adopt)):
            d = self.state.parent / n
            d.mkdir()
            r = self.sh(A.exact_script(self.tree, out, {"exact": {}}, d, ad))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(json.loads((d / "exact.json").read_text()), {"verdict": "PASS", "evidence": int(bool(ad))})

    def test_tree_is_not_moved_under_a_rebuild_unit(self):
        (self.root / "bin/systemctl").write_text("#!/bin/sh\necho autoloop-rebuild-x.service loaded active running\n")
        r = self.sh(A.apply_script(self.tree, ["python3", "tools/a.py"], self.state / "cut_request.json", "results/o", self.state))
        self.assertEqual((r.returncode, "TREE-IN-USE" in r.stdout), (75, True))

    def test_stand_in_refuses_an_outside_path(self):
        argv = A.otrun_argv(self.tree, 1, 1) + ["python3", str(self.tree / "tools/a.py"), "--request", str(self.state / "cut_request.json")]
        r = self.sh(" ".join(A.Q(a) for a in argv))
        self.assertEqual((r.returncode, "REFUSED" in r.stderr), (96, True))


class AsBuilt(unittest.TestCase):
    """DIECOMP v1.4: lag read back from the re-bound die; the must-fail cases"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.req = request()
        self.resp = response(self.req)
        self.resp["results"][0]["x_lanes"] = ["L1"]
        (self.d / "on.log").write_text("MOVED_LANE L1 FAIL\n")
        self.write({"L1": (4, 3), "L2": (5, 4), "L3": (5, 5)})        # L2 moved although nobody asked

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, ages, label=None, requested=("L1",)):
        lanes = {k: {"requested": 1 if k in requested else 0, "moved": (label or {}).get(k, "requested" if a != b else ""),
                     "members": [{"sink": "s", "port": "p", "source": "q", "bound": a, "landed": a, "base_bound": b, "base_landed": b}]}
                 for k, (a, b) in ages.items()}
        (self.d / "measured.json").write_text(json.dumps({"schema": C.MEASURED_SCHEMA, "die": "S81", "lanes": lanes,
                                                          "source": {"bus_groups_sha256": "bb", "base_bus_groups_sha256": "aa"}}))

    def judge(self, lane_mutant=None, where="measured.json"):
        import exact_asbuilt as E
        ex = dict(self.resp["exact"], mutations=[{"name": "lane-not-shifted:L2", "argv": ["x"], "expect": "FAIL"}] if lane_mutant else [])
        ex.pop("lag_table", None)
        if where:
            ex["x_measured_lag"] = where
        ctx = type("X", (), dict(resp=self.resp, exact=ex, out=self.d / "out", path=lambda s, p: self.d / p))()
        (self.d / "out").mkdir(exist_ok=True)
        muts = [{"name": "drop", "verdict": "FAIL", "log": str(self.d / "on.log")}]
        if lane_mutant:
            muts.append({"name": "lane-not-shifted:L2", "verdict": lane_mutant})
        return E.judge(ctx, {"col_x|u_t0.xa": {"delta_cycles": 1, "rate": 1, "access_cycles": 1}}, {}, muts, None)

    def test_predicted_lag_cannot_be_exact(self):
        layer, cells = self.judge(where=None)
        self.assertEqual((layer["mode"], [c["status"] for c in cells]), ("predicted", ["UNOBSERVED"]))
        e = C.response_lag_entries(self.req, self.resp)[0]
        self.assertTrue(e["x_predicted"])
        bad = dict(C.empty_lag("S81"), entries=[dict(e, x_predicted=False)])
        self.assertRaises(C.CutError, C.validate, bad)                     # a predicted lag reported as as-built
        self.assertEqual(self.judge(where="absent.json")[0]["verdict"], "FAIL")      # no silent skip

    def test_moved_unrequested_lane_needs_its_own_mutation(self):
        for mutant, want in ((None, "UNOBSERVED"), ("PASS", "UNOBSERVED"), ("FAIL", "OBSERVED")):
            layer, cells = self.judge(mutant)
            got = {c["member"]: c["status"] for c in cells}
            self.assertEqual((layer["verdict"], got), ("PASS", {"L1": "OBSERVED", "L2": want}), mutant)

    def test_forged_label_and_unmoved_request_fail(self):
        self.write({"L1": (4, 3), "L2": (5, 4)}, label={"L2": ""})
        self.assertEqual(self.judge()[0]["verdict"], "FAIL")
        self.write({"L1": (3, 3), "L2": (5, 4)})
        layer = self.judge("FAIL")[0]
        self.assertEqual(layer["verdict"], "FAIL")
        self.assertIn("REQUESTED-NOT-MOVED", layer["errors"][0])

    def test_lock_carries_the_source(self):
        root = str(self.d)
        C.record_lock(root, self.req, self.resp)
        key = "col_x|col_x|u_t0.xa"
        self.assertTrue(C.load_lock(C.lock_path(root, "S81"), "S81")["entries"][key]["x_predicted"])
        shas = {"bind_sha": "a", "ages_sha": "b"}
        C.record_lock(root, self.req, self.resp, shas)
        e = C.load_lock(C.lock_path(root, "S81"), "S81")["entries"][key]
        self.assertEqual((e["x_predicted"], e["x_asbuilt"], e["min_stages"]), (False, shas, 1))


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.fam = self.root / "families.json"
        C.write_json({"schema": C.FAMILIES_SCHEMA, "families": [{"type": "col_x|qc_x", "die": d, "family": "f", "adapter": ["python3", "a.py"]} for d in ("QC", "S81")]}, str(self.fam))
        self.allow = self.root / "autoloop.json"
        self.w = FakeWorld()

    def tearDown(self):
        self.tmp.cleanup()

    def loop(self, die="QC", t="col_x", kit="/k"):
        w = self.w
        real = w.submit

        def submit(d, unit):
            real(d, unit)
            for f in ("cut_request.json", "cut_response.json"):
                p = d / f
                if p.is_file():
                    o = json.loads(p.read_text())
                    o["die"] = die
                    if f == "cut_response.json":
                        o["request_sha"] = C.request_sha(C.load_request(str(d / "cut_request.json")))
                    p.write_text(json.dumps(o))
        w2 = FakeWorld.__new__(FakeWorld)
        w2.__dict__ = w.__dict__
        w2.submit = submit
        return A.Loop(die, t, kit, "h", self.root / "state", self.allow, str(self.fam), w2, self.root / "tree")

    def test_full_pass(self):
        lp = self.loop()
        self.assertEqual(lp.run(), A.WAIT)                    # measured, applied, checked, rebuild launched
        self.assertEqual(self.w.calls, ["measure", "apply", "exact", "rebuild"])
        self.assertEqual((lp.st["iter"], lp.st["kit"]["host"], lp.st["step"]), (1, "h2", "measure"))
        lp.save()
        self.w.state = "running"
        self.assertEqual(self.loop().run(), A.WAIT)           # resumed, same original kit argument
        self.w.state, self.w.unit = "idle", "active"
        self.assertEqual(self.loop().run(), A.WAIT)           # the launch unit is still active
        self.w.unit, self.w.reports = "inactive", False
        self.assertEqual(self.loop().run(), A.WAIT)           # no report yet: waiting, never stuck
        self.assertEqual(self.w.calls.count("measure"), 1)    # and the old kit is not measured again
        self.w.state, self.w.n, self.w.reports = "done", 0, True
        lp = self.loop()
        self.assertEqual(lp.run(), A.PASS)
        self.assertEqual(lp.st["verdict"], "PASS")
        lp.save()
        self.assertEqual(self.loop().run(), A.PASS)
        self.assertIn("PASS", A.status_line(A.status_rows(self.root / "state")[0]))

    def test_pending_job_is_not_resubmitted(self):
        self.w.pending = True
        lp = self.loop()
        self.assertEqual(lp.run(), A.WAIT)
        self.assertEqual(lp.run(), A.WAIT)
        self.assertEqual(self.w.calls, ["measure"])

    def test_refused_takes_alternative_then_stuck(self):
        self.w.refuse = {"stage"}
        lp = self.loop()
        self.assertEqual(lp.run(), A.WAIT)
        self.assertIn("FF:u_t0.xa=multicycle", lp.st["history"][0]["applied"])
        self.w.calls.clear()
        self.w.refuse = {"stage", "multicycle"}
        lp = self.loop(t="qc_x")
        lp.st["type"] = "qc_x"
        self.assertEqual(self.loop(kit="/k2").run(), A.STUCK)

    def test_rejudged_exact_record_stops_the_loop_as_check_blind(self):
        lp = self.loop()
        ex = Path(self.allow).parent / 'rejudged_exact.json'
        ex.write_text('{"verdict": "CHECK-BLIND"}')
        lp.st['exact'] = str(ex)
        lp.st['step'] = 'measure'
        n = len(self.w.calls)
        self.assertEqual(lp.run(), A.STUCK)
        self.assertEqual((lp.st['verdict'], len(self.w.calls)), ('CHECK-BLIND', n))     # no job, no adoption
        ex.write_text('{"verdict": "PASS"}')
        lp.run()
        self.assertNotEqual(lp.st['verdict'], 'CHECK-BLIND')

    def test_rebuild_contract(self):
        self.w.rebuild_rc = 3
        lp = self.loop()
        self.assertEqual(lp.run(), A.STUCK)
        self.assertEqual((lp.st["verdict"], "no free host" in lp.st["reason"]), ("REBUILD-FAILED", True))
        lp.save()
        n = len(self.w.calls)
        self.assertEqual(self.loop().run(), A.STUCK)          # nothing changed: final, no job
        self.assertEqual(len(self.w.calls), n)
        lp = self.loop()                                      # the launcher that failed is not the current one: retried,
        lp.st["rebuild_failed"]["adapters"] = "old"           # even when the failure was recorded after the code changed
        lp.reopen({"host": lp.st["kit0"]["host"], "dir": lp.st["kit0"]["dir"]})
        self.assertEqual((lp.st["verdict"], "rebuild_failed" in lp.st), ("RUNNING", False))
        self.allow.write_text("{}")                           # an input changed: re-apply, same response -> not rebuilt
        self.w.rebuild_rc = 0
        lp = self.loop()
        self.assertEqual(lp.run(), A.STUCK)
        self.assertEqual(self.w.calls.count("rebuild"), 1)
        lp.save()
        self.w.spec = "bash rebuild.sh --v2"                  # the response changed: rebuilt
        self.allow.write_text("{ }")
        lp = self.loop()
        self.assertEqual(lp.run(), A.WAIT)
        self.assertEqual((lp.st["kit"]["host"], lp.st["kit_unit"], lp.st["iter"]), ("h2", "u1", 1))

    def test_live_job_or_hold_is_waiting(self):
        for reason in ("LIVE-JOB: QC col_x has a running job", "HOLD: owner hold", "NO-HOST: none"):
            self.w = FakeWorld()
            self.w.rebuild_rc, self.w.rebuild_out = 2, reason + "\n"
            lp = self.loop(t="qc_x", kit="/k" + reason[:4])
            lp.dir = lp.dir / reason[:4]
            lp.state_path = lp.dir / "s.json"
            self.assertEqual(lp.run(), A.WAIT)
            self.assertEqual((lp.st["verdict"], lp.st["step"]), ("RUNNING", "rebuild"))
            self.w.rebuild_rc = 0
            self.assertEqual(lp.run(), A.WAIT)
            self.assertEqual((self.w.calls.count("rebuild"), lp.st["iter"]), (2, 1))

    def test_failed_chain_of_a_launched_kit(self):
        for setup in (dict(unit="failed"), dict(spec_rc=2, spec_out="CHAIN-FAILED: row gate ended without ROW-READY"),
                      dict(state="done", reports=False)):
            self.w = FakeWorld()
            lp = self.loop(t="qc_x", kit="/k%d" % len(setup))
            lp.dir = lp.dir / str(list(setup))
            lp.state_path = lp.dir / "s.json"
            self.assertEqual(lp.run(), A.WAIT)
            self.w.__dict__.update(setup)
            self.assertEqual(lp.run(), A.STUCK, setup)
            self.assertEqual((lp.st["verdict"], lp.st["iter"], lp.st["kit"]["host"]), ("REBUILD-FAILED", 0, "h"), setup)

    def test_rebuild_spec_must_be_a_command(self):
        self.w.spec = "private kit of the new plan row"
        lp = self.loop()
        self.assertEqual(lp.run(), A.STUCK)
        self.assertIn("REBUILD-NOT-EXECUTABLE", lp.st["reason"])
        self.assertTrue(A.runnable("X=1 bash tools/a.sh t", ".") and A.runnable("python3 tools/x.py", "."))
        self.assertRaises(ValueError, A.parse_rebuild, "AUTOLOOP_KIT a /b\nAUTOLOOP_KIT a /c\n")

    def test_rebuild_stub_command_end_to_end(self):
        import subprocess
        j = self.root / "job"
        j.mkdir()
        st = {"die": "QC", "type": "t", "iter": 0, "kit": {"host": "h", "dir": "/k"}}
        spec = "bash -c 'echo AUTOLOOP_KIT epyc7 /x/$AUTOLOOP_TYPE'"
        r = subprocess.run(["bash"], input=A.rebuild_script(self.root, spec, st, j, j), text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(A.parse_rebuild((j / "rebuild.out").read_text()), ({"host": "epyc7", "dir": "/x/t"}, ""))

    def test_no_consumer_is_not_retried(self):
        self.w.refuse = {"stage"}
        self.w.reason = "NO-CONSUMER: no calendar"
        lp = self.loop()
        self.assertEqual(lp.run(), A.STUCK)
        self.assertEqual(self.w.calls, ["measure", "apply"])

    def test_no_progress_is_stuck(self):
        lp = self.loop()
        lp.run()
        self.assertEqual(lp.run(), A.STUCK)                    # same failing set, same construct
        self.assertIn("NO-PROGRESS", lp.st["reason"])

    def test_predicted_lag_is_never_rebuilt(self):
        self.w.asbuilt, self.w.layer = None, {"mode": "predicted"}
        lp = self.loop(t="qc_x")
        self.assertEqual(lp.run(), A.STUCK)                     # even though the (faked) exact check says PASS
        self.assertIn("REBUILD-PREDICTED-LAG", lp.st["reason"])
        self.assertNotIn("rebuild", self.w.calls)

    def test_measured_lag_is_rebuilt_and_locked(self):
        self.w.asbuilt = None
        self.w.layer = {"mode": "measured", "moved": {"L1": 1}, "source": {"bind_sha": "b", "ages_sha": "a"}}
        lp = self.loop(t="qc_x")
        self.assertEqual(lp.run(), A.WAIT)
        self.assertIn("rebuild", self.w.calls)
        e = list(C.load_lock(C.lock_path(str(self.root / "tree"), "QC"), "QC")["entries"].values())[0]
        self.assertEqual((e["x_predicted"], e["x_asbuilt"]["bind_sha"]), (False, "b"))

    def test_stale_paths_is_not_a_pass(self):
        real = self.w.submit

        def submit(d, unit):
            self.w.n = 0
            real(d, unit)
            r = json.loads((d / "cut_request.json").read_text())
            r["x_stale_paths"] = {"why": "rejected"}
            (d / "cut_request.json").write_text(json.dumps(r))
        self.w.submit = submit
        lp = A.Loop("QC", "col_x", "/k", "h", self.root / "state", self.allow, str(self.fam), self.w, self.root / "tree")
        self.assertEqual(lp.run(), A.STUCK)
        self.assertIn("STALE-PATHS", lp.st["reason"])

    def test_exact_fail_is_stuck(self):
        self.w.exact = "CHECK-BLIND"
        lp = self.loop()
        self.assertEqual(lp.run(), A.STUCK)
        self.assertNotIn("rebuild", self.w.calls)

    def test_no_adapter(self):
        lp = self.loop(t="other")
        self.assertEqual(lp.run(), A.STUCK)
        self.assertIn("NO-ADAPTER", lp.st["reason"])

    def test_held_redesign_and_representative(self):
        lp = self.loop("S81")
        self.assertEqual(lp.run(), A.HELD)
        self.assertEqual(self.w.calls, ["measure", "apply", "exact"])
        lp.save()
        self.assertEqual(self.loop("S81").run(), A.HELD)       # nothing changed: final, no new job
        self.assertEqual(len(self.w.calls), 3)
        self.allow.write_text(json.dumps({"representatives": {"S81": {"col": [{"type": "col_x", "host": "h9", "kit": "/rep"}]}}}))
        self.w.pending = True
        lp = self.loop("S81")
        self.assertEqual(lp.run(), A.WAIT)
        self.assertEqual((lp.st["kit"], lp.st["step"]), ({"host": "h9", "dir": "/rep"}, "measure"))
        self.assertNotIn("rebuild", self.w.calls)

    def test_held_rule(self):
        self.assertTrue(A.held("KV", "kv3_pv") and A.held("S81", "ot_s81sl_leaf__t1") and A.held("S81", "serdes__t13"))
        self.assertFalse(A.held("S81", "seqhost__t1") or A.held("QC", "cbn_q00") or A.held("HEAD", "hd_x"))
        self.allow.write_text(json.dumps({"representatives": []}))
        self.assertEqual(A.representatives(self.allow), {})

    def test_tool_error_three_times(self):
        def bad(d, unit):
            self.w.rcs[unit] = 1
        self.w.submit = bad
        lp = A.Loop("QC", "col_x", "/k", "h", self.root / "state", self.allow, str(self.fam), self.w, self.root / "tree")
        self.assertEqual([lp.run(), lp.run(), lp.run()], [A.ERROR, A.ERROR, A.STUCK])

    def test_measure_stages_readonly_runtime_and_isolates_batch_attempts(self):
        import subprocess
        from unittest.mock import patch

        source = self.root / "source"
        tool = source / "autoloop"
        tool.mkdir(parents=True)
        (tool / "classify.py").write_text("")
        tool.chmod(0o555)
        tcl = source / "die_plan"
        tcl.mkdir()
        for name in ("tt_setup_repair.tcl", "tt_path_dump.tcl", "loop_strip.tcl"):
            (tcl / name).write_text(name)
        bin_dir = self.root / "bin"
        bin_dir.mkdir()
        (bin_dir / "ssh").write_text('#!/bin/bash\nexec bash -c "${@: -1}"\n')
        (bin_dir / "ot-run").write_text('#!/bin/bash\nwhile [[ $1 != --dir ]]; do shift; done\ntest -f "$2/tool/classify.py" && cp "$2/die_plan/tt_setup_repair.tcl" "$2/out/summary.tsv"\n')
        for name in ("ssh", "ot-run"):
            (bin_dir / name).chmod(0o755)
        env = dict(os.environ, PATH=str(bin_dir) + ":" + os.environ["PATH"])
        driver = self.root / "driver"
        st = {"die": "KV", "type": "t", "iter": 0, "kit": {"host": "epyc10", "dir": "/k"}}
        with patch.object(A, "DRIVER", driver):
            for stamp in ("old", "new"):
                jobdir = self.root / "batch" / stamp / "KV" / "t" / "measure1"
                jobdir.mkdir(parents=True)
                result = subprocess.run(["bash"], input=A.measure_script(st, jobdir, tool),
                                        text=True, env=env, capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual((jobdir / "summary.tsv").read_text(), "tt_setup_repair.tcl")
        self.assertEqual(len(list((driver / "KV" / "t").iterdir())), 2)

    def test_scripts_are_valid_bash(self):
        import subprocess
        st = {"die": "QC", "type": "t", "iter": 0, "kit": {"host": "epyc7", "dir": "/k with space"}}
        d = self.root / "it0" / "x1"
        d.mkdir(parents=True)
        for s in (A.measure_script(st, d), A.apply_script(self.root / "tree", ["python3", "tools/a.py"], d / "r.json", "autoloop_out/x", d),
                  (d / "apply.sh").read_text(), A.exact_script(self.root / "tree", self.root / "tree/out", {}, d),
                  (d / "exact.sh").read_text(),
                  A.rebuild_script(self.root, "bash x.sh a", st, d, d)):
            self.assertEqual(subprocess.run(["bash", "-n"], input=s, text=True).returncode, 0, s)


if __name__ == "__main__":
    unittest.main()
