"""BIND-TOL: per-lane latency tolerance (latency.lanes[].tol, latency.elastic_receivers) in LATCHECK-1, bind LANE_CYCLES, R8 pads and
equal-depth groups.  Absent field = today's behaviour."""
import copy
import os
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import align_groups as AG  # noqa: E402
import lane_asbuilt_latency as LAL  # noqa: E402
import latency_policy as LP  # noqa: E402
import latency_tol as LT  # noqa: E402
import r8  # noqa: E402
import test_align_groups as TAG  # noqa: E402
import test_lane_asbuilt_latency as TL  # noqa: E402


def lane_plan(table=15, **latch):
    P = TL.plan(table=table)
    P["latency"]["lanes"]["L0"].update(latch)
    return P


def verdict(P, rtl_d=9):
    recs, errs = TL.run(P, TL.src_rtl(), TL.dst_rtl(D=rtl_d))
    return recs[0], errs


# ---- absent field identity ----------------------------------------------------------------------------------------------
def test_absent_field_is_identical():
    P = lane_plan()
    assert LT.resolve(P) == ({}, [], {})
    rec, errs = verdict(P)                         # delivered 17 vs table 15: today's FAIL
    assert rec["verdict"] == "FAIL" and rec["delta"] == 2 and "tol" not in rec and len(errs) == 1
    P0 = lane_plan(tol=0)
    rec0, errs0 = verdict(P0)
    assert rec0 == rec and errs0 == errs           # tol 0 == absent, record included
    assert "lane_elastic" not in LAL.summary([rec]) and "tol_pass" not in LAL.summary([rec])


# ---- N window, both sides -----------------------------------------------------------------------------------------------
def test_tol_window_both_sides():
    for table, delta in ((15, 2), (19, -2)):       # delivered 17: +2 over the table, -2 under it
        for tol, want in ((1, "FAIL"), (2, "TOL-PASS"), (3, "TOL-PASS")):
            rec, errs = verdict(lane_plan(table=table, tol=tol))
            assert rec["delta"] == delta and rec["verdict"] == want, (table, tol)
            assert bool(errs) == (want == "FAIL")
    rec, errs = verdict(lane_plan(table=17, tol=2))          # exact delivery with a tol is a plain PASS
    assert rec["verdict"] == "PASS" and not errs
    sm = LAL.summary([verdict(lane_plan(tol=2))[0]])
    assert sm["tol_pass"] == 1 and sm["verdict"] == "PASS" and sm["failed"] == 0


# ---- "any" in every mode ------------------------------------------------------------------------------------------------
def test_any_is_elastic_even_strict(monkeypatch):
    for strict in ("1", "0"):
        monkeypatch.setenv("OT_LATENCY_STRICT", strict)
        assert LP.strict() == (strict == "1")
        for table in (15, 40, 3):
            rec, errs = verdict(lane_plan(table=table, tol="any"))
            assert rec["verdict"] == "ELASTIC" and errs == []
    sm = LAL.summary([rec])
    assert sm["lane_elastic"] == 1 and sm["failed"] == 0 and sm["verdict"] == "PASS"


def test_any_unobserved_end_is_still_elastic():
    P = lane_plan(tol="any")
    rows = [dict(lane="L0", src="p", dst="q", bus_out="o", bus_in="i", plan_cycles=15)]
    recs, errs = LAL.check(P, rows, lambda p: None, {"p": "S", "q": "R"}.get, P["partition_types"], {}.get)
    assert recs[0]["verdict"] == "ELASTIC" and errs == []
    recs, _ = LAL.check(lane_plan(), rows, lambda p: None, {"p": "S", "q": "R"}.get, P["partition_types"], {}.get)
    assert recs[0]["verdict"] == "UNOBSERVED"


# ---- receiver-class rules -----------------------------------------------------------------------------------------------
def rule_plan(rules, **latch):
    P = lane_plan(**latch)
    P["latency"]["elastic_receivers"] = rules
    return P


def test_rule_resolves_by_sink_and_lane_wins():
    P = rule_plan([dict(type="R", port="i", tol="any")])
    assert LT.resolve(P) == ({"L0": "any"}, [], {0: 1})
    assert verdict(P)[0]["verdict"] == "ELASTIC"
    assert LT.resolve(rule_plan([dict(module="R.*", port="i", tol=2)])) [0] == {"L0": 2}
    P = rule_plan([dict(type="R", port="i", tol="any")], tol=0)       # lane-level tol (even 0) wins over the rule
    assert LT.resolve(P)[0] == {} and verdict(P)[0]["verdict"] == "FAIL"
    P = rule_plan([dict(type="R", port="i", tol="any")], tol=3)
    assert LT.resolve(P)[0] == {"L0": 3}
    P = rule_plan([dict(type="R", port="i", tol=1), dict(type="R", port="i", tol="any")])   # first match wins, later rule still matched
    assert LT.resolve(P)[0] == {"L0": 1}


