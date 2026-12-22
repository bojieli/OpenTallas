import os
import re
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
         'V9': 'v9.space(57.nm).output("V9.S.1-2", "x")\n'
               'v9.interacting(m9.enclosing(v9, 20.nm, projection).edges).output("V9.M9.EN.1", "V9.M9.EN.1 : by M9")\n'}
ORDER = ('WELL', 'FIN', 'GATE', 'ACTIVE', 'GCUT', 'NSELECT/PSELECT', 'SDT', 'LISD', 'LIG', 'V0', 'M1', 'M2', 'M3', 'V1',
         'V2', 'V3', 'M4', 'M5', 'V4', 'V5', 'M6', 'M7', 'V6', 'V7', 'M8', 'M9', 'V8', 'V9')
CONSTRUCTION = '#  construction layers :\ngatenogcut = gate - gcut\n(ligsram , lignosram) = lig.andnot(sramdrc)\n\n'
HEAD = ('<?xml version="1.0" encoding="utf-8"?>\n<klayout-macro>\n <text>\r\n'
        'if $report_file\n  report("ASAP7 DRC runset", $report_file)\nelse\n'
        '  report("ASAP7 DRC runset", File.join(File.dirname(RBA::CellView::active.filename), "6_drc_count.rpt"))\nend\n'
        'OFFGRID = false\ntiles(1000.um)\ndeep\nthreads(8)\n'
        'nwell = input(1, 0)\nlig = input(16, 0)\nlisd = input(17, 0)\nm1 = input(19, 0)\nm4 = input(40, 0)\n'
        'def classify_by_width(layer, *dimensions)\n  dimensions\nend\n########################\n')
TAIL = ('#   ONGRID\n#####################\nif OFFGRID\ninfo("GRID section")\n'
        'm4.ongrid(24.nm, 0).output("M4.AUX.1", "x")\ngrid = 1.nm\nend\n</text>\n</klayout-macro>\n')


def metal(n):
    lo = n.lower()
    rules = f'{lo}.width(18.nm).output("{n}.W.1", "{n}.W.1 : width")\n'
    if n.startswith('V'):
        rules += f'(({lo} - m1) + ({lo} - m2)).output("{n}.AUX.1" "{n}.AUX.1 : inside")\n'
        rules += f'{lo}.interacting(m4.enclosing({lo}, 11.nm, projection).edges).output("{n}.M4.EN.1", "x")\n'
    else:
        rules += (f'{lo}long = {lo}.space(20.nm, projection).polygons\n'
                  f'{lo}.space(20.nm).not_interacting({lo}long).output("{n}.S.6", "x")\n')
    if n == 'V0':                                      # V0 reads header layers lig / lisd, as on the platform deck
        rules += '(v0 - lig.sized(1.nm) - lisd).output("V0.AUX.1-2" "V0.AUX.1-2 : with LISD or LIG")\n'
    if n == 'M1':                                      # the platform's blank-label rule (asap7.lydrc M1.S.2)
        rules += 'm1.space(25.nm).output("  ", "M1.S.2 : platform blank label")\n'
    return rules


def deck(order=ORDER, body=None, construction=CONSTRUCTION, head=HEAD, tail=TAIL):
    body = body or {}
    s = head + 'info("DRC section")\n\n' + construction
    for n in order:
        s += ('### ' if n == 'ACTIVE' else '###   ') + n + '\n' + body.get(n, FRONT.get(n) or metal(n)) + '\n'
    return s + tail


def reference(src):
    """independent expectation: the source minus exactly the dropped regions, report titles renamed (no banner)"""
    lines = src.replace('\r\n', '\n').split('\n')
    d = lines.index('info("DRC section")')
    out, keep, tail = lines[:d + 1], False, False
    for l in lines[d + 1:]:
        if not tail and re.match(r'^#{4,}\s*$', l):
            tail = keep = True
        elif not tail and re.match(r'^###\s+\S', l):
            keep = l.split()[1] in B.KEEP
        if keep:
            out.append(l)
    return [l.replace('report("ASAP7 DRC runset"', 'report("ASAP7 BEOL SCREEN - not a sign-off deck"') for l in out]


