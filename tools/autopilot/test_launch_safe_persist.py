"""CROSS-TICK launch_safe refusal cache: persisted refusals, key without the rt sha, with tools_content_key"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


class FakeAP:
    DRY = False
    COORD = None

    def __init__(self, d):
        self.AP_DIR = d
        self.lines = []

    def log(self, m):
        self.lines.append(m)


def setup(monkeypatch, tmp_path, result=None):
    calls = []
    monkeypatch.setattr(KW, "_launch_safe_run", lambda AP, cfg, st, die, r, hub, delay_s=0.0: calls.append((die, r["item"])) or (result(die, r) if result else None))
    rt = ["a" * 40]
    tools = ["t1"]
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/x", rt[0]))
    monkeypatch.setattr(KW, "tools_content_key", lambda *a, **k: tools[0], raising=False)
    KW.launch_safe_cache_clear()
    apd = tmp_path / "ap"
    apd.mkdir()
    cfg = {"dies": {"s81": {"event": "e1", "only_items": ["a", "b"], "hold_items": {}}}, "_unblocks": []}
    st = {"items": {}}
    r = {"item": "a", "block_sha": "b1", "kind": "type"}
    return calls, rt, tools, cfg, st, r, FakeAP(apd), apd


def go(AP, cfg, st, r, die="s81"):
    return KW.launch_safe(AP, cfg, st, die, r, "hub")


def new_process():
    KW.launch_safe_cache_clear()
    KW.LAUNCH_SAFE_STATS.update(real=0, hit=0, persisted_hit=0)


def test_refusal_persisted_and_hit_in_new_process(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    assert go(AP, cfg, st, r) is None
    assert (apd / KW.LAUNCH_SAFE_FILE).exists()
    new_process()
    assert go(AP, cfg, st, dict(r)) is None
    assert len(calls) == 1
    assert KW.LAUNCH_SAFE_STATS["hit"] == 1 and KW.LAUNCH_SAFE_STATS["persisted_hit"] == 1
    assert "persisted_hit=1" in KW.launch_safe_stats_line()


def test_rt_sha_change_does_not_invalidate_tools_change_does(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    go(AP, cfg, st, r)
    new_process()
    rt[0] = "b" * 40
    go(AP, cfg, st, r)
    assert len(calls) == 1
    new_process()
    tools[0] = "t2"
    go(AP, cfg, st, r)
    assert len(calls) == 2


def test_changed_input_invalidates_across_processes(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    go(AP, cfg, st, r)
    new_process()
    c2 = copy.deepcopy(cfg)
    c2["dies"]["s81"]["hold_items"] = {"a": "hold"}
    go(AP, c2, st, r)
    assert len(calls) == 2
    new_process()
    go(AP, cfg, st, dict(r, block_sha="b2"))
    assert len(calls) == 3


def test_permission_never_persisted_and_launch_keeps_input_refusals(monkeypatch, tmp_path):
    out = {"a": None}
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path, result=lambda die, r_: out.get(r_["item"], {"unit": "u"}))
    go(AP, cfg, st, r)                                  # refusal persisted
    assert len(json.loads((apd / KW.LAUNCH_SAFE_FILE).read_text())["entries"]) == 1
    assert go(AP, cfg, st, dict(r, item="b")) == {"unit": "u"}
    assert len(json.loads((apd / KW.LAUNCH_SAFE_FILE).read_text())["entries"]) == 1   # TICK-FAST 11-29: a launch moves hosts, not inputs
    new_process()
    assert go(AP, cfg, st, dict(r, item="b")) == {"unit": "u"}      # a permission is run again, never served
    assert len(calls) == 3


def test_corrupt_file_is_empty_cache(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    (apd / KW.LAUNCH_SAFE_FILE).write_text("{not json")
    assert go(AP, cfg, st, r) is None
    assert len(calls) == 1
    new_process()
    assert go(AP, cfg, st, r) is None                   # the rewritten file is valid and hits
    assert len(calls) == 1


def test_expired_and_capped_entries_dropped(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    import time
    f = apd / KW.LAUNCH_SAFE_FILE
    f.write_text(json.dumps({"v": 1, "entries": {"old": time.time() - KW.LAUNCH_SAFE_TTL_S - 5, "new": time.time()}}))
    go(AP, cfg, st, r)
    ent = json.loads(f.read_text())["entries"]
    assert "old" not in ent and "new" in ent
    monkeypatch.setattr(KW, "LAUNCH_SAFE_MAX_ENTRIES", 2)
    go(AP, cfg, st, dict(r, item="b"))
    assert len(json.loads(f.read_text())["entries"]) == 2


def test_profile_line_for_first_calls_only(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    for i in range(5):
        go(AP, cfg, st, dict(r, item=f"i{i}"))
    assert len([m for m in AP.lines if m.startswith("KW-LAUNCH-SAFE-PROFILE")]) == KW.LAUNCH_SAFE_PROFILE_N


def test_no_ap_dir_no_file(monkeypatch, tmp_path):
    calls, rt, tools, cfg, st, r, AP, apd = setup(monkeypatch, tmp_path)
    del AP.AP_DIR
    assert go(AP, cfg, st, r) is None and go(AP, cfg, st, r) is None
    assert len(calls) == 1 and not list(apd.iterdir())
