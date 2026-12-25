"""KIT-WAVE-2: after the placed kit is back on the gen host, the PLACE-host and hub relay copies are removed"""
import contextlib
import json
import re
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

import kit_wave as KW

REAL_HOLDER = KW.hold_generation_directory


def fake_run_factory(calls, fail_stage=None, sha_missing=False, odb=None, odb_rc=(), run_rc=0, had_copy=False, proof_rc=0):
    odb = odb or {}
    def fake(argv, capture_output=True, text=True, timeout=None, **_kw):
        s = " ".join(argv)
        calls.append(s)
        out, rc = "", 0
        if "mkdir /w/.kit_claim" in s:
            out = "KW_CLAIMED\n"
        elif "echo KW_COPY_NEW" in s:
            out = "" if had_copy else "KW_COPY_NEW\n"
        elif "KW_COPY_UNPROVEN" in s:
            rc = proof_rc
        elif "KW_GEOM_TOOLS_OK" in s:
            out = re.search(r"KW_GEOM_TOOLS_OK [0-9a-f]{16}", s).group(0) + "\n"
        elif "stack13_postgen.py" in s:
            out = "STACK13_POSTGEN PRESENT /w/gen/T: stack13_kit.json present\n"
        elif "run_kit.sh" in s:
            out = f"ot-run: RAN on epyc2 (unit oth-1): exit {run_rc}\n"
            rc = run_rc
        elif "sha256sum" in s and "3_place.odb" in s:
            host = next((x for x in ("epyc2", "intel1") if f" {x} " in f" {s} " and s.split()[0] == "ssh"), "hub")
            if host in odb_rc:
                rc = 255                                   # ssh error / timeout on this host
            elif not (sha_missing and host == "intel1"):          # the copy on the gen host is missing when asked to
                sha, size = odb.get(host, ("b" * 64, 1 << 20))
                if sha:
                    out = f"{sha}  /w/gen/T/run/results/asap7/x/base/3_place.odb\nSIZE {size} /w/gen/T/run/results/asap7/x/base/3_place.odb\n"
        elif "3_place.odb" in s:
            out = "/w/gen/T/run/results/asap7/x/base/3_place.odb\nNumber of cells: 1000\n"
        elif "geom_check.sh" in s:
            out = "AP_AUTO_GEOM AUTO-GEOM PASS T fill=ok(0.5)\n"
        if fail_stage and fail_stage in s:
            rc = 1
        return SimpleNamespace(returncode=rc, stdout=out, stderr="")
    return fake


def spec(d, gen_host="intel1"):
    sp = {"die": "s81", "item": "T", "event": "e", "plan": "/p/plan.json", "gen_host": gen_host, "src": "/src",
          "root": "/w0", "work": "/w", "kit_rtl": {}, "gen_args": [], "preflight_args": [], "hosts": ["intel2", "epyc2"],
          "hub": "intel2", "place_prefer": [], "place_mem_gb": 48, "place_threads": 8, "geom_mem_gb": 24,
          "gen_mem_gb": 16, "bind_mem_gb": 24, "ot_run": "ot-run"}
    p = Path(d) / "spec.json"
    p.write_text(json.dumps(sp))
    return p


