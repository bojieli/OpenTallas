#!/usr/bin/env python3
"""pin_relaunch.py -- relaunch QUEUED pinned ot-run clients unpinned (FLEET-UTIL 12-06, COORD "the lanes are slow: do it", owner rule: never pin).

A queued client is one whose waiter (`ot-heavy --mem N --tag otrun-<clienthost>-<clientpid>-<n>`, not yet admitted: ot-heavy-reconcile's own
admitted_launcher test) still waits on its pinned host.  RUNNING jobs are never touched.  A client is relaunched only when ALL hold:
  * its command line has --hosts H (one host) and its --dir (resolved against the client's cwd) exists on at least one OTHER host
    (ot-run only places an unpinned job on hosts that hold --dir);
  * its parent is init/systemd (a detached client: nobody reads its exit status) and stdout is a regular file or /dev/null (no pipe consumer);
  * /proc/PID/cmdline still equals what was collected (exact PID, no pattern kill).
Action on the client's own machine: SIGTERM the client PID (ot-run cancels its own waiter), then start the same command in the same cwd, same
environment (OT_LANE etc.) and same stdout file, without --hosts / --no-spill / --strict-host.  Every decision goes to the ledger TSV
(--ledger), `--dry` only prints.  Nothing else is touched.  usage: pin_relaunch.py [--dry] [--ledger FILE] [--limit N]"""
import argparse, json, os, re, shlex, subprocess, sys, time

HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
ALIAS = {"tolerant-swine": "intel2", "loved-redfish": "epyc7", "outgoing-giraffe": "epyc8", "renewed-glider": "epyc9", "civil-redfish": "epyc10", "mighty-parakeet": "epyc13", "exact-sole": "epyc14", "helped-puma": "intel3"}

REMOTE_COLLECT = r'''
import os,json,socket,re
def rd(p):
    try: return open(p,'rb').read().decode('utf8','replace')
    except Exception: return ''
def admitted(pid):
    pat=re.compile(r"/oth-[^/\n]+-"+pid+r"-[0-9]+\.scope(?:/|$)")
    for c in rd(f'/proc/{pid}/task/{pid}/children').split():
        if c.isdigit() and pat.search(rd(f'/proc/{c}/cgroup')): return True
    return False
me=socket.gethostname(); W=[]; C=[]
for p in os.listdir('/proc'):
    if not p.isdigit(): continue
    a=rd(f'/proc/{p}/cmdline').split('\0')[:-1]
    if len(a)>3 and a[1:2]==['/usr/local/bin/ot-heavy'] and '--tag' in a and '--mem' in a[:8] and '--' in a and not admitted(p):
        W.append(dict(host=me,pid=p,tag=a[a.index('--tag')+1],mem=a[a.index('--mem')+1]))
    s=' '.join(a)
    if a and 'python' in a[0] and any(x.endswith('ot-run') for x in a[:4]) and '--' in a:
        try:
            ppid=rd(f'/proc/{p}/stat').rsplit(')',1)[1].split()[1]
            cwd=os.readlink(f'/proc/{p}/cwd'); fd1=os.readlink(f'/proc/{p}/fd/1') if os.path.exists(f'/proc/{p}/fd/1') else ''
            pc=rd(f'/proc/{ppid}/cmdline').replace('\0',' ')
        except Exception: continue
        C.append(dict(host=me,pid=p,ppid=ppid,pdet=(ppid=='1' or 'systemd' in pc[:40]),cwd=cwd,fd1=fd1,argv=a))
print(json.dumps(dict(W=W,C=C)))
'''

REMOTE_ACT = r'''
import os,sys,json,subprocess,time,signal
j=json.loads(sys.stdin.read())
pid=j['pid']
try:
    cur=open(f'/proc/{pid}/cmdline','rb').read().decode('utf8','replace').split('\0')[:-1]
except Exception:
    print('GONE'); sys.exit(0)
if cur!=j['argv']: print('CHANGED'); sys.exit(0)
env={}
for x in open(f'/proc/{pid}/environ','rb').read().decode('utf8','replace').split('\0'):
    if '=' in x: k,v=x.split('=',1); env[k]=v
os.kill(int(pid),signal.SIGTERM)
for _ in range(40):
    if not os.path.exists(f'/proc/{pid}'): break
    time.sleep(0.5)
if os.path.exists(f'/proc/{pid}'): print('STILL-ALIVE'); sys.exit(0)
out=open(j['fd1'],'ab') if j['fd1'].startswith('/') and not j['fd1'].startswith('/dev/pts') else subprocess.DEVNULL
p=subprocess.Popen(j['new'],cwd=j['cwd'],env=env,stdout=out,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True)
print('RELAUNCHED',p.pid)
'''


