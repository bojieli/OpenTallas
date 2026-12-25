"""LATENCY-LAST (OWNER 12-06: the latency calendar is done last): row_gate --latency-last + bind OT_BIND_LATENCY_LAST=1."""
import json
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind as B  # noqa: E402
import row_gate as RG  # noqa: E402

STALE = ("PARAM_REGEN kv_pv_col_regen_d24.py: pair image pair_image_txdp.json is stale for this bind: record K [174, 162, 155, 3] "
         "vs bind K [176, 165, 158, 3]; recompile the pair image on this bind")
OTHER_ERRORS = [
    "EMIT u_x: cannot emit bound type", "UNBOUND u_a.p: unbound input", "UNDRIVEN u_a.q: undriven", "MULTIPLY_BOUND u_a.r: multiply bound",
    "WIDTH_MISMATCH u_a.d: 8 vs 9 bits", "R8_STALE tbl: stale", "PLAN_LEAF_PARAMS a.b: plan 1 != param_regen hook 2",
    "PARAM_REGEN u_s.WREG: not a parameter of the leaf", "PARAM_REGEN u_s: no such leaf",
    "PARAM_REGEN kv_regen.py: K round trips differ per frame",
    "PARAM_REGEN kv_pv_col_regen_d24.py: pair image x is NOT stale"]


def test_default_is_unchanged_without_the_flag():
    ap_args = RG.main.__code__.co_consts
    assert "--latency-last" in ap_args           # the function takes the mode; the gate passes (flag or not OT_LATENCY_STRICT)
    # LAT: an unobserved / failed / INTERNAL_PIPE_UNACKED receipt blocks by default
    for rc, nf in ((1, 3), (2, 0), (0, 2)):
        block, adv = RG.latency_decision(False, rc, nf, {"verdict": "FAIL", "unobserved": 4})
        assert block and adv is None
    assert RG.latency_decision(False, 0, 0, {"verdict": "PASS"}) == (None, None)
    assert RG.latency_decision(False, 5, 0, {"verdict": "PASS", "unobserved": 9}) == (None, None)   # scoped bind, as before


def test_flag_turns_lat_incomplete_into_an_advisory():
    for rc, nf, rec in ((1, 3, {"verdict": "FAIL", "unobserved": 4, "scope": "die"}),
                        (2, 0, {"verdict": "INTERNAL_PIPE_UNACKED", "unobserved": 0, "scope": "die"}),
                        (5, 0, {"verdict": "PASS", "unobserved": 7, "scope": "probe"}),
                        (None, None, {})):
        block, adv = RG.latency_decision(True, rc, nf, rec)
        assert block is None
        assert adv.startswith("LAT receipt") and f"verdict={rec.get('verdict')}" in adv and f"unobserved={rec.get('unobserved')}" in adv
        assert "receipt not a complete die PASS" in adv
    block, adv = RG.latency_decision(True, 0, 0, {"verdict": "PASS", "unobserved": 0, "fail": 0, "scope": "die"})
    assert block is None and "not a complete" not in adv


def test_whole_cow_complete_receipt_rule_stays_for_the_default():
    assert not RG.whole_latency_complete(5, {"scope": "die", "verdict": "PASS", "unobserved": 1, "fail": 0})


LATENCY = [
    "LANE_ASBUILT q0->q1: delivered 7 != latency table 5 (+2; src 1)",           # off by N
    "LANE_ASBUILT_TOTAL 3 of 40 lanes deliver off the latency table",
    "LANE_LATENCY l1: ft slot stations 3 != latency table 4", "LANE_CYCLES l2: bound 5 != latency table cycles 4",
    "ALIGN_GROUP t/g: partition p: 4 bits must have one stage count, got {1: 3, 2: 1}", "ALIGN_BUDGET t/g: partition p: depth 9 > max_total 8",
    "LF_CS_DEPTH t c1: plan 3 stage(s) (deepest row), bound RTL 2", "LF_CS_DEPTH t cs: 2 planned vn_a->vn_b c_s station(s), no RTL realises them",
    "FIXED_LATENCY_MISMATCH a (m) P: hook regenerated as-built + core pin", "FIXED_LATENCY_MISALIGNED a (m): ports", "R8_UNLANDED the bind adds stages",
    "R8_STALE t: no such sink", "R8_STALE_TOTAL 3 member(s) / 5 bit(s): x", "R8_UNCOVERED p.q[0] <- s[1]: crossing bit not in the r8 table",
    STALE, "PARAM_REGEN kv_regen.py: K round trips differ per frame"]
BLOCKING = [
    "EMIT u_x: cannot emit bound type", "UNBOUND u_a.p: unbound input", "UNDRIVEN u_a.q: undriven", "MULTIPLY_BOUND u_a.r: multiply bound",
    "WIDTH_MISMATCH u_a.d: 8 vs 9 bits", "PLAN_LEAF_PARAMS a.b: plan 1 != param_regen hook 2", "R8_TABLE f: die x != plan die y",
    "ALIGN_GROUP_DECL t/g: unknown keys ['x']", "LF_CS_DEPTH t: not a plan type", "LF_CS_DEPTH t: no bound module file in rtl",
    "PARAM_REGEN u_s.WREG: not a parameter of the leaf", "PARAM_REGEN u_s: no such leaf", "TIED p[0] = 1",
    "PARAM_REGEN kv_pv_col_regen_d24.py: pair image x is NOT stale"]


