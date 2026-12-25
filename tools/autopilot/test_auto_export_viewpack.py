"""AUTO-EXPORT step 5 (EXPLORER-STORE-R1): every exported sign-off is queued for its routed-layout pack, cut on its build host
under ot-run and published to the explorer store; at most VIEWPACK_PER_HOST cuts per host; failures retried once."""
import hashlib, json, os, subprocess, sys, threading, time

import pytest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE  # noqa: E402


def unit(el, host='epyc9', die='s81', kind='t', sha='a' * 64):
    return dict(die=die, element=el, kind=kind, host=host, odb='/srv/x/%s/6_final.odb' % el, odb_size=2_000_000_000, odb_sha=sha)


def test_node_id_matches_explorer_scheme():
    assert AE.view_pack_node(unit('col_h9__cl1')) == 's81.t.col_h9__cl1'
    assert AE.view_pack_node(unit('ot_core', kind='c')) == 's81.c.ot_core'
    assert AE.view_pack_node(unit('col_h9__cl1__a2_0130')) == 's81.t.col_h9__cl1'   # a re-sign is the same node


def test_queue_pending_and_retry(tmp_path):
    st = str(tmp_path)
    assert AE.queue_view_packs([unit('a', sha='1' * 64), unit('b', sha='2' * 64), dict(die='s81')], st) == 2
    assert sorted(j['node'] for j in AE.view_pack_pending(st)) == ['s81.t.a', 's81.t.b']
    with open(os.path.join(st, 'viewpack_done.jsonl'), 'a') as f:
        f.write(json.dumps(dict(node='s81.t.a', sha='1' * 64, ok=True)) + '\n')
        f.write(json.dumps(dict(node='s81.t.b', sha='2' * 64, ok=False)) + '\n')
    assert [j['node'] for j in AE.view_pack_pending(st)] == ['s81.t.b']          # one failure: retried
    with open(os.path.join(st, 'viewpack_done.jsonl'), 'a') as f:
        f.write(json.dumps(dict(node='s81.t.b', sha='2' * 64, ok=False)) + '\n')
    assert AE.view_pack_pending(st) == []                                          # two failures: left for the backfill
    AE.queue_view_packs([unit('a', sha='3' * 64)], st)                             # a newer record of a published node: cut again
    assert [j['sha'] for j in AE.view_pack_pending(st)] == ['3' * 64]


def test_cut_and_publish_commands():
    j = dict(node='s81.t.a', host='epyc9', odb='/srv/x/a b/6_final.odb', size=2_000_000_000, label='epyc9:/srv/x/a b/6_final.odb')
    run, pub, w, inc = AE.view_pack_cmds(j)
    assert os.path.basename(run[0]) == 'ot-run' and run[1:4] == ['--hosts', 'epyc9', '--dir'] and run[run.index('--mem') + 1] == '48'
    assert '--no-spill' in run
    assert [run[i + 1] for i, word in enumerate(run) if word == '--stage'] == [AE.VP_CODE, j['odb']]
    assert run[-3:-1] == ['bash', '-c'] and 'design_export.py cut --node s81.t.a' in run[-1] and "'/srv/x/a b/6_final.odb'" in run[-1]
    assert '--drop-raw' in run[-1] and '--no-timing' in run[-1]
    assert 'design_export.py publish --node s81.t.a' in pub and '$LV_STORE' in pub and inc.endswith('/incoming/s81.t.a')


