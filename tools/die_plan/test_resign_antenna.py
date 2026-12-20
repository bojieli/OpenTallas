"""Opt-in re-sign replay uses the native route guard plus a pinned full session."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resign
import route_bind as rb


@pytest.fixture
def replay(tmp_path):
    odb = tmp_path / '6_final.odb'
    odb.write_bytes(b'actual DB')
    db = resign.sha256(odb)
    report = tmp_path / 'raw.rpt'
    report.write_text('')
    full = tmp_path / 'check.log'
    full.write_text('OpenROAD 26Q3\n' + ('x' * rb.LOG_TAIL) +
                    '\n[INFO DRT-0199] Number of violations = 0\n'
                    '[INFO ANT-0002] Found 0 net violations.\n[INFO ANT-0001] Found 0 pin violations.\n'
                    'OT_ANT_NETS 0\nOT_CHECK_DONE\n')
    rb.router_receipt(odb, report, 'route_bind check-only', full, obstructions=0, open_nets=0, nets_checked=12)
    route = tmp_path / rb.RECEIPT
    ev = rb.receipts(tmp_path)[0]['evidence']
    binding = dict(state='BOUND-RECEIPT', odb_sha256=db, evidence=ev, receipt=dict(evidence=ev, kind='router', drc=0), drc=0)
    parent = tmp_path / 'signoff.json'
    parent.write_text(json.dumps(dict(verdict='SIGNED', inputs=dict(odb_sha256=db),
                                     route=dict(antenna_nets=0, drc=0, binding=binding),
                                     checks=dict(antenna=dict(verdict='PASS', count=0), drc=dict(verdict='PASS', count=0, odb_sha256=db)))))
    tools = Path(rb.__file__).parent
    repo = tmp_path / 'manifest.json'
    files = {'tools/die_plan/' + Path(m.__file__).name: resign.sha256(m.__file__) for m in (rb, rb.G, rb.RULE, rb.RP, rb.PED)}
    files['tools/die_plan/signoff.py'] = resign.sha256(tools / 'signoff.py')
    repo.write_text(json.dumps(dict(schema=resign.MANIFEST_SCHEMA, commit='a'*40, tag='flow-20261210-ei-head', files=files)))
    return SimpleNamespace(auto=True, no_db_hash=False, kit=tmp_path, run_dir=tmp_path, routed_db=odb, source_record=parent, tools=tools,
                           tag='flow-20261210-ei-head', repo=repo,
                           bound_antenna=[resign.sha256(parent), resign.sha256(route), full, resign.sha256(full)])


def test_antenna_record_exposes_only_the_measured_count(replay):
    rec = resign.antenna_record(replay)
    assert rec['antenna_nets'] == 0 and rec['odb_sha256'] == resign.sha256(replay.routed_db)
    assert not rec.keys() & {'drc', 'drc_errors', 'route_drc'}
    assert rec['source_record_sha256'] == replay.bound_antenna[0]


@pytest.mark.parametrize('what', ['odb', 'report', 'tail', 'parent', 'receipt', 'missing', 'truncated', 'verifier',
                                  'no_hash', 'ambiguous', 'non_native', 'moved', 'net', 'pin', 'buried', 'error'])
def test_reject_antenna_replay(replay, what):
    a = replay
    base = a.routed_db.parent
    log = a.bound_antenna[2]
    if what == 'odb':
        a.routed_db.write_bytes(b'other DB')
    elif what == 'report':
        next(base.glob('*.drc.rpt')).write_text('tampered')
    elif what == 'tail':
        next(base.glob('*.router.log')).write_text('tampered')
    elif what == 'parent':
        a.source_record.write_text('{}')
    elif what == 'receipt':
        (base / rb.RECEIPT).write_text('{}')
    elif what == 'missing':
        log.unlink()
    elif what == 'verifier':
        m = resign.load(a.repo)
        m['files']['tools/die_plan/route_bind.py'] = '0' * 64
        a.repo.write_text(json.dumps(m))
    elif what == 'no_hash':
        a.no_db_hash = True
    elif what in ('ambiguous', 'non_native'):
        path = base / rb.RECEIPT
        m = resign.load(path)
        if what == 'ambiguous':
            m['entries'] *= 2
        else:
            m['entries'][0]['written_by'] = 'someone'
        path.write_text(json.dumps(m))
        a.bound_antenna[1] = resign.sha256(path)
    elif what == 'moved':
        m = resign.load(a.source_record)
        m['route']['binding']['evidence']['log_sha256'] = '0' * 64
        a.source_record.write_text(json.dumps(m))
        a.bound_antenna[0] = resign.sha256(a.source_record)
    else:
        extra = {'net': '[INFO ANT-0002] Found 1 net violations.', 'pin': '[INFO ANT-0001] Found 2 pin violations.',
                 'buried': 'Found 1 pin violation.', 'error': '[ERROR ANT-0003] failed', 'truncated': ''}[what]
        log.write_bytes(rb.log_tail(log) if what == 'truncated' else
                        log.read_bytes().replace(b'26Q3', b'26Q3\n' + extra.encode()))
        a.bound_antenna[3] = resign.sha256(log)
    with pytest.raises(resign.ResignError):
        resign.antenna_record(a)


@pytest.mark.parametrize('field', ['antenna_nets', 'drc'])
@pytest.mark.parametrize('value', [None, False, 1, 0.0, '0'])
def test_conflicting_or_malformed_gate(replay, field, value):
    rec = resign.load(replay.source_record)
    rec['route'][field] = value
    with pytest.raises(resign.ResignError):
        resign.check_antenna_binding(rec, rec['inputs']['odb_sha256'], rec['route']['binding']['evidence'])


@pytest.mark.parametrize('change', [None, 'db', 'record', 'source', 'signed', 'receipt_count', 'no_consume'])
def test_automatic_replay_checks_outputs_before_provenance(replay, monkeypatch, change):
    a = replay
    files = resign.load(a.repo)
    for f in resign.TOOLS:
        files['files']['tools/die_plan/' + f] = resign.sha256(a.tools / f)
    clock = a.tools.parents[1] / 'physical/common_flow/clock_family.tcl'
    files['files']['physical/common_flow/clock_family.tcl'] = resign.sha256(clock)
    a.repo.write_text(json.dumps(files))
    kit = a.routed_db.parent
    out = kit / 'fresh'
    net = kit / '6_final.v'
    net.write_text('module x; endmodule')
    argv = ['run', '--kit', kit, '--tag', a.tag, '--repo', a.repo, '--tools', a.tools, '--build-commit', 'b' * 40,
            '--auto', '--out', out, '--run-dir', kit, '--routed-db', a.routed_db, '--source-record', a.source_record,
            '--lec-netlist', net, '--bound-antenna', *a.bound_antenna]
    argv = list(map(str, argv))
    assert resign.main(argv + ['--dry-run']) == 0
    assert not (out / 'antenna.json').exists()

    def fake_call(cmd, env, **kwargs):
        assert env['OT_AUTO_EXPORT'] == '0'
        if '--record' in cmd:
            record = Path(cmd[cmd.index('--record') + 1])
            assert resign.load(record)['antenna_nets'] == 0 and 'drc' not in resign.load(record)
            so = resign.load(a.source_record)
            so['inputs'].update(odb=str(a.routed_db), record=str(record))
            so['route']['antenna_source'] = 'record:antenna_nets'
            for gate in resign.REQUIRED_GATES:
                so['checks'].setdefault(gate, dict(verdict='PASS'))
            if change == 'no_consume':
                del so['inputs']['record']
            if change == 'receipt_count':
                so['route']['binding']['receipt']['antenna'] = 1
            (out / 'signoff').mkdir()
            (out / 'signoff/signoff.json').write_text(json.dumps(so))
        else:
            (out / 'lec').mkdir()
            (out / 'lec/lec.json').write_text(json.dumps(dict(verdict='EQUIVALENT', superset_vec=dict(all_shown=True))))
            if change == 'signed':
                with (out / 'signoff/signoff.json').open('a') as f:
                    f.write(' ')
            if change in ('db', 'record', 'source'):
                {'db': a.routed_db, 'record': out / 'antenna.json', 'source': a.source_record}[change].write_text('{}')
        return 0

    monkeypatch.setattr(resign.subprocess, 'call', fake_call)
    assert resign.main(argv) == int(bool(change))
    prov = out / 'PROVENANCE.json'
    assert prov.exists() == (not change)
    if not change:
        assert resign.load(prov)['bound_antenna'] == resign.load(out / 'antenna.json')


@pytest.mark.parametrize('value', [3, -1, 0.5, False, None, '0', [], {}])
def test_native_antenna_without_drc_cannot_be_overwritten(tmp_path, value):
    import signoff

    base = tmp_path / 'results/asap7/tiny/base'
    base.mkdir(parents=True)
    a = replay.__wrapped__(base)
    metrics = tmp_path / 'logs/asap7/tiny/base/5_2_route.json'
    metrics.parent.mkdir(parents=True)
    metrics.write_text(json.dumps({'detailedroute__antenna__violating__nets': value}))
    disc = signoff.discover(signoff.find_base(tmp_path), kit=tmp_path)
    if value == 3:
        assert signoff.route_counts(disc)['antenna_nets'] == 3
    with pytest.raises(resign.ResignError, match='native antenna'):
        resign.antenna_record(a)


def test_native_zero_metric_and_metric_drift(tmp_path):
    import signoff

    base = tmp_path / 'results/asap7/tiny/base'
    base.mkdir(parents=True)
    a = replay.__wrapped__(base)
    metrics = tmp_path / 'logs/asap7/tiny/base/5_2_route.json'
    metrics.parent.mkdir(parents=True)
    key = 'detailedroute__antenna__violating__nets'
    metrics.write_text(json.dumps({key: 0}))
    witness = resign.antenna_record(a)
    record = tmp_path / 'antenna.json'
    record.write_text(json.dumps(witness))
    disc = signoff.discover(signoff.find_base(tmp_path), kit=tmp_path, record=record)
    assert signoff.route_counts(disc)['antenna_nets'] == 0
    assert witness['route_metrics_sha256'] == resign.sha256(metrics)
    for malformed in ('[]', '{', '{"%s":1,"%s":0}' % (key, key), json.dumps({key: 1}),
                      json.dumps({key: 0, 'detailedroute__antenna__violating__pins': 1}),
                      json.dumps({key: 0, 'detailedroute__route__drc_errors': 1})):
        metrics.write_text(malformed)
        with pytest.raises(resign.ResignError):
            resign.antenna_record(a)
    metrics.unlink()
    assert resign.antenna_record(a) != witness


@pytest.mark.parametrize('use_target', [False, True])
def test_odb_symlink_cannot_hide_orfs_metrics(tmp_path, use_target):
    import signoff

    source = tmp_path / 'source'
    source.mkdir()
    a = replay.__wrapped__(source)
    base = tmp_path / 'results/asap7/tiny/base'
    base.mkdir(parents=True)
    for p in source.iterdir():
        (base / p.name).symlink_to(p)
    a.run_dir = tmp_path
    if not use_target:
        a.routed_db = base / '6_final.odb'
    path = tmp_path / 'logs/asap7/tiny/base/5_2_route.json'
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({'detailedroute__antenna__violating__nets': 3}))
    assert signoff.route_counts(signoff.discover(signoff.find_base(tmp_path)))['antenna_nets'] == 3
    with pytest.raises(resign.ResignError, match='discovery'):
        resign.antenna_record(a)
