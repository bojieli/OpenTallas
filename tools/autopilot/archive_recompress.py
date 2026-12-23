#!/usr/bin/env python3
"""archive_recompress.py: lossless zstd of unit files inside an /archive/opentallas-* tree (ARCHIVE-SPACE-1223), one file at a time.

OWNER'S YES NEEDED: this tool changes the archive.  Merging this file into the repository is NOT permission to run it with --apply;
only the owner's explicit yes is.  Without --apply it is a DRY RUN: nothing is written, hashed or removed (the plan is printed).
--root must be an opentallas-* folder (its resolved name starts with "opentallas-"); any other root is refused (exit 2), and so is any
path with a .partial component (a leftover .partial folder or file belongs to the owner and is never touched).

Run ON the archive host (agidock).  Nothing in the archive is changed unless a file passes every check, and an ORIGINAL is removed only
when the operator has handed out the switch (--delete-original YESFILE, a non-empty file; it is read again before EVERY removal, so
deleting it stops the removals at once) AND the file passed the whole chain:

  1. the file is a regular, unlinked, single-link file with an allowed suffix (.odb .def .spef .lib), inside --root, older than --age-min;
  2. its sha256 (streamed) equals the INDEX.tsv sha256 of its unit when INDEX names it (a 6_final.odb that INDEX does not name is
     refused unless --no-require-index): the original is never compressed if it is not the file the INDEX counted;
  3. zstd -<level> writes <name>.zst.partial; the partial is fsynced and DECOMPRESSED AGAIN: size and sha256 must equal the original's;
  4. the original must be unchanged (size, mtime) since step 2; then the partial is renamed to <name>.zst and the directory fsynced;
  5. one ledger row (both sha256, sizes, INDEX sha, level) is appended and fsynced BEFORE anything is removed (no ledger row: no removal);
  6. only now, and only with the switch: the original is unlinked.  Without the switch both files stay (a rerun with the switch re-verifies
     the existing .zst against the original and then removes the original).
Anything that fails leaves the original untouched, removes the partial and logs REFUSED.  --min-free-gb: stop (exit 3) when the free space
of --root is below it; a file whose partial could not fit above it (free < floor + 1.0 x the file's size) is skipped.  Order = the order of --list (largest superseded first is
the caller's choice).  Readers get the uncompressed bytes through `zstd -dc <name>.zst`; the INDEX sha256 stays the sha of the
UNCOMPRESSED bytes.
  archive_recompress.py [--apply] --root R --list FILE [--index R/INDEX.tsv] [--level 3] [--threads 2] [--age-min 120] [--min-free-gb 10]
                        [--ledger R/COMPRESS-ARCHIVE-1223.tsv] [--delete-original YESFILE] [--no-require-index]
Exit: 0 done, 3 stopped for low space, 2 usage."""
import argparse
import csv
import fcntl
import hashlib
import os
import re
import subprocess
import sys
import time

ALLOWED = (".odb", ".def", ".spef", ".lib")
LEDGER = "COMPRESS-ARCHIVE-1223.tsv"
AX = re.compile(r"__ax_([0-9a-f]{10})(?:__|$)")


def sha_stream(fh):
    h, n = hashlib.sha256(), 0
    for b in iter(lambda: fh.read(1 << 22), b""):
        h.update(b)
        n += len(b)
    return h.hexdigest(), n


def sha_file(p):
    with open(p, "rb") as fh:
        return sha_stream(fh)


def fsync_path(p, flags=os.O_RDONLY):
    fd = os.open(p, flags)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def load_index(path):
    """({db path: sha256}, {10-hex ax token: {sha256}}) of an INDEX.tsv; ({}, {}) when it does not exist"""
    by_path, by_tok = {}, {}
    try:
        fh = open(path, newline="")
    except OSError:
        return by_path, by_tok
    with fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            s = (r.get("sha256") or "").strip()
            if not re.fullmatch(r"[0-9a-f]{64}", s):
                continue
            if r.get("db"):
                by_path[os.path.realpath(r["db"])] = s
            by_tok.setdefault(s[:10], set()).add(s)
    return by_path, by_tok


def index_sha(index, path):
    """the INDEX sha256 of the database at path: by its db path, else by the <unit>__ax_<sha10> directory token (6_final.odb only).
    -> (sha | None, problem | None); a token that names several shas is a problem."""
    by_path, by_tok = index
    s = by_path.get(os.path.realpath(path))
    if s:
        return s, None
    if os.path.basename(path) == "6_final.odb":
        m = AX.search(os.path.basename(os.path.dirname(path)))
        if m:
            shas = by_tok.get(m.group(1), set())
            if len(shas) == 1:
                return next(iter(shas)), None
            if len(shas) > 1:
                return None, "INDEX token ax_%s names %d different sha256" % (m.group(1), len(shas))
    return None, None


class Refused(Exception):
    pass


