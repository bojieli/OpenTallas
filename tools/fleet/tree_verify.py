#!/usr/bin/env python3
"""tree_verify.py -- verify every sealed source tree on every host against its own .src-manifest.json and restore missing files from a donor host
(FLEET-UTIL 12-06, after the sweep3 deletion of results/attempt_*/run dirs inside sealed trees: 'sealed source verification failed').

  tree_verify.py scan [--hosts h,...]          per host: every <root>/claude/**/.src-manifest.json (depth <= 6): files in the manifest that are missing on disk
  tree_verify.py restore [--hosts h,...] [--dry]   for each tree with missing files on a host, pick a donor host where the SAME tree has none missing and copy
                                                   exactly the missing files (tar over ssh; read-only sealed dirs are made writable for the copy and put back to the
                                                   donor's modes), then compare sha256 of the copied files with the donor's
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
        if os.path.realpath(m) != os.path.abspath(m):
            res[d] = {"borrowed": res[d]}
print(json.dumps(res))
'''


def sh(host, cmd, inp=None, timeout=3000):
    argv = ["bash", "-c", cmd] if host in ("local", "-") else ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", host, cmd]
    return subprocess.run(argv, input=inp, capture_output=True, text=True, timeout=timeout)


class Borrowed(list):
    """Keep missing paths visible but never promote this inventory to donor."""


def scan(host, roots=ROOTS, only=()):
    """-> {tree: [missing rel] | None (unreadable manifest)}; only = scan just these tree dirs (no find)"""
    r = sh(host, "python3 -", inp=SCAN_PY % (roots, list(only)))
    try:
        return {t: Borrowed(v["borrowed"]) if isinstance(v, dict) else v
                for t, v in json.loads(r.stdout).items()}
    except ValueError:
        return {}


def pick_donor(tree, scans, exclude):
    """a host whose copy of `tree` has nothing missing (None = no donor)"""
    for h, s in scans.items():
        if h != exclude and s.get(tree) == [] and not isinstance(s[tree], Borrowed):
            return h
    return None


# Sent to both hosts. Scans deliberately still read borrowed manifests, but a
# thin overlay is neither an automatic restore target nor an authoritative donor.
GUARD = r"""
import os, stat, sys, fcntl
def validate(root, files):
    seen = set()
    def check(path, directory=False):
        if path in seen:
            return
        seen.add(path)
        try:
            mode = os.lstat(path).st_mode
        except FileNotFoundError:
            return
        if stat.S_ISLNK(mode):
            sys.exit('symlink in restore path: '+os.fsdecode(path))
        if not (stat.S_ISDIR(mode) if directory else stat.S_ISREG(mode)):
            sys.exit('unexpected file type: '+os.fsdecode(path))
    def parents(path):
        if path and path not in seen:
            parents(os.path.dirname(path) if path != b'/' else b'')
            check(path, True)
            check(os.path.join(path, b'.src-manifest.json'))
    parents(root)
    for rel in files:
        path = os.path.join(root, rel)
        parents(os.path.dirname(path))
        check(path)
"""

# Pin both sides of a transfer, and every hash read, component by component.
PINS = r"""
import os, stat, sys, fcntl, hashlib
flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
def descend(fd, name, create):
    try:
        nxt = os.open(name, flags, dir_fd=fd)
    except FileNotFoundError:
        if not create:
            raise
        os.mkdir(name, dir_fd=fd)
        nxt = os.open(name, flags, dir_fd=fd)
    os.close(fd)
    return nxt

def owned(fd, sealed=False):
    try:
        mode = os.stat('.src-manifest.json', dir_fd=fd, follow_symlinks=False).st_mode
    except FileNotFoundError:
        if sealed:
            sys.exit("missing sealed manifest")
        return
    if not stat.S_ISREG(mode):
        sys.exit('borrowed or invalid manifest')

def parts(path):
    names = path.split('/')
    if any(p in ('', '.', '..') for p in names):
        sys.exit('unsafe path')
    return names

def directory(base, path, create=False, sealed=False):
    fd = os.dup(base)
    for component in path:
        owned(fd)
        fd = descend(fd, component, create)
    owned(fd, sealed)
    return fd

def open_root(root, **kwargs):
    if not root.startswith('/'):
        sys.exit('absolute root required')
    fs = os.open('/', flags)
    try:
        return directory(fs, parts(root.strip('/')), **kwargs)
    finally:
        os.close(fs)