def test_policy_classes_default_advisory_strict_blocks():
    import latency_policy as LP
    for e in LATENCY:
        assert LP.is_advisory(e, {}), e
        assert not LP.is_advisory(e, {"OT_LATENCY_STRICT": "1"}), e
    for e in BLOCKING:                                                    # mutants: every other class stays blocking
        assert not LP.is_advisory(e, {}), e
        assert not LP.is_advisory(e, {"OT_LATENCY_STRICT": "1"}), e
    assert LP.is_advisory(STALE, {"OT_LATENCY_STRICT": "1", "OT_BIND_LATENCY_LAST": "1"})   # --latency-last keeps its one class under strict


def test_bind_error_list_routes_latency_to_advisories(monkeypatch):
    monkeypatch.delenv("OT_LATENCY_STRICT", raising=False)
    errs = B.AdvisoryErrors()
    errs.append("LANE_ASBUILT l: delivered 7 != latency table 5 (+2)")       # off by N
    errs.extend(["R8_STALE x: y", "EMIT u: bad"])
    errs += ["R8_UNCOVERED p", "UNBOUND a"]
    assert list(errs) == ["EMIT u: bad", "UNBOUND a"] and len(errs.advisories) == 3
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    s = B.AdvisoryErrors(["LANE_ASBUILT l: delivered 7 != latency table 5", "R8_STALE x"])
    assert len(s) == 2 and s.advisories == []
    monkeypatch.delenv("OT_LATENCY_STRICT")
    eq = B.AdvisoryErrors()                                                    # equal lanes: nothing recorded at all
    assert list(eq) == [] and eq.advisories == []


def _binder(tmp_path, msg):
    hook = tmp_path / "hook.py"
    hook.write_text(f"def regen(ctx):\n    raise RuntimeError({msg!r})\n")
    return types.SimpleNamespace(ab={"param_regen": {"file": str(hook)}}, base=str(tmp_path), errors=B.AdvisoryErrors(), warns=[],
                                 plan_leaf_params=lambda: ({}, {}))


@pytest.mark.parametrize("strict", ["0", "1"])
def test_regen_params_hook_error_routing(tmp_path, monkeypatch, strict):
    monkeypatch.setenv("OT_LATENCY_STRICT", strict)
    me = _binder(tmp_path, STALE.split(": ", 1)[1])
    B.Binder.regen_params(me)
    if strict == "0":
        assert list(me.errors) == [] and len(me.errors.advisories) == 1 and "stale for this bind" in me.errors.advisories[0]
    else:
        assert len(me.errors) == 1 and me.errors.advisories == []
    me = _binder(tmp_path, "some other regen failure")                    # any other PARAM_REGEN: blocking either way
    B.Binder.regen_params(me)
    assert len(me.errors) == 1 and me.errors.advisories == []


def test_write_all_errors_records_the_advisory(tmp_path):
    B.write_all_errors(tmp_path, [], (), [STALE])
    j = json.loads((tmp_path / "bind_errors_all.json").read_text())
    assert j["verdict"] == "PASS" and j["n_errors"] == 0
    assert j["advisories"][0]["advisory"] is True and "stale for this bind" in j["advisories"][0]["error"]
    d = tmp_path / "d"
    d.mkdir()
    B.write_all_errors(d, ["EMIT u: bad"], (), [STALE])
    j = json.loads((d / "bind_errors_all.json").read_text())
    assert j["verdict"] == "FAIL" and j["n_errors"] == 1


def test_bind_summary_reports_advisories_and_still_counts_errors(tmp_path):
    (tmp_path / "bind_report.json").write_text(json.dumps({"errors": ["EMIT u: bad"], "advisories": [STALE]}))
    s = RG.bind_summary(tmp_path)
    assert s["errors"] == 1 and s["classes"] == {"EMIT": 1} and len(s["advisories"]) == 1


def test_flag_parses_default_off_and_pair_hook_is_guarded():
    src = Path(RG.__file__).read_text()
    assert "if not a.no_pair_regen and not lat_last and" in src       # (3) hook skipped
    assert 'benv["OT_BIND_LATENCY_LAST"] = "1"' in src                # (2) bind env only with the flag
    assert "lat_last = bool(getattr(a, \"latency_last\", False))" in src


def test_pre_latency_pricing_classes_are_report_only_by_default(monkeypatch):
    import gate_policy as GP
    lines = ["FAIL ISTPRICE 3 lane(s) over-cycle; fix", "FAIL ISTCYC lane L: x", "FAIL ISTCYC-KIT lane L", "FAIL FIXEDCYC lane L: fixed_cycles 3 != 4",
             "FAIL SCHEMA bad", "FAIL GEOM overlap", "FAIL ROWSINK m: sink gone", "FAIL RELAYSINK x", "FAIL LANDREMAP y", "FAIL GENDRY t", "FAIL INPUT z"]
    monkeypatch.delenv("OT_LATENCY_STRICT", raising=False)
    d = GP.demote(lines)
    assert d[:4] == ["WARN REPORT-ONLY " + x[5:] for x in lines[:4]]
    assert d[4:] == lines[4:]                                    # structural classes keep blocking
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    assert GP.demote(lines) == lines


def test_svc_arrival_gate_is_advisory_by_default(monkeypatch):
    import svc_arrival_check as SAC
    monkeypatch.setattr(SAC, "svc_touched", lambda b, r, t: ["svc_0"])
    monkeypatch.setattr(SAC, "gate_record", lambda d, s=None: (False, "FAIL: misaligned nodes 2, torn words 0"))
    monkeypatch.delenv("OT_LATENCY_STRICT", raising=False)
    rec, refuse = SAC.gate_decision({}, {}, [], "bind", "sha")
    assert refuse is None and "misaligned" in rec["advisory"]
    monkeypatch.setenv("OT_LATENCY_STRICT", "1")
    rec, refuse = SAC.gate_decision({}, {}, [], "bind", "sha")
    assert refuse and "misaligned" in refuse
