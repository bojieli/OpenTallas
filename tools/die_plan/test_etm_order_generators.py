"""ORDER 12-23 (PR #904 cure) for the other three model writers: the QC and S81-legacy per-corner tcl templates and corners_hbm.tcl.
Any timing query before write_timing_model moved every clock-to-output arc (+3.35 ps FF / +4.65 ps TT on QC sle_su_l0 against a
single-corner run), so each writes the model from a child run of the same script (OT_ETM_ONLY) that exits before the first query.
Read from the work tree, else from the index (sparse checkouts skip files)."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SRC = {
    "qc": ("physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py", True),
    "legacy": ("physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py", True),
    "hbm": ("physical/die_plan/hbm_arch_cores/corners_hbm.tcl", False),
}
QUERIES = ("all_registers", "worst_slack", "find_timing_paths", "report_checks", "arrival_max_rise", "total_negative_slack",
           "endpoint_violation_count")


def _raw(name):
    path, in_py = SRC[name]
    f = ROOT / path
    text = f.read_text() if f.exists() else subprocess.run(["git", "show", f":{path}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    if in_py:
        text = re.search(r'CORNERS_TCL = [^\n]*?r"""(.*?)"""', text, re.S).group(1)
    return text


def _tcl(name):
    return "\n".join(ln for ln in _raw(name).split("\n") if not ln.lstrip().startswith("#"))


@pytest.mark.parametrize("name", sorted(SRC))
def test_model_is_written_by_a_child_run_ahead_of_every_query(name):
    code = _tcl(name)
    assert code.count("write_timing_model") == 1
    w = code.index("write_timing_model")
    branch = code.index("if {[info exists ::env(OT_ETM_ONLY)]} {")
    end = code.index("exit\n}", w)
    assert branch < w < end
    for q in QUERIES:
        if q in code:
            assert code.index(q) > end, f"{name}: {q} runs before the model write"
    spawn = code.index("exec $ot_bin -exit [info script]")
    assert spawn < code.index("read_db")
    assert code.count("set_clock_latency -source 0") == 1 and code.index("set_clock_latency -source 0") < w


# ---- executed: the real spawn block and child branch of each template, stub commands, a fake child binary -----------------------------
def _between(text, a, b):
    return text[text.index(a):text.index(b) + len(b)]


STUBS = r"""
proc all_clocks {} { return {clk fclk} }
proc set_clock_latency {args} { }
proc get_clocks {args} { return [lindex $args end] }
proc get_property {obj prop} {
  if {$prop eq "name"} { return $obj }
  if {$prop eq "sources"} { return [expr {$obj eq "fclk" ? {pinX} : {}}] }
  return 1000
}
proc ot_trace {m} { if {[info exists ::env(OT_TRACE)]} { set f [open $::env(OT_TRACE) a]; puts $f $m; close $f } }
proc set_propagated_clock {args} { ot_trace "prop [lindex $args 0]" }
proc write_timing_model {args} {
  ot_trace "write"
  set f [open [lindex $args end] w]; puts -nonewline $f "library (m) {\n  comment : \"\";\n}\n"; close $f
  puts stderr "\[STA-1212\] warning on stderr, like every liberty read"
}
"""
PRELUDE = {"qc": "set C FF\nset c ff\n", "legacy": "set C FF\nset c ff\n", "hbm": "set c $::env(OT_CORNER)\n"}


def _run(tmp_path, name, mutate=None, fail=False, mode=None, mutate_child=None):
    raw = _raw(name).replace("/work/views", str(tmp_path / "views"))
    spawn = _between(raw, "# ETM-SPAWN-BEGIN", "# ETM-SPAWN-END")
    child = _between(raw, "# ETM-CHILD-BEGIN", "# ETM-CHILD-END")
    if mutate:
        spawn = mutate(spawn)
    if mutate_child:
        child = mutate_child(child)
    lib = tmp_path / ("views/sle_ff.lib" if name != "hbm" else "sle_ff.lib")
    lib.parent.mkdir(exist_ok=True)
    lib.write_text("library (stale) {\n}\n"); Path(str(lib) + ".tmp").write_text("stale tmp\n")
    fake = tmp_path / "fake_openroad"
    fake.write_text('#!/bin/sh\n[ -n "$FAKE_FAIL" ] && exit 3\n'
                    '[ "$FAKE_MODE" = empty ] && { : > "$FAKE_LIB"; exit 0; }\n'
                    '[ "$FAKE_MODE" = junk ] && { echo "not a model" > "$FAKE_LIB"; exit 0; }\n'
                    '[ "$FAKE_MODE" = nolib ] && exit 0\n'
                    'exec tclsh "$2"\n'); fake.chmod(0o755)
    script = tmp_path / "t.tcl"
    script.write_text(STUBS + PRELUDE[name] + spawn + "\n" + PRELUDE[name] + child + '\nputs "PARENT_OK"\n')
    env = {"OT_OUT": str(tmp_path), "OT_MOD": "sle", "OT_CORNER": "ff", "DESIGN_NAME": "sle", "OT_OPENROAD": str(fake), "PATH": "/usr/bin:/bin"}
    if fail:
        env["FAKE_FAIL"] = "1"
    if mode:
        env["FAKE_MODE"] = mode
        env["FAKE_LIB"] = str(lib)
    env["OT_TRACE"] = str(tmp_path / "trace.txt")
    r = subprocess.run(["tclsh", str(script)], capture_output=True, text=True, env=env)
    return r, lib


needs_tclsh = pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")


@needs_tclsh
@pytest.mark.parametrize("name", sorted(SRC))
def test_executed_child_writes_the_library_and_parent_accepts_it(tmp_path, name):
    r, lib = _run(tmp_path, name)
    assert r.returncode == 0 and "PARENT_OK" in r.stdout, r.stdout + r.stderr
    assert lib.read_text().startswith("library (m) {") and not Path(str(lib) + ".tmp").exists()  # the child's, not the stale one
    assert "[STA-1212]" in r.stderr


@needs_tclsh
@pytest.mark.parametrize("name", sorted(SRC))
def test_executed_failed_child_is_an_error_and_the_stale_library_is_gone(tmp_path, name):
    r, lib = _run(tmp_path, name, fail=True)
    assert r.returncode != 0 and "PARENT_OK" not in r.stdout and not lib.exists()


@needs_tclsh
@pytest.mark.parametrize("name", sorted(SRC))
@pytest.mark.parametrize("why,fn", [
    ("child never runs", lambda t: t.replace("if {![info exists ::env(OT_ETM_ONLY)]} {", "if {0} {", 1)),
    ("OT_ETM_ONLY not unset", lambda t: t.replace("  unset ::env(OT_ETM_ONLY)\n", "", 1)),
    ("child stderr makes exec fail", lambda t: t.replace(" >@ stdout 2>@ stderr", " >@ stdout", 1)),
])
def test_executed_mutants_of_the_spawn_block_are_caught(tmp_path, name, why, fn):
    r, lib = _run(tmp_path, name, mutate=fn)
    ok = r.returncode == 0 and "PARENT_OK" in r.stdout and lib.exists() and lib.read_text().startswith("library (m) {")
    assert not ok, why


@needs_tclsh
@pytest.mark.parametrize("name", sorted(SRC))
@pytest.mark.parametrize("mode", ["nolib", "empty", "junk"])
def test_executed_child_that_exits_zero_without_a_library_is_an_error(tmp_path, name, mode):
    r, lib = _run(tmp_path, name, mode=mode)
    assert r.returncode != 0 and "PARENT_OK" not in r.stdout, (mode, r.stdout, r.stderr)
    # the library check is what stops it: with the check disabled the junk/empty file is accepted (nolib fails at open either way)
    if mode != "nolib":
        off = lambda t: re.sub(r'if \{!\[string match "library\*" \$ot_l1\]\} \{', "if {0} {", t, count=1)
        r2, _ = _run(tmp_path / "off", name, mutate=off, mode=mode) if (tmp_path / "off").mkdir() is None else (None, None)
        assert r2.returncode == 0 and "PARENT_OK" in r2.stdout, "check mutant must be accepted: the test would otherwise not prove the check"


def _order(tmp_path):
    return (tmp_path / "trace.txt").read_text().split("\n")


@needs_tclsh
def test_executed_qc_child_propagates_the_forwarded_clock_before_the_write(tmp_path):
    r, _ = _run(tmp_path, "qc")
    assert r.returncode == 0, r.stderr
    assert _order(tmp_path)[:2] == ["prop fclk", "write"]  # clk has no source pin: only the forwarded clock is propagated


@needs_tclsh
def test_executed_qc_mutants_of_the_child_are_caught(tmp_path):
    drop = lambda t: t.replace("set_propagated_clock $k", "set kk $k", 1)
    r, _ = _run(tmp_path, "qc", mutate_child=drop)
    assert "prop fclk" not in _order(tmp_path)  # the order test above would fail on this
    late = lambda t: t.replace("set_propagated_clock $k", "set kk $k", 1).replace("  puts \"OT_ETM_DONE", "  set_propagated_clock fclk\n  puts \"OT_ETM_DONE", 1)
    (tmp_path / "late").mkdir()
    _run(tmp_path / "late", "qc", mutate_child=late)
    assert _order(tmp_path / "late")[:2] != ["prop fclk", "write"]
