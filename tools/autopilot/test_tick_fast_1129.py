"""TICK-FAST 11-29 (OWNER 07:17 via COORD hub 20093ee: keep the fleet busy, no holds, no pilots): family piloting off, LOOK-BEFORE-LAUNCH advisory,
input-only launch_safe refusal cache that survives launches, tool skew measured once per tree / tools content, retry_enqueue after the launches,
CAUSE-CAP held list posted hourly to the owning lane"""
import inspect
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW      # noqa: E402


class AP:
    DRY = False
    COORD = None
    HUB_NAME = "intel2"

    def __init__(self, ap_dir=None):
        self.AP_DIR = ap_dir
        self.logs, self.posts = [], []

    def log(self, m):
        self.logs.append(m)

    def coord_append(self, rel, text):
        self.posts.append((rel, text))

    def read_coord(self, rel):
        return ""


def _picks(*items):
    return [{"item": i, "kind": "type"} for i in items]


# ---- 1. family piloting -----------------------------------------------------------------------------------------------------------
def test_a_failed_representative_holds_no_sibling(monkeypatch):
    monkeypatch.setattr(KW, "family_of", lambda die, item: "fam")
    cfg = {"dies": {"s81": {"event": "E1", "_reps_gate": True, "family_reps": {"fam": "a"}}}}
    st = {"items": {"k": {"die": "s81", "item": "a", "event": "E1", "status": "FAIL", "class": "TIMING", "stage": "route"}}}
    ordered, held, meta = KW.family_plan(cfg, st, "s81", _picks("b", "a", "c"))
    assert not held and [r["item"] for r in ordered] == ["a", "b", "c"]          # every sibling in the same tick, the representative first
    assert set(meta["advisory"]) == {"b", "c"} and all(v.startswith("FAMILY-HOLD fam") for v in meta["advisory"].values())


def test_siblings_never_wait_for_a_representative_without_an_attempt(monkeypatch):
    monkeypatch.setattr(KW, "family_of", lambda die, item: "fam")
    cfg = {"dies": {"s81": {"event": "E1", "_reps_gate": True, "family_reps": {"fam": "a"}, "_plan_flags": {"b": "split"}}}}
    ordered, held, _ = KW.family_plan(cfg, {"items": {}}, "s81", _picks("a", "b", "c"))
    assert not held and {r["item"] for r in ordered} == {"a", "b", "c"}


def test_family_pilot_true_restores_the_holds(monkeypatch):
    monkeypatch.setattr(KW, "family_of", lambda die, item: "fam")
    cfg = {"dies": {"s81": {"event": "E1", "_reps_gate": True, "family_reps": {"fam": "a"}, "family_pilot": True}}}
    ordered, held, meta = KW.family_plan(cfg, {"items": {}}, "s81", _picks("a", "b"))
    assert set(held) == {"b"} and [r["item"] for r in ordered] == ["a"] and not meta["advisory"]
    assert KW.family_pilot_on({"family_pilot": True, "dies": {"s81": {}}}, "s81") and not KW.family_pilot_on({"dies": {"s81": {}}}, "s81")


def test_bind_probe_release_lets_siblings_go_with_their_representative(monkeypatch):
    monkeypatch.setattr(KW, "family_of", lambda die, item: "fam")
    cfg = {"dies": {"s81": {"event": "E1", "plan": "p"}}, "_family_reps": {"s81": {"a"}}}
    st = {"bind_probe_pending_since": {"s81": {"key": "E1|p||", "t": 0.0}}}
    stale = {"a": KW.BIND_PREFLIGHT_PENDING + " x", "b": KW.BIND_PREFLIGHT_PENDING + " y"}
    out = KW.bind_probe_pending_release(None, cfg, st, "s81", stale, now=10 ** 6)
    assert sorted(out) == ["a", "b"] and not stale


def test_famcause_is_advisory_without_family_pilot():
    src = inspect.getsource(KW.launch)
    assert "_fc and not family_pilot_on(cfg, die)" in src and "FAMCAUSE-ADVISORY" in src


