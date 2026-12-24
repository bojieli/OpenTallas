"""KIT-VIEWS-PER-CORNER 12-23: every kit runner that calls do-generate_abstract also CALLS the one shared step that writes the views/
FF lib by corners.tcl in its own openroad process (ORFS' two-scene bc scene is a TT-like FF); the TT view stays ORFS'; a TT-like FF, a kit
without corners.tcl or without an ORFS TT view fails the step."""
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SH = HERE / "kit_views_per_corner.sh"
sys.path.insert(0, str(HERE))


def _text(rel):
    """the file as committed (sparse checkouts skip files that are not checked out)"""
    return subprocess.run(["git", "show", f":{rel}"], cwd=REPO, capture_output=True, text=True, check=True).stdout


def _lib(name, temp, volt, c2o):
    return (f"library ({name}) {{\n  nom_temperature : {temp};\n  nom_voltage : {volt};\n"
            + "".join(f"  cell (c{i}) {{ pin (q) {{ timing () {{ related_pin : \"clk\"; timing_type : rising_edge;\n"
                      f"    cell_rise (t) {{ values (\"{c2o}\"); }} }} }} }}\n" for i in range(10)) + "}\n")


def _stubs(tmp, ff_temp=0, ff_volt=0.77, ff_c2o=-85):
    bindir = tmp / "bin"; bindir.mkdir(exist_ok=True)
    log = tmp / "calls.log"
    (bindir / "make").write_text("#!/bin/bash\nfor a in \"$@\"; do case $a in print-*) n=${a#print-}; echo \"$n: /p/$n.lib\";; esac; done\n")
    (bindir / "openroad").write_text(
        "#!/bin/bash\n"
        f"echo \"$OT_CORNER $OT_LIBS\" >> {log}\n"
        "cat > $OT_OUT/${OT_MOD}_${OT_CORNER}.lib <<'EOF2'\n" + _lib("mod_ff", ff_temp, ff_volt, ff_c2o) + "EOF2\n")
    for f in ("make", "openroad"):
        (bindir / f).chmod((bindir / f).stat().st_mode | stat.S_IEXEC)
    return bindir, log


def _kit(tmp, ff_temp=0, ff_volt=0.77, ff_c2o=-85, with_corners=True, bc=True, with_tt=True):
    k = tmp / "kit"; base = k / "run/results/asap7/d/base"; base.mkdir(parents=True)
    (base / "6_final.odb").write_text("x")
    if with_tt:
        (base / "mod_tc.lib").write_text(_lib("mod_tc", 25, 0.7, 5))
    (k / "config.mk").write_text("export DESIGN_NAME = mod\n" + ("export BC_LIB_FILES = a_ff.lib\n" if bc else ""))
    if with_corners:
        (k / "corners.tcl").write_text("# stub\n")
    (k / "lib_corner_guard.py").write_text((HERE / "lib_corner_guard.py").read_text())
    bindir, log = _stubs(tmp, ff_temp, ff_volt, ff_c2o)
    env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", KIT=str(k), M="make DESIGN_CONFIG=x")
    r = subprocess.run(["bash", str(SH)], env=env, capture_output=True, text=True)
    return r, log, k


