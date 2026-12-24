"""TOOLFIX 12-24 (COORD): the spool pass is independent of the host scan.
 - `drain --spool-only` takes drain.lock only, `scan` takes scan.lock only: a scan holding its lock (or timing out) never delays a spooled record;
 - die names are aliased at ENQUEUE time (QC -> qwen_compute, HEAD, KV, S81), an unknown die is refused there with exit 2 naming the accepted names;
 - a record that fails to export stays spooled; exit code of the pass: 0 = ran (per-record failures logged), 3 = the pass itself raised.
Real code paths: enqueue/main/scan_pass/drain run against temp dirs; the hosts are a stub `ssh` executable (probe() really spawns it)."""
import argparse, fcntl, json, os, stat, sys, threading, time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402

FAKE_SSH = '''#!/usr/bin/env python3
import json, os, shlex, sys, time
cfg = json.load(open(os.environ["FAKE_CFG"]))
toks = shlex.split(sys.argv[-1])          # timeout N python3 -I - <mode> <json>
mode, arg = toks[5], json.loads(toks[6])
sys.stdin.read()
with open(cfg["log"], "a") as f:
    f.write(mode + "\\n")
if mode == "scan":
    t0 = time.time()
    while time.time() - t0 < cfg["scan_s"] and not os.path.exists(cfg["release"]):
        time.sleep(0.05)
    for u in cfg["scan"]:
        print(json.dumps(u))
elif mode == "spool":
    for u in cfg["spool"]:
        print(json.dumps(u))
elif mode == "hash":
    print(json.dumps({p: ["sha-" + p, 10, []] for p in arg["paths"]}))
'''


def unit(name, via='spool', die=None):
    return dict(host='h1', odb='/k/%s/base/6_final.odb' % name, signoff='/k/%s/signoff.json' % name, files=[['/k/%s/base' % name, '6_final.odb']],
                via=via, record='%064x' % abs(hash(name)), hint=dict(die=die, element=name, kind='t'), spool='x.json')


@pytest.fixture
def env(tmp_path, monkeypatch):
    ssh = tmp_path / 'ssh'
    ssh.write_text(FAKE_SSH)
    ssh.chmod(ssh.stat().st_mode | stat.S_IXUSR)
    cfg = dict(log=str(tmp_path / 'ssh.log'), release=str(tmp_path / 'release'), scan_s=30, scan=[], spool=[])
    cfgp = tmp_path / 'cfg.json'
    monkeypatch.setenv('FAKE_CFG', str(cfgp))
    state = tmp_path / 'state'
    state.mkdir()
    monkeypatch.setattr(AE, 'STATE', str(state))
    monkeypatch.setattr(AE, 'SSH', [str(ssh)])
    monkeypatch.setattr(AE, 'HOSTS', ('h1',))
    monkeypatch.setattr(AE, 'SPOOL_POLL_S', 0.05)
    monkeypatch.setattr(AE, 'probe_script_cached', lambda ttl=60.0: '')
    for f in ('write_guard_exported', 'kick_view_packs', 'write_guard_archived'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'signed_drc_gate', lambda *a, **k: '')
    monkeypatch.setattr(AE, 'finish', lambda L, have: None)
    monkeypatch.setattr(AE, 'agi_index', lambda: [])
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts: [])
    monkeypatch.setattr(AE, 'collect_routed', lambda L, hosts: [])
    exported = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: exported.append(u) and None)
    cleaned = []
    monkeypatch.setattr(AE, 'cleanup_spool', lambda *a, **k: cleaned.append(a))

    class E:
        pass
    e = E()
    e.tmp, e.state, e.exported, e.cleaned, e.cfg = tmp_path, state, exported, cleaned, cfg

    def write(**kw):
        cfg.update(kw)
        cfgp.write_text(json.dumps(cfg))
    e.write = write
    e.log = lambda: Path(cfg['log']).read_text().split() if Path(cfg['log']).exists() else []
    e.args = lambda **k: argparse.Namespace(**dict(dict(hosts='h1', evidence=False, scan=False, list_only=False, budget_s=60, spool_only=True), **k))
    write()
    return e


