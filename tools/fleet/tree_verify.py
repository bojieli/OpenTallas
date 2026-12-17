#!/usr/bin/env python3
"""tree_verify.py -- verify every sealed source tree on every host against its own .src-manifest.json and restore missing files from a donor host
(FLEET-UTIL 12-06, after the sweep3 deletion of results/attempt_*/run dirs inside sealed trees: 'sealed source verification failed').

  tree_verify.py scan [--hosts h,...]          per host: every <root>/claude/**/.src-manifest.json (depth <= 6): files in the manifest that are missing on disk
  tree_verify.py restore [--hosts h,...] [--dry]   for each tree with missing files on a host, pick a donor host where the SAME tree has none missing and copy
                                                   exactly the missing files (tar over ssh; read-only sealed dirs are made writable for the copy and put back to the
                                                   donor's modes), then compare sha256 of the copied files with the donor's and with the manifest entry
  Ledger: ~/coord/lanes/TREE-VERIFY-LEDGER.tsv (ts host tree missing donor restored sha_ok).  A tree no host holds intact is reported NO-DONOR (never invented).
  Run hourly from cron on the hub: `tree_verify.py restore`.  Stdlib only."""
import argparse, json, os, shlex, subprocess, sys, time

HOSTS = ["intel2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]
ROOTS = ["/srv/opentallas-scratch2/claude", "/srv/opentallas-scratch3/claude", "/srv/opentallas-scratch/claude"]
SCAN_PY = r'''
import os, json, subprocess, sys
roots = %r
only = %r
res = {}
mans = [os.path.join(t, ".src-manifest.json") for t in only]
for r in ([] if only else roots):
    if not os.path.isdir(r): continue
    p = subprocess.run(["find", r, "-maxdepth", "6", "-name", ".src-manifest.json", "-not", "-path", "*/run/*"], capture_output=True, text=True)
    mans += [x for x in p.stdout.split("\n") if x]
if True:
    for m in mans:
        d = os.path.dirname(m)
        try: files = (json.load(open(m)).get("files") or {})
        except Exception: res[d] = None; continue
        res[d] = sorted(rel for rel in files if not os.path.lexists(os.path.join(d, rel)))
print(json.dumps(res))
'''


def sh(host, cmd, inp=None, timeout=3000):
    argv = ["bash", "-c", cmd] if host in ("local", "-") else ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", host, cmd]
    return subprocess.run(argv, input=inp, capture_output=True, text=True, timeout=timeout)


def scan(host, roots=ROOTS, only=()):
    """-> {tree: [missing rel] | None (unreadable manifest)}; only = scan just these tree dirs (no find)"""
    r = sh(host, "python3 -", inp=SCAN_PY % (roots, list(only)))
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {}


def pick_donor(tree, scans, exclude):
    """a host whose copy of `tree` has nothing missing (None = no donor)"""
    for h, s in scans.items():
        if h != exclude and s.get(tree) == []:
            return h
    return None


def admission(tree, miss, donor, host, *, previous_sha=""):
    """Recheck the scan snapshot before chmod. A timed-out ssh can leave tar on the receiver."""
    if host not in ("local", "-"):
        try:
            with open(os.path.expanduser("~/.config/ot-run/held_hosts")) as f:
                if any(line.split()[:1] == [host] for line in f):
                    return "host held"
        except FileNotFoundError:
            pass
    listing = "\0".join(miss) + "\0"
    # Use the donor's apparent sizes, since tar can expand sparse files.
    size = """import os,sys
files = sys.stdin.buffer.read().split(b'\\0')[:-1]
print(sum(((os.lstat(p).st_size+4095)//4096+1)*4096 for p in files))
"""
    prefix = f"cd {shlex.quote(tree)} && python3 -I -c "
    r = sh(donor, prefix + shlex.quote(size), inp=listing)
    if r.returncode or not r.stdout.strip().isdigit():
        return "donor size unavailable"
    need = int(r.stdout)
    floor = 50 * 1024**3 if host not in ("local", "-") else 0
    check = """import os,sys
root = os.path.abspath(os.fsencode(sys.argv[3]))
parent = root
while not os.path.exists(parent):
    parent = os.path.dirname(parent)
v = os.statvfs(parent)
free = v.f_bavail * v.f_frsize
if free < int(sys.argv[1]) + int(sys.argv[2]):
    sys.exit('disk reserve: free=%d required=%s reserve=%s' % (free, *sys.argv[1:3]))
for pid in os.listdir('/proc'):
    if not pid.isdecimal(): continue
    try:
        with open('/proc/'+pid+'/cmdline','rb') as f:
            args = f.read().split(b'\\0')
    except OSError: continue
    if os.path.basename(args[0]) == b'tar' and args[1:4] == [b'-C',root,b'-xpf']:
        sys.exit('active tar receiver pid='+pid)
if not sys.argv[4] and any(os.path.lexists(os.path.join(root,p)) for p in sys.stdin.buffer.read().split(b'\\0')[:-1]):
    sys.exit('stale scan: paths already restored')
"""
    r = sh(host, "python3 -I -c " + shlex.quote(check) +
           f" {need} {floor} {shlex.quote(tree)} {shlex.quote(previous_sha)}", inp=listing)
    if r.returncode:
        return r.stderr.strip()[:200] or "receiver check failed"
    return None



def restore(tree, miss, donor, host, ssh_opts="-o ControlPath=none -o BatchMode=yes -c aes128-gcm@openssh.com"):
    """copy exactly `miss` (relative paths) from donor:tree to host:tree; -> (copied, sha_ok)"""
    why = admission(tree, miss, donor, host)
    if why:
        print(f"{host} {tree}: restore deferred: {why}", file=sys.stderr, flush=True)
        return False, False
    anc = set()
    for p in miss:
        q = os.path.dirname(p)
        while q:
            anc.add(q); q = os.path.dirname(q)
    anc = sorted(anc)
    modes = dict((l.split(" ", 1)[1], l.split(" ")[0]) for l in sh(donor, f"cd {shlex.quote(tree)} && xargs -0 stat -c '%a %n'", inp="\0".join(anc) + "\0").stdout.split("\n") if l)
    sh(host, f"cd {shlex.quote(tree)} && while read x; do [ -d \"$x\" ] && chmod u+w \"$x\"; done", inp="\n".join(anc) + "\n")
    lf = f"/tmp/tree-verify-{os.getpid()}.lst"
    sh(donor, f"cat > {lf}", inp="\0".join(miss) + "\0")
    rx = f"flock -n {shlex.quote(tree)} tar -C {shlex.quote(tree)} -xpf - --keep-old-files"
    tx = f"tar -C {shlex.quote(tree)} --null -T {lf} -cf -"
    pipe = f"set -o pipefail; {tx} | " + (f"({rx})" if host in ("local", "-") else f"ssh {ssh_opts} {host} {shlex.quote(rx)}")
    r = sh(donor, pipe)
    sh(donor, f"rm -f {lf}")
    script = "\n".join(f"chmod {modes[a]} {shlex.quote(a)}" for a in sorted(anc, key=lambda x: -x.count("/")) if a in modes)
    sh(host, f"cd {shlex.quote(tree)} && bash", inp=script + "\n")
    a = sums(donor, tree, miss); b = sums(host, tree, miss)
    return r.returncode == 0, bool(a) and a == b


def sums(host, tree, rels):
    r = sh(host, f"cd {shlex.quote(tree)} && xargs -0 sha256sum 2>/dev/null", inp="\0".join(rels) + "\0")
    return dict((l.split("  ", 1)[1], l.split("  ", 1)[0]) for l in r.stdout.split("\n") if "  " in l)


REQUIRED = os.path.expanduser("~/coord/policy/required_files.tsv")    # "<sha256>\t<absolute path>" per line: single files every host must hold (e.g. a wave reference record)


def required_files(path=REQUIRED):
    out = []
    if os.path.exists(path):
        for l in open(path):
            p = l.rstrip("\n").split("\t")
            if len(p) == 2 and len(p[0]) == 64 and p[1].startswith("/"):
                out.append((p[0], p[1]))
    return out


def check_required(hosts, entries, dry=False, log=print):
    """each entry file must exist with its sha256 on every host; a host without it gets it from a host that has the right sha -> [(host, path, state)]"""
    res = []
    for sha, path in entries:
        have = {}
        for h in hosts:
            r = sh(h, f"sha256sum {shlex.quote(path)} 2>/dev/null | cut -c1-64")
            have[h] = r.stdout.strip()
        donor = next((h for h, v in have.items() if v == sha), None)
        for h in hosts:
            if have[h] == sha:
                continue
            if not donor or dry:
                res.append((h, path, "NO-DONOR" if not donor else "MISSING-OR-DIFFERENT"))
                continue
            d = os.path.dirname(path)
            why = admission(d, [os.path.basename(path)], donor, h, previous_sha=have[h])
            if why:
                res.append((h, path, f"DEFERRED: {why}"))
                continue
            # Keep the old digest as a precondition for a required-file repair.
            # Another restore finishing in the meantime must not be overwritten.
            q = shlex.quote(d)
            condition = (f'test "$(sha256sum {shlex.quote(path)} | cut -c1-64)" = {shlex.quote(have[h])}'
                         if have[h] else f"test ! -e {shlex.quote(path)}")
            unpack = f"{condition} && tar -C {q} -xpf -" + ("" if have[h] else " --keep-old-files")
            rx = f"mkdir -p {q} && flock -n {q} bash -c {shlex.quote(unpack)}"
            tx = f"tar -C {shlex.quote(d)} -cf - {shlex.quote(os.path.basename(path))}"
            pipe = f"set -o pipefail; {tx} | ssh -o ControlPath=none -o BatchMode=yes {h} {shlex.quote(rx)}"
            r = sh(donor, pipe)
            ok = r.returncode == 0 and sh(h, f"sha256sum {shlex.quote(path)} | cut -c1-64").stdout.strip() == sha
            res.append((h, path, f"RESTORED from {donor}" if ok else "RESTORE-FAILED"))
    for r in res:
        log("required file: %s %s %s" % r)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["scan", "restore"]); ap.add_argument("--hosts", default=",".join(HOSTS)); ap.add_argument("--dry", action="store_true"); ap.add_argument("--tree", action="append", default=[], help="verify/restore only this tree (repeatable); skips the find over all roots")
    ap.add_argument("--ledger", default=os.path.expanduser("~/coord/lanes/TREE-VERIFY-LEDGER.tsv"))
    a = ap.parse_args(argv)
    hosts = a.hosts.split(",")
    if not a.tree:
        check_required(hosts, required_files(), a.cmd == "scan" or a.dry)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(len(hosts)) as ex:
        scans = dict(zip(hosts, ex.map(lambda h: scan(h, ROOTS, a.tree), hosts)))
    trees = sorted({t for s in scans.values() for t in s})
    led = []
    for t in trees:
        for h in hosts:
            m = scans[h].get(t)
            if m is None and t in scans[h]:
                print(f"{h} {t}: manifest unreadable"); continue
            if not m:
                continue
            donor = pick_donor(t, scans, h)
            if a.cmd == "scan" or a.dry or not donor:
                print(f"{h} {t}: {len(m)} missing; donor {donor or 'NO-DONOR'}")
                led.append((h, t, len(m), donor or "NO-DONOR", "", ""))
                continue
            ok, sha = restore(t, m, donor, h)
            print(f"{h} {t}: {len(m)} missing, restored from {donor}: copied {ok} sha_ok {sha}")
            led.append((h, t, len(m), donor, ok, sha))
    if led and a.cmd == "restore" and not a.dry:
        os.makedirs(os.path.dirname(a.ledger), exist_ok=True)
        with open(a.ledger, "a") as f:
            for r in led:
                f.write("\t".join([time.strftime("%FT%T")] + [str(x) for x in r]) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
