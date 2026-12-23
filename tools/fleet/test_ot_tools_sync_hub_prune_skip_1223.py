"""COORD 12-23: the hub snapshot prune also runs when a host was skipped for low disk; the build-host prune keeps its strict rule; a failed copy blocks both."""
import importlib.machinery
import importlib.util
import json
import os
import sys
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def load():
    loader = importlib.machinery.SourceFileLoader("ots_hub_prune_skip", os.path.join(HERE, "ot-tools-sync"))
    spec = importlib.util.spec_from_loader("ots_hub_prune_skip", loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


ots = load()
SKIP = "epyc8:SKIP 14 GB free < 50 GB (OT_RT_HOST_MIN_FREE_GB); not copied"


def run_rollout(tmp_path, notes, diffs=()):
    name = "a" * 12
    rt = tmp_path / "rt"
    rt.mkdir()
    (rt / f"{name}.manifest.json").write_text(json.dumps({"files": {}}))
    calls, logs = [], []
    with mock.patch.object(ots, "RT", rt), mock.patch.object(ots, "KEEP", 10), \
            mock.patch.object(ots, "sync_hosts", lambda *a, **k: list(notes)), \
            mock.patch.object(ots, "installed_diffs", lambda *a, **k: list(diffs)), \
            mock.patch.object(ots, "rollout_receipt", lambda *a, **k: {"hosts": ["h1"]}), \
            mock.patch.object(ots, "names_in_use_text", lambda: ""), mock.patch.object(ots, "pins_live_log", lambda: None), \
            mock.patch.object(ots, "prune_build_hosts", lambda pins: calls.append("hosts")), \
            mock.patch.object(ots, "prune_snapshots", lambda *a, **k: calls.append("hub")), \
            mock.patch.object(ots, "AUTO_DEDUPE", False), mock.patch.object(ots, "log", logs.append):
        ots.deliver_rollout("0" * 40, "", ["h1"])
    return calls, logs


def test_unit_hub_prune_allowed():
    A = ots.ALERT_NOTE
    assert ots.hub_prune_allowed(["h:ok", SKIP, A])
    assert not ots.hub_prune_allowed(["h:ok", "epyc9:FAIL rsync rc=23"])
    assert not ots.hub_prune_allowed(["h:ok", "some other note"])
    assert not ots.prune_allowed(["h:ok", SKIP])          # the build-host rule is unchanged


def test_skipped_host_hub_prunes_but_build_hosts_do_not_and_state_is_logged(tmp_path):
    calls, logs = run_rollout(tmp_path, ["h1:ok", SKIP])
    assert calls == ["hub"]
    assert any("skipped for low disk" in m and "epyc8" in m for m in logs)


def test_failed_host_blocks_both(tmp_path):
    assert run_rollout(tmp_path, ["h1:ok", "epyc9:FAIL rsync rc=23"])[0] == []


def test_all_ok_prunes_both_no_skip_line(tmp_path):
    calls, logs = run_rollout(tmp_path, ["h1:ok"])
    assert calls == ["hosts", "hub"] and not any("skipped for low disk" in m for m in logs)


def test_a_state_word_inside_another_hosts_note_never_counts_1223():
    """#808 review: ':SKIP ' / ':ok' were matched as substrings, so 'b:FAIL rsync x:SKIP y' allowed a prune"""
    S = ots
    for bad in ("b:FAIL rsync x:SKIP y", "b:FAIL rsync x:ok", "smoke failed a:ok", "b:FAILED x:SKIP y"):
        assert not S.hub_prune_allowed(["a:ok", bad]), bad
        assert not S.prune_allowed(["a:ok", bad]), bad
    assert S.hub_prune_allowed(["a:ok", "b:SKIP 15 GB free < 50 GB"]) and not S.prune_allowed(["a:ok", "b:SKIP 15 GB free"])
