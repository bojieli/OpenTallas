#!/usr/bin/env python3
"""src_manifest: a die source tree = one main sha + an explicit overlay manifest (SRC-TREE-1115, FABLE-FLOW-1000 classes 4 and 5).

Class 4 (hardlinked, writable trees: one in-place write changed 233 paths, 58 STALE-CORE-VIEW fails) and class 5 (a die tree
drifts from main; 26 files hand-patched live) are closed by three rules this tool enforces:

  build     tree = `git archive <main sha>` of the scope + the overlay files (each listed with its sha256, checked before the
            copy).  Every file is a fresh copy (never a hardlink).  The tree carries .src-manifest.json: main sha, scope,
            overlay {path: sha256}, files {path: sha256}, manifest_hash = sha256 of that content.  `.src-manifest.sha256`
            holds the hash alone (the value adoption pins as dies.<die>.src_manifest_hash).
  publish   verify, chmod a-w every file and directory, then switch a pointer (symlink) to the tree with an atomic rename.
            A change is a NEW tree dir + a pointer switch; nothing is ever edited in place.
  verify    manifest hash self-consistent, equals --expect when given, every listed file present with its sha256, no file the
            manifest does not list, none writable (--ro).  Names each drifted file.  Exit 1 on any drift.
            On drift the CLI also names the WRITER (FLOW-TREEFORK-R1): other hardlink names of a shared file, symlinks into the tree, live
            processes inside it, newest changed files, forks from the ot-tree-fork log (--no-writers skips the scan).
  hosts     run verify on every gen host over ssh (adoption: the event is switched only when this passes on all of them).
  replicate rsync a published tree to other hosts (no hard links), verify it there before the final rename, keep it read-only.
  derive    list the files of a LIVE tree that differ from main at a sha (candidate overlay.json: explicit, with sha256).

overlay.json: {"files": {"<tree relpath>": {"from": "<source path, relative to overlay.json or absolute>", "sha256": "<hex>"}}}
A live patch is a new overlay entry in a new tree, never an edit.  Stdlib only (kit_wave ships this file to the gen host).
"""
import argparse
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import stat
import subprocess
import sys
import time
import tempfile

MANIFEST = ".src-manifest.json"
HASHFILE = ".src-manifest.sha256"
SNAPGROUP = ".snap-group"        # TOOLS-DECOUPLE phase 2 (live_tree.py): a snapshot of the die's live tree; its files share inodes with the live tree and the
                                 # die's other snapshots by design (read-only files, rename-only writes), so the shared-inode check does not apply
SNAPDELTA = ".snap-delta"        # SNAP-RO-1119: {"parent_manifest_hash", "changed": [paths]} written by live_tree.py when a snapshot is derived from a live tree that a pack just changed
FORK_JSON = ".fork.json"         # FLOW-FLEET-R1 11-22: ot-tree-fork provenance record of a fork; never part of a tree's content (a private sys_c build refused it as extra)
LINKBASE = ".link-base"          # STAGE A (COORD 11-17, QC D-steps wrote 57 GB each): text file naming the published base tree whose inodes this tree shares
DEFAULT_SCOPE = ["tools", "rtl", "physical", "plans"]
SKIP_DIRS = ("__pycache__", ".git", ".pytest_cache")
SKIP_FILES = ("*.pyc", "*.bak*", "*.orig", "*.rej")
CACHE_DIR = os.path.expanduser("~/.cache/src-manifest")
MAX_SHOW = 20


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def skipped(rel):
    parts = rel.split("/")
    return any(d in SKIP_DIRS for d in parts[:-1]) or any(fnmatch.fnmatch(parts[-1], g) for g in SKIP_FILES)


def manifest_hash(m):
    core = {k: m[k] for k in ("main_sha", "scope", "overlay", "files")}
    return hashlib.sha256(json.dumps(core, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def walk_tree(root):
    """{relpath: abs} of every regular file under root (symlinks recorded too, hashed by target text), skipping caches.
    DIRLINK-1121: os.walk lists a symlink that points at a DIRECTORY under dirnames and never descends into it, so a tracked
    directory symlink (git mode 120000, e.g. results/qc_die33_1029/bind/cores) was in the tracked list but not in the walk
    and every full-scope build refused.  It is one entry like any other symlink (hashed by its target text)."""
    out = {}
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        links = [d for d in dn if os.path.islink(os.path.join(dp, d))]
        for f in sorted(fn + links):
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, root)
            if rel in (MANIFEST, HASHFILE, LINKBASE, SNAPGROUP, SNAPDELTA, FORK_JSON) or skipped(rel):
                continue
            out[rel] = p
    return out


def dir_link(p):
    """a symlink whose target is a directory (or dangles onto nothing a file walk would list)"""
    return os.path.islink(p) and os.path.isdir(p)


def legacy_dir_links(have, want):
    """DIRLINK-1121: directory symlinks a tree holds that its manifest does not list.  Every manifest written before the
    walk recorded them is silent about them (the walk never saw them), so such a tree is still exactly its manifest; a
    manifest that lists the path is checked like any entry."""
    return {rel for rel in set(have) - set(want) if dir_link(have[rel])}


def tree_hash(p):
    if os.path.islink(p):
        return "link:" + hashlib.sha256(os.readlink(p).encode()).hexdigest()
    return sha256_file(p)


def signature(root):
    n = z = m = 0
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            try:
                st = os.lstat(os.path.join(dp, f))
            except OSError:
                continue
            n += 1
            z += st.st_size
            m = max(m, st.st_mtime_ns)
    return f"{n}:{m}:{z}"


def link_base(root):
    """the declared base tree of a link-published tree ('' = none).  Only a path that is itself a manifest tree counts."""
    try:
        b = open(os.path.join(root, LINKBASE)).read().strip()
    except OSError:
        return ""
    return b if b and os.path.isfile(os.path.join(b, MANIFEST)) else ""


def write_link_base(root, base):
    """(re)write ROOT/.link-base = realpath(base), copy+mv: a .link-base copied or hardlinked from an earlier tree (a chained link,
    e.g. D4 -> M5 -> M5T) is read-only and may share its inode with that tree's own .link-base, so it is replaced, never written through.
    The caller makes ROOT writable first."""
    dst = os.path.join(root, LINKBASE)
    tmp = dst + f".tmp.{os.getpid()}"
    with open(tmp, "w") as f:
        f.write(os.path.realpath(base) + "\n")
    os.chmod(tmp, 0o444)
    os.replace(tmp, dst)


def linked_children(root):
    """COORD 11-18: published sibling trees whose .link-base is this tree (a tools refresh child linked from it): their files are intended extra names of this tree's inodes"""
    parent, me, out = os.path.dirname(os.path.realpath(root)), os.path.realpath(root), []
    try:
        names = os.listdir(parent)
    except OSError:
        return out
    for n in names:
        c = os.path.join(parent, n)
        if c != me and os.path.isfile(os.path.join(c, LINKBASE)) and link_base(c) == me:
            out.append(c)
    return out


def links_accounted(path, rel, st, base, children):
    """every extra name of a read-only file is the same inode at rel in the declared base or in a tree linked from this one: nlink <= 1 + those"""
    names = 1
    for t in ([base] if base else []) + list(children):
        try:
            if os.lstat(os.path.join(t, rel)).st_ino == st.st_ino:
                names += 1
        except OSError:
            pass
    return st.st_nlink <= names


def shares_with_base(path, rel, base):
    """True when the file is the same inode as the file at rel in the declared base (an intended link, not a cp -al copy elsewhere)"""
    if not base:
        return False
    try:
        return os.lstat(path).st_ino == os.lstat(os.path.join(base, rel)).st_ino
    except OSError:
        return False


def snap_group(root):
    """the live tree a live_tree.py snapshot was taken from ('' = not a snapshot)"""
    try:
        return open(os.path.join(root, SNAPGROUP)).read().strip()
    except OSError:
        return ""


def verified_parent(root, lbase):
    """Find a sibling parent with an exact, immutable on-host receipt."""
    parent_dir = os.path.dirname(root)
    if lbase:
        base = os.path.realpath(lbase)
        if base != root and os.path.dirname(base) == parent_dir:
            pm = load_manifest(base)
            if (isinstance(pm, dict) and isinstance(pm.get("files"), dict)
                    and pm.get("manifest_hash") and not cached_receipt(base, pm["manifest_hash"])[0]):
                return base, pm["files"], set()
    # Live snapshots can identify an earlier parent independently of the delta link base.
    try:
        with open(os.path.join(root, SNAPDELTA)) as f:
            dl = json.load(f)
        want = dl["parent_manifest_hash"]
        changed = set(dl.get("changed") or [])
    except (OSError, ValueError, KeyError, TypeError):
        return "", {}, set()
    try:
        sibs = sorted(os.listdir(parent_dir))
    except OSError:
        return "", {}, set()
    for n in sibs:
        sib = os.path.join(parent_dir, n)
        if sib == root or sib == lbase or not os.path.isdir(sib):
            continue
        pm = load_manifest(sib)
        if not isinstance(pm, dict) or not isinstance(pm.get("files"), dict) or pm.get("manifest_hash") != want:
            continue
        errs, _info = cached_receipt(sib, want)
        if not errs:
            return sib, pm["files"], changed
    return "", {}, set()


def load_manifest(root):
    try:
        with open(os.path.join(root, MANIFEST)) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def writable(p):
    return bool(os.lstat(p).st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH)) and not os.path.islink(p)


def _same_as_parent(parent, parent_files, changed, p, rel, digest):
    """The expected digest and immutable regular inode both match the verified parent."""
    if (not parent or rel in changed or not isinstance(digest, str) or len(digest) != 64
            or parent_files.get(rel) != digest or skipped(rel)):
        return False
    try:
        a, b = os.lstat(p), os.lstat(os.path.join(parent, rel))
    except OSError:
        return False
    return (stat.S_ISREG(a.st_mode)
            and not a.st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH)
            and a.st_ino == b.st_ino and a.st_dev == b.st_dev)


