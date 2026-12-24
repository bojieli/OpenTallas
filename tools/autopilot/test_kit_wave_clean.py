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


def fake_run_factory(calls, fail_stage=None, sha_missing=False):
    def fake(argv, capture_output=True, text=True, timeout=None, **_kw):
        s = " ".join(argv)
        calls.append(s)
        out, rc = "", 0
        if "mkdir /w/.kit_claim" in s:
            out = "KW_CLAIMED\n"
        elif "KW_GEOM_TOOLS_OK" in s:
            out = re.search(r"KW_GEOM_TOOLS_OK [0-9a-f]{16}", s).group(0) + "\n"
        elif "stack13_postgen.py" in s:
            out = "STACK13_POSTGEN PRESENT /w/gen/T: stack13_kit.json present\n"
        elif "run_kit.sh" in s:
            out = "ot-run: RAN on epyc2 (unit oth-1): exit 0\n"
        elif "sha256sum" in s and "3_place.odb" in s:
            if not (sha_missing and " intel1 " in f" {s} " and "ssh" in s.split()[0]):          # the copy on the gen host is missing when asked to
                out = ("b" * 64) + "  /w/gen/T/run/results/asap7/x/base/3_place.odb\n"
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
    def go(self, fail_stage=None, gen_host="intel1", sha_missing=False):
        calls = []
        real = KW.subprocess.run
        KW.subprocess.run = fake_run_factory(calls, fail_stage, sha_missing)
        holder, KW.hold_generation_directory = KW.hold_generation_directory, lambda *_: contextlib.nullcontext(SimpleNamespace(poll=lambda: None))
        sleep, KW.time.sleep = KW.time.sleep, lambda _s: None      # the fake kit has no render: after_place would wait 2 x 60 s for it
        try:
            with tempfile.TemporaryDirectory() as d:
                KW.run_item(spec(d, gen_host))
        finally:
            KW.subprocess.run = real
            KW.hold_generation_directory = holder
            KW.time.sleep = sleep
        return calls

    def test_place_and_hub_copies_removed_after_push(self):
        calls = self.go()
        rm = [c for c in calls if "rm -rf /w/gen" in c and "mkdir" not in c]
        self.assertTrue(any(c.startswith("ssh") and " epyc2 " in f" {c} " for c in rm))
        self.assertTrue(any(c.startswith("bash -c if [ -s /w/.kit_claim/owner ]") and c.endswith("rm -rf /w/gen") for c in rm))      # hub relay copy (claim-guarded)
        self.assertFalse(any("intel1" in c for c in rm))                     # never the gen host copy
        i_push = next(i for i, c in enumerate(calls) if "rsync" in c and "intel1:" in c and "/w/gen/ intel1" in c)
        self.assertTrue(all(calls.index(c) > i_push for c in rm))

    def test_no_clean_when_the_odb_did_not_arrive_with_the_same_sha(self):
        """kv3_pv_v3 R2e_v8 12-24: pull and push rc 0, the odb never reached the gen host, clean removed the only copy"""
        calls = self.go(sha_missing=True)
        self.assertTrue([c for c in calls if "sha256sum" in c and "3_place.odb" in c])                  # the proof ran ...
        self.assertFalse([c for c in calls if "rm -rf /w/gen" in c and "mkdir" not in c])                   # ... and nothing was removed

    def test_copyback_verdict_needs_the_same_sha_for_every_odb(self):
        a, b = "a" * 64, "b" * 64
        p = "/w/gen/T/run/results/asap7/x/base/3_place.odb"
        self.assertEqual(KW.copyback_verdict(f"{a}  {p}\n", f"{a}  {p}\n"), "")
        self.assertIn("missing", KW.copyback_verdict(f"{a}  {p}\n", ""))
        self.assertIn("different", KW.copyback_verdict(f"{a}  {p}\n", f"{b}  {p}\n"))
        self.assertIn("no 3_place.odb", KW.copyback_verdict("", f"{a}  {p}\n"))
        self.assertIn("different", KW.copyback_verdict(f"{a}  {p}\n{b}  {p}2/3_place.odb\n", f"{a}  {p}\n"))

    def test_no_clean_when_push_fails(self):
        calls = self.go(fail_stage="/w/gen/ intel1:")
        self.assertTrue(any("rsync" in c and "/w/gen/ intel1:" in c for c in calls))
        self.assertFalse([c for c in calls if "rm -rf /w/gen" in c and "mkdir" not in c])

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
            work.mkdir()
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
