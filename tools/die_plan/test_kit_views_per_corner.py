"""KIT-VIEWS-PER-CORNER 12-23: every kit runner that calls do-generate_abstract also runs the one shared step that writes the
views/ TT and FF libs by corners.tcl, one openroad process per corner; a TT-like FF (or a kit without corners.tcl) fails it."""
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SH = HERE / "kit_views_per_corner.sh"
CORNERS = REPO / "physical/die_plan/qwen_kvsys/cores/harden/corners.tcl"


def _lib(name, temp, volt, c2o):
    return (f"library ({name}) {{\n  nom_temperature : {temp};\n  nom_voltage : {volt};\n"
            + "".join(f"  cell (c{i}) {{ pin (q) {{ timing () {{ related_pin : \"clk\"; timing_type : rising_edge;\n"
                      f"    cell_rise (t) {{ values (\"{c2o}\"); }} }} }} }}\n" for i in range(10)) + "}\n")


def _kit(tmp, ff_temp, ff_volt, ff_c2o, with_corners=True, bc=True):
    k = tmp / "kit"; (k / "run/results/asap7/d/base").mkdir(parents=True)
    (k / "run/results/asap7/d/base/6_final.odb").write_text("x")
    (k / "config.mk").write_text("export DESIGN_NAME = mod\n" + ("export BC_LIB_FILES = a_ff.lib\n" if bc else ""))
    if with_corners:
        (k / "corners.tcl").write_text("# stub\n")
    (k / "lib_corner_guard.py").write_text((HERE / "lib_corner_guard.py").read_text())
    bindir = tmp / "bin"; bindir.mkdir()
    log = tmp / "calls.log"
    (bindir / "make").write_text(f"#!/bin/bash\nfor a in \"$@\"; do case $a in print-*) n=${{a#print-}}; echo \"$n: /p/$n.lib\";; esac; done\n")
    # fake openroad: one process per corner, writes the lib that corners.tcl would write
    (bindir / "openroad").write_text(
        "#!/bin/bash\n"
        f"echo \"$OT_CORNER $OT_LIBS\" >> {log}\n"
        "if [ \"$OT_CORNER\" = tt ]; then cat > $OT_OUT/${OT_MOD}_tt.lib <<'EOF2'\n" + _lib("mod_tt", 25, 0.7, 5) + "EOF2\n"
        "else cat > $OT_OUT/${OT_MOD}_ff.lib <<'EOF2'\n" + _lib("mod_ff", ff_temp, ff_volt, ff_c2o) + "EOF2\nfi\n")
    for f in ("make", "openroad"):
        (bindir / f).chmod((bindir / f).stat().st_mode | stat.S_IEXEC)
    env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", KIT=str(k), M="make DESIGN_CONFIG=x")
    r = subprocess.run(["bash", str(SH)], env=env, capture_output=True, text=True)
    return r, log, k


def test_two_processes_one_per_corner_with_the_corner_library_lists(tmp_path):
    r, log, k = _kit(tmp_path, 0, 0.77, -85)
    assert r.returncode == 0, r.stdout + r.stderr
    calls = log.read_text().splitlines()
    assert [c.split()[0] for c in calls] == ["tt", "ff"]
    assert "TC_LIB_FILES" in calls[0] and "BC_LIB_FILES" in calls[1]
    assert (k / "views/mod_tt.lib").exists() and (k / "views/mod_ff.lib").exists()


def test_tt_like_ff_fails_the_step(tmp_path):
    r, _, _ = _kit(tmp_path, 25, 0.7, 5)
    assert r.returncode == 3 and "not an FF library" in r.stdout


def test_missing_corners_tcl_fails(tmp_path):
    r, _, _ = _kit(tmp_path, 0, 0.77, -85, with_corners=False)
    assert r.returncode == 4


def test_tt_only_kit_gets_tt_view_only(tmp_path):
    r, log, k = _kit(tmp_path, 0, 0.77, -85, bc=False)
    assert r.returncode == 0 and [c.split()[0] for c in log.read_text().splitlines()] == ["tt"]
    assert not (k / "views/mod_ff.lib").exists()


# ---- every runner that calls do-generate_abstract runs the step (static: these are shell templates, run on kits)
RUNNERS = {
    "tools/die_plan/gen_phys.py": r"kit_views_per_corner\.sh",
    "tools/die_plan/eco_loop.py": r"kit_views_per_corner\.sh",
    "tools/die_plan/finish_arm.sh": r"kit_views_per_corner\.sh",
    "physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh": r"corners\.tcl",
}


def test_every_abstract_runner_runs_the_per_corner_step():
    for rel, pat in RUNNERS.items():
        t = (REPO / rel).read_text()
        assert "do-generate_abstract" in t, rel
        assert re.search(pat, t), f"{rel} calls do-generate_abstract without the per-corner views step"


def test_runner_list_is_complete():
    """a new file that calls do-generate_abstract on a kit must join RUNNERS (or be listed as not a kit runner here)"""
    not_runners = {"tools/die_plan/kit_preflight.py", "tools/die_plan/abstract_exact.py", "tools/die_plan/exact_def_stack.py",
                   "tools/die_plan/gen_phys.py.orig", "tools/die_plan/README.md", "tools/chip_assembly/assemble.py",
                   "tools/chip_assembly/harden.py", "tools/autopilot/stage1_core_runner_fixture.sh.txt",
                   "physical/die_plan/qwen_kvsys/cores/harden/gen_core_kit_kv.py", "physical/die_plan/qwen_kvsys/cores/harden/eco/mk_eco.sh",
                   "physical/die_plan/qwen_kvsys/cores/harden/eco/run_eco.sh", "physical/die_plan/qwen_kvsys/cores/harden/pvpc_1025/mk_fd4.sh",
                   "physical/die_plan/qwen_kvsys/cores/harden/run_kit_chain.sh", "tools/die_plan/serdes_arm/finish.sh",
                   "tools/die_plan/eco2/eco2.py", "tools/die_plan/gen_phys.py", "tools/die_plan/kit_views_per_corner.sh"}
    out = subprocess.run(["git", "grep", "-l", "do-generate_abstract", "--", "tools/die_plan", "physical/die_plan",
                          ":!*test_*", ":!*.json"], cwd=REPO, capture_output=True, text=True).stdout.split()
    unknown = [f for f in out if f not in RUNNERS and f not in not_runners]
    assert not unknown, f"new do-generate_abstract caller(s) without the per-corner step: {unknown}"
