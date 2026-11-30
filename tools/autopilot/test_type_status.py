"""type_status: the counting rule and the one-cause choice."""
import type_status as TS


def kit(stage, t=1000.0, **kw):
    k = {"K": "/x/kit-wave/s81/ev1/items/a/gen/a", "host": "epyc7", "stage": stage, "t": t, "m": {}, "design": "dp_a"}
    k.update(kw)
    return k


def so(setup, hold, drc, verdict="SIGNED"):
    return {"setup": setup, "hold": hold, "drc": drc, "internal": True, "verdict": verdict, "reasons": [], "t": 1000.0}


def run(kits, **kw):
    a = dict(current="ev1", running=[], hold="", wave=None, now=2000.0, index_hit=False)
    a.update(kw)
    return TS.classify(kits, **a)


def test_counting_rule():
    assert TS.passes(so(-42, 0, 0))
    assert not TS.passes(so(-42.1, 0, 0))
    assert not TS.passes(so(0, -0.1, 0))
    assert not TS.passes(so(0, 0, 1))
    assert not TS.passes(so(None, 0, 0))


def test_one_cause_per_type():
    r = run([kit("signoff", so=so(-100, -3, 4))])
    assert (r["cause_class"], r["blocker_stage"]) == ("DRC", "signoff") and "setup -100" in r["cause"]
    assert run([kit("signoff", so=so(1, 0, 0))])["cause_class"] == "PASS-NOT-COUNTED"
    assert run([kit("cts", err="5_1_grt.log: [ERROR GRT-0116] Global routing finished with congestion.", m={"grt_overflow": 7})])["cause_class"] == "OVERFLOW"
    assert run([kit("place", m={"place_setup": -347.0})])["cause_class"] == "SETUP"
    assert run([kit("place", m={"place_setup": 5.0})])["cause_class"] == "ROUTE-NOT-LAUNCHED"
    assert run([kit("place", m={"place_setup": 5.0})], hold="owner=X eta=2026-11-30 09:00 r")["cause_class"] == "HELD"
    assert run([])["cause_class"] == "NEVER-LAUNCHED"
    assert run([], running=[("epyc7", "/d", "3_3_place_gp")])["cause_class"] == "RUNNING"


def test_names():
    assert TS.base_name("kv3_pc_v1__cl7f648944__r817e6c402") == "kv3_pc_v1"
    assert TS.family("col_h9_r2__t1__clb8d86cd5__pv6a2b031b") == "col_h#_r#__t#"
    assert not TS.die_ok({"K": "/a/kit-wave/hbm/e/items/x"}, "s81")
    assert TS.kit_name("/c/ot-jobs/hd_turn_b-route-civil-redfish-1-2/work") == "hd_turn_b"
    assert TS.kit_name("/c/private/L/hd_lep0N_1129194241/gen/hd_lep0N") == "hd_lep0N"


def test_known_defect():
    r = TS.apply_holds(run([kit("signoff", so=so(1, 0, 0))]), ["C-X"], [])
    assert r["cause_class"] == "KNOWN-DEFECT"
    r = TS.apply_holds(run([kit("signoff", so=so(-100, 0, 0))]), ["C-X"], [])
    assert r["cause_class"] == "SETUP" and "C-X" in r["cause"]
    r = TS.apply_holds(run([kit("signoff", so=so(1, 0, 0))]), [], [("epyc7", "/x/kit-wave/", "KNOWN-DEFECT[C-Y]: z")])
    assert r["cause_class"] == "KNOWN-DEFECT"
