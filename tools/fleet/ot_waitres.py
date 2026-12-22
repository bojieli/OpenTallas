#!/usr/bin/env python3
"""ot_waitres: time-limited reservation for the longest-waiting memory request (FLEET-FIX 12-22, COORD decision, proposal 3).

admission is not a queue: every waiter retries every 20 s, so small jobs that fit keep passing and a large request starves (epyc10 12-22: 19 GB admissible,
a 60 GB ask never fits).  A request that has waited >= WAIT_S (1800) takes ONE reservation per host for at most HOLD_S (1200): while it is valid, another
non-priority job is admitted only if admissible - its size still leaves the reserved GB.  The reservation lapses after HOLD_S (or when its holder dies); the holder then
goes to the back (its waiting clock restarts) and a different waiter can claim.  die / plan / proof jobs and sign-off priority jobs never wait on it and never claim.
A request larger than the host can ever free (MemTotal - 2 x headroom) never claims.  Every unreadable input leaves the verdict unchanged (a fairness aid, not a memory guard).
File $D/waitres: "<pid> <GB> <expiry epoch>"; $D/waitres.lapsed.<pid>: epoch of the lapse.
usage (ot-heavy): ot_waitres.py DIR PID MEM_GB WAITED_S VERDICT ADMISSIBLE_GB|- MEMTOTAL_GB HEADROOM_GB PRIO(0/1)  -> prints "VERDICT|why"; WAITED_S is counted from the lapse if any"""
import os
import sys
import time

WAIT_S, HOLD_S = 1800, 1200


def alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError):
        return False


def read(path):
    try:
        p, g, e = open(path).read().split()[:3]
        return int(p), float(g), float(e)
    except (OSError, ValueError):
        return None


def decide(d, pid, mem, waited_s, verdict, admissible, total, headroom, prio, now=None, is_alive=alive):
    now = time.time() if now is None else now
    f = os.path.join(d, "waitres")
    if prio:
        return verdict, ""
    cur = read(f)
    valid = cur is not None and cur[2] > now and is_alive(cur[0])
    if cur is not None and not valid:
        try:
            os.unlink(f)                                   # lapsed or holder dead
            if cur[0] == pid and cur[2] <= now:
                open(os.path.join(d, f"waitres.lapsed.{pid}"), "w").write(str(int(now)))
        except OSError:
            pass
    if verdict == "OK":
        if valid and cur[0] == pid:
            try:
                os.unlink(f)
            except OSError:
                pass
            return "OK", ""
        if valid and cur[0] != pid and admissible is not None and admissible - mem < cur[1]:
            return "NO", f"reserved: pid {cur[0]} has waited >= {WAIT_S // 60} min for {cur[1]:.0f} GB (until {time.strftime('%H:%M:%S', time.gmtime(cur[2]))}Z); admissible {admissible:.0f} - {mem:.0f} < {cur[1]:.0f}"
        return "OK", ""
    if not valid and waited_s >= WAIT_S and 0 < mem <= total - 2 * headroom:
        tmp = f + f".{pid}"
        try:
            open(tmp, "w").write(f"{pid} {mem} {int(now) + HOLD_S}")
            if not os.path.exists(f):
                os.rename(tmp, f)
                return "NO", f"holds the reservation for {mem:.0f} GB for {HOLD_S // 60} min"
            os.unlink(tmp)
        except OSError:
            pass
    return verdict, ""


def waited_since(d, pid, t0, now=None):
    now = time.time() if now is None else now
    try:
        t0 = max(t0, int(open(os.path.join(d, f"waitres.lapsed.{pid}")).read()))
    except (OSError, ValueError):
        pass
    return now - t0


if __name__ == "__main__":
    try:
        d, pid, mem, t0, v, adm, tot, hr, prio = sys.argv[1:10]
        w = waited_since(d, int(pid), int(t0))
        out, why = decide(d, int(pid), float(mem), w, v, None if adm == "-" else float(adm), float(tot), float(hr), prio == "1")
    except Exception:
        out, why = (sys.argv[5] if len(sys.argv) > 5 else "NO"), ""
    print(f"{out}|{why}")