def test_ff_by_corners_tcl_in_its_own_process_with_the_bc_library_list(tmp_path):
    r, log, k = _kit(tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    calls = log.read_text().splitlines()
    assert len(calls) == 1 and calls[0].startswith("ff ") and "BC_LIB_FILES" in calls[0]
    assert (k / "views/mod_ff.lib").exists() and not (k / "views/mod_tt.lib").exists()      # TT stays ORFS'
    assert (k / "run/results/asap7/d/base/mod_tc.lib").read_text() == _lib("mod_tc", 25, 0.7, 5)


def test_tt_like_ff_fails_and_leaves_no_ff_view_and_names_the_hand_command(tmp_path):
    r, _, k = _kit(tmp_path, 25, 0.7, 5)
    assert r.returncode == 3 and "not an FF library" in r.stdout and "kit_views_per_corner.sh" in r.stdout
    assert not (k / "views/mod_ff.lib").exists()


def test_missing_corners_tcl_fails_with_where_to_get_it(tmp_path):
    r, _, _ = _kit(tmp_path, with_corners=False)
    assert r.returncode == 4 and "physical/common_flow/corners.tcl" in r.stdout


def test_no_orfs_tt_view_fails(tmp_path):
    r, _, _ = _kit(tmp_path, with_tt=False)
    assert r.returncode == 5


def test_tt_only_kit_does_nothing(tmp_path):
    r, log, k = _kit(tmp_path, bc=False)
    assert r.returncode == 0 and not log.exists() and not (k / "views").exists()


# ---- the CALL in every runner, not the copy list
CALLS = {
    "tools/die_plan/gen_phys.py": r"bash /work/kit_views_per_corner\.sh",
    "tools/die_plan/eco_loop.py": r"bash /work/kit_views_per_corner\.sh",
    "tools/die_plan/finish_arm.sh": r'cont "M=\'\$M\' bash /work/kit_views_per_corner\.sh"',
    "tools/die_plan/serdes_arm/finish.sh": r"bash /work/kit_views_per_corner\.sh",
}


def test_every_runner_has_the_call_with_a_failing_exit_path():
    for rel, pat in CALLS.items():
        t = _text(rel)
        assert re.search(pat, t), f"{rel}: no call of the per-corner views step"
    assert re.search(r"kit_views_per_corner\.sh > /work/kit_views\.log 2>&1; rc=\\\$\?", _text("tools/die_plan/gen_phys.py"))
    assert re.search(r"kit_views_per_corner\.sh; rc=\\\$\?; fi; exit \\\$rc", _text("tools/die_plan/eco_loop.py"))
    assert '> $D/views.log 2>&1 || rc=1' in _text("tools/die_plan/serdes_arm/finish.sh")
    assert "> $D/views.log 2>&1 || rc=1" in _text("tools/die_plan/finish_arm.sh")


def test_eco_loop_abstract_sh_executes_the_step(tmp_path):
    """ABSTRACT_SH run end to end with a stub docker that runs the container command locally on a kit copy: the step executes after
    the abstract and its failure fails the ECO abstract step"""
    import eco_loop as EL
    for ff, want_rc in (((0, 0.77, -85), 0), ((25, 0.7, 5), 3)):
        t = tmp_path / f"t{want_rc}"; t.mkdir()
        r, log, k = _kit(t, *ff)       # builds the kit and runs the step once; reuse the kit dir for ABSTRACT_SH
        for f in list(k.glob("views/*")): f.unlink()
        if (k / "views").exists(): (k / "views").rmdir()
        log.unlink(missing_ok=True)
        (k / "kit_views_per_corner.sh").write_text(SH.read_text())
        bindir = t / "bin"
        (bindir / "docker").write_text(
            "#!/bin/bash\n"
            # drop `run --rm ... IMAGE bash -lc CMD`: keep CMD, make /work this kit, skip the ORFS env, and run it
            "cmd=\"${@: -1}\"; case \"$*\" in *chown*bash*) exit 0;; esac\n"
            f"cmd=\"${{cmd//\\/work/{k}}}\"; cmd=\"${{cmd//source \\/OpenROAD-flow-scripts\\/env.sh/true}}\"\n"
            "cmd=\"${cmd//\\/OpenROAD-flow-scripts\\/flow/.}\"\n"
            "bash -c \"$cmd\"\n")
        (bindir / "docker").chmod(0o755)
        env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", KIT=str(k))
        p = subprocess.run(["bash", "-c", EL.ABSTRACT_SH, "eco_abstract", str(k), "1", "1", "img", str(bindir / "docker"), "0"],
                           env=env, capture_output=True, text=True)
        assert (k / "run_eco_abstract.log").exists(), p.stdout + p.stderr
        out = (k / "run_eco_abstract.log").read_text()
        assert ("KIT_VIEWS rc 0" in out and (k / "views/mod_ff.lib").exists()) if want_rc == 0 else "not an FF library" in out, out
        assert p.returncode == want_rc, (p.returncode, out, p.stderr)


# callers of do-generate_abstract that need no step, each with the reason and the proof the reason holds (text that must be in the file)
NOT_RUNNERS = {
    # not kit runners at all
    "tools/die_plan/kit_preflight.py": None, "tools/die_plan/abstract_exact.py": None, "tools/die_plan/exact_def_stack.py": None,
    "tools/die_plan/gen_phys.py.orig": None, "tools/die_plan/README.md": None, "tools/die_plan/kit_views_per_corner.sh": None,
    "tools/die_plan/eco2/eco2.py": None, "tools/die_plan/gen_phys.py": None, "tools/die_plan/eco_loop.py": None,
    "tools/die_plan/finish_arm.sh": None, "tools/die_plan/serdes_arm/finish.sh": None,
    "tools/chip_assembly/assemble.py": None, "tools/chip_assembly/harden.py": None, "tools/autopilot/stage1_core_runner_fixture.sh.txt": None,
    "physical/die_plan/qwen_kvsys/cores/harden/gen_core_kit_kv.py": None, "physical/die_plan/qwen_kvsys/cores/harden/eco/mk_eco.sh": None,
    "physical/die_plan/qwen_kvsys/cores/harden/eco/run_eco.sh": None, "physical/die_plan/qwen_kvsys/cores/harden/pvpc_1025/mk_fd4.sh": None,
    "physical/die_plan/qwen_kvsys/cores/harden/run_kit_chain.sh": None,
    # kit runners that already make views/ per corner, one process per corner, with their own corner script
    "physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh": "openroad -exit /work/corners.tcl > /work/views/corner_\\$c.log",
    "physical/die_plan/hbm_arch_cores/run_kit_hbm.sh": "corners_hbm.tcl",          # TT-only abstract, then corners_hbm.tcl per corner
    "physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py": "write_timing_model /work/views/$::env(DESIGN_NAME)_${c}.lib",
    "physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py": "write_timing_model /work/views/$::env(DESIGN_NAME)_${c}.lib",
    "physical/die_plan/s81/cores/split_clock/route_from_cts.sh": "for c in TT FF; do OT_CORNER=\\$c",     # abstract with CORNERS=bc only; TT/FF by corners.tcl per corner
    # a trial route, no views are made or published from it
    "physical/die_plan/s81/cores/legacy/run_hcpl_trial_route_2144.sh": None,
}


def test_runner_list_is_complete():
    """a new file that calls do-generate_abstract on a kit must join CALLS or NOT_RUNNERS with its reason (git grep --cached: the same
    set in every sparse checkout)"""
    out = subprocess.run(["git", "grep", "--cached", "-l", "do-generate_abstract", "--", "tools/die_plan", "physical/die_plan",
                          ":!*test_*", ":!*.json"], cwd=REPO, capture_output=True, text=True).stdout.split()
    unknown = [f for f in out if f not in CALLS and f not in NOT_RUNNERS]
    assert not unknown, f"new do-generate_abstract caller(s) without the per-corner step or a listed reason: {unknown}"


def test_listed_per_corner_writers_really_write_views_per_corner():
    for rel, need in NOT_RUNNERS.items():
        if need:
            assert need in _text(rel), f"{rel} is listed as writing views per corner but no longer contains: {need}"


def test_step_runs_make_from_the_flow_dir_whatever_the_callers_cwd(tmp_path):
    flow = tmp_path / "flow"; flow.mkdir()
    r, log, k = _kit_cwd(tmp_path, flow)
    assert r.returncode == 0, r.stdout + r.stderr


def _kit_cwd(tmp, flow):
    k = tmp / "kit"; base = k / "run/results/asap7/d/base"; base.mkdir(parents=True)
    (base / "6_final.odb").write_text("x"); (base / "mod_tc.lib").write_text(_lib("mod_tc", 25, 0.7, 5))
    (k / "config.mk").write_text("export DESIGN_NAME = mod\nexport BC_LIB_FILES = a_ff.lib\n")
    (k / "corners.tcl").write_text("# stub\n"); (k / "lib_corner_guard.py").write_text((HERE / "lib_corner_guard.py").read_text())
    bindir, log = _stubs(tmp)
    # make only answers print-* when it runs inside the flow dir
    (bindir / "make").write_text(f"#!/bin/bash\n[ \"$PWD\" = \"{flow}\" ] || exit 2\nfor a in \"$@\"; do case $a in print-*) n=${{a#print-}}; echo \"$n: /p/$n.lib\";; esac; done\n")
    env = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", KIT=str(k), M="make DESIGN_CONFIG=x", FLOW_DIR=str(flow))
    r = subprocess.run(["bash", str(SH)], env=env, capture_output=True, text=True, cwd=str(tmp))
    return r, log, k


def test_eco_runners_stage_the_step_before_the_abstract_step():
    for rel, call in (("tools/die_plan/eco_loop.py", "stage_views_step(d)"), ("tools/die_plan/eco2/eco2.py", "EL.stage_views_step(d)")):
        t = _text(rel)
        assert call in t, rel
        assert t.index(call) < t.index('step("abstract"'), f"{rel}: the stage call must come before the abstract step"


# ---- ETM-MARGIN-STREAM 12-24: corners.tcl's margin step must stream the .lib.tmp (a whole-file Tcl `read` aborts over 2 GiB) --------------------------
import shutil
import pytest

CORNERS = "physical/common_flow/corners.tcl"
TCLSH = shutil.which("tclsh")


def _margin_block(text):
    """the Tcl between ETM-MARGIN-BEGIN and ETM-MARGIN-END of a corners.tcl text"""
    return text.split("# ETM-MARGIN-BEGIN\n", 1)[1].split("# ETM-MARGIN-END", 1)[0]


def _old_block():
    """the ETM-MARGIN block as it was before the streaming change (whole-file read), taken from the margin line text of the current block"""
    new = _margin_block((REPO / CORNERS).read_text())
    margin = re.search(r'puts -nonewline \$ot_out "\$ot_first(.*?)\\n"\n', new).group(1)
    return ('  set ot_lib $::env(OT_OUT)/$::env(OT_MOD)_$c.lib\n'
            '  set ot_fh [open $ot_lib.tmp r]; set ot_txt [read $ot_fh]; close $ot_fh\n'
            '  set ot_nl [string first "\\n" $ot_txt]\n'
            '  set ot_txt "[string range $ot_txt 0 $ot_nl]' + margin + '\\n[string range $ot_txt [expr {$ot_nl + 1}] end]"\n'
            '  set ot_fh [open $ot_lib.m w]; puts -nonewline $ot_fh $ot_txt; close $ot_fh\n'
            '  file rename -force $ot_lib.m $ot_lib\n  file delete -force $ot_lib.tmp\n')


def _run_block(block, tmp, tmp_bytes):
    out = tmp / "o"; out.mkdir(exist_ok=True)
    (out / "mod_ff.lib.tmp").write_bytes(tmp_bytes) if isinstance(tmp_bytes, bytes) else None
    script = tmp / "blk.tcl"; script.write_text("set c ff\n" + block + "\nputs OK\n")
    r = subprocess.run([TCLSH, str(script)], capture_output=True, text=True, env=dict(os.environ, OT_OUT=str(out), OT_MOD="mod"))
    return r, out


NEEDS_TCL = pytest.mark.skipif(TCLSH is None, reason="no tclsh")
LIBS = {"normal": b"library (mod_ff) {\n  nom_temperature : 0;\n" + b"  cell (c) { }\n" * 500 + b"}\n",
        "utf8": "library (mod_ff) {\n  /* \u00b5m \u2014 \u03a9 */\n  cell (c) { }\n}\n".encode(),
        "one_line": b"library (mod_ff) {\n",
        "no_newline": b"library (mod_ff) { }",
        "empty": b"",
        "blank_first_line": b"\n  cell (c) { }\n",
        "no_final_newline": b"library (mod_ff) {\n  cell (c) { }\n}"}


@NEEDS_TCL
@pytest.mark.parametrize("case", sorted(LIBS))
def test_margin_step_output_is_byte_identical_to_the_old_read_all_version(tmp_path, case):
    a = tmp_path / "old"; b = tmp_path / "new"; a.mkdir(); b.mkdir()
    ra, oa = _run_block(_old_block(), a, LIBS[case]); rb, ob = _run_block(_margin_block((REPO / CORNERS).read_text()), b, LIBS[case])
    assert ra.returncode == 0 and rb.returncode == 0, (ra.stderr, rb.stderr)
    assert (ob / "mod_ff.lib").read_bytes() == (oa / "mod_ff.lib").read_bytes()
    assert not (ob / "mod_ff.lib.tmp").exists() and not (ob / "mod_ff.lib.m").exists()
    assert b"OT_ETM_HOLD_MARGIN_PS: 5" in (ob / "mod_ff.lib").read_bytes()


def test_margin_block_has_no_whole_file_read():
    blk = _margin_block((REPO / CORNERS).read_text())
    code = "\n".join(l.split(";#")[0] for l in blk.splitlines() if not l.lstrip().startswith("#"))
    assert not re.search(r"\bread\s+\$", code) and "[read " not in code and "string range $ot_txt" not in code, code
    assert "fcopy" in code and "-translation binary" in code


@NEEDS_TCL
def test_a_library_over_2_gib_streams_and_the_old_read_all_aborts(tmp_path):
    """sparse 2.5 GB .lib.tmp: needs about 2.6 GB of real disk for the output; skipped when /tmp-side free space is below 8 GB"""
    if shutil.disk_usage(tmp_path).free < 8 << 30:
        pytest.skip("less than 8 GB free for the 2.5 GB output")
    size = 2_600_000_000
    big = b"library (mod_ff) {\n"
    out = tmp_path / "o"; out.mkdir()
    with open(out / "mod_ff.lib.tmp", "wb") as f:
        f.write(big); f.truncate(size); f.seek(size - 2); f.write(b"}\n")
    script = tmp_path / "blk.tcl"; script.write_text("set c ff\n" + _margin_block((REPO / CORNERS).read_text()) + "\nputs OK\n")
    r = subprocess.run([TCLSH, str(script)], capture_output=True, text=True, env=dict(os.environ, OT_OUT=str(out), OT_MOD="mod"))
    assert r.returncode == 0 and "OK" in r.stdout, r.stderr[-300:]
    lib = out / "mod_ff.lib"
    head = lib.open("rb").read(400)
    assert head.startswith(b"library (mod_ff) {\n  /* OT_ETM_HOLD_MARGIN_PS: 5")
    assert lib.stat().st_size == size + len(head.split(b"\n")[1]) + 1
    with open(lib, "rb") as f:
        f.seek(-2, 2); assert f.read() == b"}\n"
    assert not (out / "mod_ff.lib.tmp").exists()
    (lib).unlink()
    (out / "mod_ff.lib.tmp").write_bytes(b"")
    with open(out / "mod_ff.lib.tmp", "wb") as f:
        f.write(big); f.truncate(size)
    script.write_text("set c ff\n" + _old_block() + "\nputs OK\n")
    r = subprocess.run([TCLSH, str(script)], capture_output=True, text=True, env=dict(os.environ, OT_OUT=str(out), OT_MOD="mod"))
    assert r.returncode != 0 and "max size for a Tcl value" in r.stderr + r.stdout
