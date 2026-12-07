#!/usr/bin/env python3
"""ot_input_holder: the running process that protects the SHARED INPUTS (DELETE-SAFETY 12-06).

OWNER rule 6: only a running process / container protects a path.  The current-wave source trees and the counted child views are read for seconds
at a time by many jobs (binders, kit generation, the count), so between two readers nothing "uses" them and the hourly sweep removed them: the HEAD
source snapshot on epyc8 at 16:10 and 17:13 PST (count read 0/13 pin tables), 41 counted views with no live copy.  This service is that running
process: it keeps one open directory descriptor on every listed path that exists on this host.  ot_delete_guard sees the descriptor (/proc/<pid>/fd)
and refuses the directory, everything below it and every directory above it up to the lane.  Nothing else changes: no listing, marker, age or lease
rule; stop the service (or drop a path from the list) and the next sweep deletes the path.

  ot_input_holder.py hold  [--dir D] [--period 30]   run forever: hold every existing directory named in D/*.txt (default ~/.local/state/ot-input-holder/paths.d)
  ot_input_holder.py build KIT_WAVE.json             print the list for the wave: dies.<die>.src / queue_src and every COUNTED prov_view_sources dir
  ot_input_holder.py status                          print the status file (held / listed-but-absent paths)
List lines: an absolute path, optionally TAB reason; '#' comments.  The hub writes paths.d/wave.txt (fleet_live_sync.py, every 2 min); a lane that needs a
shared input held across hosts adds its own file there (and removes it when done).  At most MAX_PATHS paths; only /srv/opentallas-scratch*/claude/<lane>/... paths."""
import glob, json, os, re, resource, sys, time

STATE = os.path.expanduser("~/.local/state/ot-input-holder")
MAX_PATHS = 4000
OK_PATH = re.compile(r"^/srv/opentallas-scratch[0-9]*/claude/[^/]+/.+")


def read_lists(d):
    """-> {path: reason} from every *.txt in d (bad lines dropped, never raises)"""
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
                    if OK_PATH.match(p) and ".." not in p.split("/") and len(out) < MAX_PATHS:
                        out.setdefault(p, (why.strip() or os.path.basename(f))[:120])
        except OSError:
            continue
    return out


def sync(held, want):
    """held {path: fd} is updated in place to match want {path: reason}; -> list of listed paths that do not exist here"""
    for p in [p for p in held if p not in want]:
        try:
            os.close(held.pop(p))
        except OSError:
            pass
    absent = []
    for p in want:
        if p in held:
            try:
                if os.fstat(held[p]).st_nlink > 0 and os.path.isdir(p) and os.path.samestat(os.fstat(held[p]), os.stat(p)):
                    continue
            except OSError:
                pass
            try:
                os.close(held.pop(p))         # removed or replaced under us (restore, re-stage): re-open the new directory
            except OSError:
                pass
        try:
            if os.path.isdir(p) and not os.path.islink(p):
                held[p] = os.open(p, os.O_RDONLY | os.O_DIRECTORY)
            else:
                absent.append(p)
        except OSError:
            absent.append(p)
    return absent


def write_status(state, held, want, absent):
    try:
        os.makedirs(state, exist_ok=True)
        tmp = os.path.join(state, "status.json.tmp")
        with open(tmp, "w") as f:
            json.dump({"t": int(time.time()), "pid": os.getpid(), "listed": len(want), "held": sorted(held), "absent": sorted(absent)}, f, indent=0)
        os.replace(tmp, os.path.join(state, "status.json"))
    except OSError:
        pass


def hold(d, period=30, state=STATE, once=False):
    soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
    try:
        resource.setrlimit(resource.RLIMIT_NOFILE, (min(hard, MAX_PATHS + 256) if hard != resource.RLIM_INFINITY else MAX_PATHS + 256, hard))
    except (ValueError, OSError):
        pass
    held = {}
    os.chdir("/")
    while True:
        want = read_lists(d)
        absent = sync(held, want)
        write_status(state, held, want, absent)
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
    if a[0] == "hold":
        d = a[a.index("--dir") + 1] if "--dir" in a else os.path.join(STATE, "paths.d")
        period = float(a[a.index("--period") + 1]) if "--period" in a else 30
        os.makedirs(d, exist_ok=True)
        hold(d, period)
        return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main())
