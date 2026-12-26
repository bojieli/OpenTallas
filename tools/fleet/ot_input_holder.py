#!/usr/bin/env python3
"""ot_input_holder: the running process that protects the SHARED INPUTS (DELETE-SAFETY 12-06).

OWNER rule 6: only a running process / container protects a path.  The current-wave source trees and the counted child views are read for seconds
at a time by many jobs (binders, kit generation, the count), so between two readers nothing "uses" them and the hourly sweep removed them: the HEAD
source snapshot on epyc8 at 16:10 and 17:13 PST (count read 0/13 pin tables), 41 counted views with no live copy.  This service is that running
process: it keeps one open descriptor on every listed path (a folder or one file) that exists on this host.  ot_delete_guard sees the descriptor (/proc/<pid>/fd)
and refuses the directory, everything below it and every directory above it up to the lane.  Nothing else changes: no listing, marker, age or lease
rule; stop the service (or drop a path from the list) and the next sweep deletes the path.

  ot_input_holder.py hold  [--dir D] [--period 30]   run forever: hold every existing directory named in D/*.txt (default ~/.local/state/ot-input-holder/paths.d)
  ot_input_holder.py build KIT_WAVE.json             print the list for the wave: dies.<die>.src / queue_src and every COUNTED prov_view_sources dir
  ot_input_holder.py status                          print the status file (held / listed-but-absent paths)
RELEASE (TOOLFIX 12-23): the automatic KIT RULE (a kit < 24 h old, or with a late-stage database < 48 h old and no ROUTED record) holds a dead arm until it ages out.  A line in
releases.d/*.txt (next to paths.d, same line format) releases that kit path AND everything below it from the kit rule on the next period; the holder closes its descriptors, and
ot-delete then judges only real processes.  It never releases a paths.d line or an auto-export-pending kit.  The releasing party (COORD / FLEET-FIX / the lane) is responsible
that the arm is dead; ot-delete still refuses a path a running process uses.
List lines: an absolute path, optionally TAB reason; '#' comments.  The hub writes paths.d/wave.txt (fleet_live_sync.py, every 2 min); a lane that needs a
shared input held across hosts adds its own file there (and removes it when done).  At most MAX_PATHS paths and as many open
files as the service may have; a path beyond either limit is reported (status.json not_held, service log, `check`, ot-run --status), never dropped silently; only /srv/opentallas-scratch*/claude/<lane>/... paths."""
import errno, glob, json, os, re, resource, stat, subprocess, sys, time

STATE = os.path.expanduser("~/.local/state/ot-input-holder")
MAX_PATHS = 100000          # lines read; until 12-25 4,000, and the rest was dropped silently with epyc7 and epyc13 at 3,600
TOO_MANY = "over MAX_PATHS"
FD_SPARE = 64               # descriptors the holder keeps for its own files
OK_PATH = re.compile(r"^/srv/opentallas-scratch[0-9]*/claude/[^/]+/.+")


def read_lists(d, dropped=None):
    """-> {path: reason} from every *.txt in d (bad lines dropped, never raises).  dropped (a list), when given, receives "file<TAB>line<TAB>why" for every
    path line that holds nothing (OPS-LANE 12-14: a lane-dir line such as /srv/.../claude/<lane> failed OK_PATH silently and protected nothing)."""
    out = {}
    for f in sorted(glob.glob(os.path.join(d, "*.txt"))):
        try:
            with open(f, errors="replace") as fh:
                for line in fh:
                    line = line.rstrip("\n")
                    if not line.strip() or line.lstrip().startswith("#"):
                        continue
                    p, _, why = line.partition("\t")
                    p = p.strip().rstrip("/")
                    if OK_PATH.match(p) and ".." not in p.split("/") and (p in out or len(out) < MAX_PATHS):
                        out.setdefault(p, (why.strip() or os.path.basename(f))[:120])
                    elif dropped is not None:
                        dropped.append("%s\t%s\t%s" % (os.path.basename(f), p[:200], "not under /srv/opentallas-scratch*/claude/<lane>/<dir>: lists a lane dir or a bad path, holds nothing" if not OK_PATH.match(p) else TOO_MANY if ".." not in p.split("/") else "dotdot"))
        except OSError:
            continue
    return out


def holdable(p):
    """a folder or a regular file, never through a symlink (a line may name one database file: until 12-25 such a line held nothing and was only listed as absent)"""
    try:
        m = os.lstat(p).st_mode
    except OSError:
        return False
    return stat.S_ISDIR(m) or stat.S_ISREG(m)


