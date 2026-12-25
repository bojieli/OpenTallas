"""P10 12-18 (R84): the standing GRT residual ruling for stack13 M10 / M11 kits is a tool default, not a hand-written config.mk line.

  - TOTAL test stays hard (<= OT_GRT_RESID_MAX, at most OT_GRT_ABORT_FINAL_OVF-1 = 999) for every kit, M11 included.
  - CONCENTRATION test (<= OT_GRT_RESID_BINS bins, or the top-N bins hold >= 60 %): N defaults to 3; a stack13 M10 / M11 kit defaults to 12
    (= the ruling's 'smallest N <= 12 whose top-N share >= 60 %'); an explicit config.mk / environment OT_GRT_RESID_BINS wins.
  - the refusal names the test that failed (it used to say 'total overflow N is above the residual rule' for a 968 that failed concentration).
  - OT_GRT_RESID_BINS is on the ot-run / kit-driver pass-through list (tools/fleet/grt_env_pass.py).
    python3 -m pytest -q tools/autopilot/test_grt_resid_m11_default.py"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "physical/common_flow"))
sys.path.insert(0, str(ROOT / "tools/fleet"))
import failfast_rules as ff  # noqa: E402
import grt_env_pass  # noqa: E402

M11_CFG = "export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /work/stack13.lef\n"
M9_CFG = M11_CFG.replace("M11", "M9")
ENV = {"OT_GRT_RESID_MAX": "5000"}                     # the stage-1 driver's value; failfast caps it at FINAL_OVF - 1 = 999


def report(sizes):
    """a congestion report with one 43-um bin per size"""
    return "".join("violation type: Horizontal congestion\n\tcomment: capacity:20 usage:%d congestion:%d\n\tbbox = (%s, %s) - (%s, %s) on Layer M3\n"
                   % (20 + n, n, 43.0 * i + 1, 1.0, 43.0 * i + 2, 2.0) for i, n in enumerate(sizes))


SPREAD = [100] * 5 + [20] * 20          # 900 total, 25 bins; top-3 33.3 %, top-5 55.6 %, top-7 60.0 %, top-12 71.1 %


def kit(tmp_path, sizes, cfg):
    tmp_path.mkdir(parents=True, exist_ok=True)
    (tmp_path / "config.mk").write_text(cfg)
    lg, rp = (tmp_path / "run" / d / "asap7/x/base" for d in ("logs", "reports"))
    for d in (lg, rp):
        d.mkdir(parents=True)
    (tmp_path / "run/results/asap7/x/base").mkdir(parents=True)
    (lg / "5_1_grt.tmp.log").write_text("[WARNING GRT-0115] Global routing finished with congestion.\n")
    (rp / "congestion.rpt").write_text(report(sizes))
    return tmp_path


def gate(k, **env):
    return subprocess.run([sys.executable, "-I", str(ROOT / "physical/common_flow/failfast_rules.py"), "gate", str(k), "0"],
                          capture_output=True, text=True, env=dict(os.environ, **ENV, **env))


def test_default_bins_follow_the_stack_and_explicit_settings_win():
    assert ff.config_values({}, M9_CFG)["OT_GRT_RESID_BINS"] == 3
    assert ff.config_values({}, M11_CFG)["OT_GRT_RESID_BINS"] == ff.M11_RESID_BINS == 12
    assert ff.config_values({}, M11_CFG.replace("/work/stack13.lef", "/work/stack14.lef"))["OT_GRT_RESID_BINS"] == 3    # not stack13
    assert ff.config_values({}, M11_CFG.replace("M11", "M10"))["OT_GRT_RESID_BINS"] == 12
    assert ff.config_values({}, M11_CFG.replace("M11", "M12"))["OT_GRT_RESID_BINS"] == 3                              # no block signal there
    assert ff.config_values({}, M11_CFG + "export OT_GRT_RESID_BINS = 6\n")["OT_GRT_RESID_BINS"] == 6                  # a kit setting wins
    assert ff.config_values({"OT_GRT_RESID_BINS": "5"}, M11_CFG)["OT_GRT_RESID_BINS"] == 5                             # so does the environment


def test_a_same_line_comment_no_longer_hides_the_setting():
    """COORD's own line: `export OT_GRT_RESID_BINS = 8  # COORD 12-18 ...` did not match the old pattern and was ignored"""
    line = "export OT_GRT_RESID_BINS = 8  # COORD 12-18: M11 + 5 exact views, GRT 968, residual concentration widened to 8 bins\n"
    assert ff.config_values({}, M9_CFG + line)["OT_GRT_RESID_BINS"] == 8
    assert ff.config_values({}, M11_CFG + line)["OT_GRT_RESID_BINS"] == 8


