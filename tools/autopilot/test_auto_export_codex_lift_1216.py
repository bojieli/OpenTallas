"""EXPORT-NOW 12-15 (OWNER 12-13 "yes, lift every codex unit", posts/OPS-LANE.md:938): a record whose database sha256 is in
lanes/CODEX-DNC-LIFT.tsv is exported although its kit dir carries the Codex DO_NOT_COUNT marker, by both entry points (the signoff.py
spool hook and auto_export's enqueue / host probe / drain).  Every other marker, an unlisted database and a failing evidence gate still refuse."""
import hashlib, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402
import signoff as S  # noqa: E402

CODEX = 'Codex private canary, never export'


def kit(tmp_path, marker=CODEX, shorts=0, name='k'):
    """a stage-1 ROUTED record of a real 6_final.odb under a kit dir that carries `marker` as DO_NOT_COUNT -> (signoff.json, record, db sha)"""
    k = tmp_path / name
    base = k / 'run' / 'results' / 'asap7' / 'dp_x' / 'base'
    base.mkdir(parents=True)
    odb = base / '6_final.odb'
    odb.write_bytes(name.encode() * (1 << 20))
    db = hashlib.sha256(odb.read_bytes()).hexdigest()
    rec = dict(schema='x', profile='stage1', stage='stage1', tier='ROUTED' if shorts == 0 else 'NOT ROUTED', verdict='NOT SIGNED', name='dp_x',
               generated='2026-12-16T03:57:15+00:00', reasons=['stage 2/3 not run'],
               inputs=dict(kit=str(k), odb=str(odb), base=str(base), design='dp_x', odb_sha256=db),
               checks=dict(drc=dict(count=0, source=str(k / 'run/logs/5_2_route.json')),
                           short_scan=dict(verdict='PASS' if shorts == 0 else 'FAIL', shorts=shorts, odb_sha256=db),
                           pg_connectivity=dict(verdict='PASS', macros_without_supply_pin=0, open_macro_supply_iterms=0)))
    so = k / 'stage1_bf_1' / 'signoff.json'
    so.parent.mkdir()
    so.write_text(json.dumps(rec))
    if marker is not None:
        (k / 'DO_NOT_COUNT').write_text(marker)
    return so, rec, db


def lift_file(tmp_path, *shas):
    p = tmp_path / 'CODEX-DNC-LIFT.tsv'
    p.write_text('# db sha256 <TAB> unit <TAB> written lift reference\n' + ''.join(
        '%s\tdp_x\tOWNER 2026-12-13 PST "yes, lift every codex unit" (posts/OPS-LANE.md:938)\n' % s for s in shas))
    return p


def env(tmp_path, monkeypatch, lift):
    monkeypatch.setenv('OT_CODEX_DNC_LIFT', str(lift))
    monkeypatch.setenv('OT_EXPORT_HOLD', str(tmp_path / 'no-hold.tsv'))
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(tmp_path / 'spool'))
    monkeypatch.setenv('OT_AUTO_EXPORT', '1')
    monkeypatch.setattr(S, 'stage2_kit_capsule', lambda *a, **k: None)


def hook(so, rec):
    return S.auto_export_enqueue(so, rec)


def probe(tmp_path, kitdir, lift_path):
    """the host probe as the hub sends it (stage1 mode: the newest stage-1 record of a routed kit, judged as a new export)"""
    lift = AE.read_lift(str(lift_path)) if hasattr(AE, 'read_lift') else {}
    script = AE.probe_script(lift) if hasattr(AE, 'probe_script') else AE.PROBE
    e = dict(os.environ, HOME=str(tmp_path / 'home'))
    e.pop('OT_CODEX_DNC_LIFT', None)                 # the build host has no lift file: only what the hub sent counts
    r = subprocess.run([sys.executable, '-I', '-', 'stage1', json.dumps(dict(paths=[str(kitdir)]))], input=script, text=True,
                       capture_output=True, env=e, check=True)
    u, = [json.loads(x) for x in r.stdout.splitlines() if x.startswith('{')]
    return u


