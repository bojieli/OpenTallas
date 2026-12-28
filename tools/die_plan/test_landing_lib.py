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


def two_rows(tmp_path):
    a, e, db = archive(tmp_path)
    so, d = H.digest(e / 'signoff.json'), a / 'kv/top'
    rows = [['die', 'element', 'kind', 'record', 'db', 'sha256', 'meta'], ['kv', 'top', 'c', so, '', db, str(d / 'signoff.json')], ['kv', 'top', 't', '', str(d / '6_final.odb'), db, '']]
    return a, e, db, rows


def write_index(a, rows):
    (a / 'INDEX.tsv').write_text(''.join('\t'.join(r) + '\n' for r in rows))


def test_tie_reads_a_signoff_row_and_the_row_of_the_database_beside_it(tmp_path):
    a, e, db, rows = two_rows(tmp_path)
    write_index(a, rows + [['kv', 'top', 'c', 'f6' * 32, '', 'e5' * 32, str(a / 'kv/old/signoff.json')]])
    r = R.tie('top', e, tmp_path / 'out', root=a)
    assert (r['verdict'], r['database_sha256']) == ('TIED', db) and r['index_row'] == '\t'.join(rows[1]) + '\n' + '\t'.join(rows[2])


@pytest.mark.parametrize('row,col,value', [(1, 3, 'f6' * 32), (1, 5, 'f6' * 32), (2, 5, 'f6' * 32), (2, 4, '/elsewhere/6_final.odb'), (2, 2, 'c'), (1, 1, 'top2')])
def test_tie_needs_both_rows_to_agree(tmp_path, row, col, value):
    a, e, _, rows = two_rows(tmp_path)
    rows[row][col] = value
    write_index(a, rows)
    with pytest.raises(ValueError, match='0 rows'):
        R.tie('top', e, tmp_path / 'out', root=a)


def test_tie_with_another_signoff_is_not_tied(tmp_path):
    a, e, _ = archive(tmp_path)
    put(e / 'signoff.json', 'LATER SIGNOFF')
    assert R.tie('top', e, tmp_path / 'out', root=a)['verdict'] == 'NOT_TIED'


def database_row(tmp_path, verdict='SIGNED'):
    a, e, _ = archive(tmp_path)
    for d in (a / 'kv/top', e):
        put(d / 'signoff.json', json.dumps({'verdict': verdict}))
    db, so = H.digest(a / 'kv/top/6_final.odb'), H.digest(e / 'signoff.json')
    rows = [['die', 'element', 'kind', 'record', 'db', 'sha256', 'meta'], ['kv', 'top', 't', so, '', db, str(a / 'kv/top/signoff.json')]]
    return a, e, db, rows


def test_tie_reads_a_database_row_that_names_the_signoff(tmp_path):
    a, e, db, rows = database_row(tmp_path)
    write_index(a, rows)
    r = R.tie('top', e, tmp_path / 'out', root=a, counted=db)
    assert (r['verdict'], r['database_sha256'], r['row_kind'], r['counted_database_sha256']) == ('TIED', db, 't', db) and r['index_row'] == '\t'.join(rows[1])


@pytest.mark.parametrize('fault,says', [('record', '0 rows'), ('row_sha', 'the row says'), ('archived_signoff', 'archived signoff.json is'), ('evidence_signoff', '0 rows'),
                                        ('archived_database', 'the row says'), ('counted', 'not the counted'), ('no_counted', 'needs --counted'), ('short_counted', 'needs --counted'),
                                        ('failed', 'not the SIGNED'), ('twice', '2 rows')])
