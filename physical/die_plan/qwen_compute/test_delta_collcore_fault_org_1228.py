import pytest
from delta_collcore_fault_org_1228 import apply


def plan(south):
    row = dict(conn='bus:io_collective__fault', regs_um=[[1.0, 2.0], [3.0, 4.0]],
               or_groups=[dict(name='south', regs_um=south), dict(name='north', regs_um=[[9.0, 9.0], [8.0, 8.0]])])
    return dict(partition_types=dict(coll_core=dict(internal_stations=[row, dict(conn='bus:other', regs_um=[])])))


def test_first_chain_becomes_the_row():
    p = plan([[5.0, 5.0], [6.0, 6.0]])
    apply(p)
    r = p['partition_types']['coll_core']['internal_stations'][0]
    assert r['or_groups'][0]['regs_um'] == r['regs_um']
    assert r['or_groups'][1]['regs_um'] == [[9.0, 9.0], [8.0, 8.0]]


def test_depth_mismatch_is_refused():
    with pytest.raises(AssertionError):
        apply(plan([[5.0, 5.0]]))
