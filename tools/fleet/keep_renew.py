#!/usr/bin/env python3
"""FLEET R41 keep-marker audit + renew.  usage: keep_renew.py [--apply] [--hours 6]
For every <root>/claude/<lane>/<entry>/.ot-keep-until and <lane>/.ot-keep-until: classify against now (expired / <6h / wrong format / ok); with --apply rewrite
the first line to now+47h (text kept) when the entry was written in the last RECENT_H hours.  Also: for the CRITICAL lanes, an entry written in the last
RECENT_H hours with no valid marker (and no lane marker) gets one (apply)."""
import os, re, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_marker as M                    # MARKER-READ-1216: the one safe marker read (FIFO, byte, non-directory and message rules)
APPLY = "--apply" in sys.argv
WARN_H = 6.0
NEWDIR = "--newdir" in sys.argv or APPLY
INFRA = {"epyc8-retired-1210","epyc14-retired-1210","rt","rt-data","hub-coord","autopilot","ot-jobs","ot-job-failed-logs","_ot_autoclean_ctl","signed-keep","fleet-ops-r",".push-tmp","lost+found","warm"}
ROOT = os.environ.get("KEEP_RENEW_ROOT", "/srv/opentallas-scratch2/claude")      # env: tests only
# DISK-RECLAIM-R2 12-15 (OWNER: "shorten retention window"): an entry keeps its marker renewed only while a file in it was written in the last
# RECENT_H hours (was 48, and the marker's own rewrite counted as a write, see recently_written).  Measured on epyc14 12-15 (99 GB free, 150 GB
# admission floor): 14 entries / 150 GB pass every other guard and hold no file written in the last 24 h at any depth; their markers lapse at
# their current expiry (<= 47 h) and the sweep can take them.  Anything with a file written in the last 24 h is renewed as before.
RECENT_H = 24
SKIP_ENTRIES = {"AUTO-CLOSE2/he_replay", "AUTO-CLOSE2/he_replay10", "AUTO-CLOSE/qc1c", "AUTO-CLOSE/hdctl_b", "CHANNEL-AUDIT-REPAIR/wt", "DIE-LEVEL-ROWS/t4src", "DIE-LEVEL-ROWS/clip4", "DIE-LEVEL-ROWS/clip16", "DIE-LEVEL-ROWS/fetch"}  # FLEET 12-11: owner-retired dirs (AUTO-CLOSE2) that are being deleted: never re-mark
CRIT = ["DIE-S1-OTHERS","DIE-QC","QC-TILES","explorer-store-r1","EXPLORER-PACKS","HEAD-CTL","LAYERS2","AUTO-CLOSE","COLMERGE-PREP","CHANNEL-AUDIT","QC-REPIN","QC-CL622","COL-CREDIT","PLACE-KV","PLACE-S81-LEAF","PLACE-S81-SVC","HEAD-FIX","PC-REBUILD","SIGN-QC-HEAD","S81-COLMERGE","QC-TOOLS"]
now = float(os.environ.get("KEEP_RENEW_NOW") or time.time()); new = int(now + 47 * 3600)      # env: tests only (a ctime cannot be set back)
host = os.uname().nodename
rows = []; fixed = 0; added = 0

def classify(m):
    # MARKER-READ-1216: was a bare open(m).readline() catching only OSError -- a FIFO at the marker path blocked for ever and a non-UTF-8 marker
    # raised UnicodeDecodeError straight out of the audit.  Instances 5 and 6 of the class PR #63 fixed; read_marker_line owns both rules now.
    txt, mt, state = M.read_marker_line(m)
    if state != M.OK or mt is None: return "unreadable", None
    tok = txt.split()
    if not tok or not tok[0].isdigit() or len(tok[0]) < 9: return "wrong-format", txt
    until = int(tok[0])
    eff = min(until, mt + M.KEEP_MAX_S)
    if eff <= now: return "expired", txt
    if eff - now < WARN_H * 3600: return "expiring<%gh" % WARN_H, txt
    if until - now > 49 * 3600: return "ahead>48h(capped by mtime)", txt
    return "ok", txt

RENEW_TAG = "[renewed by FLEET keep_renew]"

