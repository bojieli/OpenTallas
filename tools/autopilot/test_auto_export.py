"""AUTO-EXPORT-1118: sign-off hook spool, host probe, die inference, INDEX row."""
import hashlib, json, os, subprocess, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402


def rec(verdict='SIGNED', profile='minimal', odb=None, kit=None):
    return dict(name='x', generated='2026-11-18T12:00:00+00:00', host=None, profile=profile, verdict=verdict,
                inputs=dict(odb=odb, kit=kit), checks=dict(setup_tt=dict(wns_ps=-1.0), hold_ff=dict(wns_ps=0.0)))


def test_enqueue_only_r_minimal_pass(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(tmp_path / 'spool'))
    for i, (v, p) in enumerate((('SIGNED', 'minimal'), ('NOT SIGNED', 'minimal'), ('SIGNED', 'legacy'))):
        so = tmp_path / ('s%d' % i) / 'signoff.json'
        so.parent.mkdir()
        so.write_text(json.dumps(rec(v, p)))
        got = AE.enqueue(str(so), die='s81')
        assert (got is not None) == (i == 0)
    rows = [json.loads(f.read_text()) for f in (tmp_path / 'spool').iterdir()]
    assert len(rows) == 1 and rows[0]['die'] == 's81' and len(rows[0]['record']) == 64


def test_signoff_hook_spools(tmp_path, monkeypatch):
    import signoff as SO
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(tmp_path / 'sp'))
    so = tmp_path / 'signoff.json'
    so.write_text('{}')
    assert SO.auto_export_enqueue(so, rec()) is not None
    assert SO.auto_export_enqueue(so, rec('NOT SIGNED')) is None
    monkeypatch.setenv('OT_AUTO_EXPORT', '0')
    assert SO.auto_export_enqueue(so, rec()) is None
    assert len(list((tmp_path / 'sp').iterdir())) == 1