def sync(held, want, room=None, full=None):
    """held {path: fd} is updated in place to match want {path: reason}; -> list of listed paths that do not exist here.
    full (a list) receives the paths that exist but found no free descriptor: at most `room` are held, the first ones of want (paths.d lines before kit-rule kits)"""
    if room is not None and len(want) > room:         # a kit-rule hold gives its descriptor to an explicit line
        first = [p for p in want if p in held or holdable(p)][:room]
        first = set(first)
        for p in [p for p in held if p not in first]:
            os.close(held.pop(p))
    for p in [p for p in held if p not in want]:
        try:
            os.close(held.pop(p))
        except OSError:
            pass
    absent = []
    for p in want:
        if p in held:
            try:
                if os.fstat(held[p]).st_nlink > 0 and holdable(p) and os.path.samestat(os.fstat(held[p]), os.stat(p)):
                    continue
            except OSError:
                pass
            try:
                os.close(held.pop(p))         # removed or replaced under us (restore, re-stage): re-open the new directory
            except OSError:
                pass
        try:
            if holdable(p) and room is not None and len(held) >= room:
                if full is not None:
                    full.append(p)
            elif holdable(p):
                held[p] = os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC)
            else:
                absent.append(p)
        except OSError as e:
            if full is not None and e.errno in (errno.EMFILE, errno.ENFILE):
                full.append(p)
            else:
                absent.append(p)
    return absent


# KIT HOLD 12-07 (Codex R17: a route that finishes waits for its stage-1 record and export with no process in its kit, and cleanup
# reclaimed such kits): every kit of this host is held from generation through route, record and export.
KIT_GLOBS = ("claude/ot-jobs/*/work", "claude/kw43-wave-*/runs/*/kit-wave/*/*/items/*/gen/*",
             "claude/kw43-wave-*/runs/*/kit-wave/*/*/items/*/attempt_*/gen/*", "claude/kw43-wave-*/runs/*/kit-wave/*/*/private/*/*/gen/*",
             "claude/kw43-wave-*/runs/*/kit-wave/*/*/private/*/*", "claude/*/kit", "claude/*/*/kit", "claude/*/gen/*", "claude/*/*/gen/*",
             "claude/*/*/*/gen/*")
KIT_ODBS = ("run/results/asap7/*/base/6_final.odb", "run/results/asap7/*/base/5_*.odb", "run/results/asap7/*/base/4_cts.odb")
NEW_KIT_H, ROUTED_H, AFTER_RECORD_H = 24, 48, 6


def keep_kit(k, now):
    """a kit is held while it is new (config.mk < 24 h: queued for route) or has a late-stage database < 48 h old whose stage-1 record
    is missing or younger than 6 h (the export is asynchronous and reads the database from this host)"""
    try:
        cfg = os.path.getmtime(os.path.join(k, "config.mk"))
    except OSError:
        return ""
    odbs = [f for pat in KIT_ODBS for f in glob.glob(os.path.join(glob.escape(k), pat))]
    newest = 0
    for f in odbs:
        try:
            newest = max(newest, os.path.getmtime(f))
        except OSError:
            pass
    done = []
    for r in glob.glob(os.path.join(glob.escape(k), "stage1*", "signoff.json")):
        try:
            with open(r) as fh:
                if json.load(fh).get("tier") == "ROUTED":
                    done.append(os.path.getmtime(r))
        except (OSError, ValueError):
            pass
    if done and now - max(done) > AFTER_RECORD_H * 3600:
        return ""
    if newest and now - newest < ROUTED_H * 3600:
        return "kit with a late-stage database"
    if now - cfg < NEW_KIT_H * 3600:
        return "new kit"
    return ""


def route_kits(roots=None, now=None):
    now = time.time() if now is None else now
    roots = glob.glob("/srv/opentallas-scratch*") if roots is None else roots
    out = {}
    for root in roots:
        for pat in KIT_GLOBS:
            for k in glob.iglob(os.path.join(root, pat)):
                why = keep_kit(k, now)
                if why:
                    out[k] = why
    return out


def unexported_kits(spool=None):
    """a kit named by an auto-export spool file (queued or failed) is held until the export removes the file"""
    spool = os.path.expanduser("~/.local/state/ot-auto-export/spool") if spool is None else spool
    out = {}
    for f in glob.glob(os.path.join(spool, "*.json")) + glob.glob(os.path.join(spool, "failed", "*.json")):
        try:
            with open(f) as fh:
                so = json.load(fh)["signoff"]
        except (OSError, ValueError, KeyError, TypeError):
            continue
        k = os.path.dirname(os.path.dirname(so))
        if os.path.isdir(k):
            out[k] = "auto-export pending"
    return out


