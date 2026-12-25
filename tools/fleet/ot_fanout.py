#!/usr/bin/env python3
"""ot_fanout.py SRC_HOST DST_HOST PATH [--streams 12] [--floor-gb 150] [--sample 300] [--dry]   (FLEET-UTIL 12-06)

Replicate a tree to the SAME absolute path on another host over N PARALLEL tar|ssh streams (OWNER 12-06 "why do we keep the jobs on a
single host": a tree of 336 k small files moved at 0.25 MB/s by one rsync; measured 12 MB/s for one ssh stream between some host pairs and
90-120 MB/s with 8 streams, 140-340 MB/s on the fast pairs).  Files are split into byte-balanced chunks (LPT, +20 KB per file so a chunk of
tiny files is not starved); SRC_HOST runs one `tar -T chunk | ssh DST tar -x` per chunk.  The tree is built in PATH.fanout-<pid> and
renamed to PATH only after the check: file count and bytes equal to SRC and sha256 of --sample files (every k-th by path order) equal.
Receipt PATH.fanout.json next to the tree (manifest: src, dst, counts, bytes, seconds, MB/s, sampled sha256).  Hard links across chunks
become copies; empty directories are not copied.  Refuses when DST free - bytes < --floor-gb.  An existing PATH with the same count/bytes
is skipped.  HOST `local` / `-` = this machine without ssh.  Exit 0 ok/skipped, 2 usage, 4 check failed, 5 no room.  Stdlib only."""
import argparse, hashlib, json, os, shlex, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

SSH = "ssh -o ControlPath=none -o BatchMode=yes -o ConnectTimeout=20 -c aes128-gcm@openssh.com"
PER_FILE = 20 * 1024


def is_local(h):
    return h in ("local", "-", "")


def run_on(host, cmd, inp=None, timeout=None):
    """run a shell command on host; -> CompletedProcess (text)"""
    argv = ["bash", "-c", cmd] if is_local(host) else ["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", host, cmd]
    return subprocess.run(argv, input=inp, capture_output=True, text=True, timeout=timeout)


def list_tree(host, path):
    """-> [(size, relpath)] files and symlinks, sorted by path"""
    r = run_on(host, f"cd {shlex.quote(path)} && find . \\( -type f -o -type l \\) -printf '%s\\t%P\\n'")
    if r.returncode:
        raise RuntimeError(f"list {host}:{path}: {r.stderr.strip()[:200]}")
    out = []
    for l in r.stdout.split("\n"):
        if l:
            s, p = l.split("\t", 1)
            out.append((int(s), p))
    out.sort(key=lambda x: x[1])
    return out


def chunks(files, n):
    """LPT split of [(size, path)] into <= n chunks balanced on size + PER_FILE; -> [[path]]"""
    n = max(1, min(n, len(files) or 1))
    bins = [[0, []] for _ in range(n)]
    for s, p in sorted(files, key=lambda x: -x[0]):
        b = min(bins, key=lambda b: b[0])
        b[0] += s + PER_FILE
        b[1].append(p)
    return [b[1] for b in bins if b[1]]


