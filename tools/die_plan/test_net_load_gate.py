"""net_load_gate.tcl (S81-LINT / PVSO 12-25): input nets over 32 loads or 0.3 pF after CTS stop a counting s81 kit.  The procs run in tclsh, the runner lines in bash."""
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402

TCL = HERE / "net_load_gate.tcl"
BLOCK = re.search(r"  if \[ \\\$rc = 0 \] && \[ -z \\\"\\\$G5X\\\" \][^\n]*OT_NET_LOAD_GATE.*?fi; fi; fi; \\\n", gen_phys.RUN_KIT, re.S)[0]


def tcl(body):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    r = subprocess.run(["tclsh"], input=f"set ::env(OT_NET_LOAD_LIB_ONLY) 1\nsource {TCL}\n{body}\n", text=True, capture_output=True, timeout=20)
    return r.stdout.strip() if r.returncode == 0 and not r.stderr else "ERR " + r.stderr


def test_limits():
    assert tcl("puts [list [nl_over 32 300.0 32 300] [nl_over 33 1 32 300] [nl_over 1 300.1 32 300]]") == "0 1 1"


def test_the_input_is_followed_through_buffers_and_loops_end():
    """in -> buffer -> x -> two buffers -> y, z; w hangs on another driver; a loop of inverters must not hang"""
    assert tcl("puts [lsort [dict keys [nl_from_inputs {in} {in x x {y z} z in w v}]]]") == "in x y z"


def test_the_capacitance_is_read_or_it_stops():
    assert tcl("puts [format %.1f [nl_ff {1.0e-13 1.0297e-12}]]") == "1029.7"
    for bad in ("{}", "{0}", "{NULL}"):
        assert tcl(f"puts [nl_ff {bad}]").startswith("ERR")


def test_names_compare_without_backslashes():
    assert tcl(r"puts [nl_name {a\[3\].b[4]}]") == "a[3].b[4]"


def go(tmp, mode, rc, goal="route", g5x="", probe=False):
    w = Path(tmp) / "work"
    (w / "run/results/asap7/dp_x/base").mkdir(parents=True)
    (w / "run/results/asap7/dp_x/base/4_cts.odb").write_text("x")
    (w / "config.mk").write_text(f"export OT_NET_LOAD_GATE = {mode}\n" if mode else "")
    if probe:
        (w / "probe_through.on").write_text("")
    b = Path(tmp) / "bin"
    b.mkdir()
    (b / "openroad").write_text(f"#!/bin/bash\necho ran >> {w}/ran\necho \"OT_NET_LOAD x odb=$ODB libs=$PLIBS\"\nexit {rc}\n")
    (b / "openroad").chmod(0o755)
    line = BLOCK.replace("/work", str(w)).replace("\\$", "$").replace('\\"', '"').replace("$GOAL", goal)
    s = f"PATH={b}:$PATH; rc=0; G5X={g5x}; M='echo BC_LIB_FILES = a.lib b.lib #'\n{line.rstrip().rstrip(chr(92))}\necho rc=$rc\n"
    r = subprocess.run(["bash", "-c", s], capture_output=True, text=True, timeout=30)
    text = lambda n: (w / n).read_text() if (w / n).exists() else ""
    return int(re.search(r"^rc=(\d+)$", r.stdout, re.M)[1]), text("FAIL_POSTCTS"), text("net_load_warn.log"), text("PROBE_STOPS.log"), bool(text("ran")), r.stdout + r.stderr


def test_a_counting_kit_stops(tmp_path):
    rc, fail, _w, _p, _r, out = go(tmp_path, "stop", 3)
    assert rc == 4 and "without a buffer tree" in fail and "4_cts.odb libs=a.lib b.lib" in out, out


def test_a_step_that_did_not_finish_is_not_a_pass(tmp_path):
    rc, fail, *_ = go(tmp_path, "stop", 1)
    assert rc == 4 and "NOT CHECKED" in fail


@pytest.mark.parametrize("code, text", [(3, "without a buffer tree"), (139, "NOT CHECKED")])
def test_warn_reports_and_goes_on(tmp_path, code, text):
    rc, fail, warn, *_ = go(tmp_path, "warn", code)
    assert (rc, fail) == (0, "") and text in warn


def test_clean_kit_goes_on_in_silence(tmp_path):
    assert go(tmp_path, "stop", 0)[:4] == (0, "", "", "")


def test_probe_kits_note_the_stop_and_go_on(tmp_path):
    rc, fail, _w, probe, *_ = go(tmp_path, "stop", 3, probe=True)
    assert (rc, fail) == (0, "") and "without a buffer tree" in probe


@pytest.mark.parametrize("kw", [{"mode": ""}, {"mode": "stop", "goal": "place"}, {"mode": "stop", "g5x": "1"}])
def test_not_run_without_the_switch_before_cts_or_behind_a_finished_global_route(tmp_path, kw):
    assert go(tmp_path, rc=3, **kw)[0] == 0 and not (tmp_path / "work/ran").exists()


def test_the_mode_follows_the_die_and_the_kind_of_kit(monkeypatch):
    P = lambda n: SimpleNamespace(die={"name": n})
    monkeypatch.delenv("OT_BIND_TRIAL", raising=False)
    assert (gen_phys.net_load_mode(P("s81")), gen_phys.net_load_mode(P("qwen_kvsys"))) == ("stop", "warn")
    monkeypatch.setenv("OT_BIND_TRIAL", "1")
    assert gen_phys.net_load_mode(P("s81")) == "warn"


def test_the_kit_gets_the_script_and_the_switch():
    src = Path(gen_phys.__file__).read_text()
    assert 'with_name("net_load_gate.tcl"), kd / "net_load_gate.tcl")' in src and 'export OT_NET_LOAD_GATE = {net_load_mode(P)}' in src
