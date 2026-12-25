"""GATE-SPEEDUP (OWNER slim check 11-29): a gate record whose BLOCKING check failed refuses the switch, optimistic or not;
report-only results, checks that could not judge and records of the older gate do not."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import publish_gate as PG  # noqa: E402


# ------------------------------------------------------------------ a judged blocking failure refuses the switch, optimistic or not
def _gated(static=None, guard=None):
    import test_publish_gate as TG
    tg = TG.Gate("test_good_tree_passes_and_applies")
    tg.setUp()
    tree, plan_f = TG.mk_tree(tg.td)

    def st(*a):
        out = TG.hash_static(*a)
        out.update(static or {})
        return out
    rec = PG.run_gate(tg.c, TG.cand(tree, plan_f), "/x/old", "E0", static_fn=st, dry_fn=TG.dry_pass, TC=TG.TC,
                      guard_fn=lambda *a, **k: guard or {"verdict": "PASS"})
    return TG, tg, tree, plan_f, rec


def _apply(TG, tg, tree, plan_f):
    import apply_reviewed_tree_marker as A
    return A.apply_marker(tg.c, TG.cand(tree, plan_f), "/x/old", "E0", pilot_item="t1", TC=TG.TC, optimistic=True)


def _live(tg):
    return json.loads((tg.c / "autopilot/kit_wave.json").read_text())["dies"]["kv"]["src"]


@pytest.mark.parametrize("static,guard", [
    (dict(pre_g0={"verdict": "FAIL", "pre_rc": 0, "g0_rc": 1, "tail": "G0: ERROR abutment pa / pb do not abut"}), None),
    (dict(pre_g0={"verdict": "FAIL", "pre_rc": 1, "g0_rc": 0, "tail": "FAIL ISTPRICE lane x"}), None),
    (dict(topology={"verdict": "FAIL", "why": "kit_topology t3"}), None),
    (dict(peer_abi={"verdict": "FAIL", "why": "PEER-ABI-MISMATCH"}), None),
    (None, {"verdict": "FAIL", "why": "APPLY-GUARD: t1 [signed off on x]"})])
def test_blocking_gate_failure_refuses_the_optimistic_apply(static, guard):
    TG, tg, tree, plan_f, rec = _gated(static, guard)
    assert rec["verdict"] == "FAIL" and rec["policy"] == PG.GATE_POLICY
    with pytest.raises(AssertionError, match="APPLY REFUSED"):
        _apply(TG, tg, tree, plan_f)
    assert _live(tg) == "/x/old"
    import publish_apply as PA
    from types import SimpleNamespace as NS
    cf = tg.c / "cand.json"
    cf.write_text(json.dumps(TG.cand(tree, plan_f)))
    a = NS(coord=str(tg.c), candidate=str(cf), expect_source="/x/old", expect_event="E0", lane="L", die="")
    assert PA.cmd_apply(a, apply_fn=lambda *x, **k: pytest.fail("switched")) == 7


def test_report_only_results_apply():
    TG, tg, tree, plan_f, rec = _gated(dict(foreign_tree={"verdict": "ADVISORY"}, bound_params={"verdict": "ADVISORY"},
                                            topology={"verdict": "UNKNOWN"}),
                                       {"verdict": "REPORT", "why": "APPLY-GUARD: t1 [WAIT-PLAN-VISUAL]"})
    assert rec["verdict"] == "PASS"
    assert _apply(TG, tg, tree, plan_f)["applied"] == "kv" and _live(tg) == str(tree)


@pytest.mark.parametrize("static", [
    dict(pre_g0={"verdict": "FAIL", "why": "no PG_STATIC line (rc 1)"}),                    # never admitted / host gone
    dict(pre_g0={"verdict": "FAIL", "pre_rc": 99, "g0_rc": 99}),                            # checker could not run
    dict(topology={"verdict": "FAIL", "why": "topology check did not produce a result"})])
def test_a_check_that_could_not_judge_only_warns(static):
    TG, tg, tree, plan_f, rec = _gated(static)
    got = _apply(TG, tg, tree, plan_f)
    assert got["applied"] == "kv" and any("publish_gate" in w for w in got["warnings"])


def test_a_record_of_the_older_gate_only_warns_so_tonights_applies_are_not_stranded():
    TG, tg, tree, plan_f, rec = _gated(dict(pre_g0={"verdict": "FAIL", "pre_rc": 1, "g0_rc": 0}))
    p = PG.record_path(tg.c, "kv", TG.MANIFEST)
    old = json.loads(p.read_text())
    del old["policy"]
    p.write_text(json.dumps(old))
    assert _apply(TG, tg, tree, plan_f)["applied"] == "kv"