def verify(root, expect="", ro=False, full=False):
    """-> (errors, info).  errors = ['SRC_MANIFEST DRIFT <path> (why)', ...]; [] = tree is exactly what the manifest says."""
    root = os.path.realpath(root)
    m = load_manifest(root)
    if m is None:
        return [f"SRC_MANIFEST MISSING {root}/{MANIFEST} (tree not built by src_manifest.py build)"], {}
    errs = []
    h = manifest_hash(m)
    if h != m.get("manifest_hash"):
        errs.append(f"SRC_MANIFEST DRIFT {MANIFEST} (manifest content does not match its own hash)")
    if expect and h != expect:
        errs.append(f"SRC_MANIFEST DRIFT {MANIFEST} (hash {h[:12]} is not the adopted {expect[:12]})")
    info = {"manifest_hash": h, "main_sha": m.get("main_sha"), "files": len(m.get("files") or {})}
    cf = os.path.join(CACHE_DIR, hashlib.md5(root.encode()).hexdigest() + ".json")
    sig = signature(root)
    if not errs and not full and not ro:
        try:
            with open(cf) as f:
                c = json.load(f)
            if c.get("sig") == sig and c.get("hash") == h:
                info["cached"] = True
                return [], info
        except (OSError, ValueError):
            pass
        try:                                             # EXTRA-CACHE-1208: a tree whose only findings are extra files (tracked content verified)
            with open(cf + ".extra") as f:
                c = json.load(f)
            if c.get("sig") == sig and c.get("hash") == h and c.get("errs"):
                info.update(cached=True, drift=len(c["errs"]))
                return list(c["errs"]), info
        except (OSError, ValueError):
            pass
    want = m.get("files") or {}
    have = walk_tree(root)
    lbase = link_base(root)
    kids = linked_children(root)
    snap = bool(snap_group(root))
    parent, parent_files, changed = verified_parent(root, lbase)
    if parent:
        info["inherited_from"] = parent
    for rel in sorted(want):
        p = have.get(rel)
        if p is None and skipped(rel) and os.path.lexists(os.path.join(root, rel)):
            p = os.path.join(root, rel)          # SNAP-RO-1119: listed by a delta pack although walk_tree skips its name (tools/_s81ph_gen.py.orig): check it where it is
        if p is None:
            errs.append(f"SRC_MANIFEST DRIFT {rel} (missing)")
        elif not _same_as_parent(parent, parent_files, changed, p, rel, want[rel]) and tree_hash(p) != want[rel]:
            errs.append(f"SRC_MANIFEST DRIFT {rel} (modified: not the manifest content)")
        elif ro and writable(p):
            errs.append(f"SRC_MANIFEST DRIFT {rel} (writable: published trees are read-only)")
        elif ro and not snap and not os.path.islink(p) and os.lstat(p).st_nlink > 1 and not shares_with_base(p, rel, lbase) \
                and not links_accounted(p, rel, os.lstat(p), lbase, kids):
            errs.append(f"SRC_MANIFEST DRIFT {rel} (hardlinked, nlink {os.lstat(p).st_nlink}: a write or chmod elsewhere reaches this file)")
    nshared = sum(1 for e in errs if "hardlinked, nlink" in e)
    if nshared:
        errs.insert(0, f"SRC_MANIFEST NOT-READY {nshared} file(s) share an inode with another path (cp -al copy elsewhere): "
                       f"a published tree must be unshared; run `src_manifest.py links TREE --find-in DIR...` to name the other paths")
    for rel in sorted(set(have) - set(want) - legacy_dir_links(have, want)):
        errs.append(f"SRC_MANIFEST DRIFT {rel} (extra: not in the manifest)")
    if ro and writable(root):
        errs.append("SRC_MANIFEST DRIFT . (tree dir writable)")
    info["drift"] = len(errs)
    # EXTRA-CACHE-1208: one file written into a published tree made every later verify re-hash the whole tree (S81 formG2g on epyc13: 336609 files,
    # 85 GB per gen, five at once saturating the disk), because the cache was written only for an error-free pass.  Extra files change no tracked
    # content (kit_wave only notes them): remember that result in a SEPARATE file, so cached_receipt / host_receipt still see no clean verification.
    if errs and not ro and all(e.endswith("(extra: not in the manifest)") for e in errs):
        try:
            os.makedirs(CACHE_DIR, exist_ok=True)
            with open(cf + ".extra.tmp", "w") as f:
                json.dump({"sig": sig, "hash": h, "errs": errs}, f)
            os.replace(cf + ".extra.tmp", cf + ".extra")
        except OSError:
            pass
    if not errs:
        try:
            os.makedirs(CACHE_DIR, exist_ok=True)
            with open(cf + ".tmp", "w") as f:
                json.dump({"sig": sig, "hash": h}, f)
            os.replace(cf + ".tmp", cf)
        except OSError:
            pass
    return errs, info



def cached_receipt(root, expect=""):
    """Reuse a completed content verification only while its immutable metadata still matches.

    This never hashes source payload again. The existing verify cache is written
    only after error-free content verification; a missing/stale cache is a miss,
    and the caller must run the normal verifier. Read-only and inode checks are
    current, not assumed from that earlier verification.
    """
    root = os.path.realpath(root)
    m = load_manifest(root)
    if m is None:
        return [f"SRC_MANIFEST CACHE MISS {root}: no manifest"], {}
    try:
        h = manifest_hash(m)
    except (KeyError, TypeError, ValueError) as e:
        return [f"SRC_MANIFEST CACHE MISS {root}: malformed manifest ({e})"], {}
    errs = []
    if h != m.get("manifest_hash"):
        errs.append("SRC_MANIFEST CACHE MISS manifest content does not match its hash")
    if expect and h != expect:
        errs.append(f"SRC_MANIFEST CACHE MISS hash {h} is not expected {expect}")
    try:
        if Path(root, HASHFILE).read_text().strip() != h:
            errs.append("SRC_MANIFEST CACHE MISS published hash file differs from manifest")
    except OSError as e:
        errs.append(f"SRC_MANIFEST CACHE MISS hash file: {e}")
    cf = os.path.join(CACHE_DIR, hashlib.md5(root.encode()).hexdigest() + ".json")
    try:
        cb = Path(cf).read_bytes()
        cached = json.loads(cb)
        cache_mtime = os.stat(cf).st_mtime_ns
    except (OSError, ValueError) as e:
        return errs + [f"SRC_MANIFEST CACHE MISS {cf}: {e}"], {}
    sig = signature(root)
    if cached.get("hash") != h or cached.get("sig") != sig:
        errs.append("SRC_MANIFEST CACHE MISS completed verification hash/signature is stale")
    have = walk_tree(root)
    want = m.get("files") or {}
    if set(have) - legacy_dir_links(have, want) != {r for r in want if not skipped(r)}:        # SNAP-RO-1119: an entry whose name the walk skips is not an inventory difference
        errs.append("SRC_MANIFEST CACHE MISS current inventory differs from verified manifest")
    paths = [root, os.path.join(root, MANIFEST), os.path.join(root, HASHFILE)] + list(have.values())
    snap = bool(snap_group(root))
    lbase = link_base(root)                                     # a link-published tree: inodes shared with exactly its declared base are intended (as verify)
    kids = linked_children(root) if not snap else []
    for dp, dn, _fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        paths.extend(os.path.join(dp, d) for d in dn)
    for q in paths:
        try:
            st = os.lstat(q)
            if not stat.S_ISLNK(st.st_mode) and st.st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH):
                errs.append(f"SRC_MANIFEST CACHE MISS writable {os.path.relpath(q, root)}")
            if stat.S_ISREG(st.st_mode) and st.st_nlink > 1 and not snap:
                rel = os.path.relpath(q, root)
                if not shares_with_base(q, rel, lbase) and not links_accounted(q, rel, st, lbase, kids):
                    errs.append(f"SRC_MANIFEST CACHE MISS shared inode {rel} nlink={st.st_nlink}")
        except OSError as e:
            errs.append(f"SRC_MANIFEST CACHE MISS stat {q}: {e}")
    info = dict(schema="opentallas.src_manifest.cached_receipt.v1", verdict="PASS" if not errs else "MISS",
                source=root, manifest_hash=h, main_sha=m.get("main_sha"), files=len(want),
                signature=sig, cache_path=cf, cache_mtime_ns=cache_mtime,
                cache_sha256=hashlib.sha256(cb).hexdigest(),
                basis="completed content verification cache plus current read-only inventory and published-link checks")
    return errs, info

def host_receipt(root, expect=""):
    """HOST-RECEIPT-1120 (FLEET-WATCH-1015, fix after COORD 11-20: cached_receipt also demands read-only + unshared inodes, which rejected the live hardlinked _work trees: 8 misses, 7 launch defers).
    A host's COMPLETENESS receipt: the manifest hashes to `expect`, the published hash file says the same, and a completed content verification ON THIS HOST (the verify cache, written only after an
    error-free full hash pass) still matches the tree's file count / newest mtime / total size.  Immutability (read-only, unshared) is not asked.  Stat-only: no payload is read.  -> (errs, info)"""
    root = os.path.realpath(root)
    m = load_manifest(root)
    if m is None:
        return [f"SRC_MANIFEST RECEIPT MISS {root}: no manifest"], {}
    try:
        h = manifest_hash(m)
    except (KeyError, TypeError, ValueError) as e:
        return [f"SRC_MANIFEST RECEIPT MISS {root}: malformed manifest ({e})"], {}
    errs = []
    if h != m.get("manifest_hash"):
        errs.append("SRC_MANIFEST RECEIPT MISS manifest content does not match its hash")
    if expect and h != expect:
        errs.append(f"SRC_MANIFEST RECEIPT MISS hash {h[:12]} is not expected {expect[:12]}")
    try:
        if Path(root, HASHFILE).read_text().strip() != h:
            errs.append("SRC_MANIFEST RECEIPT MISS published hash file differs from manifest")
    except OSError as e:
        errs.append(f"SRC_MANIFEST RECEIPT MISS hash file: {e}")
    cf = os.path.join(CACHE_DIR, hashlib.md5(root.encode()).hexdigest() + ".json")
    try:
        cached = json.loads(Path(cf).read_bytes())
    except (OSError, ValueError) as e:
        return errs + [f"SRC_MANIFEST RECEIPT MISS no completed verification on this host ({cf}: {e})"], {}
    if cached.get("hash") != h or cached.get("sig") != signature(root):
        errs.append("SRC_MANIFEST RECEIPT MISS the completed verification on this host no longer matches the tree (files added, removed or changed)")
    return errs, dict(verdict="PASS" if not errs else "MISS", source=root, manifest_hash=h, files=len(m.get("files") or {}))


def shared_inodes(root, limit=0):
    """stat-only scan (no hashing: cheap enough for every tick): [(relpath, nlink)] of every regular file with nlink > 1, i.e. a file
    another path (a `cp -al` copy in some lane's tree) can change.  A published tree must have none (TOOLS-CONVERGE-1116, 2nd
    occurrence: S81 cmp_B6gF2s, HEAD fable-fix-head-serdes/tree5)."""
    out = []
    lbase = link_base(root)
    kids = linked_children(root)      # COORD 11-18: extra names that are the same inode in the base or in a tree linked FROM this one are intended (a tools refresh child)
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            p = os.path.join(dp, f)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            if stat.S_ISREG(st.st_mode) and st.st_nlink > 1 and not shares_with_base(p, os.path.relpath(p, root), lbase):
                rel = os.path.relpath(p, root)
                if not st.st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH) and links_accounted(p, rel, st, lbase, kids):
                    continue
                out.append((rel, st.st_nlink))
                if limit and len(out) >= limit:
                    return out
    return out


