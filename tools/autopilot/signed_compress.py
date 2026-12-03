#!/usr/bin/env python3
"""signed_compress.py: lossless zstd of the DEF/SPEF files of the signed-export store (the COMPRESS-1129 rule, made recurring).

rtx-pull holds every new unit ("DISK HOLD") when the root disk is under its reserve, and an unexported unit is never merged-DRC'd or
counted.  Run before rtx-pull: when free space is under --below GB, compress DEF/SPEF >= --min-mb older than --age-h, largest first.
An original is removed only after its .zst decompresses to the same sha256; both hashes are appended to COMPRESS-1129.tsv first.
Readers use `zstd -dc`.  ODB files are never touched.
"""
import argparse, fcntl, hashlib, os, shutil, subprocess, sys, time

LEDGER = "COMPRESS-1129.tsv"


def sha_stream(fh):
    h = hashlib.sha256()
    n = 0
    for b in iter(lambda: fh.read(1 << 22), b""):
        h.update(b)
        n += len(b)
    return h.hexdigest(), n


def indexed_units(root):
    """{"<die>/<unit>"} with an INDEX row; None without an INDEX (a plain directory)"""
    try:
        with open(os.path.join(root, "INDEX.tsv")) as fh:
            rows = [line.split("\t") for line in fh.read().splitlines()[1:]]
    except FileNotFoundError:
        return None
    return {"/".join(c[5].split("/")[-3:-1]) for c in rows if len(c) > 5}


def candidates(root, min_bytes, age_s, now=None):
    now = now or time.time()
    # FLEET-R3 12-03: a unit rtx-pull has not indexed yet is still being verified against its original files: never compress it
    indexed = indexed_units(root)
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if "partial" not in x and not x.startswith("_view")]
        if indexed is not None and "/".join(os.path.relpath(d, root).split(os.sep)[:2]) not in indexed:
            continue
        for f in files:
            if not f.endswith((".def", ".spef")):
                continue
            p = os.path.join(d, f)
            st = os.lstat(p)
            if os.path.islink(p) or st.st_nlink > 1 or st.st_size < min_bytes or now - st.st_mtime < age_s or os.path.exists(p + ".zst"):
                continue
            out.append((st.st_size, p))
    return [p for _, p in sorted(out, reverse=True)]


def compress(root, path):
    """-> bytes freed; 0 (original kept) when the round trip does not match"""
    with open(path, "rb") as fh:
        orig, size = sha_stream(fh)
    tmp = path + ".zst.tmp"
    try:
        subprocess.run(["zstd", "-3", "-T8", "-q", "-f", "-o", tmp, path], check=True)
        p = subprocess.Popen(["zstd", "-dc", "-q", tmp], stdout=subprocess.PIPE)
        back, n = sha_stream(p.stdout)
        if p.wait() or (back, n) != (orig, size):
            return 0
        with open(tmp, "rb") as fh:
            zsha, zsize = sha_stream(fh)
        shutil.copystat(path, tmp)
        os.replace(tmp, path + ".zst")
        with open(os.path.join(root, LEDGER), "a") as fh:
            fh.write("\t".join([time.strftime("%Y-%m-%d %H:%M:%S %Z"), "./" + os.path.relpath(path, root), str(size), orig,
                                str(zsize), zsha]) + "\n")
        os.unlink(path)
        return size - zsize
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default="/home/ubuntu/signed-export-1114")
    ap.add_argument("--below", type=float, default=250, help="act only while free GB is under this")
    ap.add_argument("--min-mb", type=float, default=20)
    ap.add_argument("--age-h", type=float, default=2)
    a = ap.parse_args(argv)
    free = lambda: shutil.disk_usage(a.root).free / 1e9
    if free() >= a.below:
        return 0
    lock = open("/tmp/ot-signed-compress.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    done = freed = 0
    for p in candidates(a.root, a.min_mb * 1e6, a.age_h * 3600):
        if free() >= a.below:
            break
        got = compress(a.root, p)
        done += bool(got)
        freed += got
        if not got:
            print("signed_compress: round trip mismatch or no gain, kept", p, flush=True)
    print(time.strftime("%H:%M:%S"), "signed_compress: %d files, %.1f GB freed, %.0f GB free" % (done, freed / 1e9, free()), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
