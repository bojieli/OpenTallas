#!/usr/bin/env python3
"""fix_live: answer "is fix F live for run R?" in one line, instead of an hour of archaeology (RT-PIN-TRUTH 12-16).

Why this exists.  A merge to main reaches a job through four hops, and three of them stall silently:

    main  --(ot-tools-sync cut, hub only)-->  rt/<sha12>  --(rsync per host)-->  <host>:rt/current
          --(resolved once at unit start)-->  the job's OT_TOOLSTALE_RT  --(shutil.copyfile at kit gen)-->  the kit's own copy

On 12-16 every one of those hops was stalled at once: rt/current had not moved since 02:48 PST because the hub sat 14 GB
under OT_RT_MIN_FREE_GB, 931 live processes were spread over 46 different pinned snapshots, and 3,734 kit copies of one
tool file carried 5 different versions of it, none of them the merged one.  "The fix has landed" was true of main and of
nothing else, and finding that out took a day.  A fix that cannot be checked will be re-broken.

What makes the answer cheap: an rt snapshot is NAMED by the main commit it was cut from -- rt/5bedadaebd82 is
main 5bedadaebd821df9e3eb4de877385273707e12d7 (ot-tools-sync writes RT/<sha12>; verified against 1,599 manifests on four
hosts, 0 mismatches).  So a run record's own `rt_pinned` already says which main commit that run is executing, and
"is fix F live for run R" is one ancestry test.  Nothing read that field until now.

    tools/fleet/fix_live.py --fix f691df88af0                     # every local run record
    tools/fleet/fix_live.py --fix f691df88af0 --hosts epyc7,epyc9 # over ssh, per host
    tools/fleet/fix_live.py --fix f691df88af0 --run otrun-loved-redfish-1182233
    tools/fleet/fix_live.py --fix f691df88af0 --running-only --json

Verdicts, per run:
    LIVE        the fix commit is an ancestor of the main commit the run's pinned snapshot was cut from
    NOT-LIVE    it is not: the run predates the fix and will never see it, however many times main is re-promoted
    GONE        the pinned tree no longer exists on that host, so the run is not executing any known commit and
                promotion cannot reach it either (it needs a relaunch, not a sync)
    UNKNOWN     no pin recorded, or the named commit is not in this repository -- never reported as LIVE

Exit 0 only when at least one run is LIVE and none is NOT-LIVE or GONE; 1 when a run is NOT-LIVE or GONE; 2 on a
usage/input error OR when nothing could be examined; 3 when runs were examined but none is LIVE (every one UNKNOWN:
"could not tell" is not a pass, so a script that gates on rc 0 cannot read it as one).  A check that cannot tell "nothing to check" from "the thing is
missing" is a failing check, so an empty record set is an error, never a pass, and every run reports the SIZE of what
was read (bytes of its record).  stdlib only.
"""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys

SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
RECORD_DIR = os.path.expanduser(os.environ.get("OT_STATUS_DIR", "~/.local/state/ot-status"))
# RT-PIN-TRUTH 12-16: a private spec freezes its OWN tools_rt at creation, from the item's src-tree gen pin, the
# scheduler's rt, or an explicit --rt (private_rt_fields: "--rt ... instead of the scheduler's rt or the item's
# src-tree gen pin").  A run record cannot answer for a spec, and on 12-16 that gap cost a day: 592 specs carried a
# 13-day-old snapshot whose schema rejected a key two later gates required, and two readers reasoned about where the
# pin came from FROM THE CODE and both got it wrong.  Reading the artifact is what settled it, so --specs reads it.
SPEC_DIRS = [p for p in os.environ.get(
    "OT_SPEC_DIRS",
    os.path.expanduser("~/coord/autopilot/private_specs")
    + ":/srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs").split(":") if p]
REPO = os.environ.get("MQ_REPO", "/srv/opentallas-scratch2/claude/mq1/repo")
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", "-o", "ControlPath=none"]


class InputError(Exception):
    pass