def test_the_m11_default_passes_what_the_old_default_refused_and_records_n(tmp_path):
    k9 = kit(tmp_path / "m9", SPREAD, M9_CFG)
    r = gate(k9)
    assert r.returncode == 1 and "FAILED the CONCENTRATION test" in r.stdout, r.stdout
    k11 = kit(tmp_path / "m11", SPREAD, M11_CFG)
    r = gate(k11)
    assert r.returncode == 0 and "OT_GRT_RESID stage=grt" in r.stdout and "top-12" in r.stdout and "smallest N=7" in r.stdout, r.stdout
    assert list((k11 / "run/results/asap7/x/base").glob("5_1_grt.resid_allow.json"))
    # the explicit setting is honoured over the default, in both directions
    r = gate(kit(tmp_path / "m11b", SPREAD, M11_CFG + "export OT_GRT_RESID_BINS = 5  # narrower\n"))
    assert r.returncode == 1 and "top-5 share 55.6% < 60%" in r.stdout and "OT_GRT_RESID_BINS=5" in r.stdout, r.stdout


def test_the_total_stays_hard_for_an_m11_kit_and_the_refusal_names_the_test(tmp_path):
    big = [100] * 12                                        # 1200 in 12 bins: perfectly concentrated, still over 999
    r = gate(kit(tmp_path / "t", big, M11_CFG))
    assert r.returncode == 1 and "total overflow 1200:" in r.stdout and "FAILED the TOTAL test" in r.stdout and "> 999" in r.stdout, r.stdout
    assert "CONCENTRATION" not in r.stdout
    edge = [83] * 12                                        # 996 <= 999
    assert gate(kit(tmp_path / "e", edge, M11_CFG)).returncode == 0
    r = gate(kit(tmp_path / "t2", SPREAD, M9_CFG))
    assert "total overflow 900:" in r.stdout and "passes the TOTAL test" in r.stdout and "top-3 share 33.3% < 60%" in r.stdout, r.stdout


def test_a_capped_report_is_labelled_in_the_total_refusal():
    text = report([1] * 10000 + [1] * 200)                  # one direction at the 10000-marker cap: the sum is a lower bound
    d, why = ff.resid_judge(text, dict(ff.config_values({}, M11_CFG), OT_GRT_RESID_MAX=999))
    assert d is None and "capped report: a lower bound" in why and "TOTAL test" in why, why


def test_the_999_boundary_is_inclusive_and_1000_is_refused(tmp_path):
    """review of #348: `total >= mx` was a surviving mutant (the edge case used 996).  The cap is OT_GRT_ABORT_FINAL_OVF - 1 = 999."""
    ok = gate(kit(tmp_path / "a", [333, 333, 333], M11_CFG))
    assert ok.returncode == 0 and "total overflow 999 <= 999" in ok.stdout, ok.stdout
    no = gate(kit(tmp_path / "b", [334, 333, 333], M11_CFG))
    assert no.returncode == 1 and "total overflow 1000:" in no.stdout and "FAILED the TOTAL test" in no.stdout and "> 999" in no.stdout, no.stdout


def test_the_last_assignment_of_tech_lef_and_max_routing_layer_decides():
    """a config.mk may assign these more than once (make: the last wins); the M11 default follows the LAST of each"""
    ml9_then_11 = "export MAX_ROUTING_LAYER = M9\nexport MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /work/stack13.lef\n"
    ml11_then_9 = "export MAX_ROUTING_LAYER = M11\nexport MAX_ROUTING_LAYER = M9\noverride export TECH_LEF = /work/stack13.lef\n"
    t14_then_13 = "export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /work/stack14.lef\noverride export TECH_LEF = /work/stack13.lef\n"
    t13_then_14 = "export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /work/stack13.lef\noverride export TECH_LEF = /work/stack14.lef\n"
    assert ff.config_values({}, ml9_then_11)["OT_GRT_RESID_BINS"] == 12
    assert ff.config_values({}, ml11_then_9)["OT_GRT_RESID_BINS"] == 3
    assert ff.config_values({}, t14_then_13)["OT_GRT_RESID_BINS"] == 12
    assert ff.config_values({}, t13_then_14)["OT_GRT_RESID_BINS"] == 3


def test_a_kit_that_sets_the_layer_by_include_or_variable_gets_the_old_default():
    """(#348 review, low) exception_stack_kit reads config.mk literally; a make variable / include is not resolved, so such a kit keeps 3 -- stated, not hidden"""
    assert ff.config_values({}, "export MAX_ROUTING_LAYER = $(TOP)\noverride export TECH_LEF = /work/stack13.lef\n")["OT_GRT_RESID_BINS"] == 3
    assert ff.config_values({}, "include layers.mk\noverride export TECH_LEF = /work/stack13.lef\n")["OT_GRT_RESID_BINS"] == 3


def test_the_bins_knob_travels_with_the_job():
    assert "OT_GRT_RESID_BINS" in grt_env_pass.GRT_PASS_ENV
    words, refused = grt_env_pass.env_words({"OT_GRT_RESID_BINS": "8"})
    assert words == ["OT_GRT_RESID_BINS=8"] and not refused
