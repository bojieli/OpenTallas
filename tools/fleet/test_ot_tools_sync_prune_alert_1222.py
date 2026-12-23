"""COORD 12-22: the post-sync prune also runs when the only non-ok note is the installed-tools ALERT; any other failure still blocks it."""
import importlib.machinery
import importlib.util
import json
import os
import sys
from pathlib import Path
from unittest import mock

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def load():
    loader = importlib.machinery.SourceFileLoader("ots_prune_alert", os.path.join(HERE, "ot-tools-sync"))
    spec = importlib.util.spec_from_loader("ots_prune_alert", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


ots = load()


def test_prune_allowed_only_waves_through_the_alert_note():
    A = ots.ALERT_NOTE
    assert ots.prune_allowed([]) and ots.prune_allowed(["h1:ok", "h2:ok"]) and ots.prune_allowed(["h1:ok", A])
    for bad in (["h1:FAILED rsync"], ["h1:ok", "h2:SKIP 6 GB free"], ["h1:ok", A, "h2:FAILED x"], ["ALERT something else"], [A + " extra"]):
        assert not ots.prune_allowed(bad), bad


def run_rollout(tmp_path, notes, diffs):
    name = "a" * 12
    rt = tmp_path / "rt"
    rt.mkdir()
    (rt / f"{name}.manifest.json").write_text(json.dumps({"files": {}}))
    calls = []
    with mock.patch.object(ots, "RT", rt), mock.patch.object(ots, "KEEP", 10), \
            mock.patch.object(ots, "sync_hosts", lambda *a, **k: list(notes)), \
            mock.patch.object(ots, "installed_diffs", lambda *a, **k: list(diffs)), \
            mock.patch.object(ots, "rollout_receipt", lambda *a, **k: {"hosts": ["h1"]}), \
            mock.patch.object(ots, "names_in_use_text", lambda: ""), mock.patch.object(ots, "pins_live_log", lambda: None), \
            mock.patch.object(ots, "prune_build_hosts", lambda pins: calls.append("hosts")), \
            mock.patch.object(ots, "prune_snapshots", lambda *a, **k: calls.append("hub")), \
            mock.patch.object(ots, "AUTO_DEDUPE", False), mock.patch.object(ots, "log", lambda m: None):
        ots.deliver_rollout(name * 1 + "0" * 28, "", ["h1"])
    return calls


def test_the_alert_alone_does_not_stop_the_prune(tmp_path):
    assert run_rollout(tmp_path, ["h1:ok"], ["epyc10 /usr/local/bin/ot-heavy differs from main (live-only copy)"]) == ["hosts", "hub"]


def test_no_alert_prunes_as_before(tmp_path):
    assert run_rollout(tmp_path, ["h1:ok"], []) == ["hosts", "hub"]


def test_a_failed_host_with_the_alert_still_blocks_the_prune(tmp_path):
    assert run_rollout(tmp_path, ["h1:FAILED rsync rc=23"], ["x differs"]) == []


def test_a_skipped_host_blocks_the_build_host_prune_only(tmp_path):
    assert run_rollout(tmp_path, ["h1:SKIP 6 GB free < 50 GB"], []) == ["hub"]      # COORD 12-23: the hub prune no longer waits for a low-disk host
