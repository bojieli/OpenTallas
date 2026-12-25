"""QC-PIPE-RTL 12-22: landing_ring_slot_capture (ot_dp_clk_landing_ca/_cas RCAP).  Opt-in per landed bus, default absent:
the emitted RTL is byte-identical; with the key the named ring gets .RCAP(1), prices no cycle, other rings stay as they were."""
import copy
import pytest
from clock_landings import Landings,LandingError
from test_clock_landings import ca_vehicle,vehicle,B_BODY
from test_count_straps import strap_vehicle

@pytest.mark.parametrize('strapped',[False,True])
def test_slot_capture_is_explicit_and_adds_no_cycles(strapped):
    p,t=strap_vehicle() if strapped else ca_vehicle()
    base=Landings(copy.deepcopy(p),copy.deepcopy(t));baseline=base.type_rtl('B',B_BODY)
    assert 'RCAP' not in baseline
    p['partition_types']['B']['landing_ring_slot_capture']=[]
    off=Landings(copy.deepcopy(p),copy.deepcopy(t));assert off.type_rtl('B',B_BODY)==baseline
    p['partition_types']['B']['landing_ring_slot_capture']=['y']
    on=Landings(p,t);text=on.type_rtl('B',B_BODY)
    assert text.count('.RCAP(1)')==1
    assert text.replace(', .RCAP(1)','')==baseline
    record=on.manifest()['reset_placements']['B']['y']
    assert record['ring_slot_capture'] is True and record['slot_capture_added_cycles']==0
    assert on.manifest()['lane_added_cycles']==base.manifest()['lane_added_cycles']

def test_slot_capture_unnamed_bus_changes_nothing():
    p,t=ca_vehicle();base=Landings(copy.deepcopy(p),copy.deepcopy(t)).type_rtl('B',B_BODY)
    p['partition_types']['B']['landing_ring_slot_capture']=['no_such_bus']
    assert Landings(p,t).type_rtl('B',B_BODY)==base

def test_slot_capture_rejects_plain_ring_or_bad_type():
    p,t=vehicle();p['partition_types']['B']['landing_ring_slot_capture']=['y']
    with pytest.raises(LandingError,match='count-aligned'):Landings(p,t).type_rtl('B',B_BODY)
    for bad in ('y',[1],['y','y']):
        p,t=ca_vehicle();p['partition_types']['B']['landing_ring_slot_capture']=bad
        with pytest.raises(LandingError,match='list of distinct'):Landings(p,t).type_rtl('B',B_BODY)
