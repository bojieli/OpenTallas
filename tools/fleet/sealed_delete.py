#!/usr/bin/env python3
"""SEALED-DELETE 12-22 (COORD, FLEET-FIX: epyc8 has 50 GB of disk and 890 GB in KV-AREA/hgiland/c5land sealed fork trees whose bytes are archived).
The supported way to delete a SEALED fork tree (one whose root holds .fork.json / sealed.json / SHA256SUMS) whose content is proven archived:

    ot-delete --sealed-receipt RECEIPT.json [--execute] TREE          (dry run unless --execute; one tree per call)

The tool PROVES the receipt itself; nothing in it is taken on trust:
  1. receipt  schema sealed-tree-archive-receipt-v1: tree (== TREE, canonical), archive {host, path, sha256, bytes}, tree_manifest_sha256, unique (rel -> sha256)
     or unique_list {path, sha256} (TSV "sha256<TAB>rel"), references [{"tree": P} | {"store": S}] (a parent tree / ot-store whose bytes are still there).
  2. archive  exists on ANOTHER host (never this one), has the receipt's byte size and sha256 (sha256sum run there) and its member list names every unique file.
  3. tree     walked without following links; the sha256 manifest of the WHOLE tree equals tree_manifest_sha256 (a file added, changed or removed since the receipt
     refuses); every regular file is either in `unique` with the same sha256 or byte-identical (size + sha256) to the same path in a named parent tree / the
     object of that sha256 in a named ot-store; anything else (a symlink out, fifo, device, another filesystem under the tree) refuses.
  4. refusals  that stay: a running process / container / lease / .keep / KEEP-TREE / kit consumer (the normal guard, minus ONLY the tree's own sealed marker),
     a marker on any ancestor, a live kit file naming the tree (config.mk, .link-base, .fork.json, kit_wave.json), anything in the tree written in the last 48 h.
  5. delete   only the tree itself: links are unlinked by name (a hard link shares its inode with a file outside; that file is untouched), symlinks are never
     followed, the stat signature taken at verification is compared again right before the first unlink.  A delete record (plan + counts + receipt sha) is written
     before the first unlink, then the usual per-file manifest (delete_manifest.py) and the liveness row.
Exit 0 = dry run done / deleted, 1 = refused (SKIP reason on stdout), 2 = usage."""
import concurrent.futures as cf
import hashlib
import importlib.util
import json
import os
import shlex
import shutil
import socket
import stat
import subprocess
import sys
import time

SCHEMA = "sealed-tree-archive-receipt-v1"
MIN_AGE_S = float(os.environ.get("OT_SEALED_MIN_AGE_H", "48")) * 3600
KIT_FILES = ("config.mk", ".link-base", ".fork.json", "kit_wave.json")
KIT_DEPTH = 4
HERE = os.path.dirname(os.path.realpath(__file__))


def sha_file(p, bs=1 << 22):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(bs)
            if not b:
                return h.hexdigest()
            h.update(b)


def me():
    return socket.gethostname().split(".")[0]


def walk(tree, jobs=8):
    """-> (entries, problems): entries[rel] = (kind, size, sha_or_target, nlink, mtime_ns); never follows a link, never crosses a filesystem"""
    ents, bad, files = {}, [], []
    dev = os.lstat(tree).st_dev
    stack = [""]
    while stack:
        rel = stack.pop()
        d = os.path.join(tree, rel) if rel else tree
        try:
            with os.scandir(d) as it:
                items = list(it)
        except OSError as e:
            bad.append(f"{rel or '.'}: cannot list ({e})"); continue
        for e in items:
            r = os.path.join(rel, e.name) if rel else e.name
            try:
                st = e.stat(follow_symlinks=False)
            except OSError as ex:
                bad.append(f"{r}: cannot stat ({ex})"); continue
            m = st.st_mode
            if stat.S_ISLNK(m):
                ents[r] = ("l", 0, os.readlink(os.path.join(tree, r)), st.st_nlink, st.st_mtime_ns)
            elif stat.S_ISDIR(m):
                if st.st_dev != dev:
                    bad.append(f"{r}: another filesystem is mounted here"); continue
                ents[r] = ("d", 0, "", st.st_nlink, st.st_mtime_ns)
                stack.append(r)
            elif stat.S_ISREG(m):
                ents[r] = ("f", st.st_size, None, st.st_nlink, st.st_mtime_ns)
                files.append(r)
            else:
                bad.append(f"{r}: not a regular file, directory or symlink (fifo/socket/device)")
    def h(r):
        try:
            return r, sha_file(os.path.join(tree, r))
        except OSError as ex:
            return r, "!" + str(ex)
    with cf.ThreadPoolExecutor(jobs) as ex:
        for r, s in ex.map(h, files):
            k = ents[r]
            if s.startswith("!"):
                bad.append(f"{r}: unreadable ({s[1:]})")
            ents[r] = (k[0], k[1], s.lstrip("!"), k[3], k[4])
    return ents, bad


