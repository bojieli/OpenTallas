"""GRT-FLOW-FIX 12-18: follow-ups of the post-merge review of #194 / #196.  (1) every export that gets no GRT-layer row says why in one 'GRT-LAYER NOT-CHECKED' line; (2) the end-of-GRT
check's timeout is sized from the size of 6_final.odb and a failed / timed-out check is a printed line; (3) the two race guards of the kit-side record, tested deterministically.
    python3 -m pytest -q tools/autopilot/test_grt_layer_followup_1218.py"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
sys.path.insert(0, str(HERE.parent / "fleet"))
import auto_export as AE  # noqa: E402
import ot_m12_hold as H  # noqa: E402
from test_auto_export_foreign_local_odb_1129 import probe_unit  # noqa: E402
from test_grt_layer_table_1217 import M9, OLD, SHA, checked_kit, grt_log, routed_kit, set_config  # noqa: E402

MAKE = HERE.parents[1] / "physical" / "common_flow" / "grt183_make.sh"


def test_every_unattached_export_says_why_in_one_not_checked_line(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_GRT_LAYER_TABLE", str(tmp_path / "t.tsv"))
    # (a) the wrapped make stopped at GRT: no 6_final.odb existed when the check ran, so no record exists
    so, odb, kit = routed_kit(tmp_path / "a")
    grt_log(kit, "M9", OLD)
    parked = odb.with_suffix(".parked")
    odb.rename(parked)
    H.write_finding(kit)
    parked.rename(odb)
    u = probe_unit(tmp_path / "a", so)
    assert "grt_layer" not in u and "the check ran before 6_final.odb existed" in u["grt_layer_not_checked"], u
    capsys.readouterr()
    assert AE.grt_layer_row("S81", "unit_a", SHA, u) is False
    out = capsys.readouterr().out
    assert "GRT-LAYER NOT-CHECKED S81/unit_a: no row (a missing row means not checked, never clean)" in out and "the check ran before 6_final.odb existed" in out, out
    # (b) 6_final.odb replaced after the check
    so, odb, kit = checked_kit(tmp_path, "M9", "b")
    odb.write_bytes(b"R" * (2 << 20))
    rec = json.loads(so.read_text())
    rec["inputs"]["odb_sha256"] = hashlib.sha256(odb.read_bytes()).hexdigest()
    so.write_text(json.dumps(rec))
    assert "does not match the exported database or the log" in probe_unit(tmp_path / "b", so)["grt_layer_not_checked"]
    # (c) a copy that did not preserve mtimes
    so, odb, kit = checked_kit(tmp_path, "M9", "c")
    os.utime(kit / "run/logs/asap7/u/base/5_1_grt.log", (OLD + 77, OLD + 77))
    assert "mtimes not preserved by a copy" in probe_unit(tmp_path / "c", so)["grt_layer_not_checked"]
    # (d) a config edited after the check
    so, odb, kit = checked_kit(tmp_path, "M9", "d")
    set_config(kit, M9 + "# edited later\n")
    os.utime(kit / "config.mk", (OLD + 500, OLD + 500))
    assert "differ from the compared run or are newer" in probe_unit(tmp_path / "d", so)["grt_layer_not_checked"]


def test_a_checked_export_has_no_reason_and_no_extra_line(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_GRT_LAYER_TABLE", str(tmp_path / "t.tsv"))
    so, odb, kit = checked_kit(tmp_path, "M8", "ok")
    u = probe_unit(tmp_path / "ok", so)
    assert "grt_layer_not_checked" not in u and u["grt_layer"]["finding"] == "GRT-LAYER-MISMATCH"
    capsys.readouterr()
    assert AE.grt_layer_row("S81", "unit_ok", SHA, u) is True and "NOT-CHECKED" not in capsys.readouterr().out


def test_the_log_race_guard_drops_the_record_when_the_log_changes_while_it_is_hashed(tmp_path, monkeypatch):
    so, odb, kit = routed_kit(tmp_path / "race")
    log = grt_log(kit, "M9", OLD)
    real = H._file_sha
    state = {"n": 0}

    def racing(path):
        d = real(path)
        state["n"] += path.endswith("5_1_grt.log")
        if state["n"] == 1 and path.endswith("5_1_grt.log"):          # the first snapshot has just hashed the log: a second GRT run rewrites it
            log.write_text("[INFO GRT-0021] Max routing layer: M8\n")
            os.utime(log, (OLD + 9, OLD + 9))
        return d
    monkeypatch.setattr(H, "_file_sha", racing)
    assert H.grt_layer_checked(kit) is None
    monkeypatch.setattr(H, "_file_sha", real)
    log.write_text("[INFO GRT-0021] Max routing layer: M9\n")
    os.utime(log, (OLD, OLD))
    assert H.grt_layer_checked(kit) is not None                       # the same kit without the race: a record


def test_the_database_race_guard_drops_the_sha_when_6_final_changes_while_it_is_hashed(tmp_path, monkeypatch):
    so, odb, kit = routed_kit(tmp_path / "race2")
    grt_log(kit, "M9", OLD)
    real = H._file_sha

    def racing(path):
        d = real(path)
        if path.endswith("6_final.odb"):
            odb.write_bytes(b"Z" * (2 << 20))                         # replaced after its bytes were hashed
        return d
    monkeypatch.setattr(H, "_file_sha", racing)
    rec = H.grt_layer_checked(kit)
    assert rec is None or "final_odb_sha256" not in rec, rec


def wrapper_env(tmp_path, size):
    w, sd = tmp_path / "w", tmp_path / "sd"
    for d in (w, sd):
        d.mkdir()
    shutil.copy(HERE.parent / "fleet" / "ot_m12_hold.py", w / "ot_m12_hold.py")
    (w / "config.mk").write_text(M9)
    (sd / "global_route.tcl").write_text("source_step_tcl PRE GLOBAL_ROUTE\nset_propagated_clock [all_clocks]\n")
    (sd / "detail_route.tcl").write_text("set x 1\n")
    (w / "grt183_resume.tcl").write_text("# hook\n")
    big = w / "run" / "results" / "asap7" / "u" / "base" / "6_final.odb"
    big.parent.mkdir(parents=True)
    if size:
        with open(big, "wb") as fh:
            fh.truncate(size)                                         # sparse: only the size matters for the timeout
    fake = tmp_path / "bin"
    fake.mkdir()
    (fake / "timeout").write_text('#!/bin/bash\necho "TIMEOUT-ARG $1" >> "$FAKE_LOG"\n[ -n "$FAKE_RC" ] && exit "$FAKE_RC"\nshift\nexec "$@"\n')
    (fake / "timeout").chmod(0o755)
    return dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(sd), PATH="%s:%s" % (fake, os.environ["PATH"]), FAKE_LOG=str(tmp_path / "log.txt"))


def run_make(env, **extra):
    return subprocess.run(["bash", str(MAKE), "true"], capture_output=True, text=True, env=dict(env, **extra), timeout=120)


def test_the_check_timeout_is_sized_from_the_database(tmp_path):
    env = wrapper_env(tmp_path, 4_000_000_000)
    r = run_make(env)
    assert r.returncode == 0 and "TIMEOUT-ARG 260" in (tmp_path / "log.txt").read_text()      # 60 + 4e9 / 2e7 = 260 s, not the old fixed 60


def test_a_timed_out_or_failed_check_is_a_printed_line_not_silence(tmp_path):
    env = wrapper_env(tmp_path, 4_000_000_000)
    r = run_make(env, FAKE_RC="124")
    assert r.returncode == 0 and "OT_GRT_LAYER_CHECK NOT-RUN: the check ended with rc 124 (timeout after 260s" in r.stdout and "no record is written" in r.stdout, r.stdout
    r = run_make(env, FAKE_RC="3")
    assert "OT_GRT_LAYER_CHECK NOT-RUN: the check ended with rc 3" in r.stdout and "timeout after" not in r.stdout


def test_no_database_yet_uses_the_floor_timeout_and_a_clean_check_prints_nothing(tmp_path):
    env = wrapper_env(tmp_path, 0)
    r = run_make(env)
    assert "TIMEOUT-ARG 60" in (tmp_path / "log.txt").read_text() and "OT_GRT_LAYER_CHECK" not in r.stdout
