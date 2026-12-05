"""FLEET-HEALTH 12-05: the scheduler reaps forgotten children; the MDRC runner copies one ODB at a time."""
import os
import threading
import time

import merged_drc_queue as q
import ot_sched


def test_reap_all():
    pid = os.fork()
    if pid == 0:
        os._exit(0)
    for _ in range(200):
        if ot_sched.reap_all():
            break
        time.sleep(0.02)
    else:
        raise AssertionError("child not reaped")


def test_bulk_copy_is_serial(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_BULK_COPY_LOCK", str(tmp_path / "l"))
    seen, now = [], [0]

    def one():
        with q.bulk_copy():
            now[0] += 1
            seen.append(now[0])
            time.sleep(0.05)
            now[0] -= 1
    t = [threading.Thread(target=one) for _ in range(4)]
    [x.start() for x in t]
    [x.join() for x in t]
    assert seen == [1, 1, 1, 1]
