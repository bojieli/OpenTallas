"""slow_abc: a synthesis stage whose ABC process is still burning CPU is RUNNING, not hung (FLEET-OPS-R5 1.1, P-HUNGWATCH-CANCELS-SLOW-ABC).  Stdlib only.

11-29 03:26-04:12 HUNG-WATCH cancelled five S81 svc_lo types at 139-151 min "no log output while CPU grows": a single-thread ABC on a 362 MB flat blif is
silent in the yosys log for hours (the wave names the stage "place"; the job is 1_2_yosys).  The measured fact is CPU growth of the abc process, so:

  abc_cpu(pids, proc)           utime+stime (s) of the abc / yosys-abc processes among pids, read from /proc/<pid>/{stat,cmdline} (proc root injectable)
  tree_pids(seeds, proc)        seeds plus every descendant (by ppid)
  judge(key, ts, cpu, path)     the stored previous sample for KEY (state file, ~/.local/state/slow_abc.json, OT_SLOW_ABC_FILE) against this one:
                                -> "SLOW-ABC running (cpu +X s in Y s)" when the samples are >= MIN_GAP_S apart and the CPU grew by >= GROW_FRAC of
                                one core over the gap; None when ABC is absent, the CPU did not grow, the CPU fell (restart: baseline reset), or the gap is
                                still < MIN_GAP_S (then the last verdict, if it is younger than KEEP_S, is repeated)
Additive and report-only: the caller treats the string as "running" and skips its hang rule for that row; it never cancels anything and a row without ABC
CPU growth is judged exactly as before."""
import json
import os
import re
import sys

MIN_GAP_S = 60.0
GROW_FRAC = 0.05          # CPU growth over the gap above this fraction of ONE core = growing (the HUNG_BUSY_FRAC rule of kit_wave)
KEEP_S = 1800.0           # a verdict is repeated for this long while the next sample is still < MIN_GAP_S away
ABC_NAMES = re.compile(r"^(?:yosys-abc|abc)$")


def clk_tck():
    try:
        return float(os.sysconf("SC_CLK_TCK"))
    except (ValueError, OSError, AttributeError):
        return 100.0


def _proc_stat(pid, proc, hz):
    """-> (ppid, cpu_s, argv0 basename) or None"""
    try:
        st = open(f"{proc}/{pid}/stat").read()
        f = st[st.rindex(")") + 2:].split()
        raw = open(f"{proc}/{pid}/cmdline", "rb").read().split(b"\0")[0].decode("utf-8", "replace")
        comm = st[st.index("(") + 1:st.rindex(")")]
        return int(f[1]), (int(f[11]) + int(f[12])) / hz, os.path.basename(raw) or comm
    except (OSError, ValueError, IndexError):
        return None


def all_procs(proc=None, hz=None):
    proc = proc or os.environ.get("OT_PROC_ROOT", "/proc")
    hz = hz or clk_tck()
    out = {}
    try:
        names = os.listdir(proc)
    except OSError:
        return out
    for n in names:
        if n.isdigit():
            r = _proc_stat(n, proc, hz)
            if r:
                out[int(n)] = r
    return out


def tree_pids(seeds, procs):
    kids = {}
    for pid, (pp, _, _) in procs.items():
        kids.setdefault(pp, []).append(pid)
    seen, todo = set(), list(seeds)
    while todo:
        p = todo.pop()
        if p in seen or p not in procs:
            continue
        seen.add(p)
        todo.extend(kids.get(p, []))
    return seen


def abc_cpu(pids, procs):
    """-> (cpu seconds of the abc processes among pids, their count)"""
    sel = [procs[p] for p in pids if p in procs and ABC_NAMES.match(procs[p][2])]
    return round(sum(s[1] for s in sel), 2), len(sel)


def state_path():
    p = os.environ.get("OT_SLOW_ABC_FILE")
    if p:
        return p
    if "pytest" in sys.modules:
        return None
    return os.path.expanduser("~/.local/state/slow_abc.json")


def _load(path):
    try:
        return json.load(open(path)) if path else {}
    except (OSError, ValueError):
        return {}


def _save(path, book):
    if not path:
        return
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = "%s.%d.tmp" % (path, os.getpid())
        with open(tmp, "w") as fh:
            json.dump(book, fh)
        os.replace(tmp, path)
    except OSError:
        pass


def verdict_text(delta, gap):
    return "SLOW-ABC running (cpu +%d s in %d s)" % (round(delta), round(gap))


def judge(key, ts, cpu, n_abc, path=None, book=None):
    """-> verdict string or None; see module doc.  cpu = abc CPU seconds at ts (epoch s) with n_abc abc processes.  Persists the sample in the state file"""
    path = state_path() if path is None else path
    bk = _load(path) if book is None else book
    ent = bk.get(key) if isinstance(bk.get(key), dict) else None
    if not n_abc:
        if ent is not None:
            bk.pop(key, None)
            if book is None:
                _save(path, bk)
        return None
    if ent is None or cpu < float(ent.get("cpu", 0)) or ts < float(ent.get("t", 0)):
        bk[key] = {"t": ts, "cpu": cpu}                       # first sight, a restart or a clock step: a baseline, no verdict
        if book is None:
            _save(path, bk)
        return None
    gap = ts - float(ent["t"])
    if gap < MIN_GAP_S:
        last = ent.get("last")
        if last and ts - float(last.get("t", 0)) <= KEEP_S:
            return last.get("text")
        return None
    delta = cpu - float(ent["cpu"])
    text = verdict_text(delta, gap) if delta >= GROW_FRAC * gap else None
    bk[key] = {"t": ts, "cpu": cpu}
    if text:
        bk[key]["last"] = {"t": ts, "text": text}
    if book is None:
        _save(path, bk)
    return text
