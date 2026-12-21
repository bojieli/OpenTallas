import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest

import merged_seam_pairs as P


def marker(box, cat='M4.S.5', window=3):
    return dict(category=cat, bbox_dbu=[4 * x for x in box], window=window,
                zone='HARDCORE', count=1, master='cfg')


def pair(length=1):
    return [marker((100, y, 100 + length, y)) for y in (24, 48)]


def patch(p, name='data', slot=1, sig='SIGNAL'):
    hits = []
    p.idx.add(name, 'M4', (80, 0, 101, 24), 'rect_patch', matched=hits)
    p.patch(name, slot, 'M4', (91, 12), (-11, -12, 10, 12), sig, hits)


def test_pair_both_sides_one_patch():
    p = P.Plan(pair() + [marker((100, y, 101, y)) for y in (-24, 0)], set())
    patch(p)
    tcl, r = p.emit()
    assert r['trims'] == 1 and r['trim_edges'] == 4 and not r['nets']
    assert '[list {data} 1 {-11 -12 10 12} {-11 -12 9 12}]' in tcl


@pytest.mark.parametrize('protected,kind', [({'clock'}, 'SIGNAL'), (set(), 'CLOCK')])
def test_clock_pair_never_trimmed(protected, kind):
    p = P.Plan(pair(), protected)
    patch(p, 'clock', sig=kind)
    tcl, r = p.emit()
    assert r['protected_rips'] == ['clock']
    assert r['trims'] == 0 and r['markers'] == 2 and r['obstructions'] == 1
    assert 'set ::seam_nets {{clock}}' in tcl


def test_tcl_detects_extra_sta_clock():
    if not shutil.which('tclsh'):
        pytest.skip('tclsh unavailable')
    p = P.Plan(pair(), set())
    patch(p)
    tcl, _ = p.emit()
    script = 'set clk_names {data 1}\nif {[catch {\n' + tcl + '\n} why]} {puts $why}\n'
    result = subprocess.run(['tclsh'], input=script, text=True, capture_output=True, check=True)
    assert 'unexpected frozen clock in seam trim' in result.stdout


def test_reject_partial_or_wrong_window_even_when_one_edge_has_owner():
    with pytest.raises(ValueError, match='missing mate'):
        P.Plan(pair()[:1], set())
    rows = pair()
    rows[-1]['window'] += 1
    with pytest.raises(ValueError, match='missing mate'):
        P.Plan(rows, set())
    with pytest.raises(ValueError, match='no parent'):
        P.Plan(pair(), set()).emit()


def test_vertical_enclosure_and_cut():
    p = P.Plan([marker((x, 300, x, 307), 'M5.S.5') for x in (10, 34)] +
               [marker((40, 40, 64, 64), 'V4.S.1-2-3')], set())
    p.idx.add('via56', 'M5', (34, 270, 58, 307), 'via')
    with pytest.raises(ValueError, match='no parent'):
        p.emit()
    p.idx.add('via45', 'V4', (64, 40, 88, 64), 'via')
    tcl, r = p.emit()
    assert r['markers'] == 3 and r['nets'] == 2 and not r['trims']
    assert 'findLayer M5] 34 300 58 307' in tcl
    assert 'findLayer V4] 64 40 88 64' in tcl


def test_extra_via_disqualifies_short_tip():
    p = P.Plan(pair(), set())
    patch(p)
    p.idx.add('data', 'M4', (80, 0, 101, 24), 'via')
    _, r = p.emit()
    assert r['markers'] == 2 and not r['trims']


def test_binds_parent_and_exact_witness_multiset():
    short = marker((90, 1, 101, 3), 'SHORT.M4')
    raw = '\n'.join(map(json.dumps, pair() + [short])).encode()
    w = dict(schema='opentallas.merged_net_witness.v1', parent_def_sha256='d' * 64,
             markers_sha256=hashlib.sha256(raw).hexdigest(), witnessed=[short],
             core_odb_sha256={'cfg': 'a' * 64})
    r = dict(schema='opentallas.merged_drc_record.v1', odb_sha256='b' * 64,
             mgd=dict(parent_def_sha256='d' * 64, new_hardcore=2, new_parent=0,
                      new_unchecked=0, hard_cores=['cfg'], core_db_sha256={'cfg': 'a' * 64},
                      gating_categories={'M4.S.5': 2}))
    assert P.checked(raw, w, r, 'b' * 64) == pair()
    r['static'] = {'cfg': {'core_odb_sha256': 'a' * 64}}
    r['mgd']['core_db_sha256']['cfg'] = None
    assert P.checked(raw, w, r, 'b' * 64) == pair()
    for bad in ('x' * 64, '0', '', None, '1' * 64):
        with pytest.raises(ValueError, match='core'):
            P.checked(raw, dict(w, core_odb_sha256={'cfg': bad}), r, 'b' * 64)
    r['mgd']['core_db_sha256']['cfg'] = '0' * 64
    with pytest.raises(ValueError, match='core'):
        P.checked(raw, w, r, 'b' * 64)
    r['mgd']['core_db_sha256']['cfg'] = None
    del r['static']
    with pytest.raises(ValueError, match='core'):
        P.checked(raw, w, r, 'b' * 64)
    r['mgd']['core_db_sha256']['cfg'] = 'a' * 64
    for change in ([short, short], [dict(short, master='other')], []):
        with pytest.raises(ValueError):
            P.checked(raw, dict(w, witnessed=change), r, 'b' * 64)
    with pytest.raises(ValueError, match='markers'):
        P.checked(raw + b'\n', w, r, 'b' * 64)
    with pytest.raises(ValueError, match='parent'):
        P.checked(raw, w, r, 'wrong')
    with pytest.raises(ValueError, match='core'):
        P.checked(raw, dict(w, core_odb_sha256={'cfg': 'other'}), r, 'b' * 64)