def manifest_sha(ents):
    h = hashlib.sha256()
    for r in sorted(ents):
        k, size, v, _n, _m = ents[r]
        h.update(f"{k}\t{r}\t{size}\t{v}\n".encode())
    return h.hexdigest()


def signature(ents):
    """what the tree looks like to lstat (kind, size, mtime, nlink per path): compared again right before the delete"""
    return {r: (v[0], v[1], v[4], v[3]) for r, v in ents.items()}


def _chain(p):
    """(st_dev, st_ino) of p and every directory above it (bind mounts and hard-linked dirs show up as the same pair)"""
    out, d = set(), os.path.realpath(p)
    while True:
        try:
            st = os.stat(d)
            out.add((st.st_dev, st.st_ino))
        except OSError:
            pass
        n = os.path.dirname(d)
        if n == d:
            return out
        d = n


def reference_problems(tree, refs):
    """a reference that is the tree, contains it or lies inside it proves nothing: its bytes go with the tree"""
    bad = []
    tr = os.path.realpath(tree)
    tchain = _chain(tr)
    for ref in refs:
        q = ref.get("tree") or ref.get("store")
        if not q:
            bad.append(f"reference {ref!r} names neither tree nor store"); continue
        rp = os.path.realpath(q)
        if not os.path.isdir(rp):
            bad.append(f"reference {q} does not exist"); continue
        rchain = _chain(rp)
        rs = os.stat(rp)
        ts = os.stat(tr)
        if rp == tr or rp.startswith(tr + "/") or tr.startswith(rp.rstrip("/") + "/") or (rs.st_dev, rs.st_ino) in tchain or (ts.st_dev, ts.st_ino) in rchain:
            bad.append(f"reference {q} is the tree, contains it or lies inside it (its bytes would go with the tree)")
    return bad


def load_receipt(path):
    with open(path) as f:
        rc = json.load(f)
    if rc.get("schema") != SCHEMA:
        raise ValueError(f"receipt schema {rc.get('schema')!r}, need {SCHEMA}")
    for k in ("tree", "tree_manifest_sha256"):
        if not rc.get(k):
            raise ValueError(f"receipt has no {k}")
    arcs = list(rc.get("archives") or ([rc["archive"]] if rc.get("archive") else []))
    if not arcs:
        raise ValueError("receipt has no archive")
    for a in arcs:
        for k in ("host", "path", "sha256", "bytes"):
            if a.get(k) in (None, ""):
                raise ValueError(f"receipt archive has no {k}")
    rc["_archives"] = arcs
    uniq = dict(rc.get("unique") or {})
    ul = rc.get("unique_list")
    if ul:
        p = ul["path"] if os.path.isabs(ul["path"]) else os.path.join(os.path.dirname(os.path.abspath(path)), ul["path"])
        if sha_file(p) != ul.get("sha256"):
            raise ValueError(f"unique_list {p} does not match its sha256 in the receipt")
        with open(p) as f:
            for ln in f:
                if ln.strip():
                    s, r = ln.rstrip("\n").split("\t", 1)
                    uniq[r] = s
    rc["_unique"] = uniq
    return rc


