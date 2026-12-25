"""P-APPLY-GUARD-SIGNED-TYPE (COORD hub 6472be99f2c3): publish_gate refuses a candidate whose only_items cannot launch on the live config."""
import json
import subprocess
import sys
from pathlib import Path

import publish_gate as PG

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_publish_gate as TG  # noqa: E402

SIGNED = "signed off on this plan block (terminal; a missing flow tag is bookkeeping, never a build)"
STATE = "SKIP state SIGNED not in take_states"
PV = "WAIT-PLAN-VISUAL: NEED fresh plan image verdict for s81_head/hd_x"
FLIGHT = "wave item in flight"


def plan(picks=(), skip=None, ok=True, why="gate ok", die="d", waits=None, state_items=5):
    return {"state_items": state_items, "hub": "h", "dies": {die: {"ok": ok, "why": why, "picks": list(picks), "skip": skip or {}, "visual_waits": waits or {}}}}


def verdict(only, **kw):
    return PG.apply_guard_verdict(plan(**kw), "d", only)


def test_all_eligible_passes():
    r = verdict(["a", "b"], picks=["a", "b", "c"])
    assert r["verdict"] == "PASS" and r["eligible"] == ["a", "b"] and not r["findings"]


def test_signed_off_only_item_fails_naming_type_and_reason():
    r = verdict(["a", "hd_ctl_e", "hd_st_m"], picks=["a"], skip={SIGNED: ["hd_ctl_e", "hd_st_m"]})
    assert r["verdict"] == "FAIL"
    assert [f["type"] for f in r["findings"]] == ["hd_ctl_e", "hd_st_m"]
    assert "hd_ctl_e [signed off on this plan block" in r["why"] and "hd_st_m" in r["why"]


def test_counted_by_signoff_counter_fails():
    r = verdict(["a"], skip={"counted by the sign-off counter": ["a"]})
    assert r["verdict"] == "FAIL" and r["findings"][0]["type"] == "a"


def test_state_outside_take_states_fails():
    r = verdict(["a", "b"], picks=["a"], skip={STATE: ["b"]})
    assert r["verdict"] == "FAIL" and r["findings"] == [{"type": "b", "reason": STATE}]


def test_wait_plan_visual_reports():
    """OWNER 11-29: a plan image review wait is report-only"""
    r = verdict(["a", "b"], picks=["a"], skip={PV: ["b"]})
    assert r["verdict"] == "REPORT" and "WAIT-PLAN-VISUAL" in r["why"] and "b [" in r["why"]


def test_picked_row_that_launch_would_park_at_plan_visual_reports():
    r = verdict(["a", "b"], picks=["a", "b"], waits={"b": PV})
    assert r["verdict"] == "REPORT" and r["findings"] == [{"type": "b", "reason": PV}] and r["eligible"] == ["a"]


def test_missing_state_file_cannot_pass():
    r = PG.apply_guard_verdict(plan(["a"], state_items=0), "d", ["a"])
    assert r["verdict"] == "FAIL" and "state file" in r["why"]


def test_never_launching_rows_block():
    r = verdict(["a"], skip={"NO-ROW-SOURCE: only_items item with no OWNERS row (never launches)": ["a"]})
    assert r["verdict"] == "FAIL"


def test_class_split_picks_win_and_blocking_reason_is_order_independent():
    assert verdict(["a"], picks=["a__c1"], skip={SIGNED: ["a__c2"]})["verdict"] == "PASS"
    for held, signed in (("die-owned hold: x", SIGNED), ("zzz hold", SIGNED), ("aaa hold", SIGNED)):
        assert verdict(["a"], skip={held: ["a__c1"], signed: ["a__c2"]})["verdict"] == "FAIL"


def test_class_named_only_item_in_flight_under_its_parent_is_ok():
    r = verdict(["a__c1"], skip={FLIGHT: ["a"]})
    assert r["verdict"] == "PASS" and r["other_skips"] == {"a__c1": FLIGHT}
    assert verdict(["a__c1"], skip={SIGNED: ["a__c1"]})["verdict"] == "FAIL"


