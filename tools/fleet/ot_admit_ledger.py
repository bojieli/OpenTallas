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


def unramped_gb(entries, now, live, prios=DEFAULT_PRIOS, grace_s=GRACE_S, ordinary_min_gb=None, p90_of=None):
    """GB that admitted jobs are still going to take.  entries: parse() result; live: {unit: current_gb} of the running scopes;
    prios: classes that are charged (None = every class); ordinary_min_gb: an ordinary entry declaring at least this much is charged too
    (PR-REVIEW-189 S1: a 96 GB ECO at 5 GB followed by a second 96 GB ECO).  Returns (total_gb, [(unit, declared, current, charge)])
    FLEET-FIX 12-23 (COORD): p90_of(cls) -> the class p90 of completed peaks (GB) or None (fewer than 3 runs, no history); an ORDINARY entry is then charged
    min(declared, p90) - RSS now instead of declared - RSS now.  The 600 s window, the RSS term and the grace period are unchanged; the declared size
    stays the eligibility test of ordinary_min_gb and the unit's declared in the returned row is the size actually charged."""
    rows, total = [], 0.0
    for u, e in entries.items():
        if prios is not None and e["prio"] not in prios and not (ordinary_min_gb is not None and e["declared"] >= ordinary_min_gb):
            continue
        if now >= e["expire"]:
            continue
        dec = e["declared"]
        if p90_of is not None and e["prio"] not in DEFAULT_PRIOS:      # ordinary entries only: die / plan / bypass keep the full request (the 12-17 epyc7 OOM)
            _p = p90_of(e["cls"])
            if _p is not None:
                dec = min(dec, float(_p))
        if u in live:
            cur = float(live[u])
            c = max(0.0, dec - cur)
        elif now - e["ts"] <= grace_s:
            cur, c = 0.0, dec
        else:
            continue
        if c > 0:
            rows.append((u, dec, cur, c))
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


def class_p90(peaks, pct=0.9, min_n=3):
    """FLEET-FIX 12-19: pct-quantile of the completed peaks of a class (sorted list, GB); None when fewer than min_n runs (no history)"""
    v = sorted(peaks or [])
    return v[min(len(v) - 1, int(pct * len(v)))] if len(v) >= min_n else None


def ceil_peak(declared_gb, p90_gb=None):
    """FLEET-FIX 12-19 (R1): the most a unit is expected to take = max(declared, class p90 of completed peaks); p90 is NOT capped at declared
    (stage2 class: declared 51-94 GB, completed p90 111 GB, max 127 GB)"""
    return max(float(declared_gb), float(p90_gb or 0.0))


RAMP_BOUND_S = 900     # FLEET-FIX 12-23: a running unit's growth charge ends this long after it started (PEAK_RAMP_S)


def ramp_charge(units, p90_of, young=(), ramp_s=RAMP_BOUND_S):
    """FLEET-FIX 12-19 (R1, R4), 12-23 liveness fix: GB the running jobs of EVERY class (die / plan included) are still going to take on top of MemAvailable.
    units: [(unit, declared_gb, cls, rss_now_gb[, age_s])] of the live scopes; young: [(unit, declared_gb, cls)] admitted, no scope yet (charged in full,
    the caller bounds them by the age of the admission).  age_s = seconds since the unit started; None / missing = unknown (old behaviour: no time bound).
    charge(u) = max(0, ceil_peak(u) - rss_now(u)) while age_s < ramp_s, else 0 (ceil_peak = max(declared, class p90): a request below the measured
    class peak is NOT trusted: 33 stage2 jobs at 10 GB must still be refused, test T2Ramp).
    Bounds: (1) the charge shrinks with the present use, (2) it ends ramp_s after the start whatever the RSS does (epyc14 12-20/21: units whose RSS plateaued below the peak kept the charge for 256-514 min and held stage-1 units with 513-713 GB
    available), and it drops at once when the unit ends (it is no longer a live scope).
    p90_of(cls) -> GB or None.  Returns (total_gb, [(unit, declared, cap, rss_now, charge)])"""
    rows, total = [], 0.0
    for row in units:
        u, dec, cls, rss = row[:4]
        age = row[4] if len(row) > 4 else None
        cap = ceil_peak(dec, p90_of(cls))
        c = max(0.0, cap - float(rss))
        if age is not None and ramp_s and float(age) >= float(ramp_s):
            c = 0.0
        rows.append((u, float(dec), cap, float(rss), c))
        total += c
    for u, dec, cls in young:
        cp = ceil_peak(dec, p90_of(cls))
        rows.append((u, float(dec), cp, 0.0, cp))
        total += cp
    return total, rows


def ramp_decision(avail_gb, charged_gb, headroom_gb, need_gb, slice_gb=0.0):
    """FLEET-FIX 12-19 (R2): (ok, free) with free = MemAvailable - sum(charge) - HEADROOM (- die slice); admit iff free >= ceil_peak(candidate)"""
    free = float(avail_gb) - float(charged_gb) - float(headroom_gb) - float(slice_gb)
    return free >= float(need_gb), free


def admit_figures(avail_gb, grow_gb, ledger_gb, cls="-", ramp=None):
    """the machine-readable tail of a gate line: ot-heavy copies these numbers into admit.log (the literal labels SIMPLE_PEAK:G / PLAN_PRIO:G of
    12-17 came from parsing prose with `${WHY#*available }`)"""
    if ramp:    # FLEET-FIX 12-19 (R5): only with PEAK_RAMP_CHARGE=1, before ledger= / class= so the existing ot-heavy parse of those two is unchanged
        # Round-trippable floats preserve decisions on either side of a fractional GB.
        charged, peak, free = (repr(float(x)).removesuffix(".0") for x in ramp)
        return (f"[avail={round(avail_gb)} grow={round(grow_gb)} charged_growth={charged} "
                f"ceil_peak={peak} free={free} ledger={round(ledger_gb)} class={cls}]")
    return "[avail=%d grow=%d ledger=%d class=%s]" % (round(avail_gb), round(grow_gb), round(ledger_gb), cls)