# ---- 2. LOOK-BEFORE-LAUNCH advisory -------------------------------------------------------------------------------------------------
def test_lbl_refusal_is_logged_and_the_launch_goes_ahead(monkeypatch):
    monkeypatch.setattr(KW.LBL, "check", lambda item, **k: (True, "LBL-FAIL", "row slw_fe_v1 is FAIL"))
    monkeypatch.setattr(KW, "die_owner", lambda cfg, die, item=None: ("QC-OWNER", ""))
    ap, st = AP(), {}
    cfg = {"dies": {"qwen_compute": {}}}
    assert KW.lbl_launch_refused(ap, cfg, st, "qwen_compute", {"item": "slw_fe_v1"}) is False
    assert any("LBL-ADVISORY qwen_compute/slw_fe_v1: LBL-FAIL" in m for m in ap.logs)
    assert st["lbl_refused"]["qwen_compute|slw_fe_v1"]["n"] == 1
    cfg["dies"]["qwen_compute"]["lbl_gate"] = "refuse"                          # a die may still opt back in
    assert KW.lbl_launch_refused(AP(), cfg, {}, "qwen_compute", {"item": "slw_fe_v1"}) is True


def test_private_lbl_refusal_is_advisory_unless_enforced(monkeypatch, tmp_path):
    monkeypatch.setattr(KW.LBL, "check", lambda item, **k: (True, "LBL-DRAFT", "draft"))
    monkeypatch.setattr(KW.LBL, "CACHE", str(tmp_path / "c.tsv"))
    monkeypatch.delenv("OT_LBL_GATE", raising=False)
    sp = {"private": {"lane": "L"}, "item": "x", "die": "s81"}
    assert KW.private_lbl_refusal(sp, "route") == ""
    monkeypatch.setenv("OT_LBL_GATE", "refuse")
    assert KW.private_lbl_refusal(sp, "route").startswith("LBL-DRAFT")


# ---- 4a. launch_safe cache ---------------------------------------------------------------------------------------------------------
def _ls(monkeypatch, run):
    calls = []

    def fake(AP_, cfg, st, die, r, hub, delay_s=0.0):
        calls.append(r["item"])
        return run(r)
    monkeypatch.setattr(KW, "_launch_safe_run", fake)
    monkeypatch.setattr(KW, "tools_content_key", lambda *a, **k: "t1")
    KW.launch_safe_cache_clear()
    return calls


def test_an_input_gate_refusal_is_cached_and_survives_another_launch_on_the_die(monkeypatch):
    def run(r):
        if r["item"] == "go":
            return {"unit": "u"}
        KW.LAUNCH_SAFE_CACHEABLE[0] = True                                      # refused by an input gate (LBL / same input / ...)
        return None
    calls = _ls(monkeypatch, run)
    cfg, st, r = {"dies": {"s81": {"event": "e"}}}, {"items": {}}, {"item": "a", "block_sha": "b"}
    KW.launch_safe(AP(), cfg, st, "s81", r, "hub")
    KW.launch_safe(AP(), cfg, st, "s81", dict(r, item="go"), "hub")
    cfg["_otrun_status"] = {"epyc9": {"load": 99}}                              # per-tick host fields are not key inputs
    cfg["_gen_fallback_taken"] = {"epyc9": 1}
    KW.launch_safe(AP(), cfg, st, "s81", r, "hub")
    assert calls == ["a", "go"]
    cfg["_unblocks"] = [("a", "*")]                                             # an input the gates read is
    KW.launch_safe(AP(), cfg, st, "s81", r, "hub")
    assert calls == ["a", "go", "a"]


def test_a_host_or_live_attempt_refusal_is_never_cached(monkeypatch):
    calls = _ls(monkeypatch, lambda r: KW.LAUNCH_SAFE_CACHEABLE.__setitem__(0, False))   # launch() refused past the input gates (live attempt, host, disk)
    cfg, st, r = {"dies": {"s81": {"event": "e"}}}, {"items": {}}, {"item": "a", "block_sha": "b"}
    KW.launch_safe(AP(), cfg, st, "s81", r, "hub")
    KW.launch_safe(AP(), cfg, st, "s81", r, "hub")
    assert calls == ["a", "a"] and not KW.LAUNCH_SAFE_CACHE


def test_launch_marks_only_the_input_gates_cacheable():
    src = inspect.getsource(KW.launch)
    i_on = src.index("LAUNCH_SAFE_CACHEABLE[0] = True")
    assert src.index("LAUNCH_SAFE_CACHEABLE[0] = False") < src.index("scheduler_current(")
    i_off = src.index("LAUNCH_SAFE_CACHEABLE[0] = False", i_on)
    assert src.index("event_pending_wait(") < i_on < src.index("lbl_launch_refused(") < src.index("same_input_repeat_refused(") < i_off
    assert i_off < src.index("live_progressing_attempt(")


