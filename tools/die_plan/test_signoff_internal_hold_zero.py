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
