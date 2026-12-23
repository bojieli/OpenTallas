#!/usr/bin/env python3
"""archive_dedupe_links.py: replace byte-identical duplicate files inside /archive/opentallas-* by HARD LINKS (ARCHIVE-SPACE-1223, COORD).

Run ON the archive host.  No content and no path is lost: the duplicate keeps its path, it becomes another name of the kept file's inode.
  archive_dedupe_links.py --root /archive --scan "opentallas-signed-1106 opentallas-signed-1114" --log LOG.tsv [--min-mb 50] [--apply]
  archive_dedupe_links.py --root /archive --pairs PAIRS.tsv  --log LOG.tsv [--apply]     (PAIRS: keep<TAB>dup, paths relative to --root)
Without --apply nothing is written (the report says what would be linked).  Per pair, in this order; ANY failure leaves the duplicate as it is:
  1. both paths are regular files, not symlinks, under an opentallas-* folder of --root, same st_dev, different inode, size equal,
     neither younger than --age-min (mtime and ctime), the duplicate has st_nlink 1 (a shared inode frees nothing), nobody has either file
     open for writing (a /proc/*/fd scan);
  2. sha256 of BOTH read fresh in full are equal, then `cmp` of the two;
  3. the pair is rechecked (size, mtime, inode unchanged) -> ln keep dup.<pid>.lnk-tmp (beside the duplicate) -> rename over the duplicate
     (atomic: the path always exists) -> sha256 of the path again must equal;
  4. one log row (old inode, size, mtime, mode, uid, new inode, sha256) is appended and fsynced.
The mtime/ctime/owner of the duplicate path become the kept file's (the log keeps the old ones).  Order: largest first.  --scan groups
files of one size >= --min-mb, then a 1 MiB head+tail check, then the full hash; the kept file is the one named by INDEX.tsv when only one
is, else the older.  It never writes data (only a link name and one log row)."""
import argparse
import hashlib
import os
import subprocess
import sys
import time

PEEK = 1 << 20


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def peek(p, size):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        h.update(fh.read(PEEK))
        if size > 2 * PEEK:
            fh.seek(size - PEEK)
            h.update(fh.read(PEEK))
    return h.hexdigest()


def open_for_write():
    """{(dev, ino)} of every file some process holds open for writing (a /proc/*/fd + fdinfo flags scan)"""
    out = set()
    for pid in os.listdir("/proc"):
        if not pid.isdigit():
            continue
        fd_dir = "/proc/%s/fd" % pid
        try:
            fds = os.listdir(fd_dir)
        except OSError:
            continue
        for fd in fds:
            try:
                with open("/proc/%s/fdinfo/%s" % (pid, fd)) as fh:
                    flags = int(next(l for l in fh if l.startswith("flags:")).split()[1], 8)
                if flags & 3:                                    # O_WRONLY or O_RDWR
                    st = os.stat(os.path.join(fd_dir, fd))
                    out.add((st.st_dev, st.st_ino))
            except (OSError, StopIteration, ValueError):
                continue
    return out


class Skip(Exception):
    pass


def under_opentallas(root, p):
    rp = os.path.realpath(p)
    rr = os.path.realpath(root)
    if not rp.startswith(rr + os.sep):
        return False
    return os.path.relpath(rp, rr).split(os.sep)[0].startswith("opentallas-")


def check_pair(a, keep, dup, now, writers):
    for p in (keep, dup):
        if os.path.islink(p) or not os.path.isfile(p):
            raise Skip("not a regular file: %s" % p)
        if not under_opentallas(a.root, p):
            raise Skip("outside opentallas-*: %s" % p)
    sk, sd = os.lstat(keep), os.lstat(dup)
    if sk.st_dev != sd.st_dev:
        raise Skip("different device")
    if (sk.st_dev, sk.st_ino) == (sd.st_dev, sd.st_ino):
        raise Skip("already the same inode")
    if sk.st_size != sd.st_size:
        raise Skip("size differs")
    if (sk.st_mode & 0o7777, sk.st_uid, sk.st_gid) != (sd.st_mode & 0o7777, sd.st_uid, sd.st_gid):
        raise Skip("mode/owner differ: linking would change the duplicate's mode or owner")
    for s, p in ((sk, keep), (sd, dup)):
        # mtime for both; ctime only for the duplicate (linking changes the ctime of the KEPT inode: our own earlier links must not stop later ones)
        if now - s.st_mtime < a.age_min * 60 or (p == dup and now - s.st_ctime < a.age_min * 60):
            raise Skip("younger than --age-min: %s" % p)
        if (s.st_dev, s.st_ino) in writers:
            raise Skip("open for writing: %s" % p)
    if sd.st_nlink > 1:
        raise Skip("the duplicate has other names (st_nlink %d): linking frees nothing" % sd.st_nlink)
    return sk, sd