# ---- 4b. tool skew cache -----------------------------------------------------------------------------------------------------------
def test_tool_skew_is_measured_once_per_tree_and_tools_content(monkeypatch, tmp_path):
    n = []
    res = dict(ok=True, measured=True, refused={}, allowed={}, expired={}, n_closure=3)
    monkeypatch.setattr(KW.TS, "check_die", lambda *a, **k: n.append(1) or dict(res))
    monkeypatch.setattr(KW.TS, "manifest", lambda root: {})
    monkeypatch.setattr(KW.TS, "load_allow", lambda p: {})
    monkeypatch.setattr(KW, "tool_skew_closure", lambda cfg, root: None)
    monkeypatch.setattr(KW, "tools_content_key", lambda *a, **k: "t1")
    monkeypatch.setattr(KW.RC, "resolve", lambda x: None)
    ap = AP(str(tmp_path))

    def cfg(src_sha="s1"):
        return {"dies": {"kv": {"src": "/x/src", "src_sha": src_sha, "tool_skew": "warn", "gen_host": "epyc9"}}}
    assert KW.tool_skew_measure(ap, cfg(), {}, "kv")["n_closure"] == 3
    assert KW.tool_skew_measure(ap, cfg(), {}, "kv")["n_closure"] == 3           # a new tick (fresh cfg): read from the file
    assert len(n) == 1
    KW.tool_skew_measure(ap, cfg("s2"), {}, "kv")                               # the tree moved: measured again
    assert len(n) == 2
    monkeypatch.setattr(KW, "TOOL_SKEW_CACHE_TTL_S", 0)
    KW.tool_skew_measure(ap, cfg("s2"), {}, "kv")
    assert len(n) == 3


# ---- 4c. retry_enqueue after the launches --------------------------------------------------------------------------------------------
def test_retry_enqueue_runs_after_this_ticks_launches():
    src = inspect.getsource(KW._step)
    assert src.count("retry_enqueue(AP, cfg, st, notices)") == 1
    assert src.index("for die, r in todo:") < src.index("grt_arm_launches(") < src.index("retry_enqueue(AP, cfg, st, notices)") < src.index("cause_cap_post(")


# ---- 5. CAUSE-CAP held list -> owner lane -------------------------------------------------------------------------------------------
def test_cause_cap_held_rows_go_to_their_owner_lane_hourly(monkeypatch):
    monkeypatch.setattr(KW, "die_owner", lambda cfg, die, item=None: ("LANE-" + die, ""))
    now = time.time()
    st = {"cause_cap_held": {"s81|a": {"t": now - 60, "why": "CAUSE-CAP x"}, "s81|b": {"t": now - 60, "why": "CAUSE-CAP y"},
                             "qwen_kvsys|c": {"t": now - 60, "why": "CAUSE-CAP z"}, "s81|old": {"t": now - 3 * 3600, "why": "gone"}}}
    ap = AP()
    assert KW.cause_cap_post(ap, {"dies": {}}, st, now=now) == {"LANE-s81": 2, "LANE-qwen_kvsys": 1}
    assert len(ap.posts) == 2 and all(rel == "lanes/COORD-REVIEW-QUEUE.md" for rel, _ in ap.posts)
    assert any("-> LANE-s81: 2 row(s)" in t and "s81/a" in t and "s81/b" in t for _, t in ap.posts)
    assert "s81|old" not in st["cause_cap_held"]
    assert KW.cause_cap_post(ap, {"dies": {}}, st, now=now + 60) == {} and len(ap.posts) == 2     # hourly
    assert KW.cause_cap_post(ap, {"dies": {}}, st, now=now + 3700)                                 # next hour again (rows refreshed by new refusals)


def test_cause_cap_refusal_is_recorded_for_the_post():
    src = inspect.getsource(KW.launch)
    assert 'st.setdefault("cause_cap_held", {})' in src


# ---- RT-RECAPTURE (COORD 11-29, TOOL-MULTIVT) ----------------------------------------------------------------------------------------
class _MockAP(AP):
    def __init__(self):
        super().__init__()
        self.shs = []

    def sh(self, argv, timeout=None):
        self.shs.append(argv)


