"""A ring library derived again after its export is accepted only with its whole proof; anything missing or different is refused"""
import json
import os
import re
import shutil
import subprocess
import sys
from types import SimpleNamespace

import pytest

import hard_landing as H
import landing_lib as L
import landing_lib_record as R
from test_hard_landing_profile import evidence, receipt

OLD = '''library (ring) {
  time_unit : "1ps";
  lu_table_template(t) {
    variable_1 : input_net_transition;
  }
  cell ("ring") {
    pin("clk") {
      direction : input;
      capacitance : 3.2100;
    }
    pin("q") {
      direction : output;
      timing() {
        related_pin : "clk";
        timing_type : rising_edge;
        cell_rise(t) {
          index_1("1.0, 2.0");
          values("10.5, 11.5");
        }
        cell_fall(scalar) {
          values("9.75");
        }
      }
      timing() {
        related_pin : "clk";
        timing_type : min_pulse_width;
        rise_constraint(two) {
          values("1.0, 2.0", \\
                 "3.0, 4.0");
        }
      }
    }
  }
}
'''


def test_other_numbers_and_the_corner_name_are_the_same_model():
    new = OLD.replace('library (ring)', 'library (ring_tt)').replace('10.5, 11.5', '12.25, 13.0').replace('"3.0, 4.0"', '"-3.5, 1e-3"')
    assert new != OLD and L.difference(OLD, new, 'ring') is None and L.difference(OLD, OLD, 'ring') is None


@pytest.mark.parametrize('old,new', [
    ('pin("q")', 'pin("p")'),                                  # a pin
    ('direction : output', 'direction : input'),
    ('capacitance : 3.2100', 'capacitance : 3.2200'),          # a number outside the tables
    ('rising_edge', 'falling_edge'),
    ('index_1("1.0, 2.0")', 'index_1("1.0, 3.0")'),            # a table axis
    ('"10.5, 11.5"', '"10.5"'),                                # table size
    ('"10.5, 11.5"', '"10.5, nan"'),
    ('"10.5, 11.5"', '"10.5, x"'),
    ('1ps', '1ns'),
    ('library (ring)', 'library (other)'),
    ('  cell ("ring")', '  cell ("ring2")'),
    ('                 "3.0, 4.0");', '                 );'),
])
def test_everything_else_is_a_difference(old, new):
    assert OLD.count(old) >= 1
    assert L.difference(OLD, OLD.replace(old, new, 1), 'ring')


def test_a_missing_or_added_arc_is_a_difference():
    arc = re.search(r'      timing\(\) \{\n        related_pin : "clk";\n        timing_type : min_pulse_width;.*?\n      \}\n', OLD, re.S)[0]
    less = OLD.replace(arc, '')
    assert less != OLD and L.difference(OLD, less, 'ring') and L.difference(less, OLD, 'ring')


# --- the whole proof, through hard_landing.prove ---------------------------------------------------------------------------------------
LIB = OLD.replace('library (ring)', 'library (top)').replace('cell ("ring")', 'cell ("top")')
NEW = LIB.replace('library (top)', 'library (top_tt)').replace('10.5, 11.5', '12.25, 13.0')
DB, OTHER = 'a1' * 32, 'b2' * 32


