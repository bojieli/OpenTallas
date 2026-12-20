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
    assert "grt_layer" not in u and "6_final.odb did not exist when the check ran" in u["grt_layer_not_checked"], u
    capsys.readouterr()
    assert AE.grt_layer_row("S81", "unit_a", SHA, u) is False
    out = capsys.readouterr().out
    assert "GRT-LAYER NOT-CHECKED S81/unit_a: no row (a missing row means not checked, never clean)" in out and "6_final.odb did not exist when the check ran" in out, out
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
    assert r.returncode == 0 and "OT_GRT_LAYER_CHECK NOT-RUN: the check ended with rc 124 (timeout after 260s" in r.stdout and "capped at 1800 s" in r.stdout and "no record is written" in r.stdout, r.stdout
    r = run_make(env, FAKE_RC="3")
    assert "OT_GRT_LAYER_CHECK NOT-RUN: the check ended with rc 3" in r.stdout and "timeout after" not in r.stdout


def test_no_database_yet_uses_the_floor_timeout_and_a_clean_check_prints_nothing(tmp_path):
    env = wrapper_env(tmp_path, 0)
    r = run_make(env)
    assert "TIMEOUT-ARG 60" in (tmp_path / "log.txt").read_text() and "OT_GRT_LAYER_CHECK" not in r.stdout


# ---- the reason layer: one distinct reason per cause (review of #243)
def reason(tmp, name, mutate):
    so, odb, kit = checked_kit(tmp, "M9", name)
    mutate(so, odb, kit)
    return probe_unit(tmp / name, so).get("grt_layer_not_checked")


def test_each_cause_has_its_own_reason(tmp_path):
    log = lambda kit: kit / "run/logs/asap7/u/base/5_1_grt.log"

    def no_record(so, odb, kit):
        (kit / H.CHECKED_FILE).unlink()

    def symlinked_record(so, odb, kit):
        real = kit.parent / "real.json"
        real.write_text((kit / H.CHECKED_FILE).read_text())
        (kit / H.CHECKED_FILE).unlink()
        (kit / H.CHECKED_FILE).symlink_to(real)

    def wrong_shape(so, odb, kit):
        moved = kit / "elsewhere" / "6_final.odb"
        moved.parent.mkdir()
        odb.rename(moved)
        rec = json.loads(so.read_text())
        rec["inputs"]["odb"] = str(moved)
        so.write_text(json.dumps(rec))

    def two_logs(so, odb, kit):
        extra = kit / "run/logs/asap7/other/base/5_1_grt.log"
        extra.parent.mkdir(parents=True)
        extra.write_text("x\n")

    def symlinked_log(so, odb, kit):
        real = kit.parent / "reallog"
        real.write_text(log(kit).read_text())
        os.utime(real, (OLD, OLD))
        log(kit).unlink()
        log(kit).symlink_to(real)

    def db_older_than_log(so, odb, kit):
        H.write_finding(kit)                                  # re-check with a database older than the log
        t = log(kit).stat().st_mtime - 50
        os.utime(odb, (t, t))
        H.write_finding(kit)

    def db_symlink(so, odb, kit):
        real = kit.parent / "realodb"
        odb.rename(real)
        odb.symlink_to(real)
        H.write_finding(kit)

    def unreadable(so, odb, kit):
        (kit / H.CHECKED_FILE).write_text("{not json")

    cases = {
        "no_record": (no_record, "the kit has no GRT_LAYER_CHECKED.json"),
        "symlinked_record": (symlinked_record, "GRT_LAYER_CHECKED.json is a symlink"),
        "wrong_shape": (wrong_shape, "is not run/results/asap7/<design>/base/6_final.odb"),
        "two_logs": (two_logs, "not have exactly one 5_1_grt.log"),
        "symlinked_log": (symlinked_log, "the GRT log is reached through a symlink"),
        "db_older_than_log": (db_older_than_log, "the check recorded no database hash: 6_final.odb is older than the GRT log"),
        "db_symlink": (db_symlink, "the exported database is reached through a symlink"),
        "unreadable": (unreadable, "the check record could not be read"),
    }
    seen = {}
    for name, (fn, want) in cases.items():
        seen[name] = reason(tmp_path, name, fn)
        assert seen[name] and want in seen[name], (name, seen[name])
    assert len(set(seen.values())) == len(seen)                # every cause has a reason of its own
    assert not any("stopped at GRT" in v for k, v in seen.items() if k != "db_missing")


