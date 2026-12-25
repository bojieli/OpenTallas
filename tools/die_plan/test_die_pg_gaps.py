"""die.pg.domains[].gaps_um: schema field, validation, the three PDN generators and the die_m8_stripes model.

SYN is a small die (100 x 60 um) with one VDDPHY domain; its M8/M9 rows are the HEAD PHY rows (1.92 wide, pitch 8.64, offset 4.32), the
domain's lower edge is a multiple of the pitch so the model's region-relative phase and the die lattice coincide here.
REAL_PDNGEN is the dump of the domain's M8 VDDPHY stripes (dbu) from a real `pdngen` run (openroad/orfs:asap7lock, OpenROAD 26Q3-1510,
asap7 tech + sc LEF, 100 x 60 um die, `source <pdn_tcl output>; pdngen`, then the wrapper's cut) taken when this test was written.
The no-gap goldens are sha256 of the three generators' output on SYN produced by the code BEFORE this change (origin/main f3c4ad8008).
"""
import copy
import hashlib
import re
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_trial as D  # noqa: E402
import gen_phys as G  # noqa: E402
import pg_regions as R  # noqa: E402
import schema as S  # noqa: E402


def row(layer):
    return dict(layer=layer, width_um=1.92, pitch_um=8.64, offset_um=4.32, nets=['VDDPHY', 'VSS'])


def syn(gaps=None, rect=(20, 8.64, 80, 51.84)):
    d = dict(name='phy_t', nets=['VDDPHY', 'VSS'], io=['x'], rect_um=list(rect), grid=[row('M8'), row('M9')],
             bumps=dict(rect_um=list(rect), pitch_um=45))
    if gaps is not None:
        d['gaps_um'] = gaps
    return dict(outline_um=[100, 60], pg=dict(
        partition_pg_max='M7', domains=[d],
        grid=[dict(layer='M8', width_um=.48, pitch_um=4.32, offset_um=2.16),
              dict(layer='M9', width_um=.48, pitch_um=8.64, offset_um=4.32)]))


def minimal_plan(gaps):
    die = syn(gaps)
    die.update(name='d', period_ps=833, reach_um=400)
    return dict(schema='opentallas.die_plan.v1', die=die, partition_types={'t': dict(module='m', outline_um=[10, 10])},
                partitions=[dict(name='p', type='t', origin_um=[0, 0])], ports=[], lanes=[])


def plan_of(die):
    return types.SimpleNamespace(die=die, W=die['outline_um'][0], H=die['outline_um'][1], layers={'M8': {'dir': 'H'}, 'M9': {'dir': 'V'}})


def sha(t):
    return hashlib.sha256(t.encode()).hexdigest()


GAP = [dict(layer='M8', rect_um=[40, 21, 42, 22.2])]     # the VDDPHY stripe at y 20.64..22.56, x 40..42; M9 VDDPHY at x 21.6, 30.24, 38.88 | 47.52 ...

GOLDEN = ('18592c11006157740cde8e0351c46e8a4d5b69d4c5da68ba1a5550ba6c542410',      # pg_regions.pdn_tcl == gen_phys.die_pdn_tcl(P, loads)
          '4f5b2506c6f782822d27c06da3ddb0c073f709f23d01c54473aace8f157e2fe3')      # die_trial.psm_pdn_tcl

REAL_PDNGEN = {   # real pdngen + the wrapper's cut, M8 VDDPHY stripes (x0, y0, x1, y1) dbu
    (42000, 20640, 74400, 22560), (29280, 20640, 40000, 22560), (29280, 46560, 74400, 48480),
    (29280, 37920, 74400, 39840), (29280, 29280, 74400, 31200), (29280, 12000, 74400, 13920)}


def test_plan_without_gaps_pdn_output_is_byte_identical_to_before():
    die = syn()
    P = plan_of(die)
    assert sha(R.pdn_tcl(die)) == GOLDEN[0]
    assert sha(G.die_pdn_tcl(P, [])) == GOLDEN[0]
    assert sha(D.psm_pdn_tcl(P)) == GOLDEN[1]
    assert 'ot_pg_gaps' not in R.pdn_tcl(die) and R.gaps_tcl(die) == ''
    die['pg']['domains'][0]['gaps_um'] = []                  # an empty list is no gap either (the schema wants minItems 1, the consumers do not care)
    assert sha(R.pdn_tcl(die)) == GOLDEN[0]


