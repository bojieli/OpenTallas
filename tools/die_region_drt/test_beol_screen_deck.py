import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beol_screen_deck as B  # noqa: E402

FRONT = {'WELL': 'nwell.width(108.nm).output("WELL.W.1", "x")\n'
                 'nwell.not(sramdrc).enclosing(gatenogcut, 7.nm, projection).with_angle(0).output("WELL.GATE.EX.2", "x")\n',
         'FIN': 'fin.width(6.nm).output("FIN.W.1", "x")\n',
         'GATE': 'gate.width(20.nm).output("GATE.W.1", "x")\n',
         'ACTIVE': 'active.width(54.nm).output("ACTIVE.W.1", "x")\n',
         'GCUT': 'gcut.width(16.nm).output("GCUT.W.1", "x")\n',
         'NSELECT/PSELECT': 'nselect.width(54.nm).output("NSELECT.W.1", "x")\n',
         'SDT': 'sdt.width(25.nm).output("SDT.W.1", "x")\n',
         'LISD': 'lisd.width(24.nm).output("LISD.W.1", "x")\n',
         'LIG': '(ligsram + gatenogcut).width(15.nm).output("SRAM.LIG.GATE.OV.2", "x")\n',
         'V9': 'v9.space(57.nm).output("V9.S.1-2", "x")\n'}
ORDER = ('WELL', 'FIN', 'GATE', 'ACTIVE', 'GCUT', 'NSELECT/PSELECT', 'SDT', 'LISD', 'LIG', 'V0', 'M1', 'M2', 'M3', 'V1',
         'V2', 'V3', 'M4', 'M5', 'V4', 'V5', 'M6', 'M7', 'V6', 'V7', 'M8', 'M9', 'V8', 'V9')


def metal(n):
    lo = n.lower()
    rules = f'{lo}.width(18.nm).output("{n}.W.1", "x")\n'
    if n.startswith('V'):
        rules += f'(({lo} - m1) + ({lo} - m2)).output("{n}.AUX.1" "{n}.AUX.1 : inside")\n'
        rules += f'{lo}.interacting(m4.enclosing({lo}, 11.nm, projection).edges).output("{n}.M4.EN.1", "x")\n'
    else:
        rules += f'{lo}long = {lo}.space(20.nm, projection).polygons\n{lo}.space(20.nm).not_interacting({lo}long).output("{n}.S.6", "x")\n'
    if n == 'M1':
        rules += 'm1.space(25.nm).output("  ", "M1.S.2 : platform blank label")\n'
    return rules


def deck(order=ORDER, body=None):
    body = body or {}
    s = ('<?xml version="1.0" encoding="utf-8"?>\n<klayout-macro>\n <text>\r\n'
         'if $report_file\n  report("ASAP7 DRC runset", $report_file)\nend\ntiles(1000.um)\ndeep\nthreads(8)\n'
         'nwell = input(1, 0)\nm1 = input(19, 0)\nm4 = input(40, 0)\n########################\n'
         'info("DRC section")\n\n#  construction layers :\ngatenogcut = gate - gcut\n'
         '(ligsram , lignosram) = lig.andnot(sramdrc)\n\n')
    for n in order:
        s += ('### ' if n == 'ACTIVE' else '###   ') + n + '\n' + body.get(n, FRONT.get(n) or metal(n)) + '\n'
    return s + ('#   ONGRID\n#####################\nif OFFGRID\ninfo("GRID section")\n'
                'm4.ongrid(24.nm, 0).output("M4.AUX.1", "x")\nend\n</text>\n</klayout-macro>\n')


