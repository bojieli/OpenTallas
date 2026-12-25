"""TOOLFIX (COORD 12-24): spec `place_regions_file` (gen env OT_PLACE_REGIONS_FILE, merged by gen_phys, sha256 in the kit record) and spec `stop_after_synth`
(every kit stage, then run_kit.sh K synth, no floorplan / place).   python3 -m pytest -q tools/autopilot/test_kit_wave_hints_and_synth_stop.py"""
import hashlib
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import env_provenance as EP  # noqa: E402
import kit_wave as KW  # noqa: E402
import test_kit_wave_stop_before_place as SB  # noqa: E402

SYNTH = re.compile(r"run_kit\.sh \S+ synth 48 8")


class Fake2(SB.Fake):
    """SB.Fake plus: the type gen prints the generator's PLACE-REGIONS-FILE line (when `report`), the synth command can fail"""

    def __init__(self, kit, report=None, synth_rc=0):
        super().__init__(kit)
        self.report, self.synth_rc = report, synth_rc

    def __call__(self, argv, **kw):
        s = " ".join(argv)
        if "tools/die_plan/gen.py phys" in s and "type-overlay" not in s and "--help" not in s:
            self.calls.append(s)
            return SimpleNamespace(returncode=0, stdout=(f"PLACE-REGIONS-FILE {self.report[0]} {self.report[1]}\n" if self.report else ""), stderr="")
        if SYNTH.search(s):
            self.calls.append(s)
            return SimpleNamespace(returncode=self.synth_rc, stdout="synth failed\n" if self.synth_rc else "", stderr="")
        return super().__call__(argv, **kw)


def go2(d, report=None, synth_rc=0, **extra):
    kit = d / "w" / "gen" / "T"
    fake = Fake2(kit, report, synth_rc)
    with patch.object(KW, "repick_stage_hosts", lambda sp, cfg_path=None, **_kw: sp), \
            patch.object(KW, "PLACE_POLL_S", 0), patch.object(KW.subprocess, "run", fake):
        rc = KW.run_item(SB.make_spec(d, **extra))
    res = json.loads((d / "result.json").read_text()) if (d / "result.json").exists() else {}
    return rc, res, fake, kit


def test_stop_after_synth_runs_the_synth_goal_and_nothing_after(tmp_path):
    rc, res, fake, kit = go2(tmp_path, stop_after_synth=True)
    assert rc == 0, res
    assert res["stage"] == "synth_done" and res["verdict"] == "DRY-PASS" and res["stop_after_synth"] is True
    assert (kit / "kit_env_provenance.json").is_file()                              # every kit stage ran first (provenance, as stop_before_place)
    assert any(SYNTH.search(c) for c in fake.calls) and not any(SB.PLACE.search(c) for c in fake.calls)
    assert not any("KW_ASYNC_OK" in c for c in fake.calls)


def test_stop_after_synth_failure_is_a_fail_at_synth(tmp_path):
    rc, res, fake, kit = go2(tmp_path, synth_rc=1, stop_after_synth=True)
    assert rc != 0 and res.get("stage") == "synth" and res.get("verdict") != "DRY-PASS"


def test_stop_after_synth_does_not_claim_the_dedup_identity(tmp_path):
    claims = []
    with patch.object(KW, "ident_claim", lambda *a, **k: claims.append(a) or ("owner", "T")):
        rc, res, fake, kit = go2(tmp_path, stop_after_synth=True, dedup_group="g1")
    assert rc == 0 and claims == []


def test_stop_before_place_still_wins_and_runs_no_synth(tmp_path):
    rc, res, fake, kit = go2(tmp_path, stop_before_place=True, stop_after_synth=True)
    assert rc == 0 and res["stage"] == "kit_ready" and not any(SYNTH.search(c) for c in fake.calls)


def test_normal_run_has_no_synth_step(tmp_path):
    rc, res, fake, kit = go2(tmp_path)
    assert "stop_after_synth" not in res and not any(SYNTH.search(c) for c in fake.calls) and any(SB.PLACE.search(c) for c in fake.calls)


def test_place_regions_file_reaches_the_generator_as_env_and_is_reported(tmp_path):
    f = "/h/hints.json"
    rc, res, fake, kit = go2(tmp_path, report=("abcdef012345", f), place_regions_file=f, stop_before_place=True)
    assert rc == 0, res
    gen = [c for c in fake.calls if "tools/die_plan/gen.py phys" in c and "--types" in c]
    assert gen and "export OT_PLACE_REGIONS_FILE=/h/hints.json;" in gen[0]
    assert res["place_regions_file"] == {"sha12": "abcdef012345", "path": f}


def test_no_key_no_env_no_record(tmp_path):
    rc, res, fake, kit = go2(tmp_path, stop_before_place=True)
    gen = [c for c in fake.calls if "tools/die_plan/gen.py phys" in c and "--types" in c]
    assert gen and "OT_PLACE_REGIONS_FILE" not in gen[0] and "place_regions_file" not in res


def test_generator_that_did_not_use_the_file_fails_the_gen(tmp_path):
    rc, res, fake, kit = go2(tmp_path, place_regions_file="/h/hints.json", stop_before_place=True)
    assert rc != 0 and res["stage"] == "gen" and "did not report using it" in json.dumps(res)


def test_relative_path_is_refused_before_the_gen(tmp_path):
    rc, res, fake, kit = go2(tmp_path, place_regions_file="hints.json", stop_before_place=True)
    assert rc != 0 and res["stage"] == "place_regions_file" and not any("gen.py phys" in c and "--types" in c for c in fake.calls)


def test_env_provenance_record_carries_the_hints_file_sha(tmp_path):
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "config.mk").write_text("export OT_X = 1\n")
    rec = {"path": "/h/hints.json", "sha256": hashlib.sha256(b"x").hexdigest(), "regions": ["a"]}
    (kit / "place_regions_file.json").write_text(json.dumps(rec))
    assert EP.write(str(kit), {"source": "wave", "env": {}, "wave_env": {}, "die": "d", "item": "T"}) == 0
    assert json.loads((kit / "kit_env_provenance.json").read_text())["place_regions_file"] == rec
    (kit / "place_regions_file.json").unlink()
    EP.write(str(kit), {"source": "wave", "env": {}, "wave_env": {}, "die": "d", "item": "T"})
    assert "place_regions_file" not in json.loads((kit / "kit_env_provenance.json").read_text())


def test_form_fingerprint_follows_the_hints_file_bytes(tmp_path):
    f = tmp_path / "h.json"
    f.write_text("a")
    spec = {"plan": "", "item": "T", "src": "/s", "place_regions_file": str(f)}
    with patch.object(KW, "type_block_sha", lambda *a, **k: "tb"):
        a = KW.form_fp(spec, None)
        f.write_text("b")
        b = KW.form_fp(spec, None)
        c = KW.form_fp({k: v for k, v in spec.items() if k != "place_regions_file"}, None)
    assert a and b and c and len({a, b, c}) == 3


def test_stop_after_synth_fails_when_the_record_cannot_be_written(tmp_path):
    with patch.object(KW, "write_env_provenance", lambda *a, **k: "boom"):
        rc, res, fake, kit = go2(tmp_path, stop_after_synth=True)
    assert rc != 0 and res.get("stage") == "env_provenance" and not any(SYNTH.search(c) for c in fake.calls)


def test_core_kit_refuses_the_hints_file(tmp_path):
    rc, res, fake, kit = go2(tmp_path, kind="core", core_kit="ot_x", place_regions_file="/h/hints.json")
    assert rc != 0 and res.get("stage") == "place_regions_file" and "core generator" in json.dumps(res)