def read_releases(rd):
    """-> {path: reason} from every *.txt in rd (the releases.d next to paths.d): an absolute /srv/opentallas-scratch*/claude/<lane>/... path, optionally TAB reason.  A bad line is
    ignored (never widens a release).  TOOLFIX 12-23 (FLEET-FIX / COORD: 53 / 46 / 63 / 38 / 48 kit-rule holds on epyc7 / 8 / 9 / 10 / 13 blocked ot-delete of dead arms for up to 48 h)"""
    out = {}
    for f in sorted(glob.glob(os.path.join(rd, "*.txt"))):
        try:
            with open(f, errors="replace") as fh:
                for line in fh:
                    line = line.rstrip("\n")
                    if not line.strip() or line.lstrip().startswith("#"):
                        continue
                    p, _, why = line.partition("\t")
                    p = p.strip().rstrip("/")
                    if OK_PATH.match(p) and ".." not in p.split("/") and len(out) < MAX_PATHS:
                        out.setdefault(p, (why.strip() or os.path.basename(f))[:120])
        except OSError:
            continue
    return out


def want_with_kits(want, kits, released, over=None):
    """the holder's want list with the automatic KIT-RULE holds added: a kit path equal to or BELOW a released path (releases.d) is not held; an explicit paths.d line
    (already in want) is never released, and neither is an auto-export hold ('auto-export pending': the export still has to read it).  -> (want, released_kits)"""
    gone = []
    for p, why in kits.items():
        if p in want:
            continue                                  # an explicit paths.d line holds it whatever the kit rule says
        if why != "auto-export pending" and any(p == r or p.startswith(r + "/") for r in released):
            gone.append(p)
            continue
        if len(want) < MAX_PATHS:
            want.setdefault(p, why)
        elif over is not None:
            over.append(p)
    return want, gone


def write_status(state, held, want, absent, released=(), full=(), room=None):
    try:
        os.makedirs(state, exist_ok=True)
        tmp = os.path.join(state, "status.json.tmp")
        with open(tmp, "w") as f:
            json.dump({"t": int(time.time()), "pid": os.getpid(), "listed": len(want), "held": sorted(held), "absent": sorted(absent), "kit_released": sorted(released)[:200],
                       "not_held": len(full), "not_held_examples": list(full)[:20], "room": room}, f, indent=0)
        os.replace(tmp, os.path.join(state, "status.json"))
    except OSError:
        pass


def full_text(n, examples, held, room):
    return ("HOLDER-FULL %s: %d listed path(s) are NOT held and nothing protects them, e.g. %s (%d held, room for %s open files). Name folders instead of files, or raise "
            "LimitNOFILE of ot-input-holder.service" % (os.uname()[1], n, ", ".join(list(examples)[:3]), held, room)) if n else "HOLDER-FULL %s: over, all listed paths are held" % os.uname()[1]


def hold(d, period=30, state=STATE, once=False, releases=None):
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    try:
        soft = min(hard, MAX_PATHS + 256) if hard != resource.RLIM_INFINITY else MAX_PATHS + 256
        resource.setrlimit(resource.RLIMIT_NOFILE, (soft, hard))
    except (ValueError, OSError):
        soft = resource.getrlimit(resource.RLIMIT_NOFILE)[0]
    room, last_full = soft - FD_SPARE, 0
    rel_dir = releases or os.path.join(os.path.dirname(os.path.abspath(d.rstrip("/"))), "releases.d")      # next to paths.d
    held = {}
    kits, t_kits = {}, 0.0
    last_dropped = None
    os.chdir("/")
    while True:
        dropped = []
        want = read_lists(d, dropped)
        if dropped != last_dropped:                       # WARN once per change, not every period
            last_dropped = dropped
            try:
                with open(os.path.join(state, "dropped.log"), "a") as lg:
                    for x in dropped:
                        lg.write("%s WARN dropped %s\n" % (time.strftime("%F %T"), x))
            except OSError:
                pass
        if time.time() - t_kits > 180 and not once:
            try:
                kits = {**route_kits(), **unexported_kits()}
            except OSError:
                pass
            t_kits = time.time()
        full = [x.split("\t")[1] for x in dropped if x.endswith(TOO_MANY)]
        want, gone = want_with_kits(want, kits, read_releases(rel_dir), full)
        absent = sync(held, want, room, full)
        if len(full) != last_full:                        # to the service log, once per change
            last_full = len(full)
            print(full_text(len(full), full, len(held), room), file=sys.stderr, flush=True)
        write_status(state, held, want, absent, gone, full, room)
        if once:
            return held
        time.sleep(period)


