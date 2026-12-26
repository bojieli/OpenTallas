"""FLOW-21 11-01 (COORD 08:2x): kit-wave PLACE as a detached service released by the fresh PLACE receipt while the
async pre-route LEC proof owner keeps running; terminal rc / lost client / resume / sync fallback"""
import json
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import autopilot as AP
import kit_wave as KW

# FLEET-WATCH-R8 11-21: run_item re-picks the spec hosts from the LIVE ~/coord kit_wave.json gen_hosts (repick_stage_hosts); the fixture hosts must not depend on it
# KW-REPICK-PIN 11-24: patched for this module only (a module-level assignment replaced it for every later test in the process: test_repick_hosts failed)
_REPICK_PATCH = patch.object(KW, "repick_stage_hosts", lambda sp, cfg_path=None, **_kw: sp)


def setUpModule():
    _REPICK_PATCH.start()


def tearDownModule():
    _REPICK_PATCH.stop()

RECEIPT = {"path": "/w/gen/T/physical_completion/dpkit-T-1.json", "run_id": "dpkit-T-1", "proof_owner": "dpkit-T-1",
           "proof_pending": True, "checkpoint": {"path": "run/results/asap7/x/base/3_place.odb", "size": 9, "mtime_ns": 1}}


_REAL_RUN = subprocess.run      # the tests replace subprocess.run for the whole process


def claim_on_disk(d, argv):
    """the kit claim command (KW.kit_claim_cmd) is RUN, not answered by a constant: its own shell text, with the kit path /w moved into the test's folder d"""
    return _REAL_RUN(["bash", "-c", re.sub(r"(?<![\w./-])/w(?=[/ ])", f"{d}/w", argv[-1])], capture_output=True, text=True, timeout=20)


class Fake:
    def __init__(self, d, async_ok=True, receipt=True, client_rc=None, active=True, journal=""):
        self.d, self.calls = Path(d), []
        self.async_ok, self.receipt, self.client_rc, self.active = async_ok, receipt, client_rc, active
        self.journal = journal

    def __call__(self, argv, **kw):
        s = " ".join(argv)
        self.calls.append(s)
        out, rc = "", 0
        if argv[0] == "journalctl":
            out = self.journal
        elif f"/w/{KW.KIT_CLAIM}" in s:
            return claim_on_disk(self.d, argv)
        elif "stack13_postgen" in s:
            out = "STACK13_POSTGEN PRESENT /w/gen/T: stack13_kit.json present\n"
        elif "KW_GEOM_TOOLS_OK" in s:
            out = re.search(r"KW_GEOM_TOOLS_OK [0-9a-f]{16}", s).group(0) + "\n"
        elif "KW_ASYNC_OK" in s:
            out = "KW_ASYNC_OK\n" if self.async_ok else "KW_ASYNC_NO\n"
        elif argv[0] == "systemd-run":
            if self.client_rc is not None:
                (self.d / "place.live.log").write_text(f"KW_PLACE_START 1 u\nKW_PLACE_RC={self.client_rc}\n")
        elif argv[:3] == ["systemctl", "--user", "is-active"]:
            if self.active is None:
                return SimpleNamespace(returncode=1, stdout="", stderr="Failed to connect to bus")
            out, rc = ("active\n", 0) if self.active else ("inactive\n", 3)
        elif "KW_PLACE_RECEIPT" in s or "physical_completion" in s:
            out = ("KW_PLACE_RECEIPT " + json.dumps(RECEIPT) + "\n") if self.receipt else ""
        elif "run_kit.sh" in s:
            out = "ot-run: RAN on epyc2 (unit oth-1): exit 0\n"
        elif "3_place.odb" in s:
            out = "/w/gen/T/run/results/asap7/x/base/3_place.odb\nNumber of cells: 1000\n" + ("LAYOUT_PNG\n" if "layout_review" in s else "")
        elif "layout_review" in s:                     # KW-FIX-45 required place render (place_render_probe)
            out = "LAYOUT_PNG\n"
        elif "geom_check.sh" in s:
            out = "AP_AUTO_GEOM AUTO-GEOM PASS T fill=ok(0.5)\n"
        if "KW_PREPLACE_LEC" in s:
            out += 'KW_PREPLACE_LEC {"verdict":"SKIPPED","reason":"R-MINIMAL"}\n'
        return SimpleNamespace(returncode=rc, stdout=out, stderr="")


