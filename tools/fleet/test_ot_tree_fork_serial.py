"""P-FORK-SERIAL (COORD 11-28 22:50): per-destination-host disk guard, one fork per destination host (bounded queue), shared same-manifest base."""
import json
import os
import queue
import threading
import time
from importlib.machinery import SourceFileLoader
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
TF = SourceFileLoader("ot_tree_fork_serial", str(HERE / "ot-tree-fork")).load_module()
GB = 2**30


def mk(p, text="x"):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


@pytest.fixture(autouse=True)
def _iso(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setattr(TF, "LOG", str(tmp_path / "home/.local/state/ot-tree-fork/forks.jsonl"))
    monkeypatch.setattr(TF, "COPY_LOCK_DIR", str(tmp_path / "locks"))
    monkeypatch.setenv("OT_TREE_FORK_FLOOR_GB", "0")
    monkeypatch.setenv("OT_TREE_FORK_GUARD_GB", "150")
    monkeypatch.setenv("OT_TREE_FORK_GUARD_PCT", "10")
    monkeypatch.delenv("OT_EVENT_TREE_ROOTS", raising=False)
    monkeypatch.setenv("OT_TREE_FORK_PARALLEL", "1")      # the serial tests below; FORKLOCK_1201 sets 2 itself


def test_guard_refuses_when_free_minus_tree_below_floor(tmp_path, monkeypatch):
    src = tmp_path / "s"
    mk(src / "a.txt", "hello")
    monkeypatch.setattr(TF, "disk_info", lambda p: (160 * GB, 1000 * GB))        # floor = max(150, 100) = 150; free 160, tree 0 -> ok
    TF.fork(str(src), str(tmp_path / "ok"), out=lambda *_: None)
    monkeypatch.setattr(TF, "disk_info", lambda p: (149 * GB, 1000 * GB))
    with pytest.raises(TF.NoRoom) as e:
        TF.fork(str(src), str(tmp_path / "bad"), out=lambda *_: None)
    assert "NOT-RUN" in str(e.value) and "Retry" in str(e.value)
    assert not (tmp_path / "bad").exists() and not list(tmp_path.glob("bad.forking-*"))


def test_guard_pct_of_disk_wins_and_main_exit_code(tmp_path, monkeypatch, capsys):
    src = tmp_path / "s"
    mk(src / "a.txt", "hello")
    monkeypatch.setattr(TF, "disk_info", lambda p: (300 * GB, 4000 * GB))        # 10 % of 4 TB = 400 GB > free
    assert TF.main([str(src), str(tmp_path / "d")]) == 5
    assert "TREE-FORK NOT-RUN" in capsys.readouterr().err and not (tmp_path / "d").exists()
    monkeypatch.setattr(TF, "disk_info", lambda p: (500 * GB, 4000 * GB))
    assert TF.main([str(src), str(tmp_path / "d")]) == 0


def test_guard_pct_term_is_capped(monkeypatch):
    monkeypatch.delenv("OT_TREE_FORK_GUARD_MAX_GB", raising=False)
    assert TF.guard_floor_gb(7393 * GB) == 300       # epyc7: 10 % = 739 GB capped
    assert TF.guard_floor_gb(880 * GB) == 150        # epyc2: 10 % = 88 -> GUARD_GB wins
    assert TF.guard_floor_gb(3000 * GB) == 300
    assert TF.guard_floor_gb(2000 * GB) == 200       # below the cap the pct term still applies
    monkeypatch.setenv("OT_TREE_FORK_GUARD_MAX_GB", "500")
    assert TF.guard_floor_gb(7393 * GB) == 500
    monkeypatch.setenv("OT_TREE_FORK_GUARD_MAX_GB", "100")
    assert TF.guard_floor_gb(7393 * GB) == 150       # GUARD_GB stays the minimum floor


def test_tree_size_counts_for_a_plain_copy(tmp_path, monkeypatch):
    src = tmp_path / "s"
    f = mk(src / "big.bin", "x")
    monkeypatch.setattr(TF, "reflink_ok", lambda *a: False)
    monkeypatch.setattr(TF, "plan", lambda *a, **k: {"files": [(str(f), "big.bin", 0o644, 1)], "dirs": [("", 0o755)], "links": [], "external": [],
                                                    "materialized": [], "specials": [], "refused": [], "bytes": 20 * GB})
    monkeypatch.setattr(TF, "disk_info", lambda p: (165 * GB, 1000 * GB))        # 165 - 20 = 145 < 150
    with pytest.raises(TF.NoRoom):
        TF.fork(str(src), str(tmp_path / "bad"), out=lambda *_: None)


def test_two_forks_serialise_second_waits_and_prints_position(tmp_path, monkeypatch):
    msgs, order = [], []
    first = TF.DestForkLock(out=msgs.append, poll_s=0.05)
    first.__enter__()
    done = threading.Event()

    def second():
        with TF.DestForkLock(out=msgs.append, poll_s=0.05):
            order.append("second-in")
        done.set()

    t = threading.Thread(target=second)
    t.start()
    time.sleep(0.4)
    assert order == [] and not done.is_set()                   # waits while the first holds the host
    assert any("QUEUE position 1 of 1" in m for m in msgs)
    order.append("first-out")
    first.__exit__()
    t.join(5)
    assert order == ["first-out", "second-in"]
    assert not list((tmp_path / "locks" / "destfork-q").glob("*"))      # tickets removed


def test_wait_is_bounded_and_not_run(tmp_path):
    first = TF.DestForkLock(out=lambda *_: None)
    first.__enter__()
    try:
        with pytest.raises(TF.Busy) as e:
            TF.DestForkLock(wait_s=0.3, poll_s=0.05, out=lambda *_: None).__enter__()
        assert "NOT-RUN" in str(e.value) and e.value.code == 6
    finally:
        first.__exit__()


def test_single_fork_default_unchanged(tmp_path, monkeypatch):
    src = tmp_path / "s"
    mk(src / "a.txt", "hello")
    monkeypatch.setattr(TF, "disk_info", lambda p: (900 * GB, 1000 * GB))
    assert TF.host_slots() == 2 and TF.max_jobs() == 2
    assert TF.main([str(src), str(tmp_path / "d")]) == 0
    assert (tmp_path / "d/a.txt").read_text() == "hello"


def test_shared_base_on_destination_disk(tmp_path, monkeypatch):
    h = "e" * 64
    src = tmp_path / "src"
    base = tmp_path / "base"
    for r in (src, base):
        mk(r / "a.py", "A=1\n")
        mk(r / TF.MANIFEST, json.dumps({"manifest_hash": h, "files": {}}))
        mk(r / TF.HASHFILE, h + "\n")
    monkeypatch.setattr(TF, "same_manifest", lambda p, hh, full=False: "")
    monkeypatch.setattr(TF, "same_tree", lambda hh, index=None: str(base))
    tmp = tmp_path / "dst.forking-1"
    tmp.mkdir()
    # same disk everywhere in tmp_path: src already on the destination disk -> no shared base needed
    assert TF.shared_base(str(src), str(tmp)) == ""
    monkeypatch.setattr(TF, "dev_of", lambda p: 11 if os.path.realpath(p) == os.path.realpath(src) else 22)
    assert TF.shared_base(str(src), str(tmp)) == str(base)       # src elsewhere, base on the destination disk
    mk(src / TF.FORK_JSON, "{}")                                  # an edited/forked tree is never substituted
    assert TF.shared_base(str(src), str(tmp)) == ""
    monkeypatch.setenv("OT_TREE_FORK_SHARE_BASE", "0")
    (src / TF.FORK_JSON).unlink()
    assert TF.shared_base(str(src), str(tmp)) == ""


def test_queue_is_fifo_and_only_head_time_counts(monkeypatch):
    now = 10.0
    polls = queue.Queue()
    resume = {name: threading.Semaphore(0) for name in ("a", "b")}
    a_holds_lock = threading.Event()
    release_a = threading.Event()
    order, msgs = [], []

    def poll(_interval):
        name = threading.current_thread().name
        polls.put(name)
        assert resume[name].acquire(timeout=15)

    monkeypatch.setattr(TF, "time", SimpleNamespace(time=lambda: now, time_ns=time.time_ns, sleep=poll))

    def waiter(name, wait_s):
        with TF.DestForkLock(wait_s=wait_s, out=msgs.append):
            order.append(name)
            if name == "a":
                a_holds_lock.set()
                assert release_a.wait(15)

    a = threading.Thread(name="a", target=waiter, args=("a", 10), daemon=True)
    b = threading.Thread(name="b", target=waiter, args=("b", 1), daemon=True)
    try:
        with TF.DestForkLock(out=lambda *_: None):
            a.start()
            assert polls.get(timeout=15) == "a"
            b.start()
            assert polls.get(timeout=15) == "b"
            now += 2                      # b has been queued for longer than its head budget.
            resume["b"].release()
            assert polls.get(timeout=15) == "b"
            assert order == []
        resume["a"].release()
        assert a_holds_lock.wait(15)
        resume["b"].release()
        assert polls.get(timeout=15) == "b"  # b reaches the head and starts a fresh budget.
        assert order == ["a"]
    finally:
        release_a.set()
        for thread in (a, b):
            if thread.ident is not None:
                resume[thread.name].release()
                thread.join(15)
    assert order == ["a", "b"]
    assert any("position 2 of 2" in message for message in msgs)


def test_plan_fork_is_served_before_a_bulk_fork_and_two_forks_run_together(tmp_path, monkeypatch):
    """FORKLOCK_1201: plan-class tickets sort first; a second slot opens while io pressure is low; a third waits."""
    monkeypatch.setattr(TF, "COPY_LOCK_DIR", str(tmp_path / "locks"))
    psi = tmp_path / "psi"; psi.write_text("some avg10=0.00 avg60=1.00 avg300=0.00 total=1\n")
    monkeypatch.setenv("OT_TREE_FORK_PSI_IO", str(psi))
    monkeypatch.setenv("OT_TREE_FORK_PARALLEL", "2")
    a, b = TF.DestForkLock(poll_s=0.05, wait_s=2, out=lambda *_: None), TF.DestForkLock(poll_s=0.05, wait_s=2, out=lambda *_: None)
    a.__enter__(); b.__enter__()                         # two slots: both enter at once
    assert a.fd != b.fd
    c = TF.DestForkLock(poll_s=0.05, wait_s=0.3, out=lambda *_: None)
    with pytest.raises(TF.Busy):
        c.__enter__()                                    # both slots busy
    psi.write_text("some avg10=0.00 avg60=60.00 avg300=0.00 total=1\n")
    a.__exit__(); b.__exit__()
    d1 = TF.DestForkLock(poll_s=0.05, wait_s=2, out=lambda *_: None); d1.__enter__()
    d2 = TF.DestForkLock(poll_s=0.05, wait_s=0.3, out=lambda *_: None)
    with pytest.raises(TF.Busy):
        d2.__enter__()                                   # high io pressure: the second slot stays shut for a bulk fork
    monkeypatch.setenv("OT_HEAVY_PRIO", "plan")
    d3 = TF.DestForkLock(poll_s=0.05, wait_s=2, out=lambda *_: None); d3.__enter__()   # plan class may use it
    assert d3.ticket is None and d3.fd is not None
    d1.__exit__(); d3.__exit__()
    monkeypatch.delenv("OT_HEAVY_PRIO")
    assert TF.DestForkLock._prio() == "1"
    monkeypatch.setenv("OT_HEAVY_PRIO", "plan")
    assert TF.DestForkLock._prio() == "0" and "0" < "1"