def test_tie_from_a_database_row_alone_refuses_every_mismatch(tmp_path, fault, says):
    a, e, db, rows = database_row(tmp_path, 'NOT SIGNED' if fault == 'failed' else 'SIGNED')
    counted = {'counted': 'f6' * 32, 'no_counted': None, 'short_counted': db[:12]}.get(fault, db)
    if fault == 'record': rows[1][3] = 'f6' * 32
    if fault == 'row_sha': rows[1][5] = 'f6' * 32
    if fault == 'archived_signoff': put(a / 'kv/top/signoff.json', json.dumps({'verdict': 'SIGNED', 'later': 1}))
    if fault == 'evidence_signoff': put(e / 'signoff.json', json.dumps({'verdict': 'SIGNED', 'later': 1}))
    if fault == 'archived_database': put(a / 'kv/top/6_final.odb', 'ANOTHER')
    if fault == 'twice': rows.append(list(rows[1]))
    write_index(a, rows)
    with pytest.raises(ValueError, match=says):
        R.tie('top', e, tmp_path / 'out', root=a, counted=counted)
    assert not (tmp_path / 'out/tie.json').exists()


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


# --- one ring exported from another database than the counted one: equivalence record -----------------------------------------------------
def side(netlist, db=None):
    z = dict(netlist_sha256=netlist, reference_sha256='d4' * 32, points=7106, proved=7106, open=0, unmatched=0, black_boxes=0, planted='REFUTED')
    return dict(z, database_sha256=db) if db else z


def equal_ring(tmp_path, monkeypatch, first=None):
    """archive and export: DB; new sign-off and derivation: OTHER"""
    d, lib = ring(tmp_path, monkeypatch, db=OTHER, first=first)
    put(d / 'landing_lib/equivalence.json', dict(schema='landing_lib_equivalence/1', ring='top', verdict='EQUIVALENT', reference_sha256='d4' * 32,
                                                 export=side(H.digest(d / 'netlist.v')), first=side('c3' * 32, DB), counted=side('e5' * 32, OTHER)))
    accept_equal(d, lib)
    return d, lib


def accept_equal(d, lib):
    accept(L.ACCEPTED, d, lib)
    a = json.loads(L.ACCEPTED.read_text())
    a['rings']['top']['equivalence_sha256'] = H.digest(d / 'landing_lib/equivalence.json')
    put(L.ACCEPTED, a)


@pytest.mark.parametrize('first,link', [(None, 'archive record only'), (DB, 'evidence sign-off and archive record')])
def test_another_database_with_an_equivalence_record_is_accepted_and_named(tmp_path, monkeypatch, first, link):
    d, _ = equal_ring(tmp_path, monkeypatch, first)
    m, face = H.prove(d)
    assert face['verdict'] == 'PASS' and m['library_link']['database_sha256'] == OTHER
    assert m['library_link']['database_linked_by'].startswith(f"equivalence record: this database and {DB} of the export hold the same logic; the export's database by {link}")


def test_the_evidence_signoff_of_an_equal_ring_must_name_the_archived_database(tmp_path, monkeypatch):
    d, _ = equal_ring(tmp_path, monkeypatch, OTHER)
    with pytest.raises(ValueError, match="the databases of the evidence's sign-off and its archive record"):
        H.prove(d)


def test_a_record_the_accepted_list_does_not_name_is_refused(tmp_path, monkeypatch):
    d, lib = equal_ring(tmp_path, monkeypatch)
    accept(L.ACCEPTED, d, lib)
    with pytest.raises(ValueError, match='the databases of sign-off, derivation and archive'):
        H.prove(d)


def test_a_named_record_that_is_missing_is_refused(tmp_path, monkeypatch):
    d, _ = equal_ring(tmp_path, monkeypatch)
    (d / 'landing_lib/equivalence.json').unlink()
    with pytest.raises(ValueError, match='lacks equivalence.json'):
        H.prove(d)


def test_a_record_changed_after_the_review_is_refused(tmp_path, monkeypatch):
    d, _ = equal_ring(tmp_path, monkeypatch)
    change(d, 'equivalence.json', 'counted.points', 7105)
    with pytest.raises(ValueError, match='the equivalence record and the accepted one'):
        H.prove(d)