def sample(files, k):
    if not files or k <= 0:
        return []
    step = max(1, len(files) // k)
    return [p for s, p in files[::step] if s > 0][:k]


def sha_cmd(path, rels):
    return f"cd {shlex.quote(path)} && xargs -0 sha256sum"


def sums(host, path, rels):
    r = run_on(host, f"cd {shlex.quote(path)} && xargs -0 sha256sum", inp="\0".join(rels) + "\0")
    if r.returncode:
        raise RuntimeError(f"sha {host}: {r.stderr.strip()[:200]}")
    d = {}
    for l in r.stdout.split("\n"):
        if l:
            h, p = l.split("  ", 1)
            d[p] = h
    return d


def free_gb(host, path):
    r = run_on(host, f"p={shlex.quote(path)}; while [ ! -e \"$p\" ] && [ \"$p\" != / ]; do p=$(dirname \"$p\"); done; df -BG --output=avail \"$p\" | tail -1 | tr -dc 0-9")
    return float(r.stdout.strip() or 0)


def pipe_cmd(src, dst, path, stage, listfile):
    """shell run ON src: one tar stream into dst:stage"""
    rx = f"mkdir -p {shlex.quote(stage)} && tar -C {shlex.quote(stage)} -xpf -"
    tx = f"tar -C {shlex.quote(path)} --null -T {shlex.quote(listfile)} -cf -"
    if is_local(dst):
        return f"{tx} | ({rx})"
    return f"{tx} | {SSH} {shlex.quote(dst)} {shlex.quote(rx)}"


def fanout(src, dst, path, streams=12, floor_gb=150.0, nsample=300, dry=False, log=print):
    path = path.rstrip("/")
    t0 = time.time()
    files = list_tree(src, path)
    nbytes = sum(s for s, _ in files)
    info = dict(src=src, dst=dst, path=path, files=len(files), bytes=nbytes)
    if dry:
        info["chunks"] = [len(c) for c in chunks(files, streams)]
        return 0, info
    try:
        have = list_tree(dst, path)
        if len(have) == len(files) and sum(s for s, _ in have) == nbytes and files:
            info["skipped"] = "identical count/bytes already on dst"
            return 0, info
    except RuntimeError:
        pass
    room = free_gb(dst, os.path.dirname(path))
    if room - nbytes / 2**30 < floor_gb:
        info["error"] = f"no room: dst free {room:.0f} GB - tree {nbytes / 2**30:.1f} GB < floor {floor_gb:.0f} GB"
        return 5, info
    stage = f"{path}.fanout-{os.getpid()}"
    parts = chunks(files, streams)
    lists = []
    for i, c in enumerate(parts):
        lf = f"/tmp/ot-fanout-{os.getpid()}-{i}.lst"
        r = run_on(src, f"cat > {shlex.quote(lf)}", inp="\0".join(c) + "\0")
        if r.returncode:
            raise RuntimeError("cannot write chunk list on src")
        lists.append(lf)

    def one(i):
        r = run_on(src, f"set -o pipefail; {pipe_cmd(src, dst, path, stage, lists[i])}")
        return r.returncode, r.stderr.strip()[-200:]

    with ThreadPoolExecutor(len(parts)) as ex:
        res = list(ex.map(one, range(len(parts))))
    for lf in lists:
        run_on(src, f"rm -f {shlex.quote(lf)}")
    bad = [r for r in res if r[0]]
    if bad:
        info["error"] = f"{len(bad)} stream(s) failed: {bad[0][1]}"
        return 4, info
    got = list_tree(dst, stage)
    if len(got) != len(files) or sum(s for s, _ in got) != nbytes:
        info["error"] = f"check: dst {len(got)} files {sum(s for s, _ in got)} B != src {len(files)} files {nbytes} B"
        return 4, info
    pick = sample(files, nsample)
    a, b = sums(src, path, pick), sums(dst, stage, pick)
    if a != b:
        info["error"] = f"check: sha256 differs on {sum(1 for k in a if a[k] != b.get(k))} of {len(pick)} sampled files"
        return 4, info
    r = run_on(dst, f"mv {shlex.quote(stage)} {shlex.quote(path)}")
    if r.returncode:
        info["error"] = "rename failed: " + r.stderr.strip()[:200]
        return 4, info
    dt = time.time() - t0
    info.update(streams=len(parts), seconds=round(dt, 1), mb_s=round(nbytes / 2**20 / max(dt, 1e-3), 1), sampled=len(pick), sha256_sample=a, when=time.strftime("%FT%T"))
    run_on(dst, f"cat > {shlex.quote(path + '.fanout.json')}", inp=json.dumps(info, indent=1))
    return 0, info


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("src"); ap.add_argument("dst"); ap.add_argument("path")
    ap.add_argument("--streams", type=int, default=12)
    ap.add_argument("--floor-gb", type=float, default=150.0)
    ap.add_argument("--sample", type=int, default=300)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    if not a.path.startswith("/"):
        print("ot_fanout: PATH must be absolute", file=sys.stderr); return 2
    rc, info = fanout(a.src, a.dst, a.path, a.streams, a.floor_gb, a.sample, a.dry)
    info.pop("sha256_sample", None)
    print(json.dumps(info))
    return rc


if __name__ == "__main__":
    sys.exit(main())