def put(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(x if isinstance(x, str) else json.dumps(x))
    return H.digest(p)


def accept(where, d, lib):
    put(where, dict(rings=dict(top=dict(library_sha256=H.digest(lib), derivation_sha256=H.digest(d / 'landing_lib/derivation.json'),
                                        tie_sha256=H.digest(d / 'landing_lib/tie.json')))))


def ring(tmp_path, monkeypatch, new=NEW, db=DB, tied=DB, first=None):
    """kit with a signed ring whose macro library is a newer one, plus all records for it"""
    monkeypatch.setenv('OT_SIGNOFF_PROFILE', 'minimal')
    d = evidence(tmp_path, dict(receipt(), inputs=dict(odb='/build/6_final.odb', **({'odb_sha256': first} if first else {}))))
    (d / 'top_tt.lib').write_text(LIB)
    p = json.loads((d / 'provenance.json').read_text())
    p['export']['files_sha256']['top_tt.lib'] = H.digest(d / 'top_tt.lib')
    put(d / 'provenance.json', p)
    m = json.loads((d / 'manifest.json').read_text())
    m['sha256'] = {n: H.digest(d / n) for n in m['sha256']}
    put(d / 'manifest.json', m)
    lib = d.parents[1] / 'top_tt.lib'
    lib.write_text(new)
    put(d.parents[1] / 'top_ff.lib', 'FF')
    s = dict(receipt(), name='top', generated='2026-12-25T10:39:20+00:00', inputs=dict(odb_sha256=db), sdc_file=dict(sha256='c3' * 32))
    so = put(d / 'landing_lib/signoff.json', s)
    one, old, ff = H.digest(lib), H.digest(d / 'signoff.json'), H.digest(d.parents[1] / 'top_ff.lib')
    put(d / 'landing_lib/clock_contract.json', dict(view_lib_sha256=one, signoff_source=f'top/signoff.json sha256 {so}'))
    put(d / 'landing_lib/derivation.json', dict(schema='landing_lib_derivation/1', ring='top', verdict='EQUAL', library_sha256=one, model_sha256=one, ff_library_sha256=ff,
                                                ff_model_sha256=ff, database_sha256=db, constraints_sha256='c3' * 32, signoff_sha256=so))
    put(d / 'landing_lib/tie.json', dict(schema='landing_lib_tie/1', ring='top', verdict='TIED', database_sha256=tied, evidence_signoff_sha256=old,
                                         archive_signoff_sha256=old, archive_signoff_mtime=1763287740, archive_database_mtime=1763287740))
    monkeypatch.setattr(L, 'ACCEPTED', tmp_path / 'accepted.json')
    accept(L.ACCEPTED, d, lib)
    return d, lib


@pytest.mark.parametrize('first,link', [(None, 'archive record only'), (DB, 'evidence sign-off and archive record')])
def test_newer_library_with_its_whole_proof_is_accepted_and_names_the_link(tmp_path, monkeypatch, capsys, first, link):
    d, lib = ring(tmp_path, monkeypatch, first=first)
    assert H.digest(lib) != H.digest(d / 'top_tt.lib') and H.prove(d)[1]['verdict'] == 'PASS'
    assert f'database {DB} linked by: {link}' in capsys.readouterr().err


def test_a_kit_without_a_newer_ring_gets_no_new_file(tmp_path, monkeypatch):
    d, _ = ring(tmp_path / 'made', monkeypatch, new=LIB)
    v = tmp_path / 'view'
    shutil.copytree(d, v / 'landing_evidence', ignore=shutil.ignore_patterns('landing_lib'))
    for f in ('top.lef', 'top_tt.lib'):
        shutil.copyfile(d / f, v / f)
    row = dict(inst='cl_a', module='top', physical_inst='u_bound.u_cland_a', physical_master='top', param_wrap=dict(base=H.PLAIN_BASE, params=dict(DEPTH=4, W=1)),
               lef=str(v / 'top.lef'), lib=str(v / 'top_tt.lib'))
    kit = tmp_path / 'kit'
    (kit / 'macros').mkdir(parents=True)
    H.emit(dict(hard_cores=[row]), dict(schema='land_slots/3', buses=dict(a=dict(D=4, form='hold_mux'))), kit, tmp_path)
    assert [p.name for p in kit.iterdir()] == ['macros'] and not (kit / 'macros/landing/top/landing_lib').exists()


def test_unchanged_library_needs_no_record(tmp_path, monkeypatch):
    d, lib = ring(tmp_path, monkeypatch, new=LIB)
    shutil.rmtree(d / 'landing_lib')
    assert H.prove(d)[1]['verdict'] == 'PASS'


@pytest.mark.parametrize('first', [None, DB], ids=['evidence names no database', 'evidence names it'])
@pytest.mark.parametrize('name', L.FILES)
def test_a_missing_file_is_refused(tmp_path, monkeypatch, name, first):
    d, _ = ring(tmp_path, monkeypatch, first=first)
    (d / 'landing_lib' / name).unlink()
    with pytest.raises(ValueError, match='lacks ' + name):
        H.prove(d)


def change(d, name, key, value):
    p = d / 'landing_lib' / name
    x = json.loads(p.read_text())
    y = x
    *path, last = key.split('.')
    for k in path:
        y = y[k]
    assert last in y and y[last] != value
    if value is None:
        del y[last]
    else:
        y[last] = value
    put(p, x)


# every planted fault is put into the accepted list as well: the comparison itself has to find it, not the list
@pytest.mark.parametrize('name,key,value,says', [
    ('clock_contract.json', 'view_lib_sha256', OTHER, 'the library, its contract'),
    ('clock_contract.json', 'signoff_source', f'top/signoff.json sha256 {OTHER}', 'the sign-off, the contract'),
    ('clock_contract.json', 'signoff_source', f'other/signoff.json sha256 {OTHER}', 'the sign-off, the contract'),
    ('derivation.json', 'model_sha256', OTHER, 'the library, its contract'),
    ('derivation.json', 'ff_model_sha256', OTHER, 'the FF library'),
    ('derivation.json', 'signoff_sha256', OTHER, 'the sign-off, the contract'),
    ('derivation.json', 'database_sha256', OTHER, 'the databases'),
    ('derivation.json', 'constraints_sha256', OTHER, 'the constraints'),
    ('derivation.json', 'verdict', 'DIFFERENT', 'record is'),
    ('derivation.json', 'ring', 'ring2', 'record is'),
    ('derivation.json', 'library_sha256', None, 'cannot be read'),
    ('tie.json', 'database_sha256', OTHER, 'the databases'),
    ('tie.json', 'database_sha256', DB[:12], 'the databases'),       # a short sha never counts
    ('tie.json', 'database_sha256', None, 'cannot be read'),
    ('tie.json', 'evidence_signoff_sha256', OTHER, "the evidence's sign-off"),
    ('tie.json', 'archive_signoff_sha256', OTHER, "the evidence's sign-off"),
    ('tie.json', 'verdict', 'NOT_TIED', 'record is'),
    ('tie.json', 'archive_signoff_mtime', 1798286400, 'not older'),
])
def test_every_changed_record_is_refused(tmp_path, monkeypatch, name, key, value, says):
    d, lib = ring(tmp_path, monkeypatch)
    change(d, name, key, value)
    accept(L.ACCEPTED, d, lib)
    with pytest.raises(ValueError, match=says):
        H.prove(d)


def test_new_signoff_on_another_database_than_the_evidence_is_refused(tmp_path, monkeypatch):
    """the real case kv_cland_w1057_ns_94a44: evidence of 64dfd0abb53e, new sign-off and library of b2e56b46b5ad, each right in itself"""
    d, _ = ring(tmp_path, monkeypatch, db=OTHER)
    with pytest.raises(ValueError, match=f'the databases of sign-off, derivation and archive differ: {OTHER} / {OTHER} / {DB}'):
        H.prove(d)


def test_a_short_sha_is_refused_even_if_every_record_has_the_same_one(tmp_path, monkeypatch):
    d, _ = ring(tmp_path, monkeypatch, db=DB[:12], tied=DB[:12])
    with pytest.raises(ValueError, match=f'the databases of sign-off, derivation and archive differ: {DB[:12]} / {DB[:12]} / {DB[:12]}'):
        H.prove(d)


@pytest.mark.parametrize('first', [OTHER, DB[:12]])
def test_the_evidence_signoff_may_not_name_another_database(tmp_path, monkeypatch, first):
    """archive record and new sign-off agree, but the evidence's own sign-off names its database itself"""
    d, _ = ring(tmp_path, monkeypatch, first=first)
    with pytest.raises(ValueError, match="the databases of the evidence's sign-off and the new one"):
        H.prove(d)


def test_new_signoff_that_is_not_signed_is_refused(tmp_path, monkeypatch):
    d, lib = ring(tmp_path, monkeypatch)
    change(d, 'signoff.json', 'checks.setup_tt.wns_ps', -43)
    so = H.digest(d / 'landing_lib/signoff.json')
    change(d, 'clock_contract.json', 'signoff_source', f'top/signoff.json sha256 {so}')
    change(d, 'derivation.json', 'signoff_sha256', so)
    accept(L.ACCEPTED, d, lib)
    with pytest.raises(ValueError, match='not a SIGNED one'):
        H.prove(d)


@pytest.mark.parametrize('old,new,says', [('12.25', '12.26', 'the library, its contract'), ('pin("q")', 'pin("p")', 'another model'), ('rising_edge', 'falling_edge', 'another model')])
def test_a_changed_library_is_refused(tmp_path, monkeypatch, old, new, says):
    d, lib = ring(tmp_path, monkeypatch)
    lib.write_text(NEW.replace(old, new, 1))
    accept(L.ACCEPTED, d, lib)
    with pytest.raises(ValueError, match=says):
        H.prove(d)


def test_a_changed_ff_library_is_refused(tmp_path, monkeypatch):
    d, _ = ring(tmp_path, monkeypatch)
    (d.parents[1] / 'top_ff.lib').write_text('FF2')
    with pytest.raises(ValueError, match='the FF library'):
        H.prove(d)


@pytest.mark.parametrize('key', ['library_sha256', 'derivation_sha256', 'tie_sha256', None])
def test_a_consistent_set_that_was_not_reviewed_is_refused(tmp_path, monkeypatch, key):
    """somebody who can write the tree can make records that agree with each other; the list in the repo has to name them"""
    d, _ = ring(tmp_path, monkeypatch)
    x = json.loads(L.ACCEPTED.read_text())
    if key:
        x['rings']['top'][key] = OTHER
    else:
        x['rings'].clear()
    put(L.ACCEPTED, x)
    with pytest.raises(ValueError, match='accepted'):
        H.prove(d)


def test_gen_takes_the_records_of_the_view_the_plan_names(tmp_path, monkeypatch):
    """a ring with two view folders: the first build has its own evidence, the plan names the rebuilt one"""
    d, lib = ring(tmp_path / 'made', monkeypatch)
    views = {}
    for name, db in (('views_old', OTHER), ('views_new', DB)):
        v = views[name] = tmp_path / 'tree' / name / 'top'
        shutil.copytree(d, v / 'landing_evidence', ignore=shutil.ignore_patterns('landing_lib'))
        shutil.copytree(d / 'landing_lib', v / 'landing_evidence/landing_lib', ignore=shutil.ignore_patterns('clock_contract.json'))
        shutil.copyfile(d / 'landing_lib/clock_contract.json', v / 'clock_contract.json')
        for f in ('top.lef', 'top_tt.lib', 'top_ff.lib'):
            shutil.copyfile(d.parents[1] / f, v / f)
        if db == OTHER:
            x = json.loads((v / 'landing_evidence/landing_lib/tie.json').read_text())
            put(v / 'landing_evidence/landing_lib/tie.json', dict(x, database_sha256=db))
    for name, good in (('views_new', True), ('views_old', False)):
        v = views[name]
        row = dict(inst='cl_a', module='top', physical_inst='u_bound.u_cland_a', physical_master='top', param_wrap=dict(base=H.PLAIN_BASE, params=dict(DEPTH=4, W=1)),
                   lef=str(v / 'top.lef'), lib=str(v / 'top_tt.lib'))
        land = dict(schema='land_slots/3', buses=dict(a=dict(D=4, form='hold_mux')))
        kit = tmp_path / ('kit_' + name)
        (kit / 'macros').mkdir(parents=True)
        if good:
            assert H.emit(dict(hard_cores=[row]), land, kit, tmp_path)['buses']['a']['form'] == 'hard_child'
            assert {p.name for p in (kit / 'macros/landing/top/landing_lib').iterdir()} == {*L.FILES, 'link.json'}
            link = json.loads((kit / 'macros/landing/top/landing_lib/link.json').read_text())
            assert link['database_sha256'] == DB and link['library_sha256'] == H.digest(v / 'top_tt.lib') and link['database_linked_by'].startswith('archive record only')
            # the kit's later steps run its own copies: they must find the check there, and refuse a library changed after gen
            for f in ('hard_landing.py', 'face_guard.py'):
                shutil.copyfile(L.__file__.replace('landing_lib.py', f), kit / f)
            code = "import sys; sys.path[:0] = [%r, %r]; import hard_landing as H; assert H.__file__.startswith(%r); H.prove(%r); import landing_lib as L; assert L.__file__.startswith(%r); print('PROVED')"
            code %= (str(kit), os.path.dirname(L.__file__), str(kit), str(kit / 'macros/landing/top'), str(kit))
            (kit / 'landing_lib_accepted.json').write_text(L.ACCEPTED.read_text())   # the test ring's list instead of the real one
            run = lambda: subprocess.run([sys.executable, '-c', code], capture_output=True, text=True)
            assert run().stdout == 'PROVED\n', run().stderr
            p = kit / 'macros/top_tt.lib'
            p.write_text(p.read_text().replace('12.25', '12.26'))
            assert 'the library, its contract' in run().stderr
        else:
            with pytest.raises(ValueError, match='the databases'):
                H.emit(dict(hard_cores=[row]), land, kit, tmp_path)


# --- the two record tools --------------------------------------------------------------------------------------------------------------
def archive(tmp_path):
    a, e = tmp_path / 'archive', tmp_path / 'evidence'
    db = put(a / 'kv/top/6_final.odb', 'DATABASE')
    put(a / 'kv/top/signoff.json', 'SIGNOFF')
    put(e / 'signoff.json', 'SIGNOFF')
    rows = [['die', 'element', 'kind', 'db', 'sha256', 'meta'], ['kv', 'top', 'core', str(a / 'kv/top/6_final.odb'), db, str(a / 'kv/top/signoff.json')], ['kv', 'top2', 'core', 'x', 'y', 'z']]
    (a / 'INDEX.tsv').write_text(''.join('\t'.join(r) + '\n' for r in rows))
    return a, e, db


@pytest.mark.parametrize('remote', [None, 'sh -c'])
def test_tie_reads_row_database_and_signoff(tmp_path, remote):
    a, e, db = archive(tmp_path)
    before = {p: p.stat().st_mtime_ns for p in a.rglob('*')}
    r = R.tie('top', e, tmp_path / 'out', remote=remote, root=a)
    assert r['verdict'] == 'TIED' and r['database_sha256'] == db and json.loads((tmp_path / 'out/tie.json').read_text()) == r
    assert {p: p.stat().st_mtime_ns for p in a.rglob('*')} == before


@pytest.mark.parametrize('fault,says', [('database', 'the row says'), ('row', '0 rows'), ('twice', '2 rows'), ('file', 'rc 1'), ('folder', 'not one folder')])
def test_tie_without_a_true_row_writes_nothing(tmp_path, fault, says):
    a, e, _ = archive(tmp_path)
    t = (a / 'INDEX.tsv').read_text()
    row = t.splitlines()[1]
    if fault == 'database': put(a / 'kv/top/6_final.odb', 'ANOTHER')
    if fault == 'row': (a / 'INDEX.tsv').write_text(t.replace(row + '\n', ''))
    if fault == 'twice': (a / 'INDEX.tsv').write_text(t + row + '\n')
    if fault == 'file': os.rename(a / 'kv/top/6_final.odb', a / 'kv/top/gone')
    if fault == 'folder': (a / 'INDEX.tsv').write_text(t.replace('kv/top/signoff.json', 'kv/top2/signoff.json'))
    with pytest.raises(ValueError, match=says):
        R.tie('top', e, tmp_path / 'out', root=a)
    assert not (tmp_path / 'out/tie.json').exists()


def test_tie_with_another_signoff_is_not_tied(tmp_path):
    a, e, _ = archive(tmp_path)
    put(e / 'signoff.json', 'LATER SIGNOFF')
    assert R.tie('top', e, tmp_path / 'out', root=a)['verdict'] == 'NOT_TIED'


def test_derive_compares_every_byte_and_checks_its_inputs(tmp_path, monkeypatch):
    src = tmp_path / 'src'
    db = put(src / 'base/6_final.odb', 'DB')
    sdc = put(src / 'kit/constraint.sdc', 'SDC')
    put(src / 'kit/config.mk', 'C')
    put(tmp_path / 'rt/tools/die_plan/signoff.py', '#')
    so = dict(name='top', verdict='SIGNED', inputs=dict(odb_sha256=db), sdc_file=dict(sha256=sdc), orfs_image=dict(id='x'))
    put(tmp_path / 'so.json', so)

    def fake(cmd, **_):
        out = R.Path(cmd[cmd.index('--out') + 1])
        for c in ('tt', 'ff'):
            put(out / f'top_{c}.lib', 'LIB ' + c)
            put(out / c / 'rcx.spef', 'SPEF')
        put(out / 'signoff.json', so)
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(R.subprocess, 'run', fake)
    put(tmp_path / 'tt', 'LIB tt'), put(tmp_path / 'ff', 'LIB ff'), put(tmp_path / 'ff2', 'LIB ff ')

    def go(n, ff='ff', signoff='so.json'):
        return R.derive('top', src, tmp_path / signoff, tmp_path / 'tt', tmp_path / ff, tmp_path / n, tmp_path / 'rt', '202.5')

    assert go('a')['verdict'] == 'EQUAL' and go('b', ff='ff2')['verdict'] == 'DIFFERENT'
    for key, bad, says in (('inputs', dict(odb_sha256=OTHER), 'database'), ('sdc_file', dict(sha256=OTHER), 'constraints'), ('verdict', 'FAIL', 'not top SIGNED')):
        put(tmp_path / 'bad.json', dict(so, **{key: bad}))
        with pytest.raises(ValueError, match=says):
            go('c', signoff='bad.json')
        assert not (tmp_path / 'c').exists()


@pytest.mark.parametrize('planted', [False, True], ids=['clean', 'one planted number'])
def test_real_derivation(tmp_path, planted):
    """runs the regular sign-off on a real routed ring.  OT_LANDING_LIB_REAL=DIR with src/{base,kit}, signoff.json, tt.lib, ff.lib and release/;
    about a minute each, needs docker with the image of the sign-off"""
    real = os.environ.get('OT_LANDING_LIB_REAL')
    if not real or not shutil.which('docker'):
        pytest.skip('NOT RUN: the real derivation needs OT_LANDING_LIB_REAL and docker; this is no pass')
    real, tt = R.Path(real), tmp_path / 'tt.lib'
    text = (real / 'tt.lib').read_text()
    if planted:
        m = re.search(r'values\("([-\d.]+)', text)
        text = text[:m.start(1)] + f'{float(m[1]) + 0.01:.5f}' + text[m.end(1):]
    tt.write_text(text)
    r = R.derive(json.loads((real / 'signoff.json').read_text())['name'], real / 'src', real / 'signoff.json', tt, real / 'ff.lib', tmp_path / 'out', real / 'release', '202.5')
    print(json.dumps(r, indent=1))
    assert r['verdict'] == ('DIFFERENT' if planted else 'EQUAL') and r['signoff_again'] == 'SIGNED'
    assert (r['library_sha256'] != r['model_sha256']) == planted and r['ff_library_sha256'] == r['ff_model_sha256']
