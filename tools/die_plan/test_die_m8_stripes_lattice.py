"""die_m8_stripes with die.pg.domains: the stripes of the REAL PDN (die lattice, die grid carved out of the domain regions).

Before this change the domain stripes were placed from the DOMAIN's lower edge (ry0 + offset) and the 0.48 um die-grid stripes ran on through
the domain rect, so tap_pin_pg_clear judged the HEAD PHY taps (plan_f64 phy_lk_WN0..3/EN0/EN1) against metal that does not exist (6 taps read
'inside a VDDPHY stripe' while the real stripes are 0.64 um (VSS) and 1.68 um (VDDPHY) away).  The numbers of the HEAD tests are the real ones:
the stripes below were also dumped from a real pdngen run (OpenROAD 26Q3-1510, the pdn_tcl of plan_f64, die 17712 x 17997.12, 517 M8 stripes in
the WN window == pg_regions.model_rects exactly).
"""
import hashlib
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_trial as D  # noqa: E402
import pg_regions as R  # noqa: E402


def row(layer):
    return dict(layer=layer, width_um=1.92, pitch_um=8.64, offset_um=4.32, nets=['VDDPHY', 'VSS'])


def dom(name, rect):
    return dict(name=name, nets=['VDDPHY', 'VSS'], io=['x'], rect_um=list(rect), grid=[row('M8'), row('M9')], bumps=dict(rect_um=list(rect), pitch_um=45))


def plan(domains, size=(100, 60), pitch8=4.32):
    die = dict(outline_um=list(size), pg=dict(partition_pg_max='M7', grid=[
        dict(layer='M8', width_um=.48, pitch_um=pitch8, offset_um=pitch8 / 2), dict(layer='M9', width_um=.48, pitch_um=8.64, offset_um=4.32)]))
    if domains:
        die['pg']['domains'] = domains
    return types.SimpleNamespace(die=die, W=size[0], H=size[1], layers={'M8': {'dir': 'H'}, 'M9': {'dir': 'V'}})


def free(stripes, x, y):
    """the stub (0.32 x 0.08) at (x, y) keeps the 0.16 um clearance from every stripe: tap_pin_pg_clear leaves y unchanged"""
    return D.tap_pin_pg_clear(stripes, x, y) == (x, y)


SYN = dom('phy_t', (20, 10, 80, 50))     # lower edge 10 is NOT a multiple of the 4.32 lattice step: the old phase (10 + 4.32 + n*4.32) differs from the true one


def test_domain_stripes_sit_on_the_die_lattice_not_on_the_domain_edge():
    st = D.die_m8_stripes(plan([SYN]))
    wide = sorted((round(a, 3), round(b, 3)) for a, b, x0, x1 in st if b - a > 1.9)
    lattice = [(round(4.32 * (n + 1) - .96, 3), round(4.32 * (n + 1) + .96, 3)) for n in range(2, 11)]      # centres 12.96 .. 47.52 fit inside y 10..50
    assert wide == [w for w in lattice if 10 <= w[0] and w[1] <= 50]
    # old phase: centres 14.32 + 4.32 n, i.e. a stripe at 13.36..15.28 that the real PDN does not have: a stub on track y 14.28 is free now,
    # one on the true centre 17.28 (VSS 16.32..18.24) is refused
    assert free(st, 50.0, 14.28)
    assert not free(st, 50.0, 17.28)


def test_die_grid_is_carved_out_of_the_domain_region():
    st = D.die_m8_stripes(plan([SYN]))
    thin = [s for s in st if s[1] - s[0] < 1 and 10 < (s[0] + s[1]) / 2 < 50]
    assert thin, 'the die grid still exists beside the domain'
    assert all(x1 <= 20 or x0 >= 80 for _a, _b, x0, x1 in thin), 'a 0.48 um die-grid stripe runs through the domain rect'


def test_model_is_the_pdngen_model_for_domain_plans():
    P = plan([SYN])
    want = sorted((y0 / 1000, y1 / 1000, x0 / 1000, x1 / 1000) for _n, L, x0, y0, x1, y1 in R.model_rects(dict(P.die, outline_um=[P.W, P.H])) if L == 'M8')
    got = D.die_m8_stripes(P)
    assert len(want) > 5 and len(got) == len(want)
    assert sorted(tuple(round(v, 6) for v in t) for t in got) == sorted(tuple(round(v, 6) for v in t) for t in want)


def test_unchanged_die_grid_stripes_keep_their_float_values():
    # pg_stripes accumulates pos += pitch; tap_pin_pg_clear decides exact clearances with a 1e-9 tolerance: a stripe the die grid had keeps its floats
    P = plan([SYN], size=(100, 60 + 8.64 * 3000))                     # tall die: drift of the accumulated centres above 1e-9 um
    old = {t for t in ((b, d, a, c) for L, a, b, c, d in D.pg_stripes(P) if L == 'M8')}
    new = set(D.die_m8_stripes(P))
    drift = [t for t in old if any(abs(v - round(v, 6)) > 1e-12 for v in t)]
    assert drift, 'the fixture must contain drifting floats'
    assert [t for t in drift if t in new and t[2] == 0], 'drifting die-grid stripes must come back with their old float values'


def test_head_wn3_and_wn0_taps_read_free_and_a_true_stripe_still_blocks():
    # the real HEAD die: grid rows + the two PHY domains of plan_f64 (WN3, WN0); other domains only change the region merge, not the lattice
    P = plan([dom('phy_lk_WN3', (8856.0, 16375.92, 11741.76, 17452.8)), dom('phy_lk_WN0', (5970.24, 16816.56, 8856.0, 17893.44))],
             size=(17712.0, 17997.12), pitch8=432.0)      # a coarse die grid keeps the test fast; the domain lattice does not depend on it
    st = D.die_m8_stripes(P)
    at = lambda x, ylo, yhi: sorted((round(a, 2), round(b, 2)) for a, b, x0, x1 in st if x0 < x < x1 and ylo < a < yhi)
    assert [w for w in at(10383.48, 16444, 16452) if w[1] - w[0] > 1.9] == [(16445.28, 16447.2), (16449.6, 16451.52)]
    assert [w for w in at(7328.52, 16884, 16893) if w[1] - w[0] > 1.9] == [(16885.92, 16887.84), (16890.24, 16892.16)]
    assert not [w for w in at(10383.48, 16444, 16452) if w[1] - w[0] < 1]       # no 0.48 die-grid stripe inside the domain
    for x, y in ((10383.48, 16448.92), (7328.52, 16889.56)):
        assert free(st, D.snap_track(x), y), (x, y)                               # was refused with the domain-edge phase
    assert not free(st, D.snap_track(10383.48), 16446.24)                         # centre of the true VDDPHY stripe blocks
    assert not free(st, D.snap_track(7328.52), 16891.2)                           # centre of the true VSS stripe blocks


# no-domain plans keep the die grid exactly as before: sha of repr() of the origin/main die_m8_stripes result on this die
GOLDEN_NODOM = 'd9820ceb7086c591b734b4731affc57e76ca38d37403ea2920b1319a89be7aba'


def test_plan_without_domains_is_unchanged():
    P = plan([], size=(100, 60))
    got = D.die_m8_stripes(P)
    assert got == sorted((b, d, a, c) for L, a, b, c, d in D.pg_stripes(P) if L == 'M8') and len(got) == 27
    assert hashlib.sha256(repr(got).encode()).hexdigest() == GOLDEN_NODOM