def regular(fd, name):
    src = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
    if not stat.S_ISREG(os.fstat(src).st_mode):
        sys.exit('expected regular file')
    return os.fdopen(src, 'rb')

def digest(fd, name):
    with regular(fd, name) as f:
        h = hashlib.sha256()
        for block in iter(lambda: f.read(1024*1024), b''):
            h.update(block)
        return h.hexdigest()

"""

# Build the stream from the same file descriptors we inspected. A directory
# entry has a trailing slash in the request and never recurses.
SENDER = PINS + r"""
import tarfile
base = open_root(sys.argv[1], sealed=not sys.argv[2])
with tarfile.open(fileobj=sys.stdout.buffer, mode='w|') as archive:
    for raw in sys.stdin.buffer.read().split(b'\0')[:-1]:
        path = os.fsdecode(raw)
        isdir = path.endswith('/')
        names = parts(path[:-1] if isdir else path)
        fd = directory(base, names if isdir else names[:-1])
        info = tarfile.TarInfo(path)
        if isdir:
            info.type = tarfile.DIRTYPE
            info.mode = stat.S_IMODE(os.fstat(fd).st_mode)
            archive.addfile(info)
        else:
            with regular(fd, names[-1]) as src:
                st = os.fstat(src.fileno())
                info.mode = stat.S_IMODE(st.st_mode)
                info.size = st.st_size
                archive.addfile(info, src)
        os.close(fd)
"""

RECEIVER = PINS + r"""
import secrets, shutil, tarfile
root, required, previous = sys.argv[1:]

def publish(fd, name, member, stream):
    tmp = '.tree-verify-' + secrets.token_hex(16)
    out = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=fd)
    try:
        with os.fdopen(out, 'wb') as f:
            shutil.copyfileobj(stream, f, 1024*1024)
            os.fchmod(f.fileno(), member.mode & 0o777)
        if previous:
            if digest(fd, name) != previous:
                sys.exit('required file changed since scan')
            os.replace(tmp, name, src_dir_fd=fd, dst_dir_fd=fd)
        else:
            # No overwrite, even if another process creates a symlink mid-copy.
            os.link(tmp, name, src_dir_fd=fd, dst_dir_fd=fd, follow_symlinks=False)
    finally:
        try:
            os.unlink(tmp, dir_fd=fd)
        except FileNotFoundError:
            pass

base = open_root(root, create=bool(required))
fcntl.flock(base, fcntl.LOCK_EX | fcntl.LOCK_NB)
owned(base, sealed=not required)

# Paths arrive in component order. Keep only the current branch's fds open,
# so cleanup still targets the original directories after a rename or swap.
stack = []
def leave():
    _, fd, mode = stack.pop()
    try:
        os.fchmod(fd, mode)
    finally:
        os.close(fd)

original = stat.S_IMODE(os.fstat(base).st_mode)
try:
    if not original & stat.S_IWUSR:
        os.fchmod(base, original | stat.S_IWUSR)
    with tarfile.open(fileobj=sys.stdin.buffer, mode='r|') as archive:
        for member in archive:
            components = parts(member.name)
            if required and member.name != required:
                sys.exit('unexpected archive path')
            while stack and stack[-1][0] != components[:-1]:
                leave()
            if len(stack) != len(components)-1:
                sys.exit('missing ancestor in archive')
            parent = stack[-1][1] if stack else base
            name = components[-1]
            if member.isdir() and not required:
                fd = descend(os.dup(parent), name, True)
                owned(fd)
                stack.append((components, fd, member.mode & 0o7777))
                os.fchmod(fd, stat.S_IMODE(os.fstat(fd).st_mode) | stat.S_IWUSR)
            elif member.isreg():
                publish(parent, name, member, archive.extractfile(member))
            else:
                sys.exit('refusing non-regular archive entry')
finally:
    try:
        while stack:
            leave()
    finally:
        if not original & stat.S_IWUSR:
            os.fchmod(base, original)
