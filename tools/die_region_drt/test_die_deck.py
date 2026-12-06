import subprocess
import os
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_deck as D  # noqa: E402

DECK = '''<text>
report("x")\r
v3 = input(35, 0)
info("DRC section")
###   M3
m3.width(18.nm).output("M3.W.1")
###   M8
m8.width(40.nm).output("M8.W.1")
###   PAD
pad.width(1.nm).output("PAD.W.1")
</text>
</klayout-macro>
'''


def test_deck_cut_keeps_the_die_layers(tmp_path):
    (tmp_path / 'a.awk').write_text(D.AWK)
    (tmp_path / 'deck').write_text(DECK)
    out = subprocess.run(['awk', '-f', str(tmp_path / 'a.awk'), str(tmp_path / 'deck')], capture_output=True,
                         text=True).stdout
    assert 'M8.W.1' in out and 'input(35, 0)' in out and 'M3.W.1' not in out and 'PAD.W.1' not in out
    assert out.rstrip().endswith('</klayout-macro>')


def test_marker_count(tmp_path):
    p = tmp_path / 'r.lyrdb'
    p.write_text("<items><item><category>'M8.L.1'</category> <cell>die_metal</cell></item>"
                 "<item><category>M8.L.1</category><cell>die_metal</cell></item>"
                 "<item><category>'V5.M6.AUX.2'</category><cell>die_metal</cell></item></items>")
    assert D.markers(p) == {'M8.L.1': 2, 'V5.M6.AUX.2': 1}


PLATFORM_DECK = Path(os.environ.get('OT_ASAP7_DECK', '/OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc'))
RULE = ('v5.not_interacting(m6.enclosing(v5, 1.dbu, projection, two_opposite_sides_allowed)'
        '.edges.with_angle(90)).output("V5.M6.AUX.2", "x")\n')


def _cut(tmp_path, deck):
    (tmp_path / 'a.awk').write_text(D.AWK)
    (tmp_path / 'deck').write_text(deck)
    return subprocess.run(['awk', '-f', str(tmp_path / 'a.awk'), str(tmp_path / 'deck')], capture_output=True, text=True)


def test_horizontal_upper_metal_via_width_rules_use_angle_0(tmp_path):
    deck = DECK.replace('###   PAD', '###   V5\n' + RULE + RULE.replace('V5.M6', 'V6.M7') + '###   PAD')
    r = _cut(tmp_path, deck)
    lines = {l.split('output("')[1].split('"')[0]: l for l in r.stdout.splitlines() if 'AUX.2' in l}
    assert r.returncode == 0 and 'with_angle(0)' in lines['V5.M6.AUX.2'] and 'with_angle(90)' in lines['V6.M7.AUX.2']


def test_moved_anchor_fails_loudly(tmp_path):
    r = _cut(tmp_path, DECK.replace('###   PAD', '###   V5\n' + RULE.replace('with_angle(90)', 'with_angle(45)') + '###   PAD'))
    assert r.returncode == 7 and 'anchor moved' in r.stderr


