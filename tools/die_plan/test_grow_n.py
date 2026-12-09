import copy
import json

import grow_n


def _plan():
    return {
        'partition_types': {'t': {
            'outline_um': [100.0, 1000.0],
            'relay_sites': {'u_a/q[0]': [10.0, 500.0], 'u_b/q[0]': [10.0, 40.0]},
            'hard_cores': [{'inst': 'u_t', 'origin_um': [5.0, 80.0],
                            'clock_entry_access': {'pin': 'ck', 'footprints_um': {'M5': [[1.0, 600.0, 2.0, 601.0]]}}}],
            'internal_stations': [{'conn': 'bus:x', 'regs_um': [[1.0, 300.0]]}],
            'buses': [{'name': 'e', 'face': 'E', 'window_um': [200.0, 300.0]},
                      {'name': 's', 'face': 'S', 'window_um': [200.0, 300.0]}],
            'ft_slots': [{'name': 'a', 'in_face': 'W', 'in_window_um': [900.0, 990.0], 'out_face': 'N', 'out_window_um': [4.0, 90.0]}],
        }},
        'reset': {'in_sites': {'t': [8.0, 700.0], 'other': [8.0, 700.0]}},
    }


def test_top_level_relay_sites_move():
    p = _plan()
    grow_n.grow_type(p, 't', dy=25.92, cut=69.1)
    assert p['partition_types']['t']['relay_sites'] == {'u_a/q[0]': [10.0, 525.92], 'u_b/q[0]': [10.0, 40.0]}


def test_cores_witnesses_windows_and_reset_site_move_together():
    p = _plan()
    before = copy.deepcopy(p)
    grow_n.grow_type(p, 't', dy=25.92, cut=69.1)
    t = p['partition_types']['t']
    assert t['outline_um'] == [100.0, 1025.92]
    assert t['hard_cores'][0]['origin_um'] == [5.0, 105.92]
    assert t['hard_cores'][0]['clock_entry_access']['footprints_um']['M5'] == [[1.0, 625.92, 2.0, 626.92]]
    assert t['internal_stations'][0]['regs_um'] == [[1.0, 325.92]]
    assert t['buses'][0]['window_um'] == [225.92, 325.92]
    assert t['buses'][1]['window_um'] == before['partition_types']['t']['buses'][1]['window_um']
    assert t['ft_slots'][0]['in_window_um'] == [925.92, 1015.92]
    assert t['ft_slots'][0]['out_window_um'] == [4.0, 90.0]
    assert p['reset']['in_sites'] == {'t': [8.0, 725.92], 'other': [8.0, 700.0]}


def test_command_line(tmp_path):
    src, out = tmp_path / 'p.json', tmp_path / 'o.json'
    src.write_text(json.dumps(_plan()))
    assert grow_n.main([str(src), str(out), 't']) == 0
    assert json.loads(out.read_text())['partition_types']['t']['relay_sites']['u_a/q[0]'] == [10.0, 525.92]