def check_candidate(root, p, age_s, now):
    rp = os.path.realpath(p)
    if not (rp + os.sep).startswith(os.path.realpath(root) + os.sep):
        raise Refused("outside --root")
    if any(".partial" in c for c in (rp + os.sep + p).split(os.sep)):
        raise Refused(".partial component (a leftover that belongs to the owner)")
    if os.path.islink(p):
        raise Refused("symlink")
    if not p.endswith(ALLOWED):
        raise Refused("suffix not allowed")
    try:
        st = os.lstat(p)
    except OSError as e:
        raise Refused("unreadable: %s" % e.strerror)
    if not os.path.isfile(p):
        raise Refused("not a regular file")
    if st.st_nlink > 1:
        raise Refused("hardlinked (st_nlink %d)" % st.st_nlink)
    if now - st.st_mtime < age_s:
        raise Refused("younger than --age-min (may still be written)")
    return st


def compress_and_verify(p, size, orig_sha, level, threads, zstd_cmd):
    """-> (zst sha256, zst size) of <p>.zst.partial that decompresses to exactly the original; Refused otherwise (partial removed)"""
    part = p + ".zst.partial"
    try:
        r = subprocess.run(list(zstd_cmd) + ["-%d" % level, "-T%d" % threads, "-q", "-f", "-o", part, p], capture_output=True, text=True)
        if r.returncode:
            raise Refused("zstd failed rc %d: %s" % (r.returncode, r.stderr.strip()[:200]))
        fsync_path(part)
        d = subprocess.Popen(list(zstd_cmd) + ["-dc", "-q", part], stdout=subprocess.PIPE)
        back, n = sha_stream(d.stdout)
        if d.wait():
            raise Refused("the partial does not decompress")
        if (back, n) != (orig_sha, size):
            raise Refused("the partial decompresses to %d bytes sha %s, not the original's %d / %s" % (n, back[:12], size, orig_sha[:12]))
        zsha, zsize = sha_file(part)
        return zsha, zsize
    except BaseException:
        if os.path.exists(part):
            os.unlink(part)
        raise


def verify_existing_zst(p, size, orig_sha, zstd_cmd):
    z = p + ".zst"
    d = subprocess.Popen(list(zstd_cmd) + ["-dc", "-q", z], stdout=subprocess.PIPE)
    back, n = sha_stream(d.stdout)
    if d.wait() or (back, n) != (orig_sha, size):
        raise Refused("the existing %s does not decompress to the original" % os.path.basename(z))
    return sha_file(z)


def append_ledger(ledger, fields):
    fd = os.open(ledger, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, ("\t".join(str(x) for x in fields) + "\n").encode())
        os.fsync(fd)
    finally:
        os.close(fd)


def process(a, p, index, now, log):
    """one file -> 'ZST' (zst written/kept, original kept), 'REMOVED' (original removed) or raises Refused"""
    st = check_candidate(a.root, p, a.age_min * 60, now)
    size = st.st_size
    exp, prob = index_sha(index, p)
    if prob:
        raise Refused(prob)
    if exp is None and os.path.basename(p) == "6_final.odb" and a.require_index:
        raise Refused("6_final.odb is not named by the INDEX (no sha to check the original against)")
    orig_sha, n = sha_file(p)
    if n != size:
        raise Refused("size changed while hashing")
    if exp and orig_sha != exp:
        raise Refused("the original's sha256 %s is not the INDEX's %s" % (orig_sha[:12], exp[:12]))
    z = p + ".zst"
    if os.path.exists(z):
        zsha, zsize = verify_existing_zst(p, size, orig_sha, a.zstd)
        action = "ZST-EXISTING"
    else:
        zsha, zsize = compress_and_verify(p, size, orig_sha, a.level, a.threads, a.zstd)
        st2 = os.lstat(p)
        if (st2.st_size, st2.st_mtime_ns) != (st.st_size, st.st_mtime_ns):
            os.unlink(p + ".zst.partial")
            raise Refused("the original changed while it was compressed")
        os.rename(p + ".zst.partial", z)
        fsync_path(os.path.dirname(p))
        action = "ZST-WRITTEN"
    append_ledger(a.ledger, [time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.path.relpath(p, a.root), size, orig_sha, zsize, zsha,
                             exp or "-", "zstd-%d" % a.level, action])
    log("%s %s %d -> %d (%.3f) sha %s" % (action, p, size, zsize, zsize / max(size, 1), orig_sha[:12]))
    if a.delete_original and os.path.isfile(a.delete_original) and os.path.getsize(a.delete_original) > 0:
        st3 = os.lstat(p)
        if (st3.st_size, st3.st_mtime_ns) != (st.st_size, st.st_mtime_ns):
            raise Refused("the original changed before it could be removed (both files kept)")
        os.unlink(p)
        fsync_path(os.path.dirname(p))
        append_ledger(a.ledger, [time.strftime("%Y-%m-%d %H:%M:%S %Z"), os.path.relpath(p, a.root), size, orig_sha, zsize, zsha,
                                 exp or "-", "zstd-%d" % a.level, "ORIGINAL-REMOVED"])
        log("ORIGINAL-REMOVED %s freed %d" % (p, size - zsize))
        return "REMOVED", size - zsize
    return "ZST", 0