@pytest.mark.skipif(not (shutil.which('klayout') and PLATFORM_DECK.exists()), reason='needs klayout + ASAP7 platform deck')
def test_platform_deck_matched_via_clean_mismatch_flagged(tmp_path):
    r = _cut(tmp_path, PLATFORM_DECK.read_text())
    assert r.returncode == 0, r.stderr
    (tmp_path / 'd.lydrc').write_text(r.stdout)
    # matched: 32 via on a 32 M6 wire; platform VIA78 cut (32) on a minimum 40 M8 wire; mismatched: 32 via inside a 48 M6 wire
    (tmp_path / 'm.py').write_text(
        "import pya\nly = pya.Layout(); ly.dbu = 0.001; t = ly.create_cell('t')\n"
        "def B(l, *b): t.shapes(ly.layer(l, 0)).insert(pya.Box(*b))\n"
        "B(60, 0, 0, 2000, 32); B(55, 1000, 0, 1032, 32); B(50, 996, -500, 1036, 500)\n"
        "B(80, 9000, 0, 11000, 40); B(75, 10000, 4, 10032, 36); B(70, 10000, -500, 10032, 500)\n"
        "B(60, 20000, 0, 22000, 48); B(55, 21000, 8, 21032, 40); B(50, 20996, -500, 21036, 500)\n"
        "ly.write(out)\n")
    subprocess.run(['klayout', '-b', '-r', str(tmp_path / 'm.py'), '-rd', f'out={tmp_path}/t.gds'], check=True)
    subprocess.run(['klayout', '-b', '-r', str(tmp_path / 'd.lydrc'), '-rd', f'in_gds={tmp_path}/t.gds',
                    '-rd', f'report_file={tmp_path}/r.lyrdb'], check=True, capture_output=True)
    got = D.markers(tmp_path / 'r.lyrdb')
    assert got.get('V5.M6.AUX.2') == 1 and got.get('V7.M8.AUX.2') == 1 and 'M8.W.1' not in got, got
    assert D.split_markers(got)[1] == {'V7.M8.AUX.2': 1}


def test_unsatisfiable_rules_reported_apart():
    assert D.split_markers({'V7.M8.AUX.2': 3, 'M8.S.8': 2}) == ({'M8.S.8': 2}, {'V7.M8.AUX.2': 3})


SP = ((4, 60, '60.nm..80.nm'), (5, 80, '80.nm..120.nm'), (6, 120, '120.nm..500.nm'), (7, 500, '500.nm..1000.nm'),
      (8, 1000, '1000.nm..100.mm'))
UPPER = ''.join(f'm8.width({w}.nm, projection).edges.with_length({b}).output("M8.W.{k}", "x")\n'
                for k, w, b in ((2, 60, '0..400.nm'), (3, 80, '400.nm..1200.nm'), (4, 120, '1200.nm..1800.nm'))) + \
    'm9.space(1000.nm, projection).polygons.interacting(m9.edges.with_length(1000.nm..100.mm)).output("M9.S.8", "x")\n'


def _mode(tmp_path, deck, mode):
    (tmp_path / 'a.awk').write_text(D.AWK)
    (tmp_path / 'deck').write_text(deck)
    return subprocess.run(['awk', '-v', f'mode={mode}', '-f', str(tmp_path / 'a.awk'), str(tmp_path / 'deck')],
                          capture_output=True, text=True)


def test_four_deck_forms(tmp_path):
    deck = DECK.replace('###   PAD', '###   V5\n' + RULE + '###   M9\n' + UPPER + '###   PAD')
    out = {m: _mode(tmp_path, deck, m).stdout for m in D.MODES}
    assert UPPER in out['platform'] and RULE in out['platform'] and 'ot_wide' not in out['platform']
    for m in ('wband', 'full', 'edge'):
        assert 'with_length(400.nm..1200.nm).output("M8.W.2"' in out[m] and 'with_angle(0)' in out[m]
        assert 'with_length(1800.nm..100.mm).output("M8.W.4"' in out[m]
    assert 'interacting(m9.edges.with_length(1000.nm..100.mm)).output("M9.S.8"' in out['wband']
    assert D.OT_WIDE in out['full'] and 'interacting(ot_wide.call(m9, 1000)).output("M9.S.8"' in out['full']
    assert 'm9.edges.with_length(1000.nm..100.mm).separation(m9.edges, 1000.nm, projection).polygons.merged.output("M9.S.8"' in out['edge']
    assert _cut(tmp_path, deck).stdout == out['full']
    assert _mode(tmp_path, deck, 'nonsense').returncode == 7