def test_worker_caps_cuts_per_host(tmp_path):
    st = str(tmp_path)
    AE.queue_view_packs([unit('e%d' % i, host='epyc9', sha=str(i) * 64) for i in range(5)] + [unit('f', host='epyc7', sha='f' * 64)], st)
    live, peak, lk = {}, {}, threading.Lock()

    def one(j):
        with lk:
            live[j['host']] = live.get(j['host'], 0) + 1; peak[j['host']] = max(peak.get(j['host'], 0), live[j['host']])
        time.sleep(0.05)
        with lk:
            live[j['host']] -= 1
        return (j['node'] != 's81.t.e3'), 'published' if j['node'] != 's81.t.e3' else 'cut rc 1'
    assert AE.view_packs(state=st, one=one) == 0
    assert peak['epyc9'] == AE.VIEWPACK_PER_HOST and peak['epyc7'] == 1
    rows = [json.loads(l) for l in open(os.path.join(st, 'viewpack_done.jsonl'))]
    assert len(rows) == 6 and [r['node'] for r in rows if not r['ok']] == ['s81.t.e3']
    assert [j['node'] for j in AE.view_pack_pending(st)] == ['s81.t.e3']


def test_detached_worker_off_under_pytest():
    assert AE.start_view_packs() is None


def test_hub_environment_failure_is_not_a_try(tmp_path):
    st = str(tmp_path)
    AE.queue_view_packs([unit('g', sha='9' * 64)], st)
    with open(os.path.join(st, 'viewpack_done.jsonl'), 'a') as f:
        for _ in range(3):
            f.write(json.dumps(dict(node='s81.t.g', sha='9' * 64, ok=False, msg="FileNotFoundError: [Errno 2] No such file or directory: 'ot-run'")) + '\n')
    assert [j['node'] for j in AE.view_pack_pending(st)] == ['s81.t.g']


def test_older_record_is_never_published_over_a_newer_one(tmp_path):
    st = str(tmp_path)
    AE.queue_view_packs([unit('n', sha='1' * 64)], st)
    AE.queue_view_packs([unit('n', sha='2' * 64)], st)
    assert [j['sha'] for j in AE.view_pack_pending(st)] == ['2' * 64]
    with open(os.path.join(st, 'viewpack_done.jsonl'), 'a') as f:
        f.write(json.dumps(dict(node='s81.t.n', sha='2' * 64, ok=True)) + '\n')
    assert AE.view_pack_pending(st) == []


