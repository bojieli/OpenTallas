"""P-AUTOPILOT-TICK-OVERRUN: launch_safe refusal cache within one tick"""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402


class FakeAP:
    DRY = False
    COORD = None

    def log(self, m):
        pass


def setup(monkeypatch, tmp_path, result=None):
    calls = []
    monkeypatch.setattr(KW, "_launch_safe_run", lambda AP, cfg, st, die, r, hub, delay_s=0.0: calls.append((die, r["item"])) or (result(die, r) if result else None))
    rt = ["a" * 40]
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/x", rt[0]))
    monkeypatch.setattr(KW, "tools_content_key", lambda *a, **k: rt[0], raising=False)   # the key carries the tool content, not the rt sha
    KW.launch_safe_cache_clear()
    spec_dir = tmp_path / "att"
    spec_dir.mkdir(exist_ok=True)
    (spec_dir / "spec.json").write_text("{}")
    cfg = {"dies": {"s81": {"event": "e1", "only_items": ["a", "b"], "hold_items": {}}, "kv": {"event": "e2"}}, "_unblocks": []}
    st = {"items": {"s81|e1|a|b1": {"die": "s81", "item": "a", "dir": str(spec_dir), "attempt": 1, "status": "FAILED"}}}
    r = {"item": "a", "block_sha": "b1", "kind": "type"}
    return calls, rt, cfg, st, r, spec_dir


def go(cfg, st, die, r):
    return KW.launch_safe(FakeAP(), cfg, st, die, r, "hub")


def test_second_call_served_from_cache(monkeypatch, tmp_path):
    calls, rt, cfg, st, r, _ = setup(monkeypatch, tmp_path)
    assert go(cfg, st, "s81", r) is None
    assert go(cfg, st, "s81", dict(r)) is None
    assert len(calls) == 1


def test_changed_inputs_miss(monkeypatch, tmp_path):
    calls, rt, cfg, st, r, sd = setup(monkeypatch, tmp_path)
    go(cfg, st, "s81", r)
    rt[0] = "b" * 40                                              # rt sha
    go(cfg, st, "s81", r); assert len(calls) == 2
    go(cfg, st, "s81", dict(r, block_sha="b2")); assert len(calls) == 3          # plan sha
    (sd / "spec.json").write_text('{"x": 1, "pad": "more bytes"}')                # spec content (mtime / size)
    go(cfg, st, "s81", r); assert len(calls) == 4
    c2 = copy.deepcopy(cfg); c2["dies"]["s81"]["hold_items"] = {"a": "hold"}      # hold flag
    go(c2, st, "s81", r); assert len(calls) == 5
    c3 = copy.deepcopy(cfg); c3["dies"]["s81"]["only_items"] = []                 # only_items
    go(c3, st, "s81", r); assert len(calls) == 6
    st2 = copy.deepcopy(st); next(iter(st2["items"].values()))["status"] = "RUNNING"   # state row
    go(cfg, st2, "s81", r); assert len(calls) == 7
    c4 = copy.deepcopy(cfg); c4["_alt_spent"] = {"epyc7": ["s81"]}                # tick field
    go(c4, st, "s81", r); assert len(calls) == 8


def test_other_die_or_item_misses(monkeypatch, tmp_path):
    calls, rt, cfg, st, r, _ = setup(monkeypatch, tmp_path)
    go(cfg, st, "s81", r)
    go(cfg, st, "kv", r); assert len(calls) == 2
    go(cfg, st, "s81", dict(r, item="b")); assert len(calls) == 3


def test_launch_result_is_never_cached_and_keeps_input_refusals(monkeypatch, tmp_path):
    out = {"s81": None}
    calls, rt, cfg, st, r, _ = setup(monkeypatch, tmp_path, result=lambda die, r_: out.get(die) if r_["item"] == "a" else {"unit": "u"})
    go(cfg, st, "s81", r)                                         # refusal cached
    go(cfg, st, "s81", dict(r, item="b"))                         # launches: TICK-FAST 11-29 an input refusal is not a host figure, it stays
    assert len(KW.LAUNCH_SAFE_CACHE) == 1
    go(cfg, st, "s81", r); assert len(calls) == 2
    go(cfg, st, "s81", dict(r, item="b")); assert len(calls) == 3  # a launch is never served from the cache
    out["kv"] = {"unit": "u"}
    go(cfg, st, "kv", r); go(cfg, st, "kv", r); assert len(calls) == 5


def test_tick_start_clears(monkeypatch, tmp_path):
    calls, rt, cfg, st, r, _ = setup(monkeypatch, tmp_path)
    go(cfg, st, "s81", r)
    KW.launch_safe_cache_clear()
    go(cfg, st, "s81", r); assert len(calls) == 2