def unpinned(argv):
    """argv without --hosts X / --no-spill / --strict-host"""
    out, i = [], 0
    while i < len(argv):
        if argv[i] == "--hosts":
            i += 2
            continue
        if argv[i].startswith("--hosts="):
            i += 1
            continue
        if argv[i] in ("--no-spill", "--strict-host"):
            i += 1
            continue
        out.append(argv[i]); i += 1
        if argv[i - 1] == "--":
            out += argv[i:]
            break
    return out


def opt(argv, name):
    pre = argv[:argv.index("--")] if "--" in argv else argv
    return pre[pre.index(name) + 1] if name in pre and pre.index(name) + 1 < len(pre) else ""


def candidate(c, have_hosts):
    """-> (ok, reason) for a collected client record and the list of hosts holding its --dir"""
    pre = c["argv"][:c["argv"].index("--")] if "--" in c["argv"] else c["argv"]
    if "--hosts" not in pre:
        return False, "not pinned"
    if "," in opt(c["argv"], "--hosts"):
        return False, "multi-host list already"
    if "--direct" in pre or "--crit" in pre:
        return False, "direct/crit job"
    if not c["pdet"]:
        return False, "parent consumes exit status (not detached)"
    f = c["fd1"]
    if f.startswith("pipe:") or f.startswith("socket:") or f.startswith("/dev/pts") or f.startswith("/dev/tty"):
        return False, "stdout is a pipe/tty"
    if len(have_hosts) < 2:
        return False, "dir only on one host"
    return True, "ok"


def collect(h):
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", h, "python3 -"], input=REMOTE_COLLECT, capture_output=True, text=True, timeout=180)
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {"W": [], "C": []}


def dirs_on(dirs):
    have = {d: set() for d in dirs}
    for h in HOSTS:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", h, 'while read d; do [ -d "$d" ] && echo "$d"; done'], input="\n".join(dirs), capture_output=True, text=True, timeout=300)
        for d in r.stdout.split("\n"):
            if d in have:
                have[d].add(h)
    return have


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--ledger", default=os.path.expanduser("~/coord/lanes/PIN-RELAUNCH-LEDGER.tsv")); ap.add_argument("--limit", type=int, default=1000)
    a = ap.parse_args(argv)
    D = {h: collect(h) for h in HOSTS}
    clients = {(h, c["pid"]): c for h in HOSTS for c in D[h]["C"]}
    todo = []
    for h in HOSTS:
        for w in D[h]["W"]:
            m = re.match(r"otrun-(.+)-(\d+)-\d+$", w["tag"])
            if not m:
                continue
            ch = ALIAS.get(m.group(1), m.group(1))
            c = clients.get((ch, m.group(2)))
            if c:
                todo.append((h, w, ch, c))
    dirs = set()
    for _, _, ch, c in todo:
        d = opt(c["argv"], "--dir")
        if d:
            c["dir"] = d if d.startswith("/") else os.path.normpath(os.path.join(c["cwd"], d))
            dirs.add(c["dir"])
    have = dirs_on(sorted(dirs))
    led = []
    n = 0
    for h, w, ch, c in todo:
        ok, why = candidate(c, have.get(c.get("dir", ""), set()))
        row = [time.strftime("%FT%T"), w["host"] and h, ch, c["pid"], w["mem"], c.get("dir", ""), ",".join(sorted(have.get(c.get("dir", ""), []))), why]
        if ok and n < a.limit:
            new = unpinned(c["argv"])
            if a.dry:
                res = "DRY " + " ".join(shlex.quote(x) for x in new)[:200]
            else:
                r = subprocess.run(["ssh", "-o", "BatchMode=yes", ch, "python3 -c " + shlex.quote(REMOTE_ACT)], input=json.dumps(dict(pid=c["pid"], argv=c["argv"], fd1=c["fd1"], cwd=c["cwd"], new=new)), capture_output=True, text=True, timeout=120)
                res = r.stdout.strip() or r.stderr.strip()[:120]
            n += 1
        else:
            res = "SKIP"
        led.append("\t".join(row + [res]))
    print(f"{len(todo)} queued clients found; {n} eligible; skipped reasons: " + json.dumps({k: sum(1 for l in led if l.split('\t')[7] == k) for k in {l.split('\t')[7] for l in led}}))
    if not a.dry and led:
        os.makedirs(os.path.dirname(a.ledger), exist_ok=True)
        new = not os.path.exists(a.ledger)
        with open(a.ledger, "a") as f:
            if new:
                f.write("ts\ttarget_host\tclient_machine\tclient_pid\tmem_gb\tdir\tdir_on_hosts\tdecision\tresult\n")
            f.write("\n".join(led) + "\n")
    else:
        print("\n".join(led[:60]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
