#!/usr/bin/env python3
"""Two more supported deletes, so that lanes stop going around the guard (COORD 12-22, after #729; reworked after PR-REVIEW-3 on #744).  Both are dry runs
unless --execute is given, and BOTH call the guard's refuse() in full: an approval or a proof only ADDS to it, never replaces a refusal.

(a) ot-delete --db-copy [--execute] FILE.odb...     a finished database COPY, PER FILE.  A regular file (not a link) *.odb below a scratch root, opened ONCE
    (O_NOFOLLOW) and hashed from that descriptor at deletion time.  Its sha256 must be in the signed INDEX or the VERIFIED archive list AND another copy of
    the same bytes is opened and hashed now: a local INDEX path (other inode) or the archive path on AGIdock (sha256sum over the AGIdock key); the sizes
    must agree.  Directly before the unlink the name is lstat'ed against the open descriptor: another inode, a non-regular file or st_nlink != 1 refuses.
(b) ot-delete --approved [--execute] FOLDER         a top-level non-job folder /srv/opentallas-scratch*/claude/<name> that COORD approved in
    tools/fleet/approved_delete.tsv ON origin/main (committed by PR merge: a lane cannot write it).  The tool reads the file with `git show origin/main:`
    from a fixed git dir, logs its sha256 and the commit, and uses a line only when it names this host, the exact path, the (st_dev, st_ino) of the folder,
    the approver COORD, and a date within 7 days.  TSV columns: kind(tree) path host size_bytes reason date approver st_dev st_ino.  A symlink folder: only the
    LINK is removed.  Nothing mounted below it, the per-file manifest is written first, the live-usage check runs again before the rmtree.
There are no environment overrides of the roots, the approver, the list or the index."""
import hashlib
import os
import socket
import stat
import subprocess
import sys
import time

ROOTS = ("/srv/opentallas-scratch/", "/srv/opentallas-scratch2/", "/srv/opentallas-scratch3/")
APPROVER = "COORD"
APPROVAL_REL = "tools/fleet/approved_delete.tsv"
MAIN_GITDIRS = ("/home/ubuntu/OpenTallas/.git",)
LIST_MAX_AGE_S = 7 * 86400
MIN_COMPONENTS = 5               # the guard's rule (ot_delete_guard._refuse_running_only: "too shallow to be a job folder"): /srv/<scratch>/claude/<lane>/<folder> and deeper
FETCH_MAX_AGE_S = 600            # a real deletion needs an origin/main fetched within 10 minutes
AGI_SSH = ["ssh", "-i", os.path.expanduser("~/.ssh/agidock_ot"), "-o", "IdentitiesOnly=yes", "-o", "ControlPath=none", "-o", "BatchMode=yes",
           "-o", "ConnectTimeout=20", "ubuntu@155.103.253.53"]
HASH_MAX_BYTES = 64 << 30        # per file and per side


def _fd_sha(fd, limit=HASH_MAX_BYTES):
    """sha256 of an open descriptor from offset 0 (None when over `limit`)"""
    h, n = hashlib.sha256(), 0
    os.lseek(fd, 0, os.SEEK_SET)
    while True:
        b = os.read(fd, 8 << 20)
        if not b:
            return h.hexdigest()
        n += len(b)
        if n > limit:
            return None
        h.update(b)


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


def full_refusal(g, path):
    """the guard's whole rule set for `path` (an approval only adds to it) plus the KEEP/lease rules"""
    why = g.refuse(path)
    if why:
        return why
    for fn in ("keep_tree_up", "keep_tree_below", "keep_refusal", "lease_refusal"):
        w = getattr(g, fn)(path) if hasattr(g, fn) else None
        if w:
            return w
    return None


def local_other_copy(sha, size, own_stat, index_paths):
    """-> (path, why): a local INDEX path of the same bytes (another inode, same size, hashed now); (None, reason) when none"""
    seen = []
    for p in index_paths:
        try:
            fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW)
        except OSError:
            continue
        try:
            st = os.fstat(fd)
            if (st.st_dev, st.st_ino) == (own_stat.st_dev, own_stat.st_ino) or st.st_size != size or not stat.S_ISREG(st.st_mode):
                continue
            if _fd_sha(fd) == sha:
                return p, None
            seen.append(p)
        finally:
            os.close(fd)
    return None, ("local copy differs: " + seen[0]) if seen else "no other local copy"


