import os, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import mdrc_resid as M


def row(cat, bbox, parent, core, pose=(0, 0, 'N', 4000000, 4000000)):
    return dict(category=cat, bbox_dbu=[v * 4 for v in bbox], master='m', inst='i', pose=pose, layers=['M4'],
                parent=parent, core=core, p_nets_pins={'nA': ['p']}, pin_binding={})


# core pin on M4 track y=100..124, x 0..84 (local == global, pose N at origin); router wire nA on the adjacent track y=148..172 whose via enclosure ends
# at x=1035..: P via enclosure x 40..86 -> run with the pin = 44-? use run 35: P shape x 49..120, pin x 0..84 -> run 35
PIN = ('pin1', 'terminal', 'M4', [0, 100, 84, 124])


def mk(p_rects):
    parent = [('nA', k, 'M4', r) for k, r in p_rects]
    rows = [row('M4.S.5', [49, 124, 84, 124], parent, [PIN]), row('M4.S.5', [49, 148, 84, 148], parent, [PIN])]
    for r in rows: r['core'] = [(n, k, l, rc) for n, k, l, rc in [PIN]]
    return rows





def test_s5_bad_run_window():
    a = [0, 0, 84, 24]; b = [49, 48, 200, 72]       # gap 24, run 35
    assert M.s5_bad(a, b, 'M4')
    assert M.s5_bad(a, [84, 48, 200, 72], 'M4')       # run 0 flush: corner spacing 24 < 40
    assert not M.s5_bad(a, [116, 48, 200, 72], 'M4')  # end gap 32: corner distance 40
    assert not M.s5_bad(a, [40, 48, 200, 72], 'M4')   # run 44
    assert not M.s5_bad(a, [49, 24, 200, 48], 'M4')   # gap 0: same polygon
    assert not M.s5_bad(a, [49, 60, 200, 84], 'M4')   # gap 36


def test_plan_extend_to_44():
    pin = ('c', 'terminal', 'M4', [0, 100, 84, 124])
    P = [('nA', 'segment', 'M4', [49, 148, 400, 172]), ('nA', 'via_wire', 'M4', [49, 148, 95, 172])]
    r = dict(category='M4.S.5', bbox_dbu=[v * 4 for v in (49, 148, 84, 148)], master='m', inst='i', pose=(0, 0, 'N', 4000000, 4000000),
             layers=['M4'], parent=P, core=[pin], p_nets_pins={'nA': ['p']}, pin_binding={})
    r2 = dict(r, bbox_dbu=[v * 4 for v in (49, 124, 84, 124)])
    e = M.plan_group([r, r2], [0, 1], 'M4.S.5')
    assert e['op'] == 'extend'
    n = e['new']
    assert n[1] == 148 and n[3] == 172 and n[2] == 49 and n[0] <= 40      # grows west, same track, same width, touches the wire end
    assert 84 - n[0] >= 44


def test_plan_trim_patch():
    pin = ('c', 'terminal', 'M4', [0, 100, 84, 124])
    P = [('nA', 'segment', 'M4', [130, 148, 400, 172]), ('nA', 'rect_patch', 'M4', [60, 148, 130, 172])]
    r = dict(category='M4.S.5', bbox_dbu=[v * 4 for v in (60, 148, 84, 148)], master='m', inst='i', pose=(0, 0, 'N', 4000000, 4000000),
             layers=['M4'], parent=P, core=[pin], p_nets_pins={'nA': ['p']}, pin_binding={})
    e = M.plan_group([r, dict(r, bbox_dbu=[v * 4 for v in (60, 124, 84, 124)])], [0, 1], 'M4.S.5')
    assert e['op'] == 'trim' and e['new'][0] == 116 and e['new'][2] == 130


def test_plan_refuses_when_extension_hits_foreign_metal():
    pin = ('c', 'terminal', 'M4', [0, 100, 84, 124])
    blocker = ('other', 'segment', 'M4', [20, 148, 40, 172])     # sits where the stub would go
    P = [('nA', 'segment', 'M4', [49, 148, 400, 172])]
    r = dict(category='M4.S.5', bbox_dbu=[v * 4 for v in (49, 148, 84, 148)], master='m', inst='i', pose=(0, 0, 'N', 4000000, 4000000),
             layers=['M4'], parent=P + [], core=[pin, blocker], p_nets_pins={'nA': ['p']}, pin_binding={})
    e = M.plan_group([r, dict(r, bbox_dbu=[v * 4 for v in (49, 124, 84, 124)])], [0, 1], 'M4.S.5')
    assert e['op'] == 'none'


DEF = """VERSION 5.8 ;
UNITS DISTANCE MICRONS 1000 ;
COMPONENTS 1 ;
 - i1 BLK + PLACED ( 0 0 ) N ;
END COMPONENTS
NETS 2 ;
 - nA ( i1 p ) ( PIN q )
  + ROUTED M4 ( 100 148 ) ( 400 148 )
    NEW M4 ( 100 160 ) RECT ( -40 -12 0 12 ) ;
 - nB ( i1 r )
  + ROUTED M4 ( 0 500 ) ( 50 500 ) ;
END NETS
END DESIGN
"""


def test_apply_and_verify():
    d = tempfile.mkdtemp()
    open(d + '/a.def', 'w').write(DEF)
    json = __import__('json')
    json.dump([dict(op='trim', net='nA', layer='M4', old=[60, 148, 100, 172], new=[84, 148, 100, 172]),
               dict(op='extend', net='nB', layer='M4', old=[0, 488, 50, 512], new=[-30, 488, 0, 512])], open(d + '/e.json', 'w'))
    assert M.main(['apply', '--def', d + '/a.def', '--edits', d + '/e.json', '--out', d + '/b.def']) == 0
    out = open(d + '/b.def').read()
    assert 'RECT ( -16 -12 0 12 )' in out and 'NEW M4 ( -30 488 ) RECT ( 0 0 30 24 ) ;' in out
    assert M.main(['verify', '--before', d + '/a.def', '--after', d + '/b.def']) == 0
    # an edit that drops a terminal must fail verify
    open(d + '/c.def', 'w').write(out.replace('( PIN q )', ''))
    assert M.main(['verify', '--before', d + '/a.def', '--after', d + '/c.def']) == 1