def snapshot_commit(rt_pinned):
    """the main commit an rt snapshot was cut from: its directory name is that commit's first 12 hex (ot-tools-sync
    writes RT/<sha12>).  -> the sha12, or "" when rt_pinned is empty or is not an rt/<sha> path."""
    if not rt_pinned:
        return ""
    base = os.path.basename(str(rt_pinned).rstrip("/"))
    return base if SHA_RE.match(base) and len(base) >= 12 else ""


def git(repo, *args, check=False):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if check and r.returncode:
        raise InputError(f"git {' '.join(args)} in {repo}: {r.stderr.strip() or r.returncode}")
    return r


def have_commit(repo, sha):
    return git(repo, "cat-file", "-e", f"{sha}^{{commit}}").returncode == 0


def is_ancestor(repo, fix, head):
    """True when `fix` is an ancestor of `head` (a commit is its own ancestor), False when it is not.
    Raises InputError when either commit is unknown here, so an unknown commit is never silently 'not live'."""
    for s in (fix, head):
        if not have_commit(repo, s):
            raise InputError(f"commit {s} is not in {repo}")
    return git(repo, "merge-base", "--is-ancestor", fix, head).returncode == 0


def pid_start(pid, proc="/proc"):
    """field 22 of /proc/<pid>/stat (ticks since boot): tells a reused pid from the original.  Same reading as ot_status."""
    try:
        s = open(f"{proc}/{pid}/stat").read()
        return int(s[s.rindex(")") + 2:].split()[19])
    except (OSError, ValueError, IndexError):
        return None


def alive(rec, proc="/proc"):
    """is this record's client process STILL RUNNING on this host?  A record says state=running until its client
    finalises it, and a client that dies hard never does -- 864 of 1,364 'running' records on three hosts were stale
    on 12-16.  Judging a tool tree by the record's own word would be a vacuous check, so the pid is read for real.
    -> True / False, or None when the record carries no pid (undecidable, never reported as alive)."""
    pid = rec.get("pid")
    if not isinstance(pid, int) or pid <= 0:
        return None
    start = pid_start(pid, proc)
    if start is None:
        return False
    want = rec.get("pid_start")
    return True if want is None else start == want


def read_records(directory, run=None):
    """-> (records, n_files, n_unreadable).  Each record keeps `_file` and `_bytes` so every row can report its size."""
    recs, unreadable = [], 0
    try:
        names = sorted(os.listdir(directory))
    except OSError as e:
        raise InputError(f"{directory}: {e.strerror or e}")
    files = [n for n in names if n.endswith(".json") and not n.startswith(".")]
    for n in files:
        p = os.path.join(directory, n)
        try:
            raw = open(p, "rb").read()
            rec = json.loads(raw)
        except (OSError, ValueError):
            unreadable += 1
            continue
        if not isinstance(rec, dict):
            unreadable += 1
            continue
        rec["_file"], rec["_bytes"] = p, len(raw)
        if run and run not in (rec.get("name") or "") and run not in (rec.get("cmd") or "") and run not in p:
            continue
        recs.append(rec)
    return recs, len(files), unreadable


def read_specs(dirs, sel=None):
    """Private specs as records: the spec's own frozen tools_rt is the pin.  -> (records, n_files, n_unreadable).
    A spec with no tools_rt runs the tree's own tools and is reported UNKNOWN, never LIVE."""
    out, nfiles, bad = [], 0, 0
    missing = []
    for d in dirs:
        if not os.path.isdir(d):
            missing.append(d)
            continue
        for root, _, names in os.walk(d):
            if "spec.json" not in names:
                continue
            p = os.path.join(root, "spec.json")
            nfiles += 1
            try:
                raw = open(p, "rb").read()
                s = json.loads(raw)
                if not isinstance(s, dict):
                    raise ValueError
            except (OSError, ValueError):
                bad += 1
                continue
            rel = os.path.relpath(root, d)
            rec = dict(name=rel, host="", state="spec", pid=None, rt_pinned=str(s.get("tools_rt") or ""),
                       cmd=f"{s.get('die') or '?'}/{s.get('item') or '?'}", _file=p, _bytes=len(raw), _alive=None)
            if sel and sel not in rel and sel not in rec["cmd"] and sel not in p:
                continue
            out.append(rec)
    if missing and nfiles == 0:
        raise InputError(f"no spec directory exists ({', '.join(missing)}): nothing to check is not a pass")
    return out, nfiles, bad


