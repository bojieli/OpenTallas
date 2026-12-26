#!/usr/bin/env python3
"""keep_dbs: no tool deletes a database of COUNT's keep list (COORD 12-25: host copies of over 100 counted databases were gone, the last one two minutes after a
written rule).  ot_delete_guard.refuse() asks refusal() for every target, so ot-delete, ot-sweep and every other caller of the guard go through the same check;
ot-delete also asks it for --sealed-receipt, --approved and --db-copy.

refusal(target) looks at every regular file of the target, whatever its name:
  every file is hashed (sha256) that starts with DB, has ".odb" in its name or has a size of the list; a packed file (zst, pzstd, gz, xz, lzma, bz2, zip, found
  by its first bytes) is unpacked and its content hashed; the members of a tar or zip are treated like files.  A listed sha refuses the WHOLE target.
It also refuses when it cannot tell: another packing, packed content that is packed again, a file or folder it cannot read, a list that is missing, damaged, older than MAX_AGE_S, or shorter than one this host has seen.
There is no switch and no environment variable.  The one way past it is COUNT's written release (RELEASES on the hub) of the
sha at one path; a release for all copies at once does not exist.

On the hub, fleet_live_sync.py (every 2 min) runs build(): KEEP + RELEASES -> one file, pushed to LOCAL on every host.
usage: keep_dbs.py check PATH...    what the guard would say (exit 1 = refused)"""
import bz2, calendar, gzip, hashlib, io, json, lzma, os, pwd, re, stat, subprocess, sys, tarfile, time, zipfile

HOME = pwd.getpwuid(os.getuid()).pw_dir              # not $HOME: a changed environment must not point the check at another list
LOCAL = HOME + "/.local/state/ot-delete-guard/keep_dbs.tsv"
SEEN = HOME + "/.local/state/ot-delete-guard/keep_dbs.seen"            # the most rows this host has seen
CACHE = HOME + "/.local/state/ot-delete-guard/keep_sha_cache.json"
AUDIT = HOME + "/coord/lanes/evidence/COUNT-AUDIT"                     # hub only
KEEP, RELEASES, STOP = AUDIT + "/KEEP-DBS-1225.tsv", AUDIT + "/KEEP-RELEASES-1225.tsv", AUDIT + "/KEEP-DBS-ALERT.txt"
MAX_AGE_S = 3600
SMALL = 1 << 20                                       # without a usable list a file from this size on may be a database
PACKED = 1 << 16                                      # a packed file below this size holds no database, unless its name says so
SHA = re.compile(r"[0-9a-f]{64}")
HEAD = "# keep-dbs v1 written %d rows %d"
BLOCK = 8 << 20


# ---- hub ---------------------------------------------------------------------------------------------------------------------------------------------------
def read_keep(path):
    """COUNT's list -> (written epoch, {sha: (size or None, unit)}).  Raises ValueError on anything that does not fit its own header"""
    with open(path) as f:
        head = f.readline()
        m = re.match(r"# written (\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ) rows (\d+)\b", head)
        if not m:
            raise ValueError("no '# written <time> rows <n>' header")
        rows, cols = {}, None
        for ln in f:
            a = ln.rstrip("\n").split("\t")
            if a[0] == "odb_sha256":
                cols = {n: i for i, n in enumerate(a)}
            elif ln.strip() and not ln.startswith("#"):
                if not SHA.fullmatch(a[0]):
                    raise ValueError("a row without a sha256: %r" % ln[:60])
                get = lambda n: a[cols[n]].strip() if cols and n in cols and cols[n] < len(a) else ""
                size = get("size_bytes")
                old = rows.get(a[0], (None, ""))
                rows[a[0]] = (int(size) if size.isdigit() and int(size) > 0 else old[0], get("unit") or old[1])
    if len(rows) != int(m.group(2)):
        raise ValueError("the header says %s rows, the file has %d" % (m.group(2), len(rows)))
    return calendar.timegm(time.strptime(m.group(1), "%Y-%m-%dT%H:%M:%SZ")), rows


def read_releases(path):
    """[(sha, where, who, reason)] of COUNT's release file; a line that isn't complete releases nothing"""
    out = []
    try:
        with open(path) as f:
            for ln in f:
                a = [x.strip() for x in ln.rstrip("\n").split("\t")]
                if len(a) >= 4 and SHA.fullmatch(a[0]) and re.fullmatch(r"[\w.-]+:/[^/].*", a[1]) and a[2] and a[3]:
                    out.append(tuple(a[:4]))
    except FileNotFoundError:
        pass
    return out