def signoff(tmp_path, name='a'):
    so = tmp_path / name / 'signoff.json'
    so.parent.mkdir(parents=True, exist_ok=True)
    so.write_text(json.dumps(dict(name='x', generated='2026-11-18T12:00:00+00:00', host=None, profile='minimal', verdict='SIGNED',
                                  inputs=dict(odb=None, kit=None), checks=dict(setup_tt=dict(wns_ps=-1.0), hold_ff=dict(wns_ps=0.0)))))
    return so


def lock_held(path):
    fd = open(path, 'a')
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return False
    except OSError:
        return True
    finally:
        fd.close()


# ---- the drain never waits for the scan ----------------------------------------------------------------------------------------
def test_spool_drain_completes_while_a_scan_holds_its_lock(env):
    env.write(spool=[unit('fresh', die='QC')], scan_s=30)
    th = threading.Thread(target=AE.scan_pass, args=(argparse.Namespace(hosts='h1'),), daemon=True)
    th.start()
    t0 = time.time()
    while not lock_held(os.path.join(env.state, 'scan.lock')) and time.time() - t0 < 5:
        time.sleep(0.02)
    assert lock_held(os.path.join(env.state, 'scan.lock')), 'the scan must be running under scan.lock'
    t1 = time.time()
    assert AE.drain(env.args()) == 0
    assert time.time() - t1 < 1.0, 'the spool drain waited for the scan'
    assert [u['element'] for u in env.exported] == ['fresh']
    assert th.is_alive(), 'the scan was still running when the drain finished'
    Path(env.cfg['release']).write_text('')
    th.join(10)
    assert not th.is_alive()


def test_scan_runs_while_the_drain_lock_is_held(env):
    fd = open(os.path.join(env.state, 'drain.lock'), 'w')
    fcntl.flock(fd, fcntl.LOCK_EX)
    Path(env.cfg['release']).write_text('')
    env.write(scan=[unit('old', 'scan')])
    t0 = time.time()
    assert AE.scan_pass(argparse.Namespace(hosts='h1')) == 0
    assert time.time() - t0 < 2
    assert len(json.loads((env.state / 'scan_candidates.json').read_text())['units']) == 1
    fd.close()


def test_a_scan_that_times_out_does_not_delay_the_drain_and_is_not_fatal(env, monkeypatch):
    monkeypatch.setattr(AE, 'SCAN_TIMEOUT_S', 1)
    env.write(spool=[unit('fresh')], scan_s=30)
    res = []
    th = threading.Thread(target=lambda: res.append(AE.scan_pass(argparse.Namespace(hosts='h1'))), daemon=True)
    th.start()
    time.sleep(0.2)
    t1 = time.time()
    assert AE.drain(env.args()) == 0
    assert time.time() - t1 < 1.0
    assert [u['element'] for u in env.exported] == ['fresh']
    th.join(15)
    assert res == [0], 'a timed-out host is logged, the scan pass still exits 0'
    assert json.loads((env.state / 'scan_candidates.json').read_text())['units'] == []


def test_spool_pass_never_scans_and_ingests_the_scan_cache(env):
    env.write(spool=[unit('fresh')], scan=[unit('old', 'scan')], scan_s=0)
    assert AE.scan_pass(argparse.Namespace(hosts='h1')) == 0
    assert env.log().count('scan') == 1
    assert AE.drain(env.args()) == 0
    assert env.log().count('scan') == 1, 'the spool pass must not scan'
    assert [(u['element'], u['via']) for u in env.exported] == [('fresh', 'spool'), ('old', 'scan')]    # spools first, then the scan result
    assert not (env.state / 'scan_candidates.json').exists()


# ---- die aliases at enqueue ---------------------------------------------------------------------------------------------------
@pytest.mark.parametrize('given,want', [('QC', 'qwen_compute'), ('qc', 'qwen_compute'), ('HEAD', 's81_head'), ('KV', 'qwen_kvsys'),
                                        ('S81', 's81'), ('HBM', 'hbm'), ('qwen_compute', 'qwen_compute'), ('s81_head', 's81_head')])
def test_enqueue_aliases_the_die(env, monkeypatch, given, want):
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(env.tmp / 'spool'))
    p = AE.enqueue(str(signoff(env.tmp)), die=given)
    assert json.loads(Path(p).read_text())['die'] == want
    assert AE.main(['enqueue', str(signoff(env.tmp)), '--die', given]) == 0
    assert json.loads(Path(p).read_text())['die'] == want


