"""TOOL-SCHED 11-29: inside a wave step the wait-state posts run in a background thread; the caller does not wait for post.sh."""
import threading

import hub_post as HP


def test_background_post_does_not_block_and_is_capped(monkeypatch):
    release, done = threading.Event(), []
    monkeypatch.setattr(HP, "BACKGROUND", [True])
    monkeypatch.setattr(HP, "_QUEUED", [0])
    monkeypatch.setattr(HP, "_POOL", [None])
    monkeypatch.setattr(HP, "BACKGROUND_MAX", 2)
    monkeypatch.setattr(HP, "_post_real", lambda lane, text, hub: release.wait(20) and done.append(text))
    assert HP.post("KIT-WAVE", "a", background=True) and HP.post("KIT-WAVE", "b", background=True)
    assert done == []                                       # returned while the post still runs
    assert not HP.budget_ok(background=True)
    assert not HP.post("KIT-WAVE", "c", background=True)    # over the cap: not queued, the caller retries next tick
    release.set()
    HP._POOL[0].shutdown(wait=True)
    assert done == ["a", "b"]


def test_inline_outside_a_step(monkeypatch):
    done = []
    monkeypatch.setattr(HP, "BACKGROUND", [False])
    monkeypatch.setattr(HP, "_post_real", lambda lane, text, hub: done.append(text) or True)
    assert HP.post("KIT-WAVE", "a", background=True) and done == ["a"]
