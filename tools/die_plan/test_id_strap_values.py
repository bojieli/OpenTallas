import pytest

import id_strap_values as V
import strap_tie as T


def plan():
    return dict(partition_types=[dict(name='hd_tile', id_straps=[dict(name='strap_row0', width=17)])],
                partitions=[dict(name='t0', type='hd_tile', id_straps={'strap_row0': 130, 'strap_ten': 1}),
                            dict(name='t1', type='hd_tile', id_straps={'strap_row0': 0, 'strap_ten': 0}),
                            dict(name='s0', type='hd_serdes', id_straps={'strap_rst_ph': 1}),
                            dict(name='x', type='hd_ctl')])


def test_integers_become_sized_literals_and_read_back_through_strap_tie():
    v = V.export(plan())
    assert v['hd_tile']['t0'] == {'strap_row0': "17'b00000000010000010", 'strap_ten': "1'b1"}
    assert v['hd_serdes']['s0'] == {'strap_rst_ph': "1'b1"} and 'x' not in str(v)
    assert [T.bit_of(v['hd_tile']['t0'], f'strap_row0[{i}]') for i in (1, 7, 8)] == [1, 1, 0]
    assert V.summary(v) == dict(types=2, instances=3, bits=17 + 1 + 17 + 1 + 1)


def test_value_wider_than_port_is_refused():
    p = plan()
    p['partitions'][0]['id_straps']['strap_row0'] = 1 << 17
    with pytest.raises(V.ValuesError, match='does not fit'):
        V.export(p)


def test_unknown_width_and_negative_are_refused():
    p = plan()
    p['partitions'][3]['id_straps'] = {'strap_unknown': 1}
    with pytest.raises(V.ValuesError, match='no declared width'):
        V.export(p)
    p = plan()
    p['partitions'][1]['id_straps']['strap_row0'] = -1
    with pytest.raises(V.ValuesError, match='nonnegative'):
        V.export(p)


def test_count_values_merge_and_conflict():
    cv = {'hd_tile': {'t0': {'strap_ca_pad': "1'b0"}}}
    assert V.export(plan(), cv)['hd_tile']['t0']['strap_ca_pad'] == "1'b0"
    with pytest.raises(V.ValuesError, match='disagree'):
        V.export(plan(), {'hd_tile': {'t0': {'strap_ten': "1'b0"}}})