def strip_renew_tags(rest):
    """PR #37 review: every renewal appended a tag and the text was cut at 200 chars, so a marker piled up tags and ended in a cut-off one.
    Remove every tag and a cut-off tail of one; the caller adds exactly one."""
    rest = rest.replace(RENEW_TAG, " ")
    i = rest.rfind("[")
    if i >= 0 and "]" not in rest[i:] and RENEW_TAG.startswith(rest[i:].rstrip()):
        rest = rest[:i]
    return " ".join(rest.split())

def renew(m, txt):
    rest = " ".join((txt or "").split()[1:]) if txt and txt.split() and txt.split()[0].isdigit() else (txt or "").strip()
    rest = strip_renew_tags(rest)
    tmp = m + ".tmp%d" % os.getpid()
    open(tmp, "w").write(("%d %s %s\n" % (new, rest[:200], RENEW_TAG)) if rest else ("%d %s\n" % (new, RENEW_TAG)))
    os.replace(tmp, m)

# FLEET 12-16 (merged-DRC queue roots, PR #67): the queue root (MERGED-DRC*/out, MERGED-DRC*/mdrc<N>) always has a live run writing, so one entry marker on it
# was renewed for ever and held every finished run's bulk below it.  keep_renew no longer renews or adds a marker on a root.  It writes EXPLICIT markers (lane-class
# text, which the guard propagates below the dir) only on the evidence: rec/, every PASS run (whole run) and every run without a final verdict (live, or a
# missing / unreadable / other record: fail closed).  Only a FAIL / ERROR run is left unmarked, so its mgd/ bulk is reclaimable.  Evidence markers are renewed
# unconditionally (they are the owner's "merged-DRC evidence" hold that the old root marker stood for).  Runs sit at <root>/drc/<run> (intel3, mdrc9) or
# <root>/out/drc/<run> (epyc7); rec/ at <root>/rec or <root>/out/rec.
MDRC_ROOT_RX = re.compile(r"(out|mdrc[0-9]*)$")
RECLAIMABLE = ("FAIL", "ERROR")
EVID_TEXT = "merged-DRC evidence (keep_renew, %s)"

def is_mdrc_root(lane, e):
    return lane.startswith("MERGED-DRC") and bool(MDRC_ROOT_RX.match(e))

def run_verdict(d):
    try:
        rec = json.load(open(os.path.join(d, "record.json")))
        v = rec.get("verdict") if isinstance(rec, dict) else None
        return v if isinstance(v, str) else None
    except (OSError, ValueError):
        return None

def _subdirs(base):
    try: names = sorted(os.listdir(base))
    except OSError: return []
    return [os.path.join(base, n) for n in names if os.path.isdir(os.path.join(base, n)) and not os.path.islink(os.path.join(base, n))]

def held_by_process(d):
    """True when a process has d (or a path below it) as its cwd or on its command line, or when that cannot be told (no /proc, nothing readable)"""
    try: pids = [x for x in os.listdir("/proc") if x.isdigit()]
    except OSError: return True
    seen = 0
    for pid in pids:
        try:
            cwd = os.readlink("/proc/%s/cwd" % pid)
            seen += 1
            if cwd == d or cwd.startswith(d + "/"): return True
            if d in open("/proc/%s/cmdline" % pid, "rb").read().decode("utf-8", "replace"): return True
        except OSError: pass
    return seen == 0

def undecided_live(d):
    """an undecided run (no PASS / FAIL / ERROR verdict) is live while a process holds it or a file in it was written in the last RECENT_H hours;
    a scan that cannot tell (None) reads as live (fail closed)"""
    return held_by_process(d) or recently_written(d) is not False