def judge(rec, fix, repo, host="", exists=None):
    """-> one row: verdict, the main commit this run executes, and the size of the record it came from."""
    pin = rec.get("rt_pinned") or ""
    sha = snapshot_commit(pin)
    live = rec.get("_alive")
    row = dict(host=host or rec.get("host") or "", run=rec.get("name") or os.path.basename(rec.get("_file", "")),
               state=("running" if live else "stale-record") if rec.get("state") == "running" else (rec.get("state") or ""),
               alive=live, rt_pinned=pin, rt_commit=sha, bytes=rec.get("_bytes", 0),
               cmd=(rec.get("cmd") or "")[:120])
    if not sha:
        if pin:
            row.update(verdict="UNKNOWN", why=f"pin {pin!r} is not an rt/<sha> path")
        elif rec.get("state") == "spec":
            row.update(verdict="UNKNOWN", why="spec records no tools_rt: the tree runs its own tools, so no rt snapshot answers for it")
        else:
            row.update(verdict="UNKNOWN", why="no rt pin recorded for this run")
        return row
    if exists is False:
        what = "spec" if rec.get("state") == "spec" else "run"
        row.update(verdict="GONE", why=f"pinned tree {pin} no longer exists on {row['host'] or 'this host'}: "
                                       f"the {what} names a deleted tool tree, and no promotion can reach it"
                                       + (" (ot-tools-sync materialize it, or repoint the pin)" if what == "spec"
                                          else ", so it needs a relaunch"))
        return row
    try:
        live = is_ancestor(repo, fix, sha)
    except InputError as e:
        row.update(verdict="UNKNOWN", why=str(e))
        return row
    row.update(verdict="LIVE" if live else "NOT-LIVE",
               why=f"{fix[:12]} is{'' if live else ' not'} an ancestor of main {sha}")
    return row


SPEC_SCRIPT = (
    "import json,os,sys\n"
    "dirs=[p for p in os.environ.get('OT_SPEC_DIRS','').split(':') if p]\n"
    "out=[];n=0;bad=0;missing=[]\n"
    "for d in dirs:\n"
    "    if not os.path.isdir(d): missing.append(d); continue\n"
    "    for root,_,names in os.walk(d):\n"
    "        if 'spec.json' not in names: continue\n"
    "        p=os.path.join(root,'spec.json');n+=1\n"
    "        try:\n"
    "            b=open(p,'rb').read();s=json.loads(b)\n"
    "            if not isinstance(s,dict): raise ValueError\n"
    "        except Exception: bad+=1;continue\n"
    "        pin=str(s.get('tools_rt') or '')\n"
    "        out.append({'name':os.path.relpath(root,d),'host':'','state':'spec','pid':None,'rt_pinned':pin,\n"
    "                    'cmd':str(s.get('die') or '?')+'/'+str(s.get('item') or '?'),'_file':p,'_bytes':len(b),\n"
    "                    '_alive':None,'_exists':os.path.isdir(pin) if pin else None})\n"
    "print(json.dumps({'records':out,'files':n,'unreadable':bad,'missing':missing}))\n")