def test_opposite_signal_owners_are_rerouted():
    p = P.Plan(pair(), set())
    patch(p)
    hits = []
    p.idx.add('data2', 'M4', (100, 48, 125, 72), 'rect_patch', matched=hits)
    p.patch('data2', 0, 'M4', (111, 60), (-11, -12, 14, 12), 'SIGNAL', hits)
    _, r = p.emit()
    assert r['trims'] == 0 and r['nets'] == 2


def test_real_odb_patch(tmp_path):
    cmd = os.getenv("OT_SEAM_OPENROAD") or shutil.which('openroad')
    if not cmd:
        pytest.skip("set OT_SEAM_OPENROAD to openroad or a wrapper mounting cwd")
    for name in ('merged_seam_pairs.py', 'merged_seam_obs.py', 'merged_seam_trim.py'):
        shutil.copyfile(Path(__file__).with_name(name), tmp_path / name)
    (tmp_path / "test.lef").write_text("""VERSION 5.8 ;
UNITS
 DATABASE MICRONS 1000 ;
END UNITS
MANUFACTURINGGRID 0.001 ;
LAYER M4
 TYPE ROUTING ;
 DIRECTION HORIZONTAL ;
 PITCH 0.048 ;
 WIDTH 0.024 ;
 SPACING 0.024 ;
END M4
END LIBRARY
""")
    (tmp_path / "test.def").write_text("""VERSION 5.8 ;
DIVIDERCHAR "/" ;
BUSBITCHARS "[]" ;
DESIGN test ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 1000 1000 ) ;
NETS 1 ;
 - data + USE SIGNAL + ROUTED M4 ( 12 60 ) ( 75 60 )
   NEW M4 ( 75 60 ) RECT ( -4 -12 26 12 ) ;
END NETS
END DESIGN
""")
    (tmp_path / "test.py").write_text("""import hashlib
import json
import os
from pathlib import Path
import sys
import odb
sys.path.insert(0, '.')
if not hasattr(odb, 'dbWirePathItr'):
    print('UNSUPPORTED_MISSING_DBWIREPATHITR')
else:
    from openroad import Tech, Design
    tech = Tech()
    tech.readLef('test.lef')
    design = Design(tech)
    design.readDef('test.def')
    design.writeDb('test.odb')
    rows = [dict(window=0, master='child', zone='HARDCORE', count=1, category='M4.S.5',
                 bbox_dbu=[400, y, 404, y]) for y in (288, 384)]
    raw = chr(10).join(map(json.dumps, rows)).encode()
    w = dict(schema='opentallas.merged_net_witness.v1', parent_def_sha256='d' * 64,
             markers_sha256=hashlib.sha256(raw).hexdigest(), witnessed=[], core_odb_sha256={'child': 'a' * 64})
    r = dict(schema='opentallas.merged_drc_record.v1', exact='unknown',
             odb_sha256=hashlib.sha256(Path('test.odb').read_bytes()).hexdigest(),
             mgd=dict(parent_def_sha256='d' * 64, new_hardcore=2, new_parent=0, new_unchecked=0,
                      hard_cores=['child'], core_db_sha256={'child': 'a' * 64}, gating_categories={'M4.S.5': 2}))
    Path('witness').write_text(json.dumps(w))
    Path('record').write_text(json.dumps(r))
    Path('clocks').write_text('ck')
    Path('markers').write_bytes(raw)
    os.environ.update(ODB='test.odb', RECORD='record', WITNESS='witness', CLOCK_NETS='clocks',
                      MARKERS='markers', OUT='candidate')
    exec(Path('merged_seam_pairs.py').read_text())
    report = json.loads(Path('candidate/obs.json').read_text())
    print(Path('candidate/obs.tcl').read_text())
    assert report['trims'] == 1 and report['trim_edges'] == 2 and report['nets'] == 0
    print('TEST_OK')
""")

    result = subprocess.run([cmd, '-no_init', '-threads', '1', '-python', 'test.py'],
                            cwd=tmp_path, text=True, capture_output=True, timeout=30)
    if ('OT_SEAM_OPENROAD' not in os.environ and result.returncode == 0
            and 'UNSUPPORTED_MISSING_DBWIREPATHITR' in result.stdout):
        pytest.skip("installed OpenROAD lacks odb.dbWirePathItr, set OT_SEAM_OPENROAD to the project build")
    assert result.returncode == 0 and 'TEST_OK' in result.stdout, result.stdout + result.stderr
    assert '0 {-4 -12 26 12} {-4 -12 25 12}' in result.stdout


def test_inventory_only_clock_errors_before_obstructions():
    if not shutil.which('tclsh'):
        pytest.skip('tclsh unavailable')
    p = P.Plan(pair(), {'clk'})
    p.idx.add('clk', 'M4', (80, 0, 101, 24), 'via')
    tcl, r = p.emit()
    assert r['protected_rips'] == ['clk']
    script = 'set clk_names {}\nif {[catch {\n' + tcl + '\n} why]} {puts $why}\n'
    result = subprocess.run(['tclsh'], input=script, text=True, capture_output=True, check=True)
    assert 'missing protected clock' in result.stdout