def mdrc_evidence(root):
    """-> {dir: kind} of every dir under a queue root that keeps an explicit marker: every rec/ at any depth, PASS runs, and live undecided runs.
    A stale undecided run is left out (its marker lapses within the 48 h cap)."""
    out = {}
    for dp, dns, fns in os.walk(root):
        depth = dp[len(root):].count("/")
        keep = []
        for n in dns:
            p = os.path.join(dp, n)
            if os.path.islink(p): continue
            if n == "rec": out[p] = "rec"; continue                  # protected whole; not walked
            if depth < 5 and n not in ("drc", "mgd"): keep.append(n)      # runs are handled below; their bulk is not walked here
        dns[:] = keep
    for base in (root, os.path.join(root, "out")):
        drc = os.path.join(base, "drc")
        if os.path.isdir(drc) and not os.path.islink(drc):
            for r in _subdirs(drc):
                v = run_verdict(r)
                if v == "PASS": out[r] = "PASS run"
                elif v not in RECLAIMABLE and undecided_live(r): out[r] = "live or undecided run"
    return out

def entry_is_new(d):
    """True when something INSIDE the entry dir (not the dir's own times) was written in the last 24 h.  The dir's own mtime moves when a marker is
    removed or rewritten there (COORD 12-16: a removed marker made the entry look new and keep_renew re-marked it at once); a really new entry has
    new content, and a copied-in tree carries a copy ctime."""
    try:
        for f in os.listdir(d):
            if f.startswith(".ot-keep-until"): continue
            try:
                if now - written_at(os.lstat(os.path.join(d, f))) < 24 * 3600: return True
            except OSError: pass
    except OSError: pass
    return False

def has_valid(d):
    m = os.path.join(d, ".ot-keep-until")
    return os.path.isfile(m) and classify(m)[0] in ("ok", "ahead>48h(capped by mtime)", "expiring<%gh" % WARN_H)

# keep_renew_all.sh kills a host's run at 280 s, and a killed run renews nothing after the kill point: one entry may walk ENTRY_BUDGET_S, the run
# WALK_BUDGET_S in all.  Past either the answer is "cannot tell" (None): an existing marker is renewed (never dropped on a slow scan), no new one is added.
WALK_BUDGET_S = float(os.environ.get("KEEP_RENEW_WALK_BUDGET_S", "200"))
ENTRY_BUDGET_S = float(os.environ.get("KEEP_RENEW_ENTRY_BUDGET_S", "30"))
walk_spent = [0.0]

# COORD review 12-16: a full walk of a big idle entry every 10 min spent the run's budget, and every entry after it read "cannot tell" (= renewed).
# An entry found idle is remembered for CACHE_S.  The renewal of an existing marker never uses that in the marker's last CACHE_S (a fresh walk always
# comes before it can lapse), and a change of the entry dir itself (an entry added or removed at the top) drops it.
CACHE_S = float(os.environ.get("KEEP_RENEW_CACHE_S", "3600"))
CACHE_F = os.environ.get("KEEP_RENEW_STATE", os.path.expanduser("~/.local/state/keep-renew/idle.json"))
try:
    idle_cache = json.load(open(CACHE_F))
except (OSError, ValueError):
    idle_cache = {}

def written_at(st):
    # COORD review 12-16: mtime alone missed a tree landed by cp -a / rsync -a / tar x (old mtimes, ctime = the copy)
    return max(st.st_mtime, st.st_ctime)

def top_stamp(d):
    try:
        st = os.lstat(d)
        return [st.st_mtime_ns, st.st_ino]
    except OSError:
        return None

def marker_left_s(m):
    # MARKER-READ-1216: same read as classify above, through the one helper (a FIFO here blocked for ever; the 172800 was a third copy of the cap)
    line, mt, state = M.read_marker_line(m)
    if state != M.OK or mt is None:
        return 0
    try:
        return min(int(line.split()[0]), mt + M.KEEP_MAX_S) - now
    except (ValueError, IndexError):
        return 0

