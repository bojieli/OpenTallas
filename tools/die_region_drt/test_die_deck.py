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


UPPER = ''.join(f'm8.width({w}.nm, projection).edges.with_length({b}).output("M8.W.{k}", "x")\n'
                for k, w, b in ((2, 60, '0..400.nm'), (3, 80, '400.nm..1200.nm'), (4, 120, '1200.nm..1800.nm'))) + \
    'm9.space(1000.nm, projection).polygons.interacting(m9.edges.with_length(1000.nm..100.mm)).output("M9.S.8", "x")\n'


def test_upper_metal_corrections_and_platform_form(tmp_path):
    deck = DECK.replace('###   PAD', '###   M9\n' + UPPER + '###   PAD')
    out = _cut(tmp_path, deck).stdout
    assert 'with_length(400.nm..1200.nm).output("M8.W.2"' in out and 'with_length(1800.nm..100.mm).output("M8.W.4"' in out
    assert 'interacting(m9.sized(-499.nm).sized(499.nm)).output("M9.S.8"' in out
    raw = subprocess.run(['awk', '-v', 'upper=0', '-f', str(tmp_path / 'a.awk'), str(tmp_path / 'deck')],
                         capture_output=True, text=True).stdout
    assert UPPER in raw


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
