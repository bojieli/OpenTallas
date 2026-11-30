"""BLK-S81-GRTOVF 11-29: one global route with allow-congestion, residual rule applied to it."""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "physical/common_flow"))
import failfast_rules as ff  # noqa: E402

SH = (ROOT / "physical/common_flow/grt183_make.sh").read_text()
BLOCK = SH[SH.index("# OT_GRT_RESID_SINGLE begin"):SH.index("# OT_GRT_RESID_SINGLE end")]
ORFS = "  set_placement_padding\n  set_propagated_clock [all_clocks]\n  log_cmd estimate_parasitics -global_routing\n"


def kit(tmp_path, overflow, congested=True):
    lg, rp, res = (tmp_path / "run" / d / "asap7/x/base" for d in ("logs", "reports", "results"))
    for d in (lg, rp, res):
        d.mkdir(parents=True)
    (tmp_path / "config.mk").write_text("export A = 1\n")
    (lg / "5_1_grt.tmp.log").write_text("[WARNING GRT-0115] Global routing finished with congestion.\n" if congested else "ok\n")
    (rp / "congestion.rpt").write_text("violation type: Vertical congestion\n\tcongestion information: capacity:3 usage:4 congestion:%d\n"
                                       "\tbbox = (1.0, 1.0) - (1.5, 1.5) on Layer -\n" % overflow)
    return res


def run(tmp_path):
    return subprocess.run([sys.executable, "-I", str(ROOT / "physical/common_flow/failfast_rules.py"), "gate", str(tmp_path), "0"], capture_output=True, text=True)


def test_small_residual_is_accepted_and_marked(tmp_path):
    res = kit(tmp_path, 8)
    r = run(tmp_path)
    assert r.returncode == 0 and "OT_GRT_RESID stage=grt" in r.stdout, r.stdout + r.stderr
    assert json.loads((res / "5_1_grt.resid_allow.json").read_text())["resid_max"] == 500


def test_large_overflow_is_refused(tmp_path):
    res = kit(tmp_path, 5000)
    r = run(tmp_path)
    assert r.returncode == 1 and "OT_GRT_RESID_REFUSE" in r.stdout
    assert not (res / "5_1_grt.resid_allow.json").exists()


def test_uncongested_run_is_untouched(tmp_path):
    res = kit(tmp_path, 5000, congested=False)          # a stale report of an earlier run must not matter
    r = run(tmp_path)
    assert r.returncode == 0 and r.stdout == "" and not (res / "5_1_grt.resid_allow.json").exists()


def install(tmp_path, cfg="export A = 1\n", env=""):
    w, s = tmp_path / "w", tmp_path / "global_route.tcl"
    w.mkdir(exist_ok=True)
    (w / "config.mk").write_text(cfg)
    (w / "failfast_rules.py").write_text("")
    if not s.exists():
        s.write_text(ORFS)
    r = subprocess.run(["bash", "-c", f'W="{w}"; S="{s}"; {env}\n' + BLOCK + '\necho "AC=${OT_GRT_ALLOW_CONGESTION:-0}"'], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    return w, s.read_text(), r.stdout


def test_gate_installed_once_before_the_first_parasitics(tmp_path):
    w, s, out = install(tmp_path)
    assert "AC=1" in out and s.index("grt_resid_gate.tcl") < s.index("set_propagated_clock")
    assert "failfast_rules.py gate" in (w / "grt_resid_gate.tcl").read_text() and "$ot_rs_out" in (w / "grt_resid_gate.tcl").read_text()
    assert install(tmp_path)[1] == s


def test_opt_out_and_kits_that_allow_congestion_unchanged(tmp_path):
    for i, (cfg, env) in enumerate((("export OT_GRT_RESID_SINGLE = 0\n", ""), ("export GLOBAL_ROUTE_ARGS = -allow_congestion\n", ""), ("x\n", "OT_GRT_RESID_SINGLE=0"))):
        d = tmp_path / str(i)
        d.mkdir()
        _w, s, out = install(d, cfg, env)
        assert s == ORFS and "AC=0" in out
