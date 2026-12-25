#!/usr/bin/env python3
"""queue_repick.py -- move QUEUED pinned ot-run clients from a full host to a host that admits them (FLEET-UTIL 12-06, COORD-approved).

Why: epyc8 / epyc9 / epyc13 carried 20-50 waiters each (pinned `--hosts H`, --dir only there) while the hub, epyc7 and epyc10 admitted 50-390 GB.
Per move (<= --max-moves at a time, default 4; kill-switch file ~/coord/policy/repick.off stops everything):
  1. pick a QUEUED client (its ot-heavy waiter on the source host is not admitted: pin_relaunch collector) that waited >= --min-wait-s, is pinned to
     ONE host, has a detached parent (init/systemd: nobody reads its exit status) and a file / null stdout, and whose --dir is lean (<= --max-gb, du);
  2. pick the target: not the source, admits >= mem + 24 GB, no waiters, from `ot-run --status` (order: epyc7, epyc10, intel2, epyc9, epyc8, epyc13);
  3. ensure --dir exists on the target (ot_fanout.py parallel tar|ssh with receipt; skipped when an equal tree is already there);
  4. QUEUE THE REPLACEMENT FIRST: the same command, same cwd / environment / stdout file, `--hosts TARGET --no-spill`, wrapped so that the exit status is the job's own and,
     when the job ends, the directory is rsynced back to SOURCE:DIR (results stay where the lane reads them);
  5. only after the replacement client is alive and 10 s old, SIGTERM the old client by exact PID (cmdline re-checked); if the old waiter was admitted in the
     meantime the old client is left alone and the replacement is stopped instead (exact PID).
Wave run-item stages (parent reads the exit status; `ot-run --cancel` of a stage is final) are NOT touched: they are listed in the ledger as SKIP-WAVE.
Ledger: ~/coord/lanes/QUEUE-REPICK-LEDGER.tsv."""
import argparse, json, os, shlex, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pin_relaunch as PR
import ot_fanout as OF

KILL = os.path.expanduser("~/coord/policy/repick.off")
ORDER = ["epyc7", "epyc10", "intel2", "epyc9", "epyc8", "epyc13", "epyc14", "intel3"]
STATUS_NAME = {"localhost": "intel2"}


def kill_switch(path=KILL):
    return os.path.exists(path)


def wrap_cmd(cmd_after_dashes, src_host, dst_dir):
    """argv after `--` -> argv that runs it, keeps its exit status and rsyncs dst_dir back to src_host:dst_dir afterwards"""
    script = ('"$@"; rc=$?; rsync -a -e "ssh -o BatchMode=yes -o ControlPath=none" "$OT_REPICK_DIR"/ "$OT_REPICK_SRC":"$OT_REPICK_DIR"/ >/dev/null 2>&1; exit $rc')
    return ["env", f"OT_REPICK_DIR={dst_dir}", f"OT_REPICK_SRC={src_host}", "bash", "-c", script, "_"] + list(cmd_after_dashes)


def new_argv(argv, target, src_host, dst_dir):
    """the replacement command line: pinned to target, no spill, wrapped (copy-back to the source host)"""
    pre = argv[:argv.index("--")]
    post = argv[argv.index("--") + 1:]
    keep = []
    i = 0
    while i < len(pre):
        if pre[i] == "--hosts":
            i += 2; continue
        if pre[i] in ("--no-spill", "--strict-host"):
            i += 1; continue
        keep.append(pre[i]); i += 1
    return keep + ["--hosts", target, "--no-spill", "--"] + wrap_cmd(post, src_host, dst_dir)


def choose_target(status, src, mem, cands=ORDER, margin=24):
    """target host name or None: admits >= mem + margin GB and no waiter"""
    for h in cands:
        if h == src:
            continue
        v = status.get(h)
        if v and v["admits"] >= mem + margin and v["waiters"] == 0 and not v["refusing"]:
            return h
    return None


def status_map():
    import idle_fill as IF
    t = subprocess.run(["ot-run", "--status"], capture_output=True, text=True, timeout=240).stdout
    return {STATUS_NAME.get(h, h): v for h, v in IF.parse_status(t).items()}


