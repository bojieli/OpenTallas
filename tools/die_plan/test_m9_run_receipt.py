"""P9 (COORD 12-19): an M10 / M11 exception row cites an M9 GRT failure; the cite is bound to what the M9 RUN recorded, not to a file mtime (a `touch` defeated the mtime
rule).  grt183_make.sh -- the GRT stage's own wrapper, run for real here with a fake make -- writes <kit>/grt_run_receipt.json with the sha256 of the macro placement it
routed, before the stage starts.  m11_exception.py reads that receipt: the M9 kit's macro placement must still have that sha256, the receipt must say M9, and the cited
log must not be older than the receipt.  A kit run before the receipt existed falls back to the mtime rule and the row says so.
    python3 -m pytest -q tools/die_plan/test_m9_run_receipt.py"""
import hashlib
import json
import os
import subprocess

import pytest

import test_grt183_kit as G
import test_m11_exception as T
from test_m11_exception import env  # noqa: F401  (a fixture prov builds on)
from test_m11_exception_provisional import NEW, addp, prov, refused  # noqa: F401  (prov is a fixture)

H = T.H


def run_grt(m9, tmp_path, *args):
    """the GRT stage wrapper, for real, in the M9 kit directory (fake make)"""
    s = tmp_path / "scripts"
    s.mkdir(exist_ok=True)
    (s / "global_route.tcl").write_text(G.GRT)
    (m9 / "grt183_resume.tcl").write_text("# hook\n")
    f = tmp_path / "fake_make.sh"
    f.write_text("#!/bin/bash\nexit 0\n")
    e = dict(os.environ, OT_GRT183_WORK=str(m9), OT_GRT183_SCRIPTS=str(s))
    return subprocess.run(["bash", str(G.W), "bash", str(f), *(args or ("grt",))], env=e, capture_output=True, text=True)


def receipt(m9):
    return json.loads((m9 / "grt_run_receipt.json").read_text())


def newer_log(m9, t):
    """the cited M9 log is written by the stage, i.e. after the receipt"""
    log = m9 / T.GRT9
    os.utime(log, (t, t))
    return log


def test_the_grt_wrapper_writes_the_receipt_before_the_stage(prov, tmp_path):
    root, m11, m9, exc = prov
    p = run_grt(m9, tmp_path)
    assert p.returncode == 0, p.stdout + p.stderr
    r = receipt(m9)
    assert r["schema"] == "opentallas.grt_run_receipt.v1" and r["by"] == "grt183_make.sh" and r["max_routing_layer"] == "M9"
    assert r["macro_place_sha256"] == hashlib.sha256((m9 / "macro_place.tcl").read_bytes()).hexdigest() and r["macro_place_file"] == "macro_place.tcl"
    assert not (m9 / ".grt_run_receipt.json.tmp").exists()


def test_a_wrapper_that_cannot_write_the_receipt_still_runs_the_stage(tmp_path):
    k, r, l, s = G.kit(tmp_path)                                         # a kit with no macro placement and a plain config
    p = G.run(k, s, G.fake(tmp_path, "exit 0\n"), "grt")
    assert p.returncode == 0 and G.calls(k) == ["cts grt"]
    rec = json.loads((k / "grt_run_receipt.json").read_text())
    assert rec["macro_place_sha256"] is None and rec["max_routing_layer"] is None            # nothing to hash: recorded as null, never invented
    (k / "config.mk").unlink()
    assert G.run(k, s, G.fake(tmp_path, "exit 0\n"), "grt").returncode == 0                       # no config.mk at all: still no stop


def test_a_cite_bound_to_the_receipt_is_accepted_and_the_row_says_so(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    run_grt(m9, tmp_path)
    newer_log(m9, os.stat(m9 / "grt_run_receipt.json").st_mtime + 10)
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert "m9 run receipt sha256 %s" % receipt(m9)["macro_place_sha256"] in exc.read_text()


def test_a_touched_edit_is_refused_by_the_receipt_where_the_mtime_rule_passed(prov, tmp_path, capsys):
    """a comment appended to macro_place.tcl in both kits, mtimes put back (touch -d): the mtime rule cannot see it, the receipt's sha256 does"""
    root, m11, m9, exc = prov
    run_grt(m9, tmp_path)
    newer_log(m9, os.stat(m9 / "grt_run_receipt.json").st_mtime + 10)
    for k in (m11, m9):
        with open(k / "macro_place.tcl", "ab") as fh:
            fh.write(b"# nudge\n")
        os.utime(k / "macro_place.tcl", (1_000_000, 1_000_000))                                 # put the old mtime back
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert "GRT run receipt says the run routed" in err
    assert exc.read_bytes() == before
    (m9 / "grt_run_receipt.json").unlink()                                                      # the same kits with no receipt: the old rule is fooled (stated)
    assert addp(m11, m9, exc) == 0


def test_no_receipt_falls_back_to_the_mtime_rule_and_the_row_says_so(prov, capsys):
    root, m11, m9, exc = prov
    assert not (m9 / "grt_run_receipt.json").exists()
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err
    assert "m9 receipt none (mtime rule)" in exc.read_text()


@pytest.mark.parametrize("what", ["layer", "null sha", "garbled", "wrong schema", "old log"])
def test_a_receipt_that_does_not_bind_the_cite_refuses(prov, tmp_path, capsys, what):
    root, m11, m9, exc = prov
    run_grt(m9, tmp_path)
    p = m9 / "grt_run_receipt.json"
    rt = os.stat(p).st_mtime
    newer_log(m9, rt + 10)
    r = json.loads(p.read_text())
    if what == "layer":
        r["max_routing_layer"] = "M10"
    elif what == "null sha":
        r["macro_place_sha256"] = None
    elif what == "wrong schema":
        r["schema"] = "x"
    if what == "garbled":
        p.write_text("{nope")
    elif what == "old log":
        newer_log(m9, rt - 1000)                                                                # the cited log is an earlier run's
    else:
        p.write_text(json.dumps(r))
        os.utime(p, (rt, rt))
    before = exc.read_bytes()
    refused(capsys, "M9-PAIR", addp(m11, m9, exc))
    assert exc.read_bytes() == before


def test_the_full_row_and_the_receipt_note(prov, tmp_path, capsys):
    root, m11, m9, exc = prov
    run_grt(m9, tmp_path)
    newer_log(m9, os.stat(m9 / "grt_run_receipt.json").st_mtime + 10)
    ran = T.make_kit(root, "c1x_t6.m11o", (T.FIX / "m11_config.mk").read_text())
    assert T.add(ran, m9, exc) == 0, capsys.readouterr().err
    assert "m9 run receipt sha256" in exc.read_text().splitlines()[-1]


def test_a_receipt_that_cannot_be_written_never_stops_the_stage(prov, tmp_path):
    root, m11, m9, exc = prov
    (m9 / "grt_run_receipt.json").mkdir()                                       # os.replace onto a directory fails
    p = run_grt(m9, tmp_path)
    assert p.returncode == 0 and "OT_GRT_RECEIPT NOT_WRITTEN (report only)" in p.stdout
