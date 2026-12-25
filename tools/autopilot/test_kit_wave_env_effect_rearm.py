"""QC-R5 12-03: rows refused at env_effect (a generator fault) are not left behind by the caps, the parent row state or a sealed sibling job."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K
import ownership as O
import repeat_stop as RS


def _cap(why):
    e = {"state": RS.CAP_STATE, "fp": "cap|34 attempts", "why": why, "inputs": {"tools": "old"}, "tot": {"event": "ev", "n": [1]}, "att": []}
    return {"repeat_ledger": {RS.lkey("d", "i", "ev"): e}}


def test_env_effect_only_cap_released_by_new_runtime():
    st = _cap("34 failed attempts in plan event ev (one cause: env_effect|unclassified failure): PLAN item for the owner")
    assert RS.gate(st, "d", "i", {"tools": "old"}, event="ev")[0]
    assert RS.gate(st, "d", "i", {"tools": "new"}, event="ev") == (False, "", "tools:env_effect-cap")


def test_design_cap_not_released_by_new_runtime():
    st = _cap("34 failed attempts in plan event ev (one cause: route|DRT-0255): PLAN item for the owner")
    assert RS.gate(st, "d", "i", {"tools": "new"}, event="ev")[0]


def _prev(item, rt, stage):
    return {"item": item, "attempt": 1, "status": "FAIL", "class": "FLOW", "stage": stage, "block_sha": "b" + item,
            "reason": "requested environment does not reach the generated kit @env_effect", "_rt": rt}


def test_cause_cap_follows_the_runtime_for_env_effect(monkeypatch):
    cur = {"sha": "oldrt"}
    monkeypatch.setattr(K, "attempt_rt_sha", lambda p: p["_rt"])
    monkeypatch.setattr(K, "scheduler_rt", lambda: ("", cur["sha"]))
    monkeypatch.setattr(K, "so_failed", lambda r: r.get("status") == "FAIL")
    monkeypatch.setattr(K, "is_infra_fail", lambda r: False)
    cfg, st = {"dies": {"d": {}}}, {}
    assert K.cause_cap_held(cfg, st, "d", _prev("t__cl111111", "oldrt", "env_effect")) == ""
    assert "CAUSE-CAP" in K.cause_cap_held(cfg, st, "d", _prev("t__cl222222", "oldrt", "env_effect"))
    cur["sha"] = "newrt"
    assert K.cause_cap_held(cfg, st, "d", _prev("t__cl222222", "oldrt", "env_effect")) == ""
    # control: a design failure stays capped on a new runtime
    st = {}
    assert K.cause_cap_held(cfg, st, "d", _prev("t__cl111111", "oldrt", "place")) == ""
    assert "CAUSE-CAP" in K.cause_cap_held(cfg, st, "d", _prev("t__cl222222", "oldrt", "place"))


def test_env_refused_classes(monkeypatch):
    monkeypatch.setattr(K, "so_failed", lambda r: r.get("status") == "FAIL")
    types = {"p__cl1": 1, "p__cl2": 1, "q__cl3": 1}
    st = {"items": {K.item_key("d", "ev", "p__cl1", "b"): {"status": "FAIL", "stage": "env_effect"},
                    K.item_key("d", "ev", "p__cl2", "b"): {"status": "FAIL", "stage": "route"},
                    K.item_key("d", "ev", "q__cl3", "b"): {"status": "FAIL", "stage": "env_effect"}}}
    assert K.env_refused_classes(st, "d", "ev", "p", types, lambda t: "b") == {"p__cl1"}


def test_sealed_sibling_route_is_the_waves_own_job():
    base = "/s/claude/kw/items/p__cl1/attempt_8/gen/run_kit.sh"
    args = f"python3 ot-run --dir /s/claude/ot-jobs -- python3 -c x {base} route"
    src = Path(O.__file__).read_text()
    assert 'endswith("/ot-jobs")' in src
    import re
    kp = re.search(r"/items/([^/\s]+)/(?:attempt_\d+/)?gen/", args)
    row = {"owner": "KIT-WAVE-12", "item": "p", "live_job": f"ap-12ab-a1 12ab; ot-run pid 7 items/{kp.group(1)}/gen"}
    assert K._own_wave_unit(row)
    assert not K._own_wave_unit(dict(row, live_job="ap-12ab-a1 12ab; ot-run pid 7 /s/claude/ot-jobs"))


def test_record_jobs_are_not_a_producer():
    for d in ("/s/claude/explorer-store-r1", "/s/claude/MERGED-DRC", "/s/claude/HEAD-R5/mdrc"):
        assert O.RECORD_JOB_DIR.search(d)
    for d in ("/s/claude/kw/items/p__cl1/attempt_2", "/s/claude/ot-jobs", "/s/claude/mdrc-fix-lane/build"):
        assert not O.RECORD_JOB_DIR.search(d)