def test_probe_scan_spool_hash(tmp_path):
    home = tmp_path / 'home'
    base = tmp_path / 'claude' / 'fable-fix-s81-x' / 'work' / 'base'
    base.mkdir(parents=True)
    (base / '6_final.odb').write_bytes(b'\0' * (2 << 20))
    (base / '6_final.v').write_text('module m; endmodule\n')
    (base / 'm.lef').write_text('MACRO m\n')
    (base / 'render.png').write_bytes(b'png')
    kit = tmp_path / 'claude' / 'fable-fix-s81-x' / 'work'
    (kit / 'config.mk').write_text('export DESIGN_NAME = ot_top_m\n')
    sod = tmp_path / 'claude' / 'fable-fix-s81-x' / 'signoff'
    sod.mkdir()
    (sod / 'signoff.json').write_text(json.dumps(rec(odb=str(base / '6_final.odb'), kit=str(kit))))
    (sod / 'lec.json').write_text('{}')
    env = dict(os.environ, HOME=str(home))

    def run(mode, arg):
        r = subprocess.run([sys.executable, '-I', '-', mode, json.dumps(arg)], input=AE.PROBE, text=True,
                           capture_output=True, env=env, check=True)
        return [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')]
    u, = run('scan', dict(hours=1, roots=[str(tmp_path / 'claude')]))
    assert u['top'] == 'ot_top_m' and [f for _, f in u['files']] == ['6_final.odb', '6_final.v', 'lec.json', 'signoff.json', 'config.mk']
    assert sorted(os.path.basename(f) for _, f in u['display']) == ['m.lef', 'render.png']
    assert [f for _, f in AE.meta_files(u)] == ['lec.json', 'signoff.json', 'config.mk']     # AGIdock never gets the 6_final.* DB files
    # VIEW-FF-1125: the sign-off timing models travel with the full record and the view pack, above the 50 MB render cap
    with open(sod / 'ot_top_m_ff.lib', 'wb') as f:
        f.truncate(60 << 20)
    (sod / 'ot_top_m_tt.lib').write_text('library (ot_top_m_tt) {}\n')
    with open(base / 'huge_render.png', 'wb') as f:
        f.truncate(60 << 20)
    u, = run('scan', dict(hours=1, roots=[str(tmp_path / 'claude')]))
    assert [f for _, f in u['files']] == ['6_final.odb', '6_final.v', 'lec.json', 'ot_top_m_ff.lib', 'ot_top_m_tt.lib', 'signoff.json', 'config.mk']
    assert sorted(os.path.basename(f) for _, f in u['display']) == ['m.lef', 'ot_top_m_ff.lib', 'ot_top_m_tt.lib', 'render.png']
    assert [f for _, f in AE.meta_files(u)] == ['lec.json', 'ot_top_m_ff.lib', 'ot_top_m_tt.lib', 'signoff.json', 'config.mk']
    (sod / 'ot_top_m_ff.lib').unlink(); (sod / 'ot_top_m_tt.lib').unlink(); (base / 'huge_render.png').unlink()
    h, = run('hash', dict(paths=[str(base / '6_final.odb')]))
    assert h[str(base / '6_final.odb')][1] == 2 << 20
    os.environ['OT_AUTO_EXPORT_SPOOL'] = str(home / AE.SPOOL_REL)
    try:
        AE.enqueue(str(sod / 'signoff.json'))
    finally:
        del os.environ['OT_AUTO_EXPORT_SPOOL']
    s, = run('spool', {})
    assert s['odb'] == str(base / '6_final.odb') and s['spool'].endswith('.json')
    u['host'], u['hint'] = 'epyc7', {}
    u['signoff'] = str(Path('/srv/scratch') / Path(u['signoff']).relative_to(tmp_path))
    die, el, kind, how = AE.infer(u, [])
    assert (die, el, how) == ('s81', 'ot_top_m', 'lane dir')


def test_infer_order_and_row():
    rows = [['s81_head', 'hd_serdes', 't', 'r', 'db', 'rdb', '1', 'sha', '', 'm', 'ARCHIVED-BOTH', 'x']]
    u = dict(signoff='/srv/s/claude/kv-lane/a/signoff.json', top='hd_serdes', hint={})
    assert AE.infer(u, rows)[0] == 's81_head'          # INDEX element beats the lane dir
    u = dict(signoff='/srv/s/claude/w/runs/qwen_kvsys/kit-wave/qwen_kvsys/e/items/i/attempt_1/signoff/signoff.json', top='m', hint={})
    assert AE.infer(u, rows)[:2] == ('qwen_kvsys', 'i')
    u = dict(signoff='/srv/s/claude/autopilot/closed/s81_head/hd_st_str__8569788b03/kit/signoff/signoff.json', top='ot_s81hd_st_str', hint={})
    assert AE.infer(u, rows)[:2] == ('s81_head', 'hd_st_str')
    u = dict(signoff='/srv/s/claude/zz/signoff.json', top='zz_m', hint={'die': 'hbm', 'kind': 'c'})
    assert AE.infer(u, rows) == ('hbm', 'zz_m', 'c', 'hint')
    u = dict(die='s81', unit='m__ax_0123456789', element='m', kind='t', record='r' * 64, odb_size=5, odb_sha='a' * 64, src='s')
    c = AE.index_row(u).rstrip('\n').split('\t')
    assert len(c) == 12 and c[4] == '/archive/opentallas-signed-1114/s81/m__ax_0123456789/6_final.odb' and c[10] == 'ARCHIVED-BOTH'
    c = AE.index_row(dict(u, state='meta', display=[('d', 'm.lef')])).rstrip('\n').split('\t')
    assert c[4] == '' and c[5].startswith('/home/ubuntu/signed-export-1114/s81/') and c[8] == 's81/m__ax_0123456789/display'
    assert c[10] == 'RTX-FULL-AGI-META'


def test_unit_carries_landing_evidence_and_view_pack(tmp_path):
    base = tmp_path / 'claude' / 'k' / 'work' / 'base'
    base.mkdir(parents=True)
    (base / '6_final.odb').write_bytes(b'\0' * (2 << 20))
    kit = tmp_path / 'claude' / 'k' / 'work'
    (kit / 'config.mk').write_text('export DESIGN_NAME = ot_top_m\n')
    (kit / 'land_slots.json').write_text('{}')
    (kit / 'face_guard.json').write_text('{}')
    (kit / 'results').mkdir()
    (kit / 'results' / '1_synth.v').write_text('module m; endmodule\n')
    sod = tmp_path / 'claude' / 'k' / 'signoff'
    (sod / 'views' / 'm').mkdir(parents=True)
    (sod / 'views' / 'm' / 'gates.json').write_text('{}')
    (sod / 'signoff.json').write_text(json.dumps(rec(odb=str(base / '6_final.odb'), kit=str(kit))))
    env = dict(os.environ, HOME=str(tmp_path / 'home'))
    r = subprocess.run([sys.executable, '-I', '-', 'scan', json.dumps(dict(hours=1, roots=[str(tmp_path / 'claude')]))], input=AE.PROBE, text=True, capture_output=True, env=env, check=True)
    u = [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')][0]
    names = {f for _, f in u['files']}
    assert {'land_slots.json', 'face_guard.json', '1_synth.v', 'views/m/gates.json'} <= names
    got = {f for _, f in AE.meta_files(dict(files=[tuple(x) for x in u['files']]))}
    assert '1_synth.v' not in got and 'views/m/gates.json' not in got and 'land_slots.json' in got   # big evidence stays rtx-pro only


def test_unit_carries_the_sdc_the_record_was_timed_with(tmp_path):
    kit = tmp_path / 'claude' / 'k' / 'work'
    base = kit / 'base'
    base.mkdir(parents=True)
    (base / '6_final.odb').write_bytes(b'\0' * (2 << 20))
    (kit / 'constraint.sdc').write_text('create_clock\n')
    (kit / 'other.spef').write_text('*SPEF\n')
    sod = tmp_path / 'claude' / 'k' / 'signoff'
    sod.mkdir()
    r0 = rec(odb=str(base / '6_final.odb'), kit=str(kit))
    r0['inputs'].update(sdc=str(kit / 'constraint.sdc'), spef=str(kit / 'other.spef'))
    (sod / 'signoff.json').write_text(json.dumps(r0))
    env = dict(os.environ, HOME=str(tmp_path / 'home'))
    r = subprocess.run([sys.executable, '-I', '-', 'scan', json.dumps(dict(hours=1, roots=[str(tmp_path / 'claude')]))], input=AE.PROBE, text=True, capture_output=True, env=env, check=True)
    u = [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')][0]
    files = [tuple(x) for x in u['files']]
    assert (str(kit), 'constraint.sdc') in files and (str(kit), 'other.spef') in files
    got = {f for _, f in AE.meta_files(dict(files=files))}
    assert 'constraint.sdc' in got and 'other.spef' not in got


def test_legacy_record_shas_cover_empty_record_rows(tmp_path):
    """FLEET-OPS 11-25: an INDEX row with an empty record column still exports the signoff.json stored next to its DB"""
    import hashlib
    u = tmp_path / "qwen_compute" / "sta_x"
    u.mkdir(parents=True)
    (u / "signoff.json").write_text("{\"verdict\": \"SIGNED\"}")
    (u / "6_final.odb").write_bytes(b"x")
    rows = ["qwen_compute\tsta_x\tc\t\t/archive/a/6_final.odb\t%s\t1\t%s\tp\tm\tARCHIVED-BOTH\ts" % (u / "6_final.odb", "a" * 64),
            "qwen_compute\tsta_y\tc\t%s\t\t%s\t1\t%s\tp\tm\tARCHIVED-BOTH\ts" % ("b" * 64, u / "6_final.odb", "c" * 64)]
    (tmp_path / "INDEX.tsv").write_text("\n".join(rows) + "\n")
    got = AE.legacy_record_shas(str(tmp_path), str(tmp_path / "cache.json"))
    assert got == [hashlib.sha256(b"{\"verdict\": \"SIGNED\"}").hexdigest()]


def test_unit_carries_kit_routed_lec_and_sidecar_row(tmp_path, monkeypatch):
    """LEC-R2 11-26: a kit's lec_routed*/lec.json (EQUIVALENT, not older than 6_final.v) travels as lec.json; INDEX-LEC.tsv row carries its sha"""
    import hashlib, time
    base = tmp_path / 'claude' / 'k' / 'work' / 'base'
    base.mkdir(parents=True)
    (base / '6_final.odb').write_bytes(b'\0' * (2 << 20))
    (base / '6_final.v').write_text('module m; endmodule\n')
    kit = tmp_path / 'claude' / 'k' / 'work'
    (kit / 'config.mk').write_text('export DESIGN_NAME = ot_top_m\n')
    nlk = kit / 'run' / 'results' / 'asap7' / 'm' / 'base'
    nlk.mkdir(parents=True)
    (nlk / '6_final.v').write_text('module m; endmodule\n')
    sod = tmp_path / 'claude' / 'k' / 'signoff'
    sod.mkdir()
    (sod / 'signoff.json').write_text(json.dumps(rec(odb=str(base / '6_final.odb'), kit=str(kit))))
    env = dict(os.environ, HOME=str(tmp_path / 'home'))

    def scan():
        r = subprocess.run([sys.executable, '-I', '-', 'scan', json.dumps(dict(hours=1, roots=[str(tmp_path / 'claude')]))], input=AE.PROBE, text=True, capture_output=True, env=env, check=True)
        return next((json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')), None)
    assert scan()['lec_status'] == 'NONE'                   # OWNER 11-29: LEC status is metadata, never an exclusion
    time.sleep(0.05)
    (kit / 'lec_routed_relec1122').mkdir()
    bad = kit / 'lec_routed_relec1122' / 'lec.json'
    bad.write_text(json.dumps(dict(verdict='NOT EQUIVALENT')))
    u = scan()
    assert u['lec_status'] == 'NOT EQUIVALENT' and u['lec'] is None and 'lec.json' not in {f for _, f in u['files']}
    body = json.dumps(dict(verdict='EQUIVALENT', counts=dict(compare_points=7, proved=7)))
    bad.write_text(body)
    u = scan()
    assert ('lec.json' in {f for _, f in u['files']}) and u['lec']['identity'] == 'size' and u['lec']['counts']['compare_points'] == 7
    u['shas'] = {'lec.json': hashlib.sha256(body.encode()).hexdigest()}
    u['odb_sha'] = 'a' * 64
    # Exercise the hub-to-RTX queue boundary used by the real drain.
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    AE.save_ledger({'units': {'new': dict(u, state='meta'),
                              'legacy': {'state': 'agi', 'record': 'legacy'}}})
    pending, legacy = json.loads((tmp_path / 'pending_rtx.json').read_text())
    assert pending['lec'] == u['lec']
    assert AE.lec_index_row(legacy) == ''
    c = AE.lec_index_row(pending).rstrip('\n').split('\t')
    assert c[0] == u['record'] and c[1] == u['odb_sha'] and c[2] == u['shas']['lec.json'] and c[3] == 'EQUIVALENT' and c[4] == '7' and c[5] == 'size'
    assert AE.lec_index_row(dict(u, lec=None)) == ''
    os.utime(bad, (1, 1))                                                                       # older than 6_final.v: not picked up
    assert scan()['lec'] is None


def test_pending_late_lec_probe_checks_exact_routed_identity(tmp_path):
    import hashlib

    def sha(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    kit = tmp_path / 'kit'
    base = kit / 'run' / 'results' / 'asap7' / 'test' / 'base'
    base.mkdir(parents=True)
    gate = base / '6_final.v'
    odb = base / '6_final.odb'
    gate.write_text('module test; endmodule')
    odb.write_bytes(b'original routed DB')
    so = kit / 'signoff.json'
    so.write_text(json.dumps(dict(profile='minimal', verdict='SIGNED', inputs=dict(kit=str(kit)))))
    proof = kit / 'lec_routed_exact' / 'lec.json'
    proof.parent.mkdir()
    row = dict(key='exact', signoff=str(so), record=sha(so), odb=str(odb), odb_sha=sha(odb), gate_sha=sha(gate))
    receipt = dict(netlist='/work/' + str(gate.relative_to(kit)), netlist_sha256=sha(gate), verdict='EQUIVALENT',
                   counts=dict(compare_points=4, proved=4, differs=0, undecided=0))

    def probe(overrides):
        proof.write_text(json.dumps(dict(receipt, **overrides)))
        completed = subprocess.run([sys.executable, '-I', '-', 'late-lec', json.dumps(dict(rows=[row]))],
                                   input=AE.PROBE, text=True, capture_output=True, check=True)
        return [json.loads(line) for line in completed.stdout.splitlines()]

    evidence, = probe({})
    assert evidence['sha'] == sha(proof)
    assert evidence['lec'] == dict(src=str(proof), verdict='EQUIVALENT', counts=receipt['counts'], identity='sha256')
    assert probe(dict(netlist='/work/other/6_final.v')) == []
    assert probe(dict(partition=dict(selected_points=4))) == []
    odb.write_bytes(b'changed routed DB')
    assert probe({}) == []


def test_pending_late_lec_refresh_preserves_archive_queue_identity(tmp_path, monkeypatch):
    import fcntl

    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    u = dict(state='meta', die='s81', unit='dsfd_node_LLd__ax_1234', element='dsfd_node_LLd', kind='c',
             host='epyc7', signoff='/kit/signoff.json', record='r', odb='/kit/base/6_final.odb',
             odb_sha='odb', bytes=25, files=[['/kit/base', '6_final.v']], shas={'6_final.v': 'gate'})
    unrelated = dict(u, record='untouched', state='done')
    AE.save_ledger(dict(units={'exact': u, 'unrelated': unrelated}))
    late = dict(key='exact', size=7, sha='proof',
                lec=dict(src='/kit/lec_routed_exact/lec.json', verdict='EQUIVALENT', counts={'compare_points': 4},
                         identity='sha256'))

    def probe(host, mode, argument, timeout):
        assert (host, mode) == ('epyc7', 'late-lec')
        assert argument['rows'] == [dict(key='exact', signoff=u['signoff'], record='r',
                                         odb=u['odb'], odb_sha='odb', gate_sha='gate')]
        return [late]

    monkeypatch.setattr(AE, 'probe', probe)
    with (tmp_path / 'drain.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        assert AE.refresh_pending_lec(['exact']) == 0
    assert AE.refresh_pending_lec(['exact', 'unrelated']) == 1
    assert AE.refresh_pending_lec(['exact']) == 0
    pending, = json.loads((tmp_path / 'pending_rtx.json').read_text())
    assert pending['key'] == 'exact' and pending['record'] == 'r' and pending['odb_sha'] == 'odb'
    assert pending['files'] == [['/kit/base', '6_final.v'], ['/kit/lec_routed_exact', 'lec.json']]
    assert pending['bytes'] == 32 and pending['shas']['lec.json'] == 'proof'
    assert pending['lec'] == late['lec']
    assert AE.load_ledger()['units']['unrelated'] == unrelated


def test_missing_or_diagnostic_source_does_not_block_a_real_defect_does(tmp_path):
    folder = tmp_path / 'case'
    folder.mkdir()
    odb = folder / '6_final.odb'
    odb.write_bytes(b'0' * (2 << 20))
    signoff = folder / 'signoff.json'
    diagnostic = folder / 'diagnostic_signoff.json'
    ref = folder / 'SIGNOFF-DIAGNOSTIC-REF.json'
    raw = json.dumps(rec(odb=str(odb))).encode()
    signoff.write_bytes(raw)
    record = hashlib.sha256(raw).hexdigest()
    args = dict(signoff=str(signoff), record=record, odb_sha256='a' * 64)

    def run(mode, values):
        completed = subprocess.run([sys.executable, '-I', '-', mode, json.dumps(values)],
                                   input=AE.PROBE, capture_output=True, text=True, check=True)
        return [json.loads(line) for line in completed.stdout.splitlines() if line.startswith('{')]

    assert run('signoff-source', args) == [{'state': 'ready'}]
    diagnostic.write_bytes(raw)
    ref.write_text(json.dumps(dict(reason='old capture')))
    assert run('signoff-source', args) == [{'state': 'ready'}]
    signoff.unlink()
    assert run('signoff-source', args) == [{'state': 'diagnostic', 'source': str(diagnostic)}]
    diagnostic.unlink()
    assert run('signoff-source', args) == [{'state': 'missing'}]
    signoff.write_bytes(raw + b'\n')
    assert run('signoff-source', args) == [{'state': 'changed'}]
    ref.write_text(json.dumps(dict(reason='held for native open logical power terminals')))
    assert run('signoff-source', args)[0]['state'] == 'defect'
    assert AE.enqueue(str(signoff)) is None
    assert run('signoff-source', dict(args, counted=True)) == [{'state': 'changed'}]
    ref.unlink()
    broken = rec(odb=str(odb))
    broken.setdefault('checks', {})['pg'] = dict(verdict='FAIL', open_terms=570)
    signoff.write_text(json.dumps(broken))
    got, = run('signoff-source', dict(args, record=hashlib.sha256(signoff.read_bytes()).hexdigest()))
    assert got['state'] == 'ready'                       # open census terms are report-only (COORD 12-03)


def test_a_plain_marker_is_report_only_a_canary_marker_blocks(tmp_path, monkeypatch):
    home = tmp_path / 'home'
    spool = home / AE.SPOOL_REL
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(spool))
    monkeypatch.setenv('OT_AUTO_EXPORT', '1')
    odb = tmp_path / '6_final.odb'
    odb.write_bytes(b'0' * (2 << 20))
    report = tmp_path / 'private' / 'signoff' / 'signoff.json'
    report.parent.mkdir(parents=True)
    report.write_text(json.dumps(rec(odb=str(odb))))
    marker = tmp_path / 'private' / 'DO_NOT_COUNT'
    marker.write_text('port hold pending')
    assert AE.enqueue(str(report))

    def run(mode, values):
        env = dict(os.environ, HOME=str(home))
        completed = subprocess.run([sys.executable, '-I', '-', mode, json.dumps(values)],
                                   input=AE.PROBE, capture_output=True, env=env, text=True, check=True)
        return [json.loads(line) for line in completed.stdout.splitlines()]

    unit, = run('spool', {})
    assert 'err' not in unit
    marker.write_text('A-CODE canary copy: never count, never export')
    assert AE.enqueue(str(report)) is None
    unit, = run('spool', {})
    assert unit['err'].startswith('marker names a defect / canary')


TRIAL = 'never export: routability trial of LANE'      # the text the BRIEF of 12-25 tells lanes to write


@pytest.mark.parametrize('where,text,goes', ((0, 'routability trial of LANE', True), (1, 'routability trial of LANE', True), (0, TRIAL, False), (1, TRIAL, False), (2, TRIAL, True)))
def test_the_words_never_export_hold_a_trial_from_the_host_scan_to_the_copy(tmp_path, monkeypatch, where, text, goes):
    """OWNER 12-03: a bare DO_NOT_COUNT does not block; the words 'never export' do, in the folder of signoff.json (0) or its parent (1), not further up (2)"""
    root = tmp_path / 'root'
    so = root / 'run_a' / 'kit_a' / 'stage1' / 'signoff.json'
    so.parent.mkdir(parents=True)
    odb = so.parent / '6_final.odb'
    odb.write_bytes(b'0' * (2 << 20))
    so.write_text(json.dumps(rec(odb=str(odb))))
    (so.parents[where] / 'DO_NOT_COUNT').write_text(text + '\n')
    env = dict(os.environ, HOME=str(tmp_path / 'home'))

    def run(mode, values):
        r = subprocess.run([sys.executable, '-I', '-', mode, json.dumps(values)], input=AE.PROBE, capture_output=True, env=env, text=True, check=True)
        return [json.loads(x) for x in r.stdout.splitlines()]
    assert [u['signoff'] for u in run('scan', dict(hours=72, roots=[str(root)]))] == ([str(so)] if goes else [])
    unit, = run('stage1', dict(paths=[str(so.parents[1])]))
    assert ('err' not in unit) is goes, unit
    row = dict(signoff=str(so), record=hashlib.sha256(so.read_bytes()).hexdigest())
    assert run('signoff-source', row)[0]['state'] == ('ready' if goes else 'defect')


def _late_lec_fixture(tmp_path):
    import hashlib

    def sha(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    kit = tmp_path / 'kit'
    base = kit / 'run' / 'results' / 'asap7' / 'test' / 'base'
    base.mkdir(parents=True)
    gate, odb = base / '6_final.v', base / '6_final.odb'
    gate.write_text('module test; endmodule')
    odb.write_bytes(b'routed DB')
    so = kit / 'signoff.json'
    so.write_text(json.dumps(dict(profile='minimal', verdict='SIGNED', inputs=dict(kit=str(kit)))))
    proof = kit / 'lec_routed_x' / 'lec.json'
    proof.parent.mkdir()
    row = dict(key='k', signoff=str(so), record=sha(so), odb=str(odb), odb_sha=sha(odb), gate_sha=sha(gate))
    receipt = dict(netlist='/work/' + str(gate.relative_to(kit)), netlist_sha256=sha(gate), verdict='EQUIVALENT',
                   counts=dict(compare_points=4, proved=4, differs=0, undecided=0))

    def probe(overrides=None, drop=(), row_over=None, mtime=None):
        r = dict(receipt, **(overrides or {}))
        for k in drop:
            r.pop(k)
        proof.write_text(json.dumps(r))
        if mtime is not None:
            os.utime(proof, (mtime, mtime))
        completed = subprocess.run([sys.executable, '-I', '-', 'late-lec', json.dumps(dict(rows=[dict(row, **(row_over or {}))]))],
                                   input=AE.PROBE, text=True, capture_output=True, check=True)
        return [json.loads(line) for line in completed.stdout.splitlines()]
    return probe, gate


def test_late_lec_not_attached_on_stale_mtime(tmp_path):
    probe, gate = _late_lec_fixture(tmp_path)
    assert len(probe()) == 1
    assert probe(mtime=os.path.getmtime(gate) - 100) == []


def test_late_lec_not_attached_on_non_equivalent(tmp_path):
    probe, _ = _late_lec_fixture(tmp_path)
    assert probe(dict(verdict='NOT EQUIVALENT')) == []
    assert probe(dict(verdict='UNPROVEN')) == []
    assert probe(dict(counts=dict(compare_points=4, proved=3, differs=1, undecided=0))) == []
    assert probe(dict(counts=dict(compare_points=4, proved=3, differs=0, undecided=1))) == []


def test_late_lec_not_attached_on_record_sha_mismatch(tmp_path):
    probe, _ = _late_lec_fixture(tmp_path)
    assert probe(row_over=dict(record='0' * 64)) == []
    assert probe(row_over=dict(gate_sha='0' * 64)) == []
    assert probe(row_over=dict(odb_sha='0' * 64)) == []


def test_late_lec_requires_recorded_netlist_sha256(tmp_path):
    probe, _ = _late_lec_fixture(tmp_path)
    assert len(probe()) == 1
    assert probe(drop=('netlist_sha256',)) == []
    assert probe(dict(netlist_sha256='0' * 64)) == []
    assert probe(dict(netlist_sha256=None)) == []


def test_rtx_pull_refresh_uses_configurable_hub_tool(tmp_path, monkeypatch):
    import argparse, stat

    home = tmp_path / 'home'
    state = home / '.local/state/ot-auto-export'
    state.mkdir(parents=True)
    pend = state / 'pending_rtx.json'
    unit = dict(key='k1', die='s81', unit='u1', record='r' * 64, mode='host', lec=None)
    pend.write_text(json.dumps([unit]))
    fake_ssh = tmp_path / 'fakessh'
    fake_ssh.write_text('#!/bin/bash\nshift\ncd "$HOME"\nexec bash -c "$1"\n')
    fake_ssh.chmod(fake_ssh.stat().st_mode | stat.S_IEXEC)
    seen = tmp_path / 'seen.json'
    tool = tmp_path / 'fake_tool.py'
    tool.write_text('import sys, json, pathlib\n'
                    'assert sys.argv[1] == "refresh-pending-lec"\n'
                    'pathlib.Path(%r).write_text(sys.stdin.read())\n'
                    'p = pathlib.Path(%r); d = json.loads(p.read_text()); d[0]["lec"] = dict(identity="sha256"); p.write_text(json.dumps(d))\n'
                    'print(1)\n' % (str(seen), str(pend)))
    monkeypatch.setenv('HOME', str(home))
    monkeypatch.setenv('OT_AUTO_EXPORT_HUB_TOOL', str(tool))
    monkeypatch.setattr(AE, 'SSH', [str(fake_ssh), '-o', 'x'][:1])
    monkeypatch.setattr(AE, 'RTX_ROOT', str(tmp_path / 'rtx'))
    args = argparse.Namespace(hub='hub', refresh_lec_only=True, record=None)
    assert AE.rtx_pull(args) == 0
    assert json.loads(seen.read_text()) == ['k1']
    assert json.loads(pend.read_text())[0]['lec'] == dict(identity='sha256')


def test_r_minimal_refuses_internal_hold_setup_and_drc_but_not_port_only_hold(tmp_path, monkeypatch):
    """SHARED-GATES 11-29 (2.25): FF in an INDEX row is hold_ff.wns_ps (hold at FF).  Internal hold < 0, TT < -42, DRC != 0 are never exported
    as signed; a negative figure the record itself marks port-only + PASS (sle_su_l0 cl086d85ba -99.22, sle_fe_v3 -114.12) is R-MINIMAL."""
    def r(ff=0.0, tt=10.0, drc=0, hf=None):
        d = rec()
        d['checks'] = dict(setup_tt=dict(wns_ps=tt), hold_ff=dict(wns_ps=ff, **(hf or {})), drc=dict(count=drc))
        return d
    assert AE.r_minimal_pass(r())
    assert not AE.r_minimal_pass(r(ff=-0.5))                                        # internal hold miss
    assert not AE.r_minimal_pass(r(ff=-99.22, hf=dict(verdict='FAIL', port_only_needs_parent=True)))
    assert not AE.r_minimal_pass(r(ff=-99.22, hf=dict(verdict='PASS')))             # PASS without the port-only mark
    assert AE.r_minimal_pass(r(ff=-99.22, hf=dict(verdict='PASS', port_only_needs_parent=True)))
    assert not AE.r_minimal_pass(r(tt=-42.5)) and AE.r_minimal_pass(r(tt=-42.0))
    assert not AE.r_minimal_pass(r(drc=3))
    so = tmp_path / 'signoff.json'
    so.write_text(json.dumps(r(ff=-3.0)))
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(tmp_path / 'sp'))
    assert AE.enqueue(str(so), die='s81') is None                                   # the hook spools nothing
    env = dict(os.environ, HOME=str(tmp_path / 'home'))
    spool = tmp_path / 'home' / AE.SPOOL_REL
    spool.mkdir(parents=True)
    (spool / 'x.json').write_text(json.dumps(dict(signoff=str(so))))
    out = subprocess.run([sys.executable, '-I', '-', 'spool', '{}'], input=AE.PROBE, text=True, capture_output=True, env=env, check=True).stdout
    row = [json.loads(l) for l in out.splitlines() if l.startswith('{')][0]
    assert 'R-MINIMAL measured' in row['err'] and 'FF hold' in row['err']           # the remote unit() refuses it too
    assert 'port starts only' not in str(AE.ff_text(dict(ff=1.0))) and 'input-port' in AE.ff_text(dict(ff=-99.22))


def test_spool_read_has_its_own_short_limit(monkeypatch):
    """12-08: a saturated host must not hold every other host's records for the scan probe limit"""
    seen = {}

    def fake(host, mode, arg, timeout=1800):
        seen[(host, mode)] = timeout
        if host == 'slow':
            raise subprocess.TimeoutExpired('ssh', timeout)
        return [dict(signoff='/x/signoff.json')]

    monkeypatch.setattr(AE, 'probe', fake)
    got = AE.collect(['slow', 'fast'], scan=False)
    assert [u['host'] for u in got] == ['fast']
    assert seen[('slow', 'spool')] == AE.SPOOL_PROBE_S <= 600


def _pending(tmp_path, monkeypatch):
    import signoff as SO
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(tmp_path / 'sp'))
    for k in ('DIE', 'ELEMENT', 'KIND'):
        monkeypatch.delenv('OT_EXPORT_' + k, raising=False)
    so = tmp_path / 'signoff.json'
    so.write_text(json.dumps(rec()))
    p = Path(SO.auto_export_enqueue(so, rec()))
    return so, p


def test_pending_hook_uses_later_explicit_hints_and_keeps_them(tmp_path, monkeypatch):
    import signoff as SO
    so, p = _pending(tmp_path, monkeypatch)
    assert not json.loads(p.read_text())['die']
    assert AE.enqueue(so, die='qwen_compute', element='slw_su', kind='t', supersede_die='s81_head') == str(p)
    before = json.loads(p.read_text())
    assert (before['die'], before['element'], before['kind']) == ('qwen_compute', 'slw_su', 't')
    assert SO.auto_export_enqueue(so, rec()) == str(p)
    assert json.loads(p.read_text()) == before


def test_pending_partial_hints_compose_and_latest_value_wins(tmp_path, monkeypatch):
    so, p = _pending(tmp_path, monkeypatch)
    AE.enqueue(so, die='s81_head', element='dp_hd_ctl_n', kind='t')
    AE.enqueue(so, element='hd_ctl_n')
    AE.enqueue(so)
    row = json.loads(p.read_text())
    assert (row['die'], row['element'], row['kind']) == ('s81_head', 'hd_ctl_n', 't')


def test_pending_cannot_inherit_a_different_record(tmp_path, monkeypatch):
    so, p = _pending(tmp_path, monkeypatch)
    original = json.loads(p.read_text())
    wrong = dict(original, die='s81', record=original['record'][:16] + 'a' * 48)
    p.write_text(json.dumps(wrong))
    import pytest
    with pytest.raises(ValueError, match='record'):
        AE.enqueue(so, element='hd_ctl_n')
    assert json.loads(p.read_text()) == wrong


def test_pending_supersede_operations_stay_exclusive(tmp_path, monkeypatch):
    so, p = _pending(tmp_path, monkeypatch)
    AE.enqueue(so, die='qwen_compute', supersede_die='s81_head')
    AE.enqueue(so, regate_supersede=True)
    row = json.loads(p.read_text())
    assert row['die'] == 'qwen_compute' and row['regate_supersede'] and 'supersede_die' not in row


def test_pending_plain_refresh_keeps_supersede_flags(tmp_path, monkeypatch):
    so, p = _pending(tmp_path, monkeypatch)
    for flag, value in [('supersede_die', 's81_head'), ('regate_supersede', True)]:
        AE.enqueue(so, **{flag: value})
        AE.enqueue(so)
        assert json.loads(p.read_text())[flag] == value


def test_pending_refresh_keeps_original_queue_priority(tmp_path, monkeypatch):
    so, p = _pending(tmp_path, monkeypatch)
    queued = '2000-01-01T12:00:00+0000'
    p.write_text(json.dumps(dict(json.loads(p.read_text()), queued=queued)))
    AE.enqueue(so, element='hd_ctl_n')
    assert json.loads(p.read_text())['queued'] == queued


def test_pending_hook_rejects_mismatched_full_record(tmp_path, monkeypatch, capsys):
    import signoff as SO
    so, p = _pending(tmp_path, monkeypatch)
    row = json.loads(p.read_text())
    row['record'] = row['record'][:16] + '0' * 48
    p.write_text(json.dumps(row))
    # The hook catches the mismatch so signoff itself can still succeed.
    assert SO.auto_export_enqueue(so, rec()) is None
    assert 'AUTO_EXPORT not queued: pending spool record differs' in capsys.readouterr().out
    assert json.loads(p.read_text()) == row


def _local_spool_probe(home):
    def run(host, mode, arg):
        r = subprocess.run([sys.executable, '-I', '-', mode, json.dumps(arg)], input=AE.PROBE,
                           text=True, env=dict(os.environ, HOME=str(home)), capture_output=True, check=True)
        return [json.loads(line) for line in r.stdout.splitlines() if line.startswith('{')]
    return run


def test_spool_cleanup_keeps_correction_until_fresh_probe(tmp_path, monkeypatch):
    spool = tmp_path / AE.SPOOL_REL
    so = tmp_path / 'signoff.json'
    so.write_text(json.dumps(rec()))
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(spool))
    monkeypatch.setattr(AE, 'export_hold', lambda: [])

    local_probe = _local_spool_probe(tmp_path)
    monkeypatch.setattr(AE, 'probe', local_probe)
    for aside in (False, True):
        p = Path(AE.enqueue(so))
        ledger = dict(units={'host:db': {'state': 'done'}})

        def snapshot():
            u, = local_probe('host', 'spool', {})
            # Use explicit paths so the pytest temp dir cannot trigger the canary rule.
            return dict(u, host='host', via='spool', odb='db',
                        signoff='/flow-canary/signoff.json' if aside else '/work/signoff.json')

        stale = snapshot()
        AE.enqueue(so, element='corrected')
        corrected = p.read_bytes()
        AE.apply_spool_triage(ledger, [stale], rows=None)
        assert p.read_bytes() == corrected
        assert not (spool / 'failed' / p.name).exists()
        AE.apply_spool_triage(ledger, [snapshot()], rows=None)
        assert not p.exists()
        if aside:
            assert (spool / 'failed' / p.name).read_bytes() == corrected


def test_rmspool_checks_content_after_taking_writer_lock(tmp_path, monkeypatch):
    import fcntl
    spool = tmp_path / AE.SPOOL_REL
    spool.mkdir(parents=True)
    p = spool / ('a' * 16 + '.json')
    p.write_bytes(b'{"element":"old"}')
    arg = dict(files=[p.name], expected={p.name: hashlib.sha256(p.read_bytes()).hexdigest()})
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setattr(sys, 'argv', ['-', 'rmspool', json.dumps(arg)])
    flock = fcntl.flock

    def acquire(fd, mode):
        # Simulate the last writer completing while the drain waits for it.
        assert os.path.samestat(os.fstat(fd), spool.stat()) and mode == fcntl.LOCK_EX
        p.write_bytes(b'{"element":"new"}')
        return flock(fd, mode)

    monkeypatch.setattr(fcntl, 'flock', acquire)
    exec(AE.PROBE, {})
    assert p.read_bytes() == b'{"element":"new"}'


def test_finish_cleans_only_the_verified_snapshot(tmp_path, monkeypatch):
    spool = tmp_path / AE.SPOOL_REL
    spool.mkdir(parents=True)
    p = spool / ('b' * 16 + '.json')
    p.write_bytes(b'{"element":"new"}')
    digest = hashlib.sha256(p.read_bytes()).hexdigest()
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    monkeypatch.setattr(AE, 'append_agi_index', lambda *a: True)
    monkeypatch.setattr(AE, 'index_row', lambda u: '')
    for name in ('post', 'queue_view_packs', 'save_ledger'):
        monkeypatch.setattr(AE, name, lambda *a: None)

    local_probe = _local_spool_probe(tmp_path)
    monkeypatch.setattr(AE, 'probe', local_probe)
    for snapshot in (None, 'a' * 64, digest):
        unit = dict(state='meta', spool=p.name, via='spool', host='host', die='s81', element='x',
                    unit='x', signoff='/work/signoff.json', record='b' * 64, odb_sha='abcd')
        if snapshot:
            unit['spool_sha'] = snapshot
        (tmp_path / 'rtx_done.jsonl').write_text(json.dumps(dict(key='db', ok=True)) + '\n')
        AE.finish(dict(units={'db': unit}), set())
        assert unit['state'] == 'done'
        assert p.exists() == (snapshot != digest)


def test_cleanup_spool_bounds_ssh_arguments_across_batches(monkeypatch):
    import shlex
    names = [f'{n:016x}.json' for n in range(1200)]
    units = [dict(host='h', spool=f, spool_sha='a' * 64) for f in names]
    units.append(dict(host='h', spool=names[0], spool_sha='b' * 64))
    for mode in ('rmspool', 'asidespool'):
        seen = []

        def probe(host, operation, arg):
            assert host == 'h' and operation == mode
            assert len(shlex.quote(json.dumps(arg)).encode()) <= 96 * 1024
            batch = arg['files'] if mode == 'rmspool' else [f for f, _ in arg['items']]
            assert set(batch) == set(arg['expected'])
            for f in batch:
                assert arg['expected'][f] == (None if f == names[0] else 'a' * 64)
            seen.extend(batch)
            return [dict(changed=[f for f in batch if arg['expected'][f]])]

        monkeypatch.setattr(AE, 'probe', probe)
        kwargs = dict(files=names) if mode == 'rmspool' else dict(items=[(f, "can't export " * 35) for f in names])
        assert AE.cleanup_spool('h', units, **kwargs) == set(names[1:])
        assert seen == names