def remote_specs(host, sel=None, spec_dirs=None):
    """read a host's private specs over ssh.  -> (records, n_files, n_unreadable, 0)"""
    dirs = ":".join(spec_dirs or SPEC_DIRS)
    r = subprocess.run([*SSH, host, f"OT_SPEC_DIRS={shlex.quote(dirs)} python3 -I -c {shlex.quote(SPEC_SCRIPT)}"],
                       capture_output=True, text=True)
    if r.returncode or not r.stdout.strip():
        raise InputError(f"{host}: reading private specs failed (rc {r.returncode}): {r.stderr.strip()[:200]}")
    try:
        d = json.loads(r.stdout.splitlines()[-1])
    except ValueError:
        raise InputError(f"{host}: private specs came back unparseable: {r.stdout[:200]!r}")
    if d["files"] == 0 and d.get("missing"):
        raise InputError(f"{host}: no spec directory exists ({', '.join(d['missing'])}): nothing to check is not a pass")
    recs = d["records"]
    if sel:
        recs = [x for x in recs if sel in (x.get("name") or "") or sel in (x.get("cmd") or "")]
    return recs, d["files"], d["unreadable"], 0


def remote_records(host, run=None, running_only=False):
    """read a host's run records over ssh.  -> (records, n_files, n_unreadable); each record carries `_exists`."""
    script = (
        "import json,os,sys\n"
        "d=os.path.expanduser(os.environ.get('OT_STATUS_DIR','~/.local/state/ot-status'))\n"
        "out=[];n=0;bad=0\n"
        "try: names=sorted(os.listdir(d))\n"
        "except OSError as e: print(json.dumps({'error':str(e)}));sys.exit(0)\n"
        "for f in names:\n"
        "    if not f.endswith('.json') or f.startswith('.'): continue\n"
        "    n+=1;p=os.path.join(d,f)\n"
        "    try:\n"
        "        b=open(p,'rb').read();r=json.loads(b)\n"
        "        if not isinstance(r,dict): raise ValueError\n"
        "    except Exception: bad+=1;continue\n"
        "    r['_file']=p;r['_bytes']=len(b)\n"
        "    pin=r.get('rt_pinned') or ''\n"
        "    r['_exists']=os.path.isdir(pin) if pin else None\n"
        "    pid=r.get('pid');r['_alive']=None\n"
        "    if isinstance(pid,int) and pid>0:\n"
        "        try:\n"
        "            s=open('/proc/%d/stat'%pid).read();st=int(s[s.rindex(')')+2:].split()[19])\n"
        "            r['_alive']=(r.get('pid_start') is None or st==r.get('pid_start'))\n"
        "        except Exception: r['_alive']=False\n"
        "    out.append(r)\n"
        "print(json.dumps({'records':out,'files':n,'unreadable':bad}))\n")
    r = subprocess.run([*SSH, host, f"python3 -I -c {shlex.quote(script)}"], capture_output=True, text=True)
    if r.returncode or not r.stdout.strip():
        raise InputError(f"{host}: reading run records failed (rc {r.returncode}): {r.stderr.strip()[:200]}")
    try:
        d = json.loads(r.stdout.splitlines()[-1])
    except ValueError:
        raise InputError(f"{host}: run records came back unparseable: {r.stdout[:200]!r}")
    if "error" in d:
        raise InputError(f"{host}: {d['error']}")
    recs = d["records"]
    if run:
        recs = [x for x in recs if run in (x.get("name") or "") or run in (x.get("cmd") or "")]
    stale = sum(1 for x in recs if x.get("state") == "running" and x.get("_alive") is not True)
    if running_only:
        recs = [x for x in recs if x.get("state") == "running" and x.get("_alive") is True]
    return recs, d["files"], d["unreadable"], stale


