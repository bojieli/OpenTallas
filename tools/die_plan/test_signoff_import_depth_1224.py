"""TOOLFIX 12-24 (COORD): signoff.py copied into a kit and mounted at a short container path (/work/signoff.py: parents has 2 entries) died with an
IndexError at import (module-level Path(__file__).resolve().parents[2]) before any 5_x step.  The memory-macro directory is resolved when it is needed."""
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
SRC = (HERE / "signoff.py").read_text()
sys.path.insert(0, str(HERE))


def load_as(fake_path, env=None, monkeypatch=None):
    """execute signoff.py's source as if the file sat at fake_path (the path need not exist); -> the module namespace"""
    if monkeypatch is not None:
        monkeypatch.delenv("OT_MEMORY_MACROS_DIR", raising=False)
        for k, v in (env or {}).items():
            monkeypatch.setenv(k, v)
    ns = {"__file__": str(fake_path), "__name__": "signoff_depth_probe"}
    exec(compile(SRC, str(fake_path), "exec"), ns)
    return ns


@pytest.mark.parametrize("where", ["/work/signoff.py", "/signoff.py", "/a/b/signoff.py"])
def test_import_works_at_short_paths(where, monkeypatch):
    ns = load_as(where, monkeypatch=monkeypatch)
    assert callable(ns["memory_macros_dir"])


def test_short_path_names_the_variable_and_does_not_prove_absence(monkeypatch, tmp_path):
    ns = load_as("/work/signoff.py", monkeypatch=monkeypatch)
    roots, reason = ns["_lib_search_roots"](kit=tmp_path)
    assert not roots[0].is_dir()
    assert reason and "OT_MEMORY_MACROS_DIR" in reason and "missing" in reason


def test_env_variable_wins_at_a_short_path(monkeypatch, tmp_path):
    ns = load_as("/work/signoff.py", env={"OT_MEMORY_MACROS_DIR": str(tmp_path)}, monkeypatch=monkeypatch)
    roots, reason = ns["_lib_search_roots"](kit=tmp_path)
    assert roots[0] == tmp_path and reason is None


def test_normal_location_is_unchanged(monkeypatch):
    ns = load_as(HERE / "signoff.py", monkeypatch=monkeypatch)
    assert ns["memory_macros_dir"]() == HERE.parents[1] / "physical" / "asap7_memory_macros_v2"


def test_env_variable_set_after_import_is_honoured(monkeypatch, tmp_path):
    ns = load_as("/work/signoff.py", monkeypatch=monkeypatch)
    monkeypatch.setenv("OT_MEMORY_MACROS_DIR", str(tmp_path))
    assert ns["memory_macros_dir"]() == tmp_path


def test_internal_core_guard_source_does_not_index_error_at_work(monkeypatch, tmp_path):
    ns = load_as("/work/signoff.py", monkeypatch=monkeypatch)
    assert ns["internal_core_guard_source"](tmp_path) is None