def test_class_named_only_item_not_listed_is_decided_by_its_parent_row_never_a_false_fail():
    for sk in ({"all plan classes already in the wave": ["a"]}, {"live job (another lane)": ["a"]}, {}, {SIGNED: ["a"]}):
        r = verdict(["a__c1"], picks=["z"], skip=sk)
        assert r["verdict"] == "PASS" and "a__c1" in r["other_skips"]


def test_never_launching_reasons_block():
    for why in ("outside configured only_items", "not in plan of record", "kind core not in wave"):
        assert verdict(["a"], skip={why: ["a"]})["verdict"] == "FAIL", why


def test_live_run_state_is_in_flight_not_a_take_states_failure():
    assert verdict(["a"], skip={"SKIP state ROUTING not in take_states": ["a"]})["verdict"] == "PASS"
    assert verdict(["a"], skip={"SKIP state SIGNED not in take_states": ["a"]})["verdict"] == "FAIL"


def test_parked_or_stopped_die_is_unknown_other_off_reasons_fail():
    for why in ("DIE-PARKED owner X since 11-26: y", "die stop file kit_wave.d.stop", "wave disabled in kit_wave.json"):
        assert verdict(["a"], ok=False, why=why)["verdict"] == "UNKNOWN", why
    assert verdict(["a"], ok=False, why="event is not a COORD plan of record")["verdict"] == "FAIL"


def test_probe_timeout_is_unknown_other_errors_fail(tmp_path):
    def slow(*a, **k):
        raise subprocess.TimeoutExpired("x", 1)
    assert PG.apply_guard_check("{}", "d", ["a"], tmp_path, run=slow)["verdict"] == "UNKNOWN"


def test_in_flight_is_ok_and_other_skips_are_recorded_not_blocking():
    r = verdict(["a", "b", "c"], picks=["a"], skip={FLIGHT: ["b"], "die-owned hold: x": ["c"]})
    assert r["verdict"] == "PASS" and r["in_flight"] == ["b"] and r["other_skips"] == {"c": "die-owned hold: x"}


def test_item_missing_from_the_plan_fails_and_sibling_class_counts():
    assert verdict(["a", "ghost"], picks=["a"])["findings"] == [{"type": "ghost", "reason": "not listed by the plan (neither eligible nor skipped)"}]
    assert verdict(["a"], picks=["a__cl1234"])["verdict"] == "PASS"
    assert verdict(["a"], skip={SIGNED: ["a__cl1234"]})["verdict"] == "FAIL"


def test_die_off_or_missing_fails():
    r = verdict(["a"], picks=["a"], ok=False, why="no plan of record")
    assert r["verdict"] == "FAIL" and "OFF" in r["why"] and "no plan of record" in r["why"]
    assert PG.apply_guard_verdict({}, "d", ["a"])["verdict"] == "FAIL"


class Run:
    def __init__(self, out, rc=0):
        self.out, self.rc, self.argv, self.kw = out, rc, None, None

    def __call__(self, argv, **kw):
        self.argv, self.kw = argv, kw
        cfg = Path(argv[argv.index("--config") + 1])
        self.cfg_text = cfg.read_text()
        return subprocess.CompletedProcess(argv, self.rc, self.out, "")


def test_check_runs_dry_probe_on_the_projection_and_reads_plan_json(tmp_path):
    run = Run("noise\nPLAN_JSON " + json.dumps(plan(["a"], {SIGNED: ["b"]})) + "\nwould launch now (1): d/a\n")
    r = PG.apply_guard_check('{"x": 1}', "d", ["a", "b"], tmp_path, kit_wave="/k/kit_wave.py", run=run, hub="hubx")
    assert run.kw["env"]["OT_HUB_NAME"] == "hubx" and run.kw["env"]["AP_COORD"] == str(tmp_path)
    assert r["verdict"] == "FAIL" and r["findings"][0]["type"] == "b"
    assert run.argv[:3] == [sys.executable, "-I", "/k/kit_wave.py"] and {"plan", "--probe", "--json"} <= set(run.argv)
    assert run.cfg_text == '{"x": 1}' and run.kw["env"]["AP_DIR"] == str(tmp_path / "autopilot")
    ok = PG.apply_guard_check("{}", "d", ["a"], tmp_path, run=Run("PLAN_JSON " + json.dumps(plan(["a"]))))
    assert ok["verdict"] == "PASS"


