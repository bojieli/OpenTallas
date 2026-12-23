"""Wiring of land_r8_extra in gen.py latency and check.py r8 (PR-REVIEW 12-23): no opt-in, flags reach the overlay before the fold."""
import ast
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
GEN = (HERE / "gen.py").read_text()
CHK = (HERE / "check.py").read_text()


sys.path.insert(0, str(HERE))
import json  # noqa: E402
import pytest  # noqa: E402
import r8  # noqa: E402
import check  # noqa: E402


class _R:
    def __init__(self):
        self.errs = []

    def err(self, k, m):
        self.errs.append((k, m))

    def warn(self, *a):
        pass


def _run_check_r8(tmp_path, plan_ab, asbuilt, extra=()):
    bg = tmp_path / "bg.json"
    bg.write_text(json.dumps({"buses": [], "lanes": []}))
    P = type("P", (), {"raw": {"asbuilt": plan_ab} if plan_ab is not None else {}, "name": "t"})()
    R = _R()
    try:
        check.check_r8(P, R, None, str(bg), None, landing_extra=list(extra), asbuilt=asbuilt)
    except Exception:  # noqa: BLE001  later steps need a real plan; only the first errors matter here
        pass
    return R.errs


def test_check_r8_plan_without_extra_needs_no_flag(tmp_path):
    assert not [e for e in _run_check_r8(tmp_path, {}, None) if "LAND_R8" in e[1]]
    assert not [e for e in _run_check_r8(tmp_path, None, None) if "LAND_R8" in e[1]]


def test_check_r8_plan_asbuilt_extra_unapplied_errors_and_applied_passes(tmp_path):
    ab = {"land_r8_extra": ["x/zz_extra.json"]}
    assert any("LAND_R8_EXTRA_NOT_APPLIED" in e[1] for e in _run_check_r8(tmp_path, ab, None))
    assert not any("LAND_R8_EXTRA_NOT_APPLIED" in e[1] for e in _run_check_r8(tmp_path, ab, None, ["/y/zz_extra.json"]))


def test_check_r8_explicit_none_and_explicit_file(tmp_path):
    ab = {"land_r8_extra": ["x/zz_extra.json"]}
    assert not any("LAND_R8_EXTRA_NOT_APPLIED" in e[1] for e in _run_check_r8(tmp_path, ab, False))
    assert not any("LAND_R8_EXTRA_NOT_APPLIED" in e[1] for e in _run_check_r8(tmp_path, ab, "NONE"))
    f = tmp_path / "ab.json"
    f.write_text(json.dumps(ab))
    assert any("LAND_R8_EXTRA_NOT_APPLIED" in e[1] for e in _run_check_r8(tmp_path, {}, str(f)))


def test_require_extra_applied_sources():
    with pytest.raises(ValueError):
        r8.require_extra_applied(None, [], "t", plan_raw={"asbuilt": {"land_r8_extra": ["a/b.json"]}})
    r8.require_extra_applied(None, ["/q/b.json"], "t", plan_raw={"asbuilt": {"land_r8_extra": ["a/b.json"]}})
    r8.require_extra_applied(None, [], "t", plan_raw={"asbuilt": {}})
    r8.require_extra_applied("NONE", [], "t", plan_raw={"asbuilt": {"land_r8_extra": ["a/b.json"]}})
    r8.require_extra_applied(False, [], "t", plan_raw={"asbuilt": {"land_r8_extra": ["a/b.json"]}})


def test_gen_latency_reads_plan_asbuilt_and_stops_by_name(tmp_path):
    plan = tmp_path / "p.json"
    plan.write_text(json.dumps({"asbuilt": {"land_r8_extra": ["a/b.json"]}}))
    (tmp_path / "bg.json").write_text("{}")
    r = subprocess.run([sys.executable, str(HERE / "gen.py"), "latency", str(plan), "--groups", str(tmp_path / "bg.json")],
                       capture_output=True, text=True)
    assert r.returncode != 0 and "LAND_R8_EXTRA_NOT_APPLIED" in (r.stdout + r.stderr)


def test_gen_overlay_runs_before_the_fold_and_flags_exist():
    assert GEN.index("r8.overlay_extra(") < GEN.index("r8.lane_fold(")
    assert GEN.index("r8.require_extra_applied(") < GEN.index("r8.write_pads(")
    for flag in ('"--land-r8-extra"', '"--asbuilt"'):
        assert flag in GEN


def test_check_plumbs_landing_extra_and_asbuilt_through_run():
    ast.parse(CHK)
    assert "check_r8(P, R, plan_dir, groups, landing, strap_pads=r8_strap_pads, landing_extra=landing_extra, asbuilt=asbuilt)" in CHK
    assert "landing_extra=a.landing_extra, asbuilt=a.asbuilt" in CHK
    assert "LAND_R8_EXTRA_WITHOUT_LANDING" in CHK