def rule_names(text):
    """every M1-M9 / V0-V8 rule name a string starts with: labels and descriptions (the blank-label M1.S.2 too)"""
    return set(re.findall(r'"((?:M[1-9]|V[0-8])\.[^" ]*)', text))


def check_contract(src, src_name='the platform asap7.lydrc'):
    out, kept, dropped = B.cut(src, src=src_name)
    ol = out.split('\n')
    t = ol.index(' <text>')
    g = ol.index(B.REPORT_GUARD)
    banner = '\n'.join(ol[t + 1:g])
    assert ol[:t + 1] + ol[g + 1:] == reference(src)          # verbatim, minus exactly the dropped regions
    assert 'SCREEN-ONLY DECK - NOT A SIGN-OFF DECK' in banner and 'V9 / PAD is NOT screened' in banner
    assert src_name in banner and 'owner ruling' in banner
    assert rule_names(out) == rule_names(src) and len(rule_names(src)) > 0
    assert out.count('report("ASAP7 BEOL SCREEN - not a sign-off deck"') == src.count('report("ASAP7 DRC runset"') == 2
    assert 'ASAP7 DRC runset' not in out
    return out, kept, dropped


def test_contract_on_the_fixture():
    out, kept, dropped = check_contract(deck(), 'fixture/asap7.lydrc')
    assert kept == [n for n in ORDER if n in B.KEEP] and sorted(kept) == sorted(B.KEEP)
    assert set(dropped) == set(B.DROP) | {'<construction>'}
    assert 'WELL.GATE.EX.2' not in out and 'gatenogcut' not in out and 'V9.' not in out and 'SRAM.LIG' not in out
    assert 'M1.S.2 : platform blank label' in out


PLATFORM_DECK = Path(os.environ.get('OT_ASAP7_DECK', '/OpenROAD-flow-scripts/flow/platforms/asap7/drc/asap7.lydrc'))


@pytest.mark.skipif(not PLATFORM_DECK.exists(), reason='needs the ASAP7 platform deck (OT_ASAP7_DECK)')
def test_contract_on_the_platform_deck():
    out, kept, dropped = check_contract(PLATFORM_DECK.read_bytes().decode())
    assert sorted(kept) == sorted(B.KEEP) and 'WELL.GATE.EX.2' not in out


# ---- fail closed: markers -------------------------------------------------------------------------------------------
@pytest.mark.parametrize('name', ['M6', 'V3', 'WELL'])
def test_missing_marker_fails_closed(name):
    with pytest.raises(B.CutError, match='missing'):
        B.cut(deck(order=[n for n in ORDER if n != name]))


def test_repeated_marker_fails_closed():
    with pytest.raises(B.CutError, match=r"repeated \['M3'\]"):
        B.cut(deck(order=ORDER + ('M3',)))


def test_moved_marker_fails_closed():
    # the M6 marker moved below one of its rules: that rule now sits under V5 with the wrong section
    with pytest.raises(B.CutError, match=r"section V5: .*'M6.W.9'.*marker moved"):
        B.cut(deck(body={'V5': metal('V5') + 'm6.width(32.nm).output("M6.W.9", "x")\n'}))
    with pytest.raises(B.CutError, match='marker moved'):
        B.cut(deck().replace('###   M6\n', ''))


def test_kept_section_label_must_be_its_name_and_a_dot():
    with pytest.raises(B.CutError, match=r"section M1: .*'M1X.W.1'"):
        B.cut(deck(body={'M1': metal('M1') + 'm1.width(1.nm).output("M1X.W.1", "x")\n'}))


def test_kept_section_without_its_own_rule_fails_closed():
    with pytest.raises(B.CutError, match='section M2: own rules 0'):
        B.cut(deck(body={'M2': '# no rule left here\n'}))


def test_unknown_section_fails_closed():
    with pytest.raises(B.CutError, match='unknown'):
        B.cut(deck(order=ORDER + ('M10',)))


def test_missing_or_repeated_drc_mark_fails_closed():
    with pytest.raises(B.CutError, match='found 0 times'):
        B.cut(deck().replace('info("DRC section")', 'info("DRC")'))
    with pytest.raises(B.CutError, match='found 2 times'):
        B.cut(deck(construction=CONSTRUCTION + 'info("DRC section")\n'))