def test_cut_keeps_every_metal_and_via_section_and_drops_the_front_end():
    out, kept, dropped = B.cut(deck())
    assert kept == [n for n in ORDER if n in B.KEEP] and sorted(kept) == sorted(B.KEEP)
    assert set(dropped) == set(B.DROP) | {'<construction>'}
    for n in B.KEEP:                                   # every metal / via rule survives, AUX and enclosure included
        assert f'"{n}.W.1"' in out
        if n.startswith('V'):
            assert f'"{n}.AUX.1"' in out and f'"{n}.M4.EN.1"' in out
    for n, rule in FRONT.items():                      # every front-end rule and construction layer is gone
        assert rule.strip() not in out
    assert 'WELL.GATE.EX.2' not in out and 'gatenogcut' not in out and 'V9.S.1-2' not in out
    assert 'tiles(1000.um)' in out and '\ndeep\n' in out and 'threads(8)' in out and 'input(40, 0)' in out
    assert 'info("GRID section")' in out and out.rstrip().endswith('</text>\n</klayout-macro>')
    assert 'SCREEN-ONLY DECK - NOT A SIGN-OFF DECK' in out.split('<text>')[1].split('\n', 3)[2]
    assert 'ASAP7 DRC runset' not in out and 'ASAP7 BEOL SCREEN - not a sign-off deck' in out


@pytest.mark.parametrize('name', ['M6', 'V3', 'WELL'])
def test_missing_marker_fails_closed(name):
    with pytest.raises(B.CutError, match='missing'):
        B.cut(deck(order=[n for n in ORDER if n != name]))


def test_moved_marker_fails_closed():
    # the M6 marker moved below one of its rules: that rule now sits under V5 and would be lost with a wrong label
    with pytest.raises(B.CutError, match=r"section V5: .*'M6.W.9'.*marker moved"):
        B.cut(deck(body={'V5': metal('V5') + 'm6.width(32.nm).output("M6.W.9", "x")\n'}))
    with pytest.raises(B.CutError, match='marker moved'):       # the M6 marker gone altogether
        B.cut(deck().replace('###   M6\n', ''))


def test_unknown_section_fails_closed():
    with pytest.raises(B.CutError, match='unknown'):
        B.cut(deck(order=ORDER + ('M10',)))


def test_metal_rule_in_a_dropped_section_fails_closed():
    with pytest.raises(B.CutError, match='carries metal/via rules'):
        B.cut(deck(body={'LIG': FRONT['LIG'] + 'm1.width(1.nm).output("M1.X.9", "x")\n'}))


def test_kept_section_using_a_dropped_construction_layer_fails_closed():
    with pytest.raises(B.CutError, match='gatenogcut'):
        B.cut(deck(body={'M2': metal('M2') + 'm2.and(gatenogcut).output("M2.X.1", "x")\n'}))


def test_missing_drc_mark_fails_closed():
    with pytest.raises(B.CutError, match='DRC section'):
        B.cut(deck().replace('info("DRC section")', 'info("DRC")'))


def test_cli_exit_codes(tmp_path, capsys):
    (tmp_path / 'ok.lydrc').write_text(deck())
    assert B.main(['--src', str(tmp_path / 'ok.lydrc'), '--out', str(tmp_path / 's.lydrc')]) == 0
    o = capsys.readouterr().out
    assert 'kept   : V0 M1' in o and 'dropped: <construction> WELL' in o
    (tmp_path / 'bad.lydrc').write_text(deck(order=[n for n in ORDER if n != 'M3']))
    assert B.main(['--src', str(tmp_path / 'bad.lydrc'), '--out', str(tmp_path / 'b.lydrc')]) == 2
    assert 'FAIL CLOSED' in capsys.readouterr().err and not (tmp_path / 'b.lydrc').exists()


PLATFORM_DECK = Path(os.environ.get('OT_ASAP7_DECK', '/OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc'))


@pytest.mark.skipif(not PLATFORM_DECK.exists(), reason='needs the ASAP7 platform deck (OT_ASAP7_DECK)')
def test_platform_deck_cuts():
    out, kept, dropped = B.cut(PLATFORM_DECK.read_bytes().decode())
    assert sorted(kept) == sorted(B.KEEP) and 'WELL.GATE.EX.2' not in out and 'M9.S.8' in out
