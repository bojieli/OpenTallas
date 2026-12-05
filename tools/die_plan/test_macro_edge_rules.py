import os, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import macro_edge_rules as M

LEF = """MACRO blk
  SIZE 1.0 BY 1.0 ;
  PIN a
    PORT
      LAYER M4 ;
        RECT 0.0 0.40 0.1 0.45 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT 0 0 1 1 ;
  END
END blk
"""
# macro placed at (10000,10000) nm, box 10000..11000.  Patches (dbu = nm):
#  p1 pokes 1 nm into the left edge away from the pin  -> must clip
#  p2 overlaps the pin on its own net                  -> must stay
#  p3 deep overlap 50 nm                               -> must stay
DEF = """UNITS DISTANCE MICRONS 1000 ;
COMPONENTS 1 ;
 - u0 blk + PLACED ( 10000 10000 ) N ;
END COMPONENTS
NETS 1 ;
 - n1 ( PIN x )
  + ROUTED M4 ( 9900 10700 ) RECT ( 0 0 101 24 )
  NEW M4 ( 9900 10400 ) RECT ( 0 0 105 50 )
  NEW M4 ( 9900 10800 ) RECT ( 0 0 150 24 )
  NEW M4 ( 9900 10200 ) RECT ( 0 0 100 24 ) ;
END NETS
"""


def _run(tmp, extra=()):
    d = os.path.join(tmp, 'a.def'); l = os.path.join(tmp, 'a.lef'); o = os.path.join(tmp, 'o.def')
    open(d, 'w').write(DEF); open(l, 'w').write(LEF)
    assert M.main(['clip', '--def', d, '--lef', l, '--out', o, '--layers', 'M4'] + list(extra)) == 0
    return d, o, open(o).read()


def test_clip_trims_only_the_poking_patch():
    with tempfile.TemporaryDirectory() as t:
        d, o, s = _run(t)
        assert 'RECT ( 0 0 100 24 )' in s.split('10700')[1].split('\n')[0]   # p1 trimmed to the edge
        assert 'RECT ( 0 0 105 50 )' in s       # pin landing untouched
        assert 'RECT ( 0 0 150 24 )' in s       # deep overlap untouched
        assert M.main(['verify', '--before', d, '--after', o]) == 0


def test_without_tool_the_poke_remains():
    assert 'RECT ( 0 0 101 24 )' in DEF         # the input has the 1 nm poke the tool must remove
    with tempfile.TemporaryDirectory() as t:
        _, _, s = _run(t, ['--max-poke', '0'])
        assert 'RECT ( 0 0 101 24 )' in s       # disabled -> unchanged -> the test above fails without the tool


def test_verify_rejects_other_changes():
    with tempfile.TemporaryDirectory() as t:
        d, o, s = _run(t)
        open(o, 'w').write(s.replace('ROUTED', 'FIXED'))
        assert M.main(['verify', '--before', d, '--after', o]) == 1


def test_edge_obs_keeps_pin_open():
    with tempfile.TemporaryDirectory() as t:
        d = os.path.join(t, 'a.def'); l = os.path.join(t, 'a.lef')
        open(d, 'w').write(DEF); open(l, 'w').write(LEF)
        macros = M.macro_geometry(d, [l])
        rs = [r for r in M.edge_rects(macros, 60, 24) if r[0] == 'M4' and r[3] == 10000]   # left strip
        # pin y 10400..10450 with 24 nm gaps -> strip covers 10000..10376 and 10474..11000
        assert sorted((r[2], r[4]) for r in rs) == [(10000, 10376), (10474, 11000)]


def test_edge_obs_config_knob_idempotent():
    with tempfile.TemporaryDirectory() as t:
        d = os.path.join(t, 'a.def'); l = os.path.join(t, 'a.lef'); c = os.path.join(t, 'config.mk')
        open(d, 'w').write(DEF); open(l, 'w').write(LEF); open(c, 'w').write('export X = 1\n')
        args = ['edge-obs', '--def', d, '--lef', l, '--add', os.path.join(t, 'a.tcl'), '--del', os.path.join(t, 'd.tcl'), '--config-mk', c, '--kit-add', '/work/a.tcl', '--kit-del', '/work/d.tcl']
        assert M.main(args) == 0 and M.main(args) == 0
        s = open(c).read()
        assert s.count('PRE_DETAIL_ROUTE_TCL') == 1 and '/work/d.tcl' in s
        assert 'dbObstruction_create' in open(os.path.join(t, 'a.tcl')).read()
