"""A host below its disk limit goes on with work that already ran there; a folder made a minute ago is new work (COORD 12-25)."""
import importlib.machinery
import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import disk_rate as DR
import drain_work as W

NOW = time.time()


@pytest.fixture
def host(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    (tmp_path / "home/.local/state").mkdir(parents=True)
    kit = tmp_path / "lane/kit"
    (kit / "run/results/asap7/x/base").mkdir(parents=True)
    (kit / "config.mk").write_text("x")
    return kit


def low(host, since, checked=None):
    p = Path(os.path.expanduser(W.LOW))
    p.write_text("%s %d %d\n" % (host, since, NOW if checked is None else checked))


def rec(d, start, rc):
    p = Path(os.path.expanduser(W.STATE)) / W.key(str(d))
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a") as f:
        f.write("%d %d %d\n" % (start, start + 5, rc))


def odb(kit, name="3_place.odb", t=None):
    p = kit / "run/results/asap7/x/base" / name
    p.write_text("db")
    if t:
        os.utime(p, (t, t))


def test_a_folder_made_after_the_fall_is_new_work(host):
    """S81-LINT ports, epyc10: mkdir at 03:07, admitted at once, 133 of 150 GB"""
    low(host, NOW - 7200)
    d = host.parent / "ports"
    d.mkdir()
    (d / "job.sh").write_text("x")
    (d / "input.def").write_text("x")
    ok, why = W.check(str(d))
    assert not ok and why == "no job was admitted here before"


@pytest.mark.parametrize("files", [(), ("run.log",), ("ot-run.job.json",), ("job.sh", "run.out"), ("empty.odb",)])
def test_only_logs_and_scripts_are_no_earlier_work(host, files):
    """FLEET, intel2 20:49 PST: mkdir, the log opened in it, then ot-run: admitted at 116 of 140 GB.  Even an old folder with a finished job counts only with a result."""
    low(host, NOW + 60)
    d = host.parent / "m10"
    d.mkdir()
    for f in files:
        (d / f).write_text("" if f == "empty.odb" else "{}")
    rec(d, int(NOW), 0)
    assert not W.check(str(d))[0]
    (d / "3_place.odb").write_text("db")
    assert W.check(str(d))[0]


def test_a_copied_kit_with_stage_databases_is_new_work(host):
    low(host, NOW - 7200)
    odb(host, t=NOW - 86400)
    odb(host, "4_1_cts.odb")
    assert not W.check(str(host))[0]
    (host / "ot-run.job.json").write_text(json.dumps({"started": "2026-12-20T00:00:00Z"}))          # copied with the kit: from before this folder's birth
    assert not W.check(str(host))[0]


def test_an_older_folder_goes_on(host):
    low(host, NOW + 60)
    ok, why = W.check(str(host))
    assert ok and "older" in why


def test_a_stale_or_missing_entry_does_not_count_as_older(host):
    low(host, NOW + 60, checked=NOW - W.LOW_FRESH_S - 60)
    ok, why = W.check(str(host))
    assert not ok and "not known since when" in why
    os.unlink(os.path.expanduser(W.LOW))
    assert not W.check(str(host))[0]


def test_the_next_step_of_a_kit_goes_on(host):
    low(host, NOW - 7200)
    rec(host, int(NOW) - 5, 0)
    assert W.check(str(host)) == (True, "an admitted job has finished here")
    (host / "so").mkdir()
    (host / "so/x").write_text("x")
    ok, why = W.check(str(host / "so"))                                                      # a new folder inside the kit
    assert ok and why.startswith("its kit")


def test_a_failed_job_counts_only_with_a_step_it_wrote(host):
    low(host, NOW - 7200)
    odb(host, t=NOW - 3600)                                                                 # brought along, older than the job
    rec(host, int(NOW), 1)
    ok, why = W.check(str(host))
    assert not ok and why == "no admitted job finished a step here"
    odb(host, "4_1_cts.odb", t=NOW + 30)
    ok, why = W.check(str(host))
    assert ok and "4_1_cts.odb" in why


def test_a_job_that_was_never_admitted_does_not_count(host):
    low(host, NOW - 7200)
    rec(host, int(NOW), 75)
    odb(host, t=NOW + 30)
    assert not W.check(str(host))[0]


def test_the_client_side_job_file_counts_too(host):
    low(host, NOW - 7200)
    (host / "ot-run.job.json").write_text(json.dumps({"started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW))}))
    assert not W.check(str(host))[0]
    odb(host, t=NOW + 30)
    assert W.check(str(host))[0]


def test_a_neighbour_folder_is_no_kit(host):
    low(host, NOW - 7200)
    lane = host.parent
    rec(lane, int(NOW), 0)                                                                  # the lane folder has a record but no kit file
    (lane / "new").mkdir()
    (lane / "new/x").write_text("x")
    assert not W.check(str(lane / "new"))[0]


@pytest.mark.parametrize("rc", [0, 7])
def test_the_wrapper_writes_the_record(host, rc):
    subprocess.run(["bash", "-c", "(exit %d); rc=$?; %s true" % (rc, W.record_sh(str(host)))], check=True)
    (s, got), = W.jobs(str(host))
    assert got == rc and abs(s - time.time()) < 10


def ot_run():
    ld = importlib.machinery.SourceFileLoader("ot_run_dw", str(HERE / "ot-run"))
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_dw", ld))
    ld.exec_module(m)
    return m


def test_ot_run_asks_this_question(host, monkeypatch, capsys):
    M = ot_run()
    low(host, NOW - 7200)
    assert M.dir_has_data("localhost", str(host)) is False
    assert M.DRAIN_WHY["localhost"] == "no job was admitted here before"
    import host_drain as HD
    monkeypatch.setattr(M, "drain_state", lambda hosts, d=None: (HD, {h: (133, 150) for h in hosts if h == "localhost"}))
    assert M.drain_hosts(["localhost", "epyc7"], str(host), None) == ["epyc7"]
    err = capsys.readouterr().err
    import ot_deathclass as DC
    assert "no job was admitted here before" in err and DC._DRAIN_ADVISORY.sub("", err).strip() == ""        # an advisory is no reason of death
    rec(host, int(NOW), 0)
    assert M.drain_hosts(["localhost", "epyc7"], str(host), None) == ["localhost", "epyc7"]
    err = capsys.readouterr().err
    assert "an admitted job has finished here" in err and DC._DRAIN_ADVISORY.sub("", err).strip() == ""
    assert W.key(str(host)) in M.step_record_sh(str(host))
    assert "{step_record_sh(d)}" in (HERE / "ot-run").read_text()


def test_the_disk_job_keeps_the_moment_of_the_fall():
    h = {}
    f = lambda gb, now: DR.low_rows(h, "epyc10", {"/s2": gb * 1e9}, 150, now)
    assert f(160, 100) == []
    assert f(149, 700) == ["/s2 700 700"]
    assert f(120, 1300) == ["/s2 700 1300"]                                                 # still the first moment
    assert f(151, 1900) == []
    assert f(149, 2500) == ["/s2 2500 2500"]                                                # a new fall


def test_the_file_the_disk_job_writes_is_the_one_that_is_read(host, monkeypatch):
    monkeypatch.setattr(DR, "sh_host", lambda _h, cmd, run=None, timeout=0: subprocess.run(["bash", "-c", cmd], check=True))
    DR.push_low("x", ["%s %d %d" % (host, NOW + 60, NOW)])
    assert W.low_since(str(host), NOW) == int(NOW + 60)
    DR.push_low("x", [])
    assert W.low_since(str(host), NOW) is None


def test_main_writes_it_per_host(tmp_path, monkeypatch):
    monkeypatch.setattr(DR, "HIST", str(tmp_path / "h.json"))
    monkeypatch.setattr(DR, "HOSTS", ["a", "b", "c"])
    monkeypatch.setattr(DR, "sample", lambda h: {"/s2": 140e9} if h != "c" else {})
    got = {}
    DR.main(post=False, now=5000, pusher=lambda *a: None, clearer=lambda *a: None, low=lambda h, r: got.update({h: r}), caps={"a": 150, "b": 100, "c": 150})
    assert got == {"a": ["/s2 5000 5000"], "b": []}                                         # c did not answer: its file is left alone