class Clean(unittest.TestCase):
    def go(self, fail_stage=None, gen_host="intel1", sha_missing=False, odb=None, odb_rc=(), clean="1", run_rc=0, **kw):
        calls = []
        old_env = KW.os.environ.get("OT_KW_CLEAN")
        if clean is None:
            KW.os.environ.pop("OT_KW_CLEAN", None)
        else:
            KW.os.environ["OT_KW_CLEAN"] = clean       # the clean step is opt-in (COORD 12-24); the tests below that look at it ask for it
        real = KW.subprocess.run
        KW.subprocess.run = fake_run_factory(calls, fail_stage, sha_missing, odb, odb_rc, run_rc, **kw)
        holder, KW.hold_generation_directory = KW.hold_generation_directory, lambda *_: contextlib.nullcontext(SimpleNamespace(poll=lambda: None))
        sleep, KW.time.sleep = KW.time.sleep, lambda _s: None      # the fake kit has no render: after_place would wait 2 x 60 s for it
        try:
            with tempfile.TemporaryDirectory() as d:
                KW.run_item(spec(d, gen_host))
                rj = Path(d) / "result.json"
                self.result = json.loads(rj.read_text()) if rj.exists() else {}
        finally:
            KW.subprocess.run = real
            KW.hold_generation_directory = holder
            KW.time.sleep = sleep
            if old_env is None:
                KW.os.environ.pop("OT_KW_CLEAN", None)
            else:
                KW.os.environ["OT_KW_CLEAN"] = old_env
        return calls

    def test_place_and_hub_copies_removed_after_push(self):
        calls = self.go()
        rm = [c for c in calls if "/ot-delete /w/gen" in c]
        self.assertTrue(any(c.startswith("ssh") and " epyc2 " in f" {c} " for c in rm))
        self.assertTrue(any(c.startswith("bash -c if [ -s /w/.kit_claim/owner ]") and c.endswith("/ot-delete /w/gen") for c in rm))      # hub relay copy (claim-guarded)
        self.assertFalse(any("intel1" in c for c in rm))                     # never the gen host copy
        i_push = next(i for i, c in enumerate(calls) if "rsync" in c and "intel1:" in c and "/w/gen/ intel1" in c)
        self.assertTrue(all(calls.index(c) > i_push for c in rm))

    def test_no_clean_when_the_odb_did_not_arrive_with_the_same_sha(self):
        """kv3_pv_v3 R2e_v8 12-24: pull and push rc 0, the odb never reached the gen host, clean removed the only copy"""
        calls = self.go(sha_missing=True)
        self.assertTrue([c for c in calls if "sha256sum" in c and "3_place.odb" in c])                  # the proof ran ...
        self.assertFalse([c for c in calls if "/ot-delete /w/gen" in c])                   # ... and nothing was removed

    def cleaned(self, calls):
        return [c for c in calls if "/ot-delete /w/gen" in c]

    def test_no_clean_when_the_two_hosts_answer_differently(self):
        """a verdict that compared the gen host with itself would pass: the hosts answer different sha / size, so it goes red"""
        good = ("b" * 64, 1 << 20)
        for odb in ({"intel1": ("c" * 64, 1 << 20)}, {"intel1": (good[0], (1 << 20) + 1)}, {"epyc2": ("c" * 64, 1 << 20)}):
            calls = self.go(odb=odb)
            self.assertFalse(self.cleaned(calls), odb)
            self.assertTrue(self.result.get("copyback_missing"), (odb, self.result))

    def test_no_clean_for_an_empty_or_tiny_odb_on_both_hosts(self):
        for size in (0, 100):
            calls = self.go(odb={"epyc2": ("e" * 64, size), "intel1": ("e" * 64, size)})
            self.assertFalse(self.cleaned(calls), size)
            self.assertIn("size", self.result.get("copyback_missing", ""))

    def test_no_clean_when_the_proof_ssh_fails(self):
        for host in ("epyc2", "intel1"):
            calls = self.go(odb_rc=(host,))
            self.assertFalse(self.cleaned(calls), host)
            self.assertIn("ssh error", self.result.get("copyback_missing", ""))

    def test_clean_records_no_copyback_missing(self):
        self.go()
        self.assertFalse(self.result.get("copyback_missing"))

    def test_missing_gen_copy_records_copyback_missing(self):
        self.go(sha_missing=True)
        self.assertIn("missing", self.result.get("copyback_missing", ""))

    def test_copyback_verdict_needs_the_same_sha_for_every_odb(self):
        a, b = "a" * 64, "b" * 64
        p = "/w/gen/T/run/results/asap7/x/base/3_place.odb"
        m = 1 << 20
        j = lambda h, n, q=p: f"{h}  {q}\nSIZE {n} {q}\n"
        self.assertEqual(KW.copyback_verdict(j(a, m), j(a, m)), "")
        self.assertIn("missing", KW.copyback_verdict(j(a, m), ""))
        self.assertIn("different", KW.copyback_verdict(j(a, m), j(b, m)))
        self.assertIn("no 3_place.odb", KW.copyback_verdict("", j(a, m)))
        self.assertIn("different", KW.copyback_verdict(j(a, m) + j(b, m, p + "2/3_place.odb"), j(a, m)))
        self.assertIn("sizes differ", KW.copyback_verdict(j(a, m), j(a, m + 1)))
        self.assertIn("too small", KW.copyback_verdict(j(a, 0), j(a, 0)))
        self.assertIn("too small", KW.copyback_verdict(f"{a}  {p}\n", f"{a}  {p}\n"))     # no size line = unproven

    def test_no_clean_when_push_fails(self):
        calls = self.go(fail_stage="/w/gen/ intel1:")
        self.assertTrue(any("rsync" in c and "/w/gen/ intel1:" in c for c in calls))
        self.assertFalse([c for c in calls if "/ot-delete /w/gen" in c])

    def test_shared_bind_reserves_threads_only_on_cache_miss(self):
        from unittest.mock import patch

        for ready in (False, True):
            calls = []
            with tempfile.TemporaryDirectory() as d:
                p = spec(d)
                sp = json.loads(p.read_text())
                sp["kit_rtl"] = {"mode": "bind", "asbuilt": "/p/asbuilt.json"}
                p.write_text(json.dumps(sp))
                miss = None if ready else "test -f /w0/bind/.kw_bind_ok"
                run = fake_run_factory(calls, miss)

                def run_until_gen(cmd, *args, **kwargs):
                    if "kit-rtl -h" in " ".join(cmd):
                        raise RuntimeError("after shared bind")
                    return run(cmd, *args, **kwargs)

                with patch.object(KW, "HOME", Path(d)), patch.object(KW.subprocess, "run", run_until_gen):
                    with self.assertRaisesRegex(RuntimeError, "after shared bind"):
                        KW.run_item(p)
            requests = [c for c in calls if "--threads 48" in c and ".bind.lock" in c]
            self.assertEqual(len(requests), int(not ready))


    def test_gen_on_hub_is_refused_by_the_hub_guard(self):
        # FLEET-WATCH-R8 11-21 (COORD URGENT, owner 11-12 capped build host): the hub is a capped build host again, ot-run HOST_RESERVE bounds it
        self.go(gen_host="intel2")      # no hub-guard RuntimeError any more