def links_report(root, find_in=(), show=20):
    """-> (errors, n): 'SRC_MANIFEST SHARED-INODE <path> (nlink n[, also <path>])'; find_in = dirs searched for the other names"""
    bad = shared_inodes(root)
    errs = []
    inos = {}
    for rel, n in bad[:show]:
        inos[os.lstat(os.path.join(root, rel)).st_ino] = rel
    partners = {}
    if find_in and inos:
        for top in find_in:
            for dp, dn, fn in os.walk(top):
                if os.path.realpath(dp).startswith(os.path.realpath(root)):
                    dn[:] = []
                    continue
                for f in fn:
                    pp = os.path.join(dp, f)
                    try:
                        i = os.lstat(pp).st_ino
                    except OSError:
                        continue
                    if i in inos and i not in partners:
                        partners[i] = pp
                if len(partners) == len(inos):
                    break
    for rel, n in bad[:show]:
        ino = os.lstat(os.path.join(root, rel)).st_ino
        errs.append(f"SRC_MANIFEST SHARED-INODE {rel} (nlink {n}" + (f", also {partners[ino]}" if ino in partners else "") + ")")
    if len(bad) > show:
        errs.append(f"SRC_MANIFEST SHARED-INODE ... and {len(bad) - show} more of {len(bad)}")
    return errs, len(bad)



# ---- who broke a seal (FLOW-TREEFORK-R1, FABLE-FLOW-2000 A4) ---------------------------------------------------------
# 11-21: the D27d3 verify --ro said "324,773 files nlink 11" and nothing else; it took a lane an hour to find that a cp -al compose and
# a lane's cp -al of a symlink were the writers.  On a failed verify the CLI now names them, from stat calls only (bounded time):
#   - other names of a shared inode: the same relpath probed under every dir up to depth 4 below <scratch>/claude (cp -al keeps the layout);
#   - symlinks in those dirs that resolve into the tree (a lane "private" tree that is really this one);
#   - live processes whose cwd or open files are inside the tree (pid, OT_LANE, cmdline);
#   - for modified / extra files: the newest mtimes;
#   - forks of this tree from ~/.local/state/ot-tree-fork/forks.jsonl (those are nlink-1, listed for completeness).
WRITER_DEPTH = 4
WRITER_MAX_DIRS = 200000


def _scan_roots():
    env = os.environ.get("OT_SEAL_SCAN_ROOTS")
    if env is not None:
        return [r for r in env.split(":") if r]
    import glob
    return sorted(glob.glob("/srv/opentallas-scratch*/claude"))


def _lane_of(path):
    parts = path.split("/")
    for i in range(len(parts) - 2, -1, -1):
        if parts[i] == "claude":
            return parts[i + 1]
    return "?"


def _candidate_dirs(roots, skip, budget_end, depth=WRITER_DEPTH):
    """(dir) up to depth below each root, never descending into skip (the tree itself) or through symlinks; bounded"""
    n = 0
    seen = set()
    for r in roots:
        frontier = [(r, 0)]
        while frontier:
            d, k = frontier.pop()
            rd = os.path.realpath(d)
            if rd in seen or rd == skip or rd.startswith(skip + "/"):
                continue
            seen.add(rd)
            yield d
            n += 1
            if n >= WRITER_MAX_DIRS or time.time() > budget_end:
                return
            if k >= depth:
                continue
            try:
                with os.scandir(d) as it:
                    for e in it:
                        if e.is_dir(follow_symlinks=False) and e.name not in SKIP_DIRS:
                            frontier.append((e.path, k + 1))
                        elif e.is_symlink():
                            yield e.path
            except OSError:
                pass


def writer_report(root, errs, scan_roots=None, budget_s=None, show=5):
    """-> ['SRC_MANIFEST WRITER ...'] naming who wrote into / linked to ROOT, for the drift kinds in errs"""
    root = os.path.realpath(root)
    budget_end = time.time() + float(budget_s if budget_s is not None else os.environ.get("OT_SEAL_WRITER_BUDGET_S", "120"))
    kinds = {}
    for e in errs:
        m = re.match(r"SRC_MANIFEST DRIFT (\S+) \((\w+)", e)
        if m and m.group(1) != ".":
            kinds.setdefault(m.group(2), []).append(m.group(1))
    out = []
    try:
        rdev = os.lstat(root).st_dev
    except OSError:
        return out
    roots = _scan_roots() if scan_roots is None else list(scan_roots)
    shared = []
    for rel in kinds.get("hardlinked", [])[:show]:
        try:
            st = os.lstat(os.path.join(root, rel))
            shared.append((rel, st.st_ino, st.st_nlink))
        except OSError:
            pass
    partners, intolinks = {}, []
    for d in _candidate_dirs(roots, root, budget_end):
        if os.path.islink(d):
            try:
                res = os.path.realpath(d)
            except OSError:
                continue
            if res == root or res.startswith(root + "/"):
                intolinks.append((d, os.readlink(d)))
            continue
        for rel, ino, _n in shared:
            q = os.path.join(d, rel)
            try:
                st = os.lstat(q)
            except OSError:
                continue
            if st.st_ino == ino and st.st_dev == rdev and os.path.realpath(q) != os.path.join(root, rel):
                partners.setdefault(rel, []).append((d, st.st_mtime))
    nshared = len(kinds.get("hardlinked", []))
    for rel, ino, n in shared:
        ps = partners.get(rel, [])
        if ps:
            names = ", ".join(f"{p} (lane {_lane_of(p)}, mtime {time.strftime('%m-%d %H:%M', time.localtime(mt))})" for p, mt in ps[:6])
            out.append(f"SRC_MANIFEST WRITER hardlink {rel} (nlink {n}) also named in tree(s): {names}"
                       + (f" and {len(ps) - 6} more" if len(ps) > 6 else ""))
        else:
            out.append(f"SRC_MANIFEST WRITER hardlink {rel} (nlink {n}): other names not found at the same relpath under {':'.join(roots) or '-'} "
                       f"(run `src_manifest.py links {root} --find-in DIR`)")
    if nshared:
        trees = sorted({p for ps in partners.values() for p, _ in ps})
        out.append(f"SRC_MANIFEST WRITER hardlink summary: {nshared} shared file(s); trees holding other names: "
                   + (", ".join(trees[:10]) if trees else "none found") + ".  Fix: the other tree is re-made with ot-tree-fork (nlink-1), "
                   "or this tree's files are privatised (copy + mv) before the seal")
    for d, t in intolinks[:10]:
        out.append(f"SRC_MANIFEST WRITER symlink {d} -> {t} (lane {_lane_of(d)}) resolves into this tree: writes through it land here; "
                   f"that lane needs `ot-tree-fork {root} <its dir>`")
    for pid, lane, what, cmd in _procs_in(root)[:10]:
        out.append(f"SRC_MANIFEST WRITER process pid {pid} lane {lane or '?'} has {what} inside the tree: {cmd[:160]}")
    changed = kinds.get("modified", []) + kinds.get("extra", []) + kinds.get("writable", [])
    if changed:
        rows = []
        for rel in changed:
            try:
                st = os.lstat(os.path.join(root, rel))
                rows.append((st.st_mtime, rel, st.st_uid))
            except OSError:
                pass
        rows.sort(reverse=True)
        out.append(f"SRC_MANIFEST WRITER changed {len(changed)} file(s) (modified/extra/writable), newest: "
                   + ", ".join(f"{r} {time.strftime('%m-%d %H:%M:%S', time.localtime(mt))} uid {u}" for mt, r, u in rows[:show]))
    try:
        with open(os.path.expanduser("~/.local/state/ot-tree-fork/forks.jsonl")) as f:
            fk = [json.loads(l) for l in f if root in l]
        for r in [x for x in fk if x.get("src_real") == root][-5:]:
            out.append(f"SRC_MANIFEST WRITER fork (nlink-1, harmless) {r.get('dst')} lane {r.get('lane') or '?'} at {r.get('time_utc')}")
    except (OSError, ValueError):
        pass
    if time.time() > budget_end:
        out.append("SRC_MANIFEST WRITER scan stopped at its time budget (OT_SEAL_WRITER_BUDGET_S): the list may be incomplete")
    return out


def _procs_in(root):
    """[(pid, OT_LANE, 'cwd'|'open file <path>', cmdline)] of this user's processes with cwd or an open fd inside root"""
    out = []
    me = os.getpid()
    try:
        pids = [int(p) for p in os.listdir("/proc") if p.isdigit()]
    except OSError:
        return out
    pre = root + "/"
    for pid in pids:
        if pid == me:
            continue
        hit = ""
        try:
            cwd = os.readlink(f"/proc/{pid}/cwd")
            if cwd == root or cwd.startswith(pre):
                hit = "cwd"
            else:
                for fd in os.listdir(f"/proc/{pid}/fd"):
                    try:
                        t = os.readlink(f"/proc/{pid}/fd/{fd}")
                    except OSError:
                        continue
                    if t.startswith(pre):
                        hit = f"open file {t[len(pre):]}"
                        break
        except OSError:
            continue
        if not hit:
            continue
        lane, cmd = "", ""
        try:
            env = open(f"/proc/{pid}/environ", "rb").read().split(b"\0")
            lane = next((e[8:].decode(errors="replace") for e in env if e.startswith(b"OT_LANE=")), "")
            cmd = open(f"/proc/{pid}/cmdline", "rb").read().replace(b"\0", b" ").decode(errors="replace").strip()
        except OSError:
            pass
        out.append((pid, lane, hit, cmd))
    return out


def report(errs):
    for e in errs[:MAX_SHOW]:
        print(e)
    if len(errs) > MAX_SHOW:
        print(f"SRC_MANIFEST DRIFT ... and {len(errs) - MAX_SHOW} more")


# ---- build ----------------------------------------------------------------------------------------------------------

