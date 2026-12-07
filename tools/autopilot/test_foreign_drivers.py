#!/usr/bin/env python3
"""COORD-MOVE 12-06: the hub moved while item drivers kept running as user units on the old hub.  A tick on the new hub must read
them as alive, never launch their item again, never stop them, and must not call one ended before its files are here."""
import inspect
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import foreign_drivers as FD  # noqa: E402
import kit_wave as KW  # noqa: E402
import autopilot as AP  # noqa: E402

LISTING = """F autopilot.service
F ot-input-holder.service
#FD-FILES 0
#FD-UNITS 0
U kw-s81-a-3-1.service
U kwp-0123abcd.service
U ot-input-holder.service
U runitem-x-9.service
S Id=kw-s81-a-3-1.service
S ExecStart={ path=/bin/bash ; argv[]=/bin/bash -c exec >> /home/ubuntu/coord/autopilot/kit_wave/s81_a_b1/unit.log 2>&1; python3 kit_wave.py run-item /home/ubuntu/coord/autopilot/kit_wave/s81_a_b1/spec.json ; }
S
S Id=kwp-0123abcd.service
S ExecStart={ path=/bin/bash ; argv[]=/bin/bash -c exec >> /srv/opentallas-scratch2/claude/hub-coord/autopilot/kit_wave/s81_a_b1/place.log ; }
S
S Id=ot-input-holder.service
S ExecStart={ path=/bin/sh ; argv[]=/bin/sh -c hold ; }
S
S Id=runitem-x-9.service
S ExecStart={ path=/bin/bash ; argv[]=/bin/bash -c python3 kit_wave.py run-item $HOME/coord/autopilot/private_specs/x/spec.json ; }
#FD-END 1796616000
"""


class R:
    def __init__(self, rc=0, out="", err=""):
        self.returncode, self.stdout, self.stderr = rc, out, err