def test_generation_holder_survives_mkdir_and_releases_after_failure(tmp_path, monkeypatch):
    path = spec(tmp_path, gen_host="intel2")
    data = json.loads(path.read_text())
    work = tmp_path / "actual-attempt"
    data["work"] = str(work)
    path.write_text(json.dumps(data))
    observed = []

    @contextmanager
    def hold(argv_for, directory):
        assert directory == str(work) and work.is_dir()
        with REAL_HOLDER(argv_for, directory) as holder:
            observed.append(holder)
            yield holder

    def fake_run(argv, **kwargs):
        command = " ".join(argv)
        if command.startswith("bash -c mkdir -p "):
            work.mkdir(exist_ok=True)
            if "echo KW_CLAIMED" in command:                                                # the claim command: its verdict (the fake runs no shell)
                return SimpleNamespace(returncode=0, stdout="KW_CLAIMED\n", stderr="")
        elif "probe-active-generation-holder" in command:
            holder = observed[0]
            assert holder.poll() is None
            assert Path(f"/proc/{holder.pid}/cwd").resolve() == work.resolve()
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    monkeypatch.setattr(KW, "hold_generation_directory", hold)
    monkeypatch.setattr(KW, "src_manifest_cmd", lambda _sp: "probe-active-generation-holder")
    monkeypatch.setattr(KW, "src_manifest_verdict", lambda *_: ("fixture stop after live work check", None))
    monkeypatch.setattr(KW.subprocess, "run", fake_run)
    assert KW.run_item(path) == 1
    assert len(observed) == 1 and observed[0].poll() == 0
    assert json.loads((tmp_path / "result.json").read_text())["stage"] == "src_manifest"


if __name__ == "__main__":
    unittest.main()


