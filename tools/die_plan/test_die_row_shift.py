import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import die_row_shift as m

def plan():
    return {'die': {'outline_um': [1000, 400], 'io': [{'name': 'ioA', 'part': 'a', 'rect_um': [0, 0, 100, 50]}],
                    'pg': {'domains': [{'io': ['ioA'], 'rect_um': [0, 0, 100, 50], 'bumps': {'rect_um': [0, 5, 100, 50]}}]}},
            'partition_types': {'t': {'outline_um': [100, 100]}},
            'partitions': [{'name': 'a', 'type': 't', 'origin_um': [0, 0]}, {'name': 'b', 'type': 't', 'origin_um': [100, 0]}, {'name': 'c', 'type': 't', 'origin_um': [300, 0]}],
            'ports': [{'src': {'part': 'a'}, 'dst': {'part': 'b'}, 'width': 7}]}

def test_die_row_shift():
    p = plan(); bad, broken, ios = m.apply(p, 50, ['a'])           # a: 50..150 overlaps b
    assert any('overlaps b' in x for x in bad)
    p = plan(); bad, broken, ios = m.apply(p, 100, ['b', 'a'])       # a and b move together: no overlap, link kept
    assert not bad and not broken and p['partitions'][0]['origin_um'][0] == 100 and p['die']['io'][0]['rect_um'] == [100, 0, 200, 50]
    assert p['die']['pg']['domains'][0]['bumps']['rect_um'] == [100, 5, 200, 50]
    p = plan(); bad, broken, ios = m.apply(p, 50, ['c'])             # c alone: nothing touches it
    assert not bad and not broken
    p = plan(); p['partitions'][2]['origin_um'][0] = 700; bad, broken, ios = m.apply(p, 150, ['b'])   # b moves away from a: link breaks
    assert not bad and broken == {('a', 'b'): 7}
    p = plan(); bad, broken, ios = m.apply(p, 5000, ['c']); assert any('leaves the die' in x for x in bad)

