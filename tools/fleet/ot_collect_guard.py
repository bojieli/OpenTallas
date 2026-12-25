"""PUSH-GATE R46-19: pytest plugin for the full-suite run (-p ot_collect_guard).  A script-style test_*.py that calls sys.exit() at import raises
SystemExit inside collection, which pytest turns into INTERNALERROR and aborts the whole 2,900-file run.  During collection sys.exit is replaced by a
raise of ImportError, so that file becomes ONE named collection error and the run goes on; sys.exit is restored before any test runs."""
import sys

_real = {}


def _guard(code=None):
    raise ImportError("sys.exit(%r) at import time: script-style file, not a test module (ot_collect_guard)" % (code,))


def pytest_collectstart(collector):
    if "exit" not in _real:
        _real["exit"] = sys.exit
        sys.exit = _guard


def pytest_collection_finish(session):
    if "exit" in _real:
        sys.exit = _real.pop("exit")
