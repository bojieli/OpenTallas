"""TOOLFIX-A2 12-21 (F2): routed_tier_check.py is a MANDATORY member of the sign-off bundle, so a refreshed / resumed kit that has the new signoff.py but
not the predicate is healed (kit_resume.toolcheck, kit_flow_refresh.add_missing_bundle_files read the kit's own SIGNOFF_BUNDLE) and still judges a bound
die obligation; without it the stage-1 record is NOT-ROUTED with the loud reason."""
import json
import shutil
import sys
from pathlib import Path

import signoff

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "autopilot"))
import kit_flow_refresh as KFR  # noqa: E402
import kit_resume as KR  # noqa: E402

SHA = "ab" * 32


def _refreshed_kit(tmp_path):
    """a kit that has main's signoff.py (it declares the bundle) but not routed_tier_check.py; an rt tree holding the current tools"""
    kit = tmp_path / "kit"
    kit.mkdir()
    shutil.copy(HERE / "signoff.py", kit / "signoff.py")
    rtr = tmp_path / "rt" / "current"
    (rtr / "tools" / "die_plan").mkdir(parents=True)
    for name in signoff.SIGNOFF_BUNDLE:
        shutil.copy(signoff.signoff_bundle_sources()[name], rtr / "tools" / "die_plan" / name)
    for name in signoff.SIGNOFF_BUNDLE:
        if name != "signoff.py":
            (kit / name).write_bytes(b"") if name != "routed_tier_check.py" else None      # every other member is already in the kit
    return kit, rtr


def test_predicate_is_a_mandatory_bundle_member():
    assert "routed_tier_check.py" in signoff.SIGNOFF_BUNDLE and "routed_tier_check.py" not in signoff.OPTIONAL_SIGNOFF_BUNDLE
    assert "routed_tier_check.py" in KR.signoff_bundle_names((HERE / "signoff.py").read_text())
    assert "routed_tier_check.py" in KFR.signoff_bundle_names((HERE / "signoff.py").read_bytes())


def test_resume_toolcheck_heals_a_refreshed_kit(tmp_path):
    kit, rtr = _refreshed_kit(tmp_path)
    out = KR.toolcheck(str(kit), rt_root=str(tmp_path / "rt"))
    assert any(n == "routed_tier_check.py" for n, _src in out["healed"]), out
    assert (kit / "routed_tier_check.py").is_file()


def test_flow_refresh_adds_the_predicate_to_a_refreshed_kit(tmp_path):
    kit, rtr = _refreshed_kit(tmp_path)
    rec = {"replaced": []}
    added = KFR.add_missing_bundle_files(str(kit), str(rtr), rec)
    assert "routed_tier_check.py" in added and (kit / "routed_tier_check.py").is_file()


def test_healed_kit_judges_the_bound_die_obligation(tmp_path):
    """end to end on the copy: heal, then the kit's own signoff.py gives (True, '') on a bound verdict"""
    import subprocess
    kit, rtr = _refreshed_kit(tmp_path)
    KFR.add_missing_bundle_files(str(kit), str(rtr), {"replaced": []})
    ev = dict(file="/kit/o.json", sha256="d" * 64,
              content=dict(schema="opentallas.pg_die_obligation.v1", die_plan_sha256="e" * 64, record_odb_sha256=SHA))
    pgc = dict(verdict="PASS-WITH-DIE-OBLIGATION", macros_without_supply_pin=0, open_macro_supply_iterms=0, odb_sha256=SHA, die_obligation_evidence=ev)
    ss = dict(verdict="PASS", shorts=0, odb_sha256=SHA)
    code = ("import sys, json, importlib.util\nsys.path.insert(0, sys.argv[1])\n"
            "sp = importlib.util.spec_from_file_location('ks', sys.argv[1] + '/signoff.py'); m = importlib.util.module_from_spec(sp)\n"
            "try:\n    sp.loader.exec_module(m)\nexcept ImportError as e:\n    print(json.dumps(['IMPORT', str(e)])); raise SystemExit(0)\n"
            "print(json.dumps(m.stage1_pg_die_bound(json.loads(sys.argv[2]), json.loads(sys.argv[3]), %r, 0, '5_2_route.json')))\n" % SHA)
    # the scratch kit has only signoff.py + the predicate: the other bundle members are imported at module level, so run against a full bundle copy
    full = tmp_path / "full"
    full.mkdir()
    signoff.copy_signoff_bundle(full)
    (full / "routed_tier_check.py").unlink()
    KFR.add_missing_bundle_files(str(full), str(rtr), {"replaced": []})
    assert (full / "routed_tier_check.py").is_file()
    r = subprocess.run([sys.executable, "-I", "-c", code, str(full), json.dumps(pgc), json.dumps(ss)], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout.strip().splitlines()[-1]) == [True, ""]
    (full / "routed_tier_check.py").unlink()
    r = subprocess.run([sys.executable, "-I", "-c", code, str(full), json.dumps(pgc), json.dumps(ss)], cwd=tmp_path, capture_output=True, text=True)
    out = json.loads(r.stdout.strip().splitlines()[-1])
    assert out[0] is False and "bound-check unavailable" in out[1]


def test_a_running_kit_without_the_predicate_still_starts(tmp_path):
    import pytest
    full = tmp_path / "full"
    full.mkdir()
    signoff.copy_signoff_bundle(full)
    (full / "routed_tier_check.py").unlink()
    assert "routed_tier_check.py" not in signoff.signoff_bundle_sources(full, running=True)       # a run goes on; the die verdict then fails loudly
    with pytest.raises(ValueError):
        signoff.signoff_bundle_sources(full)                                                     # generating a kit without it does not