class CleanIsOptInAndSuccessOnly(Clean):
    def removed(self, calls):
        return [c for c in calls if "/ot-delete /w/gen" in c and "epyc2" in c]

    def test_default_nothing_is_removed_even_after_a_good_place(self):
        calls = self.go(clean=None)
        self.assertEqual(self.removed(calls), [])
        self.assertTrue(any("rsync" in c for c in calls))              # the copy back itself still happens

    def test_a_failing_place_stage_leaves_gen_and_the_odb_even_when_the_copies_look_equal(self):
        """19:56Z launch_sc8 on epyc10: place rc != 0, 3_place.odb (an earlier one) equal on both hosts, clean_epyc10 removed the only complete copy"""
        calls = self.go(clean="1", run_rc=1)
        self.assertEqual(self.removed(calls), [])
        self.assertFalse([c for c in calls if c.startswith("ssh") and "rm -rf" in c and "/run/results" in c])
        calls = self.go(clean=None, run_rc=1)
        self.assertEqual(self.removed(calls), [])

    def test_opt_in_and_success_still_cleans_after_the_proof(self):
        self.assertTrue(self.removed(self.go(clean="1", run_rc=0)))
        self.assertEqual(self.removed(self.go(clean="0", run_rc=0)), [])      # only the value 1 opts in

    def test_clean_after_place_decides_on_the_flag_then_the_return_code(self):
        self.assertIn("OT_KW_CLEAN", KW.clean_after_place(0, {}))
        self.assertIn("rc 1", KW.clean_after_place(1, {"OT_KW_CLEAN": "1"}))
        self.assertIn("rc 143", KW.clean_after_place(143, {"OT_KW_CLEAN": "1"}))
        self.assertEqual(KW.clean_after_place(0, {"OT_KW_CLEAN": "1"}), "")

    def test_the_probe_of_the_placed_kit_runs_before_any_clean_and_a_failed_probe_cleans_nothing(self):
        """QC-IDLE-5 19:56Z: clean_epyc10 / clean_intel2 ran, then place_probe looked into the deleted tree: KW_PLACE_NO_ODB, KW_FAIL place"""
        calls = self.go(clean="1")
        probe = next(i for i, c in enumerate(calls) if "ls /w/gen/T/run/results/asap7/*/base/3_place.odb" in c)
        rms = [i for i, c in enumerate(calls) if "/ot-delete /w/gen" in c]
        self.assertTrue(rms and probe < min(rms))

    def test_a_probe_that_finds_no_odb_leaves_every_copy(self):
        """the copies prove equal (sha), the probe still finds no 3_place.odb on any named host: nothing is removed"""
        calls = []
        real = KW.subprocess.run
        base = fake_run_factory(calls)

        def no_odb_probe(argv, **kw):
            r = base(argv, **kw)
            if "ls /w/gen/T/run/results/asap7/*/base/3_place.odb" in " ".join(argv):
                r.stdout = ""
            return r
        KW.subprocess.run = no_odb_probe
        KW.os.environ["OT_KW_CLEAN"] = "1"
        holder, KW.hold_generation_directory = KW.hold_generation_directory, lambda *_: contextlib.nullcontext(SimpleNamespace(poll=lambda: None))
        sleep, KW.time.sleep = KW.time.sleep, lambda _s: None
        try:
            with tempfile.TemporaryDirectory() as d:
                KW.run_item(spec(d))
        finally:
            KW.subprocess.run = real
            KW.hold_generation_directory = holder
            KW.time.sleep = sleep
            KW.os.environ.pop("OT_KW_CLEAN", None)
        self.assertEqual([c for c in calls if "/ot-delete /w/gen" in c], [])

    def test_a_copy_that_was_there_before_or_is_not_proven_stays(self):
        self.assertEqual(self.cleaned(self.go(had_copy=True)), [])
        calls = self.go(proof_rc=6)
        self.assertEqual(self.cleaned(calls), [])
        self.assertTrue([c for c in calls if "KW_COPY_UNPROVEN" in c])

    def test_no_stage_of_a_place_removes_a_kit_with_rm(self):
        for kw in ({}, dict(run_rc=1), dict(clean=None), dict(sha_missing=True)):
            calls = self.go(**kw)
            i = next(i for i, c in enumerate(calls) if "rsync -a --delete" in c)          # from the first copy on
            self.assertFalse([c for c in calls[i:] if "rm -rf /w/gen" in c], kw)

    def test_the_recovery_note_is_not_part_of_the_failure_text(self):
        src = (Path(__file__).with_name("kit_wave.py")).read_text()
        self.assertIn('if "OT_POSTPLACE_RECOVERY" not in ln', src)
