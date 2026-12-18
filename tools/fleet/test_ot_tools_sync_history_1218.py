"""FLEET-FIX 12-18 (P13): every sync / follow / catchup run that FAILED or MOVED rt/current leaves one history.log line with its rc and, when current moved, the PR numbers between the
two versions.  Before, a failed or skipped promotion left no line (holes 12-17 06:43-08:43, 07:23-09:31, 11:46-06:12)."""
import importlib.machinery
import importlib.util
import os
import pathlib
import sys
from unittest import mock

import pytest

HERE = pathlib.Path(__file__).resolve().parent
P = str(HERE / "ot-tools-sync")


def load(tmp):
    with mock.patch.dict(os.environ, {"OT_RT_ROOT": str(tmp)}):
        ld = importlib.machinery.SourceFileLoader("ot_tools_sync_hist", P)
        m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_tools_sync_hist", ld))
        ld.exec_module(m)
    return m


@pytest.fixture
def M(tmp_path):
    m = load(tmp_path)
    m.RT = tmp_path
    return m


def hist(tmp_path):
    p = tmp_path / "history.log"
    return p.read_text().splitlines() if p.exists() else []


def run_main(M, monkeypatch, cmd, rc, before, after, raises=False):
    seq = iter([before, after])
    monkeypatch.setattr(M, "current", lambda: next(seq))
    monkeypatch.setattr(sys, "argv", ["ot-tools-sync", cmd])

    def fake():
        if raises:
            raise SystemExit(rc)
        return rc
    monkeypatch.setattr(M, "_main", fake)
    try:
        return M.main()
    except SystemExit as e:
        return ("exit", e.code)


def test_a_failed_sync_leaves_a_line_with_its_rc(M, tmp_path, monkeypatch):
    assert run_main(M, monkeypatch, "sync", 3, "aaaaaaaaaaaa", "aaaaaaaaaaaa") == 3
    lines = hist(tmp_path)
    assert len(lines) == 1 and "hub run sync rc=3 current aaaaaaaaaaaa -> aaaaaaaaaaaa" in lines[0] and "prs=" not in lines[0]


def test_a_moved_current_leaves_a_line_with_the_pr_numbers(M, tmp_path, monkeypatch):
    monkeypatch.setattr(M, "git", lambda *a, **k: type("R", (), {"stdout": "tools: fix (#281)\nmore (#283)\nplain commit\nagain (#281)\n"})())
    run_main(M, monkeypatch, "follow", 0, "aaaaaaaaaaaa", "bbbbbbbbbbbb")
    lines = hist(tmp_path)
    assert len(lines) == 1 and "hub run follow rc=0 current aaaaaaaaaaaa -> bbbbbbbbbbbb prs=#281,#283" in lines[0]


def test_a_run_that_changed_nothing_and_succeeded_leaves_no_line(M, tmp_path, monkeypatch):
    run_main(M, monkeypatch, "follow", 0, "aaaaaaaaaaaa", "aaaaaaaaaaaa")
    run_main(M, monkeypatch, "sync", None, "aaaaaaaaaaaa", "aaaaaaaaaaaa")
    assert hist(tmp_path) == []


def test_a_system_exit_with_a_code_is_recorded_and_re_raised(M, tmp_path, monkeypatch):
    assert run_main(M, monkeypatch, "catchup", 2, "aaaaaaaaaaaa", "aaaaaaaaaaaa", raises=True) == ("exit", 2)
    assert "hub run catchup rc=2" in hist(tmp_path)[0]


def test_other_commands_are_not_wrapped(M, tmp_path, monkeypatch):
    monkeypatch.setattr(M, "current", lambda: (_ for _ in ()).throw(AssertionError("current() must not be read")))
    monkeypatch.setattr(sys, "argv", ["ot-tools-sync", "status"])
    monkeypatch.setattr(M, "_main", lambda: 0)
    assert M.main() == 0 and hist(tmp_path) == []


def test_pr_numbers_is_empty_when_git_cannot_say(M, monkeypatch):
    monkeypatch.setattr(M, "git", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no repo")))
    assert M.pr_numbers("aaaaaaaaaaaa", "bbbbbbbbbbbb") == ""
    assert M.pr_numbers("-", "bbbbbbbbbbbb") == "" and M.pr_numbers("", "b") == ""


def test_an_unwritable_history_never_fails_the_run(M, tmp_path, monkeypatch):
    M.RT = tmp_path / "does" / "not" / "exist"
    assert run_main(M, monkeypatch, "sync", 3, "a", "a") == 3