def test_drain_kicks_pending_jobs_only_when_no_worker_runs(tmp_path, monkeypatch):
    import fcntl
    st = str(tmp_path)
    started = []
    monkeypatch.setattr(AE, 'start_view_packs', lambda: started.append(1))
    AE.kick_view_packs(st)
    assert not started                                   # nothing pending
    AE.queue_view_packs([unit('k', sha='7' * 64)], st)
    with open(os.path.join(st, 'viewpack.lock'), 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        AE.kick_view_packs(st)
        assert not started                               # a worker holds the lock
    AE.kick_view_packs(st)
    assert started == [1]


def test_newer_store_pack_wins_over_an_old_backlog_job():
    idx = json.dumps(dict(updated='2026-11-30T09:00:00+0000'))
    assert AE.newer_pack(idx, '2026-11-23T15:15:15-0800')
    assert not AE.newer_pack(idx, '2026-11-30T03:55:28-0800')    # queued 11:55 UTC, after the pack
    assert not AE.newer_pack('', '2026-11-23T15:15:15-0800')


def archive_row(j, path, split=False):
    die, kind, name = j['node'].split('.', 2)
    return [die, name, kind, 'record', '' if split else str(path), '', str(j['size']), j['sha'],
            '', str(path.with_name('signoff.json'))]


def test_archived_view_source_requires_exact_index_identity(tmp_path, monkeypatch):
    archive = tmp_path / 'archive'
    monkeypatch.setattr(AE, 'AGI_ROOT', str(archive))
    j = dict(node='s81.t.example', sha='b' * 64, size=64)
    db = archive / 's81' / 'example__ax_bbbbbbbbbb' / '6_final.odb'
    row = archive_row(j, db, split=True)
    wrong_sha = row.copy()
    wrong_sha[7] = 'c' * 64
    wrong_size = row.copy()
    wrong_size[6] = '65'
    wrong_kind = row.copy()
    wrong_kind[2] = 'c'
    escaped = archive_row(j, archive / 's81' / '..' / '6_final.odb')
    assert AE.view_pack_archive_candidates(j, [wrong_sha, wrong_size, wrong_kind, escaped]) == []
    assert AE.view_pack_archive_candidates(j, [row, archive_row(j, db)]) == [str(db)]


def test_archive_staging_checks_received_bytes_and_keeps_existing_input(tmp_path, monkeypatch):
    archive, runtime = tmp_path / 'archive', tmp_path / 'runtime'
    db = archive / 's81' / 'example__ax' / '6_final.odb'
    db.parent.mkdir(parents=True)
    payload = b'exact native odb'
    db.write_bytes(payload)
    j = dict(node='s81.t.example', host='epyc7', size=len(payload), sha=hashlib.sha256(payload).hexdigest())
    monkeypatch.setattr(AE, 'AGI_ROOT', str(archive))
    monkeypatch.setattr(AE, 'VP_ROOT', str(runtime))
    monkeypatch.setattr(AE, 'agi_index', lambda: [archive_row(j, db, split=True)])
    monkeypatch.setattr(AE, 'AGI', ['bash', '-c'])
    fake_remote = tmp_path / 'remote.py'
    fake_remote.write_text('import os,sys\nos.execvp("bash", ["bash", "-c", sys.argv[2]])\n')
    monkeypatch.setattr(AE, 'SSH', [sys.executable, str(fake_remote)])
    staged = AE.stage_view_pack_archive(j)
    assert staged['label'] == 'AGIdock:' + str(db)
    assert staged['host'] == j['host'] and staged['sha'] == j['sha']
    assert Path(staged['odb']).read_bytes() == payload
    db.write_bytes(b'x' * len(payload))
    with pytest.raises(RuntimeError, match='staging/hash check failed'):
        AE.stage_view_pack_archive(j)
    assert Path(staged['odb']).read_bytes() == payload
    assert not list((runtime / 'tmp' / 'archive' / j['sha']).glob('.odb.*'))


def test_old_missing_live_source_failures_can_reach_archive_fallback(tmp_path):
    AE.queue_view_packs([unit('archive_needed')], str(tmp_path))
    failures = [
        dict(node='s81.t.archive_needed', sha='a' * 64, ok=False,
             msg='cut rc 78: /work/6_final.odb exists on none of the candidate hosts (epyc7)')
    ] * 2
    (tmp_path / 'viewpack_done.jsonl').write_text(''.join(json.dumps(d) + '\n' for d in failures))
    assert [j['node'] for j in AE.view_pack_pending(str(tmp_path))] == ['s81.t.archive_needed']


def test_archive_retry_uses_its_own_paths_and_preserves_newer_pack(monkeypatch):
    j = dict(node='s81.t.example', host='epyc7', odb='/live/6_final.odb', size=64, sha='a' * 64, label='epyc7:/live/6_final.odb')
    archived = dict(j, odb='/archive-staged/6_final.odb', label='AGIdock:/archive/native/6_final.odb',
                    archive_odb='/archive/native/6_final.odb')
    monkeypatch.setattr(AE, 'ensure_vp_runtime', lambda host: None)
    monkeypatch.setattr(AE, 'stage_view_pack_archive', lambda job: archived)
    newer = iter([False, True])
    monkeypatch.setattr(AE, 'store_has_newer_pack', lambda job: next(newer))
    calls = []

    def run(args, **kwargs):
        calls.append(args)
        if len(calls) == 1:
            return subprocess.CompletedProcess(args, 78, '', '/live/6_final.odb exists on none of the candidate hosts (epyc7)')
        return subprocess.CompletedProcess(args, 0, '', '')

    monkeypatch.setattr(AE.subprocess, 'run', run)
    assert AE.view_pack_one(j)[0]
    assert len(calls) == 2                      # newer publication leaves the existing store untouched
    assert '/archive-staged/6_final.odb' in calls[1]
    _, publish, work, incoming = AE.view_pack_cmds(archived)
    assert '--preserve-existing' in publish
    assert j['sha'] in work and j['sha'] in incoming