def test_gap_cuts_model_script_and_real_pdngen_agree():
    die = syn(GAP)
    assert R.gap_errors(die) == []
    P = plan_of(die)
    # model: the die_m8_stripes domain stripe at y 20.64..22.56 (width 1.92; the pdngen model ends it at the last M9 crossing, x 29.28..74.4) is cut at 40..42, every other domain stripe whole
    st = [(round(a, 3), round(b, 3), x0, x1) for a, b, x0, x1 in D.die_m8_stripes(P) if b - a > 1.9]
    assert (20.64, 22.56, 29.28, 40) in st and (20.64, 22.56, 42, 74.4) in st and (20.64, 22.56, 29.28, 74.4) not in st
    base = [(round(a, 3), round(b, 3), x0, x1) for a, b, x0, x1 in D.die_m8_stripes(plan_of(syn())) if b - a > 1.9]
    assert sorted(set(base) - set(st)) == [(20.64, 22.56, 29.28, 74.4)] and sorted(set(st) - set(base)) == [(20.64, 22.56, 29.28, 40), (20.64, 22.56, 42, 74.4)]
    # model_rects (pdngen model of the script) == the real pdngen dump
    got = {tuple(int(v) for v in r[2:]) for r in R.model_rects(die) if r[1] == 'M8' and r[0] == 'VDDPHY'}
    assert got == REAL_PDNGEN
    # all three generators carry the same gap (dbu), and the cut edges equal the model's
    for text in (R.pdn_tcl(die), G.die_pdn_tcl(plan_of(die), []), D.psm_pdn_tcl(P)):
        m = re.search(r'set ot_pg_gaps \{\n  \{M8 \{VDDPHY VSS\} (\d+) (\d+) (\d+) (\d+)\}\n\}', text)
        assert m and [int(v) / 1000 for v in m.groups()] == [40, 21, 42, 22.2]
        assert 'rename pdngen ot_pdngen_pre_gaps' in text
        assert ('proc pdngen {args} {\n  uplevel 1 [list ot_pdngen_pre_gaps {*}$args]\n  ot_pg_gaps_cut\n}') in text
        assert text.index('define_pdn_grid') < text.index('set ot_pg_gaps')
    assert {(a, b) for _y0, _y1, a, b in [s for s in st if s[0] == 20.64]} == {(29.28, 40), (42, 74.4)}


def test_m9_gap_cuts_along_y_and_needs_m8_crossings():
    # M9 VDDPHY stripe at x 30.24 (29.28..31.2): cut y 28..30; M8 VDDPHY at y 21.6 (below) and 30.24 (above, 29.28..31.2 touches the gap end only)
    die = syn([dict(layer='M9', rect_um=[30, 25, 31, 27])])
    assert R.gap_errors(die) == []
    got = {tuple(int(v) for v in r[2:]) for r in R.model_rects(die) if r[1] == 'M9' and r[0] == 'VDDPHY' and r[2] < 31200 and r[4] > 29280}
    assert any(r[3] == 25000 for r in got) and any(r[1] == 27000 for r in got) and not any(r[1] < 26000 < r[3] for r in got)   # (x0, y0, x1, y1)
    assert re.search(r'\{M9 \{VDDPHY VSS\} 30000 25000 31000 27000\}', R.pdn_tcl(die))


@pytest.mark.parametrize('rect,side', [([44, 21, 50, 22.2], 'right'),     # gap runs to x 50 = the end of a 20..50 domain: nothing on its right
                                       ([20, 21, 24, 22.2], 'left')])     # gap starts at the domain edge: nothing on its left
def test_gap_without_same_net_crossing_on_a_side_is_an_error(rect, side):
    die = syn([dict(layer='M8', rect_um=rect)], rect=(20, 8.64, 50, 51.84))
    errs = R.gap_errors(die)
    assert errs and all(side in e for e in errs[:1])
    e = errs[0]
    assert 'phy_t' in e and str(rect) in e and 'VDDPHY' in e and 'M9 crossing' in e and f'on its {side} side' in e


