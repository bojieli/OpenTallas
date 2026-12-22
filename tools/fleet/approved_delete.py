#!/usr/bin/env python3
"""Two more supported deletes, so that lanes stop going around the guard (COORD 12-22, after #729):

(a) ot-delete --db-copy [--execute] FILE.odb...     a finished database COPY inside a lane folder that still has running jobs, PER FILE:
    a regular file (not a link) *.odb below a scratch root; its sha256 is in the signed INDEX or in the VERIFIED archive list (the same lists the counted-database
    guard trusts); no process holds it open or names its path (fresh /proc scan, a process we cannot read refuses); no KEEP-TREE / .keep / lease; the unlink
    removes the NAME only (a hard link elsewhere keeps its bytes).  The directory around it may be in use: that is the point.  Hashing uses the guard's sha cache
    (warm it with counted_dbs.py --warm); a file that is not cached counts against the per-run byte bound OT_APPROVED_HASH_MAX_GB (64).
(b) ot-delete --approved-list LIST [--execute] FOLDER   a top-level non-job folder (/srv/opentallas-scratch*/claude/<name>) that COORD named and dated in LIST:
    first line `# approved-by COORD YYYY-MM-DD` (approver in OT_APPROVERS, date at most 7 days old, not in the future), the folder's exact path on its own line, the
    list not writable by group/others; nothing below it in use, no KEEP-TREE / .keep / lease, no other filesystem mounted below it; a symlink as FOLDER or below it:
    only the LINK is removed, never its target; the per-file manifest is written first (no manifest, no delete).
Both are dry runs unless --execute is given."""
import hashlib
import json
import os
import re
import stat
import sys
import time

ROOTS = tuple(os.environ["OT_APPROVED_TEST_ROOTS"].split(":")) if os.environ.get("OT_APPROVED_TEST_ROOTS") else \
    ("/srv/opentallas-scratch/", "/srv/opentallas-scratch2/", "/srv/opentallas-scratch3/")    # the env var is for the tests only
APPROVERS = tuple(x for x in os.environ.get("OT_APPROVERS", "COORD").split(",") if x)
LIST_MAX_AGE_S = 7 * 86400


def _sha(p, cache):
    st = os.lstat(p)
    key = "%s|%d|%d" % (p, st.st_size, st.st_mtime_ns)
    if key in cache:
        return cache[key], 0
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(8 << 20), b""):
            h.update(b)
    cache[key] = h.hexdigest()
    return cache[key], st.st_size


def in_use(g, path):
    """-> reason when a process holds `path` open / names it (fresh scan), or cannot be told"""
    pt = g.live_text(ttl=0)
    if getattr(pt, "blind", None):
        return f"cannot read the open files of {pt.hidden} other process(es) ({pt.blind}): cannot tell whether one holds it (fail closed)"
    mounts = g.container_mount_text()
    if mounts is None:
        return "docker did not answer: cannot tell which containers use it"
    if g.names_path(g.canon_text(pt + "\n" + mounts), g.canon(path)):
        return "a running process or container holds it open or names its path"
    return None


def common_refusal(g, path):
    for fn in ("keep_tree_up", "keep_tree_below"):
        why = getattr(g, fn)(path) if hasattr(g, fn) else None
        if why:
            return why
    for fn in ("keep_refusal", "lease_refusal"):
        why = getattr(g, fn)(path) if hasattr(g, fn) else None
        if why:
            return why
    return None


def db_copy_delete(files, execute, g, index=None, archived=None, cache=None, out=print, hash_max=None, manifest=None):
    """-> exit code"""
    rc = 0
    cache = {} if cache is None else cache
    idx = g._index_db_shas() if index is None else index
    if archived is None:
        archived, why = g.load_archived()
        if archived is None:
            archived = set()
    known = (idx or set()) | archived
    budget = (float(os.environ.get("OT_APPROVED_HASH_MAX_GB", "64")) * (1 << 30)) if hash_max is None else hash_max
    for f in files:
        f = os.path.abspath(f)
        why = None
        try:
            st = os.lstat(f)
        except OSError:
            out(f"SKIP {f}: does not exist"); continue
        if not stat.S_ISREG(st.st_mode):
            why = "not a regular file (a link or special file is never removed here)"
        elif not f.endswith(".odb") or not f.startswith(ROOTS) or os.path.realpath(f) != f or f.count("/") < 5:
            why = "not a *.odb below a scratch root (canonical path)"
        elif not known:
            why = "no signed INDEX and no verified archive list to prove its sha256 (fail closed)"
        if not why:
            try:
                sh, cost = _sha(f, cache)
                budget -= cost
                if budget < 0:
                    why = "not in the sha cache and over the hash bound (warm the cache: counted_dbs.py --warm)"
                elif sh not in known:
                    why = f"sha256 {sh[:12]} is in neither the signed INDEX nor the verified archive list"
            except OSError as e:
                why = f"cannot read it: {e}"
        why = why or common_refusal(g, f) or in_use(g, f)
        if why:
            out(f"SKIP {f}: {why}"); rc = 1; continue
        if not execute:
            out(f"WOULD-DELETE {f} (sha256 {sh[:12]} proven; dry run: add --execute)"); continue
        mf = (manifest or _manifest)(f)
        if not mf:
            out(f"SKIP {f}: the delete manifest could not be written"); rc = 1; continue
        if in_use(g, f) or not os.path.exists(f):                       # once more directly before the unlink
            out(f"SKIP {f}: in use now"); rc = 1; continue
        os.unlink(f)
        out(f"DELETED {f} (sha256 {sh[:12]}; manifest {mf})")
    return rc