class Base(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        self.d = Path(self.td.name)
        self.env = mock.patch.dict(os.environ, {"AP_FOREIGN_DRIVER_HOSTS": "oldhub", "AP_FOREIGN_DRIVER_DIR": str(self.d / "reg")})
        self.env.start()
        os.environ.pop("AP_FOREIGN_STOP", None)
        FD._CACHE.clear()

    def tearDown(self):
        self.env.stop()
        self.td.cleanup()
        FD._CACHE.clear()

    def reg(self, alive, age=0.0, host="oldhub"):
        (self.d / "reg").mkdir(exist_ok=True)
        (self.d / "reg" / f"{host}.json").write_text(json.dumps({"host": host, "t_list": time.time() - age, "alive": alive}))
        FD._CACHE.clear()


class Registry(Base):
    def test_off_without_hosts(self):
        with mock.patch.dict(os.environ, {"AP_FOREIGN_DRIVER_HOSTS": ""}):
            self.assertEqual(FD.hosts(), [])
            self.assertIsNone(FD.unit_host("kw-s81-a-3-1"))
            self.assertEqual(FD.refusal({"k": {"die": "s81", "item": "a", "unit": "kw-s81-a-3-1"}}, "s81", "a"), "")
            self.assertEqual(FD.stale(), [])

    def test_tests_never_read_the_machine_file(self):
        env = {k: v for k, v in os.environ.items() if k != "AP_FOREIGN_DRIVER_HOSTS"}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch.object(FD.Path, "read_text", side_effect=AssertionError("read")):
            self.assertEqual(FD.hosts(), [])

    def test_missing_registry_owns_every_unit(self):
        self.assertEqual(FD.unit_host("anything"), "oldhub")
        self.assertIn("missing or unreadable", FD.refusal({}, "s81", "a"))
        self.assertEqual(FD.stale(), [("oldhub", None)])

    def test_malformed_registry_fails_closed(self):
        (self.d / "reg").mkdir()
        for bad in ("{", json.dumps({"host": "other", "t_list": 1, "alive": {}}), json.dumps({"host": "oldhub", "t_list": 1, "alive": []})):
            (self.d / "reg" / "oldhub.json").write_text(bad)
            FD._CACHE.clear()
            self.assertEqual(FD.unit_host("u"), "oldhub", bad)

    def test_alive_and_ended(self):
        self.reg({"kw-s81-a-3-1": []})
        self.assertEqual(FD.unit_host("kw-s81-a-3-1"), "oldhub")
        self.assertEqual(FD.unit_host("kw-s81-a-3-1.service"), "oldhub")
        self.assertIsNone(FD.unit_host("kw-s81-b-1-1"))
        self.assertIsNone(FD.unit_host(""))
        self.assertIsNone(FD.unit_host(None))
        self.assertEqual(FD.alive_units(), {"kw-s81-a-3-1", "kw-s81-a-3-1.service"})
        self.assertEqual(FD.stale(), [])
        self.reg({}, age=FD.STALE_WARN_S + 60)
        self.assertEqual(FD.stale()[0][0], "oldhub")

    def test_refusal_by_row_unit_and_place_service(self):
        jd = self.d / "item"
        jd.mkdir()
        (jd / "place_service.json").write_text(json.dumps({"unit": "kwp-0123abcd"}))
        items = {"s81|a|b1": {"die": "s81", "item": "a", "attempt": 3, "status": "FAIL", "unit": "kw-s81-a-3-1", "dir": str(jd)},
                 "s81|b|b2": {"die": "s81", "item": "b", "attempt": 1, "status": "RUNNING", "unit": "kw-s81-b-1-1", "dir": "/nonexistent"}}
        self.reg({"kw-s81-a-3-1": []})
        self.assertIn("kw-s81-a-3-1", FD.refusal(items, "s81", "a"))          # whatever the row's status says
        self.assertEqual(FD.refusal(items, "s81", "b"), "")
        self.assertEqual(FD.refusal(items, "other", "a"), "")
        self.reg({"kwp-0123abcd": []})                                       # the driver ended, its detached PLACE service has not
        self.assertIn("kwp-0123abcd", FD.refusal(items, "s81", "a"))
        self.reg({})
        self.assertEqual(FD.refusal(items, "s81", "a"), "")


class Sync(Base):
    def test_parse_listing_transient_only_with_paths(self):
        live, t = FD.parse_listing(LISTING)
        self.assertEqual(t, 1796616000)
        self.assertEqual(sorted(live), ["kw-s81-a-3-1", "kwp-0123abcd", "runitem-x-9"])       # the unit-file service is not a driver
        self.assertEqual(live["kw-s81-a-3-1"], ["autopilot/kit_wave/s81_a_b1"])
        self.assertEqual(live["kwp-0123abcd"], ["autopilot/kit_wave/s81_a_b1"])
        self.assertEqual(live["runitem-x-9"], ["autopilot/private_specs/x"])

    def test_parse_listing_incomplete_is_none(self):
        self.assertIsNone(FD.parse_listing(LISTING.replace("#FD-UNITS 0", "#FD-UNITS 1")))
        self.assertIsNone(FD.parse_listing(LISTING.replace("#FD-FILES 0", "")))
        self.assertIsNone(FD.parse_listing(LISTING.rsplit("#FD-END", 1)[0]))
        self.assertIsNone(FD.parse_listing(""))

    def test_pull_ok(self):
        self.assertTrue(FD.pull_ok(0, ""))
        self.assertTrue(FD.pull_ok(24, "file has vanished"))
        self.assertTrue(FD.pull_ok(23, 'rsync: [sender] link_stat "/home/u/coord/autopilot/x" failed: No such file or directory (2)\n'
                                       "rsync error: some files/attrs were not transferred (see previous errors) (code 23) at main.c(1865)\n"))
        self.assertFalse(FD.pull_ok(23, "rsync: [receiver] write failed: No space left on device (28)\n"))
        self.assertFalse(FD.pull_ok(255, ""))
        self.assertFalse(FD.pull_ok(30, "timeout"))

    def run_sync(self, listing, rsync_rc=0, rsync_err="", list_rc=0, coord=None):
        calls = []

        def run(cmd, **kw):
            calls.append(cmd)
            if cmd[0] == "ssh":
                return R(list_rc, listing)
            lst = [a for a in cmd if a.startswith("--files-from=")][0].split("=", 1)[1]
            calls.append(("FILES", Path(lst).read_text().split()))
            return R(rsync_rc, "", rsync_err)
        ok, text = FD.sync_host("oldhub", str(coord or self.d / "coord"), run=run)
        FD._CACHE.clear()
        return ok, text, calls

    def test_first_pass_publishes_alive_and_pulls_their_paths(self):
        ok, text, calls = self.run_sync(LISTING)
        self.assertTrue(ok, text)
        self.assertEqual(sorted(FD.registry("oldhub")["alive"]), ["kw-s81-a-3-1", "kwp-0123abcd", "runitem-x-9"])
        files = [c[1] for c in calls if c[0] == "FILES"][0]
        self.assertEqual(files, ["autopilot/kit_wave/s81_a_b1", "autopilot/private_specs/x"])
        rs = [c for c in calls if c[0] == "rsync"][0]
        self.assertIn("--update", rs)
        self.assertFalse(any(a.startswith("--delete") for a in rs))            # the pull never deletes on the new hub
        self.assertEqual(rs[-2], "oldhub:coord/")

    def test_unit_leaves_alive_only_after_a_good_pull(self):
        self.run_sync(LISTING)
        gone = LISTING.replace("U kw-s81-a-3-1.service\n", "")
        ok, text, calls = self.run_sync(gone, rsync_rc=12, rsync_err="connection unexpectedly closed")
        self.assertFalse(ok)
        self.assertIn("kw-s81-a-3-1", FD.registry("oldhub")["alive"])           # pull failed: still alive
        self.assertEqual(FD.unit_host("kw-s81-a-3-1"), "oldhub")
        ok, text, calls = self.run_sync(gone)
        self.assertTrue(ok)
        self.assertIn("autopilot/kit_wave/s81_a_b1", [c[1] for c in calls if c[0] == "FILES"][0])   # the final pull of the ended unit's dir
        self.assertNotIn("kw-s81-a-3-1", FD.registry("oldhub")["alive"])
        self.assertIsNone(FD.unit_host("kw-s81-a-3-1"))
        self.assertIn("kw-s81-a-3-1", (self.d / "reg" / "oldhub.ended.log").read_text())

    def test_failed_listing_changes_nothing(self):
        self.run_sync(LISTING)
        before = (self.d / "reg" / "oldhub.json").read_text()
        for listing, rc in (("", 255), (LISTING.replace("#FD-UNITS 0", "#FD-UNITS 1"), 0), ("garbage", 0)):
            ok, text, _ = self.run_sync(listing, list_rc=rc)
            self.assertFalse(ok)
            self.assertEqual((self.d / "reg" / "oldhub.json").read_text(), before)

    def test_listing_timeout_changes_nothing(self):
        def run(cmd, **kw):
            raise subprocess.TimeoutExpired(cmd, 1)
        ok, text = FD.sync_host("oldhub", str(self.d / "coord"), run=run)
        self.assertFalse(ok)
        self.assertIsNone(FD.registry("oldhub"))

    def test_state_row_dir_is_pulled_for_a_unit_without_a_path(self):
        coord = self.d / "coord"
        (coord / "autopilot/kit_wave/s81_c_b3").mkdir(parents=True)
        (coord / "autopilot/kit_wave_state.json").write_text(json.dumps({"items": {
            "s81|c|b3": {"die": "s81", "item": "c", "unit": "kw-s81-c-1-1", "dir": str(coord / "autopilot/kit_wave/s81_c_b3")}}}))
        listing = LISTING.replace("U runitem-x-9.service\n", "U runitem-x-9.service\nU kw-s81-c-1-1.service\n")
        ok, text, calls = self.run_sync(listing, coord=coord)
        self.assertTrue(ok)
        self.assertIn("autopilot/kit_wave/s81_c_b3", [c[1] for c in calls if c[0] == "FILES"][0])
        self.assertEqual(FD.registry("oldhub")["alive"]["kw-s81-c-1-1"], ["autopilot/kit_wave/s81_c_b3"])


class Tick(Base):
    """autopilot.py: the choke points every wave pass goes through"""

    def setUp(self):
        super().setUp()
        self.calls, self.logs = [], []
        AP.UNIT_CACHE.update(t=0.0, set=None)

        def fake_run(cmd, **kw):
            self.calls.append(list(cmd))
            if cmd[:3] == ["systemctl", "--user", "list-units"]:
                return R(0, "kw-local-1-1.service loaded active running x\n")
            if cmd[:3] == ["systemctl", "--user", "is-active"]:
                return R(3, "inactive\n")
            return R(0, "ok\n")
        self.p = [mock.patch.object(AP.subprocess, "run", fake_run), mock.patch.object(AP, "log", self.logs.append),
                  mock.patch.object(AP.HH, "guard_argv", lambda c: None), mock.patch.object(AP.HH, "clamp", lambda c: c),
                  mock.patch.object(AP.HH, "note_argv", lambda *a: None)]
        for p in self.p:
            p.start()

    def tearDown(self):
        for p in self.p:
            p.stop()
        AP.UNIT_CACHE.update(t=0.0, set=None)
        super().tearDown()

    def test_foreign_unit_is_active_local_ended_unit_is_not(self):
        self.reg({"kw-s81-a-3-1": []})
        self.assertTrue(AP.unit_active("kw-s81-a-3-1"))
        self.assertTrue(AP.unit_active("kw-local-1-1"))
        self.assertFalse(AP.unit_active("kw-local-ended-2-2"))
        self.assertIn("kw-s81-a-3-1.service", AP.active_unit_set())

    def test_unreadable_registry_nothing_is_ended(self):
        self.assertTrue(AP.unit_active("kw-local-ended-2-2"))

    def test_off_is_the_old_behaviour(self):
        with mock.patch.dict(os.environ, {"AP_FOREIGN_DRIVER_HOSTS": ""}):
            self.assertFalse(AP.unit_active("kw-s81-a-3-1"))
            self.assertEqual(AP.active_unit_set(), {"kw-local-1-1.service", "kw-local-1-1"})
            self.assertEqual(AP.sh(["systemctl", "--user", "stop", "kw-s81-a-3-1"])[0], 0)
            self.assertIn(["systemctl", "--user", "stop", "kw-s81-a-3-1"], self.calls)

    def test_stop_of_a_foreign_unit_is_not_done(self):
        self.reg({"kw-s81-a-3-1": []})
        rc, out, err = AP.sh(["systemctl", "--user", "stop", "kw-s81-a-3-1"], timeout=180)
        self.assertEqual(rc, 1)
        self.assertFalse([c for c in self.calls if c[0] == "ssh" or c[:3] == ["systemctl", "--user", "stop"]])
        self.assertTrue(any("FOREIGN-STOP-SKIPPED" in ln for ln in self.logs))
        rc, _, _ = AP.sh(["systemctl", "--user", "stop", "kw-local-1-1"])       # a local unit stops as before
        self.assertEqual(rc, 0)
        self.assertIn(["systemctl", "--user", "stop", "kw-local-1-1"], self.calls)

    def test_stop_routed_only_with_the_switch(self):
        self.reg({"kw-s81-a-3-1": []})
        with mock.patch.dict(os.environ, {"AP_FOREIGN_STOP": "1"}):
            rc, _, _ = AP.sh(["systemctl", "--user", "stop", "--no-block", "kw-s81-a-3-1"])
        self.assertEqual(rc, 0)
        ssh = [c for c in self.calls if c[0] == "ssh"]
        self.assertEqual(len(ssh), 1)
        self.assertEqual(ssh[0][-2:], ["oldhub", "systemctl --user stop --no-block kw-s81-a-3-1"])

    def test_show_is_asked_on_the_driver_host(self):
        self.reg({"runitem-x-9": []})
        AP.sh(["systemctl", "--user", "show", "--property=Id,ActiveState,ExecStart", "kw-local-1-1.service", "runitem-x-9.service"], timeout=10)
        self.assertIn(["systemctl", "--user", "show", "--property=Id,ActiveState,ExecStart", "kw-local-1-1.service"], self.calls)
        self.assertEqual([c for c in self.calls if c[0] == "ssh"][0][-2:], ["oldhub", "systemctl --user show --property=Id,ActiveState,ExecStart runitem-x-9.service"])

    def test_launch_unit_refuses_a_foreign_name_and_an_unreadable_registry(self):
        self.reg({"ap-job-a1": []})
        with mock.patch.object(AP, "DRY", False):
            self.assertFalse(AP.launch_unit("ap-job-a1", self.d / "x.log", ["true"]))
            self.assertFalse([c for c in self.calls if c[0] == "systemd-run"])
            self.assertTrue(AP.launch_unit("ap-job-a2", self.d / "y.log", ["true"]))
            self.assertTrue([c for c in self.calls if c[0] == "systemd-run"])
            (self.d / "reg" / "oldhub.json").unlink()
            FD._CACHE.clear()
            self.calls.clear()
            self.assertFalse(AP.launch_unit("ap-job-a3", self.d / "z.log", ["true"]))
            self.assertFalse([c for c in self.calls if c[0] == "systemd-run"])


class Wave(Base):
    """kit_wave.py: collect leaves the row, launch refuses the item"""

    class FakeAP:
        DRY = False
        HUB_NAME = "newhub"

        def __init__(self):
            self.logs = []

        def unit_active(self, u):
            return AP.unit_active(u)

        def log(self, m):
            self.logs.append(m)

    def test_unit_probe_reads_a_foreign_unit_as_active_without_a_local_call(self):
        self.reg({"kwp-0123abcd": []})
        with mock.patch.object(KW.subprocess, "run", side_effect=AssertionError("no local probe for a foreign unit")):
            self.assertEqual(KW.unit_probe("kwp-0123abcd", timeouts=(1,)), "active")

    def test_collect_leaves_a_row_whose_driver_runs_on_the_old_hub(self):
        jd = self.d / "item"
        jd.mkdir()
        (jd / "unit.log").write_text("KW_STAGE place 1\n")
        st = {"items": {"s81|a|b1": {"die": "s81", "item": "a", "attempt": 3, "status": "RUNNING", "unit": "kw-s81-a-3-1", "dir": str(jd)}}}
        self.reg({"kw-s81-a-3-1": []})
        with mock.patch.object(AP, "active_unit_set", lambda now=None: {"kw-local-1-1"} | FD.alive_units()):
            KW._collect_body(self.FakeAP(), {"dies": {}}, st, {})
        self.assertEqual(st["items"]["s81|a|b1"]["status"], "RUNNING")
        self.assertEqual(st["items"]["s81|a|b1"]["stage"], "place")

    def test_launch_gate(self):
        st = {"items": {"s81|a|b1": {"die": "s81", "item": "a", "attempt": 3, "status": "FAIL", "unit": "kw-s81-a-3-1", "dir": "/nonexistent"}}}
        ap = self.FakeAP()
        self.reg({"kw-s81-a-3-1": []})
        self.assertIn("still running on oldhub", KW.foreign_launch_refused(ap, st, "s81", {"item": "a"}))
        self.assertTrue(any("FOREIGN-LIVE" in ln for ln in ap.logs))
        self.assertEqual(KW.foreign_launch_refused(ap, st, "s81", {"item": "b"}), "")
        self.reg({})
        self.assertEqual(KW.foreign_launch_refused(ap, st, "s81", {"item": "a"}), "")

    def test_launch_asks_the_gate_before_anything_else(self):
        src = inspect.getsource(KW.launch)
        self.assertIn("foreign_launch_refused(AP, st, die, r)", src)
        self.assertLess(src.index("foreign_launch_refused(AP, st, die, r)"), src.index("hub_launch_held("))
        self.assertIn('"drv_host": FD.self_name()', src)



class HubDefault(unittest.TestCase):
    """COORD-MOVE 12-06: no wave function takes the literal intel2 for "the hub" any more"""

    def test_defaults_follow_the_hub_name(self):
        for fn in (KW.place_prefer_live, KW.capacity, KW.prov_sources, KW.headroom_host, KW.disk_cap_refusal):
            self.assertEqual(inspect.signature(fn).parameters["hub"].default, KW.HUB_DEFAULT, fn.__name__)
        self.assertEqual(KW.PRIVATE_HUB, KW.HUB_DEFAULT)
        src = Path(KW.__file__).read_text()
        self.assertNotIn('hub="intel2"', src)

    def test_a_hub_elsewhere_keeps_intel2_as_a_plain_host_in_the_heavy_stage_list(self):
        self.assertEqual(KW.target_hosts(["epyc8", "intel2", "epyc7"], "rtx", allow_hub=True), ["epyc8", "intel2", "epyc7"])
        self.assertEqual(KW.target_hosts(["epyc8", "intel2"], "intel2", allow_hub=True), ["epyc8", "localhost"])      # the old hub: as before


if __name__ == "__main__":
    unittest.main()