def test_deck_not_ending_with_the_macro_close_fails_closed():
    with pytest.raises(B.CutError, match='does not end'):
        B.cut(deck(tail=TAIL.replace('</klayout-macro>\n', '')))


def test_missing_offgrid_tail_fails_closed():
    with pytest.raises(B.CutError, match='OFFGRID tail'):
        B.cut(deck(tail=TAIL.replace('info("GRID section")\n', '')))
    with pytest.raises(B.CutError, match='OFFGRID tail'):
        B.cut(deck(tail=TAIL.replace('#####################\n', '')))


def test_missing_report_anchor_or_text_line_fails_closed():
    with pytest.raises(B.CutError, match='report anchor'):
        B.cut(deck(head=HEAD.replace('ASAP7 DRC runset', 'ASAP7 runset')))
    with pytest.raises(B.CutError, match='report anchor'):
        B.cut(deck(head=HEAD.replace('if $report_file', 'if $rep')))
    with pytest.raises(B.CutError, match='<text>'):
        B.cut(deck(head=HEAD.replace(' <text>', ' <txt>')))


# ---- fail closed: no metal rule lost with a dropped region ----------------------------------------------------------
@pytest.mark.parametrize('rule', [
    'lig.width(1.nm).output("M1.X.9", "x")\n',                        # plain label
    'lig.space(25.nm).output("  ", "M1.S.2 : blank label")\n',         # the platform's blank-label form
    'lig.width(1.nm).output("SRAM.M2.S.1", "x")\n',                    # metal rule behind a prefix
    'lig.width(1.nm)\n  .output("M3.S.9", "x")\n',                     # continuation-line .output(
    'm1.width(18.nm).output(100, 0)\n',                                # layer-number output, no label at all
    'lig.and(v8).output("LIG.X.1", "x")\n',                            # a kept layer used by a dropped rule
])
def test_metal_rule_in_a_dropped_section_fails_closed(rule):
    with pytest.raises(B.CutError, match='dropped section LIG carries metal/via rules'):
        B.cut(deck(body={'LIG': FRONT['LIG'] + rule}))


def test_metal_rule_in_the_construction_block_fails_closed():
    with pytest.raises(B.CutError, match='dropped section <construction> carries'):
        B.cut(deck(construction=CONSTRUCTION + 'm1.width(1.nm).output("M1.X.9", "x")\n'))


def test_v9_may_read_m9_only():
    B.cut(deck())                                                      # fixture V9 reads m9, labelled V9.M9.EN.1
    with pytest.raises(B.CutError, match='dropped section V9 carries'):
        B.cut(deck(body={'V9': FRONT['V9'] + 'v9.and(m8).output("V9.X.1", "x")\n'}))


# ---- fail closed: kept text using a dropped name --------------------------------------------------------------------
@pytest.mark.parametrize('where,define,use', [
    ('M2', 'gatenogcut', 'm2.and(gatenogcut).output("M2.X.1", "x")\n'),
    ('M2', 'FE_GRID = 3\n', 'm2.ongrid(FE_GRID).output("M2.X.1", "x")\n'),
    ('M2', 'def fe_helper(l)\n  l\nend\n', 'fe_helper(m2).output("M2.X.1", "x")\n'),
    ('tail', 'FE_GRID = 3\n', 'm4.ongrid(FE_GRID)\n'),
    ('M2', 'lignosram', 'm2.and(lignosram).output("M2.X.1", "x")\n'),       # second name of '(a , b) = ...'
])
def test_kept_text_using_a_dropped_name_fails_closed(where, define, use):
    body = {'WELL': FRONT['WELL'] + (define if define not in ('gatenogcut', 'lignosram') else '')}
    tail = TAIL
    if where == 'tail':
        tail = TAIL.replace('grid = 1.nm\n', 'grid = 1.nm\n' + use)
    else:
        body[where] = metal(where) + use
    name = define if define in ('gatenogcut', 'lignosram') else re.search(r'(FE_GRID|fe_helper)', define).group(1)
    with pytest.raises(B.CutError, match=f'assigned in dropped text: .*{name}'):
        B.cut(deck(body=body, tail=tail))


