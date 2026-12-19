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
import shutil
import subprocess
import time

import pytest

import test_grt183_kit as G
import test_m11_exception as T
from test_m11_exception import env, hub, stopped  # noqa: F401  (fixtures prov, the waiver test and the cancel-cite test build on)
from test_m11_exception_provisional import NEW, addp, prov, refused  # noqa: F401  (prov is a fixture)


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


def test_a_deleted_receipt_does_not_reopen_the_mtime_rule_for_a_new_wrapper_kit(prov, tmp_path, capsys):
    """review blocker: rm grt_run_receipt.json -> rc 0 on a touched edit"""
    root, m11, m9, exc = ready(prov, tmp_path)
    edit_both(m11, m9)
    (m9 / "grt_run_receipt.json").unlink()
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "receipt-writing grt183_make.sh" in err and "no grt_run_receipt.json" in err and exc.read_bytes() == before
    assert "a full M9 re-run from floorplan (a GRT-only re-run records a resume receipt, which is refused)" in err
    (m9 / "grt183_make.sh").write_text("# the old wrapper\n")                                               # replacing the wrapper too: the same-uid residual (stated)
    assert addp(m11, m9, exc) == 0


def test_a_kit_whose_wrapper_predates_the_receipt_falls_back_and_the_row_says_so(prov, capsys):
    root, m11, m9, exc = prov
    (m9 / "grt183_make.sh").write_text("#!/bin/bash\n# an older wrapper: no receipt\n")
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert "m9 receipt none (kit wrapper predates it; mtime rule)" in exc.read_text()
    assert not (m9 / "grt_run_receipt.json").exists()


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
    (m9 / "grt183_make.sh").write_text("# older wrapper\n")                                                  # without the stamp the waiver goes through the fallback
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
    (m9 / "grt183_make.sh").write_text("# old wrapper\n")
    for k in (m11, m9):
        with open(k / "macro_place.tcl", "ab") as fh:
            fh.write(b"# nudge\n")
        os.utime(k / "macro_place.tcl", (3_000_000, 3_000_000))                                           # newer than the M9 log (2,000,000)
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "newer than the evidence of its failure" in err and exc.read_bytes() == before


# ---- a wrapper refreshed AFTER the M9 failure (COORD 12-19, review point 4) ----------------------------------------------------------------
LABEL = "m9 receipt none (wrapper refreshed after log; mtime rule)"


def refresh_record(m9, epoch, zone="UTC", files=("grt183_make.sh",)):
    """one record as tools/autopilot/kit_flow_refresh.py appends it: {t, stage, replaced: [{file, ...}]}"""
    t = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(epoch + {"UTC": 0, "PST": -8 * 3600}[zone])) + " " + zone
    with open(m9 / "flow_refresh.jsonl", "a") as fh:
        fh.write(json.dumps({"t": t, "stage": "grt", "sha": "abc", "replaced": [{"file": f, "from": "rt"} for f in files], "host": "h"}) + "\n")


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
    (m9 / "grt183_make.sh").write_text("# an older wrapper\n")                                               # an old-wrapper kit keeps its old behaviour on this path
    assert addp(m11, m9, exc, cite=cite, fs9=T.ssh_as("epyc14")) == 0, capsys.readouterr().err


def test_the_refresh_record_names_the_wrapper_by_path_or_by_plain_string(prov, capsys):
    """kit_flow_refresh records `replaced` items as dicts with a file name that may carry a directory, and older ones as plain strings: both name grt183_make.sh"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    f = m9 / "flow_refresh.jsonl"
    f.write_text(json.dumps({"t": "1970-02-04 00:00:00 UTC", "replaced": [{"file": "physical/common_flow/grt183_make.sh"}]}) + "\n")
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    root2 = exc.read_text().count("\n")
    assert root2 > 0
    for k in (m11, m9):
        pass
    f.write_text(json.dumps({"t": "1970-02-04 00:00:00 UTC", "replaced": ["tools/x/grt183_make.sh"]}) + "\n")
    assert M9_FLOW_READ(m9) is not None


def M9_FLOW_READ(m9):
    return T.X.flow_refresh_of_wrapper(T.X.Fs(""), str(m9))


def test_an_unknown_zone_is_never_read_as_utc(prov, capsys):
    """the zone name decides the epoch: XYZ read as UTC would put this record AFTER the log (the bug); it is not a refresh the writer can place in time"""
    root, m11, m9, exc = prov
    refreshed_kit(m9, 3_000_000, record=False)
    (m9 / "flow_refresh.jsonl").write_text(json.dumps({"t": "1970-02-04 00:00:00 XYZ", "replaced": [{"file": "grt183_make.sh"}]}) + "\n")
    assert M9_FLOW_READ(m9) is None
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    (m9 / "flow_refresh.jsonl").write_text(json.dumps({"t": "1970-02-04 00:00:00 UTC", "replaced": [{"file": "grt183_make.sh"}]}) + "\n")
    assert M9_FLOW_READ(m9) == 2_937_600                                                          # the same record in a known zone is read
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
