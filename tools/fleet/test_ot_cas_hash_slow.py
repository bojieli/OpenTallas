"""OT-CAS HashCache: a process whose cache hits are slow (190 ms each on epyc13 scratch2, 5 GB file) stops using the cache; OT_CAS_HASH_DB moves it."""
import os, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import ot_cas as C


def filled(tmp, n=60):
    store = str(tmp)
    hc = C.HashCache(store)
    f = pathlib.Path(tmp) / "f"; f.write_bytes(b"x")
    os.utime(f, (time.time() - 100, time.time() - 100))
    st = os.stat(f)
    hc.pending[hc._k(st, "")] = "ab" * 32; hc.flush()
    return hc, st


class SlowDb:
    """a db whose every select takes 30 ms and finds a row"""
    def __init__(self, real): self.real = real
    def execute(self, q, *a):
        if q.lstrip().startswith("select"):
            time.sleep(0.03)
        return self.real.execute(q, *a)
    def close(self): self.real.close()


def test_slow_hits_switch_the_cache_off(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("OT_CAS_HASH_SLOW_MS", raising=False)
    hc, st = filled(tmp_path)
    hc.db = SlowDb(hc.db)
    for _ in range(C.HashCache.SLOW_MIN + 2):
        hc.get(st, "")
    assert hc.db is None and "hash cache off" in hc.disabled and "hash cache off" in capsys.readouterr().err
    assert hc.get(st, "") is None                                  # off: the caller hashes the file


def test_slow_misses_never_switch_it_off(tmp_path):
    hc, st = filled(tmp_path)
    hc.db = SlowDb(hc.db)
    for _ in range(C.HashCache.SLOW_MIN * 2):
        assert hc.get(os.stat(tmp_path), "other") is None          # slow, but a miss: no cold leaf read happened, not counted
    assert hc.db is not None


def test_fast_hits_and_misses_keep_it_on(tmp_path):
    hc, st = filled(tmp_path)
    for _ in range(C.HashCache.SLOW_MIN * 3):
        assert hc.get(st, "") == "ab" * 32
    st2 = os.stat(tmp_path)
    for _ in range(30):
        hc.get(st2, "other")                                       # misses never count
    assert hc.db is not None and hc.disabled == ""


def test_breaker_can_be_turned_off(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_CAS_HASH_SLOW_MS", "0")
    hc, st = filled(tmp_path)
    hc.db = SlowDb(hc.db)
    for _ in range(C.HashCache.SLOW_MIN + 5):
        hc.get(st, "")
    assert hc.db is not None


def test_hash_db_path_override(tmp_path, monkeypatch):
    other = tmp_path / "fast" / "h.sqlite"
    monkeypatch.setenv("OT_CAS_HASH_DB", str(other))
    hc = C.HashCache(str(tmp_path / "store"))
    assert other.exists() and not (tmp_path / "store" / "index" / "hash.sqlite").exists()
    assert hc.db is not None


def test_malformed_slow_ms_uses_the_default(tmp_path, monkeypatch):
    for bad in ("fast", "", "20ms", "nan-ish"):
        monkeypatch.setenv("OT_CAS_HASH_SLOW_MS", bad)
        hc = C.HashCache(str(tmp_path / ("s" + str(len(bad)))))
        assert hc.slow_ms == 20.0 and hc.db is not None
