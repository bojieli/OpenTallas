"""BIND-MEM-1201: delta slots and the worker memory model.   python3 -m pytest -q tools/die_plan/test_bind_emit_slots.py"""
import os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bind_emit_par as E

GB = 2 ** 30


def test_mem_jobs_slots(monkeypatch):
    monkeypatch.delenv("OT_BIND_EMIT_DELTA_SLOTS", raising=False)
    old = int((300 * GB - 1.1 * 24 * GB) // (0.8 * 24 * GB))
    assert old == 14
    assert E.mem_jobs(24 * GB, 300 * GB) >= 40                  # slots: 6 deltas at 19 GB, the rest at ~3.6 GB
    assert E.mem_jobs(24 * GB, 300 * GB) > old
    monkeypatch.setenv("OT_BIND_EMIT_DELTA_SLOTS", "0")
    assert E.mem_jobs(24 * GB, 300 * GB) == old                # off = the old model, unchanged
    monkeypatch.setenv("OT_BIND_EMIT_DELTA_SLOTS", "6")
    assert E.mem_jobs(24 * GB, 40 * GB) == 1                   # never below one worker


def test_chunks_one_per_worker_when_wide(monkeypatch):
    monkeypatch.delenv("OT_BIND_EMIT_CHUNKS", raising=False)
    monkeypatch.delenv("OT_BIND_EMIT_DELTA_SLOTS", raising=False)
    order = [(f"t{i:03d}", {}) for i in range(200)]
    assert len(E.make_chunks(order, 24, lambda t: 1.0)) <= 25
    assert len(E.make_chunks(order, 8, lambda t: 1.0)) >= 20     # narrow: three chunks per worker as before
    flat = [k for c in E.make_chunks(order, 24, lambda t: 1.0) for k, _ in c]
    assert flat == [k for k, _ in order]                          # consecutive, sorted order kept


def test_delta_slots_exclusive(tmp_path):
    got = []
    pids = []
    for _ in range(3):
        pid = os.fork()
        if pid == 0:
            E._acquire_delta_slot(str(tmp_path), 2)
            open(tmp_path / f"held{os.getpid()}", "w").close()
            import time; time.sleep(1.0)
            os._exit(0)
        pids.append(pid)
    import time; time.sleep(0.6)
    assert len(list(tmp_path.glob("held*"))) == 2                 # the third waits for a slot
    for p in pids:
        os.waitpid(p, 0)
    assert len(list(tmp_path.glob("held*"))) == 3