def build(cfg):
    """kit_wave.json -> {path: reason}: the source tree every die of the wave binds / generates / counts from, and every counted child view dir"""
    out = {}
    for die, d in sorted((cfg.get("dies") or {}).items()):
        if not isinstance(d, dict):
            continue
        for k in ("src", "queue_src"):
            v = d.get(k)
            if isinstance(v, str) and OK_PATH.match(v):
                out.setdefault(v.rstrip("/"), "wave %s %s" % (die, k))
        for m, srcs in sorted((d.get("prov_view_sources") or {}).items()):
            for e in srcs if isinstance(srcs, list) else []:
                if isinstance(e, dict) and isinstance(e.get("dir"), str) and OK_PATH.match(e["dir"]) \
                        and ("COUNTED" in str(e.get("job", "")) or e.get("counted")):
                    out.setdefault(e["dir"].rstrip("/"), "counted view %s/%s" % (die, m))
    return out


def holder_procs(proc="/proc"):
    """pids of running `ot_input_holder.py hold` processes (cmdline scan of /proc; skips this process)"""
    out = []
    for d in glob.glob(os.path.join(proc, "[0-9]*")):
        try:
            argv = open(os.path.join(d, "cmdline"), "rb").read().split(b"\0")
        except OSError:
            continue
        if any(a.endswith(b"ot_input_holder.py") for a in argv) and b"hold" in argv and int(os.path.basename(d)) != os.getpid():
            out.append(int(os.path.basename(d)))
    return sorted(out)


def check(state=None, max_age=300.0, now=None, restart=False, runner=None, procs=None):
    """FLEET-FIX 12-23 dead-man: (ok, message).  The holder is alive when status.json is younger than max_age seconds AND its pid is a live process.
    epyc7 ran 6 days with no holder (service stopped 12-17 02:06Z, a stray status writer until 12-23 07:01Z) and intel2's has been dead since 12-16
    without anyone seeing it.  restart=True runs `systemctl --user start ot-input-holder.service` (the original start; idempotent) when it is dead."""
    state = state or STATE
    now = time.time() if now is None else now
    try:
        st = json.load(open(os.path.join(state, "status.json")))
        age, pid = now - float(st["t"]), int(st["pid"])
    except (OSError, ValueError, KeyError) as e:
        age, pid, st = None, None, None
        why = "no readable status.json (%s)" % e
    else:
        alive = os.path.exists("/proc/%d" % pid)
        if alive and age <= max_age and st.get("not_held"):
            return False, full_text(st["not_held"], st.get("not_held_examples") or [], len(st.get("held", [])), st.get("room"))
        if alive and age <= max_age:
            return True, "holder alive pid %d, status %.0f s old, %d held / %d absent" % (pid, age, len(st.get("held", [])), len(st.get("absent", [])))
        why = "pid %d %s, status %.0f s old (max %.0f)" % (pid, "alive" if alive else "DEAD", age, max_age)
    running = holder_procs() if procs is None else procs
    if running:     # a holder process exists (hand-started, or status.json unwritable / stale): never start a second one over it
        return False, "HOLDER-STALE %s: %s; but `ot_input_holder.py hold` runs as pid %s: not restarting" % (os.uname()[1], why, ",".join(map(str, running)))
    msg = "HOLDER-DEAD %s: %s" % (os.uname()[1], why)
    if restart:
        runner = runner or (lambda c: subprocess.run(c, check=False).returncode)
        rc = runner(["systemctl", "--user", "start", "ot-input-holder.service"])
        msg += "; restart rc=%s" % rc
    return False, msg


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 0 if a else 2
    if a[0] == "build":
        with open(a[1]) as f:
            for p, why in sorted(build(json.load(f)).items()):
                print("%s\t%s" % (p, why))
        return 0
    if a[0] == "status":
        try:
            print(open(os.path.join(STATE, "status.json")).read())
        except OSError as e:
            print("no status: %s" % e); return 1
        return 0
    if a[0] == "check":     # dead-man: exit 1 + HOLDER-DEAD line when the holder is not running; --restart starts the systemd unit; for a timer / cron
        ok, msg = check(max_age=float(a[a.index("--max-age") + 1]) if "--max-age" in a else 300.0, restart="--restart" in a)
        print(msg)
        if not ok:
            try:
                with open(os.path.join(STATE, "deadman.log"), "a") as fh:
                    fh.write("%s %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%S%z"), msg))
            except OSError:
                pass
        return 0 if ok else 1
    if a[0] == "hold":
        d = a[a.index("--dir") + 1] if "--dir" in a else os.path.join(STATE, "paths.d")
        period = float(a[a.index("--period") + 1]) if "--period" in a else 30
        os.makedirs(d, exist_ok=True)
        hold(d, period)
        return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main())