def spec(d, gen_host="intel1"):
    sp = {"die": "s81", "item": "T", "event": "e", "plan": "/p/plan.json", "gen_host": gen_host, "src": "/src",
          "root": "/w0", "work": "/w", "kit_rtl": {}, "gen_args": [], "preflight_args": [], "hosts": ["intel1", "intel2", "epyc2"],
          "hub": "intel2", "place_prefer": [], "place_mem_gb": 48, "place_threads": 8, "geom_mem_gb": 24,
          "gen_mem_gb": 16, "bind_mem_gb": 24, "ot_run": "ot-run"}
    p = Path(d) / "spec.json"
    p.write_text(json.dumps(sp))
    return p


def test_event_wave_stages_declare_exact_composed_inputs():
    src = "/srv/opentallas-scratch2/claude/head-west/trees/w5"
    rt = "/srv/opentallas-scratch2/claude/rt/c0b6e2d03408"
    bind = "/srv/opentallas-scratch2/kit-store/snaps/0123/root/bind"
    plan = f"{src}/plan_of_record/plan.json"
    sp = {"src": src, "plan": plan, "tools_rt": rt, "kit_rtl": {"bind_out": bind}, "root": "/w0"}
    work = "/w0/one-kit"
    launch = KW.rt_launch_path(src, rt)
    mirror = KW.rt_mirror_path(src, rt)
    command = KW.rt_tree_cmd(sp) + f"cd {launch} && OT_KIT_BIND_OUT={bind} PLAN={plan} bash {src}/kit_rtl.sh"
    stages = KW.event_wave_stages(sp, work, command)
    assert stages == [x for p in (src, rt, mirror, launch, bind) for x in ("--stage", p)]


def test_preplace_lec_exit_zero_requires_proof_not_a_skip(tmp_path):
    namespace = {}
    exec(AP.PREPLACE_LEC_READER, namespace)
    read_lec = namespace["read_preplace_lec"]
    ready = tmp_path / "lec_async.ready"
    (tmp_path / "lec_async.rc").write_text("0\n")
    (tmp_path / "lec_async.done").touch()
    assert read_lec(tmp_path)["verdict"] == "UNVERIFIED"

    (tmp_path / "lec_async.log").write_text("LEC_PREPLACE_DROPPED R-MINIMAL\nLEC exit 0\n")
    assert read_lec(tmp_path)["verdict"] == "SKIPPED"

    ready.write_text("1\npython3 -I /work/lec.py /work\n")
    assert read_lec(tmp_path)["verdict"] == "UNVERIFIED"
    report = tmp_path / "lec" / "lec.json"
    report.parent.mkdir()
    report.write_text('{"verdict":"EQUIVALENT"}')
    assert read_lec(tmp_path) == {"verdict": "EQUIVALENT", "receipt": "lec/lec.json"}

    ready.write_text("1\necho LEC_PREPLACE_DROPPED R-MINIMAL\n")
    assert read_lec(tmp_path)["verdict"] == "SKIPPED"


