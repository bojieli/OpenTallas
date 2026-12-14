"""kit_advisory: report-only wiring of the two G0 checks.  python3 -m pytest -q tools/die_plan/test_kit_advisory.py"""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
G = "grp_x"
def run(tmp, cfg, net=None):
    (tmp / "config.mk").write_text(cfg)
    args = [sys.executable, "-I", str(HERE / "kit_advisory.py"), str(tmp)]
    if net is not None:
        (tmp / "n.v").write_text(net); args += ["--netlist", str(tmp / "n.v")]
    return subprocess.run(args, capture_output=True, text=True)
def test_findings_are_printed_and_exit_is_zero(tmp_path):
    r = run(tmp_path, f"export MAX_ROUTING_LAYER = M7\nexport OT_TAP_GROUP_RE = ({G})_[0-9]+_sg0[/.]q\nexport OT_TAP_GROUP_FIXED = {G}:clk_c1\n",
            '  (* hdlname = "u_bound grp_x_1_sg0 r[0]" *)\n')
    assert r.returncode == 0
    assert "KIT-ADVISORY (report-only) m9_cap" in r.stdout and "no sink matching" in r.stdout
def test_clean_kit_prints_nothing(tmp_path):
    r = run(tmp_path, "export MAX_ROUTING_LAYER = M9\n", "")
    assert r.returncode == 0 and r.stdout == ""
def test_broken_kit_dir_still_exits_zero(tmp_path):
    r = subprocess.run([sys.executable, "-I", str(HERE / "kit_advisory.py"), str(tmp_path / "nope")], capture_output=True, text=True)
    assert r.returncode == 0
def test_run_kit_sh_wires_it_report_only():
    t = (HERE / "gen_phys.py").read_text()
    assert 'kit_advisory.py' in t and 'KIT_ADVISORY.log' in t