def _recap_setup(monkeypatch, tmp_path, key):
    monkeypatch.setattr(KW, "tools_content_key", lambda *a, **k: key[0])
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: ("/rt/" + key[1][:12], key[1]))
    monkeypatch.setattr(KW, "stop_reason", lambda *a: "")
    monkeypatch.setattr(KW, "counted_now", lambda *a, **k: False)
    d = {"enabled": True, "event": "E1", "src_sha": "aaa", "die_gen_env": {}}
    cfg, st = {"dies": {"s81": d}}, {"items": {}, "lint": {"s81|p1": {"die": "s81", "item": "p1"}, "s81|p2": {"die": "s81", "item": "p2"}}}

    def row(item, tools_sha, started=False, **spx):
        ad = tmp_path / item
        ad.mkdir()
        (ad / "spec.json").write_text(json.dumps(dict({"src_sha": "aaa", "gen_env": {}, "tools_sha": tools_sha}, **spx)))
        if started:
            (ad / "gen.live.log").write_text(KW.ADMITTED + "\n")
        r = {"die": "s81", "item": item, "event": "E1", "attempt": 1, "status": "RUNNING", "unit": f"kw-{item}", "dir": str(ad)}
        st["items"][f"s81|{item}"] = r
        return r
    monkeypatch.setattr(KW, "heavy_progress", lambda r: "")
    return cfg, st, row


def test_an_rt_promotion_recaptures_every_unstarted_row_in_the_same_tick(monkeypatch, tmp_path):
    key = ["tools:A", "a" * 40]
    cfg, st, row = _recap_setup(monkeypatch, tmp_path, key)
    old = row("old", "a" * 40)
    ap = _MockAP()
    assert KW.flow_regen(ap, cfg, st, {}) == 0 and st[KW.RT_PROMO_LED]["key"] == "tools:A"     # first key ever: not a promotion
    assert not any("RT-RECAPTURE" in m for m in ap.logs)
    key[:] = ["tools:B", "b" * 40]                                              # rt/current promoted with new kit tools
    started = row("started", "a" * 40, started=True)
    pinned = row("pinned", "a" * 40, flow_refresh_pin=True)
    cur = row("cur", "b" * 40)
    monkeypatch.setattr(KW, "flow_regen_max_per_tick", 0, raising=False)
    cfg["flow_regen_max_per_tick"] = 0                                          # the cap never limits a recapture
    ap = _MockAP()
    assert KW.flow_regen(ap, cfg, st, {}) == 1
    assert old["status"] == "RETRY-INFRA" and "RT-RECAPTURE" in old["reason"] and ["systemctl", "--user", "stop", "kw-old"] in ap.shs
    assert started["status"] == pinned["status"] == cur["status"] == "RUNNING"
    line = [m for m in ap.logs if "KIT-WAVE RT-RECAPTURE" in m]
    assert len(line) == 1 and "1 unstarted row(s) re-captured" in line[0] and "1 started row(s) kept" in line[0] \
        and "1 pinned A/B row(s) kept" in line[0] and "2 prelint row(s)" in line[0]
    ap = _MockAP()
    KW.flow_regen(ap, cfg, st, {})                                              # the next tick on the same rt: no promotion, no line
    assert not any("RT-RECAPTURE" in m for m in ap.logs)


def test_rt_moves_without_a_tools_change_recapture_nothing(monkeypatch, tmp_path):
    key = ["tools:A", "a" * 40]
    cfg, st, row = _recap_setup(monkeypatch, tmp_path, key)
    r = row("x", "a" * 40)
    KW.flow_regen(_MockAP(), cfg, st, {})
    key[1] = "c" * 40                                                           # a docs-only push moved rt, tools content unchanged
    assert KW.flow_regen(_MockAP(), cfg, st, {}) == 0 and r["status"] == "RUNNING"


def test_recapture_runs_before_this_ticks_relaunches():
    src = inspect.getsource(KW._step)
    assert src.index("flow_regen(AP, cfg, st, notices)") < src.index("infra_relaunch_rows(AP, cfg, st, ap_dir, held)")


def test_skew_table_and_rt_pin_list_run_after_the_launches():
    src = inspect.getsource(KW._step)
    launches = src.index("for die, r in todo:")
    assert src.count("tool_skew_measure_gated(AP, cfg, st, ap_dir)") == 1 and src.count("rt_pins_live_step(AP, cfg, st, ap_dir)") == 1
    assert launches < src.index("tool_skew_measure_gated(AP, cfg, st, ap_dir)") and launches < src.index("rt_pins_live_step(AP, cfg, st, ap_dir)")
