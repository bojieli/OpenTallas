"""GRT-FLOW-FIX 12-17 (COORD: default routing M1-M9, never M8): the pre-detailed-route hold.  A global route whose first GRT-0021 layer is below the layer the kit asked for
(config.mk + the make-line override) refuses detailed route before it starts; NO-LINE / UNREADABLE / a higher router layer are printed and continue; recorded exemptions; an
override reason is recorded and a resume does not re-trip.  The generated detail_route.tcl keeps the abort gate first.
    python3 -m pytest -q tools/fleet/test_grt_layer_gate_1217.py"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ot_m12_hold as H  # noqa: E402
from test_grt_layer_truth_1217 import M8, M9, grt_log, kit  # noqa: E402

MAKE = HERE.parents[1] / "physical" / "common_flow" / "grt183_make.sh"
FAILFAST = HERE.parents[1] / "physical" / "common_flow" / "failfast_rules.py"


def gate(k, **env):
    return H.grt_layer_gate(k, env=env)


def test_a_router_layer_below_the_effective_one_is_held_before_detailed_route(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    rc, text = gate(k)
    assert rc == 3 and text.startswith("OT_GRT_LAYER_HOLD GRT-LAYER-MISMATCH") and "ran at M8, below the layer the kit asked for (M9)" in text, text
    assert "OT_ALLOW_LAYER_MISMATCH" in text and "grt-layer-accept" in text
    assert json.loads((Path(k) / H.FINDING_FILE).read_text())["finding"] == "GRT-LAYER-MISMATCH"       # the finding file is written even though DRT is refused


def test_a_matching_log_passes_silently_and_the_make_line_override_counts(tmp_path):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    assert gate(k) == (0, "")
    grt_log(k, "M8")                                                # the router did not get the M9 of the make line
    assert gate(k)[0] == 3


def test_an_override_with_a_reason_passes_and_is_recorded_and_a_resume_does_not_re_trip(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    rc, text = gate(k, OT_ALLOW_LAYER_MISMATCH="owner-accepted M8 arm, ticket X")
    assert rc == 0 and "accepted by OT_ALLOW_LAYER_MISMATCH: owner-accepted M8 arm, ticket X" in text, text
    rec = json.loads((Path(k) / H.ACCEPT_FILE).read_text())
    assert rec["reason"] == "owner-accepted M8 arm, ticket X" and rec["grt_0021"] == "M8" and rec["effective"] == "M9"
    rc, text = gate(k)                                               # the resume: no environment any more
    assert rc == 0 and "accepted earlier: owner-accepted M8 arm, ticket X" in text, text


def test_an_override_without_a_reason_is_refused(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    for v in ("", "   ", "\t"):
        assert gate(k, OT_ALLOW_LAYER_MISMATCH=v)[0] == 3
    assert not (Path(k) / H.ACCEPT_FILE).exists()


def test_the_acceptance_is_for_that_mismatch_only(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    assert gate(k, OT_ALLOW_LAYER_MISMATCH="r")[0] == 0
    grt_log(k, "M7")                                                 # another mismatch
    assert gate(k)[0] == 3
    k2 = kit(tmp_path, M8, "", name="other")
    grt_log(k2, "M7")
    assert gate(k2)[0] == 3                                          # an acceptance in another kit is no acceptance here


def test_no_line_unreadable_and_a_higher_router_layer_are_advisory(tmp_path):
    k = kit(tmp_path, M9, "")
    d = Path(k) / "run" / "logs" / "asap7" / "u" / "base"
    d.mkdir(parents=True)
    (d / "5_1_grt.log").write_text("[INFO GRT-0019] Found 1 clock nets.\n")
    rc, text = gate(k)
    assert rc == 0 and "GRT-LAYER-NO-LINE" in text and "advisory" in text
    k2 = kit(tmp_path, M9, "MAX_ROUTING_LAYER=$ML ", name="unread")
    grt_log(k2, "M8")
    rc, text = gate(k2)
    assert rc == 0 and "GRT-LAYER-UNREADABLE" in text and "advisory" in text
    k3 = kit(tmp_path, M8, "", name="higher")
    grt_log(k3, "M9")
    rc, text = gate(k3)
    assert rc == 0 and "at or above the layer the kit asked for" in text


def test_a_recorded_low_stack_reason_an_m10_exception_unit_and_no_log_pass(tmp_path, monkeypatch):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    (Path(k) / "stack_ceiling.json").write_text(json.dumps({"low_stack_reason": "owner-accepted fixture"}))
    rc, text = gate(k)
    assert rc == 0 and "low-stack reason: owner-accepted fixture" in text
    k2 = kit(tmp_path, "export MAX_ROUTING_LAYER = M11\n", "", name="exc_unit")
    grt_log(k2, "M9")
    assert gate(k2)[0] == 3
    monkeypatch.setattr(H, "exceptions", lambda path=None: {"exc_unit"})
    rc, text = gate(k2)
    assert rc == 0 and "M10-M11 exception unit" in text
    k3 = kit(tmp_path, M9, "", name="nolog")
    assert gate(k3) == (0, "")


def test_the_m10_exception_does_not_excuse_a_router_below_m9(tmp_path, monkeypatch):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M11\n", "", name="exc_unit")
    grt_log(k, "M8")
    monkeypatch.setattr(H, "exceptions", lambda path=None: {"exc_unit"})
    assert gate(k)[0] == 3


def test_a_directory_at_the_finding_or_accept_name_does_not_lose_the_hold(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    (Path(k) / H.FINDING_FILE).mkdir()
    rc, text = gate(k)
    assert rc == 3 and "WRITE-ERROR" in text or rc == 3
    k2 = kit(tmp_path, M9, "", name="acc")
    grt_log(k2, "M8")
    (Path(k2) / H.ACCEPT_FILE).mkdir()
    with pytest.raises(OSError):
        H.accept_mismatch(k2, H.grt_layer_finding(k2), "r", "test")
    assert not list(Path(k2).glob("GRT_LAYER_ACCEPTED.json.tmp*"))


def test_the_cli_exit_codes_and_the_accept_command(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    env = {k_: v for k_, v in os.environ.items() if k_ != "OT_ALLOW_LAYER_MISMATCH"}
    run = lambda *a: subprocess.run([sys.executable, "-I", str(HERE / "ot_m12_hold.py")] + list(a), capture_output=True, text=True, env=env)
    r = run("grt-layer-gate", k)
    assert r.returncode == 3 and "OT_GRT_LAYER_HOLD" in r.stdout
    assert run("grt-layer-accept", k, "  ").returncode == 2 and run("grt-layer-accept", k).returncode != 0
    assert not (Path(k) / H.ACCEPT_FILE).exists()
    r = run("grt-layer-accept", k, "owner", "says", "ok")
    assert r.returncode == 0 and json.loads((Path(k) / H.ACCEPT_FILE).read_text())["reason"] == "owner says ok"
    assert run("grt-layer-gate", k).returncode == 0
    clean = kit(tmp_path, M9, "", name="clean")
    grt_log(clean, "M9")
    assert run("grt-layer-accept", clean, "x").returncode == 2        # nothing to accept
    assert run("grt-layer-gate", clean).returncode == 0 and run("grt-layer-gate", clean).stdout == ""


def test_a_trailing_comment_on_the_config_layer_lines_does_not_hide_a_mismatch(tmp_path):
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M9 # note: the lane's cap\nexport OT_CONS_SIGNAL_MAX = M9\t# x\n", "")
    assert H.effective_layer(k)["layer"] == 9
    dec = H.ceiling_decision("export MAX_ROUTING_LAYER = M9\nexport OT_CONS_SIGNAL_MAX = M8 # lane cap\n")
    assert dec["cs"] == 8 and dec["eff"] == 8                                  # the signal cap with a comment still lowers the ceiling
    grt_log(k, "M8")
    assert gate(k)[0] == 3                                                    # before: read as 'no layer stated', the mismatch passed silently


def test_a_directory_at_the_accept_name_holds_loudly_with_the_env_override_and_the_cli_does_not_traceback(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    (Path(k) / H.ACCEPT_FILE).mkdir()
    rc, text = gate(k, OT_ALLOW_LAYER_MISMATCH="a reason")
    assert rc == 3 and "cannot be recorded" in text, text                     # an unrecorded override is no override
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot_m12_hold.py"), "grt-layer-accept", k, "reason"], capture_output=True, text=True)
    assert r.returncode == 2 and "cannot record the acceptance" in r.stdout and "Traceback" not in r.stderr, (r.stdout, r.stderr)


def test_an_acceptance_of_one_mismatch_does_not_cover_a_later_one_at_another_effective_layer(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    assert gate(k, OT_ALLOW_LAYER_MISMATCH="m9 arm")[0] == 0 and gate(k)[0] == 0
    (Path(k) / "config.mk").write_text("export MAX_ROUTING_LAYER = M10\n")        # the kit now asks for M10; the router still ran at M8
    rc, text = gate(k)
    assert rc == 3 and "M10" in text, text


def test_the_records_are_written_through_mkstemp(tmp_path, monkeypatch):
    import tempfile
    seen = []
    real = tempfile.mkstemp
    monkeypatch.setattr(tempfile, "mkstemp", lambda *a, **kw: seen.append(kw.get("prefix", "")) or real(*a, **kw))
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    gate(k, OT_ALLOW_LAYER_MISMATCH="r")
    assert any(p.startswith(H.FINDING_FILE) for p in seen) and any(p.startswith(H.ACCEPT_FILE) for p in seen), seen
    victim = tmp_path / "victim"
    victim.write_text("keep\n")
    for planted in ("%s.tmp%d" % (H.ACCEPT_FILE, os.getpid()), "%s.tmp%d" % (H.FINDING_FILE, os.getpid())):
        os.symlink(victim, Path(k) / planted)                                   # the names the old writers used
    (Path(k) / H.ACCEPT_FILE).unlink()
    gate(k, OT_ALLOW_LAYER_MISMATCH="r2")
    assert victim.read_text() == "keep\n"


def test_an_unparsed_router_layer_is_advisory_not_a_crash(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "metal8")
    rc, text = gate(k)
    assert rc == 0 and "a layer is not M<n>" in text and "advisory" in text, text


# ---- the generated detail_route.tcl
def make_work(tmp_path, m9=True):
    w, sd = tmp_path / "w", tmp_path / "sd"
    w.mkdir()
    sd.mkdir()
    shutil.copy(HERE / "ot_m12_hold.py", w / "ot_m12_hold.py")
    shutil.copy(FAILFAST, w / "failfast_rules.py")
    (w / "config.mk").write_text(M9 if m9 else M8)
    (sd / "detail_route.tcl").write_text("set x 1\n")
    (sd / "global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nset_propagated_clock [all_clocks]\n")
    (w / "grt183_resume.tcl").write_text("# the GRT-0183 resume hook: its presence makes the wrapper run the command through its watch loop and its end-of-run checks\n")
    return w, sd


def run_make(w, sd):
    env = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(sd))
    return subprocess.run(["bash", str(MAKE), "true"], capture_output=True, text=True, env=env, timeout=120)


def test_the_generated_script_keeps_the_abort_gate_first_and_is_patched_once(tmp_path):
    w, sd = make_work(tmp_path)
    assert run_make(w, sd).returncode == 0
    lines = (sd / "detail_route.tcl").read_text().splitlines()
    assert lines[0].endswith(";# OT_GRT_ABORT gate") and lines[1] == "source %s/grt_layer_gate.tcl ;# OT_GRT_LAYER gate" % w and lines[2] == "set x 1", lines
    assert run_make(w, sd).returncode == 0
    assert (sd / "detail_route.tcl").read_text().count("OT_GRT_LAYER gate") == 1                      # idempotent


def test_the_generated_script_without_the_abort_gate_puts_the_layer_gate_first(tmp_path):
    base = tmp_path / "nofailfast"
    base.mkdir()
    w, sd = make_work(base)
    (w / "failfast_rules.py").unlink()
    assert run_make(w, sd).returncode == 0
    assert (sd / "detail_route.tcl").read_text().splitlines()[0].endswith(";# OT_GRT_LAYER gate")


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_the_tcl_gate_stops_the_script_on_a_mismatch_and_lets_a_clean_log_through(tmp_path):
    w, sd = make_work(tmp_path)
    assert run_make(w, sd).returncode == 0
    gate_tcl = w / "grt_layer_gate.tcl"
    d = w / "run" / "logs" / "asap7" / "u" / "base"
    d.mkdir(parents=True)
    (d / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: M8\n")
    r = subprocess.run(["tclsh", str(gate_tcl)], capture_output=True, text=True, env={k: v for k, v in os.environ.items() if k != "OT_ALLOW_LAYER_MISMATCH"})
    assert r.returncode != 0 and "OT_GRT_LAYER_HOLD" in (r.stdout + r.stderr), (r.stdout, r.stderr)
    r = subprocess.run(["tclsh", str(gate_tcl)], capture_output=True, text=True, env=dict(os.environ, OT_ALLOW_LAYER_MISMATCH="owner reason"))
    assert r.returncode == 0, (r.stdout, r.stderr)
    (d / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: M9\n")
    (w / H.ACCEPT_FILE).unlink()
    r = subprocess.run(["tclsh", str(gate_tcl)], capture_output=True, text=True)
    assert r.returncode == 0 and "HOLD" not in r.stdout


def test_a_kit_without_the_module_says_so_instead_of_skipping_silently(tmp_path):
    w, sd = make_work(tmp_path)
    (w / "ot_m12_hold.py").unlink()
    r = run_make(w, sd)
    assert r.returncode == 0
    assert "OT_GRT_LAYER_GATE NOT-RUN: ot_m12_hold.py is not in this kit" in r.stdout and "OT_GRT_LAYER_CHECK NOT-RUN: ot_m12_hold.py is not in this kit" in r.stdout, r.stdout
    assert "OT_GRT_LAYER gate" not in (sd / "detail_route.tcl").read_text()


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
@pytest.mark.parametrize("stub", ["print('ADMITTED')\n", "import sys\nsys.stderr.write('Traceback boom')\nsys.exit(1)\n"])
def test_an_old_or_crashing_gate_command_is_a_visible_not_run_with_a_counter_file(tmp_path, stub):
    w, sd = make_work(tmp_path)
    assert run_make(w, sd).returncode == 0
    (w / "ot_m12_hold.py").write_text(stub)                      # a kit whose copy lacks the verb (the admission parser answers ADMITTED) / crashes
    r = subprocess.run(["tclsh", str(w / "grt_layer_gate.tcl")], capture_output=True, text=True)
    assert r.returncode == 0 and "OT_GRT_LAYER_GATE NOT-RUN" in r.stdout and "detailed route continues" in r.stdout, (r.stdout, r.stderr)
    assert "NOT-RUN" in "" or (w / "grt_layer_gate_notrun.log").read_text().strip() != ""


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="no tclsh")
def test_the_real_gate_output_is_not_mistaken_for_an_old_copy(tmp_path):
    w, sd = make_work(tmp_path)
    assert run_make(w, sd).returncode == 0
    d = w / "run" / "logs" / "asap7" / "u" / "base"
    d.mkdir(parents=True)
    (d / "5_1_grt.log").write_text("[INFO GRT-0021] Max routing layer: metal8\n")              # advisory output of the real gate
    r = subprocess.run(["tclsh", str(w / "grt_layer_gate.tcl")], capture_output=True, text=True)
    assert r.returncode == 0 and "OT_GRT_LAYER_GATE GRT-LAYER-MISMATCH" in r.stdout and "NOT-RUN" not in r.stdout and not (w / "grt_layer_gate_notrun.log").exists(), r.stdout


def test_a_proven_stack13_kit_needs_no_unit_row_for_the_m10_m11_router_layer_1223(tmp_path):
    """OWNER 12-23 (no longer an exception): accepted when the judged kit's own pdn.tcl windows and stack13_kit.json reach the layer; refused without them; the row path keeps its text"""
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M11\n", "", name="plain_unit")
    grt_log(k, "M9")
    assert gate(k)[0] == 3                                                          # no row, no windows
    (Path(k) / "pdn.tcl").write_text("# STACK13 BEGIN v1\nforeach l {M8 M9 M10 M11} { x }\n# STACK13 END\n")
    (Path(k) / "stack13_kit.json").write_text(json.dumps({"max_routing_layer": "M11"}))
    rc, text = gate(k)
    assert rc == 0 and "stack13 kit with proven windows" in text and "M10-M11 exception unit" not in text, text
    (Path(k) / "stack13_kit.json").write_text(json.dumps({"max_routing_layer": "M9"}))   # the kit's record stops below the layer
    assert gate(k)[0] == 3
    (Path(k) / "stack13_kit.json").write_text(json.dumps({"max_routing_layer": "M11"}))
    (Path(k) / "pdn.tcl").write_text("# STACK13 BEGIN v1\nforeach l {M8 M9} { x }\n# STACK13 END\n")   # windows stop below M11
    assert gate(k)[0] == 3
    grt_log(k, "M8")                                                                  # router below M9: the accept needs the router at M10 or above
    (Path(k) / "pdn.tcl").write_text("# STACK13 BEGIN v1\nforeach l {M8 M9 M10 M11} { x }\n# STACK13 END\n")
    assert gate(k)[0] == 3