def test_check_fails_closed_when_the_probe_cannot_run(tmp_path):
    assert PG.apply_guard_check("{}", "d", ["a"], tmp_path, run=Run("Traceback", rc=1))["verdict"] == "FAIL"
    assert PG.apply_guard_check("{}", "d", ["a"], tmp_path, run=Run("no plan line"))["verdict"] == "FAIL"

    def boom(*a, **k):
        raise OSError("no kit_wave")
    assert PG.apply_guard_check("{}", "d", ["a"], tmp_path, run=boom)["verdict"] == "FAIL"


def _derived(only, p, cfg=None, pg=PG, tmp=None):
    return pg.apply_guard_check(json.dumps(cfg or {}), "d", only, tmp, run=Run("PLAN_JSON " + json.dumps(p)))


def test_derived_only_items_none_passes_on_a_clean_fixture(tmp_path):
    for only in (None, "plan"):
        r = _derived(only, plan(["a", "b"], {SIGNED: ["done"], "die-owned hold: x": ["h"]}), tmp=tmp_path)
        assert r["verdict"] == "PASS" and r["eligible"] == ["a", "b"] and r["derived"] is True      # signed / held types are not launched: not judged


def test_derived_only_items_fails_when_a_derived_type_lacks_a_good_receipt(tmp_path):
    r = _derived(None, plan(["a", "b"], waits={"b": PV}), tmp=tmp_path)
    assert r["verdict"] == "REPORT" and r["findings"] == [{"type": "b", "reason": PV}] and r["eligible"] == ["a"]


def test_derived_only_items_records_unpicked_resign_items_without_blocking(tmp_path):
    cfg = {"dies": {"d": {"resign_items": {"a": {"since": 1, "why": "x"}, "stale": {"since": 1, "why": "y"}}}}}
    r = _derived(None, plan(["b"], {SIGNED: ["a"]}), cfg, tmp=tmp_path)        # a finished re-sign: signed off now, launches nothing
    assert r["verdict"] == "PASS" and r["resign_not_picked"]["a"].startswith("signed off") and "not listed" in r["resign_not_picked"]["stale"]
    r = _derived(None, plan(["a", "b"], waits={"a": PV}), cfg, tmp=tmp_path)    # a picked resign item is judged like any pick
    assert r["verdict"] == "REPORT" and r["findings"][0]["type"] == "a"
    r = _derived(None, plan(["a__c1"]), cfg, tmp=tmp_path)                      # class split under the resign item counts as picked
    assert r["verdict"] == "PASS" and "a" not in r.get("resign_not_picked", {})


def test_derived_only_items_keeps_unreadable_ledger_unknown_and_empty_state_fail(tmp_path):
    p = plan(["a"])
    p["visual_error"] = "plan-visual receipt ledger unreadable on hub: OSError"
    assert _derived(None, p, tmp=tmp_path)["verdict"] == "UNKNOWN"
    assert _derived(None, plan(["a"], state_items=0), tmp=tmp_path)["verdict"] == "FAIL"


def test_non_list_non_plan_only_items_stays_unknown(tmp_path):
    assert PG.apply_guard_check("{}", "d", {"x": 1}, tmp_path, run=Run(""))["verdict"] == "UNKNOWN"


def test_list_only_items_is_unchanged_by_the_derived_path(tmp_path):
    r = PG.apply_guard_check('{"dies": {"d": {"resign_items": {"z": {}}}}}', "d", ["a"], tmp_path, run=Run("PLAN_JSON " + json.dumps(plan(["a", "q"]))))
    assert r["verdict"] == "PASS" and r["eligible"] == ["a"] and "derived" not in r and "resign_not_picked" not in r      # picks / resign_items are not added to a list


