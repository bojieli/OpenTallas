"""Wiring of land_r8_extra in gen.py latency and check.py r8 (PR-REVIEW 12-23): no opt-in, flags reach the overlay before the fold."""
import ast
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
GEN = (HERE / "gen.py").read_text()
CHK = (HERE / "check.py").read_text()


def test_gen_latency_with_groups_without_asbuilt_stops_by_name():
    r = subprocess.run([sys.executable, str(HERE / "gen.py"), "latency", "/nonexistent/plan.json", "--groups", "/nonexistent/bg.json"],
                       capture_output=True, text=True)
    assert r.returncode != 0 and "ASBUILT_REQUIRED" in (r.stdout + r.stderr)


def test_gen_overlay_runs_before_the_fold_and_flags_exist():
    assert GEN.index("r8.overlay_extra(") < GEN.index("r8.lane_fold(")
    assert GEN.index("r8.require_extra_applied(") < GEN.index("r8.write_pads(")
    for flag in ('"--land-r8-extra"', '"--asbuilt"'):
        assert flag in GEN


def test_check_plumbs_landing_extra_and_asbuilt_through_run():
    ast.parse(CHK)
    assert "check_r8(P, R, plan_dir, groups, landing, strap_pads=r8_strap_pads, landing_extra=landing_extra, asbuilt=asbuilt)" in CHK
    assert "landing_extra=a.landing_extra, asbuilt=a.asbuilt" in CHK
    assert CHK.index("ASBUILT_REQUIRED") < CHK.index("r8.load_landing(landing)")
    assert "LAND_R8_EXTRA_WITHOUT_LANDING" in CHK


def test_check_r8_errors_when_asbuilt_missing_is_an_if_not_asbuilt_branch():
    tree = ast.parse(CHK)
    fn = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "check_r8")
    hits = []
    for n in ast.walk(fn):
        if isinstance(n, ast.If) and isinstance(n.test, ast.UnaryOp) and isinstance(n.test.op, ast.Not) \
                and getattr(n.test.operand, "id", None) == "asbuilt":
            if any("ASBUILT_REQUIRED" in ast.dump(x) and "err" in ast.dump(x) for x in n.body):
                hits.append(n)
    assert hits, "check_r8 must R.err ASBUILT_REQUIRED under `if not asbuilt:`"
