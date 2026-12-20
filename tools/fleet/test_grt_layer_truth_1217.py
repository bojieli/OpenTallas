"""GRT-FLOW-FIX 12-17 (F1 / F2 after #180): the router's truth.  (F1) one effective-layer function (config.mk + the make-line override of run_kit.sh) for the admission hold, the
sign-off gate legacy_gate.grt_layer_check and the run-time check: the first GRT-0021 `Max routing layer` of 5_1_grt.log must equal it, else a loud finding in the receipt
(never a stop).  (F2) the two surviving mutants of #180: a whole-line comment is not an override; the effective ceiling is the min of the two variables.
    python3 -m pytest -q tools/fleet/test_grt_layer_truth_1217.py"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "die_plan"))
import ot_m12_hold as H  # noqa: E402
from test_ot_hold_runner_override_1216 import HEAD, M8, M9, cmd, judge, kit, make_line  # noqa: E402

GRT = "[INFO GRT-0019] Found 8352 clock nets.\n[INFO GRT-0021] Max routing layer: %s\n[INFO GRT-0096] Final congestion report:\n"


def grt_log(k, *layers):
    d = Path(k) / "run" / "logs" / "asap7" / "u" / "base"
    d.mkdir(parents=True, exist_ok=True)
    (d / "5_1_grt.log").write_text("".join(GRT % m for m in layers))


# ---- F2: the two surviving mutants
def test_a_whole_line_comment_with_make_and_an_override_is_not_an_override(tmp_path):
    body = HEAD + "# make route MAX_ROUTING_LAYER=M9\n   # make -C /work MAX_ROUTING_LAYER=M9 grt\n" + make_line("")
    k = kit(tmp_path, M8, body=body)
    assert "effective signal ceiling M8" in judge(k, cmd(k))


def test_the_effective_ceiling_is_the_lower_of_the_two_variables(tmp_path):
    k = kit(tmp_path, M9 + "export OT_CONS_SIGNAL_MAX = M8\n", "MAX_ROUTING_LAYER=M9 ")
    why = judge(k, cmd(k))
    assert "effective signal ceiling M8" in why, why
    k = kit(tmp_path, "export MAX_ROUTING_LAYER = M8\nexport OT_CONS_SIGNAL_MAX = M9\n", "MAX_ROUTING_LAYER=M9 ", name="b")
    assert judge(k, cmd(k)) == ""                                 # config M8 raised by the override, cons-signal M9: M9


# ---- F1: one effective layer
def test_effective_layer_is_config_plus_the_run_kit_override(tmp_path):
    assert H.effective_layer(kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 "))["layer"] == 9
    assert H.effective_layer(kit(tmp_path, M8, "", name="b"))["layer"] == 8
    e = H.effective_layer(kit(tmp_path, M9, "MAX_ROUTING_LAYER=M8 ", name="c"))
    assert e["layer"] == 8 and e["config"] == 9 and e["override"] == 8 and "runner make line" in e["source"]
    assert H.effective_layer(kit(tmp_path, M9, "MAX_ROUTING_LAYER=$X ", name="d"))["bad"]


def test_grt_0021_equal_to_the_effective_layer_is_no_finding(tmp_path):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    assert H.grt_layer_finding(k) is None


def test_grt_keeping_the_baked_layer_is_a_finding(tmp_path, capsys):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")                                              # the floorplan layer won: GRT-0021 reads M8
    f = H.write_finding(k)
    out = capsys.readouterr().out
    assert f["finding"] == "GRT-LAYER-MISMATCH" and f["effective"] == "M9" and f["grt_0021"] == "M8"
    assert "config.mk M8, make-line override M9" in f["why"], f["why"]
    assert out.startswith("OT_GRT_LAYER_FINDING GRT-LAYER-MISMATCH") and "first GRT-0021" in out
    rec = json.loads((Path(k) / H.FINDING_FILE).read_text())
    assert rec["schema"] == "opentallas.grt_layer_finding.v1" and rec["override"] == 9 and rec["config"] == 8


def test_the_first_grt_0021_is_the_one_compared(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8", "M9")                                        # a later pass says M9: the first (the one the stage started with) still counts
    assert H.grt_layer_finding(k)["grt_0021"] == "M8"


def test_no_log_no_stated_layer_or_a_log_without_the_line_say_the_right_thing(tmp_path):
    k = kit(tmp_path, M9, "")
    assert H.grt_layer_finding(k) is None and not (Path(k) / H.FINDING_FILE).exists()
    d = Path(k) / "run" / "logs" / "asap7" / "u" / "base"
    d.mkdir(parents=True)
    (d / "5_1_grt.log").write_text("[INFO GRT-0019] Found 1 clock nets.\n")
    assert H.grt_layer_finding(k)["finding"] == "GRT-LAYER-NO-LINE"
    k2 = kit(tmp_path, "# no layer\n", None, name="b")
    grt_log(k2, "M8")
    assert H.grt_layer_finding(k2) is None


def test_the_cli_always_exits_zero_even_with_a_finding_and_an_unreadable_kit(tmp_path):
    k = kit(tmp_path, M9, "")
    grt_log(k, "M8")
    for kitdir in (k, str(tmp_path / "nonexistent")):
        r = subprocess.run([sys.executable, "-I", str(HERE / "ot_m12_hold.py"), "grt-layer", kitdir], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
    assert "OT_GRT_LAYER_FINDING GRT-LAYER-MISMATCH" in subprocess.run([sys.executable, "-I", str(HERE / "ot_m12_hold.py"), "grt-layer", k], capture_output=True, text=True).stdout


def test_a_symlinked_finding_file_is_replaced_not_followed(tmp_path):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")
    victim = tmp_path / "victim.txt"
    victim.write_text("precious\n")
    os.symlink(victim, Path(k) / H.FINDING_FILE)
    assert H.write_finding(k)["finding"] == "GRT-LAYER-MISMATCH"
    assert victim.read_text() == "precious\n"                                      # the target is untouched
    assert not (Path(k) / H.FINDING_FILE).is_symlink() and json.loads((Path(k) / H.FINDING_FILE).read_text())["finding"] == "GRT-LAYER-MISMATCH"
    assert not list(Path(k).glob("GRT_LAYER_FINDING.json.tmp*"))
    # a clean run removes a symlinked finding by unlinking the link only
    grt_log(k, "M9")
    os.remove(Path(k) / H.FINDING_FILE)
    os.symlink(victim, Path(k) / H.FINDING_FILE)
    assert H.write_finding(k) is None and not os.path.lexists(Path(k) / H.FINDING_FILE) and victim.read_text() == "precious\n"


def test_a_planted_symlink_at_the_old_temp_name_is_never_written(tmp_path):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")
    victim = tmp_path / "victim2.txt"
    victim.write_text("precious\n")
    os.symlink(victim, Path(k) / ("%s.tmp%d" % (H.FINDING_FILE, os.getpid())))          # the name the old writer used
    assert H.write_finding(k)["finding"] == "GRT-LAYER-MISMATCH"
    assert victim.read_text() == "precious\n"
    assert [p.name for p in Path(k).glob("GRT_LAYER_FINDING.json.tmp*")] == [("%s.tmp%d" % (H.FINDING_FILE, os.getpid()))]       # only the planted link: ours was renamed away


def test_a_directory_at_the_finding_name_is_a_loud_write_error_not_a_lost_finding(tmp_path, capsys):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")
    (Path(k) / H.FINDING_FILE).mkdir()
    capsys.readouterr()
    f = H.write_finding(k)
    out = capsys.readouterr().out
    assert f and f["finding"] == "GRT-LAYER-MISMATCH" and "OT_GRT_LAYER_FINDING GRT-LAYER-MISMATCH" in out and "WRITE-ERROR" in out and "CHECK-ERROR" not in out, out
    assert not list(Path(k).glob("GRT_LAYER_FINDING.json.tmp*"))                          # the temp file was cleaned


def test_a_vanished_log_or_an_unstated_layer_is_not_a_clean_run_and_keeps_the_finding(tmp_path, capsys):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")
    assert H.write_finding(k)
    (Path(k) / "run" / "logs" / "asap7" / "u" / "base" / "5_1_grt.log").unlink()           # the log vanished
    assert H.write_finding(k) is None and (Path(k) / H.FINDING_FILE).exists()
    grt_log(k, "M8")
    (Path(k) / "config.mk").write_text("# no layer\n")
    (Path(k) / "run_kit.sh").write_text(HEAD + make_line(""))                               # nothing stated any more
    assert H.write_finding(k) is None and (Path(k) / H.FINDING_FILE).exists()
    (Path(k) / "run_kit.sh").write_text(HEAD + make_line("MAX_ROUTING_LAYER=$X "))         # unreadable
    assert H.write_finding(k)["finding"] == "GRT-LAYER-UNREADABLE"                          # an unreadable layer is itself a finding, never 'clean'
    assert json.loads((Path(k) / H.FINDING_FILE).read_text())["finding"] == "GRT-LAYER-UNREADABLE"


def test_a_clean_run_with_no_finding_file_prints_nothing(tmp_path, capsys):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    capsys.readouterr()
    assert H.write_finding(k) is None
    assert capsys.readouterr().out == "" and not (Path(k) / H.FINDING_FILE).exists()
    r = subprocess.run([sys.executable, "-I", str(HERE / "ot_m12_hold.py"), "grt-layer", k], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout == "" and r.stderr == ""


def test_a_crash_inside_the_check_is_a_printed_error_not_an_exception(monkeypatch, capsys):
    def boom(_k):
        raise RuntimeError("boom")
    monkeypatch.setattr(H, "grt_layer_finding", boom)
    assert H.write_finding("/x") is None
    assert "OT_GRT_LAYER_FINDING CHECK-ERROR RuntimeError: boom" in capsys.readouterr().out


# ---- the sign-off gate and the resume preflight use the same effective layer
def test_legacy_gate_accepts_a_real_m9_router_layer_on_a_config_m8_kit_with_the_override(tmp_path):
    import legacy_gate
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    r = legacy_gate.grt_layer_check(k)
    assert r["grt"] == "M9" and r["config"] == "M9", r


def test_legacy_gate_still_fails_a_router_layer_that_differs_and_fails_closed(tmp_path):
    import legacy_gate
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")
    with pytest.raises(ValueError, match=r"run_kit.sh\) MAX_ROUTING_LAYER M9"):
        legacy_gate.grt_layer_check(k)
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=$X ", name="b")
    grt_log(k, "M8")
    with pytest.raises(ValueError, match="cannot be read"):
        legacy_gate.grt_layer_check(k)


def test_legacy_gate_without_an_override_is_unchanged(tmp_path):
    import legacy_gate
    k = kit(tmp_path, M8, "")
    grt_log(k, "M8")
    assert legacy_gate.grt_layer_check(k)["config"] == "M8"
    grt_log(k, "M9")
    with pytest.raises(ValueError):
        legacy_gate.grt_layer_check(k)


def test_the_resume_preflight_reaches_the_same_function(tmp_path):
    sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
    import ot_run_preflight as P
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    assert P.check_drt_legacy(k) == []
    grt_log(k, "M8")
    assert P.check_drt_legacy(k) and "run_kit.sh) MAX_ROUTING_LAYER M9" in P.check_drt_legacy(k)[0]


# ---- wiring
def test_the_stage_runs_the_check_after_a_successful_grt_and_the_kit_carries_the_file():
    sh = (HERE.parents[1] / "physical" / "common_flow" / "grt183_make.sh").read_text()
    line = next(ln for ln in sh.splitlines() if "ot_m12_hold.py\" grt-layer \"$W\"" in ln)
    assert line.startswith('[ "$rc" != 0 ] || {') and "; else echo" in line and "fi; exit 0; }" in line and "OT_GRT_LAYER_CHECK NOT-RUN" in line, line
    assert "ot_m12_hold.py" in (HERE.parents[0] / "die_plan" / "core_flow.py").read_text()


# ---- follow-ups after #185 (F1 consumer, stale finding, F3 gate/flag agree, F4 inert guards)
NOLAYER = "# no layer here\n"


def test_a_clean_rerun_removes_the_stale_finding_file(tmp_path, capsys):
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M8")
    assert H.write_finding(k) and (Path(k) / H.FINDING_FILE).exists()
    grt_log(k, "M9")                                              # the M9 re-run is clean
    capsys.readouterr()
    assert H.write_finding(k) is None and not (Path(k) / H.FINDING_FILE).exists()


def test_a_kit_with_no_config_layer_but_a_runner_override_is_judged_alike_by_gate_and_flag(tmp_path):
    import legacy_gate
    k = kit(tmp_path, NOLAYER, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    assert legacy_gate.grt_layer_check(k)["grt"] == "M9" and H.grt_layer_finding(k) is None
    grt_log(k, "M8")
    with pytest.raises(ValueError):
        legacy_gate.grt_layer_check(k)
    f = H.grt_layer_finding(k)
    assert f["finding"] == "GRT-LAYER-MISMATCH" and "config.mk unset" in f["why"] and "Munset" not in f["why"], f["why"]


def test_a_kit_that_states_no_layer_anywhere_is_not_compared_by_either(tmp_path):
    import legacy_gate
    k = kit(tmp_path, NOLAYER, "")
    grt_log(k, "M8")
    assert legacy_gate.grt_layer_check(k) is None and H.grt_layer_finding(k) is None


def test_an_unreadable_override_with_a_log_is_the_unreadable_finding(tmp_path):
    k = kit(tmp_path, M9, "MAX_ROUTING_LAYER=$ML ")
    grt_log(k, "M8", "M9")
    f = H.grt_layer_finding(k)
    assert f["finding"] == "GRT-LAYER-UNREADABLE" and "cannot be read" in f["why"] and f["grt_0021"] == "M8", f
    k2 = kit(tmp_path, M9, "MAX_ROUTING_LAYER=$ML ", name="nolog")
    assert H.grt_layer_finding(k2) is None                        # no GRT log yet: nothing to flag


def test_a_generated_kit_really_carries_a_working_ot_m12_hold(tmp_path):
    import core_flow
    kd = tmp_path / "gen"
    kd.mkdir()
    core_flow.stage_grt183(kd)
    shipped = kd / "ot_m12_hold.py"
    assert shipped.is_file() and shipped.read_text() == (HERE / "ot_m12_hold.py").read_text()
    k = kit(tmp_path, M9, "MAX_ROUTING_LAYER=M9 ", name="run")
    grt_log(k, "M8")
    r = subprocess.run([sys.executable, "-I", str(shipped), "grt-layer", k], capture_output=True, text=True)
    assert r.returncode == 0 and "OT_GRT_LAYER_FINDING GRT-LAYER-MISMATCH" in r.stdout, (r.stdout, r.stderr)


def test_an_advisory_does_not_change_the_preflight_verdict(tmp_path, capsys):
    sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
    import ot_run_preflight as P
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    (Path(k) / H.FINDING_FILE).write_text(json.dumps({"finding": "GRT-LAYER-MISMATCH", "why": "old"}))
    capsys.readouterr()
    assert P.main(["--kit", k]) == 0
    out = capsys.readouterr().out
    assert "OT-RUN-PREFLIGHT ADVISORY GRT-LAYER-FINDING GRT-LAYER-MISMATCH: old" in out and out.rstrip().endswith("OT-RUN-PREFLIGHT OK"), out


def test_the_preflight_consumes_the_finding_loudly_and_never_refuses_for_it(tmp_path, capsys):
    sys.path.insert(0, str(HERE.parents[0] / "autopilot"))
    import ot_run_preflight as P
    k = kit(tmp_path, M8, "MAX_ROUTING_LAYER=M9 ")
    grt_log(k, "M9")
    assert P.main(["--kit", k]) == 0 and "ADVISORY" not in capsys.readouterr().out
    grt_log(k, "M8")
    H.write_finding(k)
    capsys.readouterr()
    assert P.grt_layer_finding_advisories(k)[0].startswith("ADVISORY GRT-LAYER-FINDING GRT-LAYER-MISMATCH")
    (Path(k) / H.FINDING_FILE).write_text("{not json")
    assert "unreadable" in P.grt_layer_finding_advisories(k)[0]
    (Path(k) / H.FINDING_FILE).unlink()
    assert P.grt_layer_finding_advisories(k) == [] and P.grt_layer_finding_advisories(None) == []