def recently_written(d, may_cache=True):
    """True when a file or a sub-directory at any depth was written (mtime or ctime) in the last RECENT_H hours, False when none was, None when the
    walk ran out of budget.  The marker itself is not work: renew() rewrites it (and so touches d's own times), and counting it made every marked
    entry "written" again at each renewal, so it was held for ever.  The whole tree is read (it was the first 300 files of each dir, 3 levels
    deep, which the marker's own write hid); the walk stops at the first recent file."""
    c = idle_cache.get(d)
    if may_cache and c and now - c[0] < CACHE_S and c[1] == top_stamp(d):
        return False
    t0 = time.time()
    left = lambda: min(ENTRY_BUDGET_S, WALK_BUDGET_S - walk_spent[0]) - (time.time() - t0)
    try:
        if left() <= 0: return None
        for dp, dns, fns in os.walk(d):
            try:
                if dp != d and now - written_at(os.lstat(dp)) < RECENT_H * 3600: return True
            except OSError: pass
            for i, f in enumerate(fns):
                if f.startswith(".ot-keep-until"): continue
                try:
                    if now - written_at(os.lstat(os.path.join(dp, f))) < RECENT_H * 3600: return True
                except OSError: pass
                if i % 1000 == 999 and left() <= 0: return None
            if left() <= 0: return None
    finally:
        walk_spent[0] += time.time() - t0
    idle_cache[d] = [now, top_stamp(d)]
    return False

for lane in sorted(os.listdir(ROOT)):
    lp = os.path.join(ROOT, lane)
    if not os.path.isdir(lp) or os.path.islink(lp): continue
    cands = [lp]
    evid = {}
    for e in sorted(os.listdir(lp)):
        ep = os.path.join(lp, e)
        if not os.path.isdir(ep) or os.path.islink(ep) or (lane + "/" + e) in SKIP_ENTRIES: continue
        if is_mdrc_root(lane, e):
            ev = mdrc_evidence(ep); evid.update(ev); cands += sorted(ev)      # the root gets no marker; a FAIL / ERROR run none
        else: cands.append(ep)
    lane_ok = has_valid(lp)
    for d in cands:
        m = os.path.join(d, ".ot-keep-until")
        if os.path.isfile(m):
            c, txt = classify(m)
            if c != "ok":
                rows.append((host, os.path.relpath(m, ROOT), c))
                # the lane marker stays renewed unconditionally (COORD 12-16, until the owner rules otherwise); None = cannot tell = renew
                if APPLY and c in ("expired", "wrong-format", "expiring<%gh" % WARN_H, "unreadable") and (
                        d == lp or d in evid or recently_written(d, may_cache=marker_left_s(m) > CACHE_S) is not False):
                    try: renew(m, txt); fixed += 1
                    except OSError as e: rows.append((host, os.path.relpath(m, ROOT), "RENEW-FAILED %s" % e))
        elif d != lp and not lane_ok and lane not in INFRA and d not in evid and NEWDIR and entry_is_new(d):
            rows.append((host, os.path.relpath(d, ROOT), "NEWDIR-NO-MARKER"))
            if APPLY:
                try:
                    open(m, "w").write("%d [FLEET keep_renew: new lane-root entry < 24 h, auto marker]\n" % int(now + 30 * 3600)); added += 1
                except OSError as e: rows.append((host, os.path.relpath(d, ROOT), "ADD-FAILED %s" % e))
        elif d in evid:
            rows.append((host, os.path.relpath(d, ROOT), "MDRC-EVIDENCE-NO-MARKER"))
            if APPLY:
                try:
                    open(m, "w").write("%d %s\n" % (new, EVID_TEXT % evid[d])); added += 1
                except OSError as e: rows.append((host, os.path.relpath(d, ROOT), "ADD-FAILED %s" % e))
        elif d != lp and lane in CRIT and not lane_ok and recently_written(d) is True:
            rows.append((host, os.path.relpath(d, ROOT), "CRIT-NO-MARKER"))
            if APPLY:
                try:
                    open(m, "w").write("%d [FLEET keep_renew: critical lane entry written < %d h, no marker]\n" % (new, RECENT_H)); added += 1
                except OSError as e: rows.append((host, os.path.relpath(d, ROOT), "ADD-FAILED %s" % e))
if APPLY:
    try:
        os.makedirs(os.path.dirname(CACHE_F), exist_ok=True)
        with open(CACHE_F + ".tmp", "w") as f:
            json.dump({k: v for k, v in idle_cache.items() if now - v[0] < CACHE_S}, f)
        os.replace(CACHE_F + ".tmp", CACHE_F)
    except OSError:
        pass
json.dump({"host": host, "now": int(now), "apply": APPLY, "renewed": fixed, "added": added, "rows": rows}, sys.stdout)
