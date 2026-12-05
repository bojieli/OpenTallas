import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import type_window_swap as m

def T():
    return {'buses': [{'name': 'a', 'face': 'E', 'window_um': [10, 40]}, {'name': 'c', 'face': 'E', 'window_um': [60, 70]}, {'name': 'b', 'face': 'E', 'window_um': [80, 100]},
                      {'name': 'w', 'face': 'W', 'window_um': [0, 5]}],
            'clock': {'landing_contract': {'pins': [{'name': 'fclk_in_a', 'xy_um': [216.0, 12.0]}, {'name': 'fclk_in_b', 'xy_um': [216.0, 85.0]}], 'collector_children': []}}}

def test_type_window_swap():
    t = T()
    try: m.swap(t, 'a', 'b'); raise SystemExit('bus c inside span must refuse')
    except ValueError as e: assert 'inside' in str(e)
    t = T(); t['buses'].pop(1); d = m.swap(t, 'a', 'b')
    B = {x['name']: x['window_um'] for x in t['buses']}
    assert B['b'] == [10, 30] and B['a'] == [70, 100], B        # lengths 30 and 20 kept, gap 40 kept
    assert d == {'a': 60, 'b': -70}, d
    assert t['clock']['landing_contract']['pins'][0]['xy_um'] == [216.0, 72.0] and t['clock']['landing_contract']['pins'][1]['xy_um'] == [216.0, 15.0]
    t = T()
    try: m.swap(t, 'a', 'w'); raise SystemExit('different faces must refuse')
    except ValueError as e: assert 'face' in str(e)

