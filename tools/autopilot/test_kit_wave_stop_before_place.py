"""STOP-BEFORE-PLACE 12-24 (TOOLFIX): spec `stop_before_place` = every kit stage (incl. env_provenance, flow_refresh, selfcontained) and no PLACE;
dry_gen keeps its publish-gate meaning (stops after preflight, no provenance); a normal run is unchanged."""
import json
import re
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

REAL_RUN = subprocess.run
PLACE = re.compile(r"run_kit\.sh \S+ place 48 8")                   # the PLACE command (place_mem_gb 48, place_threads 8 of make_spec)


class Fake:
    """every stage command answers rc 0 and nothing, except the env_provenance writer (the code under test) and the kit claim, which really run"""

    def __init__(self, kit):
        self.kit, self.calls = kit, []

    def __call__(self, argv, **kw):
        s = " ".join(argv)
        self.calls.append(s)
        if (("env_provenance.py" in s and " write " in s) or ".kit_claim" in s) and argv[0] == "bash":
            self.kit.mkdir(parents=True, exist_ok=True)
            p = REAL_RUN(argv, capture_output=True, text=True, timeout=60)
            return SimpleNamespace(returncode=p.returncode, stdout=p.stdout, stderr=p.stderr)
        out = ""
        if "KW_KIT_HASH" in s:
            out = "KW_KIT_HASH " + "a" * 64 + "\n"
        elif "stack13_postgen" in s:
            out = "STACK13_POSTGEN PRESENT /w/gen/T: stack13_kit.json present\n"
        elif "KW_GEOM_TOOLS_OK" in s:
            out = re.search(r"KW_GEOM_TOOLS_OK [0-9a-f]{16}", s).group(0) + "\n"
        elif "KW_ASYNC_OK" in s:
            out = "KW_ASYNC_NO\n"
        elif "geom_check.sh" in s:
            out = "AP_AUTO_GEOM AUTO-GEOM PASS T fill=ok(0.5)\n"
        return SimpleNamespace(returncode=0, stdout=out, stderr="")


def make_spec(d, **extra):
    sp = {"die": "s81", "item": "T", "event": "e", "plan": "/p/plan.json", "gen_host": "intel2", "src": "/src",
          "root": str(d / "w0"), "work": str(d / "w"), "kit_rtl": {}, "gen_args": [], "preflight_args": [], "hosts": ["intel2"],
          "hub": "intel2", "place_prefer": [], "place_mem_gb": 48, "place_threads": 8, "geom_mem_gb": 24,
          "gen_mem_gb": 16, "bind_mem_gb": 24, "ot_run": "ot-run", "tools_rt": "/rt/x"}
    sp.update(extra)
    p = d / "spec.json"
    p.write_text(json.dumps(sp))
    return p


def go(d, **extra):
    kit = d / "w" / "gen" / "T"
    fake = Fake(kit)
    with patch.object(KW, "repick_stage_hosts", lambda sp, cfg_path=None, **_kw: sp), \
            patch.object(KW, "PLACE_POLL_S", 0), patch.object(KW.subprocess, "run", fake):
        rc = KW.run_item(make_spec(d, **extra))
    res = json.loads((d / "result.json").read_text()) if (d / "result.json").exists() else {}
    return rc, res, fake, kit


def stages(fake):
    return fake.calls


def test_stop_before_place_writes_provenance_and_does_not_place(tmp_path):
    rc, res, fake, kit = go(tmp_path, stop_before_place=True)
    assert rc == 0, res
    assert (kit / "kit_env_provenance.json").is_file()
    assert res["verdict"] == "DRY-PASS" and res["stage"] == "kit_ready" and res["stop_before_place"] is True
    assert not any(PLACE.search(c) for c in fake.calls)
    assert any("kit_flow_refresh" in c for c in fake.calls) and any("SELFCONT" in c or "selfcont" in c for c in fake.calls)   # the stages dry_gen skips ran
    assert not any("KW_ASYNC_OK" in c for c in fake.calls)            # place_mode never ran


def test_normal_run_is_unchanged(tmp_path):
    rc, res, fake, kit = go(tmp_path)
    assert "stop_before_place" not in res and res.get("stage") != "kit_ready"
    assert any("KW_ASYNC_OK" in c for c in fake.calls)                # went on to place_mode
    assert any(PLACE.search(c) for c in fake.calls)                   # and to PLACE


def test_dry_gen_is_unchanged_and_has_no_provenance(tmp_path):
    rc, res, fake, kit = go(tmp_path, dry_gen=True)
    assert rc == 0 and res["verdict"] == "DRY-PASS" and res["stage"] == "preflight"
    assert not (kit / "kit_env_provenance.json").exists()


def test_stop_before_place_fails_when_the_record_cannot_be_written(tmp_path):
    with patch.object(KW, "write_env_provenance", lambda *a, **k: "boom"):
        rc, res, fake, kit = go(tmp_path, stop_before_place=True)
    assert rc != 0 and res.get("verdict") != "DRY-PASS"
    assert res.get("stage") == "env_provenance" and "ENV-PROVENANCE boom" in json.dumps(res)


def test_stop_before_place_does_not_claim_the_dedup_identity(tmp_path):
    claims = []

    def claim(*a, **k):
        claims.append(a)
        return "owner", "T"
    with patch.object(KW, "ident_claim", claim):
        rc, res, fake, kit = go(tmp_path, stop_before_place=True, dedup_group="g1")
    assert rc == 0 and res["stage"] == "kit_ready"
    assert claims == [] and not any("KW_KIT_HASH" in c for c in fake.calls)


def test_dedup_group_is_still_claimed_without_the_switch(tmp_path):      # control: the guard above is what keeps the claim away
    claims = []

    def claim(*a, **k):
        claims.append(a)
        return "owner", "T"
    with patch.object(KW, "ident_claim", claim):
        go(tmp_path, dedup_group="g1")
    assert len(claims) == 1


def test_stop_before_place_under_explicit_resume_stops_before_the_resume_step(tmp_path):
    calls = []

    def prep(sp, K, prun, run, remote, res):
        calls.append(K)
        return "cts"
    private = {"lane": "X"}
    with patch.object(KW, "resume_prepare", prep), patch.object(KW, "private_plan_visual_policy", lambda sp: ""), patch.object(KW, "private_spec_stale", lambda *a, **k: ""):
        rc, res, fake, kit = go(tmp_path, stop_before_place=True, private=private, resume_from={"latest_start": "cts"})
    assert rc == 0, res
    assert res["stage"] == "kit_ready" and (kit / "kit_env_provenance.json").is_file()
    assert calls == [] and not any(PLACE.search(c) for c in fake.calls)       # the explicit resume step (resume_prepare) never ran
