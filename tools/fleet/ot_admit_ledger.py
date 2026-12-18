"""ot_admit_ledger: the per-host reserved-memory ledger of ot-heavy (FLEET-FIX 12-17, COORD GO after the epyc7 OOM of 06:22).

Before this module admission was a derived estimate: MemAvailable, minus the expected growth of running units, minus a charge for units
admitted < SIMPLE_FRESH_S (60 s) ago.  A die / plan job that was admitted past the check, or any job that took longer than 60 s to
ramp, was invisible to the next admission, so three 64-96 GB jobs admitted within minutes all read the same MemAvailable.

The ledger is one append-only file per host ($D/ledger.tsv), written by ot-heavy under admit.lock at the moment it admits a job:

    admit_ts <TAB> unit <TAB> declared_gb <TAB> class <TAB> prio <TAB> expire_ts

The gate (ot-heavy-reconcile --gate) subtracts the UNRAMPED part of every entry from MemAvailable before it decides:

    charge(entry) = max(0, declared_gb - current_gb(unit))     while now < expire_ts          (job visible: only what it has not taken yet)
                  = declared_gb                                 while the unit has no scope yet and the entry is < GRACE_S old
                  = 0                                           once the job has ramped (current >= declared), expired, or vanished

so a job that has reached its declared size is counted once (in MemAvailable) and a job that is still growing is counted at its declared size.
Expiry is admit time + LEDGER_RAMP_S (600 s).  Nothing here kills, throttles or edits a running job.
"""
import os

GRACE_S = 120
RAMP_S = 600
ROTATE_BYTES = 4 << 20
TAIL_BYTES = 256 << 10

# classes that are charged by default: the ones the memory gate does not otherwise see (die / plan bypass); LEDGER_ALL=1 charges every class
DEFAULT_PRIOS = ("plan", "die", "bypass")


def entry_line(unit, declared_gb, cls, prio, now, ramp_s=RAMP_S):
    """one ledger line (no newline); fields are tab separated, so a tab or newline inside a field is replaced"""
    clean = lambda s: str(s).replace("\t", " ").replace("\n", " ") or "-"
    return "\t".join((str(int(now)), clean(unit), "%g" % float(declared_gb), clean(cls), clean(prio), str(int(now + ramp_s))))


def parse(text):
    """-> {unit: entry}; a later line of the same unit replaces an earlier one; malformed lines are skipped"""
    out = {}
    for ln in (text or "").splitlines():
        f = ln.split("\t")
        if len(f) < 6:
            continue
        try:
            e = dict(ts=float(f[0]), unit=f[1], declared=float(f[2]), cls=f[3], prio=f[4], expire=float(f[5]))
        except ValueError:
            continue
        out[e["unit"]] = e
    return out


def trusted(path, uid=None):
    """PR-REVIEW-189 (forged entries): the ledger is read only when its owner is the running user or root and no group / other write bit is set;
    entries another user could append are ignored (fail open: the gate then reads MemAvailable alone)"""
    try:
        st = os.stat(path)
    except OSError:
        return False
    return st.st_uid in ((os.getuid() if uid is None else uid), 0) and not (st.st_mode & 0o022)


def read(path, tail=TAIL_BYTES, uid=None):
    """text of the last `tail` bytes of the ledger (a partial first line is dropped); '' when absent or not trusted()"""
    if not trusted(path, uid):
        return ""
    try:
        with open(path, "rb") as fh:
            fh.seek(0, os.SEEK_END)
            size = fh.tell()
            fh.seek(max(0, size - tail))
            data = fh.read().decode("utf-8", "replace")
    except OSError:
        return ""
    if size > tail:
        data = data.split("\n", 1)[-1]
    return data


def unramped_gb(entries, now, live, prios=DEFAULT_PRIOS, grace_s=GRACE_S, ordinary_min_gb=None):
    """GB that admitted jobs are still going to take.  entries: parse() result; live: {unit: current_gb} of the running scopes;
    prios: classes that are charged (None = every class); ordinary_min_gb: an ordinary entry declaring at least this much is charged too
    (PR-REVIEW-189 S1: a 96 GB ECO at 5 GB followed by a second 96 GB ECO).  Returns (total_gb, [(unit, declared, current, charge)])"""
    rows, total = [], 0.0
    for u, e in entries.items():
        if prios is not None and e["prio"] not in prios and not (ordinary_min_gb is not None and e["declared"] >= ordinary_min_gb):
            continue
        if now >= e["expire"]:
            continue
        if u in live:
            cur = float(live[u])
            c = max(0.0, e["declared"] - cur)
        elif now - e["ts"] <= grace_s:
            cur, c = 0.0, e["declared"]
        else:
            continue
        if c > 0:
            rows.append((u, e["declared"], cur, c))
            total += c
    return total, rows


def append(path, unit, declared_gb, cls, prio, now, ramp_s=RAMP_S, rotate=ROTATE_BYTES):
    """append one entry (the caller holds admit.lock); when the file passed `rotate` bytes the old one is kept as <path>.1"""
    try:
        if os.path.getsize(path) > rotate:
            os.replace(path, path + ".1")
    except OSError:
        pass
    line = entry_line(unit, declared_gb, cls, prio, now, ramp_s) + "\n"
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, line.encode())
    finally:
        os.close(fd)
    return line


def admit_figures(avail_gb, grow_gb, ledger_gb, cls="-"):
    """the machine-readable tail of a gate line: ot-heavy copies these numbers into admit.log (the literal labels SIMPLE_PEAK:G / PLAN_PRIO:G of
    12-17 came from parsing prose with `${WHY#*available }`)"""
    return "[avail=%d grow=%d ledger=%d class=%s]" % (round(avail_gb), round(grow_gb), round(ledger_gb), cls)