def build(keep=None, releases=None, stop=None):
    """the text for every host, or raises (the hosts then keep their copy until it is too old, and refuse from then on)"""
    keep, releases, stop = keep or KEEP, releases or RELEASES, stop or STOP
    written, rows = read_keep(keep)
    lines = [HEAD % (written, len(rows))]
    if os.path.exists(stop) and os.stat(stop).st_mtime > os.stat(keep).st_mtime:
        lines.append("stop\tKEEP-DBS-ALERT.txt is newer than the list")
    lines += ["keep\t%s\t%s\t%s" % (s, "-" if z is None else z, u) for s, (z, u) in sorted(rows.items())]
    lines += ["release\t" + "\t".join(r) for r in read_releases(releases)]
    return "\n".join(lines) + "\n# end\n"


# ---- host --------------------------------------------------------------------------------------------------------------------------------------------------
def load(now=None):
    """-> ({sha: (size or None, unit)}, [(sha, where)], None) or (None, None, why the list can't be used)"""
    now = time.time() if now is None else now
    try:
        with open(LOCAL) as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        return None, None, "the keep list %s is not readable (%s)" % (LOCAL, type(e).__name__)
    lines = text.split("\n")
    m = re.fullmatch(re.escape(HEAD).replace("%d", r"(\d+)"), lines[0])
    rows, rel, stop = {}, [], None
    for ln in lines[1:]:
        a = ln.split("\t")
        if a[0] == "keep" and len(a) >= 4 and SHA.fullmatch(a[1]):
            rows[a[1]] = (int(a[2]) if a[2].isdigit() else None, a[3])
        elif a[0] == "release" and len(a) >= 3:
            rel.append((a[1], a[2]))
        elif a[0] == "stop":
            stop = "COUNT has stopped all deletions: " + "\t".join(a[1:])
    if not m or lines[-2:] != ["# end", ""] or len(rows) != int(m.group(2)) or not rows:
        return None, None, "the keep list %s is damaged or incomplete" % LOCAL
    age = now - int(m.group(1))
    if stop or not -600 <= age <= MAX_AGE_S:
        return None, None, stop or "the keep list is %.0f min old (at most %d)" % (age / 60, MAX_AGE_S / 60)
    seen = 0
    try:
        with open(SEEN) as f:
            seen = int(f.read())
    except FileNotFoundError:
        pass
    except (OSError, ValueError):
        return None, None, "%s is not readable, so a shortened keep list would not be noticed" % SEEN
    if len(rows) < seen:
        return None, None, "the keep list has %d rows, fewer than the %d this host has seen" % (len(rows), seen)
    if len(rows) > seen:
        try:
            tmp = "%s.tmp%d" % (SEEN, os.getpid())
            with open(tmp, "w") as f:
                f.write("%d\n" % len(rows))
            os.replace(tmp, SEEN)
        except OSError as e:
            return None, None, "%s can't be written (%s)" % (SEEN, e)
    return rows, rel, None


def files_of(target):
    """(path, lstat) of every regular file at or below target; raises OSError for a folder or file it cannot look at"""
    st = os.lstat(target)
    if stat.S_ISREG(st.st_mode):
        yield target, st
    if not stat.S_ISDIR(st.st_mode):
        return
    todo = [target]
    while todo:
        d = todo.pop()
        try:
            with os.scandir(d) as it:
                es = list(it)
        except FileNotFoundError:
            continue
        for e in es:
            try:
                if e.is_dir(follow_symlinks=False):
                    todo.append(e.path)
                elif e.is_file(follow_symlinks=False):
                    yield e.path, e.stat(follow_symlinks=False)
            except FileNotFoundError:
                continue


DB = b"EHTABDAN"                                      # the first bytes of every OpenROAD database, whatever its name or size
MAGIC = tuple((b"%c\x2a\x4d\x18" % i, "zst") for i in range(0x50, 0x60)) + (          # a skippable frame first: pzstd
    (b"\x28\xb5\x2f\xfd", "zst"), (b"\x1f\x8b", "gz"), (b"\xfd7zXZ\0", "xz"), (b"\x5d\0\0", "xz"), (b"BZh", "bz2"), (b"PK\3\4", "zip"),
    (b"\x04\x22\x4d\x18", ""), (b"\x02\x21\x4c\x18", ""), (b"7z\xbc\xaf\x27\x1c", ""), (b"Rar!", ""), (b"LZIP", ""), (b"\x1f\x9d", ""))       # "": known, not looked into
