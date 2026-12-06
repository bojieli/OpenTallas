"""OWNER 12-06: a port-start (input-port) hold miss is the parent's job and never fails a record in the counter (rminimal)."""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import release_tree_plan as R  # noqa: E402

rminimal = R._PROV_NS["rminimal"]
IH = dict(schema="opentallas.internal_ff_hold.v1", complete=True, wns_ps=0.0, violators=0)


def rec(**kw):
    return dict(dict(checks=dict(drc=dict(count=0), setup_tt=dict(wns_ps=10.0), hold_ff=dict(wns_ps=-120.0, verdict="FAIL")),
                     signed_period_ps=833.0, corners=dict(tt=dict(periods=dict(clk=833.0)))), **kw)


def test_raw_port_start_miss_with_clean_internal_census_counts():
    assert rminimal(rec(internal_hold=IH))


def test_without_internal_census_or_with_violators_it_does_not_count():
    assert not rminimal(rec())
    assert not rminimal(rec(internal_hold=dict(IH, violators=3, wns_ps=-5.0)))
    assert not rminimal(rec(internal_hold=dict(IH, complete=False)))


def test_other_gates_still_apply_to_a_port_start_record():
    bad = rec(internal_hold=IH)
    bad["checks"]["setup_tt"]["wns_ps"] = -60.0
    assert not rminimal(bad)
    bad = rec(internal_hold=IH)
    bad["checks"]["drc"]["count"] = 3
    assert not rminimal(bad)