def test_headline_never_rests_on_the_undecided_reading():
    c = {'platform': {'M8.W.2': 5, 'M8.S.8': 3, 'V7.M8.AUX.2': 9}, 'wband': {'M8.S.8': 3, 'V7.M8.AUX.2': 9},
         'full': {}, 'edge': {'M8.S.8': 1}}
    r = D.report(c)
    assert r['total'] == 3 and r['headline'] == 'wband' and r['clean_only_under_undecided_reading']
    assert r['side_by_side'] == {'platform': 8, 'wband': 3, 'full': 0, 'edge': 1}
    assert r['counts']['platform']['upper_s4_s8'] == 3 and r['unsatisfiable'] == {'V7.M8.AUX.2': 9}


real = pytest.mark.skipif(not (shutil.which('klayout') and PLATFORM_DECK.exists()), reason='needs klayout + ASAP7 platform deck')


def _klayout(tmp_path, cases, modes):
    """cases = {name: [boxes on M8]}; every case is drawn on M8 and (transposed) on M9 in its own 20 um slot.
    -> {mode: {name: {'M8': {rule: n}, 'M9': {...}}}} for the M8 / M9 markers"""
    import re
    import xml.etree.ElementTree as ET
    body = ["import pya", "ly = pya.Layout(); ly.dbu = 0.001; t = ly.create_cell('t')"]
    for i, boxes in enumerate(cases.values()):
        for a, b, c, d in boxes:
            body.append(f"t.shapes(ly.layer(80, 0)).insert(pya.Box({a + i * 20000}, {b}, {c + i * 20000}, {d}))")
            body.append(f"t.shapes(ly.layer(90, 0)).insert(pya.Box({b + i * 20000}, {a}, {d + i * 20000}, {c}))")
    (tmp_path / 'm.py').write_text('\n'.join(body + ['ly.write(out)']) + '\n')
    subprocess.run(['klayout', '-b', '-r', str(tmp_path / 'm.py'), '-rd', f'out={tmp_path}/t.gds'], check=True)
    res = {}
    for mode in modes:
        r = _mode(tmp_path, PLATFORM_DECK.read_text(), mode)
        assert r.returncode == 0, r.stderr
        (tmp_path / f'{mode}.lydrc').write_text(r.stdout)
        subprocess.run(['klayout', '-b', '-r', str(tmp_path / f'{mode}.lydrc'), '-rd', f'in_gds={tmp_path}/t.gds',
                        '-rd', f'report_file={tmp_path}/{mode}.lyrdb'], check=True, capture_output=True)
        got = {n: {'M8': {}, 'M9': {}} for n in cases}
        for item in ET.parse(tmp_path / f'{mode}.lyrdb').findall('.//items/item'):
            cat = item.findtext('category').strip("'")
            if cat.startswith(('M8.', 'M9.')):
                x = float(re.search(r'\(\s*([-\d.]+),', item.findtext('values/value'))[1])
                d = got[list(cases)[int(x // 20)]][cat[:2]]
                d[cat[3:]] = d.get(cat[3:], 0) + 1
        res[mode] = got
    return res


def _pair(length, width, gap, side=True):
    x, y = (0, width + gap) if side else (length + gap, 0)
    return [(0, 0, length, width), (x, y, x + length, y + width)]


@real
@pytest.mark.parametrize('rule,t', [(k, t) for k, t, _ in SP])
def test_spacing_width_threshold_below_at_above(tmp_path, rule, t):
    cases = {'below': _pair(3000, t - 1, t - 1), 'at': _pair(3000, t, t - 1), 'above': _pair(3000, t + 1, t - 1),
             'at_gap_met': _pair(3000, t, t), 'above_gap_met': _pair(3000, t + 1, t)}
    got = _klayout(tmp_path, cases, ['full'])['full']
    for layer in ('M8', 'M9'):
        s = {n: {k: v for k, v in g[layer].items() if k.startswith('S.')} for n, g in got.items()}
        assert s['below'] == {} and s['at_gap_met'] == {} and s['above_gap_met'] == {}, s
        assert s['at'] == {f'S.{rule}': 1} and s['above'] == {f'S.{rule}': 1}, s


@real
def test_width_length_bands_below_at_above(tmp_path):
    cases = {f'{cut + d}x{w}': [(0, 0, cut + d, w)] for cut, w in ((400, 40), (1200, 60), (1800, 80)) for d in (-1, 0, 1)}
    got = _klayout(tmp_path, cases, ['wband'])['wband']
    for layer in ('M8', 'M9'):
        w = {n: sorted(k for k in g[layer] if k.startswith('W.')) for n, g in got.items()}
        assert w == {'399x40': [], '400x40': ['W.2'], '401x40': ['W.2'], '1199x60': [], '1200x60': ['W.3'],
                     '1201x60': ['W.3'], '1799x80': [], '1800x80': ['W.4'], '1801x80': ['W.4']}, w


@real
def test_tip_to_tip_next_to_long_sides(tmp_path):
    """600 x 60 wires 100 apart.  Facing edges 600 long (side by side): the literal edge reading needs S.7 = 500, the
    width reading (60 wide) only 60.  Tip to tip the facing edges are 60 long: legal under both readings; the platform
    form flags S.7 because the marker touches the long side edge."""
    got = _klayout(tmp_path, {'side': _pair(600, 60, 100), 'tip': _pair(600, 60, 100, side=False),
                              'tip_close': _pair(600, 60, 59, side=False)}, D.MODES)
    for layer in ('M8', 'M9'):
        s = {m: {n: {k: v for k, v in g[layer].items() if k.startswith('S.')} for n, g in r.items()} for m, r in got.items()}
        for m in ('platform', 'wband'):
            assert s[m]['side'] == {'S.7': 1} and s[m]['tip'] == {'S.7': 1}, s
        assert s['edge']['side'] == {'S.7': 1} and s['edge']['tip'] == {}, s
        assert s['full']['side'] == {} and s['full']['tip'] == {}, s
        assert 'S.4' in s['edge']['tip_close'] and 'S.7' not in s['edge']['tip_close'], s
        assert 'S.4' in s['full']['tip_close'], s


@pytest.mark.skipif(not (shutil.which('klayout') and PLATFORM_DECK.exists()), reason='needs klayout + ASAP7 platform deck')
def test_platform_deck_upper_metal_synthetic(tmp_path):
    """long 120 nm wires 120 apart are clean; a long 80 nm wire is M8.W.4; a 1 um strap needs 1 um"""
    r = _cut(tmp_path, PLATFORM_DECK.read_text())
    assert r.returncode == 0, r.stderr
    (tmp_path / 'd.lydrc').write_text(r.stdout)
    for name, boxes, want in (('clean', [(0, 0, 5000, 120), (0, 240, 5000, 360)], set()),
                              ('narrow', [(0, 0, 5000, 80)], {'M8.W.4'}),
                              ('close', [(0, 0, 5000, 120), (0, 220, 5000, 340)], {'M8.S.6'}),
                              ('strap', [(0, 0, 5000, 1200), (0, 1800, 5000, 1920)], {'M8.S.8'})):
        (tmp_path / 'm.py').write_text("import pya\nly = pya.Layout(); ly.dbu = 0.001; t = ly.create_cell('t')\n" +
                                       ''.join(f"t.shapes(ly.layer(80, 0)).insert(pya.Box(*{b}))\n" for b in boxes) +
                                       "ly.write(out)\n")
        subprocess.run(['klayout', '-b', '-r', str(tmp_path / 'm.py'), '-rd', f'out={tmp_path}/{name}.gds'], check=True)
        subprocess.run(['klayout', '-b', '-r', str(tmp_path / 'd.lydrc'), '-rd', f'in_gds={tmp_path}/{name}.gds',
                        '-rd', f'report_file={tmp_path}/{name}.lyrdb'], check=True, capture_output=True)
        assert set(D.markers(tmp_path / f'{name}.lyrdb')) == want, name