# each condition broken once, and the broken record accepted: the condition itself has to find it
@pytest.mark.parametrize('key,value,says', [
    ('ring', 'ring2', 'record is'),
    ('verdict', 'NOT_PROVED', 'record is'),
    ('schema', 'landing_lib_tie/1', 'record is'),
    ('first.database_sha256', 'f6' * 32, "the export's database"),
    ('first.database_sha256', DB[:12], "the export's database"),
    ('counted.database_sha256', 'f6' * 32, 'the counted database'),
    ('export.netlist_sha256', 'f6' * 32, "the export's netlist"),
    ('export.reference_sha256', 'f6' * 32, 'the reference RTL'),
    ('first.reference_sha256', 'f6' * 32, 'the reference RTL'),
    ('counted.reference_sha256', 'f6' * 32, 'the reference RTL'),
    ('export.proved', 7104, 'the export netlist'),
    ('first.proved', 7104, 'the first netlist'),
    ('counted.proved', 7104, 'the counted netlist'),
    ('counted.open', 2, 'the counted netlist'),
    ('counted.unmatched', 1, 'the counted netlist'),
    ('counted.black_boxes', 1, 'the counted netlist'),
    ('export.planted', 'OPEN', 'the export netlist'),
    ('first.planted', 'OPEN', 'the first netlist'),
    ('counted.planted', 'OPEN', 'the counted netlist'),
    ('counted.planted', None, 'cannot be read'),
])
def test_every_broken_condition_of_the_equivalence_record_is_refused(tmp_path, monkeypatch, key, value, says):
    d, lib = equal_ring(tmp_path, monkeypatch)
    change(d, 'equivalence.json', key, value)
    accept_equal(d, lib)
    with pytest.raises(ValueError, match=says):
        H.prove(d)


def test_a_proof_without_any_point_is_refused(tmp_path, monkeypatch):
    d, lib = equal_ring(tmp_path, monkeypatch)
    for key in ('points', 'proved'):
        change(d, 'equivalence.json', 'counted.' + key, 0)
    accept_equal(d, lib)
    with pytest.raises(ValueError, match='the counted netlist'):
        H.prove(d)


def test_the_record_does_not_excuse_a_new_signoff_of_a_third_database(tmp_path, monkeypatch):
    d, lib = equal_ring(tmp_path, monkeypatch)
    change(d, 'derivation.json', 'database_sha256', 'f6' * 32)
    accept_equal(d, lib)
    with pytest.raises(ValueError, match='the databases of sign-off and derivation'):
        H.prove(d)


def test_the_real_list_names_an_equivalence_record_for_one_ring_at_most():
    rings = json.loads((L.Path(L.__file__).with_name('landing_lib_accepted.json')).read_text())['rings']
    assert {n: a['equivalence_sha256'][:0] for n, a in rings.items() if 'equivalence_sha256' in a} in ({}, {'kv_cland_w1057_ns_94a44': ''})


NETLIST = 'module top (a, y);\n' + ''.join(f' NAND2xp33_ASAP7_75t_R g{i} (.A(n{i}), .B(m{i}), .Y(y{i}));\n' for i in range(8)) + 'endmodule\n'


def fake_tools(tmp_path, monkeypatch, judge):
    """equal() with the netlist writer and lec.py replaced; judge(netlist name) -> changes of its verdict"""
    e, k, rel = tmp_path / 'evidence', tmp_path / 'kit', tmp_path / 'rel/tools/die_plan'
    put(e / 'netlist.v', NETLIST), put(k / 'config.mk', 'export DESIGN_NAME = top'), put(k / 'rtl/top.sv', 'module top; endmodule'), put(rel / 'lec.py', '#')
    put(tmp_path / 'a/6_final.odb', 'FIRST'), put(tmp_path / 'b/6_final.odb', 'COUNTED')
    monkeypatch.setattr(R, 'write_netlist', lambda odb, out, docker: (put(out / 'netlist.v', NETLIST + '// ' + out.name), out / 'netlist.v')[1])

    def run(cmd, **kw):
        v, o = R.Path(cmd[cmd.index('--netlist') + 1]), R.Path(cmd[cmd.index('--out') + 1])
        bad = v.stem.endswith('_planted')
        assert bad == ('(n6)' in v.read_text().split('g2 ')[1].split(';')[0])
        r = dict(verdict='NOT EQUIVALENT' if bad else 'EQUIVALENT', netlist_sha256=H.digest(v), top='top', black_boxes={},
                 counts=dict(compare_points=9, proved=8 if bad else 9, differs=int(bad), undecided=0), kept_registers=dict(declared=3, missing=dict(n=0, first=[]), note='none missing', other={}),
                 mapping=dict(counts=dict(unmapped_gold=0, unmapped_gate=0, unmapped_gate_anon=0)), failing=[dict(point='ff:q', status='differs', cone_unmatched=[])] if bad else [])
        r.update(judge(v.stem) or {})
        put(o / 'lec.json', r)
        return SimpleNamespace(returncode={'EQUIVALENT': 0, 'NOT EQUIVALENT': 1}.get(r['verdict'], 2))
    monkeypatch.setattr(R.subprocess, 'run', run)
    return lambda: R.equal('top', e, tmp_path / 'a/6_final.odb', tmp_path / 'b/6_final.odb', k, tmp_path / 'out', tmp_path / 'rel')


