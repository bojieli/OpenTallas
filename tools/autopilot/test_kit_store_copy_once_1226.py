"""COPY-ONCE 12-26 (FLEET): launches that start together copy a large input into the store once, and a dead or stuck copier stops nobody"""
import fcntl
import multiprocessing as mp
import os
import shutil
import time

import pytest

import kit_store as KS


def _ingest(root, src, slow, q):
    real = shutil.copyfile

    def copy(a, b, **k):
        q.put("copy")
        time.sleep(slow)
        return real(a, b, **k)
    KS.shutil.copyfile = copy
    KS.COPY_LOCK_BYTES = 0
    s = KS.Store(root)
    q.put(("sha", s.ingest(src)[0], s.files_new))


def _run(tmp_path, n, slow=0.6):
    src = tmp_path / "asbuilt.json"
    src.write_bytes(b"x" * 5000)
    q = mp.get_context("fork").Queue()
    ps = [mp.get_context("fork").Process(target=_ingest, args=(str(tmp_path / "store"), str(src), slow, q)) for _ in range(n)]
    KS.Store(str(tmp_path / "store"))
    [p.start() for p in ps]
    [p.join(30) for p in ps]
    out = [q.get(timeout=5) for _ in range(q.qsize())]
    return src, out.count("copy"), [x for x in out if x != "copy"]


def test_three_launches_copy_once(tmp_path):
    src, copies, res = _run(tmp_path, 3)
    assert copies == 1 and len(res) == 3 and len({r[1] for r in res}) == 1
    assert sorted(r[2] for r in res) == [0, 0, 1]
    b = KS.Store(str(tmp_path / "store")).blob(res[0][1])
    assert open(b, "rb").read() == src.read_bytes() and os.stat(b).st_ino != os.stat(src).st_ino


@pytest.fixture
def held(tmp_path):
    src = tmp_path / "a.json"
    src.write_bytes(b"y" * 100)
    s = KS.Store(str(tmp_path / "store"))
    lk = open(os.path.join(s.root, "tmp", KS.sha256_file(str(src)) + ".lock"), "a")
    fcntl.flock(lk, fcntl.LOCK_EX)
    yield s, src
    lk.close()


def test_a_stuck_copier_holds_nobody_for_ever(held, monkeypatch):
    s, src = held
    monkeypatch.setattr(KS, "COPY_LOCK_BYTES", 0)
    monkeypatch.setattr(KS, "COPY_WAIT_S", 0.3)
    t = time.monotonic()
    sha, _n = s.ingest(str(src))
    assert 0.25 < time.monotonic() - t < 5 and os.path.exists(s.blob(sha))


def test_a_small_file_takes_no_lock(held, monkeypatch):
    s, src = held
    monkeypatch.setattr(KS, "COPY_WAIT_S", 30)
    t = time.monotonic()
    s.ingest(str(src))
    assert time.monotonic() - t < 5
    other = src.with_name("b.json"); other.write_bytes(b"z")
    s.ingest(str(other))
    assert len([n for n in os.listdir(os.path.join(s.root, "tmp")) if n.endswith(".lock")]) == 1       # only the fixture's


def test_a_lock_left_by_a_dead_process_is_free(tmp_path, monkeypatch):
    monkeypatch.setattr(KS, "COPY_LOCK_BYTES", 0)
    src = tmp_path / "a.json"; src.write_bytes(b"q")
    s = KS.Store(str(tmp_path / "store"))
    open(os.path.join(s.root, "tmp", KS.sha256_file(str(src)) + ".lock"), "w").close()
    t = time.monotonic()
    s.ingest(str(src))
    assert time.monotonic() - t < 5