@pytest.mark.parametrize('where,stmt,name', [
    ('LIG', 'lig = lig - sramdrc\n', 'lig'),          # changes what the kept V0 rules read
    ('LISD', 'lisd = lisd.sized(1.nm)\n', 'lisd'),
    ('WELL', 'OFFGRID = true\n', 'OFFGRID'),          # switches the kept OFFGRID tail on
])
def test_dropped_reassignment_of_a_header_name_fails_closed(where, stmt, name):
    with pytest.raises(B.CutError, match=f"assigned in dropped text: .*'{name}'"):
        B.cut(deck(body={where: FRONT[where] + stmt}))


def test_v9_label_exception_covers_v9_labels_only():
    with pytest.raises(B.CutError, match='dropped section V9 carries'):
        B.cut(deck(body={'V9': FRONT['V9'] + 'v9.width(1.nm).output("M9.S.9", "x")\n'}))


def test_dropped_name_shared_with_a_kept_assignment_still_fails_closed():
    # M2 reads `shared` before M3 assigns its own: the value M2 sees comes from the dropped WELL section
    with pytest.raises(B.CutError, match="assigned in dropped text: .*'shared'"):
        B.cut(deck(body={'WELL': FRONT['WELL'] + 'shared = gate\n',
                         'M2': metal('M2') + 'm2.and(shared).output("M2.X.1", "x")\n',
                         'M3': metal('M3') + 'shared = m3\n'}))


def test_prose_and_comments_do_not_trip_the_checks():
    # dropped text: a comment naming a metal rule / layer, a description mentioning m1 in prose
    # kept text: a comment and a description naming a dropped construction layer
    out, _, _ = B.cut(deck(body={
        'LIG': FRONT['LIG'] + '# rule M1.S.2 and m1 are checked elsewhere\n'
                              'lig.width(1.nm).output("LIG.X.1", "LIG.X.1 : lig over an m1 track")\n',
        'M2': metal('M2') + '# unlike gatenogcut\nm2.width(1.nm).output("M2.X.1", "M2.X.1 : not gatenogcut")\n'}))
    assert 'M2.X.1 : not gatenogcut' in out and 'LIG.X.1' not in out


def test_everything_after_the_tail_marker_stays_in_the_tail():
    out, _, _ = B.cut(deck(tail=TAIL.replace('grid = 1.nm\n', 'grid = 1.nm\n###   M4 grid comment\n')))
    assert '###   M4 grid comment' in out


# ---- CLI -----------------------------------------------------------------------------------------------------------
def test_cli(tmp_path, capsys):
    (tmp_path / 'ok.lydrc').write_text(deck())
    assert B.main(['--src', str(tmp_path / 'ok.lydrc'), '--out', str(tmp_path / 'asap7_beol_screen.lydrc')]) == 0
    o = capsys.readouterr().out
    assert o.startswith('SCREEN-ONLY deck (not sign-off)') and 'kept   : V0 M1' in o and 'dropped: <construction> WELL' in o
    assert 'V9 / PAD not screened' in o
    s = (tmp_path / 'asap7_beol_screen.lydrc').read_text()
    assert s == B.cut(deck(), src=str(tmp_path / 'ok.lydrc'))[0] and B.REPORT_GUARD in s
    (tmp_path / 'a&b.lydrc').write_text(deck())                       # the banner sits in XML: the path is escaped
    assert B.main(['--src', str(tmp_path / 'a&b.lydrc'), '--out', str(tmp_path / 'BEOL_SCREEN.lydrc')]) == 0
    assert 'a&amp;b.lydrc' in (tmp_path / 'BEOL_SCREEN.lydrc').read_text()
    capsys.readouterr()
    (tmp_path / 'bad.lydrc').write_text(deck(order=[n for n in ORDER if n != 'M3']))
    assert B.main(['--src', str(tmp_path / 'bad.lydrc'), '--out', str(tmp_path / 'b_screen.lydrc')]) == 2
    assert 'FAIL CLOSED' in capsys.readouterr().err and not (tmp_path / 'b_screen.lydrc').exists()
    assert B.main(['--src', str(tmp_path / 'ok.lydrc'), '--out', str(tmp_path / 'asap7_beol.lydrc')]) == 2
    assert 'must say "screen"' in capsys.readouterr().err and not (tmp_path / 'asap7_beol.lydrc').exists()