def test_unknown_die_is_refused_at_enqueue_with_the_accepted_names(env, monkeypatch, capsys):
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(env.tmp / 'spool'))
    assert AE.main(['enqueue', str(signoff(env.tmp)), '--die', 'FOO']) == 2
    out = capsys.readouterr().out
    for name in ('qwen_compute', 'qwen_kvsys', 's81_head', 's81', 'hbm', 'QC'):
        assert name in out
    assert not (env.tmp / 'spool').exists()
    monkeypatch.setenv('OT_EXPORT_DIE', 'BAR')
    assert AE.main(['enqueue', str(signoff(env.tmp))]) == 2
    assert not (env.tmp / 'spool').exists()


def test_a_record_spooled_with_QC_before_the_fix_is_exported_as_qwen_compute(env):
    env.write(spool=[unit('old_qc', die='QC')])
    assert AE.drain(env.args()) == 0
    assert [u['die'] for u in env.exported] == ['qwen_compute']


def test_an_unknown_die_in_the_spool_is_logged_and_stays_spooled(env, capsys):
    env.write(spool=[unit('bad', die='FOO')])
    assert AE.drain(env.args()) == 0
    assert env.exported == [] and env.cleaned == []
    assert 'unknown die' in capsys.readouterr().out


# ---- failures keep the record; idempotence ------------------------------------------------------------------------------------------
def test_a_failed_export_stays_spooled_and_the_pass_exits_0(env, monkeypatch, capsys):
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: 'boom')
    env.write(spool=[unit('bad', die='QC')])
    assert AE.main(['drain', '--spool-only', '--hosts', 'h1']) == 0
    L = json.loads((env.state / 'ledger.json').read_text())
    (key, ent), = L['units'].items()
    assert ent['state'] == 'err' and ent['err'] == 'boom' and ent['tries'] == 1
    assert env.cleaned == []        # the spool file is only cleaned for done units
    assert 'FAIL' in capsys.readouterr().out


def test_a_raising_pass_exits_3_and_drops_nothing(env, monkeypatch, capsys):
    def boom():
        raise RuntimeError('index down')
    monkeypatch.setattr(AE, 'agi_index', boom)
    assert AE.main(['drain', '--spool-only']) == 3
    assert 'spool drain pass failed' in capsys.readouterr().out


def test_same_record_twice_is_one_spool_file_and_one_export(env, monkeypatch):
    monkeypatch.setenv('OT_AUTO_EXPORT_SPOOL', str(env.tmp / 'spool'))
    so = signoff(env.tmp)
    p1, p2 = AE.enqueue(str(so), die='QC'), AE.enqueue(str(so), die='QC')
    assert p1 == p2 and len(list((env.tmp / 'spool').iterdir())) == 1
    env.write(spool=[unit('same', die='qwen_compute')])
    assert AE.drain(env.args()) == 0 and AE.drain(env.args()) == 0
    assert len(env.exported) == 1


# ---- COORD 12-24 (4): a record the INDEX does not name is never deleted silently as "already exported" ------------------------------
def _row(record, odb_sha='a' * 64):
    return ['qwen_compute', 'el', 't', record, '/db', '', '1', odb_sha, '', '', 'ARCHIVED-STREAM', 'src']


def test_a_signed_record_missing_from_the_index_is_set_aside_not_dropped():
    rec = 'ab' * 32
    L = dict(units={'h1:/k/x/6_final.odb': dict(state='skip', odb_sha='a' * 64)})
    cand = dict(host='h1', via='spool', spool='x.json', signoff='/k/x/signoff.json', odb='/k/x/6_final.odb', record=rec, spool_age_s=10)
    keep, aside, drop = AE.spool_triage(L, [cand], now=1.0, rows=[_row('cd' * 32)])
    assert not drop and not keep and aside['h1'][0][0] == 'x.json' and 'not in the INDEX' in aside['h1'][0][1]


def test_a_record_the_index_names_is_still_dropped():
    rec = 'ab' * 32
    L = dict(units={'h1:/k/x/6_final.odb': dict(state='skip', odb_sha='a' * 64)})
    cand = dict(host='h1', via='spool', spool='x.json', signoff='/k/x/signoff.json', odb='/k/x/6_final.odb', record=rec, spool_age_s=10)
    keep, aside, drop = AE.spool_triage(L, [cand], now=1.0, rows=[_row(rec)])
    assert drop == {'h1': ['x.json']} and not aside and not keep
