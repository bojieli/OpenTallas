import signoff_profile as SP


def _rec(n, w, **extra):
    c = dict(core_n=n, core_wns=w, err=0, trunc=0)
    return {"corners": {"ff": {"done": True, "rc": 0, "std_min_start": c, **extra}}}


def test_a_census_whose_worst_slack_rounds_to_zero_is_complete():
    m = SP.internal_hold_measurement(_rec(2, "-0.00"))
    assert m["complete"] is True and m["violators"] == 2 and m["wns_ps"] == 0


def test_contradictory_or_missing_census_stays_ambiguous():
    assert SP.internal_hold_measurement(_rec(2, "0.40"))["complete"] is False       # violators with a positive slack
    assert SP.internal_hold_measurement(_rec(0, "-3.00"))["complete"] is False      # no violators with a negative slack
    r = _rec(2, "-0.00"); r["corners"]["ff"]["std_min_start"]["trunc"] = 1
    assert SP.internal_hold_measurement(r)["complete"] is False                     # truncated list
    assert SP.internal_hold_measurement({"corners": {"ff": {"done": True, "rc": 0, "std_min_start": {"err": 0, "trunc": 0}}}})["complete"] is not True


def test_legacy_text_slack_can_record_failure_but_cannot_prove_clean_hold():
    rec = _rec(2, "-0.00")
    rec.update(verdict="SIGNED", release_qualified=True,
               parent_qualification={"release_qualified": True})
    SP.guard_release(rec)
    assert not rec["release_qualified"] and not rec["parent_qualification"]["release_qualified"]
    assert SP.internal_hold_measurement(_rec(2, "-3.00"))["violators"] == 2
    for count, slack in [(0, "0.00"), ("2", "-0.00"), (True, "-0.00"),
                         (2, "nan"), (2, "-inf"), (2, "-1e42"), (2, False)]:
        assert not SP.internal_hold_measurement(_rec(count, slack))["complete"]


def test_rounded_internal_violation_fails_even_with_a_boundary_advisory():
    for slack in (-0.0, 0.0, "-0.00", "0.00"):
        r = _rec(2.0, slack)
        r.update(drc=0, tt_wns=10, ff_wns=-12, verdict="SIGNED", reasons=[])
        j = SP.judge(r)
        assert j["verdict"] == "NOT SIGNED" and j["gates"]["hold_ff"] == "FAIL"
        assert j["internal_hold"]["complete"] and j["ff_hold_wns_ps"] == 0
        assert not j["hold_port_only"] and j["boundary_ff_hold_wns_ps"] == -12
        assert "2 internal violations" in j["reasons"][0]
        assert SP.apply(r, "minimal")["verdict"] == "NOT SIGNED"


def test_zero_with_no_internal_violations_retains_boundary_only_classification():
    for slack in (0.0, -0.0):
        r = _rec(0.0, slack)
        r.update(drc=0, tt_wns=10, ff_wns=-12)
        j = SP.judge(r)
        assert j["verdict"] == "SIGNED" and j["gates"]["hold_ff"] == "PASS"
        assert j["hold_port_only"] and j["internal_hold"]["violators"] == 0


def test_rounded_hold_gate_is_shared_by_summaries_and_full_records():
    r = _rec(1, -0.0)
    for summary in (dict(ff_census=r["corners"]["ff"]), dict(internal_hold=SP.internal_hold_measurement(r))):
        j = SP.judge(dict(summary, drc=0, tt_wns=5))
        assert j["gates"]["hold_ff"] == "FAIL" and j["verdict"] == "NOT SIGNED"
        assert not j["hold_port_only"]
