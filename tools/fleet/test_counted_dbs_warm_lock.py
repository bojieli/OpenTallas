"""TOOLFIX 12-22: counted_dbs.py --warm runs as ONE process (flock); a second run exits at once without hashing."""
import fcntl
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import counted_dbs  # noqa: E402
import ot_delete_guard as G  # noqa: E402


def test_second_warm_exits_while_first_holds_lock(tmp_path, monkeypatch):
    lock = str(tmp_path / "w.lock")
    called = []
    monkeypatch.setattr(G, "warm_odb_cache", lambda d, budget_s=None: called.append(d) or 3)
    with open(lock, "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        assert counted_dbs.warm_one_process(["/x"], lock_path=lock) is None
    assert called == []


def test_warm_runs_when_free_and_releases(tmp_path, monkeypatch):
    lock = str(tmp_path / "w.lock")
    monkeypatch.setattr(G, "warm_odb_cache", lambda d, budget_s=None: 3)
    assert counted_dbs.warm_one_process(["/x"], lock_path=lock) == 3
    assert counted_dbs.warm_one_process(["/x"], lock_path=lock) == 3     # lock was released on exit


def test_the_module_compiles_and_the_cron_line_is_inside_the_docstring():
    """PR-REVIEW-3 on #747: the cron line sat after the closing quotes of the docstring = IndentationError (the list builder and --warm were dead)"""
    import ast
    import counted_dbs
    src = open(counted_dbs.__file__).read()
    doc = ast.get_docstring(ast.parse(src))
    assert "daily cron per host" in doc and "--warm-budget-s 3000" in doc