def main(argv=None):
    ap = argparse.ArgumentParser(description="is fix F live for run R?")
    ap.add_argument("--fix", required=True, help="the commit that carries the fix (any git-resolvable rev of --repo)")
    ap.add_argument("--repo", default=REPO, help=f"a clone that has main's history (default {REPO})")
    ap.add_argument("--records", default=RECORD_DIR, help="local ot-status record directory")
    ap.add_argument("--specs", action="store_true",
                    help="judge PRIVATE SPECS instead of run records: a spec freezes its own tools_rt at creation "
                         "(from the item's src-tree gen pin, the scheduler's rt, or an explicit --rt), which no run "
                         "record can answer for")
    ap.add_argument("--spec-dirs", default="", help=f"colon-separated spec roots (default {':'.join(SPEC_DIRS)})")
    ap.add_argument("--hosts", default="", help="comma-separated hosts to read over ssh instead of the local records")
    ap.add_argument("--run", default="", help="only runs whose name or command contains this")
    ap.add_argument("--running-only", action="store_true",
                    help="only runs whose client process is STILL ALIVE (state=running plus a live pid; a record that "
                         "merely says running is counted as stale and reported, never taken at its word)")
    ap.add_argument("--json", action="store_true", help="one JSON object per line")
    a = ap.parse_args(argv)

    try:
        if not os.path.isdir(a.repo):
            raise InputError(f"--repo {a.repo} is not a directory")
        fix = git(a.repo, "rev-parse", "--verify", f"{a.fix}^{{commit}}", check=True).stdout.strip()

        if a.running_only and a.specs:
            raise InputError("--running-only is about a run's client process; it means nothing for a spec")
        spec_dirs = [p for p in a.spec_dirs.split(":") if p] or SPEC_DIRS
        what = "private spec" if a.specs else "run record"

        rows, files, unreadable, stale, scanned = [], 0, 0, 0, []
        if a.hosts:
            for h in [x.strip() for x in a.hosts.split(",") if x.strip()]:
                if a.specs:
                    recs, n, bad, st = remote_specs(h, a.run or None, spec_dirs)
                else:
                    recs, n, bad, st = remote_records(h, a.run or None, a.running_only)
                files += n
                unreadable += bad
                stale += st
                scanned.append(f"{h}:{n}")
                rows += [judge(r, fix, a.repo, host=h, exists=r.get("_exists")) for r in recs]
        else:
            if a.specs:
                recs, files, unreadable = read_specs(spec_dirs, a.run or None)
            else:
                recs, files, unreadable = read_records(a.records, a.run or None)
                for r in recs:
                    r["_alive"] = alive(r)
                stale = sum(1 for r in recs if r.get("state") == "running" and r["_alive"] is not True)
                if a.running_only:
                    recs = [r for r in recs if r.get("state") == "running" and r["_alive"] is True]
            scanned.append(f"local:{files}")
            for r in recs:
                pin = r.get("rt_pinned") or ""
                rows.append(judge(r, fix, a.repo, exists=os.path.isdir(pin) if pin else None))

        if files == 0:
            raise InputError(f"no {what}s found ({', '.join(scanned)}): nothing to check is not a pass")
        if not rows:
            raise InputError(f"{files} {what}(s) read, none matched the selection: nothing to check is not a pass")
    except InputError as e:
        print(f"fix_live: {e}", file=sys.stderr)
        return 2

    rows.sort(key=lambda r: (r["verdict"] != "GONE", r["verdict"] != "NOT-LIVE", r["host"], r["run"]))
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
        if a.json:
            print(json.dumps(r, sort_keys=True))
        else:
            print(f"{r['verdict']:<9} {r['host'] or '-':<18} {r['run']:<34} main={r['rt_commit'] or '-':<13} "
                  f"state={r['state'] or '-':<12} {'spec' if a.specs else 'record'}={r['bytes']}B  "
                  + (f"{r['cmd']}  " if a.specs else "") + r["why"])
    print(f"fix {fix[:12]}: " + ", ".join(f"{v}={counts[v]}" for v in sorted(counts))
          + f"  (examined {len(rows)} {what}(s) of {files} found [{' '.join(scanned)}]; {unreadable} unreadable"
          + ("" if a.specs else f"; {stale} record(s) say running with no live client)") + (")" if a.specs else ""),
          file=sys.stderr)
    if counts.get("NOT-LIVE") or counts.get("GONE"):
        return 1
    return 0 if counts.get("LIVE") else 3


if __name__ == "__main__":
    sys.exit(main())