PACK_NAME = re.compile(r"\.odb[^/]*\.(zst|zstd|gz|xz|bz2|lz4|lzma|7z|zip|rar|Z|br|lz)$")


def packing(head):
    """how the bytes are packed: a kind of MAGIC, or None for not packed"""
    return next((k for x, k in MAGIC if head.startswith(x)), None)


class Zst:
    """the unpacked bytes of a .zst through the zstd program; a damaged file raises at its end"""

    def __init__(self, p):
        self.p = subprocess.Popen(["zstd", "-dcq", "--long=31", "--", p], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

    def read(self, n=-1):
        b = self.p.stdout.read(n)
        if not b and self.p.wait():
            raise OSError("zstd can't unpack it")
        return b

    def close(self):
        self.p.stdout.close()
        self.p.kill()
        self.p.wait()


def unpack(p, kind):
    return Zst(p) if kind == "zst" else {"gz": gzip, "xz": lzma, "bz2": bz2}[kind].open(p, "rb")


def digest(f, first=b""):
    h, n = hashlib.sha256(first), len(first)
    for b in iter(lambda: f.read(BLOCK), b""):
        h.update(b)
        n += len(b)
    return h.hexdigest(), n


class Joined:
    """first + the rest of f: a stream whose head was already read"""

    def __init__(self, first, f):
        self.b, self.f = first, f

    def read(self, n=-1):
        if n is None or n < 0:
            b, self.b = self.b + self.f.read(), b""
            return b
        while len(self.b) < n:
            more = self.f.read(n - len(self.b))
            if not more:
                break
            self.b += more
        b, self.b = self.b[:n], self.b[n:]
        return b


def is_text(head):
    return all(b in b"\t\n\r" or 32 <= b < 127 for b in head) and not head.startswith(DB)


def is_tar(head):
    return head[257:262] == b"ustar"


NEST_MAX, NEST_DEEP = 1 << 30, 4                       # an archive inside an archive is read into memory: up to this size, and so many levels


def member_shas(name, size, g, wanted, deep=1):
    """[(name, sha)] of a file inside an archive when it may be a database, and of what is packed in it (an .npz is a zip); g: its bytes"""
    head = g.read(512)
    kind, out = packing(head), []
    if not (PACK_NAME.search(name) or size >= PACKED and (kind is not None or is_tar(head))):
        return [(name, digest(g, head)[0])] if head.startswith(DB) or wanted(name, size) else []
    if deep >= NEST_DEEP or size > NEST_MAX or not (is_tar(head) or kind in ("zip", "gz", "xz", "bz2")):
        raise ValueError("a packed file inside an archive is not looked into: " + name)
    data = head + g.read()
    if wanted(name, size):
        out.append((name, hashlib.sha256(data).hexdigest()))
    inner = tar_shas(io.BytesIO(data), wanted, deep + 1) if is_tar(head) else packed_shas(io.BytesIO(data), kind, wanted, deep + 1)
    return out + [(name + "/" + m if m else name, x) for m, x in inner]


def tar_shas(f, wanted, deep=1):
    """[(member, sha)] of the members of the tar stream f that may be a database"""
    out = []
    with tarfile.open(fileobj=f, mode="r|") as t:
        for m in t:
            if m.isreg():
                out += member_shas(m.name, m.size, t.extractfile(m), wanted, deep)
    return out


def zip_shas(p, wanted, deep=1):
    out = []
    with zipfile.ZipFile(p) as z:
        for m in z.infolist():
            if not m.is_dir():
                with z.open(m) as g:
                    out += member_shas(m.filename, m.file_size, g, wanted, deep)
    return out


def packed_shas(p, kind, wanted, deep=1):
    """[(member or '', sha)] of a packed file (a path, or its bytes as a file object): its content, or the members of the archive"""
    if kind == "zip":
        return zip_shas(p, wanted, deep)
    if not kind:
        raise ValueError("this packing is not looked into")
    f = unpack(p, kind)
    try:
        head = Joined(b"", f).read(512)
        if is_tar(head):
            return tar_shas(Joined(head, f), wanted, deep)
        if packing(head) is not None:                      # one file packed twice
            data = head + f.read(NEST_MAX)
            if deep >= NEST_DEEP or len(data) > NEST_MAX or packing(head) not in ("zip", "gz", "xz", "bz2"):
                raise ValueError("its content is packed again")
            return ([("", hashlib.sha256(data).hexdigest())] if wanted("", len(data)) else []) + packed_shas(io.BytesIO(data), packing(head), wanted, deep + 1)
        try:
            return [("", digest(f, head)[0])]
        except EOFError:                                    # cut off (the repository holds one such .jsonl.gz): a database never begins with text
            if len(head) == 512 and is_text(head):
                return []
            raise
    finally:
        f.close()


def _load_cache():
    try:
        with open(CACHE) as f:
            c = json.load(f)
        return c if isinstance(c, dict) else {}
    except (OSError, ValueError):
        return {}


def _save_cache(c):
    try:
        tmp = "%s.tmp%d" % (CACHE, os.getpid())
        with open(tmp, "w") as f:
            json.dump(c, f)
        os.replace(tmp, CACHE)
    except OSError:
        pass


def released(sha, path, rel, hosts):
    rp = os.path.realpath(path)
    for s, where in rel:
        if s != sha:
            continue
        h, _c, q = where.partition(":")
        q = os.path.realpath(q)
        if h in hosts and (rp == q or rp.startswith(q + "/")):
            return True
    return False


def refusal(target, now=None, hosts=()):
    """hosts: the names a release may use for this host.  -> why target must not be deleted, or None"""
    target = os.path.abspath(target)
    if os.path.islink(target) or not os.path.lexists(target):
        return None
    rows, rel, bad = load(now)
    if bad:
        try:
            p = next((p for p, st in files_of(target) if st.st_size >= SMALL or ".odb" in os.path.basename(p)), None)
        except OSError as e:
            p = e.filename or target
        return "KEEP-DBS: %s; nothing that may be a database is deleted: %s" % (bad, p) if p else None
    sizes = {z for z, _u in rows.values()} - {None}

    def wanted(name, size):
        return size in sizes or ".odb" in os.path.basename(name)
    cache, hosts = _load_cache(), {os.uname().nodename, *hosts}
    known, t0 = len(cache), time.time_ns()
    p = target
    try:
        for p, st in files_of(target):
            with_name = ".odb" in os.path.basename(p)
            key = "%s|%d|%d|%d|%d" % (p, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
            with open(p, "rb") as f:
                head = f.read(512)
                kind = packing(head) if with_name or st.st_size >= PACKED else None
                found = []
                if head.startswith(DB) or wanted(p, st.st_size):
                    if key not in cache:
                        cache[key] = digest(f, head)[0]
                    found.append(("", cache[key]))
                if is_tar(head):
                    f.seek(0)
                    found += tar_shas(f, wanted)
            if kind is not None:
                found += packed_shas(p, kind, wanted)
            elif with_name and PACK_NAME.search(p):
                raise ValueError("this packing is not looked into")
            for member, sha in found:
                if sha in rows and not released(sha, p, rel, hosts):
                    return ("KEEP-DBS: %s%s is the database of %s (sha256 %s) on COUNT's keep list; only COUNT's written release of this sha lets it go"
                            % (p, " (member %s)" % member if member else "", rows[sha][1] or "?", sha[:12]))
    except FileNotFoundError:
        return "KEEP-DBS: %s changed while it was checked" % p
    except (OSError, EOFError, ValueError, lzma.LZMAError, tarfile.TarError, zipfile.BadZipFile, RuntimeError, NotImplementedError, subprocess.SubprocessError) as e:
        return "KEEP-DBS: %s can't be checked against COUNT's keep list (%s: %s)" % (getattr(e, "filename", None) or p, type(e).__name__, str(e)[:120])
    finally:
        new = {k: v for k, v in cache.items() if int(k.rsplit("|", 1)[1]) < t0 - 2 * 10**9}        # a file changed just now can change again within one tick of its times
        if len(new) != known:
            _save_cache(new)
    return None


def main(argv):
    if argv[:1] != ["check"] or len(argv) < 2:
        print(__doc__)
        return 2
    rc = 0
    for t in argv[1:]:
        why = refusal(t)
        print("%s: %s" % (t, why or "no database of the keep list"))
        rc = rc or bool(why)
    return int(rc)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