def link_pair(a, keep, dup, now, writers, log):
    sk, sd = check_pair(a, keep, dup, now, writers)
    h1, h2 = sha_file(keep), sha_file(dup)
    if h1 != h2:
        raise Skip("sha256 differs")
    if subprocess.run(["cmp", "-s", keep, dup]).returncode:
        raise Skip("cmp differs")
    sk2, sd2 = os.lstat(keep), os.lstat(dup)
    if (sk2.st_ino, sk2.st_size, sk2.st_mtime_ns) != (sk.st_ino, sk.st_size, sk.st_mtime_ns) or \
            (sd2.st_ino, sd2.st_size, sd2.st_mtime_ns) != (sd.st_ino, sd.st_size, sd.st_mtime_ns):
        raise Skip("a file changed while it was checked")
    if not a.apply:
        log("WOULD-LINK %s <- %s %d" % (keep, dup, sd.st_size))
        return 0
    tmp = "%s.%d.lnk-tmp" % (dup, os.getpid())
    os.link(keep, tmp)
    try:
        os.rename(tmp, dup)
    except BaseException:
        os.unlink(tmp)
        raise
    fd = os.open(os.path.dirname(dup), os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    if sha_file(dup) != h1:                                   # cannot happen for a hard link; recorded loudly if it does
        raise RuntimeError("sha256 of %s differs after the link" % dup)
    new = os.lstat(dup)
    fields = [time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.path.relpath(keep, a.root), os.path.relpath(dup, a.root), sd.st_size, h1,
              sd.st_ino, int(sd.st_mtime), oct(sd.st_mode & 0o7777), sd.st_uid, new.st_ino]
    fdl = os.open(a.log, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fdl, ("\t".join(str(x) for x in fields) + "\n").encode())
        os.fsync(fdl)
    finally:
        os.close(fdl)
    log("LINKED %s <- %s freed %d" % (keep, dup, sd.st_size))
    return sd.st_size


def index_paths(root, index):
    out = set()
    try:
        for i, line in enumerate(open(index)):
            c = line.split("\t")
            if i and len(c) > 4 and c[4]:
                out.add(os.path.realpath(c[4]))
    except OSError:
        pass
    return out


def scan_pairs(a, log):
    sizes = {}
    for top in a.scan.split():
        base = os.path.join(a.root, top)
        for d, dirs, files in os.walk(base):
            for f in files:
                p = os.path.join(d, f)
                try:
                    st = os.lstat(p)
                except OSError:
                    continue
                if os.path.isfile(p) and not os.path.islink(p) and st.st_size >= a.min_mb * 1e6:
                    sizes.setdefault(st.st_size, []).append((p, st))
    named = index_paths(a.root, os.path.join(a.root, "opentallas-signed-1114", "INDEX.tsv"))
    for size in sorted(sizes, reverse=True):
        grp = sizes[size]
        if len({(s.st_dev, s.st_ino) for _, s in grp}) < 2:
            continue
        by_peek = {}
        for p, s in grp:
            by_peek.setdefault(peek(p, size), []).append((p, s))
        for g in by_peek.values():
            inodes = {}
            for p, s in g:
                inodes.setdefault((s.st_dev, s.st_ino), []).append((p, s))
            if len(inodes) < 2:
                continue
            by_sha = {}
            for p, s in g:
                by_sha.setdefault(sha_file(p), []).append((p, s))
            for sha, m in by_sha.items():
                if len({(s.st_dev, s.st_ino) for _, s in m}) < 2:
                    continue
                m.sort(key=lambda x: (os.path.realpath(x[0]) not in named, x[1].st_mtime))
                keep = m[0][0]
                for p, s in m[1:]:
                    if (s.st_dev, s.st_ino) != (m[0][1].st_dev, m[0][1].st_ino):
                        yield (keep, p)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default="/archive")
    ap.add_argument("--scan")
    ap.add_argument("--pairs")
    ap.add_argument("--log", required=True)
    ap.add_argument("--min-mb", type=float, default=50)
    ap.add_argument("--age-min", type=float, default=60)
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args(argv)
    if bool(a.scan) == bool(a.pairs):
        print("give exactly one of --scan / --pairs", file=sys.stderr)
        return 2

    def log(m):
        print("%s %s" % (time.strftime("%H:%M:%S"), m), flush=True)

    if a.pairs:
        pairs = []
        for line in open(a.pairs):
            c = line.rstrip("\n").split("\t")
            if len(c) >= 2 and not line.startswith("#"):
                pairs.append(tuple(x if os.path.isabs(x) else os.path.join(a.root, x) for x in c[:2]))
        pairs.sort(key=lambda kd: -os.lstat(kd[1]).st_size if os.path.exists(kd[1]) else 0)
    else:
        pairs = scan_pairs(a, log)               # a generator: links start with the largest size group, before the scan is finished
    log("start")
    freed = n = skipped = 0
    for keep, dup in pairs:
        writers = open_for_write()
        try:
            got = link_pair(a, keep, dup, time.time(), writers, log)
            freed += got
            n += bool(got) or not a.apply
        except Skip as e:
            skipped += 1
            log("SKIP %s <- %s: %s" % (keep, dup, e))
        except OSError as e:
            skipped += 1
            log("SKIP %s <- %s: %s" % (keep, dup, e))
    log("summary linked %d skipped %d freed %d bytes" % (n, skipped, freed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