@pytest.mark.parametrize('rect,gap,side', [((24.6, 8.64, 60, 51.84), [28, 21, 33, 22.2], 'left'),     # left of the gap only VSS M9 (25.92), VDDPHY M9 30.24 is cut away
                                           ((20, 8.64, 36.5, 51.84), [28, 21, 33, 22.2], 'right')])   # right of it only VSS M9 (34.56)
def test_other_net_crossing_does_not_count(rect, gap, side):
    errs = R.gap_errors(syn([dict(layer='M8', rect_um=gap)], rect=rect))
    assert len(errs) == 1 and f'on its {side} side' in errs[0] and 'VDDPHY' in errs[0]


def test_gap_of_other_layer_leaves_the_m8_model_alone():
    assert D.die_m8_stripes(plan_of(syn([dict(layer='M9', rect_um=[30, 25, 31, 27])]))) == D.die_m8_stripes(plan_of(syn()))


def test_gap_geometry_errors():
    for gaps, text in (([dict(layer='M7', rect_um=[40, 21, 42, 22.2])], 'must be one of'),
                       ([dict(layer='M8', rect_um=[42, 21, 40, 22.2])], 'x0 < x1'),
                       ([dict(layer='M8', rect_um=[10, 21, 42, 22.2])], 'not inside the domain rect')):
        errs = R.gap_errors(syn(gaps))
        assert len(errs) == 1 and text in errs[0] and 'phy_t' in errs[0]
    die = syn(GAP)
    die['pg']['domains'][0]['grid'] = [row('M9')]
    assert 'no M8 row' in R.gap_errors(die)[0]


def test_schema_field_and_validate_hook():
    dom = syn(GAP)['pg']['domains'][0]
    sub = S.SCHEMA['properties']['die']['properties']['pg']['properties']['domains']['items']
    ok = []
    S._check(dom, sub, '$', ok)
    assert ok == []
    d3 = copy.deepcopy(dom)
    d3['gaps_um'] = []
    errs = []
    S._check(d3, sub, '$', errs)
    assert errs                                                    # an empty list is a plan error (minItems 1): omit the field instead
    for bad in (dict(layer='M7', rect_um=[1, 2, 3, 4]), dict(layer='M8'), dict(layer='M8', rect_um=[1, 2, 3, 4], x=1)):
        d2 = copy.deepcopy(dom)
        d2['gaps_um'] = [bad]
        errs = []
        S._check(d2, sub, '$', errs)
        assert errs, bad
    # end to end through schema.validate on a minimal plan: a good gap passes, a gap with no M9 crossing on its left is an ERROR
    assert S.validate(minimal_plan(GAP)) == []
    errs = S.validate(minimal_plan([dict(layer='M8', rect_um=[20, 21, 24, 22.2])]))
    assert len(errs) == 1 and 'gaps_um[0]' in errs[0] and 'phy_t' in errs[0] and 'left side' in errs[0]


def test_legacy_die_pdn_without_loads_refuses_gaps():
    with pytest.raises(ValueError, match='gaps_um needs the regional PDN'):
        G.die_pdn_tcl(plan_of(syn(GAP)))


# the WN3 domain of the HEAD plan (plan_f64): pin x 10383.48, gap x +-0.32; same-net M9 crossings VDDPHY 2.52 left / 6.12 right
WN3 = dict(rect=(8856.0, 16375.92, 11741.76, 17452.8))


def test_head_wn3_gap_validates_and_a_gap_over_the_crossings_does_not():
    ok = syn([dict(layer='M8', rect_um=[10383.16, 16445.28, 10383.8, 16447.2])], rect=WN3['rect'])
    ok['outline_um'] = [17712.0, 17997.12]
    assert R.gap_errors(ok) == []
    wide = copy.deepcopy(ok)
    wide['pg']['domains'][0]['gaps_um'] = [dict(layer='M8', rect_um=[8856.0, 16445.28, 10383.8, 16447.2])]   # eats every VDDPHY M9 on the left
    errs = R.gap_errors(wide)
    assert len(errs) == 1 and 'on its left side' in errs[0] and 'phy_t' in errs[0] and 'VDDPHY' in errs[0]