def free_bytes(root):
    s = os.statvfs(root)
    return s.f_bavail * s.f_frsize


def dry_run(a, index, log):
    """the same refusals as process() up to the hash: nothing is read in full, nothing written.  One tab-separated line per path: OK|REFUSED, size, expected gain, path, reason"""
    now, ok, gain, plain, refused = time.time(), 0, 0, 0, 0
    for line in open(a.list):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line if os.path.isabs(line) else os.path.join(a.root, line)
        try:
            st = check_candidate(a.root, p, a.age_min * 60, now)
            exp, prob = index_sha(index, p)
            if prob:
                raise Refused(prob)
            if exp is None and os.path.basename(p) == "6_final.odb" and a.require_index:
                raise Refused("6_final.odb is not named by the INDEX (no sha to check the original against)")
            g = int(st.st_size * (1 - a.ratio))
            print("OK\t%d\t%d\t%s\t%s" % (st.st_size, g, p, "zst exists (verified again, not rewritten)" if os.path.exists(p + ".zst") else ""))
            ok += 1; gain += g; plain += st.st_size
        except Refused as e:
            print("REFUSED\t0\t0\t%s\t%s" % (p, e))
            refused += 1
    log("dry-run: %d would be compressed (%.1f GB plain, expected gain %.1f GB at ratio %g), %d refused; nothing written" % (ok, plain / 1e9, gain / 1e9, a.ratio, refused))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", required=True)
    ap.add_argument("--list", required=True, help="file with one path per line (absolute or relative to --root), in processing order")
    ap.add_argument("--index")
    ap.add_argument("--ledger")
    ap.add_argument("--level", type=int, default=3)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--age-min", type=float, default=120)
    ap.add_argument("--min-free-gb", type=float, default=10)
    ap.add_argument("--delete-original", metavar="YESFILE", help="remove an original only while this file exists and is not empty")
    ap.add_argument("--no-require-index", dest="require_index", action="store_false")
    ap.add_argument("--zstd", default="zstd", help="zstd command (tests only)")
    ap.add_argument("--lock", default="/tmp/ot-archive-recompress.lock")
    ap.add_argument("--apply", action="store_true", help="WRITE (owner's yes needed); without it the run is a dry run: nothing written or hashed, the plan is printed")
    ap.add_argument("--dry-run", action="store_true", help="the default; kept so that old command lines still work (refused together with --apply)")
    ap.add_argument("--ratio", type=float, default=0.14, help="expected compressed/plain size for --dry-run (measured: odb 0.14 at -3, 0.12 at -10)")
    a = ap.parse_args(argv)
    if a.apply and a.dry_run:
        print("archive_recompress: --apply and --dry-run exclude each other", file=sys.stderr)
        return 2
    if not os.path.basename(os.path.realpath(a.root)).startswith("opentallas-"):
        print("archive_recompress: --root must be an opentallas-* folder, not %s" % os.path.realpath(a.root), file=sys.stderr)
        return 2
    a.zstd = a.zstd.split()
    a.ledger = a.ledger or os.path.join(a.root, LEDGER)
    index = load_index(a.index or os.path.join(a.root, "INDEX.tsv"))
    lock = open(a.lock, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("archive_recompress: another run holds %s" % a.lock, file=sys.stderr)
        return 2
    t0 = time.time()

    def log(m):
        print("%s %s" % (time.strftime("%H:%M:%S"), m), flush=True)

    if not a.apply:
        return dry_run(a, index, log)
    cnt = {"ZST": 0, "REMOVED": 0, "REFUSED": 0, "SKIP-NOSPACE": 0}
    freed = 0
    for line in open(a.list):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line if os.path.isabs(line) else os.path.join(a.root, line)
        if free_bytes(a.root) < a.min_free_gb * 1e9:
            log("STOP free space %.1f GB < --min-free-gb %g" % (free_bytes(a.root) / 1e9, a.min_free_gb))
            log("summary %s freed %d bytes in %.0fs" % (cnt, freed, time.time() - t0))
            return 3
        try:
            size = os.lstat(p).st_size
        except OSError:
            size = 0
        if free_bytes(a.root) < a.min_free_gb * 1e9 + 1.0 * size and not os.path.exists(p + ".zst"):
            cnt["SKIP-NOSPACE"] += 1
            log("SKIP-NOSPACE %s (%d bytes: free space is below floor + 1.0 x size)" % (p, size))
            continue
        try:
            r, gain = process(a, p, index, time.time(), log)
            cnt[r] += 1
            freed += gain
        except Refused as e:
            cnt["REFUSED"] += 1
            log("REFUSED %s: %s" % (p, e))
        except OSError as e:
            # e.g. the ledger could not be written: stop, nothing was removed after it failed
            log("STOP %s: %s" % (p, e))
            log("summary %s freed %d bytes in %.0fs" % (cnt, freed, time.time() - t0))
            return 4
    log("summary %s freed %d bytes in %.0fs" % (cnt, freed, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