def test_changed_while_hashed_and_a_record_without_a_kit(tmp_path, monkeypatch, capsys):
    so, odb, kit = routed_kit(tmp_path / "w")
    grt_log(kit, "M9", OLD)
    real = H._file_sha

    def racing(path):
        d = real(path)
        if path.endswith("6_final.odb"):
            odb.write_bytes(b"Z" * (2 << 20))
        return d
    monkeypatch.setattr(H, "_file_sha", racing)
    H.write_finding(kit)
    monkeypatch.setattr(H, "_file_sha", real)
    rec = json.loads((kit / H.CHECKED_FILE).read_text())
    assert "final_odb_sha256" not in rec and rec["final_odb_why"] == "6_final.odb changed while it was hashed"
    capsys.readouterr()
    assert AE.grt_layer_row("S81", "u_nokit", SHA, {}) is False
    out = capsys.readouterr().out
    assert "GRT-LAYER NOT-CHECKED S81/u_nokit: no row" in out and "no reason carried (a record from a probe older than the reason field)" in out
    so2, odb2, kit2 = checked_kit(tmp_path, "M9", "nk")
    rec2 = json.loads(so2.read_text())
    del rec2["inputs"]["kit"]
    so2.write_text(json.dumps(rec2))
    assert probe_unit(tmp_path / "nk", so2)["grt_layer_not_checked"] == "no kit or no odb sha256 in the record"
    # the kit-side reason for a symlinked database is recorded by the check itself
    so3, odb3, kit3 = checked_kit(tmp_path, "M9", "ks")
    real = kit3.parent / "realodb"
    odb3.rename(real)
    odb3.symlink_to(real)
    H.write_finding(kit3)
    assert json.loads((kit3 / H.CHECKED_FILE).read_text())["final_odb_why"] == "6_final.odb is a symlink"


def timeout_env(tmp_path, size=0):
    from test_grt_layer_followup_1218 import wrapper_env as _w
    return _w(tmp_path, size)


def test_the_timeout_is_capped_and_a_stat_failure_is_quiet(tmp_path):
    env = wrapper_env(tmp_path, 1_000_000_000_000)             # a sparse 1 TB file
    r = run_make(env)
    assert "TIMEOUT-ARG 1800" in (tmp_path / "log.txt").read_text() and "syntax error" not in r.stderr and "arithmetic" not in r.stderr
    # a database whose stat fails (it vanishes between the test and the stat): the floor, no bash error
    t2 = tmp_path / "two"
    t2.mkdir()
    env2 = wrapper_env(t2, 4_000_000_000)
    fake = t2 / "bin"
    (fake / "stat").write_text("#!/bin/bash\nexit 1\n")
    (fake / "stat").chmod(0o755)
    r = run_make(env2)
    assert "TIMEOUT-ARG 60" in (t2 / "log.txt").read_text() and "syntax error" not in r.stderr and "arithmetic" not in r.stderr


def test_the_stderr_file_is_written_and_a_symlink_or_directory_at_the_old_name_is_harmless(tmp_path):
    env = wrapper_env(tmp_path, 0)
    w = Path(env["OT_GRT183_WORK"])
    victim = tmp_path / "victim.txt"
    victim.write_text("precious\n")
    (w / "grt_layer_check.err").symlink_to(victim)             # the old fixed name, planted as a symlink
    (w / "ot_m12_hold.py").write_text("import sys\nsys.stderr.write('boom from the check')\nsys.exit(1)\n")
    r = run_make(env)
    assert victim.read_text() == "precious\n"
    errs = [p for p in w.glob("grt_layer_check.err.*")]
    assert len(errs) == 1 and "boom from the check" in errs[0].read_text()
    assert "(stderr in %s)" % errs[0] in r.stdout and "OT_GRT_LAYER_CHECK NOT-RUN: the check ended with rc 1" in r.stdout
    t2 = tmp_path / "dir"
    t2.mkdir()
    env2 = wrapper_env(t2, 0)
    (Path(env2["OT_GRT183_WORK"]) / "grt_layer_check.err").mkdir()                 # a directory at the old name does not skip the check
    r = run_make(env2)
    assert "TIMEOUT-ARG" in (t2 / "log.txt").read_text()