def test_mutant_that_falls_back_to_unknown_is_caught(tmp_path):
    import importlib.util
    src = Path(PG.__file__).read_text()
    old = "derive = only_items is None or isinstance(only_items, str)"
    assert old in src
    spec = importlib.util.spec_from_loader("pg_mutant", loader=None)
    mut = importlib.util.module_from_spec(spec)
    mut.__file__ = PG.__file__
    exec(compile(src.replace(old, "derive = False"), PG.__file__, "exec"), mut.__dict__)
    assert _derived(None, plan(["a"]), pg=mut, tmp=tmp_path)["verdict"] == "UNKNOWN"          # the mutant is UNKNOWN ...
    assert _derived(None, plan(["a"]), tmp=tmp_path)["verdict"] == "PASS"                      # ... the real code is not
    assert _derived(None, plan(["a"], waits={"a": PV}), pg=mut, tmp=tmp_path)["verdict"] != "FAIL"      # and the mutant would let a bad receipt through


def test_only_items_from_plan_die_is_not_judged_on_a_stale_list():
    tg, tree, plan_f, rec, seen = _gate({"verdict": "PASS"}, only={"only_items": ["x"], "only_items_from_plan": True})
    assert seen["only"] == "plan"


def _gate(guard, only=None):
    tg = TG.Gate("test_good_tree_passes_and_applies")
    tg.setUp()
    if only:
        cp = tg.c / "autopilot/kit_wave.json"
        cfg = json.loads(cp.read_text())
        cfg["dies"]["kv"].update(only)
        cp.write_text(json.dumps(cfg))
    tree, plan_f = TG.mk_tree(tg.td)
    seen = {}

    def g(text, die, only, coord, hub=None):
        seen.update(die=die, only=only, text=text, coord=str(coord), hub=hub)
        return guard
    rec = PG.run_gate(tg.c, TG.cand(tree, plan_f), "/x/old", "E0", static_fn=TG.hash_static, dry_fn=TG.dry_pass, TC=TG.TC, guard_fn=g)
    return tg, tree, plan_f, rec, seen


def test_run_gate_fails_and_apply_refuses_on_apply_guard_fail():
    tg, tree, plan_f, rec, seen = _gate({"verdict": "FAIL", "why": "APPLY-GUARD: hd_ctl_e [signed off]"})
    assert rec["verdict"] == "FAIL" and "apply_guard" in rec["advisory"] and rec["checks"]["apply_guard"]["verdict"] == "FAIL"
    assert seen["die"] == "kv" and json.loads(seen["text"])["dies"]["kv"]["src"] != "/x/old" and seen["coord"] == str(tg.c)
    why = PG.require_pass(tg.c, "kv", str(tree), TG.MANIFEST, TG.cand(tree, plan_f)["plan_sha256"])
    assert "apply_guard" in why


def test_run_gate_passes_and_unknown_does_not_block():
    for g in ({"verdict": "PASS"}, {"verdict": "UNKNOWN", "why": "x"}):
        tg, tree, plan_f, rec, _ = _gate(g)
        assert rec["verdict"] == "PASS"
        assert PG.require_pass(tg.c, "kv", str(tree), TG.MANIFEST, TG.cand(tree, plan_f)["plan_sha256"]) == ""


def test_record_written_before_the_check_existed_still_passes_require_pass():
    tg, tree, plan_f, rec, _ = _gate({"verdict": "PASS"})
    p = PG.record_path(tg.c, "kv", TG.MANIFEST)
    r = json.loads(p.read_text())
    r["checks"].pop("apply_guard")
    p.write_text(json.dumps(r))
    assert PG.require_pass(tg.c, "kv", str(tree), TG.MANIFEST, TG.cand(tree, plan_f)["plan_sha256"]) == ""


def test_unreadable_plan_visual_ledger_is_unknown_never_pass():
    p = plan(["a"])
    p["visual_error"] = "plan-visual receipt ledger unreadable on hub: OSError: ssh hub: connection refused"
    r = PG.apply_guard_verdict(p, "d", ["a"])
    assert r["verdict"] == "UNKNOWN" and "connection refused" in r["why"]
    p["dies"]["d"]["skip"] = {SIGNED: ["a"]}
    p["dies"]["d"]["picks"] = []
    assert PG.apply_guard_verdict(p, "d", ["a"])["verdict"] == "FAIL"        # a proven failure still blocks
    assert PG.apply_guard_verdict(plan(["a"]), "d", ["a"])["verdict"] == "PASS"