def agidock_other_copy(sha, size, archive_paths, runner=None):
    """-> (path, why): the archive copy on AGIdock hashed NOW over the AGIdock key (size and sha256 must both agree)"""
    run = runner or (lambda cmd: subprocess.run(AGI_SSH + [cmd], capture_output=True, text=True, timeout=3600))
    why = "no archive path known"
    for p in archive_paths:
        if not p.startswith("/archive/") or "'" in p or ".." in p:
            continue
        try:
            r = run("[ -f '%s' ] && [ ! -L '%s' ] && stat -c %%s '%s' && sha256sum < '%s'" % (p, p, p, p))
        except (OSError, subprocess.SubprocessError) as e:
            why = f"AGIdock unreachable: {e}"
            continue
        out = (r.stdout or "").split()
        if r.returncode == 0 and len(out) >= 2 and out[0] == str(size) and out[1] == sha:
            return p, None
        why = f"AGIdock copy {p} does not match (rc {r.returncode})"
    return None, why


def archive_rows(g, sha):
    """-> [AGIdock paths] of `sha` in the VERIFIED archive list file (the guard's own reader)"""
    try:
        paths = g.archived_paths(sha) if hasattr(g, "archived_paths") else []
    except Exception:       # noqa: BLE001
        paths = []
    return list(paths)


def db_copy_delete(files, execute, g, index_paths=None, other_hash=None, out=print, manifest=None):
    """-> exit code.  index_paths: callable sha -> [local INDEX db paths] (default: the signed INDEX); other_hash: callable (sha, size, own_stat, g) -> (path, why)"""
    rc = 0
    for f in files:
        f = os.path.abspath(f)
        why, fd = None, None
        try:
            if not f.endswith(".odb") or not f.startswith(ROOTS) or os.path.realpath(f) != f or f.count("/") < 5:
                raise _Skip("not a *.odb below a scratch root (canonical path)")
            try:
                fd = os.open(f, os.O_RDONLY | os.O_NOFOLLOW)     # ONE open: the bytes hashed, the inode compared and the name unlinked are this one file
            except OSError as e:
                raise _Skip(f"cannot open it (a link, missing or unreadable): {e.strerror}")
            st = os.fstat(fd)
            if not stat.S_ISREG(st.st_mode):
                raise _Skip("not a regular file")
            if st.st_nlink != 1:
                raise _Skip(f"st_nlink {st.st_nlink}: a hard link exists (refused; use the ordinary delete path)")
            w = full_refusal(g, f) or in_use(g, f)
            if w:
                raise _Skip(w)
            sh = _fd_sha(fd)
            if sh is None:
                raise _Skip("over the hash bound")
            idx = g._index_db_shas()
            arch, _ = g.load_archived()
            if sh not in ((idx or set()) | (arch or set())):
                raise _Skip(f"sha256 {sh[:12]} is in neither the signed INDEX nor the verified archive list")
            locals_ = (index_paths or (lambda s: []))(sh)
            other, ow = (other_hash or _other_copy)(sh, st.st_size, st, g, locals_)
            if not other:
                raise _Skip(f"no other copy could be opened and hashed now ({ow})")
            if not execute:
                out(f"WOULD-DELETE {f} (sha256 {sh[:12]}; same bytes hashed now at {other}; dry run: add --execute)")
                continue
            mf = (manifest or _manifest)(f)
            if not mf:
                raise _Skip("the delete manifest could not be written")
            w = in_use(g, f)
            if w:
                raise _Skip("in use now: " + w)
            ls, fs = os.lstat(f), os.fstat(fd)
            if (ls.st_dev, ls.st_ino) != (fs.st_dev, fs.st_ino) or not stat.S_ISREG(ls.st_mode) or ls.st_nlink != 1 or fs.st_nlink != 1:
                raise _Skip("the name no longer is the file that was hashed (inode changed, not regular, or st_nlink != 1)")
            os.unlink(f)
            out(f"DELETED {f} (sha256 {sh[:12]}; other copy {other}; manifest {mf})")
        except _Skip as e:
            out(f"SKIP {f}: {e}"); rc = 1
        finally:
            if fd is not None:
                os.close(fd)
    return rc