def _manifest(path, tool="ot-delete-approved"):
    import importlib.util
    sp = importlib.util.spec_from_file_location("delete_manifest", os.path.join(os.path.dirname(os.path.realpath(__file__)), "delete_manifest.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    mf = m.write(path, tool)
    return mf if mf and os.path.isfile(mf) else None


def read_list(path, now=None):
    """-> (set of approved paths, approver, date, error)"""
    now = time.time() if now is None else now
    try:
        st = os.stat(path)
        if st.st_mode & 0o022:
            return None, None, None, "the approval list is writable by group or others"
        with open(path) as f:
            lines = f.read().splitlines()
    except OSError as e:
        return None, None, None, f"approval list unreadable: {e}"
    m = re.fullmatch(r"# approved-by (\S+) (\d{4}-\d\d-\d\d)", lines[0]) if lines else None
    if not m:
        return None, None, None, "the approval list has no '# approved-by NAME YYYY-MM-DD' first line"
    if m[1] not in APPROVERS:
        return None, None, None, f"{m[1]} is not an approver ({','.join(APPROVERS)})"
    try:
        t = time.mktime(time.strptime(m[2], "%Y-%m-%d"))
    except ValueError:
        return None, None, None, "bad date in the approval list"
    if t > now + 86400 or now - t > LIST_MAX_AGE_S:
        return None, None, None, f"the approval list is dated {m[2]}: older than 7 days or in the future"
    return {ln.strip() for ln in lines[1:] if ln.strip().startswith("/")}, m[1], m[2], None


def approved_delete(folder, list_path, execute, g, now=None, out=print, rmtree=None, manifest=None):
    folder = os.path.abspath(folder)
    approved, who, day, err = read_list(list_path, now)
    if err:
        out(f"SKIP {folder}: {err}"); return 1
    if folder not in approved:
        out(f"SKIP {folder}: not named in {list_path} (approved by {who} {day})"); return 1
    root = next((r for r in ROOTS if folder.startswith(r)), None)
    rest = folder[len(root):].split("/") if root else []
    if len(rest) != 2 or rest[0] != "claude" or not rest[1]:
        out(f"SKIP {folder}: only a top-level folder directly below /srv/opentallas-scratch*/claude/ is handled here"); return 1
    link = os.path.islink(folder)
    if not link and (not os.path.isdir(folder) or os.path.realpath(folder) != folder):
        out(f"SKIP {folder}: not a real directory or a link"); return 1
    why = None
    if not link:
        dev = os.lstat(folder).st_dev
        for dp, dns, fns in os.walk(folder, followlinks=False):
            for n in dns:
                p = os.path.join(dp, n)
                if not os.path.islink(p) and os.lstat(p).st_dev != dev:
                    why = f"another filesystem is mounted at {p}"
    why = why or common_refusal(g, folder) or g.live_usage_refusal(folder, fresh=True)
    if why:
        out(f"SKIP {folder}: {why}"); return 1
    if not execute:
        out(f"WOULD-DELETE {folder}{' (a link: only the link goes)' if link else ''} approved by {who} {day} (dry run: add --execute)"); return 0
    if link:
        os.unlink(folder); out(f"DELETED {folder} (link only; its target is untouched)"); return 0
    mf = (manifest or _manifest)(folder)
    if not mf:
        out(f"SKIP {folder}: the delete manifest could not be written"); return 1
    why = g.live_usage_refusal(folder, fresh=True)
    if why:
        out(f"SKIP {folder}: {why}"); return 1
    subprocess_chmod(folder)
    (rmtree or __import__("shutil").rmtree)(folder)
    out(f"DELETED {folder} (approved by {who} {day}; manifest {mf})")
    return 0


def subprocess_chmod(t):
    import subprocess
    subprocess.run(["find", t, "-type", "d", "-exec", "chmod", "u+w", "{}", "+"], check=False)