class PlaceAsync(unittest.TestCase):
    def go(self, d, fake, gen_host="intel1"):
        real, poll = KW.subprocess.run, KW.PLACE_POLL_S
        KW.subprocess.run, KW.PLACE_POLL_S = fake, 0
        try:
            rc = KW.run_item(spec(d, gen_host))
        finally:
            KW.subprocess.run, KW.PLACE_POLL_S = real, poll
        return rc, json.loads((Path(d) / "result.json").read_text())

    def test_geometry_disk_reservation(self):
        for deferred, item_disk, expected in ((True, 0, 16), (True, 37, 37), (False, 0, None)):
            with self.subTest(deferred=deferred, item_disk=item_disk), tempfile.TemporaryDirectory() as d:
                f = Fake(d)
                p = Path(spec(d))
                sp = json.loads(p.read_text())
                sp.update(geom_grt_deferred=deferred, item_disk_gb=item_disk)
                p.write_text(json.dumps(sp))
                with patch.object(KW, "PLACE_POLL_S", 0), patch.object(KW.subprocess, "run", f):
                    self.assertEqual(KW.run_item(p), 0, (Path(d) / "result.json").read_text()[:1200])
                geom, = [c for c in f.calls if "geom_check.sh" in c and " --threads 4 " in c]
                disk = re.findall(r" --disk (\d+) ", geom)
                self.assertEqual(disk, [] if expected is None else [str(expected)])

    def test_receipt_releases_worker_while_proof_runs(self):
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d)
            rc, res = self.go(d, f)
            self.assertEqual((rc, res["verdict"]), (0, "PASS"))
            self.assertEqual(res["ran_on"], "intel1")
            self.assertEqual(res["place_receipt"]["proof_owner"], "dpkit-T-1")
            run = [c for c in f.calls if c.startswith("systemd-run")]
            self.assertEqual(len(run), 1)
            # KW-FIX-4 11-03: unpinned + staged kit/runner, so ot-run may SPILL it (outputs copied back to the gen host)
            self.assertNotIn("--hosts", run[0])
            self.assertIn("--dir /w/gen/T --stage /w/gen/T --stage /w/gen/run_kit.sh ", run[0])
            self.assertIn(" place 48 8", run[0])
            self.assertFalse([c for c in f.calls if "rsync" in c and ("epyc2:" in c or "pull" in c)])
            self.assertFalse([c for c in f.calls if "ssh -o BatchMode=yes -o ControlPath=none intel1 rm" in c])
            svc = json.loads((Path(d) / "place_service.json").read_text())
            self.assertEqual((svc["launch"], svc["receipt"]["run_id"]), ("launched", "dpkit-T-1"))
            # GEOM ran after the receipt, on the gen host copy
            self.assertTrue(any("geom_check.sh" in c for c in f.calls))

    def test_event_env_reaches_detached_place(self):
        with tempfile.TemporaryDirectory() as d, patch.dict("os.environ", {"OT_RUN_EVENT_ENV": "events/c9.env"}):
            f = Fake(d)
            rc, _ = self.go(d, f)

        self.assertEqual(rc, 0)
        run = [c for c in f.calls if c.startswith("systemd-run")]
        self.assertEqual(len(run), 1)
        self.assertIn(f"--setenv=OT_RUN_EVENT_ENV={Path.cwd() / 'events/c9.env'}", run[0])

    def test_private_place_stops_before_geometry_probe(self):
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d)
            p = spec(d)
            sp = json.loads(p.read_text())
            sp.update(private={"wave_env": {}}, goal="place")
            p.write_text(json.dumps(sp))
            with (
                patch.object(KW, "private_config_text", return_value='{"dies":{"s81":{}}}'),
                patch.object(KW, "private_spec_stale", return_value=""),
                patch.object(KW, "PLACE_POLL_S", 0),
                patch.object(KW.subprocess, "run", f),
            ):
                rc = KW.run_item(p)
            res = json.loads((Path(d) / "result.json").read_text())
            self.assertEqual((rc, res["verdict"], res["stage"]), (0, "PASS", "place"))
            self.assertEqual(res["evidence"], "intel1:/w/gen/T/run/results/asap7/x/base/3_place.odb")
            self.assertEqual(res["preplace_lec"], {"verdict": "SKIPPED", "reason": "R-MINIMAL"})
            self.assertFalse(any("geom_check.sh" in c or "signoff_chain" in c for c in f.calls))

    def test_private_worker_reattaches_without_new_plan_review(self):
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d)
            p = spec(d)
            sp = json.loads(p.read_text())
            sp.update(private={"wave_env": {}}, goal="place", launch_plan_review_required=True)
            p.write_text(json.dumps(sp))
            (Path(d) / "place_service.json").write_text(json.dumps({
                "unit": "existing-place", "argv": ["ot-run", "place"], "kit": "/w/gen/T",
                "host": "intel1", "started": 1, "log": str(Path(d) / "place.live.log"),
            }))
            with (
                patch.object(KW, "private_plan_visual_policy", side_effect=AssertionError("already launched")),
                patch.object(KW, "src_manifest_cmd", side_effect=AssertionError("already sealed")),
                patch.object(KW.subprocess, "run", f),
            ):
                rc = KW.run_item(p)
            res = json.loads((Path(d) / "result.json").read_text())
            self.assertEqual((rc, res["verdict"], res["stage"]), (0, "PASS", "place"))
            self.assertFalse(any(c.startswith("systemd-run") or "rm -rf" in c for c in f.calls))

    def test_place_spill_false_keeps_gen_host_pin(self):
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d)
            real, poll = KW.subprocess.run, KW.PLACE_POLL_S
            KW.subprocess.run, KW.PLACE_POLL_S = f, 0
            try:
                p = spec(d)
                sp = json.loads(p.read_text()); sp["place_spill"] = False; p.write_text(json.dumps(sp))
                rc = KW.run_item(p)
            finally:
                KW.subprocess.run, KW.PLACE_POLL_S = real, poll
            run = [c for c in f.calls if c.startswith("systemd-run")]
            self.assertEqual(rc, 0)
            self.assertIn("--hosts intel1 ", run[0])
            self.assertNotIn("--stage", run[0])

    def test_private_empty_spill_pool_keeps_the_frozen_producer(self):
        for async_ok in (True, False):
            with self.subTest(async_ok=async_ok), tempfile.TemporaryDirectory() as d:
                f = Fake(d, async_ok=async_ok)
                p = spec(d, gen_host="epyc7")
                sp = json.loads(p.read_text())
                sp.update(private={"wave_env": {}}, goal="place",
                          hosts=["epyc7", "intel1", "epyc8", "intel2"], roam_hosts=["epyc7"],
                          place_spill=False, place_spill_hosts=[])
                p.write_text(json.dumps(sp))
                with (
                    patch.object(KW, "private_config_text", return_value='{"dies":{"s81":{}}}'),
                    patch.object(KW, "private_spec_stale", return_value=""),
                    patch.object(KW, "PLACE_POLL_S", 0),
                    patch.object(KW.subprocess, "run", f),
                ):
                    rc = KW.run_item(p)
                self.assertEqual(rc, 0, (Path(d) / "result.json").read_text())
                runs = [c for c in f.calls if "--threads 8 --dir /w/gen/T " in c and " place 48 8" in c]
                self.assertEqual(len(runs), 1, f.calls)
                self.assertIn("--hosts epyc7 ", runs[0])
                self.assertIn("--strict-host --no-spill ", runs[0])
                self.assertNotIn("--stage", runs[0])
                self.assertFalse(any("rsync" in c and ":/w/gen/" in c and "epyc8" in c for c in f.calls))
                self.assertEqual(json.loads(p.read_text()), sp)

    def test_invalid_explicit_place_pool_fails_before_generation(self):
        with tempfile.TemporaryDirectory() as d:
            p = spec(d, gen_host="epyc7")
            sp = json.loads(p.read_text())
            sp.update(private={"wave_env": {}}, goal="place",
                      hosts=["epyc7", "epyc8"], roam_hosts=["epyc7"],
                      place_spill=True, place_spill_hosts=[])
            p.write_text(json.dumps(sp))
            with patch.object(KW.subprocess, "run", side_effect=AssertionError("started an external action")):
                self.assertEqual(KW.run_item(p), 1)
            res = json.loads((Path(d) / "result.json").read_text())
            self.assertEqual((res["verdict"], res["stage"]), ("FAIL", "place_hosts"))
            self.assertIn("invalid or empty approved PLACE host pool", res["tail"])

    def test_terminal_client_rc_is_the_place_result(self):
        with tempfile.TemporaryDirectory() as d:
            rc, res = self.go(d, Fake(d, receipt=False, client_rc=5))
            self.assertEqual((rc, res["verdict"], res["stage"]), (1, "FAIL", "place"))

    def test_lost_client_fails_without_duplicate_launch(self):
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d, receipt=False, active=False)
            rc, res = self.go(d, f)
            self.assertEqual(res["verdict"], "FAIL")
            self.assertIn("KW_PLACE_LOST", res["tail"])
            self.assertEqual(len([c for c in f.calls if c.startswith("systemd-run")]), 1)

    def test_unknown_unit_probe_accepts_receipt_without_declaring_lost(self):
        with tempfile.TemporaryDirectory() as d:
            fake = Fake(d, active=None)
            with patch.object(KW.time, "sleep"):
                rc, res = self.go(d, fake)
            self.assertEqual((rc, res["verdict"]), (0, "PASS"))
            self.assertNotIn("KW_PLACE_LOST", (Path(d) / "place.log").read_text())
            self.assertEqual(len([c for c in fake.calls if c.startswith("systemd-run")]), 1)

    def test_unknown_unit_probe_does_not_retire_existing_place_service(self):
        class MissingCopyback(Fake):
            def __call__(self, argv, **kw):
                result = super().__call__(argv, **kw)
                if "KW_PROBE_OK" in " ".join(argv):
                    return SimpleNamespace(returncode=0, stdout="KW_PROBE_OK", stderr="")
                return result

        with tempfile.TemporaryDirectory() as d:
            run = Path(d)
            log = run / "place.live.log"
            log.write_text("KW_PLACE_RC=0\n")
            (run / "place_service.json").write_text(json.dumps(
                {"unit": "kwp-x", "argv": ["ot-run"], "kit": "/w/gen/T", "host": "intel1",
                 "started": 1.0, "log": str(log), "launch": "launched"}))
            fake = MissingCopyback(d, active=None)
            with patch.object(KW.time, "sleep"):
                rc, res = self.go(d, fake)
            self.assertEqual((rc, res["verdict"]), (0, "PASS"))
            self.assertFalse((run / "place_service.stale.json").exists())
            self.assertFalse(any(c.startswith("systemd-run") for c in fake.calls))

    def test_terminal_foreign_place_regenerates_with_current_spec(self):
        with tempfile.TemporaryDirectory() as d:
            run = Path(d)
            log = run / "place.live.log"
            log.write_text("KW_PLACE_RC=0\n")
            old = {"unit": "old-place", "argv": ["ot-run", "place"], "kit": "/old-event/gen/T",
                   "host": "intel1", "started": 1.0, "log": str(log), "launch": "launched"}
            (run / "place_service.json").write_text(json.dumps(old))
            fake = Fake(d, active=False, client_rc=0)
            rc, result = self.go(d, fake)
            self.assertEqual((rc, result["verdict"]), (0, "PASS"))
            self.assertNotIn("/old-event/gen/T", result["kit"])
            archives = list(run.glob("place-service-stale.*/place_service.json"))
            self.assertEqual(len(archives), 1)
            self.assertEqual(json.loads(archives[0].read_text()), old)
            self.assertEqual((archives[0].parent / "place.live.log").read_text(), "KW_PLACE_RC=0\n")
            self.assertTrue(any(c.startswith("systemd-run") and "--dir /w/gen/T" in c for c in fake.calls))

    def test_active_or_same_work_foreign_place_is_not_reused_or_replaced(self):
        cases = (("/old-event/gen/T", None, True), ("/w/gen/T", "e" * 64, False))
        for kit, identity, active in cases:
            with self.subTest(kit=kit), tempfile.TemporaryDirectory() as d:
                run = Path(d)
                old = {"unit": "old-place", "argv": ["ot-run", "place"], "kit": kit,
                       "host": "intel1", "started": 1.0, "log": str(run / "place.live.log"),
                       "spec_sha256": identity}
                descriptor = run / "place_service.json"
                descriptor.write_text(json.dumps(old))
                fake = Fake(d, active=active)
                rc, result = self.go(d, fake)
                self.assertEqual((rc, result["verdict"], result["stage"]), (1, "FAIL", "place_service"))
                self.assertEqual(KW.classify(result["stage"], result["tail"])[0], "INFRA")
                self.assertEqual(json.loads(descriptor.read_text()), old)
                self.assertFalse(any(c.startswith("systemd-run") for c in fake.calls))

    def test_lost_client_is_infra_not_unclassified(self):
        # PLACE-LOST-1125: 26 KW_PLACE_LOST rows were UNCLASSIFIED place FAILs routed to design owners
        with tempfile.TemporaryDirectory() as d:
            rc, res = self.go(d, Fake(d, receipt=False, active=False))
            self.assertEqual(KW.classify(res["stage"], res["tail"])[0], "INFRA")

    def test_client_rc_in_journal_wins_over_lost(self):
        # PLACE-LOST-1125 (QC sle_su_l1 V4 11-25): the log redirect failed, KW_PLACE_RC=0 reached only the unit journal
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d, receipt=False, active=False, journal="KW_PLACE_START 1 kwp-x\not-run: RAN on epyc10 (unit oth-1): exit 0\nKW_PLACE_RC=0\n")
            rc, res = self.go(d, f)
            self.assertEqual((rc, res["verdict"]), (0, "PASS"))
            self.assertNotIn("KW_PLACE_LOST", (Path(d) / "place.log").read_text())
            self.assertEqual(len([c for c in f.calls if c.startswith("systemd-run")]), 1)

    def test_fresh_receipt_after_client_end_passes(self):
        with tempfile.TemporaryDirectory() as d:
            rc, res = self.go(d, Fake(d, receipt=True, active=False))
            self.assertEqual((rc, res["verdict"]), (0, "PASS"))
            self.assertEqual(res["place_receipt"]["proof_owner"], "dpkit-T-1")

    def test_client_stopped_from_outside_is_named_and_infra(self):
        # PLACE-LOST-1125: RESTAGE stopped waiting PLACE clients (S81 t36/t12/t6 11-22, SIGTERM 143); the live worker booked LOST
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d, receipt=False, active=False, journal="Stopping kwp-x.service - /bin/bash -c ...\nStopped kwp-x.service.\n")
            rc, res = self.go(d, f)
            self.assertEqual((rc, res["verdict"]), (1, "FAIL"))
            self.assertIn("KW_PLACE_STOPPED", res["tail"])
            self.assertEqual(KW.classify(res["stage"], res["tail"])[0], "INFRA")

    def test_relative_spec_path_gives_absolute_place_log(self):
        # PLACE-LOST-1125: the PLACE unit runs in $HOME, so its `exec >> log` path must be absolute
        import os
        with tempfile.TemporaryDirectory() as d:
            sub = Path(d) / "private_specs" / "L" / "x"
            sub.mkdir(parents=True)
            spec(sub)
            cwd = os.getcwd()
            real, poll = KW.subprocess.run, KW.PLACE_POLL_S
            f = Fake(sub)
            KW.subprocess.run, KW.PLACE_POLL_S = f, 0
            try:
                os.chdir(d)
                KW.run_item(Path("private_specs/L/x/spec.json"))
            finally:
                os.chdir(cwd)
                KW.subprocess.run, KW.PLACE_POLL_S = real, poll
            svc = json.loads((sub / "place_service.json").read_text())
            self.assertTrue(Path(svc["log"]).is_absolute())
            run = [c for c in f.calls if c.startswith("systemd-run")][0]
            self.assertIn(f"exec >> {sub.resolve() / 'place.live.log'}", run.replace(str(sub), str(sub.resolve())))

    def test_restarted_worker_resumes_without_destructive_prep(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "place_service.json").write_text(json.dumps(
                {"unit": "kwp-x", "argv": ["ot-run"], "kit": "/w/gen/T", "host": "intel1", "started": 1.0,
                 "log": str(Path(d) / "place.live.log"), "launch": "launched"}))
            f = Fake(d)
            with patch.object(KW, "hold_generation_directory", side_effect=AssertionError("watcher started a generation holder")):
                rc, res = self.go(d, f)
            self.assertEqual(res["verdict"], "PASS")
            self.assertFalse([c for c in f.calls if "rm -rf" in c or "gen.py" in c or c.startswith("systemd-run")])

    def test_runner_without_phase_receipts_keeps_sync_place(self):
        with tempfile.TemporaryDirectory() as d:
            f = Fake(d, async_ok=False)
            rc, res = self.go(d, f)
            self.assertEqual(res["verdict"], "PASS")
            self.assertFalse([c for c in f.calls if c.startswith("systemd-run")])
            self.assertTrue(any(c.startswith("ot-run") and "run_kit.sh" in c and " place " in c for c in f.calls))
            self.assertFalse(res["place_async"])


