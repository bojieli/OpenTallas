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
    assert "--latency-last" in ap_args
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


def test_bind_downgrades_only_the_stale_pair_image_class():
    on, off = {"OT_BIND_LATENCY_LAST": "1"}, {}
    assert B.latency_last_advisory(STALE, on)
    assert not B.latency_last_advisory(STALE, off)                       # default: still an error
    assert not B.latency_last_advisory(STALE, {"OT_BIND_LATENCY_LAST": "0"})
    for e in OTHER_ERRORS:                                               # mutants: every other class stays blocking with the flag
        assert not B.latency_last_advisory(e, on), e


def _binder(tmp_path, msg):
    hook = tmp_path / "hook.py"
    hook.write_text(f"def regen(ctx):\n    raise RuntimeError({msg!r})\n")
    me = types.SimpleNamespace(ab={"param_regen": {"file": str(hook)}}, base=str(tmp_path), errors=[], advisories=[], warns=[],
                               plan_leaf_params=lambda: ({}, {}))
    return me


@pytest.mark.parametrize("flag", ["0", "1"])
def test_regen_params_hook_error_routing(tmp_path, monkeypatch, flag):
    monkeypatch.setenv("OT_BIND_LATENCY_LAST", flag)
    stale_body = STALE.split(": ", 1)[1]
    me = _binder(tmp_path, stale_body)
    B.Binder.regen_params(me)
    if flag == "1":
        assert me.errors == [] and len(me.advisories) == 1 and "stale for this bind" in me.advisories[0]
    else:
        assert len(me.errors) == 1 and me.advisories == []
    me = _binder(tmp_path, "K round trips differ per frame")          # another PARAM_REGEN: blocking either way
    B.Binder.regen_params(me)
    assert len(me.errors) == 1 and me.advisories == []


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
