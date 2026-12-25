"""The free-space floor of signed_store_ingest.py: it must act INSIDE a running transfer, and a cut-off transfer must never count as archived.
Everything runs on local temp folders: 'host' and 'archive' are bash -c on this machine; no ssh, no network, no real store."""
import importlib.util, json, os, pathlib, subprocess, sys, threading, time, types

import pytest

HERE = pathlib.Path(__file__).resolve().parent
TARGET = pathlib.Path(os.environ.get('OT_INGEST_UNDER_TEST') or HERE / 'signed_store_ingest.py')
FAKE_TOOL = '''
import hashlib, json, os, sys
def unit_of(p): return os.path.dirname(p)
def unit_files(u): return [(os.path.join(u, f), os.path.getsize(os.path.join(u, f))) for f in sorted(os.listdir(u))]
if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--base') + 1] if '--base' in sys.argv else ''
    out = {}
    for p in sys.stdin.read().split('\\n'):
        if not p: continue
        q = base + p
        out[p] = [os.path.getsize(q), hashlib.sha256(open(q, 'rb').read()).hexdigest()] if os.path.isfile(q) else None
    print(json.dumps(out))
'''


@pytest.fixture
def ing(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_INGEST_MIN_FREE_GB', '100')
    monkeypatch.setenv('OT_INGEST_FREE_EVERY_S', '0.2')
    monkeypatch.setenv('OT_COORD_DIR', str(tmp_path))
    monkeypatch.delenv('OT_INGEST_SKIP_RE', raising=False)
    monkeypatch.delenv('OT_INGEST_FULL_DB', raising=False)
    rtp = types.ModuleType('release_tree_plan'); rtp.is_local_host = lambda h: True; rtp.HOSTS = ['h']; rtp.__getattr__ = lambda k: []
    ss = types.ModuleType('signed_store'); ss.ARCHIVE_ROOT = str(tmp_path / 'arch'); ss.iter_entries = lambda *a, **k: []; ss.__getattr__ = lambda k: None
    monkeypatch.setitem(sys.modules, 'release_tree_plan', rtp); monkeypatch.setitem(sys.modules, 'signed_store', ss)
    s = importlib.util.spec_from_file_location('ingest_under_test', TARGET); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    tool = tmp_path / 'tool.py'; tool.write_text(FAKE_TOOL)
    unit = tmp_path / 'src'; unit.mkdir()
    for i in range(4): (unit / ('f%d.lib' % i)).write_bytes(os.urandom(3 << 20))
    m.AGI = ['bash', '-c']; m.HOST_TOOL = str(tool); m.host_tool = lambda h: str(tool); m.LIB_ZST = False
    m.RATE = 4e6; m.T_START = time.time(); m.HARD_S = 1000
    m.t_unit = unit; m.t_todo = [str(p) for p in sorted(unit.iterdir())]
    return m


def reads(m, seq):
    """archive_free answers seq[0], seq[1], ...; the last value repeats"""
    n = [0]
    def free():
        v = seq[min(n[0], len(seq) - 1)]; n[0] += 1; return v
    m.archive_free = free
    return n


OK, LOW = 2e11, 5e10


def test_enough_space_sends_everything(ing, tmp_path):
    reads(ing, [OK]); assert ing.stream('h', str(tmp_path / 'o'), ing.t_todo) is True


@pytest.mark.parametrize('first', [LOW, None])
def test_low_or_unknown_before_the_transfer_sends_nothing(ing, tmp_path, first):
    reads(ing, [first]); assert ing.stream('h', str(tmp_path / 'o'), ing.t_todo) is False
    assert not (tmp_path / 'o').exists()


@pytest.mark.parametrize('later', [LOW, None])
def test_floor_acts_inside_the_running_transfer(ing, tmp_path, later):
    reads(ing, [OK, OK, later]); t = time.time()
    assert ing.stream('h', str(tmp_path / 'o'), ing.t_todo) is False
    assert time.time() - t < 2.0                                                     # the whole transfer takes about 3 s at this rate
    time.sleep(0.5); a = sum(p.stat().st_size for p in (tmp_path / 'o').rglob('*') if p.is_file()); time.sleep(0.7)
    assert a == sum(p.stat().st_size for p in (tmp_path / 'o').rglob('*') if p.is_file()) < 12 << 20      # nothing keeps writing after it


def test_an_answer_that_arrives_after_the_transfer_sends_no_signal(ing, tmp_path, monkeypatch):
    """the free-space query may take a minute; when the children are already reaped, their group numbers may belong to another job"""
    calls, n, late, done = [], [0], threading.Event(), threading.Event()
    def free():
        n[0] += 1
        if n[0] < 2: return OK                                                       # the read before the transfer
        late.wait(20); done.set(); return LOW                                        # the first read inside it answers only after the end
    ing.archive_free = free; monkeypatch.setattr(ing.os, 'killpg', lambda *a: calls.append(a))
    assert ing.stream('h', str(tmp_path / 'o'), ing.t_todo) is True
    late.set(); assert done.wait(5); time.sleep(0.5)
    assert n[0] == 2 and calls == []


def test_kill_leaves_a_reaped_child_alone(ing, monkeypatch):
    calls = []; monkeypatch.setattr(ing.os, 'killpg', lambda *a: calls.append(a))
    p = subprocess.Popen(['true'], start_new_session=True); p.wait(); ing._kill(p); assert calls == []
    p = subprocess.Popen(['sleep', '30'], start_new_session=True); ing._kill(p); assert calls == [(p.pid, 9)]
    p.kill(); p.wait()


def test_cut_off_transfer_is_not_archived_and_the_next_pass_replaces_it(ing, tmp_path):
    rec = [({'path': ing.t_todo[0]},)]; arch = tmp_path / 'arch' / 'h'
    reads(ing, [OK, OK, OK, OK, LOW]); fails = []
    good, _ = ing.archive_host('h', rec, fails)
    assert good == {} and fails                                                      # pass 1: cut off -> nothing is reported as archived
    # the worst leftover, made certain: the first file sits on the archive with half its content
    half = pathlib.Path(str(arch) + ing.t_todo[0]); half.parent.mkdir(parents=True, exist_ok=True)
    half.write_bytes(pathlib.Path(ing.t_todo[0]).read_bytes()[:1 << 20])
    reads(ing, [LOW]); fails = []
    good, _ = ing.archive_host('h', rec, fails)
    assert good == {} and fails and half.stat().st_size == 1 << 20                   # still low: neither sent nor counted
    reads(ing, [OK]); fails = []; ing.T_START = time.time()
    good, _ = ing.archive_host('h', rec, fails)
    assert not fails and set(good) == set(ing.t_todo)                                # pass 3: every file is complete ...
    for p in ing.t_todo: assert pathlib.Path(str(arch) + p).read_bytes() == pathlib.Path(p).read_bytes()      # ... and equal to the host copy