def test_bad_rules_fail_closed():
    bad = [([dict(type="R", port="zz", tol="any")], "LATENCY_TOL_RULE_UNMATCHED"),
           ([dict(type="Q", port="i", tol=1)], "LATENCY_TOL_RULE_UNMATCHED"),
           ([dict(type="R", port="i", tol=-1)], "LATENCY_TOL_BAD"),
           ([dict(type="R", port="i", tol=1.5)], "LATENCY_TOL_BAD"),
           ([dict(type="R", port="i", tol=True)], "LATENCY_TOL_BAD"),
           ([dict(type="R", port="i", tol="many")], "LATENCY_TOL_BAD"),
           ([dict(type="R", port="(", tol=1)], "LATENCY_TOL_BAD"),
           ([dict(port="i", tol=1)], "LATENCY_TOL_BAD"),
           ([dict(type="R", port="i", tol=1, zap=1)], "LATENCY_TOL_BAD"),
           ({"type": "R"}, "LATENCY_TOL_BAD")]
    for rules, cls in bad:
        errs = LT.validate(rule_plan(rules))
        assert errs and all(e.startswith(cls) for e in errs), (rules, errs)
        assert not LP.is_latency_class(errs[0])           # never demoted to an advisory
    errs = LT.validate(lane_plan(tol="x"))
    assert errs and errs[0].startswith("LATENCY_TOL_BAD latency.lanes[L0].tol")
    assert LT.validate(rule_plan([dict(type="R", port="i", tol="any")])) == []


# ---- bind LANE_CYCLES / LANE_LATENCY ------------------------------------------------------------------------------------
def test_bind_lane_tolerates():
    import bind
    for latch, delta, want in (({}, 1, False), ({"tol": 1}, 1, True), ({"tol": 1}, -2, False), ({"tol": "any"}, 99, True)):
        B = SimpleNamespace(plan=lane_plan(**latch))
        assert bind.Binder.lane_tolerates(B, "L0", delta) is want, (latch, delta)
    B = SimpleNamespace(plan=lane_plan())
    assert bind.Binder.lane_tolerates(B, "other", 1) is False


# ---- R8 pads: an elastic lane neither receives nor causes pads ----------------------------------------------------------
def r8_bg():
    def m(port, lane, asb, bound):
        return dict(sink_port=port, sink_bits=[[0, 7]], source="u_s." + port, source_bits=[[0, 7]], asbuilt_stages=asb,
                    bound_stages=bound, landed_stages=bound, lane=lane)
    # one bus group, two lanes: N (+0 offset) and X (+5 offset as bound: a register added on X)
    return dict(die="t", landing=[dict(sink="u_rx", sink_part="hc0", src_part="tap", members=[m("a", "N", 2, 2), m("b", "X", 2, 7)])], replica=[])


def test_r8_siblings_not_padded_by_elastic_lane():
    raw = dict(r8_bg_raw := {"die": {"name": "t"}, "partitions": [{"name": "hc0", "type": "th0"}, {"name": "tap", "type": "tt"}]},
               latency={"lanes": {}})
    mem, _ = r8.solve(r8_bg(), raw)
    assert {x["lane"]: x["pad"] for x in mem} == {"N": 5, "X": 0}       # today: the sibling N is padded to X's depth
    el = copy.deepcopy(raw)
    el["latency"]["lanes"]["X"] = dict(cycles=9, tol="any")
    mem, _ = r8.solve(r8_bg(), el)
    assert {x["lane"]: x["pad"] for x in mem} == {"N": 0, "X": 0}       # elastic: no pad either way
    msgs, st = r8.check(r8_bg(), raw)
    assert st["groups_unequal"] == 1
    msgs, st = r8.check(r8_bg(), el)
    assert st["groups_unequal"] == 0 and not msgs


# ---- equal-depth groups -------------------------------------------------------------------------------------------------
def test_align_group_ignores_elastic_lane():
    B = TAG.toy(out_cycles={("data", 0): 3})                 # data[0] a stage deeper than busy / data[1..3] (lane L_B0_A0_3)
    P = TAG.plan()
    groups, _ = AG.parse(P)
    m, _ = AG.collect(B, groups, {}, extra=lambda *_: 0)
    _, errs = AG.check(groups, m)
    assert any(e.startswith("ALIGN_GROUP") for e in errs)
    _, errs = AG.check(groups, m, elastic={"L_B0_A0_3"})
    assert errs == []


# ---- schema: the plan may carry the fields ------------------------------------------------------------------------------
def test_schema_accepts_tol_fields():
    import schema
    P = lane_plan(tol="any")
    P["latency"]["elastic_receivers"] = [dict(type="R", port="i", tol=2, note="x")]
    js = schema.SCHEMA if hasattr(schema, "SCHEMA") else None
    lat = schema_latency()
    import jsonschema
    jsonschema.validate(P["latency"], lat)
    for bad in (dict(tol=-1), dict(tol="many")):
        Q = lane_plan(**bad)
        try:
            jsonschema.validate(Q["latency"], lat)
        except jsonschema.ValidationError:
            continue
        raise AssertionError(bad)


def schema_latency():
    import schema
    for name in dir(schema):
        v = getattr(schema, name)
        if isinstance(v, dict) and "properties" in v and "latency" in v["properties"]:
            return v["properties"]["latency"]
    raise AssertionError("plan schema dict not found")
