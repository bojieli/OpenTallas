"""P9 (COORD 12-19): an M10 / M11 exception row cites an M9 GRT failure; the cite is bound to what the M9 RUN recorded, not to a file mtime (a `touch` defeated the mtime
rule).  grt183_make.sh -- the make chain's own wrapper, run for real here with a fake make -- writes <kit>/grt_run_receipt.json when a make chain starts.  Round 2 (review of
#368): FIRST WRITER WINS (a later invocation never replaces it; it appends what it saw to `later`), no receipt for a command that is not a make chain, `floorplan_present`
says whether the placement could already have been consumed, and the WRITER refuses a missing receipt when the kit carries the new wrapper (rm no longer reopens the
mtime rule).  m11_exception.py checks: schema v2 with every field, M9, a make chain, floorplan_present false, first sha == the placement now, no later entry with another sha,
cited log not older than written_utc.  Waiver path included.
    python3 -m pytest -q tools/die_plan/test_m9_run_receipt.py"""
import calendar
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

import pytest

import test_grt183_kit as G
import test_m11_exception as T
from test_m11_exception import env, hub, stopped  # noqa: F401  (fixtures prov, the waiver test and the cancel-cite test build on)
from test_m11_exception_provisional import NEW, addp, prov, refused, strike  # noqa: F401  (prov is a fixture)


def run_grt(m9, tmp_path, *args):
    """the wrapper, for real, in the M9 kit directory (fake make); args default to a `grt` make chain"""
    s = tmp_path / "scripts"
    s.mkdir(exist_ok=True)
    (s / "global_route.tcl").write_text(G.GRT)
    (m9 / "grt183_resume.tcl").write_text("# hook\n")
    f = tmp_path / "fake_make.sh"
    f.write_text("#!/bin/bash\nexit 0\n")
    e = dict(os.environ, OT_GRT183_WORK=str(m9), OT_GRT183_SCRIPTS=str(s))
    return subprocess.run(["bash", str(G.W), "bash", str(f), *(args or ("grt",))], env=e, capture_output=True, text=True)


def run_cmd(m9, tmp_path, *cmd):
    """the wrapper with an arbitrary command (no make in it)"""
    s = tmp_path / "scripts"
    s.mkdir(exist_ok=True)
    (s / "global_route.tcl").write_text(G.GRT)
    e = dict(os.environ, OT_GRT183_WORK=str(m9), OT_GRT183_SCRIPTS=str(s))
    return subprocess.run(["bash", str(G.W), *cmd], env=e, capture_output=True, text=True)


def receipt(m9):
    return json.loads((m9 / "grt_run_receipt.json").read_text())


def set_log_after_receipt(m9, plus=10):
    """the cited M9 log is written by the stage, i.e. after the receipt's written_utc"""
    t = calendar.timegm(time.strptime(receipt(m9)["written_utc"], "%Y-%m-%dT%H:%M:%SZ")) + plus
    os.utime(m9 / T.GRT9, (t, t))


def new_wrapper_kit(m9):
    """core_flow copies grt183_make.sh into every kit: this kit has the receipt-writing one"""
    shutil.copy(G.W, m9 / "grt183_make.sh")


def edit_both(m11, m9):
    """append a comment to macro_place.tcl in BOTH kits, mtimes put back (touch -d): the mtime rule cannot see it"""
    for k in (m11, m9):
        with open(k / "macro_place.tcl", "ab") as fh:
            fh.write(b"# nudge\n")
        os.utime(k / "macro_place.tcl", (1_000_000, 1_000_000))


def ready(prov, tmp_path):
    root, m11, m9, exc = prov
    new_wrapper_kit(m9)
    p = run_grt(m9, tmp_path)
    assert p.returncode == 0, p.stdout + p.stderr
    set_log_after_receipt(m9)
    return root, m11, m9, exc


def test_the_wrapper_writes_the_receipt_when_a_make_chain_starts(prov, tmp_path):
    root, m11, m9, exc = prov
    p = run_grt(m9, tmp_path)
    assert p.returncode == 0 and "OT_GRT_RECEIPT written sha256=" in p.stdout, p.stdout + p.stderr         # run_grt.log shows it
    r = receipt(m9)
    assert r["schema"] == "opentallas.grt_run_receipt.v2" and r["by"] == "grt183_make.sh" and r["max_routing_layer"] == "M9" and r["later"] == []
    assert r["macro_place_sha256"] == hashlib.sha256((m9 / "macro_place.tcl").read_bytes()).hexdigest() and r["macro_place_file"] == "macro_place.tcl"
    assert r["floorplan_present"] is False and "make" in r["cmd"]
    assert not (m9 / ".grt_run_receipt.json.tmp").exists()


def test_a_command_that_is_not_a_make_chain_writes_nothing(prov, tmp_path):
    """review blocker: `bash grt183_make.sh true` rewrote the receipt with the edited sha"""
    root, m11, m9, exc = prov
    assert run_cmd(m9, tmp_path, "true").returncode == 0
    assert not (m9 / "grt_run_receipt.json").exists()
    assert run_cmd(m9, tmp_path, "print-x").returncode in (0, 127) and not (m9 / "grt_run_receipt.json").exists()


def test_first_writer_wins_a_true_invocation_after_an_edit_changes_nothing(prov, tmp_path, capsys):
    root, m11, m9, exc = ready(prov, tmp_path)
    first = (m9 / "grt_run_receipt.json").read_bytes()
    edit_both(m11, m9)
    assert run_cmd(m9, tmp_path, "true").returncode == 0
    assert (m9 / "grt_run_receipt.json").read_bytes() == first                                              # untouched
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))


def test_a_grt_only_rerun_after_an_edit_is_recorded_and_refused(prov, tmp_path, capsys):
    """review: the placement is consumed at floorplan; re-running only the GRT stage after an edit must mismatch, not re-bless the edit"""
    root, m11, m9, exc = ready(prov, tmp_path)
    first_sha = receipt(m9)["macro_place_sha256"]
    edit_both(m11, m9)
    p = run_grt(m9, tmp_path)                                                                               # a later make chain on the edited file
    assert "kept first sha256=%s; placement CHANGED" % first_sha in p.stdout
    r = receipt(m9)
    assert r["macro_place_sha256"] == first_sha and len(r["later"]) == 1 and r["later"][0]["macro_place_sha256"] != first_sha
    set_log_after_receipt(m9, 100)                                                                          # a genuinely newer log
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "GRT run receipt says the run routed" in err                                                     # the first sha is not the file any more