class CancelVolume(unittest.TestCase):
    def test_cancel_also_stops_waiting_place_service(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "place_service.json").write_text(json.dumps({"unit": "kwp-abc"}))
            calls = []
            AP = SimpleNamespace(DRY=False, sh=lambda argv, timeout=None: calls.append(argv) or (0, "", ""),
                                 log=lambda *a: None)
            cfg = {"dies": {"s81": {"pilot_queue": True}}}
            st = {"items": {"p": {"die": "s81", "item": "A", "status": "FAIL", "class": "PLAN", "updated": 10.0},
                            "v": {"die": "s81", "item": "B", "status": "RUNNING", "volume": "C", "started": 1.0,
                                  "unit": "kw-b", "dir": d}}}
            real = (KW.pilot_queue_mode, KW.pilot_classes_state, KW.pilot_key)
            KW.pilot_queue_mode = lambda dd, c=None: True
            KW.pilot_classes_state = lambda dd, die, s: (set(), None)
            KW.pilot_key = lambda dd, die, item, kind="type": "C"
            try:
                n = KW.cancel_class_volume(AP, cfg, st, {})
            finally:
                KW.pilot_queue_mode, KW.pilot_classes_state, KW.pilot_key = real
            self.assertEqual(n, 1)
            self.assertIn(["systemctl", "--user", "stop", "kwp-abc"], calls)


if __name__ == "__main__":
    unittest.main()
