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


def unramped_gb(entries, now, live, prios=DEFAULT_PRIOS, grace_s=GRACE_S, ordinary_min_gb=None, cap_of=None, flat_of=None, peak_of=None):
    """GB that admitted jobs are still going to take.  entries: parse() result; live: {unit: current_gb} of the running scopes;
    prios: classes that are charged (None = every class); ordinary_min_gb: an ordinary entry declaring at least this much is charged too
    (PR-REVIEW-189 S1: a 96 GB ECO at 5 GB followed by a second 96 GB ECO).
    COORD 12-22 (RESERVE): cap_of(cls) -> GB or None: a class with a MEASURED peak is charged at most that (never the whole ask: three a5d jobs asking 128 GB
    and using 1 GB blocked epyc7); flat_of(unit, cur_gb, now) -> True once the unit's use has been flat for LEDGER_FLAT_S: the ramp charge ends early.  Returns (total_gb, [(unit, declared, current, charge)])"""
    rows, total = [], 0.0
    for u, e in entries.items():
        if prios is not None and e["prio"] not in prios and not (ordinary_min_gb is not None and e["declared"] >= ordinary_min_gb):
            continue
        if now >= e["expire"]:
            continue
        if u in live:
            cur = float(live[u])
            dec = e["declared"]
            cp = cap_of(e["cls"], e["declared"]) if cap_of else None
            if cp is not None:
                dec = min(dec, float(cp))
            c = max(0.0, dec - cur)
            if flat_of and flat_of(u, cur, now):
                # PR-REVIEW #738: a flat unit gives back only what the class's measured peak says it will NOT still grow (never the whole charge, never for an unknown class)
                pk = peak_of(e["cls"]) if peak_of else None
                if pk is not None:
                    c = min(c, max(0.0, float(pk) - cur))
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


def class_p90(peaks, pct=0.9, min_n=3):
    """FLEET-FIX 12-19: pct-quantile of the completed peaks of a class (sorted list, GB); None when fewer than min_n runs (no history)"""
    v = sorted(peaks or [])
    return v[min(len(v) - 1, int(pct * len(v)))] if len(v) >= min_n else None


def ceil_peak(declared_gb, p90_gb=None):
    """FLEET-FIX 12-19 (R1): the most a unit is expected to take = max(declared, class p90 of completed peaks); p90 is NOT capped at declared
    (stage2 class: declared 51-94 GB, completed p90 111 GB, max 127 GB)"""
    return max(float(declared_gb), float(p90_gb or 0.0))


def ramp_charge(units, p90_of, young=()):
    """FLEET-FIX 12-19 (R1, R4): GB the running jobs of EVERY class (die / plan included) are still going to take on top of MemAvailable.
    units: [(unit, declared_gb, cls, rss_now_gb)] of the live scopes; young: [(unit, declared_gb, cls)] admitted, no scope yet (charged in full).
    charge(u) = max(0, ceil_peak(u) - rss_now(u)): it ends when the RSS reaches ceil_peak or the unit exits, never on a timer.
    p90_of(cls) -> GB or None.  Returns (total_gb, [(unit, declared, ceil_peak, rss_now, charge)])"""
    rows, total = [], 0.0
    for u, dec, cls, rss in units:
        cp = ceil_peak(dec, p90_of(cls))
        c = max(0.0, cp - float(rss))
        rows.append((u, float(dec), cp, float(rss), c))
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


class FlatTracker:
    """use samples per unit (file `path`, JSON {unit: [[t, gb], ...]}): flat(unit, gb, now) is True when the unit has been sampled over the last flat_s seconds
    and its use moved by at most flat_gb in that time.  flat_s <= 0 = never.  A sample is taken at most every 30 s; unreadable / unwritable state = not flat."""
    MAX_GAP_S = 90.0                                  # PR-REVIEW #738: two samples 700 s apart are not "600 s of samples": no gap above this inside the window

    def __init__(self, path, flat_s, flat_gb, live_units=None):
        self.path, self.flat_s, self.flat_gb, self.live, self.changed = path, float(flat_s), float(flat_gb), live_units, False
        self.min_samples = max(2, int(self.flat_s // 60))
        try:
            import json
            self.data = json.load(open(path)) if path and os.path.exists(path) else {}
        except (OSError, ValueError):
            self.data = {}

    def __call__(self, unit, gb, now):
        if self.flat_s <= 0:
            return False
        h = [x for x in self.data.get(unit, []) if now - x[0] <= self.flat_s + 120]
        if not h or now - h[-1][0] >= 30:
            h.append([now, float(gb)]); self.changed = True
        self.data[unit] = h
        win = [x for x in h if x[0] >= now - self.flat_s - 1]
        if len(win) < self.min_samples or h[0][0] > now - self.flat_s:
            return False
        ts = [x[0] for x in win]
        if any(b - a > self.MAX_GAP_S for a, b in zip(ts, ts[1:])) or now - ts[-1] > self.MAX_GAP_S:
            return False
        span = [x[1] for x in win]
        return max(span) - min(span) <= self.flat_gb

    def save(self, keep):
        if not self.changed or not self.path:
            return
        try:
            import json
            self.data = {u: v for u, v in self.data.items() if u in keep}
            tmp = f"{self.path}.tmp{os.getpid()}"
            with open(tmp, "w") as f:
                json.dump(self.data, f)
            os.replace(tmp, self.path)
        except OSError:
            pass


def class_cap(cls, declared, peak_max, peaks, min_n):
    """PR-REVIEW #738 point 1: the GB a class may be charged at admission instead of the whole ask, or None (charge the ask).
    Only a SPECIFIC class (script:target; a bare script class is a fleet-wide mix), with at least min_n finished runs of THIS host in `peaks`, and only when the
    class is tight (largest peak <= 1.5 x the median of its runs).  cap = max(1.2 x largest peak, largest peak + 8); an ask above 4 x the largest peak keeps its
    full charge (128 asked / 1 used: look at the real spread first)."""
    if not cls or cls in ("?", "cd") or ":" not in cls or not peaks or len(peaks) < min_n or not peak_max or peak_max <= 0:
        return None
    srt = sorted(peaks)
    med = srt[len(srt) // 2]
    if peak_max > 1.5 * med:
        return None
    if declared > 4 * peak_max:
        return None
    import math
    return max(math.ceil(1.2 * peak_max), math.ceil(peak_max + 8))