def git_archive(repo, sha, scope, out, lazy=False):
    """write the scope of commit `sha` into out: ls-tree + cat-file (no .gitattributes / export filters, exact blobs).
    A missing blob (partial clone without it) is an error naming the path, never a silent skip.
    SNAP-RO-1119: the tracked list is the ONE list of the tree: a path the manifest walk skips (*.orig, *.bak*, *.rej, *.pyc, caches) is neither written nor listed.
    -> the relpaths written (build records exactly these, plus its overlay)."""
    lt = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "-z", sha, "--"] + list(scope), capture_output=True)
    if lt.returncode:
        raise SystemExit(f"git ls-tree {sha} failed: {lt.stderr.decode()[-300:]}")
    ents = []
    for rec in lt.stdout.split(b"\0"):
        if not rec:
            continue
        meta, path = rec.split(b"\t", 1)
        mode, typ, oid = meta.decode().split()
        if typ == "blob" and not skipped(path.decode()):
            ents.append((mode, oid, path.decode()))
    if not ents:
        raise SystemExit(f"scope {scope} is empty at {sha}")
    cf = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          env=dict(os.environ) if lazy else dict(os.environ, GIT_NO_LAZY_FETCH="1"))
    try:
        for mode, oid, path in ents:
            cf.stdin.write(oid.encode() + b"\n")
            cf.stdin.flush()
            hdr = cf.stdout.readline().split()
            if len(hdr) != 3 or hdr[1] != b"blob":
                raise SystemExit(f"blob {oid[:12]} of {path} not available in {repo} (partial clone: check out the scope first, or lazy=True)")
            data = cf.stdout.read(int(hdr[2]))
            cf.stdout.read(1)
            dest = os.path.join(out, path)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            if mode == "120000":
                os.symlink(data.decode(), dest)
            else:
                with open(dest, "wb") as f:
                    f.write(data)
                os.chmod(dest, 0o755 if mode == "100755" else 0o644)
    finally:
        cf.stdin.close()
        cf.wait()
    return [p for _m, _o, p in ents]


TOOLS_SCOPE = ("tools/", "physical/common_flow/", "rtl/lib/", "rtl/common/")


def check_pin(repo, sha, main_ref, rt_root):
    """TOOLS-CONVERGE-1115 (FABLE-FLOWCLASS-TOOLSKEW-2030 2.2): the pinned tools_sha must be an ancestor of main_ref and, when
    rt_root is given, have rt/<sha12>.manifest.json there.  Errors -> SystemExit."""
    if main_ref:
        r = subprocess.run(["git", "-C", repo, "merge-base", "--is-ancestor", sha, main_ref], capture_output=True)
        if r.returncode:
            raise SystemExit(f"refuse: tools_sha {sha[:12]} is not an ancestor of {main_ref} (a die tree is built from merged main only)")
    if rt_root and not os.path.isfile(os.path.join(rt_root, f"{sha[:12]}.manifest.json")):
        raise SystemExit(f"refuse: no {rt_root}/{sha[:12]}.manifest.json (tools_sha is not published as an rt tree on this host)")


def tool_overlay_errors(ov, die, allow_file, now=None):
    """overlay entries under the TOOLS scope are refused unless tool_skew_allow.json lists them for the die with a branch_sha
    and an expiry (ISO date-time) at most 12 h away.  -> [error text]"""
    import datetime
    tools = sorted(r for r in ov if r.startswith(TOOLS_SCOPE))
    if not tools:
        return []
    now = now or datetime.datetime.now()
    try:
        allow = (json.load(open(allow_file)) if allow_file else {}).get(die or "", {})
    except (OSError, ValueError):
        allow = {}
    errs = []
    for rel in tools:
        ent = next((e for pat, e in allow.items() if pat == rel or fnmatch.fnmatchcase(rel, pat)), None)
        try:
            exp = datetime.datetime.fromisoformat(str((ent or {}).get("expires", "")))
        except ValueError:
            exp = None
        if ent is None or not ent.get("branch_sha") or exp is None:
            errs.append(f"overlay {rel} is a TOOL (only DATA may be overlaid); allow it per die with branch_sha + expires in tool_skew_allow.json")
        elif exp < now or exp > now + datetime.timedelta(hours=12):
            errs.append(f"overlay {rel}: allowlist expiry {exp} must be in the future and within 12 h")
    return errs


# ---- frozen views by content hash (KV-R 11-16, FABLE-FLOW-2000) ------------------------------------------------------

def view_hash_errors(root):
    """[error] for every <view>/landing_evidence (provenance.json + manifest.json) under root whose frozen files do not have the
    sha256 the view's own provenance records (signoff.json, <m>.lef, <m>_tt.lib, face_guard_source.py), or whose manifest.json lists a
    stale hash.  A tree with such a view must not be built or published (w652/w653/w672: face tool 5083985a != frozen 7ecd3a0d failed
    hard_landing.prove at gen).  Same rule as tools/autopilot/view_by_hash.py check; stdlib only, because this file ships alone."""
    errs = []
    for dp, dn, fn in os.walk(root):
        if os.path.basename(dp) != "landing_evidence" or "provenance.json" not in fn or "manifest.json" not in fn:
            continue
        rel = os.path.relpath(dp, root)
        try:
            prov = json.load(open(os.path.join(dp, "provenance.json")))
            man = json.load(open(os.path.join(dp, "manifest.json")))
            master = man["master"]
            exp = prov.get("export") or {}
            want = {"signoff.json": exp.get("signoff_sha256"), "face_guard_source.py": (prov.get("kit") or {}).get("face_guard_sha256")}
            for name, sha in (exp.get("files_sha256") or {}).items():
                if name in (master + ".lef", master + "_tt.lib"):
                    want[name] = sha
            for name, sha in want.items():
                if not sha:
                    continue
                f = os.path.join(dp, name)
                if not os.path.isfile(f):
                    errs.append(f"VIEW-HASH {rel}: {name} missing")
                elif sha256_file(f) != sha:
                    errs.append(f"VIEW-HASH {rel}: {name} {sha256_file(f)[:8]} != provenance {sha[:8]}")
            for name, sha in (man.get("sha256") or {}).items():
                f = os.path.join(dp, name)
                if os.path.isfile(f) and sha256_file(f) != sha:
                    errs.append(f"VIEW-HASH {rel}: manifest.json stale hash for {name}")
        except (OSError, ValueError, KeyError) as e:
            errs.append(f"VIEW-HASH {rel}: unreadable evidence ({type(e).__name__}: {e})")
    return errs