def test_a_rerun_on_an_unchanged_placement_adds_nothing(prov, tmp_path, capsys):
    root, m11, m9, exc = ready(prov, tmp_path)
    first = (m9 / "grt_run_receipt.json").read_bytes()
    p = run_grt(m9, tmp_path)
    assert "OT_GRT_RECEIPT" not in p.stdout and (m9 / "grt_run_receipt.json").read_bytes() == first
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def test_a_resume_receipt_after_the_floorplan_exists_proves_nothing(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    new_wrapper_kit(m9)
    res = m9 / "run" / "results" / "asap7" / "dp_x" / "base"
    res.mkdir(parents=True)
    (res / "2_floorplan.odb").write_text("fp")                                                              # an earlier run already floorplanned
    run_grt(m9, tmp_path)
    assert receipt(m9)["floorplan_present"] is True
    set_log_after_receipt(m9)
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "after the floorplan already existed" in err


# ---- one build of the SAME placement (KV-PVPC 12-19): the M9 cite must have routed the M11 kit's own placed database ------------------------------------
def full_add(root, m9, exc, capsys=None):
    """a full (non-provisional) row for an M11 kit that has run, against the M9 kit"""
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    return ran, T.add(ran, m9, exc)


def cts(kit):
    return kit / "run" / "results" / "asap7" / ("dp_" + kit.name) / "base" / "4_cts.odb"


def test_a_pair_that_routed_the_same_placed_database_is_accepted_and_the_row_says_so(prov, capsys):
    root, m11, m9, exc = prov
    ran, rc = full_add(root, m9, exc)
    assert rc == 0, capsys.readouterr().err
    row = exc.read_text().splitlines()[-1]
    assert "same base 4_cts.odb sha256 %s" % hashlib.sha256(cts(ran).read_bytes()).hexdigest() in row


def test_a_full_m9_build_of_another_floorplan_is_refused(prov, capsys):
    """v4n o11c vs m9pair7: the same macro placement and density, but another floorplan/CTS build: 4_cts.odb differs"""
    root, m11, m9, exc = prov
    cts(m9).write_bytes(b"another build\n")
    os.utime(cts(m9), (1_500_000, 1_500_000))
    before = exc.read_bytes()
    ran, rc = full_add(root, m9, exc)
    err = refused(capsys, "M9-PAIR", rc)
    assert "not the M11 kit's" in err and "route-only M9 GRT run" in err and exc.read_bytes() == before


@pytest.mark.parametrize("which", ["m9", "m11"])
def test_a_missing_placed_database_cannot_show_the_same_build(prov, capsys, which):
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    (cts(m9) if which == "m9" else cts(ran)).unlink()
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", T.add(ran, m9, exc))
    assert "no placed database" in err and exc.read_bytes() == before


def test_a_placed_database_newer_than_the_cited_log_is_refused(prov, capsys):
    """a log cannot have read a database written after it (the db copied into the M9 kit after its failure)"""
    root, m11, m9, exc = prov
    os.utime(cts(m9), (3_000_000, 3_000_000))                                                       # the cited M9 log is at 2,000,000
    ran, rc = full_add(root, m9, exc)
    assert "is newer than the cited log" in refused(capsys, "M9-PAIR", rc)


def test_a_route_only_resume_receipt_on_the_same_database_is_accepted_but_not_on_another(prov, tmp_path, capsys):
    """the M9 run that proves 'same placement' is a GRT-only re-run on the M11 kit's database: its receipt is a resume (floorplan_present true).  The provisional/
    no-database rule still refuses it; the same-base rule accepts it only with an equal database"""
    root, m11, m9, exc = prov
    new_wrapper_kit(m9)
    res = m9 / "run" / "results" / "asap7" / "dp_x" / "base"
    res.mkdir(parents=True)
    (res / "2_floorplan.odb").write_text("fp")
    os.utime(res / "2_floorplan.odb", (1_400_000, 1_400_000))  # prior to the GRT-only resume
    run_grt(m9, tmp_path)
    assert receipt(m9)["floorplan_present"] is True
    set_log_after_receipt(m9)
    os.utime(cts(m9), (1_500_000, 1_500_000))
    ran, rc = full_add(root, m9, exc)
    assert rc == 0, capsys.readouterr().err
    assert "m9 run receipt sha256" in exc.read_text().splitlines()[-1]


def test_a_resume_receipt_on_another_database_stays_refused(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    new_wrapper_kit(m9)
    res = m9 / "run" / "results" / "asap7" / "dp_x" / "base"
    res.mkdir(parents=True)
    (res / "2_floorplan.odb").write_text("fp")
    run_grt(m9, tmp_path)
    set_log_after_receipt(m9)
    cts(m9).write_bytes(b"another build\n")
    os.utime(cts(m9), (1_500_000, 1_500_000))
    ran, rc = full_add(root, m9, exc)
    assert "not the M11 kit's" in refused(capsys, "M9-PAIR", rc)


# ---- same GRT settings (R86 P20, the t7 case: M9 ran 10 congestion iterations, the M11 kit 15) -------------------------------------------------------
def set_iters(kit, text_edit):
    log = kit / "run/logs/asap7/dp_x/base/5_1_grt.log"
    text = log.read_text()
    log.write_text(text_edit(text))
    os.utime(log, (2_000_000, 2_000_000))


def with_iters(n):
    return lambda t: t.replace("-congestion_iterations 30", "-congestion_iterations %d" % n)


def without_iters(t):
    return t.replace(" -congestion_iterations 30", "")


def test_the_same_database_with_other_congestion_iterations_is_refused(prov, capsys):
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    set_iters(m9, with_iters(10))
    set_iters(ran, with_iters(15))
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", T.add(ran, m9, exc))
    assert "-congestion_iterations 10" in err and "used 15" in err and "Re-run the M9 GRT with -congestion_iterations 15" in err and exc.read_bytes() == before


def test_equal_iteration_counts_pass_and_the_row_says_so(prov, capsys):
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    set_iters(m9, with_iters(15))
    set_iters(ran, with_iters(15))
    assert T.add(ran, m9, exc) == 0, capsys.readouterr().err
    assert "same congestion iterations 15" in exc.read_text().splitlines()[-1]


def test_a_command_line_without_the_option_means_the_openroad_default(prov, capsys):
    """no -congestion_iterations on the global_route line = 30: equal to an explicit 30, different from 15"""
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    set_iters(m9, without_iters)
    assert T.add(ran, m9, exc) == 0, capsys.readouterr().err                       # 30 (default) vs 30 (explicit)
    root2 = root / "second"
    root2.mkdir()
    ran2 = T.make_kit(root2, "c1x_t6.m11p", (T.FIX / "m11_config.mk").read_text())
    set_iters(ran2, with_iters(15))
    assert "used 15" in refused(capsys, "M9-PAIR", T.add(ran2, m9, exc))


def test_the_last_global_route_line_of_a_log_decides(prov, capsys):
    """a clock-only pass precedes the signal pass: its -congestion_iterations is not the signal run's"""
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    set_iters(m9, lambda t: "\n".join(["global_route -congestion_iterations 5 -verbose"] + t.split("\n")[1:]))          # an earlier line (replaces line 1): ignored
    assert T.add(ran, m9, exc) == 0, capsys.readouterr().err


def test_a_log_that_does_not_show_its_iterations_fails_closed(prov, capsys):
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    set_iters(m9, lambda t: t.replace("\nglobal_route ", "\nxglobal_route "))                  # same line count: the cited line stays in place
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", T.add(ran, m9, exc))
    assert "is not shown by its log" in err and "5_1_grt.log" in err and exc.read_bytes() == before


def test_the_iteration_line_is_read_when_there_is_no_command_line(tmp_path):
    log = tmp_path / "5_1_grt.log"
    log.write_text("[INFO GRT-9132] OT congestion iteration 3/12: 2D overflow 5\n")
    assert T.X.grt_iterations(T.X.Fs(""), str(log)) == 12
    log.write_text("nothing\n")
    assert T.X.grt_iterations(T.X.Fs(""), str(log)) is None
    assert T.X.grt_iterations(T.X.Fs(""), str(tmp_path / "absent.log")) is None


def test_the_owner_waiver_path_refuses_differing_iteration_counts(stopped, capsys):
    """review of #402 (blocker): the waiver path (an M9 run that STOPPED) is where the iteration check could be skipped silently.  10 (M9) vs 15 (M11) is refused there too"""
    root, m11, m9, exc = stopped
    set_iters(m9, lambda t: t.replace("-congestion_iterations 30", "-congestion_iterations 10"))
    set_iters(m11, lambda t: t.replace("-congestion_iterations 30", "-congestion_iterations 15"))
    T.auth_row(root, m9)                                                                         # the authorisation row binds the (edited) cited log's sha256
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", T.waive(m11, m9, exc))
    assert "-congestion_iterations 10" in err and "used 15" in err and exc.read_bytes() == before
    set_iters(m9, lambda t: t.replace("-congestion_iterations 10", "-congestion_iterations 15"))
    T.auth_row(root, m9)
    assert T.waive(m11, m9, exc) == 0, capsys.readouterr().err
    assert "same congestion iterations 15" in exc.read_text().splitlines()[-1]


def test_the_m11_log_is_mandatory_for_the_pair_check(prov):
    """no log, no comparison: a caller that omits (or empties) the M11 kit's GRT log is refused, never passed"""
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    cite = "%s/%s:358" % (m9, T.GRT9)
    for missing in (None, ""):
        with pytest.raises(T.X.Refused) as e:
            T.X.check_m9_same_base(T.X.Fs(""), str(ran), T.X.Fs(""), str(m9), cite, missing)
        assert "M11 kit's own GRT log is not known" in str(e.value)
    with pytest.raises(TypeError):
        T.X.check_m9_same_base(T.X.Fs(""), str(ran), T.X.Fs(""), str(m9), cite)                    # not even optional


def test_only_a_real_global_route_command_line_counts(prov, capsys):
    """a line that merely STARTS with the letters (global_route_extra, global_routex) after the real command line is not a global_route command line"""
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    log = m9 / "run/logs/asap7/dp_x/base/5_1_grt.log"
    assert T.X.grt_iterations(T.X.Fs(""), str(log)) == 30
    log.write_text(log.read_text() + "global_route_extra -congestion_iterations 7\nglobal_routex -congestion_iterations 8\n")
    assert T.X.grt_iterations(T.X.Fs(""), str(log)) == 30


# ---- add --supersede (COORD ruling 12-19, KV-PV-REBUILD kv3_pv_v2e): replace a full row's M9 cite by APPENDING a new full row -------------------------------
def second_m9(root, arm="c1x_t6.b"):
    """another M9 kit of the same unit (a route-only GRT copy on the M11 kit's own database): same bytes, same placement, its own log"""
    k = T.make_kit(root, arm, T.M9_CFG, grt=T.M9_LOG)
    (k / "grt183_make.sh").write_bytes(T.OLD_WRAPPER)                                         # an older committed wrapper: the older mtime rule applies
    return k


def first_row(prov):
    root, m11, m9, exc = prov
    ran, rc = full_add(root, m9, exc)
    assert rc == 0
    return ran


def test_supersede_appends_a_row_and_never_edits_the_old_line(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    before = exc.read_bytes()
    old_line = before.decode().rstrip("\n").split("\n")[-1]
    m9b = second_m9(root)
    assert T.add(ran, m9b, exc, "--supersede") == 0, capsys.readouterr().err
    after = exc.read_bytes()
    assert after.startswith(before) and len(after) > len(before)                           # append only: the old bytes are a prefix
    new_line = after.decode().rstrip("\n").split("\n")[-1]
    assert new_line != old_line and "supersedes row sha256 %s" % hashlib.sha256(old_line.encode()).hexdigest()[:12] in new_line
    assert str(m9b) in new_line and new_line.split("\t")[0] == old_line.split("\t")[0]
    assert T.granted(exc) == T.granted(exc) and "same base 4_cts.odb" in new_line          # the strict check ran on the new cite


def test_without_the_flag_a_second_row_is_still_a_duplicate(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    before = exc.read_bytes()
    assert "already has a row for unit" in refused(capsys, "DUP", T.add(ran, second_m9(root), exc))
    assert exc.read_bytes() == before


def test_supersede_runs_the_strict_check_on_the_new_cite(prov, capsys):
    """a new M9 cite from another build of the placement (its 4_cts differs) is refused like any add"""
    root, m11, m9, exc = prov
    ran = first_row(prov)
    m9b = second_m9(root)
    cts(m9b).write_bytes(b"another build\n")
    os.utime(cts(m9b), (1_500_000, 1_500_000))
    before = exc.read_bytes()
    assert "not the M11 kit's" in refused(capsys, "M9-PAIR", T.add(ran, m9b, exc, "--supersede"))
    assert exc.read_bytes() == before


def test_supersede_needs_an_existing_full_row(prov, capsys):
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    assert "has no row for unit" in refused(capsys, "SUPERSEDE", T.add(ran, m9, exc, "--supersede"))
    assert addp(ran, m9, exc, unit="c1x_t6.m11o") == 0                                       # a provisional row for the M11 arm
    assert "only a FULL row is superseded" in refused(capsys, "SUPERSEDE", T.add(ran, m9, exc, "--supersede"))


def test_supersede_refuses_a_struck_row(prov, capsys):
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    assert addp(ran, m9, exc, unit="c1x_t6.m11o") == 0
    assert strike(exc, "c1x_t6.m11o", "x", "--write") == 0
    assert "only a FULL row is superseded" in refused(capsys, "SUPERSEDE", T.add(ran, m9, exc, "--supersede"))


def test_supersede_refuses_a_change_outside_the_m9_cite(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    m9b = second_m9(root)
    before = exc.read_bytes()
    base = ["add", "--kit", str(ran), "--m9-kit", str(m9b), "--die", "S81", "--file", str(exc), "--m9-fail-cite", "%s/%s:358" % (m9b, T.GRT9), "--supersede"]
    err = refused(capsys, "SUPERSEDE", T.X.main(base + ["--coord-ref", "ANOTHER-REF", "--owner", "S81-DSDV-OUTLINE"]))
    assert "differs outside its M9 cite (ref)" in err and exc.read_bytes() == before
    err = refused(capsys, "SUPERSEDE", T.X.main(base + ["--coord-ref", "COORD-12-17-M11EXC", "--owner", "OTHER-LANE"]))
    assert "only the M9 cite may change" in err and exc.read_bytes() == before


def test_supersede_refuses_a_row_of_another_m11_cite(prov, capsys):
    """the same unit, but the M11 kit's own GRT cite (its log path) is another kit's: the row differs outside the M9 segment"""
    root, m11, m9, exc = prov
    first_row(prov)
    root2 = root / "second"
    root2.mkdir()
    ran2 = T.make_kit(root2, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    before = exc.read_bytes()
    err = refused(capsys, "SUPERSEDE", T.add(ran2, second_m9(root), exc, "--supersede"))
    assert "differs outside its M9 cite (pre)" in err and exc.read_bytes() == before


def test_supersede_refuses_rows_whose_bind_differs():
    """a bind token (the last token of the reason) must be identical: a different bound kit / sha is another row, not a new M9 cite"""
    base = "stack13 M11 arm vs M9 comparison kit; macro_place sha256 %s; M9 kit /a/m9 (x); coord-ref C" % ("ab" * 32)
    old = ["u", "M11", base + " [bind kit=/k sha=%s]" % ("ab" * 32), "o", "arm (not counted)", "S81", "-"]
    new = list(old)
    new[2] = base.replace("/a/m9", "/b/m9") + " [bind kit=/other sha=%s]" % ("ab" * 32)
    with pytest.raises(T.X.Refused) as e:
        T.X.supersede_row(old, new)
    assert "differs outside its M9 cite (bind)" in str(e.value)
    new[2] = base.replace("/a/m9", "/b/m9") + " [bind kit=/k sha=%s]" % ("ab" * 32)
    assert "supersedes row sha256" in T.X.supersede_row(old, new)[2] and T.X.supersede_row(old, new)[2].endswith("]")      # the bind stays the LAST token


def test_supersede_with_provisional_is_refused(prov, capsys):
    root, m11, m9, exc = prov
    before = exc.read_bytes()
    assert "a provisional row supersedes nothing" in refused(capsys, "SUPERSEDE", addp(m11, m9, exc, "--supersede"))
    assert exc.read_bytes() == before


def test_supersede_refuses_an_identical_cite(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    before = exc.read_bytes()
    assert "identical to the old one" in refused(capsys, "SUPERSEDE", T.add(ran, m9, exc, "--supersede"))
    assert exc.read_bytes() == before


def test_supersede_refuses_replay_after_a_replacement(prov, capsys):
    root, _, _, exc = prov
    ran = first_row(prov)
    other = second_m9(root)
    assert T.add(ran, other, exc, "--supersede") == 0
    before = exc.read_bytes()
    assert "identical to the old one" in refused(capsys, "SUPERSEDE", T.add(ran, other, exc, "--supersede"))
    assert exc.read_bytes() == before


def test_supersede_cannot_turn_legacy_hub_row_into_host_grant(prov, capsys, monkeypatch):
    # The legacy kv3_pv_v2e shape has no bind. Hosts ignore it, the hub grants by unit.
    root, _, _, exc = prov
    ran = first_row(prov)
    lines = exc.read_text().splitlines()
    row = lines[-1].split("\t")
    row[2], bind = row[2].rsplit(" [bind ", 1)
    assert bind.endswith("]")
    lines[-1] = "\t".join(row)
    exc.write_text("\n".join(lines) + "\n")
    before = exc.read_bytes()
    assert row[0] in T.granted(exc)
    monkeypatch.setattr(T.H, "SNAPSHOT", str(exc))
    assert not T.granted(exc)
    assert "legacy unbound" in refused(capsys, "SUPERSEDE", T.add(ran, second_m9(root), exc, "--supersede"))
    assert exc.read_bytes() == before
    assert not T.granted(exc)


def test_a_supersede_dry_run_writes_nothing(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    before = exc.read_bytes()
    assert T.add(ran, second_m9(root), exc, "--supersede", "--dry-run") == 0
    assert "supersedes row sha256" in capsys.readouterr().out and exc.read_bytes() == before


def test_status_judges_the_last_row_and_marks_the_old_one_superseded(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    assert T.add(ran, second_m9(root), exc, "--supersede") == 0
    got = T.X.strict_status(str(exc))
    kinds = [st for _u, st, _d in got]
    assert kinds == ["SUPERSEDED", "PASS"] and "by line" in got[0][2]
    assert T.X.main(["status", "--file", str(exc)]) == 0
    assert "0 need the strict re-measure" in capsys.readouterr().out


def test_the_grants_are_unchanged_by_a_supersede(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    g1 = T.granted(exc)
    assert T.add(ran, second_m9(root), exc, "--supersede") == 0
    assert T.granted(exc) == g1 and g1


def test_a_superseded_row_can_be_superseded_again_on_the_last_row(prov, capsys):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    assert T.add(ran, second_m9(root), exc, "--supersede") == 0
    root2 = root / "third"
    root2.mkdir()
    m9c = second_m9(root2, "c1x_t6.c")
    assert T.add(ran, m9c, exc, "--supersede") == 0
    assert exc.read_text().count("supersedes row sha256") == 2


# ---- add --supersede --counted (COORD 12-19, CLOSURE-LEAF-S: t7 / v2ne): a COUNTED exception row; rule #259 (tally_marks.old_stack) reads only a row whose counted column starts `counted`,
# die set, layer M11, db_sha12 = a prefix of the COUNTED database's sha -------------------------------------------------------------------------------------------------------------
FINAL = b"the exported detailed-route database of the M11 kit\n"


def final_db(kit, data=FINAL):
    f = kit / "run" / "results" / "asap7" / ("dp_" + kit.name) / "base" / "6_final.odb"
    f.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def counted_add(ran, m9, exc, db, *extra):
    return T.add(ran, m9, exc, "--supersede", "--counted", "--db", db, *extra)


def old_stack_of(tmp_path, exc, unit, sha, layer="M11"):
    """tally_marks.old_stack (the one count-side reader) on an OLD-STACK.tsv row of UNIT at SHA and a copy of the ledger"""
    import sys
    sys.path.insert(0, str(T.HERE.parent / "autopilot"))
    import tally_marks as TM
    lanes = tmp_path / "countlanes"
    lanes.mkdir(exist_ok=True)
    (lanes / "OLD-STACK.tsv").write_text("%s\tS81\t%s\t%s\n" % (sha, unit, layer))
    shutil.copy(exc, lanes / "M10-M11-EXCEPTIONS.tsv")
    return TM.old_stack(str(lanes))


def arm_unit(prov):
    root, m11, m9, exc = prov
    ran = first_row(prov)
    return ran, "c1x_t6.m11o"


def test_a_counted_row_excepts_the_unit_from_old_stack_and_the_arm_row_does_not(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    assert sha in old_stack_of(tmp_path, exc, unit, sha)                                  # the arm row grants nothing: the unit stays old-stack (the t7 / v2ne case)
    before = exc.read_bytes()
    assert counted_add(ran, m9, exc, sha[:12]) == 0, capsys.readouterr().err
    after = exc.read_bytes()
    assert after.startswith(before) and len(after) > len(before)                          # append only
    row = after.decode().rstrip("\n").split("\n")[-1].split("\t")
    assert row[0] == unit and row[4].startswith("counted") and row[5] == "S81" and row[6] == sha[:12] and "; counted on 6_final.odb sha256 %s" % sha in row[2]
    assert "supersedes row sha256" in row[2] and row[2].endswith("]") and "[bind" in row[2]
    assert old_stack_of(tmp_path, exc, unit, sha) == set()                                # 0 old-stack marks
    assert sha[:11] + ("0" if sha[11] != "0" else "1") + "0" * 52 in old_stack_of(tmp_path, exc, unit, sha[:11] + ("0" if sha[11] != "0" else "1") + "0" * 52)   # another db of the unit: still marked


def test_the_counted_row_does_not_remove_the_units_admission(prov, tmp_path, capsys, monkeypatch):
    """ot_m12_hold.exception_rows (the hold and stack13_postgen) reads ARM rows and the last row of a unit decides: a counted row must not end the admission of a re-run"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    before = [r["unit"] for r in T.H.exception_rows(str(exc))]
    assert unit in before
    assert counted_add(ran, m9, exc, sha[:12]) == 0
    assert [r["unit"] for r in T.H.exception_rows(str(exc))] == before


def test_a_counted_row_first_then_an_arm_row_is_still_replaced_by_the_arm_row(tmp_path):
    """the reader change only keeps an ARM row against a LATER counted row; an earlier counted row (a baseline route) is still replaced by a later arm row as before"""
    f = tmp_path / "L.tsv"
    f.write_text("unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\nu\tM11\tbase\to\tcounted (baseline route)\tS81\t-\nu\tM11\tarm\to\tarm (not counted)\tS81\t-\n")
    assert [r["counted"] for r in T.H.exception_rows(str(f))] == ["arm (not counted)"]


@pytest.mark.parametrize("what", ["wrong db", "no db", "no 6_final", "no die"])
def test_a_counted_row_needs_the_kits_own_final_database_and_a_die(prov, capsys, what):
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    before = exc.read_bytes()
    if what == "no 6_final":
        rc = counted_add(ran, m9, exc, "a" * 12)
        msg = "has no exported database to count"
    else:
        sha = final_db(ran)
        if what == "wrong db":
            rc, msg = counted_add(ran, m9, exc, "0" * 12), "is not the M11 kit's own 6_final.odb"
        elif what == "no db":
            rc, msg = counted_add(ran, m9, exc, "-"), "needs --db <12 lower-case hex digits>"
        else:
            rc, msg = T.X.main(["add", "--kit", str(ran), "--m9-kit", str(m9), "--coord-ref", "COORD-12-17-M11EXC", "--owner", "S81-DSDV-OUTLINE", "--file", str(exc),
                                "--m9-fail-cite", "%s/%s:358" % (m9, T.GRT9), "--supersede", "--counted", "--db", sha[:12]]), "needs --die"
    assert msg in refused(capsys, "COUNTED", rc) and exc.read_bytes() == before


def test_counted_needs_supersede_and_never_goes_with_provisional(prov, capsys):
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    before = exc.read_bytes()
    assert "--counted needs --supersede" in refused(capsys, "COUNTED", T.add(ran, m9, exc, "--counted", "--db", sha[:12]))
    assert "--counted with --owner-waiver / --provisional" in refused(capsys, "COUNTED", T.add(ran, m9, exc, "--provisional", "OWNER 12-18", "--unit", unit, "--supersede", "--counted", "--db", sha[:12]))
    assert exc.read_bytes() == before


def test_counted_with_an_owner_waiver_is_refused_and_writes_nothing(stopped, capsys):
    """review of #421: `--supersede --counted --owner-waiver` returned rc 0 and wrote a row labelled counted with basis=OWNER-WAIVER: a waiver is not the strict pair, and old_stack
    would have read the row as a grant.  Refused in counted_args and in main, whatever the old row"""
    root, m11, m9, exc = stopped
    sha = final_db(m11)
    before = exc.read_bytes()
    assert "--counted with --owner-waiver / --provisional" in refused(capsys, "COUNTED", T.waive(m11, m9, exc, "--supersede", "--counted", "--db", sha[:12]))
    assert exc.read_bytes() == before
    assert T.waive(m11, m9, exc) == 0                                                        # the plain waiver row, an arm row
    before = exc.read_bytes()
    assert "--counted with --owner-waiver / --provisional" in refused(capsys, "COUNTED", T.waive(m11, m9, exc, "--supersede", "--counted", "--db", sha[:12]))
    assert exc.read_bytes() == before and "COUNTED" not in exc.read_text().split("\n")[-2].split("\t")[4]


def test_counted_args_refuses_a_waiver_or_provisional_on_its_own():
    """the guard lives in counted_args as well as in main (a caller of build_row cannot reach a counted waiver row)"""
    class A:
        counted, supersede, db, die = True, True, "a" * 12, "S81"
        owner_waiver, provisional = "OWNER 12-18", None
    with pytest.raises(T.X.Refused, match="--counted with --owner-waiver / --provisional"):
        T.X.counted_args(A, T.X.Fs(""), "/k/gen/u", "u")
    A.owner_waiver, A.provisional = None, "OWNER 12-18"
    with pytest.raises(T.X.Refused, match="--counted with --owner-waiver / --provisional"):
        T.X.counted_args(A, T.X.Fs(""), "/k/gen/u", "u")


@pytest.mark.parametrize("short", ["", "ab", "cccccccccccc0", "ccccccccccc"])
def test_a_db_sha12_that_is_not_12_hex_prefix_digits_is_refused(short):
    """an empty or short prefix is a prefix of every sha: the 12-digit check is not redundant with the prefix test"""
    old, new = pair_rows()
    new[6] = short
    with pytest.raises(T.X.Refused, match="not the prefix of the counted 6_final.odb"):
        sup(old, new)


@pytest.mark.parametrize("what", ["short old row", "long new row", "bad old shape", "bad new shape"])
def test_a_bad_shape_or_column_count_is_a_refusal_not_an_exception(what):
    old, new = pair_rows()
    if what == "short old row":
        old = old[:5]
    elif what == "long new row":
        new = new + ["x"]
    elif what == "bad old shape":
        old[2] = "free text without the writer's shape [bind kit=/k sha=%s]" % ("ab" * 32)           # BOUND, so only the shape check can refuse it
    else:
        new[2] = "free text without the writer's shape [bind kit=/k sha=%s]" % ("ab" * 32)
    with pytest.raises(T.X.Refused) as e:
        sup(old, new)
    assert ("not in the writer's shape" if "shape" in what else "columns") in str(e.value)


def test_a_plain_supersede_over_a_counted_row_is_refused_not_replayed(prov, capsys):
    """a non-counted new row over a COUNTED old row (whose M9 segment ends with the counted note, not the supersedes marker) is refused on the counted column, before the replay
    comparison: the $-anchored strip never has to see a counted old row"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    assert counted_add(ran, m9, exc, sha[:12]) == 0
    before = exc.read_bytes()
    assert "column 4 of" in refused(capsys, "SUPERSEDE", T.add(ran, second_m9(root), exc, "--supersede"))
    assert exc.read_bytes() == before


def test_the_replay_guard_still_recognises_an_old_counted_row(prov, tmp_path, capsys):
    """review of #421 (1): #410's $-anchored replay regex strips `; supersedes row sha256 X` at the end of the old M9 segment; a COUNTED old row ends that segment with the
    counted note instead.  Superseding a counted row with an identical cite and a new database must still be a refusal for a replayed cite, and the counted note must not be taken for a new cite"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    assert counted_add(ran, m9, exc, sha[:12]) == 0
    old = [r for r in T.X._rows_of(exc.read_bytes()) if r[0] == unit][-1]
    assert T.X._COUNTED_NOTE.search(old[2]) and not old[2].split("; coord-ref")[0].endswith("supersedes row sha256")
    sha2 = final_db(ran, FINAL + b"re-export\n")
    assert counted_add(ran, m9, exc, sha2[:12]) == 0, capsys.readouterr().err                  # a new database, same cite: allowed for a counted row
    before = exc.read_bytes()
    assert "COUNTED" in refused(capsys, "COUNTED", counted_add(ran, m9, exc, sha2[:12]))       # the same database again: refused
    assert exc.read_bytes() == before


def test_counted_runs_the_strict_pair_check_again(prov, capsys):
    """a counted row is not a back door around the pair: another M9 build (its 4_cts.odb differs) is refused here as it is for any add"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    m9b = second_m9(root)
    cts(m9b).write_bytes(b"another build\n")
    os.utime(cts(m9b), (1_500_000, 1_500_000))
    before = exc.read_bytes()
    assert "not the M11 kit's" in refused(capsys, "M9-PAIR", counted_add(ran, m9b, exc, sha[:12]))
    assert exc.read_bytes() == before


def test_counted_may_cite_a_new_strict_m9_pair_in_the_same_write(prov, tmp_path, capsys):
    """the strict pair of the unit (a route-only M9 on the M11 kit's own 4_cts.odb) arrives with the counted row: the new M9 cite replaces the old"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    m9b = second_m9(root)
    assert counted_add(ran, m9b, exc, sha[:12]) == 0, capsys.readouterr().err
    row = exc.read_text().rstrip("\n").split("\n")[-1]
    assert str(m9b) in row and row.count("; counted on 6_final.odb") == 1 and row.count("supersedes row sha256") == 1
    assert old_stack_of(tmp_path, exc, unit, sha) == set()


def test_a_counted_row_needs_the_base_the_old_row_was_written_against(prov, capsys):
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    text = exc.read_text()
    exc.write_text(re.sub(r"same base 4_cts\.odb sha256 [0-9a-f]{64}", "same base 4_cts.odb sha256 " + "9" * 64, text, count=1))
    before = exc.read_bytes()
    assert "is not the one the old row" in refused(capsys, "COUNTED", counted_add(ran, m9, exc, sha[:12]))
    assert exc.read_bytes() == before


def test_an_old_row_without_the_base_note_is_judged_on_its_kits_4_cts(prov, tmp_path, capsys):
    """a row written before #398 has no `same base` note: the base is hashed from the 4_cts.odb of the M11 kit its reason names; it equals the new kit's, so it passes"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    exc.write_text(re.sub(r"; same base 4_cts\.odb sha256 [0-9a-f]{64}", "", exc.read_text(), count=1))
    assert counted_add(ran, m9, exc, sha[:12]) == 0, capsys.readouterr().err
    assert old_stack_of(tmp_path, exc, unit, sha) == set()


def test_a_counted_row_is_not_superseded_by_the_same_database_but_by_a_new_one(prov, tmp_path, capsys):
    """a re-export with a NEW db sha (t7 stage-2 ECO) needs a fresh --counted row; the same database again is refused"""
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    assert counted_add(ran, m9, exc, sha[:12]) == 0
    before = exc.read_bytes()
    assert "replaces an ARM row, or an earlier counted row of ANOTHER database" in refused(capsys, "COUNTED", counted_add(ran, m9, exc, sha[:12]))
    assert exc.read_bytes() == before
    sha2 = final_db(ran, FINAL + b"stage-2 ECO re-export\n")
    assert counted_add(ran, m9, exc, sha2[:12]) == 0, capsys.readouterr().err
    assert old_stack_of(tmp_path, exc, unit, sha2) == set()                                  # the new database is excepted
    assert old_stack_of(tmp_path, exc, unit, sha) == set()                                   # the tally reader takes EVERY counted row: the earlier database stays excepted (it is no longer the unit's counted record)


def test_a_counted_row_with_a_blank_sha_at_m11_still_marks(tmp_path):
    """#379: a counted M11 row naming no database grants nothing, whoever wrote it"""
    f = tmp_path / "L.tsv"
    f.write_text("unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\nu\tM11\tx\to\tcounted (hand)\tS81\t-\n")
    sha = "ab" * 32
    assert sha in old_stack_of(tmp_path, f, "u", sha)


def test_a_counted_dry_run_writes_nothing_and_status_marks_the_old_row(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    ran, unit = arm_unit(prov)
    sha = final_db(ran)
    before = exc.read_bytes()
    assert counted_add(ran, m9, exc, sha[:12], "--dry-run") == 0
    assert "; counted on 6_final.odb sha256 %s" % sha in capsys.readouterr().out and exc.read_bytes() == before
    assert counted_add(ran, m9, exc, sha[:12]) == 0
    assert [st for _u, st, _d in T.X.strict_status(str(exc))] == ["SUPERSEDED", "PASS"]


class FakeFs:
    """just the sha256 a counted supersede asks of the old row's kit"""
    def __init__(self, sha=None):
        self.sha = sha

    def sha256(self, path):
        return self.sha


def pair_rows(old_counted="arm (not counted)", new_counted="counted (M11 exception: strict M9 pair, own 6_final.odb)", old_db="-", new_db=None, old_die="S81", new_die="S81",
              old_owner="O", new_owner="O", old_base="b" * 64, new_base="b" * 64, final="c" * 64, note=True):
    """a synthetic old (arm) row and the new counted row the writer would build, as lists of columns"""
    pre = "stack13 M11 arm vs M9 comparison kit; GRT freshness: x; GRT-0021 Max routing layer M11 /k/run/logs/asap7/dp_u/base/5_1_grt.log:334; macro_place sha256 %s; " % ("ab" * 32)
    bind = " [bind kit=/k sha=%s]" % ("ab" * 32)
    old = ["u", "M11", pre + "M9 kit /m9a (same base 4_cts.odb sha256 %s); coord-ref C%s" % (old_base, bind), old_owner, old_counted, old_die, old_db]
    reason = pre + "M9 kit /m9a (same base 4_cts.odb sha256 %s)%s; coord-ref C%s" % (new_base, "; counted on 6_final.odb sha256 %s" % final if note else "", bind)
    return old, ["u", "M11", reason, new_owner, new_counted, new_die, new_db or final[:12]]


def sup(old, new, fs=None):
    return T.X.supersede_row(old, new, "L", FakeFs("b" * 64) if fs is None else fs)


def test_supersede_row_accepts_the_counted_shape_and_keeps_one_note():
    old, new = pair_rows()
    out = sup(old, new)
    assert out[4].startswith("counted") and out[6] == "c" * 12 and out[2].count("; counted on 6_final.odb sha256 %s" % ("c" * 64)) == 1 and out[2].endswith("]")


@pytest.mark.parametrize("kw,msg", [
    (dict(note=False), "disagree"),                                                      # counted column without the 6_final note
    (dict(new_db="d" * 12), "not the prefix of the counted 6_final.odb"),
    (dict(new_db="C" * 12), "not the prefix of the counted 6_final.odb"),
    (dict(new_die="-"), "needs a die"),
    (dict(old_die="S81", new_die="HEAD"), "die of u changes"),
    (dict(new_owner="OTHER"), "column 3 of u differs"),
    (dict(new_base="d" * 64), "base of the new row"),
])
def test_supersede_row_refuses_each_counted_guard(kw, msg):
    old, new = pair_rows(**kw)
    with pytest.raises(T.X.Refused) as e:
        sup(old, new)
    assert msg in str(e.value)


def test_a_counted_note_on_an_arm_row_is_refused_and_the_blank_die_may_be_filled():
    old, new = pair_rows(new_counted="arm (not counted)")                                 # a note without a counted column
    with pytest.raises(T.X.Refused):
        sup(old, new)
    old, new = pair_rows(old_die="-")                                                    # an old row with no die: the counted row names it
    assert sup(old, new)[5] == "S81"


def test_the_old_base_is_hashed_from_its_kit_when_the_row_has_no_note():
    old, new = pair_rows()
    old[2] = old[2].replace(" (same base 4_cts.odb sha256 %s)" % ("b" * 64), " (x)")
    assert sup(old, new, FakeFs("b" * 64))[4].startswith("counted")
    with pytest.raises(T.X.Refused):
        sup(old, new, FakeFs("e" * 64))                                                  # another base
    with pytest.raises(T.X.Refused):
        sup(old, new, FakeFs(None))                                                      # not hashable: unknown, refused
    with pytest.raises(T.X.Refused):
        T.X.supersede_row(old, new, "L", None)                                           # no fs at all


def test_status_applies_the_iteration_rule_to_existing_rows(prov, tmp_path):
    root, m11, m9, exc = prov
    ok = T.make_kit(root, "armok", (T.FIX / "m11_config.mk").read_text())
    other = T.make_kit(root, "armother", (T.FIX / "m11_config.mk").read_text())
    set_iters(other, with_iters(15))
    ledger = tmp_path / "ledger.tsv"
    ledger.write_text("unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + pair_row("u_ok", ok, m9) + pair_row("u_other", other, m9))
    got = {u: (st, d) for u, st, d in T.X.strict_status(str(ledger))}
    assert got["u_ok"][0] == "PASS" and "same congestion iterations 30" in got["u_ok"][1]
    assert got["u_other"][0] == "FAIL" and "-congestion_iterations 30" in got["u_other"][1] and "used 15" in got["u_other"][1]


def test_a_cite_in_a_sibling_dir_sharing_the_kit_dir_prefix_is_not_a_log_of_the_kit(prov, tmp_path):
    """the kit-dir test is `startswith(kit + "/")`: a log under `<kit>2/` or `<kit>.old/` (a sibling dir whose name merely starts with the kit dir) is NOT a file of the kit"""
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    for sib in (str(m9) + "2", str(m9) + ".old"):
        log = Path(sib) / "run/logs/asap7/dp_x/base/5_1_grt.log"
        log.parent.mkdir(parents=True)
        log.write_text("x\n")
        os.utime(log, (2_000_000, 2_000_000))
        with pytest.raises(T.X.Refused) as e:
            T.X.check_m9_same_base(T.X.Fs(""), str(ran), T.X.Fs(""), str(m9), "%s:5" % log, str(m9 / "run/logs/asap7/dp_x/base/5_1_grt.log"))
        assert "is not a file of the M9 kit" in str(e.value)
    with_slash = str(m9) + "/" + T.GRT9
    assert T.X.check_m9_same_base(T.X.Fs(""), str(ran), T.X.Fs(""), str(m9), "%s:5" % with_slash, str(ran / "run/logs/asap7/dp_x/base/5_1_grt.log")).startswith("same base")        # the kit's own log passes


def test_the_owner_waiver_path_needs_the_same_placed_database_too(stopped, capsys):
    """the waiver path (an M9 run that STOPPED) is wired to the same-base rule: a different 4_cts.odb is refused there as well, an equal one goes through"""
    root, m11, m9, exc = stopped
    assert cts(m9).read_bytes() == cts(m11).read_bytes()
    cts(m9).write_bytes(b"another build\n")
    os.utime(cts(m9), (1_500_000, 1_500_000))
    before = exc.read_bytes()
    assert "not the M11 kit's" in refused(capsys, "M9-PAIR", T.waive(m11, m9, exc))
    assert exc.read_bytes() == before
    cts(m9).write_bytes(cts(m11).read_bytes())
    os.utime(cts(m9), (1_500_000, 1_500_000))
    assert T.waive(m11, m9, exc) == 0, capsys.readouterr().err
    assert "same base 4_cts.odb sha256" in exc.read_text().splitlines()[-1]


# ---- `status`: every existing row's strict status, read-only (COORD 12-19: grandfathered rows, re-measure deadline) ------------------------------------
def pair_row(unit, m11, m9, grt=True):
    """a ledger row in the shape the writer produces (the parts `status` reads), local paths"""
    cite = "%s/%s:358" % (m9, T.GRT9)
    reason = ("stack13 M11 arm vs M9 comparison kit; GRT freshness: x; %s; macro_place sha256 %s; M9 kit %s (M9 failed: GRT-0096 %s Total overflow 24868; m9 receipt none "
              "(kit wrapper predates it; mtime rule)); coord-ref C" % (("GRT-0021 Max routing layer M11 %s/run/logs/asap7/dp_x/base/5_1_grt.log:334" % m11) if grt else "provisional", "ab" * 32, m9, cite))
    return "\t".join([unit, "M11", reason, "OWNER", "arm (not counted)", "S81", "-"]) + "\n"


def test_status_lists_each_pair_row_pass_fail_unverifiable_pending_and_writes_nothing(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    same = T.make_kit(root, "armsame", (T.FIX / "m11_config.mk").read_text())
    diff = T.make_kit(root, "armdiff", (T.FIX / "m11_config.mk").read_text())
    gone = T.make_kit(root, "armgone", (T.FIX / "m11_config.mk").read_text())
    cts(diff).write_bytes(b"another build\n")
    cts(gone).unlink()
    ledger = tmp_path / "ledger.tsv"
    ledger.write_text("unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + pair_row("u_same", same, m9) + pair_row("u_diff", diff, m9) + pair_row("u_gone", gone, m9)
                      + pair_row("u_prov", m11, m9, grt=False) + "QC tile t1\tM10\tbaseline\tQC\tcounted (baseline route)\tQC\t-\n")
    before = ledger.read_bytes()
    got = {u: (st, d) for u, st, d in T.X.strict_status(str(ledger))}
    assert set(got) == {"u_same", "u_diff", "u_gone", "u_prov"}                                    # the M10 baseline row has no pair: not listed
    assert got["u_same"][0] == "PASS" and "same base 4_cts.odb sha256" in got["u_same"][1]
    assert got["u_diff"][0] == "FAIL" and "not the M11 kit's" in got["u_diff"][1]
    assert got["u_gone"][0] == "UNVERIFIABLE" and "no placed database" in got["u_gone"][1]
    assert got["u_prov"][0] == "PENDING"
    assert ledger.read_bytes() == before                                                         # read-only
    assert T.X.main(["status", "--file", str(ledger)]) == 0
    out = capsys.readouterr().out
    assert "u_diff\tFAIL" in out and "2 need the strict re-measure by 2026-12-26T23:59Z: u_diff, u_gone" in out
    assert ledger.read_bytes() == before


def test_a_missing_mtime_fails_closed(prov, monkeypatch, capsys):
    """either mtime unreadable (None) refuses: the guard cannot be passed by a stat failure"""
    root, m11, m9, exc = prov
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    real = T.X.Fs.mtime

    def mt(self, path):
        return None if path.endswith("4_cts.odb") else real(self, path)
    monkeypatch.setattr(T.X.Fs, "mtime", mt)
    assert "is newer than the cited log" in refused(capsys, "M9-PAIR", T.add(ran, m9, exc))


@pytest.mark.parametrize("out", [b"%s  /x\n" % (b"AB" * 32), b"%s  /x\n" % (b"ab" * 31), b"%s  /x\n" % (b"ab" * 33), b"%s  /x\n" % (b"zz" * 32), b"", b"no such file\n"])
def test_a_digest_that_is_not_64_lower_case_hex_is_no_digest(out):
    """the digest is parsed strictly: upper case, 62/66 hex digits, non-hex, nothing, an error text: None, never a prefix match"""
    class R:
        returncode = 0
        stdout = out
        stderr = b""
    assert T.X.Fs("epyc7", lambda cmd, **kw: R()).sha256("/x") is None


def test_a_failed_sha256sum_is_no_digest_even_with_a_digest_on_stdout():
    class R:
        returncode = 1
        stdout = b"%s  /x\n" % (b"ab" * 32)
        stderr = b"sha256sum: warning: 1 listed file could not be read"
    assert T.X.Fs("epyc7", lambda cmd, **kw: R()).sha256("/x") is None


def test_the_hash_is_taken_on_the_host_that_holds_the_file(monkeypatch):
    """a remote database is hashed by sha256sum over ssh (never `cat` through ssh): one ssh call with sha256sum, the digest parsed from its output"""
    calls = []

    def run(cmd, **kw):
        calls.append(cmd)
        class R:
            returncode = 0
            stdout = b"%s  /x/4_cts.odb\n" % (b"ab" * 32)
            stderr = b""
        return R()
    fs = T.X.Fs("epyc7", run)
    assert fs.sha256("/x/4_cts.odb") == "ab" * 32
    assert len(calls) == 1 and "sha256sum" in calls[0][-1] and "cat" not in calls[0][-1].split()


def test_a_deleted_receipt_does_not_reopen_the_mtime_rule_for_a_new_wrapper_kit(prov, tmp_path, capsys):
    """review blocker: rm grt_run_receipt.json -> rc 0 on a touched edit"""
    root, m11, m9, exc = ready(prov, tmp_path)
    edit_both(m11, m9)
    (m9 / "grt_run_receipt.json").unlink()
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "receipt-writing grt183_make.sh" in err and "no grt_run_receipt.json" in err and exc.read_bytes() == before
    assert "a full M9 re-run from floorplan (a GRT-only re-run records a resume receipt, which is refused)" in err
    (m9 / "grt183_make.sh").write_bytes(T.OLD_WRAPPER)                                               # replacing the wrapper too: the same-uid residual (stated)
    assert addp(m11, m9, exc) == 0


def test_a_kit_whose_wrapper_predates_the_receipt_falls_back_and_the_row_says_so(prov, capsys):
    root, m11, m9, exc = prov
    assert (m9 / "grt183_make.sh").read_bytes() == T.OLD_WRAPPER                                  # the fixture's older wrapper is a table version
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert "m9 receipt none (kit wrapper predates it; mtime rule)" in exc.read_text()
    assert not (m9 / "grt_run_receipt.json").exists()


def real_new_wrapper_without_its_stamp():
    """the CURRENT wrapper with the stamp comment edited out: the two-command forgery of review #383 (rm receipt + edit the stamp)"""
    return open(G.W, "rb").read().replace(T.X.M9_WRAPPER_STAMP.encode(), b"M9-RECEIPT none")


def committed_older_wrapper():
    """(commit, bytes) of the NEWEST committed grt183_make.sh that is in the shipped table and has no receipt stamp, rebuilt from git with a path-limited `git show`; skips
    when the history is not there (a shallow clone)"""
    path = "physical/common_flow/grt183_make.sh"
    try:
        log = subprocess.run(["git", "log", "--format=%H", "--", path], cwd=G.ROOT, capture_output=True, text=True, check=True).stdout.split()
        known = T.X.known_wrapper_blobs()
        for c in log:
            show = subprocess.run(["git", "show", "%s:%s" % (c, path)], cwd=G.ROOT, capture_output=True, check=True).stdout
            if T.X.blob12(show) in known and T.X.M9_WRAPPER_STAMP.encode() not in show:
                return c, show
    except (OSError, subprocess.CalledProcessError):
        pass
    pytest.skip("the git history of grt183_make.sh is not available")


def test_an_honest_kit_with_a_real_older_committed_wrapper_gets_the_labelled_fallback(prov, capsys):
    """pins 'honest old-wrapper kits keep passing' with REAL bytes: the wrapper is a past commit's version of the file, taken from git, no receipt, no stamp"""
    root, m11, m9, exc = prov
    commit, old = committed_older_wrapper()
    assert T.X.M9_WRAPPER_STAMP.encode() not in old and T.X.blob12(old) in T.X.known_wrapper_blobs()
    (m9 / "grt183_make.sh").write_bytes(old)
    assert addp(m11, m9, exc) == 0, (commit, capsys.readouterr().err)
    assert "m9 receipt none (kit wrapper predates it; mtime rule)" in exc.read_text().splitlines()[-1]
    (m9 / "grt183_make.sh").write_bytes(old + b"# edited\n")                                       # the same real version with one edit: refused
    assert "not a committed version" in refused(capsys, "M9-PAIR", addp(m11, m9, exc))


@pytest.mark.parametrize("what", ["stamp edited out of the real wrapper", "older wrapper with one byte changed", "wrapper missing"])
def test_the_older_rule_needs_an_unedited_committed_wrapper(prov, capsys, what):
    """review of #383: without a receipt and without the stamp, the older mtime rule gave a labelled row to ANY wrapper: rm receipt + edit the stamp (2 commands)"""
    root, m11, m9, exc = prov
    if what == "stamp edited out of the real wrapper":
        (m9 / "grt183_make.sh").write_bytes(real_new_wrapper_without_its_stamp())
    elif what == "older wrapper with one byte changed":
        (m9 / "grt183_make.sh").write_bytes(T.OLD_WRAPPER + b"#\n")
    else:
        (m9 / "grt183_make.sh").unlink()
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "not a committed version" in err and exc.read_bytes() == before


@pytest.mark.parametrize("what", ["missing", "empty"])
def test_an_unreadable_or_empty_table_is_a_clean_refusal(prov, tmp_path, capsys, monkeypatch, what):
    """review of #383: a missing table raised FileNotFoundError; it is a REFUSED (M9-PAIR) now, on both paths (older wrapper, and the refreshed new wrapper)"""
    root, m11, m9, exc = prov
    t = tmp_path / "no-such-table.txt"
    if what == "empty":
        t.write_text("\n")
    monkeypatch.setattr(T.X, "WRAPPER_BLOBS", str(t))
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "table of committed grt183_make.sh versions" in err and exc.read_bytes() == before
    refreshed_kit(m9, 3_000_000)
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "table of committed grt183_make.sh versions" in err and exc.read_bytes() == before


def test_a_cite_bound_to_the_receipt_is_accepted_and_the_row_says_so(prov, tmp_path, capsys):
    root, m11, m9, exc = ready(prov, tmp_path)
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert "m9 run receipt sha256 %s" % receipt(m9)["macro_place_sha256"] in exc.read_text()


def test_a_touched_edit_is_refused_by_the_receipt_where_the_mtime_rule_passed(prov, tmp_path, capsys):
    root, m11, m9, exc = ready(prov, tmp_path)
    edit_both(m11, m9)
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "GRT run receipt says the run routed" in err and exc.read_bytes() == before


@pytest.mark.parametrize("what", ["layer", "null sha", "garbled", "wrong schema", "v1 schema", "missing field", "by", "cmd", "later changed", "later junk",
                                  "log before written_utc", "floorplan not bool", "floorplan zero", "floorplan null", "later dict", "later null"])
def test_a_receipt_that_does_not_bind_the_cite_refuses(prov, tmp_path, capsys, what):
    root, m11, m9, exc = ready(prov, tmp_path)
    p = m9 / "grt_run_receipt.json"
    r = json.loads(p.read_text())
    if what == "layer":
        r["max_routing_layer"] = "M10"
    elif what == "null sha":
        r["macro_place_sha256"] = None
    elif what == "wrong schema":
        r["schema"] = "x"
    elif what == "v1 schema":
        r["schema"] = "opentallas.grt_run_receipt.v1"
    elif what == "missing field":
        del r["floorplan_present"]
    elif what == "by":
        r["by"] = "hand"
    elif what == "cmd":
        r["cmd"] = "true"
    elif what == "later changed":
        r["later"] = [{"macro_place_sha256": "0" * 64}]
    elif what == "later junk":
        r["later"] = ["x"]
    elif what == "floorplan not bool":
        r["floorplan_present"] = "no"
    elif what == "floorplan zero":
        r["floorplan_present"] = 0
    elif what == "floorplan null":
        r["floorplan_present"] = None
    elif what == "later dict":
        r["later"] = {}
    elif what == "later null":
        r["later"] = None
    if what == "garbled":
        p.write_text("{nope")
    elif what == "log before written_utc":
        t = calendar.timegm(time.strptime(r["written_utc"], "%Y-%m-%dT%H:%M:%SZ")) - 1000
        os.utime(m9 / T.GRT9, (t, t))
    else:
        p.write_text(json.dumps(r))
    before = exc.read_bytes()
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert exc.read_bytes() == before


def test_the_log_age_uses_the_receipts_written_utc_not_the_file_mtime(prov, tmp_path, capsys):
    root, m11, m9, exc = ready(prov, tmp_path)
    os.utime(m9 / "grt_run_receipt.json", (4_000_000_000, 4_000_000_000))                                   # a copy / touch of the receipt file changes nothing
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def test_the_full_row_and_the_receipt_note(prov, tmp_path, capsys):
    root, m11, m9, exc = ready(prov, tmp_path)
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    assert T.add(ran, m9, exc) == 0, capsys.readouterr().err
    assert "m9 run receipt sha256" in exc.read_text().splitlines()[-1]


def test_the_waiver_path_checks_the_receipt_too(stopped, capsys):
    """review (mutant R10): the owner-waiver path is wired to the same check -- a new-wrapper M9 kit with its receipt deleted is refused there as well"""
    root, m11, m9, exc = stopped
    shutil.copy(G.W, m9 / "grt183_make.sh")
    os.utime(m9 / "grt183_make.sh", (1_000_000, 1_000_000))                                                  # the wrapper was in the kit before the M9 run (log mtime 2,000,000)
    rc = T.waive(m11, m9, exc)
    err = refused(capsys, "M9-PAIR", rc)
    assert "receipt-writing grt183_make.sh" in err and "no grt_run_receipt.json" in err
    (m9 / "grt183_make.sh").write_bytes(T.OLD_WRAPPER)                                                  # without the stamp the waiver goes through the fallback
    assert T.waive(m11, m9, exc) == 0, capsys.readouterr().err
    assert "m9 receipt none (kit wrapper predates it; mtime rule)" in exc.read_text()


def test_a_receipt_that_cannot_be_written_never_stops_the_stage(prov, tmp_path):
    root, m11, m9, exc = prov
    (m9 / "grt_run_receipt.json").mkdir()                                       # os.replace onto a directory fails (and json.load of a directory too)
    p = run_grt(m9, tmp_path)
    assert p.returncode == 0 and "OT_GRT_RECEIPT NOT_WRITTEN (report only)" in p.stdout


def test_a_wrapper_with_no_config_still_runs_the_stage(tmp_path):
    k, r, l, s = G.kit(tmp_path)
    p = G.run(k, s, G.fake(tmp_path, "exit 0\n"), "grt")
    assert p.returncode == 0 and G.calls(k) == ["cts grt"]
    rec = json.loads((k / "grt_run_receipt.json").read_text())
    assert rec["macro_place_sha256"] is None and rec["max_routing_layer"] is None            # nothing to hash: recorded as null, never invented


def test_the_fallback_still_refuses_an_edit_that_was_not_touched_back(prov, capsys):
    """an old-wrapper kit keeps the mtime rule: a macro placement newer than the cited log is refused (only a touch -d defeats it, as stated)"""
    root, m11, m9, exc = prov
    (m9 / "grt183_make.sh").write_bytes(T.OLD_WRAPPER)
    for k in (m11, m9):
        with open(k / "macro_place.tcl", "ab") as fh:
            fh.write(b"# nudge\n")
        os.utime(k / "macro_place.tcl", (3_000_000, 3_000_000))                                           # newer than the M9 log (2,000,000)
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "newer than the evidence of its failure" in err and exc.read_bytes() == before


# ---- a wrapper refreshed AFTER the M9 failure (COORD 12-19, review point 4) ----------------------------------------------------------------
LABEL = "m9 receipt none (wrapper refreshed after log; mtime rule)"


def refresh_record(m9, epoch, zone="UTC", files=("grt183_make.sh",), new=None, rt=True, rt_wrapper=None, with_new=True, src=None):
    """one record as tools/autopilot/kit_flow_refresh.py appends it: {t, stage, rt, sha, host, replaced: [{file, src, old, new}]}.  `new` is the git blob id (12 hex) of the
    kit's current wrapper unless NEW is given; RT=True makes an rt dir on the 'host' whose grt183_make.sh is RT_WRAPPER (default: the kit's wrapper bytes)"""
    t = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(epoch + {"UTC": 0, "PST": -8 * 3600}[zone])) + " " + zone
    cur = (m9 / "grt183_make.sh").read_bytes() if (m9 / "grt183_make.sh").exists() else b""
    rtdir = m9.parent / "rt-data" / "4e69dccd4c6a"
    if rt:
        (rtdir / "physical" / "common_flow").mkdir(parents=True, exist_ok=True)
        (rtdir / "physical" / "common_flow" / "grt183_make.sh").write_bytes(cur if rt_wrapper is None else rt_wrapper)
    items = []
    for f in files:
        item = {"file": f, "src": src or "physical/common_flow/" + f, "old": "e53f27616fde"}
        if with_new:
            item["new"] = new if new is not None else T.X.blob12(cur)
        items.append(item)
    rec = {"t": t, "stage": "place", "sha": "4e69dccd4c6aa05b67c28fdb82c78ead1b422298", "host": "h", "replaced": items}
    if rt:
        rec["rt"] = str(rtdir)
    with open(m9 / "flow_refresh.jsonl", "a") as fh:
        fh.write(json.dumps(rec) + "\n")


def refreshed_kit(m9, wrapper_mtime, log_mtime=2_000_000, record=True):
    """an honest kit whose M9 run predates the receipt-writing wrapper: a flow refresh copied the new wrapper in afterwards (and logged it)"""
    shutil.copy(G.W, m9 / "grt183_make.sh")
    os.utime(m9 / "grt183_make.sh", (wrapper_mtime, wrapper_mtime))
    os.utime(m9 / T.GRT9, (log_mtime, log_mtime))
    if record:
        refresh_record(m9, wrapper_mtime)


def test_a_wrapper_refreshed_after_the_log_gets_a_labelled_fallback(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000)
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    row = exc.read_text().splitlines()[-1]
    assert LABEL in row and "m9 run receipt sha256" not in row


def test_a_wrapper_in_the_kit_before_the_log_with_no_receipt_stays_refused(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 1_000_000)                                                                             # the normal new-wrapper case: wrapper first, log after
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "a full M9 re-run from floorplan (a GRT-only re-run records a resume receipt, which is refused)" in err and exc.read_bytes() == before


def test_the_wrapper_must_be_strictly_newer_than_the_log(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 2_000_000)                                                                             # equal mtimes: not newer
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    refreshed_kit(m9, 2_000_001)
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def test_the_labelled_fallback_still_applies_the_macro_mtime_rule(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000)
    for k in (m11, m9):
        with open(k / "macro_place.tcl", "ab") as fh:
            fh.write(b"# nudge\n")
        os.utime(k / "macro_place.tcl", (2_500_000, 2_500_000))                                              # newer than the log
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "newer than the evidence of its failure" in err


def test_the_labelled_fallback_holds_on_a_full_row(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000)
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    assert T.add(ran, m9, exc) == 0, capsys.readouterr().err
    assert LABEL in exc.read_text().splitlines()[-1]


def test_the_labelled_fallback_holds_on_the_waiver_row(stopped, capsys):
    root, m11, m9, exc = stopped
    refreshed_kit(m9, 3_000_000, log_mtime=2_000_100)
    assert T.waive(m11, m9, exc) == 0, capsys.readouterr().err
    assert LABEL in exc.read_text().splitlines()[-1]


def test_an_unreadable_wrapper_mtime_is_not_newer(prov, monkeypatch, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000)
    real = T.X.Fs.mtime

    def mt(self, path):
        return None if str(path).endswith("grt183_make.sh") else real(self, path)
    monkeypatch.setattr(T.X.Fs, "mtime", mt)
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))


# ---- review of #373: cancel-row cite, and a refresh must leave a record ------------------------------------------------------------------------
def test_a_touched_wrapper_without_a_flow_refresh_record_is_refused(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)                                                               # rm receipt + touch the wrapper: no refresh happened
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "flow_refresh.jsonl has no record of a refresh" in err and "a touch is not a refresh" in err and exc.read_bytes() == before


@pytest.mark.parametrize("what", ["record before the log", "other file", "no zone", "unknown zone", "garbled json", "no replaced", "equal to the log"])
def test_a_flow_refresh_record_that_does_not_prove_the_refresh_refuses(prov, capsys, what):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    f = m9 / "flow_refresh.jsonl"
    if what == "record before the log":
        refresh_record(m9, 1_500_000)
    elif what == "other file":
        refresh_record(m9, 3_000_000, files=("failfast_rules.py",))
    elif what == "no zone":
        f.write_text(json.dumps({"t": "1970-02-04 00:00:00", "replaced": [{"file": "grt183_make.sh"}]}) + "\n")
    elif what == "unknown zone":
        f.write_text(json.dumps({"t": "1970-02-04 00:00:00 XYZ", "replaced": [{"file": "grt183_make.sh"}]}) + "\n")
    elif what == "garbled json":
        f.write_text("{nope\n")
    elif what == "no replaced":
        f.write_text(json.dumps({"t": "1970-02-04 00:00:00 UTC", "stage": "grt"}) + "\n")
    elif what == "equal to the log":
        refresh_record(m9, 2_000_000)
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))


def test_a_flow_refresh_record_in_pst_counts_and_the_row_prints_it(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 3_000_000, zone="PST")
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert LABEL in exc.read_text().splitlines()[-1] and "[flow_refresh record at epoch 3000000]" in exc.read_text().splitlines()[-1]


def test_the_latest_matching_record_decides(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 1_000_000)
    refresh_record(m9, 3_000_000)
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def test_a_cancel_row_cite_never_gets_the_wrapper_fallback(prov, hub, capsys):
    """review blocker: with a CANCEL-DESIGN-FAIL cite the wrapper was compared with the M9 config.mk, so config.mk < wrapper made `rm receipt` alone enough"""
    root, m11, m9, exc = prov
    cite, cancel, st = hub
    shutil.copy(G.W, m9 / "grt183_make.sh")                                                                  # a new-wrapper kit, receipt deleted, wrapper not touched
    os.utime(m9 / "grt183_make.sh", (1_500_000, 1_500_000))                                                  # config.mk 1,000,000 < wrapper < the M9 run
    refresh_record(m9, 1_500_000)
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc, cite=cite, fs9=T.ssh_as("epyc14")))
    assert "the cite is a CANCEL-DESIGN-FAIL row" in err and exc.read_bytes() == before
    (m9 / "grt183_make.sh").write_bytes(T.OLD_WRAPPER)                                               # an old-wrapper kit keeps its old behaviour on this path
    assert addp(m11, m9, exc, cite=cite, fs9=T.ssh_as("epyc14")) == 0, capsys.readouterr().err


def test_the_refresh_record_names_the_wrapper_by_a_path_file_name(prov, capsys):
    """kit_flow_refresh records the replaced file with a dir-carrying src; the file name decides (basename); `new` ties it to the kit's wrapper"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    t = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(3_000_000)) + " UTC"
    cur = (m9 / "grt183_make.sh").read_bytes()
    rt = m9.parent / "rt-data" / "4e69dccd4c6a"
    (rt / "physical" / "common_flow").mkdir(parents=True)
    (rt / "physical" / "common_flow" / "grt183_make.sh").write_bytes(cur)
    (m9 / "flow_refresh.jsonl").write_text(json.dumps({"t": t, "rt": str(rt), "replaced": [{"file": "physical/common_flow/grt183_make.sh", "new": T.X.blob12(cur)}]}) + "\n")
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def M9_FLOW_READ(m9):
    return T.X.flow_refresh_of_wrapper(T.X.Fs(""), str(m9), (m9 / "grt183_make.sh").read_bytes())


def test_an_unknown_zone_is_never_read_as_utc(prov, capsys):
    """the zone name decides the epoch: XYZ read as UTC would put this record AFTER the log (the bug); it is not a refresh the writer can place in time"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 3_000_000)
    good = (m9 / "flow_refresh.jsonl").read_text()
    xyz = json.loads(good)
    xyz["t"] = "1970-02-04 00:00:00 XYZ"
    (m9 / "flow_refresh.jsonl").write_text(json.dumps(xyz) + "\n")
    assert M9_FLOW_READ(m9) is None
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    xyz["t"] = "1970-02-04 00:00:00 UTC"
    (m9 / "flow_refresh.jsonl").write_text(json.dumps(xyz) + "\n")
    assert M9_FLOW_READ(m9) == 2_937_600                                                          # the same record in a known zone is read
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


# ---- the forged-record bypass (review of #373 round 2): a record must be tied to a real committed version of the kit's wrapper --------------------------------------
def test_one_echoed_line_is_not_a_refresh_record(prov, capsys):
    """the reviewer's probe: rm receipt + touch wrapper + `echo '{"t": ..., "replaced": ["grt183_make.sh"]}'` gave rc 0 before this change"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    (m9 / "flow_refresh.jsonl").write_text(json.dumps({"t": "1970-02-04 00:00:00 UTC", "replaced": ["grt183_make.sh"]}) + "\n")
    before = exc.read_bytes()
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert exc.read_bytes() == before
    (m9 / "flow_refresh.jsonl").write_text(json.dumps({"t": "1970-02-04 00:00:00 UTC", "replaced": [{"file": "grt183_make.sh"}]}) + "\n")     # a dict with no blob id / rt
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))


def test_the_record_the_real_refresher_writes_is_accepted(prov, capsys):
    """real shape (sampled on epyc13 12-19): replaced [{file, src, old, new}], rt, sha, host, t, stage; new == the git blob id of the kit's current wrapper"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000)
    rec = json.loads((m9 / "flow_refresh.jsonl").read_text().splitlines()[-1])
    assert set(rec) >= {"t", "stage", "rt", "sha", "host", "replaced"} and set(rec["replaced"][0]) == {"file", "src", "old", "new"}
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


@pytest.mark.parametrize("what", ["new of another file", "new is not a blob id", "new is the full sha not 12", "wrapper edited after the record"])
def test_a_record_not_tied_to_the_wrapper_refuses(prov, capsys, what):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    cur = (m9 / "grt183_make.sh").read_bytes()
    if what == "new of another file":
        refresh_record(m9, 3_000_000, new=T.X.blob12(b"another file"))
    elif what == "new is not a blob id":
        refresh_record(m9, 3_000_000, new="000000000000")
    elif what == "new is the full sha not 12":
        import hashlib
        refresh_record(m9, 3_000_000, new=hashlib.sha1(b"blob %d\0" % len(cur) + cur).hexdigest())
    elif what == "wrapper edited after the record":
        refresh_record(m9, 3_000_000)
        with open(m9 / "grt183_make.sh", "ab") as fh:
            fh.write(b"# edited after the refresh\n")
        os.utime(m9 / "grt183_make.sh", (3_000_000, 3_000_000))
    before = exc.read_bytes()
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert exc.read_bytes() == before


def test_a_hand_edited_wrapper_never_gets_the_label_even_with_a_matching_record(prov, capsys):
    """review of #383: the record names the blob id of the EDITED wrapper (git hash-object), but that is not a committed version of grt183_make.sh"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    with open(m9 / "grt183_make.sh", "ab") as fh:
        fh.write(b"# hand edit\n")
    os.utime(m9 / "grt183_make.sh", (3_000_000, 3_000_000))
    refresh_record(m9, 3_000_000, new=T.X.blob12((m9 / "grt183_make.sh").read_bytes()))
    assert M9_FLOW_READ(m9) is None
    before = exc.read_bytes()
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert exc.read_bytes() == before


@pytest.mark.parametrize("what", ["rt pruned", "no rt field", "rt is the kit dir", "rt is /"])
def test_the_rt_dir_is_not_consulted(prov, capsys, what):
    """review of #383: rt versions are pruned routinely (41 of 47 kits on epyc13), so an honest record with a missing rt is accepted; and rt = the kit dir / '/' (the reviewer's
    probes) changes nothing either way: the blob id of a committed wrapper version is the test, not the rt"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 3_000_000, rt=(what != "no rt field"))
    rec = json.loads((m9 / "flow_refresh.jsonl").read_text())
    if what == "rt pruned":
        rec["rt"] = "/srv/pruned/rt/4e69dccd4c6a"
    elif what == "rt is the kit dir":
        rec["rt"], rec["replaced"][0]["src"] = str(m9), "grt183_make.sh"
    elif what == "rt is /":
        rec["rt"], rec["replaced"][0]["src"] = "/", str(m9).lstrip("/") + "/grt183_make.sh"
    (m9 / "flow_refresh.jsonl").write_text(json.dumps(rec) + "\n")
    assert M9_FLOW_READ(m9) == 3_000_000
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err


def test_the_table_holds_every_committed_wrapper_version_and_the_current_one():
    """the shipped table is the label's whole authority: it must hold the repo's current wrapper (a wrapper change without a table update fails here), and an edited one is not in it"""
    known = T.X.known_wrapper_blobs()
    assert T.X.blob12(open(G.W, "rb").read()) in known
    assert T.X.blob12(open(G.W, "rb").read() + b"# x\n") not in known
    assert all(len(k) == 12 and set(k) <= set("0123456789abcdef") for k in known)


def test_the_blob_id_is_the_git_blob_id():
    """independent of the code under test: `git hash-object` of "hello\n" is ce013625030ba8dba906f756967f9e9ca394464a (what kit_flow_refresh.blob_id computes)"""
    assert T.X.blob12(b"hello\n") == "ce013625030b" and T.X.blob12(b"") == "e69de29bb2d1"


def test_a_plain_string_item_never_counts(prov, capsys):
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 3_000_000)
    rec = json.loads((m9 / "flow_refresh.jsonl").read_text())
    rec["replaced"] = ["grt183_make.sh"]                                                       # a real rt and time, the file only as a plain string: no `new`
    (m9 / "flow_refresh.jsonl").write_text(json.dumps(rec) + "\n")
    assert M9_FLOW_READ(m9) is None
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))


def test_an_existing_receipt_wins_over_a_refresh_record(prov, tmp_path, capsys):
    """a kit that has its receipt and ALSO a refresh record is judged on the receipt (the record never overrides it)"""
    root, m11, m9, exc = ready(prov, tmp_path)
    refresh_record(m9, 9_000_000_000)                                                          # a record far newer than the log: irrelevant when the receipt is there
    edit_both(m11, m9)
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))                                              # the receipt's sha says the placement changed: the record cannot save it


@pytest.mark.parametrize("order", ["honest then forged", "forged then honest", "honest twice"])
def test_every_item_naming_the_wrapper_must_carry_its_blob_id(prov, capsys, order):
    """the rule (review of #383): a record counts only if EVERY item whose file is grt183_make.sh has `new` = the kit wrapper's blob id; one forged item refuses the record,
    whichever position it has (a last-item-only check let [forged, honest] through)"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 3_000_000)
    rec = json.loads((m9 / "flow_refresh.jsonl").read_text())
    honest = dict(rec["replaced"][0])
    forged = dict(honest, new=T.X.blob12(b"forged"))
    rec["replaced"] = {"honest then forged": [honest, forged], "forged then honest": [forged, honest], "honest twice": [honest, dict(honest)]}[order]
    (m9 / "flow_refresh.jsonl").write_text(json.dumps(rec) + "\n")
    if order == "honest twice":
        assert M9_FLOW_READ(m9) == 3_000_000
        assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    else:
        assert M9_FLOW_READ(m9) is None
        refused(capsys, "M9-PAIR", addp(m11, m9, exc))


def test_a_receipt_wins_over_a_refresh_record_and_the_row_says_receipt(prov, tmp_path, capsys):
    """review of #383: a kit with a valid receipt AND a refresh record that would qualify (wrapper newer than the log) is judged on the receipt: the row carries the receipt label"""
    root, m11, m9, exc = ready(prov, tmp_path)
    os.utime(m9 / "grt183_make.sh", (9_000_000, 9_000_000))                                    # the wrapper is newer than the log, so the fallback WOULD apply
    refresh_record(m9, 9_000_000)
    assert M9_FLOW_READ(m9) == 9_000_000
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    row = exc.read_text().splitlines()[-1]
    assert "m9 run receipt sha256" in row and "refreshed after log" not in row


def test_the_shipped_table_is_the_wrapper_history():
    """the table equals `git log` over the wrapper path (plus the working-tree file): tools/die_plan/gen_grt183_make_blobs.py regenerates it; skips without history"""
    import gen_grt183_make_blobs as GEN
    try:
        want = GEN.table_text(GEN.history_ids())
    except (OSError, RuntimeError, subprocess.CalledProcessError):
        pytest.skip("the git history of grt183_make.sh is not available")
    assert open(GEN.TABLE).read() == want, "run tools/die_plan/gen_grt183_make_blobs.py"


@pytest.mark.parametrize("name", ["not_grt183_make.sh", "grt183_make.sh.orig", "xgrt183_make.sh", "grt183_make.shx"])
def test_only_the_exact_file_name_grt183_make_sh_counts(prov, capsys, name):
    """the match is the file's basename, exactly: a longer name that ends / starts with it is another file"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    refresh_record(m9, 3_000_000, files=(name,), src="physical/common_flow/grt183_make.sh", with_new=True, new=T.X.blob12((m9 / "grt183_make.sh").read_bytes()))
    assert M9_FLOW_READ(m9) is None
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