def run_on(host, argv, runner=None):
    """-> (rc, stdout) of argv on host (locally when host is this one); runner(host, argv) replaces it in tests"""
    if runner:
        return runner(host, argv)
    cmd = argv if host == me() else shlex.split(os.environ.get("OT_SEALED_SSH", "ssh -n -o BatchMode=yes")) + [host, " ".join(shlex.quote(a) for a in argv)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout


STREAM_PY = r"""
import hashlib, sys, tarfile
src = sys.argv[1]
f = sys.stdin.buffer if src == "-" else open(src, "rb")
tf = tarfile.open(fileobj=f, mode="r|")
for m in tf:
    if m.isreg():
        h = hashlib.sha256(); x = tf.extractfile(m)
        while True:
            b = x.read(1 << 22)
            if not b:
                break
            h.update(b)
        print("f\t%s\t%d\t%s" % (h.hexdigest(), m.size, m.name))
    elif m.issym():
        print("l\t%s\t0\t%s" % (hashlib.sha256(m.linkname.encode()).hexdigest(), m.name))
"""


def archive_members(a, runner=None):
    """-> ({name: (kind, sha256, size)}, error): the archive's own bytes hashed ONCE on the archive host, member by member (every file, however small)"""
    q = shlex.quote(a["path"])
    py = "python3 -I -c " + shlex.quote(STREAM_PY)
    cmd = f"zstd -dc {q} | {py} -" if a["path"].endswith(".zst") else f"{py} {q}"
    code, so = run_on(a["host"], ["sh", "-c", cmd], runner)
    if code:
        return None, f"archive {a['host']}:{a['path']} member hashing failed (rc {code})"
    mem = {}
    for ln in so.split("\n"):
        if not ln:
            continue
        k, sha, size, name = ln.split("\t", 3)
        name = name[2:] if name.startswith("./") else name
        if name in mem and mem[name] != (k, sha, int(size)):
            return None, f"archive member {name} appears twice with different content"
        mem[name] = (k, sha, int(size))
    return mem, None


def archive_file_problem(a, runner=None):
    if a["host"] == me():
        return f"the archive is on THIS host ({a['host']}); it must be on another one"
    code, so = run_on(a["host"], ["stat", "-c", "%s", a["path"]], runner)
    if code or so.strip() != str(a["bytes"]):
        return f"archive {a['host']}:{a['path']} missing or {so.strip() or '?'} bytes, receipt says {a['bytes']}"
    code, so = run_on(a["host"], ["sha256sum", a["path"]], runner)
    if code or so.split()[:1] != [a["sha256"]]:
        return f"archive {a['host']}:{a['path']} sha256 {so.split()[:1]} != receipt {a['sha256']}"
    return None


def archive_problems(rc, ents, runner=None):
    """every archive of the receipt: the file (host, size, sha256); then EVERY unique file of the tree must be a member of at least one of them with the same
    kind, size and sha256 of the content"""
    members = []
    for a in rc["_archives"]:
        bad = archive_file_problem(a, runner)
        if bad:
            return [bad]
        mem, err = archive_members(a, runner)
        if err:
            return [err]
        members.append(mem)
    bad = []
    for r in sorted(rc["_unique"]):
        if r not in ents:
            continue
        k, size, v, _n, _m = ents[r]
        want = (("l", hashlib.sha256(v.encode()).hexdigest(), 0) if k == "l" else ("f", v, size))
        got = [m[r] for m in members if r in m]
        if not got:
            bad.append(f"{r}: not a member of any archive")
        elif want not in got:
            bad.append(f"{r}: archive member differs from the tree file (archive {got[0][1][:12]} {got[0][2]} B, tree {want[1][:12]} {want[2]} B)")
    return [f"archive does not hold {len(bad)} unique file(s) byte-for-byte, e.g. " + "; ".join(bad[:5])] if bad else []


def classify(tree, ents, rc):
    """-> (problems, counts): every regular file must be unique-in-receipt (same sha) or byte-identical in a named parent tree / store object"""
    uniq, refs = rc["_unique"], rc.get("references") or []
    bad, n_u, n_r, n_o, b_r = [], 0, 0, 0, 0
    for r in sorted(ents):
        k, size, v, nl, _m = ents[r]
        if k == "d":
            continue
        if k == "l":
            if uniq.get(r) == hashlib.sha256(v.encode()).hexdigest():
                n_u += 1
            else:
                bad.append(f"{r}: symlink -> {v} is not in the receipt")
            continue
        if uniq.get(r) == v:
            n_u += 1; continue
        hit = None
        for ref in refs:
            if "tree" in ref:
                q = os.path.join(ref["tree"], r)
                try:
                    st = os.lstat(q)
                    if stat.S_ISREG(st.st_mode) and st.st_size == size and sha_file(q) == v:
                        hit = q
                except OSError:
                    pass
            elif "store" in ref:
                q = os.path.join(ref["store"], "objects", v[:2], v)
                try:
                    if os.path.isfile(q) and os.path.getsize(q) == size and sha_file(q) == v:
                        hit = q
                except OSError:
                    pass
            if hit:
                break
        if hit:
            n_r += 1; b_r += size
        else:
            n_o += 1
            if len(bad) < 20:
                bad.append(f"{r}: " + ("in the receipt with another sha256" if r in uniq else "not in the receipt and not identical in any named parent"))
    if n_o > 20:
        bad.append(f"... {n_o} files in all are neither archived nor identical in a parent")
    return bad, dict(unique=n_u, in_parent=n_r, bytes_in_parent=b_r, unproven=n_o)


def kit_reference_refusal(tree, depth=KIT_DEPTH):
    """a live kit file near the tree that names it (config.mk, .link-base, .fork.json, kit_wave.json): under the lane dir, outside the tree"""
    parts = tree.split("/")
    lane = "/".join(parts[:5]) if len(parts) > 5 else os.path.dirname(tree)
    base = tree.rstrip("/")
    stack = [(lane, 0)]
    while stack:
        d, n = stack.pop()
        try:
            it = list(os.scandir(d))
        except OSError:
            continue
        for e in it:
            p = os.path.join(d, e.name)
            if p == base or p.startswith(base + "/"):
                continue
            try:
                if e.is_dir(follow_symlinks=False):
                    if n < depth:
                        stack.append((p, n + 1))
                elif e.name in KIT_FILES and e.stat(follow_symlinks=False).st_size < (1 << 20):
                    if base in open(p, errors="replace").read():
                        return f"{p} names the tree"
            except OSError:
                pass
    return None


def refusals(tree, ents, g, protected=None, now=None, min_age_s=None, parts=None, inner=(), released=False):
    """the stays-in-force checks; first reason or None.  released: ot-delete has already asked for every .keep at, above and in the tree (keep_markers.check) and logged a
    --release that names exactly this tree; the .keep itself stays for its neighbours"""
    now = time.time() if now is None else now
    age = MIN_AGE_S if min_age_s is None else min_age_s
    kw = dict(sealed_ok=True, **({} if parts is None else {"parts": parts}), **({"inner": inner} if inner else {}))
    why = g.refuse(tree, protected, **kw) if protected is not None else g.refuse(tree, **kw)
    if why:
        return why
    if hasattr(g, "keep_refusal") and not released:
        why = g.keep_refusal(tree)
        if why:
            return why
    if hasattr(g, "lease_refusal"):
        why = g.lease_refusal(tree)
        if why:
            return why
    for r, v in ents.items():
        if now - v[4] / 1e9 < age:
            return f"{r} was written {int((now - v[4] / 1e9) / 3600)} h ago (< {int(age / 3600)} h)"
    if now - os.lstat(tree).st_mtime < age:
        return "the tree directory itself was written in the last %d h" % (age / 3600)
    return kit_reference_refusal(tree)


def verify(tree, receipt, g, protected=None, runner=None, now=None, min_age_s=None, allow_all_reference=False):
    """-> (problems, info, ents).  Cheap refusals first (nothing is hashed for a tree a process uses)."""
    tree = os.path.abspath(tree)
    if os.path.islink(tree) or os.path.realpath(tree) != tree or not os.path.isdir(tree):
        return ["not a real directory (symlink or non-canonical path)"], {}, {}
    if receipt["tree"].rstrip("/") != tree:
        return [f"receipt is for {receipt['tree']}, not {tree}"], {}, {}
    rp_ = reference_problems(tree, receipt.get("references") or [])
    if rp_:
        return rp_, {}, {}
    ents, bad = walk(tree)
    why = refusals(tree, ents, g, protected, now, min_age_s)
    if why:
        return [why], {}, ents
    if bad:
        return bad[:20], {}, ents
    msha = manifest_sha(ents)
    if msha != receipt["tree_manifest_sha256"]:
        return [f"tree manifest sha256 {msha[:16]} != receipt {receipt['tree_manifest_sha256'][:16]} (the tree changed since the receipt)"], {}, ents
    probs, counts = classify(tree, ents, receipt)
    if probs:
        return probs, counts, ents
    if counts["unique"] == 0 and not allow_all_reference:
        return ["every file is only a reference to a parent: nothing in this receipt is archived (add --allow-all-reference if the parents are the copy)"], counts, ents
    probs = archive_problems(receipt, ents, runner)
    if probs:
        return probs, counts, ents
    counts.update(files=sum(1 for v in ents.values() if v[0] != "d"), dirs=sum(1 for v in ents.values() if v[0] == "d"),
                  bytes=sum(v[1] for v in ents.values()), hardlinked=sum(1 for v in ents.values() if v[0] == "f" and v[3] > 1), manifest_sha256=msha)
    return [], counts, ents


def record_dir():
    d = os.environ.get("OT_SEALED_DELETE_DIR") or os.path.join(os.environ.get("OT_DELETE_MANIFEST_DIR") or os.path.expanduser("~/.local/state/ot-delete-manifest"), "sealed")
    os.makedirs(d, exist_ok=True)
    return d


def write_record(tree, receipt_path, receipt, info, dry):
    p = os.path.join(record_dir(), time.strftime("%Y%m%d-%H%M%S-") + ("dry-" if dry else "delete-") + tree.strip("/").replace("/", "_")[-120:] + ".json")
    rec = dict(tree=tree, receipt=os.path.abspath(receipt_path), receipt_sha256=sha_file(receipt_path), archives=receipt["_archives"], host=me(),
               time=time.strftime("%F %T %Z"), dry_run=dry, **info)
    with open(p, "w") as f:
        json.dump(rec, f, indent=1)
    return p


def make_writable(t):
    subprocess.run(["find", t, "-type", "d", "-exec", "chmod", "u+w", "{}", "+"], check=False)


def sealed_delete(tree, receipt_path, execute, g, protected=None, runner=None, now=None, min_age_s=None, rmtree=None, out=print, allow_all_reference=False):
    """-> exit code; prints SKIP/WOULD-DELETE/DELETED lines"""
    tree = os.path.abspath(tree)
    try:
        rc = load_receipt(receipt_path)
    except (OSError, ValueError, KeyError) as e:
        out(f"SKIP {tree}: receipt unusable: {e}"); return 1
    probs, info, ents = verify(tree, rc, g, protected, runner, now, min_age_s, allow_all_reference)
    if probs:
        out(f"SKIP {tree}: sealed delete refused: " + "; ".join(probs)); return 1
    rec = write_record(tree, receipt_path, rc, info, dry=not execute)
    out(f"VERIFIED {tree}: {info['files']} files {info['bytes'] / 2**30:.1f} GB ({info['unique']} archived in {len(rc['_archives'])} archive(s) on {','.join(sorted({a['host'] for a in rc['_archives']}))}, {info['in_parent']} identical in a parent, "
        f"{info['hardlinked']} hard-linked); record {rec}")
    if not execute:
        out(f"WOULD-DELETE {tree} (dry run: add --execute to delete)"); return 0
    return carry_out(tree, ents, signature(ents), g, os.path.abspath(receipt_path), rmtree, out)


def carry_out(tree, ents, sig, g, proof, rmtree=None, out=print, again=None, stay=()):
    """the deletion of a tree that was verified: rename, look again, write the manifest, look again, delete.  proof = the file that proves it (for the log);
    again(path) -> reason or None is asked on the renamed tree, on top of the signature.  stay = folders in the tree nobody can list: they and the folders
    above them are left standing under the old name, with the mode they have"""
    before = os.statvfs(os.path.dirname(tree))
    # CLOSE THE WINDOW (PR-REVIEW #729): rename the tree inside its folder first (atomic; a writer using the old path fails from here on), THEN look again
    # (signature, open handles under both names, the manifest's file set) and only then delete.  Any difference: rename back, nothing deleted.
    moved = f"{tree}.deleting-{os.getpid()}-{int(time.time())}"
    try:
        os.rename(tree, moved)
    except OSError as e:
        out(f"SKIP {tree}: cannot rename it for the delete: {e}"); return 1

    def back(why):
        try:
            os.rename(moved, tree)
            out(f"SKIP {tree}: {why}; renamed back, nothing deleted")
        except OSError as e:
            out(f"FAILED {tree}: {why}; and the rename back FAILED ({e}): the tree is at {moved}, nothing deleted")
        return 1

    cur, bad = walk_stat(moved, stay)
    if cur != sig or bad:
        return back("the tree changed while it was being verified")
    why = again(moved) if again else None
    if why:
        return back(why)
    for name in (moved, tree):
        why = g.live_usage_refusal(name, fresh=True)
        if why:
            return back(why)
    try:                                               # the per-file record of what goes MUST exist before the first unlink: no record, no delete
        mf, files = write_manifest(moved, tree)
    except Exception as e:                             # noqa: BLE001
        mf, files = None, None
    if not mf or not os.path.isfile(mf):
        return back("the delete manifest could not be written")
    if files != {r for r, v in ents.items() if v[0] != "d"}:
        return back("the manifest's file set differs from the verified set")
    cur, bad = walk_stat(moved, stay)                  # once more after the (long) manifest walk, directly before the first unlink
    if cur != sig or bad:
        return back("the tree changed while the delete manifest was written")
    out(f"MANIFEST {tree} -> {mf}")
    if hasattr(g, "log_liveness"):
        g.log_liveness(g.liveness_row(tree, "ot-delete", "delete-sealed", receipt=proof))
    why = g.live_usage_refusal(moved, fresh=True) or g.live_usage_refusal(tree, fresh=True)    # PR-REVIEW #729: once more directly before chmod / rmtree
    if why:
        return back(why)
    parts = [os.path.join(moved, r) for r in parts_of(ents, stay)] if stay else [moved]
    try:
        if stay:
            for r in {""} | {a for u in stay for a in above(u)}:        # only the folders above: never the one nobody can list
                os.chmod(os.path.join(moved, r) if r else moved, stat.S_IMODE(os.lstat(os.path.join(moved, r)).st_mode) | stat.S_IWUSR)
        for p in parts:
            if os.path.islink(p) or not os.path.isdir(p):
                os.unlink(p); continue
            if rmtree is None:
                make_writable(p)
            (rmtree or shutil.rmtree)(p)
    except OSError as e:
        out(f"FAILED {tree}: {e}; the rest is at {moved}"); return 1
    if stay:
        try:
            os.rename(moved, tree)
        except OSError as e:
            out(f"FAILED {tree}: the rest could not be renamed back ({e}): it is at {moved}"); return 1
        out(f"LEFT {tree}: {len(stay)} folder(s) that can't be listed, with the folders above them: " + ", ".join(stay))
    after = os.statvfs(os.path.dirname(tree))
    out(f"DELETED {tree}  df before {before.f_bavail * before.f_frsize / 2**30:.1f} GB after {after.f_bavail * after.f_frsize / 2**30:.1f} GB")
    return 0


def user_approved_delete(tree, manifest, execute, g, al, hosts, protected=None, now=None, min_age_s=None, rmtree=None, out=print, released=False):
    """USER-APPROVED 12-25: a sealed tree whose content is NOT archived, on the user's own written yes.  -> exit code.
    al = approved_list; the approval replaces the archive proof of sealed_delete() and nothing else: refusals() (guard, protected list, .keep, lease, 48 h, kits that name
    the tree) stays, and the tree must be the one in the manifest whose sha256 the approval names (tree_manifest.py), before and after the rename.
    A folder nobody can list (type u) is left standing with the folders above it.  This program can't check that the words in the row are the user's: COORD alone
    writes a USER row, after the user said yes in COORD's own session."""
    if HERE not in sys.path:
        sys.path.append(HERE)
    import tree_manifest as TM
    tree = os.path.abspath(tree)
    skip = lambda why: (out(f"SKIP {tree}: user-approved delete refused: {why}"), 1)[1]
    if os.path.islink(tree) or os.path.realpath(tree) != tree or not os.path.isdir(tree):
        return skip("not a real directory (symlink or non-canonical path)")
    if os.path.realpath(manifest).startswith(tree + "/"):
        return skip("the manifest lies in the tree itself")
    try:
        name, msha, want = TM.load(manifest)
    except (OSError, ValueError) as e:
        return skip(f"manifest unusable: {e}")
    if name != tree:
        return skip(f"the manifest is for {name}")
    size = sum(v[1] for v in want.values() if v[0] == "f")
    why, by = al.user_row(tree, hosts, msha, size, now)
    if why:
        return skip(why)
    stay = sorted(r for r, v in want.items() if v[0] == "u")
    sig, bad = walk_stat(tree, stay)
    if bad:
        return skip("; ".join(bad[:5]))
    alien = next((r or "." for r in ["", *sorted(sig)] if (not r or sig[r][0] == "d") and os.lstat(os.path.join(tree, r)).st_uid != os.geteuid()), None)
    if alien:                                                      # found before anything is touched: the removal would stop there, halfway
        return skip(f"the folder {alien} in it belongs to another user; nothing is removed as root")
    parts = [os.path.join(tree, r) for r in parts_of(sig, stay)] if stay else None
    if parts == []:
        return skip("nothing in it can be deleted: only folders that can't be listed")
    ents = {r: (k, n, None, links, m) for r, (k, n, m, links) in sig.items()}
    # a gate folder holds its fork's tree, and that one its overlay: seals inside the tree.  The user's yes names the manifest, which lists them with their content; the
    # comparison below proves they are still those.  KEEP-TREE, .keep_stage_odbs and a tree_mat/source_* folder inside keep refusing
    seals = sorted(r for r, v in want.items() if os.path.dirname(r) and os.path.basename(r) in getattr(g, "SEALED_BELOW_MARKERS", ()) and v[0] in "fl")
    try:
        why = refusals(tree, ents, g, protected, now, min_age_s, parts, frozenset(os.path.join(tree, r) for r in seals), released) or TM.difference(tree, want)
        shared = {} if why else outside_links(tree)
        if shared and protected is None:                           # the command line hands over a list only with OT_GUARD_LIST
            protected, err = g.load_list()
            if protected is None:
                why = f"{len(shared)} file(s) are hard links to names outside, and the protected list can't be read: {err}"
        if shared and not why:
            why = next((f"{shared[i]} is a hard link to {p}, which is on the protected list" for p, i in inodes(protected) if i in shared), None)
    except (OSError, ValueError) as e:
        why = str(e)
    if why:
        return skip(why)
    if seals:
        out(f"INNER-SEALS {tree}: {len(seals)} marker(s) of sealed folders inside it are in the approved manifest and go too: " + ", ".join(seals[:20]) + (" ..." if len(seals) > 20 else ""))
    if shared:
        out(f"HARD-LINKS {tree}: {len(shared)} file(s) have another name outside the tree, which stays: " + ", ".join(sorted(shared.values())[:20]) + (" ..." if len(shared) > 20 else ""))
    files = sum(1 for v in ents.values() if v[0] != "d")
    rec = write_record(tree, manifest, {"_archives": []}, dict(files=files, bytes=size, approved=by), dry=not execute)
    out(f"VERIFIED {tree}: {files} files {size / 2**30:.1f} GB unchanged since the manifest {msha[:12]}; approved: {by}; NOT archived; record {rec}")
    if not execute:
        out(f"WOULD-DELETE {tree} (dry run: add --execute to delete)"); return 0
    why, _ = al.user_row(tree, hosts, msha, size)                  # the comparison may have taken long: is the approval still valid?
    if why and now is None:
        return skip(why)

    def again(moved):
        try:
            return TM.difference(moved, want)
        except (OSError, ValueError) as e:
            return str(e)
    return carry_out(tree, ents, sig, g, os.path.abspath(manifest), rmtree, out, again, stay)


def above(rel):
    """the folders between the tree and rel, without either"""
    out = []
    while rel := os.path.dirname(rel):
        out.append(rel)
    return out


def parts_of(ents, stay):
    """the topmost paths that can go while the folders in stay and everything above them are left standing"""
    keep = set(stay) | {a for u in stay for a in above(u)}
    return sorted(r for r in ents if r not in keep and (not os.path.dirname(r) or os.path.dirname(r) in keep))


def outside_links(tree):
    """{(st_dev, st_ino): path in the tree} for every file that has more names than the tree holds"""
    seen = {}
    for dp, _d, fs in os.walk(tree):
        for f in fs:
            st = os.lstat(os.path.join(dp, f))
            if stat.S_ISREG(st.st_mode) and st.st_nlink > 1:
                n = seen.setdefault((st.st_dev, st.st_ino), [0, st.st_nlink, os.path.relpath(os.path.join(dp, f), tree)])
                n[0] += 1
    return {k: r for k, (n, links, r) in seen.items() if n < links}


def inodes(protected):
    """(path, (st_dev, st_ino)) of every file of the protected list that exists here"""
    for p in protected or ():
        try:
            st = os.stat(p)
        except OSError:
            continue
        if stat.S_ISREG(st.st_mode):
            yield p, (st.st_dev, st.st_ino)


def write_manifest(tree, name_as=None):
    """-> (manifest path, set of file/link paths it lists); the one place tests hook.  name_as: the original name the record carries"""
    import gzip
    sp = importlib.util.spec_from_file_location("delete_manifest", os.path.join(HERE, "delete_manifest.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    mf = m.write(tree, "ot-delete-sealed", name_as=name_as)
    if not mf:
        return None, None
    files = set()
    with gzip.open(mf, "rt") as f:
        for ln in f:
            d = json.loads(ln)
            if "p" in d:
                files.add(d["p"])
    return mf, files


def walk_stat(tree, stay=()):
    """the lstat-only signature of the tree (no hashing).  stay: folders that nobody can list, they are not entered"""
    ents, bad, dev = {}, [], os.lstat(tree).st_dev
    stack = [""]
    while stack:
        rel = stack.pop()
        try:
            items = list(os.scandir(os.path.join(tree, rel) if rel else tree))
        except OSError as e:
            bad.append(str(e)); continue
        for e in items:
            r = os.path.join(rel, e.name) if rel else e.name
            try:
                st = e.stat(follow_symlinks=False)
            except OSError as ex:
                bad.append(str(ex)); continue
            k = "l" if stat.S_ISLNK(st.st_mode) else "d" if stat.S_ISDIR(st.st_mode) else "f"
            ents[r] = (k, st.st_size if k == "f" else 0, st.st_mtime_ns, st.st_nlink)
            if k == "d" and st.st_dev == dev and r not in stay:
                stack.append(r)
    return ents, bad


def build_receipt(tree, archive, parents, stores, out_path, unique_list_path=None, extra_archives=()):
    """FLEET-FIX helper: the v1 receipt for tree from its walk: files identical in a parent are references, the rest unique (written as a sidecar TSV with its sha256)"""
    tree = os.path.abspath(tree)
    rp_ = reference_problems(tree, [{"tree": p} for p in parents] + [{"store": x} for x in stores])
    if rp_:
        raise SystemExit("cannot build: " + "; ".join(rp_))
    ents, bad = walk(tree)
    if bad:
        raise SystemExit("cannot build: " + "; ".join(bad[:5]))
    rc = dict(schema=SCHEMA, tree=tree, host=me(), archive=archive, archives=[archive] + list(extra_archives), tree_manifest_sha256=manifest_sha(ents),
              references=[{"tree": p} for p in parents] + [{"store": s} for s in stores])
    probe = dict(rc, _unique={})
    _bad, _c = classify(tree, ents, probe)
    uniq = {}
    for r, v in ents.items():
        if v[0] == "f":
            hit = False
            for ref in rc["references"]:
                q = os.path.join(ref["tree"], r) if "tree" in ref else os.path.join(ref["store"], "objects", v[2][:2], v[2])
                try:
                    if os.path.isfile(q) and os.path.getsize(q) == v[1] and sha_file(q) == v[2]:
                        hit = True; break
                except OSError:
                    pass
            if not hit:
                uniq[r] = v[2]
        elif v[0] == "l":
            uniq[r] = hashlib.sha256(v[2].encode()).hexdigest()
    ulp = unique_list_path or out_path + ".unique.tsv"
    with open(ulp, "w") as f:
        for r in sorted(uniq):
            f.write(f"{uniq[r]}\t{r}\n")
    rc["unique_list"] = dict(path=os.path.basename(ulp), sha256=sha_file(ulp), entries=len(uniq))
    with open(out_path, "w") as f:
        json.dump(rc, f, indent=1)
    return rc


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "build":
        import argparse
        ap = argparse.ArgumentParser(prog="sealed_delete.py build")
        ap.add_argument("tree"); ap.add_argument("--archive-host", required=True); ap.add_argument("--archive-path", required=True)
        ap.add_argument("--archive-sha256", required=True); ap.add_argument("--archive-bytes", required=True, type=int)
        ap.add_argument("--extra-archive", action="append", default=[], help="HOST:PATH:SHA256:BYTES, repeatable (a second tar for files the first lacks)")
        ap.add_argument("--parent", action="append", default=[]); ap.add_argument("--store", action="append", default=[]); ap.add_argument("--out", required=True)
        n = ap.parse_args(a[1:])
        r = build_receipt(n.tree, dict(host=n.archive_host, path=n.archive_path, sha256=n.archive_sha256, bytes=n.archive_bytes), n.parent, n.store, n.out, extra_archives=[dict(zip(("host", "path", "sha256", "bytes"), (x.split(":")[0], x.split(":")[1], x.split(":")[2], int(x.split(":")[3])))) for x in n.extra_archive])
        print(f"receipt {n.out}: manifest {r['tree_manifest_sha256'][:16]}, {r['unique_list']['entries']} unique entries")
    else:
        print(__doc__); sys.exit(2)
