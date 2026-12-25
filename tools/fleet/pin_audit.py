#!/usr/bin/env python3
"""pin_audit.py -- audit every ot-run client that carries --hosts (FLEET-UTIL 12-06, OWNER "why do we keep the jobs on a single host?").

For every live host (and the hub) it lists the ot-run clients whose command line has --hosts: pid, age, pinned hosts, --dir, --mem, --threads,
strict (--no-spill / --strict-host) or soft, and WHICH hosts already hold the --dir ("movable": a soft pin whose --dir exists on another
host can be relaunched unpinned; ot-run only places a job on hosts that hold its --dir).  Read-only: it never cancels or relaunches; the
lane owner cancels its OWN client by exact PID (`kill PID` after `ps -o pid,cmd -p PID`) and relaunches without --hosts.
  pin_audit.py [--tsv OUT] [--hosts h1,h2,...]
Output: summary per pinned host (clients, requested GB, requested threads) and the TSV (host_of_client pid age_s pinned dir mem thr kind dir_hosts movable)."""
import argparse, collections, shlex, subprocess, sys

HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
ALIAS = {"loved-redfish": "epyc7", "outgoing-giraffe": "epyc8", "renewed-glider": "epyc9", "civil-redfish": "epyc10", "mighty-parakeet": "epyc13", "exact-sole": "epyc14", "helped-puma": "intel3", "tolerant-swine": "intel2", "localhost": "intel2"}
REMOTE = ("ps -eo pid,etimes,args | grep -E '[o]t-run ' | grep -v -E 'ssh |bash -c|until |while '")


def parse_ps(text):
    """-> [dict(pid, age, hosts, dir, mem, threads, kind)] for the lines with --hosts"""
    out = []
    for l in text.split("\n"):
        p = l.split(None, 2)
        if len(p) < 3:
            continue
        try:
            a = shlex.split(p[2])
        except ValueError:
            continue
        if "--hosts" not in a:
            continue
        g = lambda f: a[a.index(f) + 1] if f in a and a.index(f) + 1 < len(a) else ""
        hs = [ALIAS.get(h, h) for h in g("--hosts").split(",") if h]
        out.append(dict(pid=p[0], age=p[1], hosts=",".join(hs), dir=g("--dir"), mem=g("--mem"), threads=g("--threads"),
                        kind="strict" if ("--no-spill" in a or "--strict-host" in a) else "soft"))
    return out


def movable(rec, dir_hosts):
    """soft pin on one host whose dir also exists elsewhere"""
    return rec["kind"] == "soft" and len(dir_hosts) > 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tsv"); ap.add_argument("--hosts", default=",".join(HOSTS))
    a = ap.parse_args(argv)
    hosts = a.hosts.split(",")
    recs = []
    for h in hosts:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", h, REMOTE], capture_output=True, text=True, timeout=120)
        for x in parse_ps(r.stdout):
            x["from"] = h
            recs.append(x)
    seen, uniq = set(), []
    for x in recs:                                   # a client on the hub and its ssh twin on the host are one job: key on (hosts, dir, mem, threads, age bucket)
        k = (x["hosts"], x["dir"], x["mem"], x["threads"], int(x["age"]) // 5)
        if k not in seen:
            seen.add(k); uniq.append(x)
    dirs = sorted({x["dir"] for x in uniq if x["dir"].startswith("/")})
    have = collections.defaultdict(set)
    for h in hosts:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", h, "while read d; do [ -d \"$d\" ] && echo \"$d\"; done"], input="\n".join(dirs), capture_output=True, text=True, timeout=300)
        for d in r.stdout.split("\n"):
            if d:
                have[d].add(h)
    summ = collections.defaultdict(lambda: [0, 0, 0, 0])
    lines = []
    for x in uniq:
        dh = sorted(have.get(x["dir"], []))
        m = movable(x, dh)
        s = summ[x["hosts"]]; s[0] += 1; s[1] += int(x["mem"] or 0); s[2] += int(x["threads"] or 0); s[3] += m
        lines.append("\t".join([x["from"], x["pid"], x["age"], x["hosts"], x["dir"], x["mem"], x["threads"], x["kind"], ",".join(dh), "movable" if m else "stuck"]))
    for h, s in sorted(summ.items(), key=lambda kv: -kv[1][0]):
        print(f"pinned to {h}: {s[0]} clients, {s[1]} GB requested, {s[2]} threads requested, {s[3]} movable (soft pin, dir also on another host)")
    if a.tsv:
        open(a.tsv, "w").write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