def test_equal_writes_what_the_check_reads(tmp_path, monkeypatch):
    r = fake_tools(tmp_path, monkeypatch, lambda name: None)()
    assert r['verdict'] == 'EQUIVALENT' and r == json.loads((tmp_path / 'out/equivalence.json').read_text())
    assert r['counted']['registers'] == dict(declared=3, missing=0)
    assert set(r['reference_files']) == {'config.mk', 'rtl/top.sv'} and r['first']['database_sha256'] == H.digest(tmp_path / 'a/6_final.odb') != r['counted']['database_sha256']
    d, _ = equal_ring(tmp_path / 'x', monkeypatch)
    want = json.loads((d / 'landing_lib/equivalence.json').read_text())
    for side_ in ('export', 'first', 'counted'):
        assert set(want[side_]) <= set(r[side_]) and all(type(want[side_][k]) is type(r[side_][k]) for k in want[side_]), side_


FEW = dict(compare_points=9, proved=8, differs=0, undecided=1)
@pytest.mark.parametrize('name,change', [
    ('export', dict(verdict='UNPROVEN', counts=FEW)), ('first', dict(counts=FEW)), ('counted', dict(verdict='NOT EQUIVALENT')), ('counted', dict(black_boxes={'m': 1})),
    ('counted', dict(mapping=dict(counts=dict(unmapped_gold=1, unmapped_gate=0, unmapped_gate_anon=0)))), ('first', dict(kept_registers=dict(missing=dict(n=1)))),
    ('counted', dict(counts=dict(compare_points=0, proved=0, differs=0, undecided=0))),
    ('counted', dict(counts=dict(compare_points=9, proved=8, differs=0, undecided=0))),
    ('export_planted', dict(verdict='EQUIVALENT')), ('first_planted', dict(verdict='UNPROVEN')), ('counted_planted', dict(failing=[])),
    ('counted_planted', dict(failing=[dict(point='ff:q', status='differs', cone_unmatched=['x'])])), ('counted_planted', dict(failing=[dict(point='ff:q', status='undecided', cone_unmatched=[])]))])
def test_equal_proves_nothing_with_one_bad_run(tmp_path, monkeypatch, name, change):
    assert fake_tools(tmp_path, monkeypatch, lambda n: change if n == name else None)()['verdict'] == 'NOT_PROVED'


@pytest.mark.parametrize('change', [dict(netlist_sha256='f6' * 32), dict(top='top2')])
def test_equal_refuses_a_verdict_on_something_else(tmp_path, monkeypatch, change):
    with pytest.raises(ValueError, match='another netlist or top'):
        fake_tools(tmp_path, monkeypatch, lambda n: change)()


def test_equal_is_not_for_one_database(tmp_path, monkeypatch):
    run = fake_tools(tmp_path, monkeypatch, lambda n: None)
    put(tmp_path / 'b/6_final.odb', 'FIRST')
    with pytest.raises(ValueError, match='one database'):
        run()