def build(repo, sha, overlay_json, scope, out, die="", allow_file="", main_ref="origin/main", rt_root=""):
    if os.path.exists(out):
        raise SystemExit(f"refuse: {out} exists (a tree is built once into a new dir, never rebuilt in place)")
    sha = subprocess.run(["git", "-C", repo, "rev-parse", sha + "^{commit}"], capture_output=True, text=True,
                         check=True).stdout.strip()
    check_pin(repo, sha, main_ref, rt_root)
    ov = {}
    if overlay_json:
        base = os.path.dirname(os.path.abspath(overlay_json))
        ov = json.load(open(overlay_json)).get("files") or {}
        for rel, e in ov.items():
            src = e["from"] if os.path.isabs(e["from"]) else os.path.join(base, e["from"])
            if not os.path.isfile(src) or sha256_file(src) != e["sha256"]:
                raise SystemExit(f"overlay {rel}: source {src} missing or sha256 != declared {e['sha256'][:12]}")
            if rel.startswith("/") or ".." in rel.split("/"):
                raise SystemExit(f"overlay path {rel} escapes the tree")
    bad = tool_overlay_errors(ov, die, allow_file)
    if bad:
        raise SystemExit("refuse:\n  " + "\n  ".join(bad))
    tmp = out + ".building"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    tracked = git_archive(repo, sha, scope, tmp)
    for rel, e in sorted(ov.items()):
        src = e["from"] if os.path.isabs(e["from"]) else os.path.join(os.path.dirname(os.path.abspath(overlay_json)), e["from"])
        dest = os.path.join(tmp, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.lexists(dest):
            os.unlink(dest)
        shutil.copyfile(src, dest)                      # a fresh inode, never a link
        os.chmod(dest, os.stat(src).st_mode & 0o755 | 0o644)
    vh = view_hash_errors(tmp)
    if vh:                                              # fail closed: a view whose bytes differ from its provenance never ships
        shutil.rmtree(tmp, ignore_errors=True)
        raise SystemExit("refuse: frozen view hash mismatch:\n  " + "\n  ".join(vh[:20]))
    # SNAP-RO-1119: manifest = the tracked list + the overlay, nothing else; a file the tree holds beyond that list is a build error, never an entry
    listed = sorted(set(tracked) | {r for r in ov if not skipped(r)})
    walked = walk_tree(tmp)
    if set(walked) != set(listed):
        shutil.rmtree(tmp, ignore_errors=True)
        raise SystemExit("refuse: tree and tracked list differ: " + ", ".join(sorted(set(walked) ^ set(listed))[:10]))
    files = {rel: tree_hash(os.path.join(tmp, rel)) for rel in listed}
    m = {"version": 1, "main_sha": sha, "scope": list(scope), "overlay": {r: e["sha256"] for r, e in sorted(ov.items())},
         "files": files}
    m["manifest_hash"] = manifest_hash(m)
    with open(os.path.join(tmp, MANIFEST), "w") as f:
        json.dump(m, f, indent=0, sort_keys=True)
    with open(os.path.join(tmp, HASHFILE), "w") as f:
        f.write(m["manifest_hash"] + "\n")
    os.rename(tmp, out)
    return m


SEAL_CAP = 2000                  # overlay entries carried inline in a seal record (the full manifest goes to --out)


def _seal_cache_path(root):
    return os.path.join(CACHE_DIR, "seal-" + hashlib.md5(os.path.realpath(root).encode()).hexdigest() + ".json")


def seal(root, out="", jobs=8):
    """FLOW-FLEET-R1 11-22 (OWNER: private family-plan kits count directly): the manifest of a private tree (an ot-tree-fork copy of a
    manifest tree, edited by its lane) as it is NOW = the parent's main sha + every file that differs from the parent (or was in its overlay)
    as overlay, each with its sha256.  Never writes inside the tree: the full manifest goes to OUT (json, .gz when OUT ends in .gz).
    An unedited tree that verifies against its own manifest seals to that manifest (no rehash beyond verify).  -> (record, refusal)"""
    import concurrent.futures
    root = os.path.realpath(root)
    m0 = load_manifest(root)
    if not m0 or not m0.get("main_sha") or not isinstance(m0.get("files"), dict):
        return None, (f"SRC_MANIFEST SEAL-REFUSED {root}: no parent {MANIFEST} with a main sha (not a manifest tree or an ot-tree-fork copy of one); "
                      "fork the die src with ot-tree-fork (kit_wave.py private-spec --fork src) so the sign-off carries src provenance")
    h0 = manifest_hash(m0)
    ro_tree = not writable(root)
    errs = verify(root, ro=False)[0] if ro_tree else ["writable tree: hashed"]   # a published read-only tree: its own (cached) verify; a fork: hash it
    newest = 0
    if not errs:
        m, changed, added, deleted = m0, [], [], []
    else:
        try:
            with open(_seal_cache_path(root)) as f:
                cache = json.load(f)
        except (OSError, ValueError):
            cache = {}
        have = walk_tree(root)

        def one(rel):
            p = have[rel]
            st = os.lstat(p)
            key = f"{st.st_dev}:{st.st_ino}:{st.st_size}:{st.st_mtime_ns}"
            c = cache.get(rel)
            if c and c[0] == key:
                return rel, c[1], key, st.st_mtime
            return rel, tree_hash(p), key, st.st_mtime
        files, nc = {}, {}
        with concurrent.futures.ThreadPoolExecutor(max(1, int(jobs))) as ex:
            for rel, h, key, mt in ex.map(one, sorted(have)):
                files[rel] = h
                nc[rel] = [key, h]
                newest = max(newest, mt)
        pf, pov = m0.get("files") or {}, m0.get("overlay") or {}
        changed = sorted(r for r in files if r in pf and pf[r] != files[r])
        added = sorted(r for r in files if r not in pf)
        deleted = sorted(r for r in pf if r not in files)
        ov = {r: files[r] for r in sorted(files) if r in pov or r in changed or r in added}
        errs = [] if files == pf else errs
        m = m0 if files == pf else {"version": 1, "main_sha": m0["main_sha"], "scope": list(m0.get("scope") or DEFAULT_SCOPE), "overlay": ov, "files": files}
        if m is not m0:
            m["manifest_hash"] = manifest_hash(m)
        try:
            os.makedirs(CACHE_DIR, exist_ok=True)
            with open(_seal_cache_path(root) + ".tmp", "w") as f:
                json.dump(nc, f)
            os.replace(_seal_cache_path(root) + ".tmp", _seal_cache_path(root))
        except OSError:
            pass
    rec = {"schema": "opentallas.src_seal.v1", "tree": root, "manifest_hash": m.get("manifest_hash") or manifest_hash(m), "main_sha": m["main_sha"],
           "parent_manifest_hash": h0, "tree_read_only": ro_tree, "files": len(m.get("files") or {}), "overlay_n": len(m.get("overlay") or {}),
           "overlay": dict(list(sorted((m.get("overlay") or {}).items()))[:SEAL_CAP]), "changed_vs_parent": len(changed), "added_vs_parent": len(added),
           "deleted_vs_parent": deleted[:200], "deleted_n": len(deleted), "newest_mtime": newest or None, "sealed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "host": os.uname().nodename, "unchanged": not errs}
    if out:
        import gzip
        body = json.dumps(dict(m, seal={k: v for k, v in rec.items() if k != "overlay"}), sort_keys=True).encode()
        tmp = out + f".tmp{os.getpid()}"
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with (gzip.open(tmp, "wb") if out.endswith(".gz") else open(tmp, "wb")) as f:
            f.write(body)
        os.replace(tmp, out)
        rec["out"] = os.path.abspath(out)
    return rec, ""


def make_ro(root):
    for dp, dn, fn in os.walk(root, topdown=False):
        for f in fn:
            p = os.path.join(dp, f)
            if not os.path.islink(p) and os.lstat(p).st_mode & 0o222:
                os.chmod(p, os.lstat(p).st_mode & ~0o222)           # a file already a-w (e.g. one linked from the base) is left alone: no chmod of a shared inode
        if os.lstat(dp).st_mode & 0o222:
            os.chmod(dp, os.lstat(dp).st_mode & ~0o222)


def switch_pointer(pointer, tree):
    """atomic: pointer -> tree (a symlink); never writes inside either tree"""
    tmp = f"{pointer}.new.{os.getpid()}"
    if os.path.lexists(tmp):
        os.unlink(tmp)
    os.symlink(os.path.abspath(tree), tmp)
    os.replace(tmp, pointer)


def publish(tree, pointer=""):
    errs, info = verify(tree, full=True)
    if errs:
        report(errs)
        raise SystemExit("publish refused: tree does not match its manifest")
    vh = view_hash_errors(tree)
    if vh:
        for e in vh[:MAX_SHOW]:
            print(e)
        raise SystemExit("publish refused: frozen view hash mismatch (view_by_hash.py stage repairs it by the recorded sha)")
    make_ro(tree)
    errs, info = verify(tree, ro=True, full=True)
    if errs:
        report(errs)
        for w in writer_report(tree, errs):
            print(w)
        raise SystemExit("publish refused: tree not read-only after chmod")
    if pointer:
        if os.path.lexists(pointer) and not os.path.islink(pointer):
            raise SystemExit(f"refuse: pointer {pointer} exists and is not a symlink")
        switch_pointer(pointer, tree)
    index_add(tree, info.get("manifest_hash", ""))
    return info


def derive(live, repo, sha, scope):
    """candidate overlay: live-tree files whose content differs from (or is absent in) main at sha"""
    out = {}
    tmp = tempfile.mkdtemp(prefix="srcm-derive-")
    try:
        git_archive(repo, sha, scope, tmp)
        base = {rel: tree_hash(p) for rel, p in walk_tree(tmp).items()}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for rel, p in walk_tree(live).items():
        if not any(rel == s.rstrip("/") or rel.startswith(s.rstrip("/") + "/") for s in scope):
            continue
        if os.path.islink(p):
            continue
        h = sha256_file(p)
        if base.get(rel) != h:
            out[rel] = {"from": os.path.abspath(p), "sha256": h, "main": "absent" if rel not in base else "differs"}
    return {"main_sha": sha, "files": out}


# ---- delta (v2 trees without a rebuild or a 48 GB network copy) --------------------------------------------------------------

def delta_make(repo, old_tree, new_sha, out, drop_overlay=(), paths=None):
    """pack = the paths whose content differs between the tree's main sha and new_sha inside the tree's scope (typically 40-80 files):
    out/delta.json + out/files/<path>.  A changed path that the tree's overlay carries is refused (the overlay wins; re-derive it)."""
    m = load_manifest(old_tree)
    if not m:
        raise SystemExit(f"{old_tree} has no manifest")
    new_sha = subprocess.run(["git", "-C", repo, "rev-parse", new_sha + "^{commit}"], capture_output=True, text=True,
                             check=True).stdout.strip()
    spec = list(paths) if paths else list(m["scope"])          # WAVE-FLOW-R2: --paths restricts the pack (tools-only refresh: plan and RTL stay byte-identical)
    if paths and not all(any(x == sc or x.startswith(sc + "/") for sc in m["scope"]) for x in spec):
        raise SystemExit("refuse: --paths outside the tree scope " + ",".join(m["scope"]))
    nm = subprocess.run(["git", "-C", repo, "diff", "--name-status", "-z", "--no-renames", m["main_sha"], new_sha, "--"] + spec,
                        capture_output=True, text=True, check=True).stdout.split("\0")
    recs = [(nm[i], nm[i + 1]) for i in range(0, len(nm) - 1, 2) if not skipped(nm[i + 1])]    # SNAP-RO-1119: a path the walk skips is never listed (n46_s1: tools/_s81ph_gen.py.orig)
    drop = set(drop_overlay)
    clash = [p for _st, p in recs if p in m["overlay"] and p not in drop]
    if clash:
        raise SystemExit("refuse: paths changed on main are overlaid by the tree: " + ", ".join(clash[:10]))
    if os.path.exists(out):
        raise SystemExit(f"refuse: {out} exists")
    os.makedirs(os.path.join(out, "files"))
    add, delete = {}, []
    for st, path in recs:
        if st == "D":
            delete.append(path)
            continue
        blob = subprocess.run(["git", "-C", repo, "cat-file", "blob", f"{new_sha}:{path}"], capture_output=True, check=True).stdout
        mode = subprocess.run(["git", "-C", repo, "ls-tree", new_sha, "--", path], capture_output=True, text=True).stdout.split()[0]
        dest = os.path.join(out, "files", path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(blob)
        add[path] = {"sha256": hashlib.sha256(blob).hexdigest(), "exec": mode == "100755", "link": mode == "120000"}
    json.dump({"old_manifest_hash": m["manifest_hash"], "old_main": m["main_sha"], "new_main": new_sha, "scope": m["scope"],
               "add": add, "delete": delete, "overlay_drop": sorted(drop & set(m["overlay"]))},
              open(os.path.join(out, "delta.json"), "w"), indent=0, sort_keys=True)
    return len(add), len(delete)


def link_tree(src, dst):
    """STAGE A: dst = the directory structure of src with every regular file HARDLINKED from src (unchanged files cost nothing), symlinks recreated.  src must be a
    read-only published tree: the links are made once, into the new tree, which is then made read-only; nothing ever writes through them (delta-apply unlinks a path
    before it writes a new copy, retire tools chmod directories only)."""
    for dp, dn, fn in os.walk(src):
        rel = os.path.relpath(dp, src)
        d = os.path.join(dst, rel) if rel != "." else dst
        os.makedirs(d, exist_ok=True)
        for f in fn:
            sp_, dp_ = os.path.join(dp, f), os.path.join(d, f)
            if os.path.islink(sp_):
                os.symlink(os.readlink(sp_), dp_)
            else:
                os.link(sp_, dp_)
        for x in dn:                                              # keep the source's directory modes (made writable by the caller)
            if os.path.islink(os.path.join(dp, x)):               # DIRLINK-1121: a directory symlink is recreated, never turned into a real dir
                os.symlink(os.readlink(os.path.join(dp, x)), os.path.join(d, x))
            else:
                os.makedirs(os.path.join(d, x), exist_ok=True)


def link_outside_base(old_tree, out):
    """FLOW-OPS-0900 (COORD ruling for S81-J6-ASSEMBLY-R4): '' when a --link output sits in the base tree's own parent dir, else the reason.
    A linked lane tree elsewhere shares inodes with the source of record (and blocked the S81 J6 apply)."""
    base_parent = os.path.dirname(os.path.realpath(old_tree).rstrip("/"))
    out_parent = os.path.dirname(os.path.realpath(os.path.abspath(out)).rstrip("/"))
    if out_parent == base_parent:
        return ""
    return f"--link output {out} is outside the base tree's parent dir {base_parent}"


def inodes_shared_with(tree, base, limit=5000):
    """-> [(relpath)] files of TREE that are the same inode as the file at the same path in BASE (stat-only; first LIMIT files)"""
    out, n = [], 0
    for dp, dn, fn in os.walk(tree):
        for f in fn:
            p = os.path.join(dp, f)
            n += 1
            if n > limit:
                return out
            try:
                st = os.lstat(p)
                if not stat.S_ISREG(st.st_mode) or st.st_nlink < 2:
                    continue
                rel = os.path.relpath(p, tree)
                bs = os.lstat(os.path.join(base, rel))
                if (bs.st_ino, bs.st_dev) == (st.st_ino, st.st_dev):
                    out.append(rel)
            except OSError:
                continue
    return out


def delta_apply(pack, old_tree, out, link=False, expect=""):
    """out = a real copy (cp -a, fresh inodes, never links) of old_tree + the pack; new manifest = old manifest with the changed paths;
    nothing is trusted: the caller runs publish (full verify) afterwards."""
    d = json.load(open(os.path.join(pack, "delta.json")))
    m = load_manifest(old_tree)
    if not m or m["manifest_hash"] != d["old_manifest_hash"]:
        raise SystemExit("refuse: pack was made for another tree (old manifest hash differs)")
    if os.path.exists(out):
        raise SystemExit(f"refuse: {out} exists")
    tmp = out + ".building"
    shutil.rmtree(tmp, ignore_errors=True)
    verify_after = bool(link)
    if link:
        why = link_outside_base(old_tree, out)
        if why:                                                  # never hardlink a tree outside the base's dir: a real copy instead
            print(f"delta-apply: {why}: making a REAL copy (cp -a --reflink=auto, no hardlinks) so it shares no inodes with the source of record", flush=True)
            link = False
    if link:
        link_tree(old_tree, tmp)
    else:
        subprocess.run(["cp", "-a", "--reflink=auto" if verify_after else "--reflink=never", old_tree, tmp], check=True)
    for dp, dn, fn in os.walk(tmp):
        os.chmod(dp, os.lstat(dp).st_mode | stat.S_IWUSR)
    files = dict(m["files"])
    for path in d["delete"]:
        try:
            os.unlink(os.path.join(tmp, path))
        except FileNotFoundError:
            pass
        files.pop(path, None)
    for path, e in d["add"].items():
        dest = os.path.join(tmp, path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.lexists(dest):
            os.chmod(os.path.dirname(dest), os.lstat(os.path.dirname(dest)).st_mode | stat.S_IWUSR)
            os.unlink(dest)
        shutil.copyfile(os.path.join(pack, "files", path), dest)
        os.chmod(dest, 0o755 if e["exec"] else 0o644)
        files[path] = e["sha256"]
    ov = dict(m["overlay"])
    for k in d.get("overlay_drop") or []:                       # a stale overlay copy of a file main changed: main's version wins
        ov.pop(k, None)
    ov.update(d.get("overlay_add") or {})                       # data files a data pack adds (data_pack.py): they are overlay, not main
    nm = {"version": 1, "main_sha": d["new_main"], "scope": m["scope"], "overlay": ov, "files": files}
    nm["manifest_hash"] = manifest_hash(nm)
    for fn in (MANIFEST, HASHFILE):
        try:
            os.unlink(os.path.join(tmp, fn))
        except FileNotFoundError:
            pass
    with open(os.path.join(tmp, MANIFEST), "w") as f:
        json.dump(nm, f, indent=0, sort_keys=True)
    with open(os.path.join(tmp, HASHFILE), "w") as f:
        f.write(nm["manifest_hash"] + "\n")
    if link:
        write_link_base(tmp, old_tree)                          # old_tree's own .link-base (chained link) was hardlinked in: replace it
    if expect or link or verify_after:                           # (4) hash equality BEFORE the tree can be published or applied
        errs, _info = verify(tmp, expect=expect, full=True)
        if errs:
            for dp, dn, fn in os.walk(tmp):                      # directories only: a file chmod would reach the shared inode in the base
                os.chmod(dp, os.lstat(dp).st_mode | stat.S_IWUSR)
            shutil.rmtree(tmp, ignore_errors=True)
            report(errs)
            raise SystemExit("delta-apply refused: composed tree does not match the manifest" + (f" / expected {expect[:12]}" if expect else ""))
    os.rename(tmp, out)
    return nm


# ---- retire (FLOW-1113 / r343: one base tree per tools sha + small data packs; superseded _dN versions are deleted at publish) ----

import re as _re

_DN = _re.compile(r"^(?P<base>.+?)_d(?P<n>\d+)$")


def _in_use(path):
    """True when any process cmdline or cwd names `path` (a running kit/bind keeps its tree)"""
    needle = path.rstrip("/").encode()
    for pid in os.listdir("/proc"):
        if not pid.isdigit():
            continue
        try:
            if needle in open(f"/proc/{pid}/cmdline", "rb").read():
                return True
            if os.readlink(f"/proc/{pid}/cwd").startswith(path.rstrip("/")):
                return True
        except OSError:
            continue
    return False


def retire_candidates(new_tree, refs=(), keep=0):
    """-> [(path, why)] superseded siblings of new_tree: same base name with a LOWER _dN (the base tree itself is kept: it is the
    shared base the packs were made from), not named in any refs file, not in use.  keep = how many of the newest older _dN to keep."""
    new_tree = os.path.abspath(new_tree).rstrip("/")
    d, name = os.path.dirname(new_tree), os.path.basename(new_tree)
    m = _DN.match(name)
    if not m:
        return []
    base, n = m.group("base"), int(m.group("n"))
    text = ""
    for r in refs:
        try:
            text += open(r, errors="ignore").read()
        except OSError:
            pass
    older = []
    for e in sorted(os.listdir(d)):
        mm = _DN.match(e)
        if mm and mm.group("base") == base and int(mm.group("n")) < n and os.path.isdir(os.path.join(d, e)):
            older.append((int(mm.group("n")), e))
    older.sort(reverse=True)
    out = []
    for i, (k, e) in enumerate(older):
        path = os.path.join(d, e)
        if i < keep:
            continue
        if _re.search(_re.escape(e) + r"(?![\w])", text):
            out.append((path, "REFERENCED"))
        elif _in_use(path):
            out.append((path, "IN-USE"))
        else:
            out.append((path, "DELETE"))
    return out


def _guard():
    """the ONE shared delete rule (tools/fleet/ot_delete_guard.py, CLEAN-ALL-1115 postmortem): -> module, or None when it cannot be loaded.
    A missing guard fails CLOSED: nothing is deleted."""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fleet"))
        import ot_delete_guard as G
        return G if hasattr(G, "refuse") else None
    except Exception:
        return None


def retire(new_tree, refs=(), keep=0, dry=False, guard=None):
    done = []
    G = guard if guard is not None else _guard()
    for path, why in retire_candidates(new_tree, refs, keep):
        if why != "DELETE":
            print(f"SRC_MANIFEST RETIRE-KEEP {path} ({why})")
            continue
        if G is None:
            print(f"SRC_MANIFEST RETIRE-REFUSED {path} (ot_delete_guard missing: fail closed)")
            continue
        try:
            reason = G.refuse(path)
        except Exception as e:                           # a guard that errors is a guard that refuses
            reason = f"guard error {type(e).__name__}: {e}"
        if reason:
            print(f"SRC_MANIFEST RETIRE-REFUSED {path} (ot_delete_guard: {reason})")
            continue
        if not dry:
            for dp, dn, fn in os.walk(path):
                os.chmod(dp, os.lstat(dp).st_mode | stat.S_IWUSR)
            shutil.rmtree(path)
        print(f"SRC_MANIFEST RETIRED {path}" + (" (dry run)" if dry else ""))
        done.append(path)
    return done


# ---- hosts ----------------------------------------------------------------------------------------------------------

RSYNC_SSH = "ssh -o ConnectTimeout=20 -o BatchMode=yes -o ControlPath=none"   # rsync -e (tests swap in a local stand-in)
SSH = ["timeout", "900", "ssh", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20"]


REPL_FLOOR_GB = 50          # ot-run's scratch floor (never lower)
REPL_MARGIN_GB = 20         # COORD FABLE-FLOW-1100: a copy must leave floor + 20 GB free on the target


def room_after_copy(free_gb, tree_gb, part_gb=0.0, floor_gb=REPL_FLOOR_GB, margin_gb=REPL_MARGIN_GB):
    """-> (ok, free_after_gb).  part_gb = bytes already written into the target's .part (they are not charged twice)."""
    after = free_gb + part_gb - tree_gb
    return after >= floor_gb + margin_gb, after


def tree_gb(path):
    out = subprocess.run(["du", "-sb", path], capture_output=True, text=True).stdout.split()
    return int(out[0]) / 2**30 if out else 0.0


def pick_link_base(tree_base, names):
    """DELTA-PUBLISH-1119 (COORD: a D8f copy to 6 hosts took 65 min): of the sibling tree names on a target, the one most like TREE_BASE (longest common prefix >= 12 chars, newest = last in
    NAMES order on a tie) is the hardlink base: unchanged files cost nothing, only changed files travel.  -> name or ''."""
    best, bl = "", 11
    for n in names:
        if n == tree_base or n.endswith(".part") or n.endswith(".seeding"):
            continue
        k = 0
        while k < min(len(n), len(tree_base)) and n[k] == tree_base[k]:
            k += 1
        if k >= bl and (k > bl or best):
            best, bl = n, k
    return best


def tar_copy(tree, host, part, run=subprocess.run):
    """TAR-PIPE (COORD 11-18): `tar -C tree -cf - . | ssh host 'tar -C part -xpf -'` into the (fresh, empty) .part dir; the caller verifies the result against the manifest hash before the final rename.
    The source's own .link-base is excluded.  pipefail: either side failing fails the copy."""
    cmd = (f"set -o pipefail; tar -C {shlex.quote(tree)} --exclude=./{LINKBASE} -cf - . | "
           f"{RSYNC_SSH} {shlex.quote(host)} {shlex.quote(slot_sh() + 'mkdir -p ' + shlex.quote(part) + ' && tar -C ' + shlex.quote(part) + ' -xpf -')}")
    return run(["bash", "-c", cmd])


def remote_free_gb(host, directory, part, run=None, tries=3, sleep=time.sleep):
    """(free GB of the target's disk, GB already in <part>) over ssh; (None, 0) when the host does not answer.
    RETRY-1119 (QC N4.5f: epyc7 'cannot read its free space' at load 473/96 and the apply DROPPED the host): the df read is retried (timeouts 40 / 80 / 160 s, 5 s apart) and the size of an
    existing .part (du, slow on a 58 GB tree under IO load) is a SEPARATE best-effort call, so a slow du never costs the free-space answer."""
    cmd = (f"d={shlex.quote(directory)}; while [ ! -d \"$d\" ] && [ \"$d\" != / ]; do d=$(dirname \"$d\"); done; "
           f"nice df -BM --output=avail \"$d\" | tail -n1 | tr -dc 0-9; echo")
    run = run or subprocess.run
    free = None
    for k in range(tries):
        try:
            p = run(SSH + [host, cmd], capture_output=True, text=True, timeout=40 * 2 ** k)
            free = int((p.stdout.splitlines() or [""])[0].strip()) / 1024
            break
        except (ValueError, IndexError, subprocess.TimeoutExpired, OSError):
            if k + 1 < tries:
                sleep(5)
    if free is None:
        return None, 0.0
    have = 0.0
    try:
        p = run(SSH + [host, f"nice du -sb {shlex.quote(part)} 2>/dev/null | cut -f1"], capture_output=True, text=True, timeout=120)
        have = int((p.stdout.split() or ["0"])[0]) / 2**30
    except (ValueError, IndexError, subprocess.TimeoutExpired, OSError):
        have = 0.0
    return free, have


def remote_verify(host, path, expect, ro=True):
    script = open(os.path.abspath(__file__)).read()
    cmd = f"python3 -I -c {shlex.quote(script)} verify {shlex.quote(path)}" + (f" --expect {expect}" if expect else "") + \
          (" --ro" if ro else "")
    p = subprocess.run(SSH + [host, cmd], capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr).strip()


# ---- copy slots + same-manifest reuse (FLOW-FLEET-R1 11-22, FABLE-FLOW-2200 A4) ------------------------------------------------
# Six raw tree copies ran at once on 11-21, mostly duplicates of two trees on epyc10, and its docker took 14 s per call behind the disk.
# (1) Every tree copy onto a host holds one of OT_TREE_COPY_SLOTS (default 2) flock slots in /var/tmp/ot-tree-copy on THAT host for its whole
#     run (replicate: the remote rsync / tar is started under the slot; ot-tree-fork takes the same slots locally), so a third copy waits.
# (2) Each host keeps ~/.local/state/ot-tree-copy/trees.jsonl: published / replicated / cached manifest trees ({path, hash}).  Before a copy
#     goes over the network, the target is asked for a verified read-only tree with the same manifest hash; when it has one, the new tree
#     is made on the target from it (rsync --link-dest from that tree: hardlinks + .link-base, 0 bytes over the network, the usual verify).
COPY_LOCK_DIR = os.environ.get("OT_TREE_COPY_LOCK_DIR", "/var/tmp/ot-tree-copy")
TREE_INDEX = os.path.expanduser(os.environ.get("OT_TREE_INDEX", "~/.local/state/ot-tree-copy/trees.jsonl"))


def copy_slots(lock_dir=None):
    """slots of THIS host: $OT_TREE_COPY_SLOTS, else the host override file <lock dir>/SLOTS (COPY-SLOTS-HOST-1123), else 2"""
    try:
        return max(1, int(os.environ["OT_TREE_COPY_SLOTS"]))
    except (KeyError, ValueError):
        pass
    try:
        return max(1, int(open(os.path.join(lock_dir or COPY_LOCK_DIR, "SLOTS")).read().split()[0]))
    except (OSError, ValueError, IndexError):
        return 2


def slot_sh(n=None, lock_dir=None):
    """a POSIX sh prefix that waits for one of n flock slots and holds it on fd 9 for the command that follows it.  Without n and without
    $OT_TREE_COPY_SLOTS the count is read ON THE TARGET from its <lock dir>/SLOTS override file (default 2), so epyc11 can run 4."""
    d = shlex.quote(lock_dir or COPY_LOCK_DIR)
    if not n and os.environ.get("OT_TREE_COPY_SLOTS", "").strip().isdigit():
        n = copy_slots()
    cnt = (f"n={int(n)}; " if n else
           f"n=$(head -c 16 {d}/SLOTS 2>/dev/null | tr -cd 0-9); case \"$n\" in ''|0) n=2;; esac; ")
    return (f"mkdir -p {d} 2>/dev/null; chmod 1777 {d} 2>/dev/null; {cnt}while :; do for i in $(seq 0 $((n - 1))); do exec 9>>{d}/slot-$i.lock; "
            f"flock -n 9 && break 2; done; sleep 15; done; ")


def index_add(path, h="", index=None):
    """append {path, hash} for a manifest tree to this host's tree index (a hint; same_tree re-checks every candidate)"""
    index = index or TREE_INDEX
    path = os.path.realpath(path)
    if not h:
        try:
            h = open(os.path.join(path, HASHFILE)).read().strip()
        except OSError:
            return False
    try:
        os.makedirs(os.path.dirname(index), exist_ok=True)
        with open(index, "a") as f:
            f.write(json.dumps({"path": path, "hash": h, "t": int(time.time())}) + "\n")
        return True
    except OSError:
        return False


def quick_same(path, h):
    """-> '' when PATH is a read-only manifest tree whose manifest is self-consistent, equals hash h and lists only files that exist read-only; else why not.
    Stat only (no content hashes): the full hash verify runs on the copy made from it."""
    m = load_manifest(path)
    if not m:
        return "no manifest"
    if m.get("manifest_hash") != h or manifest_hash(m) != h:
        return "other manifest hash"
    if writable(path):
        return "tree dir writable (not published)"
    for rel in m.get("files") or {}:
        q = os.path.join(path, rel)
        try:
            st = os.lstat(q)
        except OSError:
            return f"missing {rel}"
        if not stat.S_ISLNK(st.st_mode) and st.st_mode & 0o222:
            return f"writable {rel}"
    return ""


def same_tree(h, exclude="", index=None):
    """-> realpath of a verified (quick_same) tree with manifest hash h on this host, newest index entry first; '' when none"""
    index = index or TREE_INDEX
    seen = set()
    try:
        lines = open(index).read().splitlines()
    except OSError:
        return ""
    ex = os.path.realpath(exclude) if exclude else ""
    for ln in reversed(lines[-20000:]):
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        pth = e.get("path") or ""
        if e.get("hash") != h or pth in seen or pth == ex or pth.endswith(".part"):
            continue
        seen.add(pth)
        if os.path.isdir(pth) and not quick_same(pth, h):
            return pth
    return ""


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build")
    b.add_argument("--repo", required=True)
    b.add_argument("--sha", required=True)
    b.add_argument("--overlay")
    b.add_argument("--scope", nargs="+", default=DEFAULT_SCOPE)
    b.add_argument("--out", required=True)
    b.add_argument("--die", default="")
    b.add_argument("--allow", default="", help="tool_skew_allow.json (a TOOLS-scope overlay entry needs a live entry there)")
    b.add_argument("--main-ref", default="origin/main", help="tools sha must be an ancestor of this ref ('' = no check)")
    b.add_argument("--rt-root", default="", help="require rt-root/<sha12>.manifest.json (the published rt tree of the pin)")
    pu = sp.add_parser("publish")
    pu.add_argument("tree")
    pu.add_argument("--pointer", default="")
    pu.add_argument("--retire-refs", nargs="*", default=None, help="after a clean publish, retire superseded _dN siblings (refs = files naming live trees)")
    v = sp.add_parser("verify")
    v.add_argument("tree")
    v.add_argument("--expect", default="")
    v.add_argument("--ro", action="store_true")
    v.add_argument("--full", action="store_true")
    v.add_argument("--no-writers", action="store_true", help="on drift, skip the scan that names the writers (other hardlink names, symlinks into the tree, live processes)")
    se = sp.add_parser("seal", help="FLOW-FLEET-R1: manifest of a private (forked, edited) tree now = parent main sha + changed files as overlay; never writes the tree")
    se.add_argument("tree")
    se.add_argument("--out", default="", help="write the full manifest here (.json or .json.gz)")
    se.add_argument("--jobs", type=int, default=8)
    cr = sp.add_parser("cached-receipt", help="reuse an exact completed verification plus current immutable metadata, no payload rehash")
    cr.add_argument("tree")
    cr.add_argument("--expect", default="")
    hr = sp.add_parser("receipt", help="completeness receipt of this host: hash file + completed verification on this host still match the tree (stat only)")
    hr.add_argument("tree")
    hr.add_argument("--expect", default="")
    dm = sp.add_parser("delta-make", help="pack of the paths that differ between the tree's main sha and --sha (small)")
    dm.add_argument("tree")
    dm.add_argument("--repo", required=True)
    dm.add_argument("--sha", required=True)
    dm.add_argument("--out", required=True)
    dm.add_argument("--drop-overlay", nargs="*", default=[], help="overlay paths whose copy is an OLDER main version: main wins")
    dm.add_argument("--paths", nargs="*", default=None, help="restrict the pack to these paths inside the tree scope (e.g. tools physical/common_flow)")
    da = sp.add_parser("delta-apply", help="OUT = cp -a of TREE + the pack (run on each host, then publish)")
    da.add_argument("pack")
    da.add_argument("--old", required=True)
    da.add_argument("--out", required=True)
    da.add_argument("--link", action="store_true", help="STAGE A: hardlink unchanged files from --old (a D-step costs the delta); the new tree is verified before it is kept")
    da.add_argument("--expect", default="", help="manifest hash the composed tree must have (checked before the rename)")
    rt = sp.add_parser("retire", help="delete superseded <base>_dN siblings of TREE (older N), unless referenced or in use")
    rt.add_argument("tree")
    rt.add_argument("--refs", nargs="*", default=[], help="files that may name a tree (kit_wave.json, handoff markers): a named tree is kept")
    rt.add_argument("--keep", type=int, default=0)
    rt.add_argument("--dry", action="store_true")
    lk = sp.add_parser("links", help="stat-only: fail when any file of TREE has another hardlink (a published tree must be unshared)")
    lk.add_argument("tree")
    lk.add_argument("--find-in", nargs="*", default=[], help="dirs to search for the other names (slow)")
    h = sp.add_parser("hosts")
    h.add_argument("tree")
    h.add_argument("--hosts", required=True)
    h.add_argument("--expect", default="")
    h.add_argument("--links-only", action="store_true", help="per host: stat-only shared-inode check instead of the full hash verify")
    h.add_argument("--cached-receipts", action="store_true", help="per host: exact completed verification receipt, fail on cache miss")
    st_ = sp.add_parser("same-tree", help="print a verified read-only tree with this manifest hash on this host (tree index), exit 1 when none")
    st_.add_argument("hash")
    st_.add_argument("--exclude", default="")
    ia_ = sp.add_parser("index-add", help="record a manifest tree in this host's tree index")
    ia_.add_argument("tree")
    r = sp.add_parser("replicate")
    r.add_argument("tree")
    r.add_argument("--hosts", required=True)
    r.add_argument("--link-from", default="", help="basename of an earlier published tree of the same die: on each target that holds it, unchanged files are hardlinked from it (--link-dest), "
                                                   "so the copy costs the delta; the target's .link-base names it (verify accepts exactly those shared inodes)")
    r.add_argument("--tar", action="store_true", help="stream the tree as tar over ssh instead of rsync (11-18: rsync of ~100k small files ran 3 MB/s on a busy disk, a tar stream 14 MB/s); "
                                                      "same .part dir, same verify-before-rename; ignores --link-from")
    d = sp.add_parser("derive")
    d.add_argument("live")
    d.add_argument("--repo", required=True)
    d.add_argument("--sha", required=True)
    d.add_argument("--scope", nargs="+", default=DEFAULT_SCOPE)
    a = ap.parse_args(argv)
    if a.cmd == "build":
        m = build(a.repo, a.sha, a.overlay, a.scope, a.out, a.die, a.allow, a.main_ref, a.rt_root)
        print(f"SRC_MANIFEST BUILT {a.out} main {m['main_sha'][:12]} overlay {len(m['overlay'])} files {len(m['files'])} hash {m['manifest_hash']}")
    elif a.cmd == "publish":
        info = publish(a.tree, a.pointer)
        if a.retire_refs is not None:
            retire(a.tree, a.retire_refs)
        print(f"SRC_MANIFEST PUBLISHED {a.tree} read-only hash {info['manifest_hash']}" + (f" pointer {a.pointer}" if a.pointer else ""))
    elif a.cmd == "verify":
        errs, info = verify(a.tree, a.expect, a.ro, a.full)
        if errs:
            report(errs)
            if not a.no_writers:
                for w in writer_report(a.tree, errs):
                    print(w)
            return 1
        print(f"SRC_MANIFEST OK {info['manifest_hash']} main {str(info.get('main_sha'))[:12]} files {info.get('files')}")
    elif a.cmd == "seal":
        rec, why = seal(a.tree, a.out, a.jobs)
        if why:
            print(why)
            return 1
        print(f"SRC_MANIFEST SEALED {rec['manifest_hash']} main {rec['main_sha']} overlay {rec['overlay_n']} files {rec['files']} parent {rec['parent_manifest_hash'][:12]}"
              + (" (unchanged)" if rec["unchanged"] else f" (+{rec['changed_vs_parent']} changed {rec['added_vs_parent']} added {rec['deleted_n']} deleted vs parent)"))
        print("SRC_MANIFEST_SEAL " + json.dumps(rec, sort_keys=True))
    elif a.cmd == "receipt":
        errs, info = host_receipt(a.tree, a.expect)
        if errs:
            report(errs)
            return 1
        print(json.dumps(info, sort_keys=True))
    elif a.cmd == "cached-receipt":
        errs, info = cached_receipt(a.tree, a.expect)
        if errs:
            report(errs)
            return 1
        print(json.dumps(info, sort_keys=True))
    elif a.cmd == "delta-make":
        n, dl = delta_make(a.repo, os.path.abspath(a.tree), a.sha, a.out, a.drop_overlay, a.paths)
        print(f"SRC_MANIFEST DELTA {a.out}: {n} changed/added, {dl} deleted")
    elif a.cmd == "delta-apply":
        nm = delta_apply(a.pack, os.path.abspath(a.old), a.out, a.link, a.expect)
        print(f"SRC_MANIFEST DELTA-APPLIED {a.out} main {nm['main_sha'][:12]} hash {nm['manifest_hash']} (run publish next)")
    elif a.cmd == "retire":
        retire(os.path.abspath(a.tree), a.refs, a.keep, a.dry)
    elif a.cmd == "links":
        errs, n = links_report(os.path.abspath(a.tree), a.find_in)
        if errs:
            report(errs)
            return 1
        print(f"SRC_MANIFEST LINKS OK {a.tree}: no file shared with another path")
    elif a.cmd == "hosts":
        bad = 0
        for host in a.hosts.split(","):
            if a.cached_receipts:
                script = open(os.path.abspath(__file__)).read()
                cmd = f"python3 -I -c {shlex.quote(script)} cached-receipt {shlex.quote(os.path.abspath(a.tree))}"
                if a.expect:
                    cmd += " --expect " + shlex.quote(a.expect)
                p = subprocess.run(SSH + [host, cmd], capture_output=True, text=True)
                txt = (p.stdout + p.stderr).strip()
                print(f"{host}: " + (txt.splitlines()[-1] if p.returncode == 0 and txt else txt[:2000]))
                bad |= bool(p.returncode)
                continue
            if a.links_only:
                script = open(os.path.abspath(__file__)).read()
                p = subprocess.run(SSH + [host, f"python3 -I -c {shlex.quote(script)} links {shlex.quote(os.path.abspath(a.tree))}"],
                                   capture_output=True, text=True)
                txt = (p.stdout + p.stderr).strip()
                print(f"{host}: " + (txt.splitlines()[-1] if p.returncode == 0 and txt else txt[:1500]))
                bad |= bool(p.returncode)
                continue
            rc, txt = remote_verify(host, os.path.abspath(a.tree), a.expect)
            print(f"{host}: " + (txt.splitlines()[-1] if rc == 0 and txt else txt[:2000]))
            bad |= bool(rc)
        return 1 if bad else 0
    elif a.cmd == "replicate":
        tree = os.path.abspath(a.tree).rstrip("/")
        m = load_manifest(tree)
        if not m:
            raise SystemExit("not a manifest tree")
        bad = 0
        size = tree_gb(tree)
        script = open(os.path.abspath(__file__)).read()
        for host in a.hosts.split(","):
            part = f"{tree}.part"
            # same manifest already on the target (another path): make the tree there from it, nothing crosses the network
            sp_ = subprocess.run(SSH + [host, f"python3 -I -c {shlex.quote(script)} same-tree {m['manifest_hash']} --exclude {shlex.quote(tree)}"],
                                 capture_output=True, text=True)
            local_from = (sp_.stdout.strip().splitlines() or [""])[-1] if sp_.returncode == 0 else ""
            if local_from.startswith("/"):
                prep = subprocess.run(SSH + [host, f"test ! -e {shlex.quote(tree)} && {{ [ ! -d {shlex.quote(part)} ] || find {shlex.quote(part)} -type d -exec chmod u+w {{}} + ; }} && rm -rf {shlex.quote(part)} && mkdir -p {shlex.quote(os.path.dirname(tree))}"])
                if prep.returncode:
                    print(f"{host}: refuse (target exists or not writable)"); bad = 1; continue
                lf = shlex.quote(local_from)
                rs = subprocess.run(SSH + [host, slot_sh() + f"rsync -a --exclude=/{LINKBASE} --link-dest={lf}/ {lf}/ {shlex.quote(part)}/ && cd {shlex.quote(part)} && chmod u+w . && "
                                                 f"echo {lf} > {LINKBASE}.tmp && chmod a-w {LINKBASE}.tmp && mv -f {LINKBASE}.tmp {LINKBASE} && chmod a-w ."])
                rc, txt = remote_verify(host, part, m["manifest_hash"], ro=True) if rs.returncode == 0 else (1, "local reuse copy failed")
                if rc == 0:
                    rc = subprocess.run(SSH + [host, f"mv -T {shlex.quote(part)} {shlex.quote(tree)}"]).returncode
                if rc == 0:
                    subprocess.run(SSH + [host, f"python3 -I -c {shlex.quote(script)} index-add {shlex.quote(tree)}"], capture_output=True)
                print(f"{host}: " + (f"OK (reused same-manifest tree {local_from} on the target: hardlinks, 0 bytes over the network)" if rc == 0 else txt[:1500]))
                bad |= bool(rc)
                continue
            free, have = remote_free_gb(host, os.path.dirname(tree), part)
            if free is None:
                print(f"{host}: refuse (cannot read the target's free space)"); bad = 1; continue
            lk = bool(a.link_from) and subprocess.run(SSH + [host, f"test -d {shlex.quote(os.path.join(os.path.dirname(tree), a.link_from))}"]).returncode == 0
            ok, after = room_after_copy(free, min(size, 8.0) if lk else size, have, max(REPL_FLOOR_GB, int(os.environ.get("OT_REPL_FLOOR_GB", REPL_FLOOR_GB))))   # a linked copy is budgeted at <= 8 GB
            if not ok:
                print(f"{host}: refuse (free {free:.0f} GB + part {have:.0f} - tree {size:.0f} = {after:.0f} GB after the copy < floor {REPL_FLOOR_GB} + {REPL_MARGIN_GB} GB)")
                bad = 1
                continue
            # a stale .part of an earlier copy is read-only: directories get u+w first (never the files), then it goes
            if subprocess.run(SSH + [host, f"test ! -e {shlex.quote(tree)} && {{ [ ! -d {shlex.quote(part)} ] || find {shlex.quote(part)} -type d -exec chmod u+w {{}} + ; }} && rm -rf {shlex.quote(part)} && mkdir -p {shlex.quote(os.path.dirname(tree))}"]).returncode:
                print(f"{host}: refuse (target exists or not writable)")
                bad = 1
                continue
            linkdir = ""
            if not a.link_from and not getattr(a, "tar", False):
                # no base named: take the most similar sibling tree the target already holds (verified trees carry MANIFEST); the copy then costs the delta, verify is unchanged
                ls = subprocess.run(SSH + [host, f"cd {shlex.quote(os.path.dirname(tree))} && ls -1tr"], capture_output=True, text=True)
                names = [n for n in ls.stdout.split() if n]
                auto = pick_link_base(os.path.basename(tree), names)
                if auto:
                    a.link_from = auto
                    print(f"{host}: delta against {auto} (hardlinks for unchanged files)")
            if a.link_from:
                cand = os.path.join(os.path.dirname(tree), a.link_from)
                if subprocess.run(SSH + [host, f"test -f {shlex.quote(cand)}/{MANIFEST} && test -d {shlex.quote(cand)}"]).returncode == 0:
                    linkdir = cand
            # the source's own .link-base (it may itself be a link replica, D4 -> M5 -> M5T) names a base on the SOURCE host and is read-only:
            # never copy it; the target gets a fresh one naming its own base, written by copy+mv (11-17: the copied file made the write fail)
            if getattr(a, "tar", False):
                linkdir = ""       # a tar stream copies every file; no hardlinks from an older tree
                rs = tar_copy(tree, host, part)
            else:
                rs = subprocess.run(["rsync", "-a", "--exclude=/" + LINKBASE, *([f"--link-dest={linkdir}/"] if linkdir else []), "-e",
                                     RSYNC_SSH, "--rsync-path=" + slot_sh() + "rsync", tree + "/", f"{host}:{part}/"])
            if rs.returncode == 0 and linkdir:
                lw = subprocess.run(SSH + [host, f"cd {shlex.quote(part)} && chmod u+w . && readlink -f {shlex.quote(linkdir)} > {LINKBASE}.tmp && "
                                                 f"chmod a-w {LINKBASE}.tmp && mv -f {LINKBASE}.tmp {LINKBASE} && chmod a-w ."])
                print(f"{host}: linked from {os.path.basename(linkdir)}" + ("" if lw.returncode == 0 else " (.link-base write FAILED)"))
            rc, txt = remote_verify(host, part, m["manifest_hash"], ro=True) if rs.returncode == 0 else (1, "rsync failed")
            if rc == 0:
                rc = subprocess.run(SSH + [host, f"mv -T {shlex.quote(part)} {shlex.quote(tree)}"]).returncode
            if rc == 0:
                subprocess.run(SSH + [host, f"python3 -I -c {shlex.quote(script)} index-add {shlex.quote(tree)}"], capture_output=True)
            print(f"{host}: " + ("OK" if rc == 0 else txt[:1500]))
            bad |= bool(rc)
        return 1 if bad else 0
    elif a.cmd == "derive":
        print(json.dumps(derive(a.live, a.repo, a.sha, a.scope), indent=1, sort_keys=True))
    elif a.cmd == "same-tree":
        t = same_tree(a.hash, a.exclude)
        if not t:
            return 1
        print(t)
    elif a.cmd == "index-add":
        return 0 if index_add(a.tree) else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