"""


def sender(tree, required=""):
    return "python3 -I -c " + shlex.quote(SENDER) + " " + shlex.join([tree, required])


def receiver(tree, required="", previous=""):
    return "python3 -I -c " + shlex.quote(RECEIVER) + " " + shlex.join([tree, required, previous])


def admission(tree, miss, donor, host, *, previous_sha=""):
    """Recheck the scan snapshot before chmod. A timed-out ssh can leave tar on the receiver."""
    if host not in ("local", "-"):
        try:
            with open(os.path.expanduser("~/.config/ot-run/held_hosts")) as f:
                if any(line.split()[:1] == [host] for line in f):
                    return "host held"
        except FileNotFoundError:
            pass
    if not tree.startswith("/") or tree == "/" or ".." in tree.split("/") or not miss or any(
            any(part in ("", ".", "..") for part in p.split("/")) or "\0" in p for p in miss):
        return "unsafe restore path"
    listing = "\0".join(miss) + "\0"
    # Use the donor's apparent sizes, since tar can expand sparse files.
    size = GUARD + """
files = sys.stdin.buffer.read().split(b'\\0')[:-1]
validate(os.environb[b"PWD"], files)
print(sum(((os.lstat(p).st_size+4095)//4096+1)*4096 for p in files))
"""
    prefix = f"cd {shlex.quote(tree)} && python3 -I -c "
    r = sh(donor, prefix + shlex.quote(size), inp=listing)
    if r.returncode or not r.stdout.strip().isdigit():
        return r.stderr.strip()[:200] or "donor size unavailable"
    need = int(r.stdout)
    floor = 50 * 1024**3 if host not in ("local", "-") else 0
    check = GUARD + """
root = os.path.abspath(os.fsencode(sys.argv[3]))
files = sys.stdin.buffer.read().split(b'\\0')[:-1]
validate(root, files)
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
if os.path.isdir(root):
    fd = os.open(root, os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit('active restore receiver')
if not sys.argv[4] and any(os.path.lexists(os.path.join(root,p)) for p in files):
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
    # Send each ancestor once, before its children, to carry the donor modes.
    # Keep the NUL list on stdin to avoid a predictable temporary file on the donor.
    rx = receiver(tree)
    tx = sender(tree)
    pipe = f"set -o pipefail; {tx} | " + (f"({rx})" if host in ("local", "-") else f"ssh {ssh_opts} {host} {shlex.quote(rx)}")
    paths = sorted(anc.union(miss), key=lambda p: p.split("/"))
    r = sh(donor, pipe, inp="".join(p + ("/" if p in anc else "") + "\0" for p in paths))
    if r.returncode:
        print(f"{host} {tree}: restore failed: {r.stderr[-300:]}", file=sys.stderr, flush=True)
        return False, False
    a = sums(donor, tree, miss); b = sums(host, tree, miss)
    return True, len(a) == len(miss) and a == b


def sums(host, tree, rels):
    code = PINS + r"""
import json
base = open_root(sys.argv[1])
out = {}
for raw in sys.stdin.buffer.read().split(b'\0')[:-1]:
    rel = os.fsdecode(raw)
    names = parts(rel)
    fd = directory(base, names[:-1])
    out[rel] = digest(fd, names[-1])
    os.close(fd)
print(json.dumps(out))
"""
    r = sh(host, "python3 -I -c " + shlex.quote(code) + " " + shlex.quote(tree), inp="\0".join(rels) + "\0")
    if r.returncode:
        return {}
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {}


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
        d, name = os.path.split(path)
        have = {h: sums(h, d, [name]).get(name, "") for h in hosts}
        donor = next((h for h, v in have.items() if v == sha), None)
        for h in hosts:
            if have[h] == sha:
                continue
            if not donor or dry:
                res.append((h, path, "NO-DONOR" if not donor else "MISSING-OR-DIFFERENT"))
                continue
            why = admission(d, [os.path.basename(path)], donor, h, previous_sha=have[h])
            if why:
                res.append((h, path, f"DEFERRED: {why}"))
                continue
            # Keep the old digest as a precondition for a required-file repair.
            # Another restore finishing in the meantime must not be overwritten.
            rx = receiver(d, os.path.basename(path), have[h])
            tx = sender(d, name)
            pipe = f"set -o pipefail; {tx} | ssh -o ControlPath=none -o BatchMode=yes {h} {shlex.quote(rx)}"
            r = sh(donor, pipe, inp=name + "\0")
            ok = r.returncode == 0 and sums(h, d, [name]).get(name) == sha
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