class _Skip(Exception):
    pass


def _other_copy(sha, size, st, g, locals_):
    p, why = local_other_copy(sha, size, st, locals_)
    if p:
        return p, None
    q, why2 = agidock_other_copy(sha, size, archive_rows(g, sha))
    return q, why2 if q is None else None


def _manifest(path, tool="ot-delete-approved"):
    import importlib.util
    sp = importlib.util.spec_from_file_location("delete_manifest", os.path.join(os.path.dirname(os.path.realpath(__file__)), "delete_manifest.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    mf = m.write(path, tool)
    return mf if mf and os.path.isfile(mf) else None


def _components(path):
    return len([x for x in path.split("/") if x])


def fresh_fetch(d, run, now):
    """-> '' or the reason: `git fetch origin main` now; when it fails, the last fetch (FETCH_HEAD) must be younger than 10 minutes"""
    try:
        r = run(["fetch", "-q", "origin", "main"], d)
        if r.returncode == 0:
            return ""
        why = "fetch failed rc %d %s" % (r.returncode, (r.stderr or b"").decode("utf8", "replace").strip()[-120:])
    except (OSError, subprocess.SubprocessError) as e:
        why = f"fetch failed: {e}"
    try:
        age = now - os.stat(os.path.join(d, "FETCH_HEAD")).st_mtime
    except OSError:
        return why + "; no earlier fetch recorded"
    return "" if age <= FETCH_MAX_AGE_S else f"{why}; the last fetch is {int(age // 60)} minutes old (limit {FETCH_MAX_AGE_S // 60})"


def read_approvals(now=None, gitdirs=None, runner=None, fetch=False):
    """-> (entries, info, error).  The approval file exactly as committed on origin/main (git show), its sha256 and the commit are in info.
    fetch=True (a real deletion): origin/main is fetched first, or the last fetch must be < 10 minutes old, else an error.  A `tree` line that names a path of fewer than
    MIN_COMPONENTS components is refused here (info["refused"] says which and why), never carried to the guard."""
    now = time.time() if now is None else now
    run = runner or (lambda a, d: subprocess.run(["git", "--git-dir", d] + a, capture_output=True, timeout=300))
    for d in (gitdirs or MAIN_GITDIRS):
        if not os.path.isdir(d):
            continue
        if fetch:
            bad = fresh_fetch(d, run, now)
            if bad:
                return None, None, "origin/main is not fresh: " + bad
        r = run(["show", "origin/main:" + APPROVAL_REL], d)
        if r.returncode:
            return None, None, "origin/main has no %s: %s" % (APPROVAL_REL, (r.stderr or b"").decode("utf8", "replace").strip()[-150:])
        c = run(["rev-parse", "origin/main"], d)
        text = r.stdout.decode("utf8", "replace")
        info = dict(sha256=hashlib.sha256(r.stdout).hexdigest(), commit=(c.stdout or b"").decode().strip()[:12], gitdir=d, refused=[])
        out = []
        for ln in text.splitlines():
            a = ln.split("\t")
            if ln.startswith("#") or not ln.strip():
                continue
            if len(a) >= 9 and a[0] == "tree" and _components(a[1]) < MIN_COMPONENTS:
                info["refused"].append("approval line for %s refused: %d path components, the guard refuses anything under %d as too shallow; name a folder below a lane folder "
                                       "(/srv/opentallas-scratch*/claude/<lane>/<folder>) and clear a whole lane folder with several lines" % (a[1], _components(a[1]), MIN_COMPONENTS))
            elif len(a) >= 9:
                out.append(dict(kind=a[0], path=a[1], host=a[2], size=a[3], reason=a[4], date=a[5], approver=a[6], dev=a[7], ino=a[8]))
        return out, info, None
    return None, None, "no git dir with origin/main on this host (%s): cannot check the approval" % ", ".join(gitdirs or MAIN_GITDIRS)


def line_for(entries, folder, st, now=None, host=None):
    """-> (entry, None) or (None, reason): the one line that names this host, path, (st_dev, st_ino), approver COORD, dated within 7 days"""
    now = time.time() if now is None else now
    host = host or socket.gethostname()
    why = "no line for this path"
    for e in entries:
        if e["kind"] != "tree" or e["path"] != folder:
            continue
        if e["host"] != host:
            why = f"the line is for host {e['host']}, this is {host}"; continue
        if e["approver"] != APPROVER:
            why = f"approver {e['approver']} is not {APPROVER}"; continue
        if (e["dev"], e["ino"]) != (str(st.st_dev), str(st.st_ino)):
            why = f"the line names (st_dev, st_ino) ({e['dev']}, {e['ino']}), the folder is ({st.st_dev}, {st.st_ino}): another object"; continue
        try:
            t = time.mktime(time.strptime(e["date"], "%Y-%m-%d"))
        except ValueError:
            why = "bad date"; continue
        if t > now + 86400 or now - t > LIST_MAX_AGE_S:
            why = f"the line is dated {e['date']}: older than 7 days or in the future"; continue
        return e, None
    return None, why


def approved_delete(folder, execute, g, now=None, out=print, rmtree=None, manifest=None, approvals=None):
    folder = os.path.abspath(folder)
    entries, info, err = approvals if approvals is not None else read_approvals(now, fetch=execute)
    if err:
        out(f"SKIP {folder}: {err}"); return 1
    out(f"approval list: origin/main {info['commit']} {APPROVAL_REL} sha256 {info['sha256']}")
    for m in info.get("refused", []):
        out("NOTE " + m)
    root = next((r for r in ROOTS if folder.startswith(r)), None)
    rest = folder[len(root):].split("/") if root else []
    if _components(folder) < MIN_COMPONENTS and root:
        out(f"SKIP {folder}: {_components(folder)} path components: the guard refuses it as too shallow; approval lines name folders below a lane folder "
            f"(/srv/opentallas-scratch*/claude/<lane>/<folder>), a whole lane folder is cleared through several lines"); return 1
    if len(rest) < 3 or rest[0] != "claude" or not all(rest):
        out(f"SKIP {folder}: only a folder below a lane folder (/srv/opentallas-scratch*/claude/<lane>/<folder>) is handled here"); return 1
    link = os.path.islink(folder)
    try:
        st = os.lstat(folder)
    except OSError:
        out(f"SKIP {folder}: does not exist"); return 1
    if not link and (not os.path.isdir(folder) or os.path.realpath(folder) != folder):
        out(f"SKIP {folder}: not a real directory or a link"); return 1
    e, why = line_for(entries, folder, st, now)
    if not e:
        out(f"SKIP {folder}: {why}"); return 1
    why = None
    if not link:
        for dp, dns, fns in os.walk(folder, followlinks=False):
            for n in dns:
                p = os.path.join(dp, n)
                if not os.path.islink(p) and os.lstat(p).st_dev != st.st_dev:
                    why = f"another filesystem is mounted at {p}"
    why = why or full_refusal(g, folder) or g.live_usage_refusal(folder, fresh=True)
    if why:
        out(f"SKIP {folder}: {why}"); return 1
    if not execute:
        out(f"WOULD-DELETE {folder}{' (a link: only the link goes)' if link else ''} approved {e['date']} ({e['reason'][:80]}) (dry run: add --execute)"); return 0
    if link:
        os.unlink(folder); out(f"DELETED {folder} (link only; its target is untouched)"); return 0
    mf = (manifest or _manifest)(folder)
    if not mf:
        out(f"SKIP {folder}: the delete manifest could not be written"); return 1
    why = g.live_usage_refusal(folder, fresh=True)
    if why:
        out(f"SKIP {folder}: {why}"); return 1
    s2 = os.lstat(folder)
    if (s2.st_dev, s2.st_ino) != (st.st_dev, st.st_ino):
        out(f"SKIP {folder}: the folder changed identity since the approval check"); return 1
    subprocess_chmod(folder)
    (rmtree or __import__("shutil").rmtree)(folder)
    out(f"DELETED {folder} (approved {e['date']}; manifest {mf})")
    return 0


def subprocess_chmod(t):
    subprocess.run(["find", t, "-type", "d", "-exec", "chmod", "u+w", "{}", "+"], check=False)