# ---- a lifted database exports -------------------------------------------------------------------------------------------------
def test_lifted_sha_is_spooled_by_the_signoff_hook_with_the_lift_row(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    env(tmp_path, monkeypatch, lift_file(tmp_path, 'f' * 64, db))
    p = hook(so, rec)
    assert p, 'a lifted Codex database must be spooled'
    row = json.loads(Path(p).read_text())
    assert row['codex_lift']['db_sha'] == db and row['codex_lift']['line'] == 3 and 'OPS-LANE.md:938' in row['codex_lift']['ref']
    assert row['codex_lift']['markers'] == [str(so.parent.parent / 'DO_NOT_COUNT')]


def test_lifted_sha_passes_enqueue_probe_and_drain_check(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    p = AE.enqueue(str(so))
    assert p and json.loads(Path(p).read_text())['codex_lift']['db_sha'] == db
    assert AE.marker_defect(str(so)) == ''
    u = probe(tmp_path, so.parent.parent, lift)
    assert 'err' not in u, u.get('err')
    assert u['tier'] == 'ROUTED' and u['codex_lift']['db_sha'] == db
    # the drain: the hashed database is the lifted one -> exported, and the INDEX src carries the lift row
    assert AE.codex_lift_export_err(u, db, AE.read_lift(str(lift))) == ''
    assert u['codex_lift']['line'] == 2 and u['codex_lift']['file'] == str(lift)
    cite = AE.CL.citation(u['codex_lift'])
    assert cite.startswith('CODEX-LIFT[db %s, CODEX-DNC-LIFT.tsv:2 dp_x: OWNER' % db[:16]) and '\t' not in cite


def test_drain_refuses_a_lifted_unit_whose_hashed_database_differs_or_whose_lift_was_withdrawn(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    u = probe(tmp_path, so.parent.parent, lift)
    assert 'codex_lift' in u
    assert 'hashes to' in AE.codex_lift_export_err(dict(u), 'e' * 64, AE.read_lift(str(lift)))
    assert 'not in lanes/CODEX-DNC-LIFT.tsv' in AE.codex_lift_export_err(dict(u), db, {})


# ---- an unlisted database with the Codex marker is refused ----------------------------------------------------------------------
def test_unlisted_sha_with_codex_marker_is_refused(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, 'f' * 64)
    env(tmp_path, monkeypatch, lift)
    assert hook(so, rec) is None
    assert AE.enqueue(str(so)) is None
    assert AE.marker_defect(str(so)).startswith('Codex private canary')
    assert probe(tmp_path, so.parent.parent, lift)['err'].startswith('marker names a defect / canary')


def test_no_lift_file_refuses(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    env(tmp_path, monkeypatch, tmp_path / 'missing.tsv')
    assert hook(so, rec) is None and AE.enqueue(str(so)) is None


def test_a_record_naming_two_different_databases_is_not_lifted(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    env(tmp_path, monkeypatch, lift_file(tmp_path, db))
    rec['inputs']['odb_sha256'] = 'f' * 64          # inputs and short scan disagree: no single database to match
    assert hook(so, rec) is None


# ---- any other DO_NOT_COUNT marker still refuses, lifted or not -------------------------------------------------------------------
def test_non_codex_marker_still_refused_even_for_a_lifted_sha(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path, marker='S81-DIE-BIND-LANE private diagnostic for S81-COL-LANE, never export')
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    assert hook(so, rec) is None
    assert AE.enqueue(str(so)) is None
    assert probe(tmp_path, so.parent.parent, lift)['err'].startswith('marker names a defect / canary')


def test_plain_non_codex_marker_still_excludes_at_the_hook(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path, marker='F6-QC-FABLE private arm (Codex E GRT database, detailed route); not counted until QC-HEAD-LANE runs the gate')
    env(tmp_path, monkeypatch, lift_file(tmp_path, db))
    assert hook(so, rec) is None


def test_codex_marker_beside_another_marker_or_naming_a_defect_is_refused(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    (so.parent / 'DO_NOT_COUNT').write_text('port hold pending')        # a second, non-Codex marker in the report dir
    assert hook(so, rec) is None
    (so.parent / 'DO_NOT_COUNT').unlink()
    (so.parent.parent / 'DO_NOT_COUNT').write_text(CODEX + '; KNOWN-DEFECT 3 shorts on M5')
    assert hook(so, rec) is None and AE.enqueue(str(so)) is None
    assert probe(tmp_path, so.parent.parent, lift)['err'].startswith('marker names a defect / canary')


# ---- a lifted database that fails an evidence gate is still refused ---------------------------------------------------------------
def test_lifted_sha_failing_the_short_scan_is_refused(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path, shorts=8)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    assert hook(so, rec) is None
    assert AE.enqueue(str(so)) is None
    assert 'err' in probe(tmp_path, so.parent.parent, lift)


def test_lifted_sha_failing_pg_or_m9_is_refused(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    rec['checks']['pg_connectivity']['verdict'] = 'FAIL'
    so.write_text(json.dumps(rec))
    assert AE.enqueue(str(so)) is None and 'err' in probe(tmp_path, so.parent.parent, lift)
    rec['checks']['pg_connectivity']['verdict'] = 'PASS'
    rec['checks']['m9_reservation'] = dict(verdict='FAIL')
    so.write_text(json.dumps(rec))
    assert AE.enqueue(str(so)) is None and 'err' in probe(tmp_path, so.parent.parent, lift)


def test_unmarked_record_is_unchanged(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path, marker=None)
    lift = lift_file(tmp_path)
    env(tmp_path, monkeypatch, lift)
    p = hook(so, rec)
    assert p and 'codex_lift' not in json.loads(Path(p).read_text())
    u = probe(tmp_path, so.parent.parent, lift)
    assert 'err' not in u and 'codex_lift' not in u
    assert AE.codex_lift_export_err(u, 'e' * 64, {}) == ''


def test_reader_takes_full_shas_only_and_cites_the_line(tmp_path):
    import codex_lift as CL
    p = tmp_path / 'L.tsv'
    p.write_text('# header\n\n' + 'a' * 12 + '\tshort prefix\tno\n' + 'b' * 64 + '\tu1\tref one\n' + 'b' * 64 + '\tu2\tlater dup\n')
    got = CL.read_lift(str(p))
    assert list(got) == ['b' * 64] and got['b' * 64]['line'] == 4 and got['b' * 64]['unit'] == 'u1'
    assert CL.read_lift(str(tmp_path / 'none.tsv')) == {}
    assert CL.is_codex_marker('Codex private canary, never export')
    assert CL.is_codex_marker('Codex private canary, never export\n')
    assert not CL.is_codex_marker('Codex private canary, never export Gate disabled before launch. Superseded by DU on intel2.')
    assert not CL.is_codex_marker('Codex private canary, never export; canary copy of kit X, never export')
    assert not CL.is_codex_marker('F1-S81-SERVICE-FABLE copy of Codex prebuf canary kit; no count credit')
    assert not CL.is_codex_marker('')


def test_probe_script_carries_the_lift_rows_and_compiles():
    s = AE.probe_script({'c' * 64: dict(unit='u', line=7, ref='r', file='/x')})
    assert 'c' * 64 in s and AE.PROBE_LIFT_LINE not in s
    compile(s, 'probe', 'exec')
    compile(AE.PROBE, 'probe', 'exec')


def test_spool_probe_writes_the_host_copy_the_hook_then_reads(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    home = tmp_path / 'home'
    script = AE.probe_script(AE.read_lift(str(lift)))
    e = dict(os.environ, HOME=str(home))
    e.pop('OT_CODEX_DNC_LIFT', None)
    subprocess.run([sys.executable, '-I', '-', 'spool', '{}'], input=script, text=True, capture_output=True, env=e, check=True)
    host = home / '.local/state/ot-auto-export/CODEX-DNC-LIFT.tsv'
    assert db in host.read_text() and 'hub CODEX-DNC-LIFT.tsv:2' in host.read_text()
    # the build host: no OT_CODEX_DNC_LIFT, no ~/coord -> the hook reads the host copy
    env(tmp_path, monkeypatch, lift)
    monkeypatch.delenv('OT_CODEX_DNC_LIFT')
    monkeypatch.setenv('HOME', str(home))
    p = hook(so, rec)
    assert p and json.loads(Path(p).read_text())['codex_lift']['db_sha'] == db
    # the plain PROBE (no hub rows) never writes or empties the host copy
    subprocess.run([sys.executable, '-I', '-', 'spool', '{}'], input=AE.PROBE, text=True, capture_output=True, env=e, check=True)
    assert db in host.read_text()


def test_signoff_source_judges_the_lift_on_the_exported_record(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    record = hashlib.sha256(so.read_bytes()).hexdigest()
    script = AE.probe_script(AE.read_lift(str(lift)))
    e = dict(os.environ, HOME=str(tmp_path / 'home'))

    def src():
        r = subprocess.run([sys.executable, '-I', '-', 'signoff-source', json.dumps(dict(signoff=str(so), record=record))], input=script,
                           text=True, capture_output=True, env=e, check=True)
        return json.loads(r.stdout.splitlines()[-1])
    assert src() == {'state': 'ready'}
    (so.parent / 'diagnostic_signoff.json').write_bytes(so.read_bytes())       # the exported record kept aside, a rerun of an unlisted db in place
    so.write_text(json.dumps(dict(rec, inputs=dict(rec['inputs'], odb_sha256='f' * 64), checks=dict(rec['checks'], short_scan=dict(rec['checks']['short_scan'], odb_sha256='f' * 64)))))
    assert src()['state'] == 'diagnostic'


def test_a_withdrawn_row_never_lifts_in_any_order(tmp_path, monkeypatch):
    import codex_lift as CL
    so, rec, db = kit(tmp_path)
    p = tmp_path / 'CODEX-DNC-LIFT.tsv'
    p.write_text('%s\tdp_x\tOWNER lift\n%s\tdp_x\tWITHDRAWN by COORD 12-16: pad hits found\n' % (db, db))
    assert CL.read_lift(str(p)) == {}
    p.write_text('%s\tdp_x\tWITHDRAWN\n%s\tdp_x\tOWNER lift again\n' % (db, db))
    assert CL.read_lift(str(p)) == {}
    p.write_text('%s\tdp_x\tthe COORD rebuild ruling was withdrawn; OWNER lift\n' % db)    # prose, not the token: still a lift
    assert db in CL.read_lift(str(p))
    p.write_text('%s\tdp_x\tprevious hold WITHDRAWN, OWNER lift\n' % db)                 # not leading the reference: still a lift
    assert db in CL.read_lift(str(p))
    p.write_text('%s\tWITHDRAWN_unit\tOWNER lift\n' % db)                                 # the unit column never withdraws
    assert db in CL.read_lift(str(p))
    for w in (db.upper(), db[:12], db[:12].upper() + '  '):                               # case-folded full sha or 12+ hex prefix
        p.write_text('%s\tdp_x\tOWNER lift\n%s\tdp_x\tWithdrawn by COORD 12-16\n' % (db, w))
        assert CL.read_lift(str(p)) == {}, w
    p.write_text('%s\tdp_x\tOWNER lift\n%s\tdp_x\tWITHDRAWN\n' % (db, db[:8]))             # a prefix too short to name one database: ignored
    assert db in CL.read_lift(str(p))
    p.write_text('%s\tdp_x\tOWNER lift\n%s\tdp_x\tWITHDRAWN\n' % (db, db))
    env(tmp_path, monkeypatch, p)
    assert hook(so, rec) is None and AE.enqueue(str(so)) is None


def test_drain_reads_only_the_hub_file_and_refuses_when_it_is_missing(tmp_path, monkeypatch):
    so, rec, db = kit(tmp_path)
    lift = lift_file(tmp_path, db)
    env(tmp_path, monkeypatch, lift)
    u = probe(tmp_path, so.parent.parent, lift)
    assert AE.codex_lift_export_err(dict(u), db) == ''                 # hub file ($OT_CODEX_DNC_LIFT) readable and lists it
    # the hub file is gone; a host copy exists: the drain does NOT fall back to it
    home = tmp_path / 'home2'
    (home / '.local/state/ot-auto-export').mkdir(parents=True)
    (home / '.local/state/ot-auto-export/CODEX-DNC-LIFT.tsv').write_text(lift.read_text())
    monkeypatch.setenv('HOME', str(home))
    monkeypatch.delenv('OT_CODEX_DNC_LIFT')
    assert 'unreadable' in AE.codex_lift_export_err(dict(u), db)
    s = AE.probe_script()
    assert 'CODEX_LIFT_HUB = False' in s and db not in s              # no hub file: no rows sent, host copies left alone


def test_malformed_withdrawal_rows_are_reported_and_withdraw_when_a_sha_is_readable(tmp_path, capsys):
    import codex_lift as CL
    a, b, c, d, e = ('ab' * 32, 'cd' * 32, 'ef' * 32, '12' * 32, '34' * 32)
    p = tmp_path / 'L.tsv'
    rows = ['%s\tu\tOWNER lift' % x for x in (a, b, c, d, e)] + [
        '%s\tu\tWITHDRAWN short prefix' % a[:8],          # 6: prefix < 12 hex: ignored, reported
        'not-a-sha\tu\tWITHDRAWN by COORD',               # 7: non-hex column 1: ignored, reported
        '%s u WITHDRAWN space separated' % a,             # 8: spaces, not tabs: withdraws a, reported
        '%s\tWITHDRAWN by COORD' % b,                      # 9: unit column missing: withdraws b, reported
        '%s\tu\t\tWITHDRAWN' % c,                          # 10: empty reference, WITHDRAWN later: withdraws c, reported
        'ab12cd34ef56\tu\tWITHDRAWN typo',                 # 11: well formed, matches no lift: reported
        '%s\tio_cor (hold WITHDRAWN)\tOWNER lift' % ('56' * 32),    # 12: prose in the unit text of a lift row: a lift, not reported
        '%s\tu\tWITHDRAWN' % d, '%s\tu\tWITHDRAWN again' % d,   # 13, 14: a duplicate withdrawal is not 'withdraws nothing'
    ]
    p.write_text('\n'.join(rows) + '\n')
    got = CL.read_lift(str(p))
    assert sorted(got) == sorted([e, '56' * 32])
    assert sorted(n for f, n in CL.MALFORMED if f == str(p)) == [6, 7, 8, 9, 10, 11]
    err = capsys.readouterr().err
    assert err.count('CODEX-LIFT malformed withdrawal row') == 6 and ':7 (ignored' in err and ':8 (applied' in err and ':11 (withdraws nothing' in err
    CL.read_lift(str(p))
    assert capsys.readouterr().err == ''                                   # once per process for the same row
    p.write_text('\n'.join(rows[:5]) + '\n')                               # the bad rows are fixed: the report for p is cleared
    CL.read_lift(str(p))
    assert not [k for k in CL.MALFORMED if k[0] == str(p)]


def test_a_closed_stderr_never_breaks_the_reader(tmp_path, monkeypatch):
    import codex_lift as CL, io
    db = 'ab' * 32
    p = tmp_path / 'L.tsv'
    p.write_text('%s\tu\tOWNER lift\nnot-a-sha\tu\tWITHDRAWN by COORD\n' % db)
    closed = io.StringIO()
    closed.close()                                                          # write() -> ValueError
    monkeypatch.setattr(CL.sys, 'stderr', closed)
    assert db in CL.read_lift(str(p)) and (str(p), 2) in CL.MALFORMED

    class Broken:
        def write(self, _s):
            raise BrokenPipeError(32, 'Broken pipe')
    monkeypatch.setattr(CL.sys, 'stderr', Broken())
    p.write_text('%s\tu\tOWNER lift\nnot-a-sha-2\tu\tWITHDRAWN\n' % db)
    assert db in CL.read_lift(str(p)) and (str(p), 2) in CL.MALFORMED