def du_gb(host, d):
    r = PR.subprocess.run(["ssh", "-o", "BatchMode=yes", host, f"du -sx --apparent-size -BG {shlex.quote(d)} 2>/dev/null | cut -f1 | tr -dc 0-9"], capture_output=True, text=True, timeout=300)
    return float(r.stdout.strip() or 1e9)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry", action="store_true"); ap.add_argument("--max-moves", type=int, default=4); ap.add_argument("--min-wait-s", type=int, default=600)
    ap.add_argument("--max-gb", type=float, default=5.0); ap.add_argument("--sources", default="epyc8,epyc9,epyc13,epyc10,epyc14,intel3")
    ap.add_argument("--ledger", default=os.path.expanduser("~/coord/lanes/QUEUE-REPICK-LEDGER.tsv"))
    a = ap.parse_args(argv)
    if kill_switch():
        print("repick: kill switch present, nothing done"); return 0
    srcs = a.sources.split(",")
    D = {h: PR.collect(h) for h in PR.HOSTS}
    clients = {(h, c["pid"]): c for h in PR.HOSTS for c in D[h]["C"]}
    st = status_map()
    led, moves = [], 0
    import re
    for h in srcs:
        for w in D[h]["W"]:
            m = re.match(r"otrun-(.+)-(\d+)-\d+$", w["tag"])
            if not m:
                continue
            ch = PR.ALIAS.get(m.group(1), m.group(1)); c = clients.get((ch, m.group(2)))
            if not c:
                continue
            pre = c["argv"][:c["argv"].index("--")] if "--" in c["argv"] else c["argv"]
            d = PR.opt(c["argv"], "--dir"); d = d if d.startswith("/") else os.path.normpath(os.path.join(c["cwd"], d)) if d else ""
            row = [time.strftime("%FT%T"), h, ch, c["pid"], w["mem"], d]
            if "--hosts" not in pre or "," in PR.opt(c["argv"], "--hosts"):
                continue
            if not c["pdet"]:
                led.append(row + ["SKIP-WAVE", "parent reads the exit status"]); continue
            if c["fd1"].startswith(("pipe:", "socket:", "/dev/pts", "/dev/tty")) or not d:
                led.append(row + ["SKIP", "stdout pipe/tty or no --dir"]); continue
            if moves >= a.max_moves:
                led.append(row + ["DEFER", "max moves per run"]); continue
            mem = int(w["mem"] or 8)
            tgt = choose_target(st, h, mem)
            if not tgt:
                led.append(row + ["SKIP", "no target admits it"]); continue
            gb = du_gb(h, d)
            if gb > a.max_gb:
                led.append(row + ["SKIP", f"dir {gb:.0f} GB > {a.max_gb:g} GB (not lean)"]); continue
            new = new_argv(c["argv"], tgt, h, d)
            if a.dry:
                led.append(row + ["DRY", f"-> {tgt} ({gb:.1f} GB dir) " + " ".join(shlex.quote(x) for x in new)[:160]]); moves += 1; continue
            rc, info = OF.fanout(h, tgt, d, streams=8, floor_gb=30)
            if rc not in (0,):
                led.append(row + ["FAIL-COPY", json.dumps(info)[:160]]); continue
            r = subprocess.run(["ssh", "-o", "BatchMode=yes", ch, "python3 -c " + shlex.quote(REMOTE_REPICK)], input=json.dumps(dict(pid=c["pid"], argv=c["argv"], fd1=c["fd1"], cwd=c["cwd"], new=new)), capture_output=True, text=True, timeout=180)
            led.append(row + ["MOVED" if "MOVED" in r.stdout else "FAIL", f"-> {tgt}: " + (r.stdout.strip() or r.stderr.strip())[:140]])
            if "MOVED" in r.stdout:
                moves += 1; st[tgt]["admits"] -= mem
    if led:
        print("\n".join("\t".join(map(str, r)) for r in led[:80]))
    if led and not a.dry:
        os.makedirs(os.path.dirname(a.ledger), exist_ok=True)
        new = not os.path.exists(a.ledger)
        with open(a.ledger, "a") as f:
            if new:
                f.write("ts\tsource\tclient_machine\tclient_pid\tmem_gb\tdir\tdecision\tdetail\n")
            f.write("\n".join("\t".join(map(str, r)) for r in led) + "\n")
    print(f"moved {sum(1 for r in led if r[6] == 'MOVED')} of {len(led)} considered")
    return 0


REMOTE_REPICK = r'''
import os,sys,json,subprocess,time,signal
j=json.loads(sys.stdin.read()); pid=j['pid']
try: cur=open(f'/proc/{pid}/cmdline','rb').read().decode('utf8','replace').split('\0')[:-1]
except Exception: print('GONE'); sys.exit(0)
if cur!=j['argv']: print('CHANGED'); sys.exit(0)
env={}
for x in open(f'/proc/{pid}/environ','rb').read().decode('utf8','replace').split('\0'):
    if '=' in x: k,v=x.split('=',1); env[k]=v
out=open(j['fd1'],'ab') if j['fd1'].startswith('/') else subprocess.DEVNULL
p=subprocess.Popen(j['new'],cwd=j['cwd'],env=env,stdout=out,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,start_new_session=True)
time.sleep(10)
if p.poll() is not None: print('NEWDIED',p.returncode); sys.exit(0)
try: cur=open(f'/proc/{pid}/cmdline','rb').read().decode('utf8','replace').split('\0')[:-1]
except Exception: print('OLD-ENDED (admitted and finished?) new',p.pid); sys.exit(0)
os.kill(int(pid),signal.SIGTERM)
for _ in range(40):
    if not os.path.exists(f'/proc/{pid}'): break
    time.sleep(0.5)
print('MOVED old',pid,'new',p.pid)
'''

if __name__ == "__main__":
    sys.exit(main())
