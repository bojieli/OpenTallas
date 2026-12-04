"""OWNER 11-29: every name the release counter credits is exported (viewable), whatever its verdict string; markers released by the
central hold list no longer hold a copy."""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auto_export as AE   # noqa: E402


def _kit(tmp_path, record, marker=False):
    base = tmp_path / 'claude' / 'k' / 'work' / 'base'
    base.mkdir(parents=True)
    (base / '6_final.odb').write_bytes(b'\0' * (2 << 20))
    sod = tmp_path / 'claude' / 'k' / 'signoff'
    sod.mkdir()
    record = dict(record, inputs=dict(odb=str(base / '6_final.odb')))
    (sod / 'signoff.json').write_text(json.dumps(record))
    if marker:
        (sod / 'DO_NOT_COUNT').write_text('KNOWN-DEFECT[X]: held')
    return sod / 'signoff.json'


def _probe(tmp_path, mode, arg):
    r = subprocess.run([sys.executable, '-I', '-', mode, json.dumps(arg)], input=AE.PROBE, text=True, capture_output=True,
                       env=dict(os.environ, HOME=str(tmp_path / 'home')), check=True)
    return [json.loads(x) for x in r.stdout.splitlines() if x.startswith('{')]


def _rec(tt=92.3, ff=-24.0, port=True, drc=0):
    return dict(profile='minimal', verdict='NOT SIGNED', route=dict(drc=drc),
                checks=dict(setup_tt=dict(wns_ps=tt), hold_ff=dict(wns_ps=ff, verdict='PASS', port_only_needs_parent=port)))


def test_counted_mode_exports_a_counted_record_the_scan_refuses(tmp_path):
    so = _kit(tmp_path, _rec(), marker=True)
    u, = _probe(tmp_path, 'counted', dict(paths=[str(so)]))
    assert 'err' not in u and u['verdict'] == 'NOT SIGNED' and u['lec_status'] == 'NONE' and u['tt'] == 92.3
    s, = _probe(tmp_path, 'signoff-source', dict(signoff=str(so), record=u['record'], odb_sha256='a' * 64))
    assert s['state'] == 'defect'                           # a defect marker holds an unreleased copy
    s, = _probe(tmp_path, 'signoff-source', dict(signoff=str(so), record=u['record'], odb_sha256='a' * 64, counted=True))
    assert s['state'] == 'ready'


def test_counted_mode_still_refuses_failing_numbers(tmp_path):
    for i, bad in enumerate((_rec(tt=-60), _rec(ff=-5, port=False), _rec(drc=3))):
        so = _kit(tmp_path / str(i), bad)
        u, = _probe(tmp_path, 'counted', dict(paths=[str(so)]))
        assert u['err'].startswith('R-MINIMAL measured')


def test_counted_refs_and_collect(tmp_path):
    cache = tmp_path / 'cache.json'
    cache.write_text(json.dumps(dict(plans=dict(p=dict(die='s81', pending_archive_types={
        'col': ['epyc2:/s/a/signoff.json SIGNED-NO-TAG', 'epyc7:/s/b/signoff.json SIGNED-NO-TAG']},
        pending_archive_cores={'gu': ['epyc7:/s/c/signoff.json DESIGN-MATCH']})))))
    refs = AE.counted_refs(str(cache))
    assert refs[('s81', 'col', 't')] == [('epyc2', '/s/a/signoff.json'), ('epyc7', '/s/b/signoff.json')]

    def probe(host, mode, arg):
        assert mode == 'counted'
        return [dict(signoff=p, err='signoff.json gone') if p == '/s/a/signoff.json' else dict(signoff=p, odb=p + '.odb') for p in arg['paths']]
    got = AE.collect_counted(dict(units={}), ('epyc2', 'epyc7'), refs=refs, probe_fn=probe)
    assert [(u['hint']['element'], u['signoff'], u['via'], u['counted']) for u in got] == [
        ('col', '/s/b/signoff.json', 'count', True), ('gu', '/s/c/signoff.json', 'count', True)]
    queued = dict(units={'x': dict(state='meta', die='s81', element='col')})
    assert [u['hint']['element'] for u in AE.collect_counted(queued, ('epyc2', 'epyc7'), refs=refs, probe_fn=probe)] == ['gu']


def test_release_held_follows_the_central_hold_list(tmp_path):
    tsv = tmp_path / 'dnc.tsv'
    tsv.write_text('epyc7:/k/a/signoff\tCLEARED\treleased\t2026\nepyc7:/k/b\tCLEARED\tr\t2026\nepyc7:/k/b/signoff\tHOLD\tdefect\t2026\n')
    L = dict(units={n: dict(state='meta', host='epyc7', signoff='/k/%s/signoff/signoff.json' % n) for n in 'abc'})
    assert AE.release_held(L, str(tsv)) == 1
    assert [bool(L['units'][n].get('counted')) for n in 'abc'] == [True, False, False]


def test_sealed_job_record_finds_the_database_beside_its_signoff_directory(tmp_path):
    work = tmp_path / 'claude' / 'job' / 'work'
    base = work / 'run' / 'results' / 'asap7' / 'dp_x' / 'base'
    base.mkdir(parents=True)
    (base / '6_final.odb').write_bytes(b'\0' * (2 << 20))
    os.utime(base / '6_final.odb', (1, 1))
    (work / 'signoff').mkdir()
    so = work / 'signoff' / 'signoff.json'
    so.write_text(json.dumps(dict(_rec(), inputs=dict(design='dp_x', base='/gone/base'))))
    u, = _probe(tmp_path, 'counted', dict(paths=[str(so)]))
    assert 'err' not in u and u['odb'] == str(base / '6_final.odb')
    os.utime(base / '6_final.odb', None)                    # newer than the record: not the database it signed
    os.utime(so, (1, 1))
    u, = _probe(tmp_path, 'counted', dict(paths=[str(so)]))
    assert u['err'].startswith('no routed DB')
