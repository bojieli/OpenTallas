#!/usr/bin/env python3
"""temp_copy: the permitted way for a job to remove its own temporary copy of a database, a listed one too (COORD 12-25: three lanes' scripts used a plain rm
on such copies, because ot-delete refuses every database of COUNT's keep list).

  D=$(ot-delete --temp-folder PARENT)            makes a new folder below PARENT, marked with the calling job, and prints its path; copy the database into it
  ot-delete --temp-copy-of SOURCE FILE           removes FILE.  SOURCE is a path on this host, or HOST:/path (a fleet name)
                                                 where ssh to that host works: from the hub and the workstation, not from one build host to another

FILE goes only if all of this holds, else nothing is deleted:
  it is a regular file of our user directly in a folder made with --temp-folder by the SAME job (job_id), and is not older than that folder;
  it has one name only (no hard link), no symlink in its path, and no process or container uses it;
  SOURCE is another file (not the same inode), does not lie in a temporary folder itself, and has the same sha256, both read now, not from a cache;
  neither file changed while both were read.
Both shas are in LOG before FILE goes.  The folder goes with its last file."""
import hashlib, json, os, re, shlex, stat, subprocess, tempfile, time

MARK = ".ot-temp-owner.json"
LOG = os.path.expanduser("~/.local/state/ot-delete-guard/temp-copy.log")
HOST = re.compile(r"([a-z][a-z0-9-]*):(/.*)", re.S)
UNIT = re.compile(r"/((?:oth|runitem)-[^/]+\.(?:scope|service))")


def _start(pid):
    with open("/proc/%d/stat" % pid) as f:
        return f.read().rsplit(")", 1)[1].split()[19]


def job_id():
    """the calling job: its ot-run unit, else its session (leader and the leader's start time), on this boot of this host"""
    with open("/proc/sys/kernel/random/boot_id") as f:
        boot = f.read().strip()
    with open("/proc/self/cgroup") as f:
        m = UNIT.search(f.read())
    if m:
        return "%s %s" % (boot, m.group(1))
    sid = os.getsid(0)
    if sid == 0:                                            # the leader lives outside this pid namespace (unshare -p): it can't be named, so no job can
        raise ValueError("this job's session began outside its pid namespace, so the job can't be identified; start it with setsid")
    return "%s session %d %s" % (boot, sid, _start(sid))


def make_folder(parent):
    job = job_id()                                          # first: a job without a name gets no folder
    d = tempfile.mkdtemp(prefix="ot-temp-", dir=os.path.realpath(parent))
    with open(os.path.join(d, MARK), "x") as f:
        json.dump({"job": job, "created_ns": time.time_ns()}, f)
    return d


def _ident(st):
    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(8 << 20), b""):
            h.update(b)
    return h.hexdigest()


REMOTE = """p=%s; r=$(realpath -e -- "$p") || exit 3; [ -f "$r" ] || exit 3; [ ! -e "$(dirname -- "$r")/%s" ] || exit 4
a=$(stat -c '%%d %%i %%s %%Y %%Z' -- "$r"); s=$(sha256sum < "$r") || exit 3; [ "$a" = "$(stat -c '%%d %%i %%s %%Y %%Z' -- "$r")" ] || exit 5; echo "sha ${s%%%% *}" """


def remote_sha(host, path, run=subprocess.run):
    r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, "bash -c " + shlex.quote(REMOTE % (shlex.quote(path), MARK))],
            capture_output=True, text=True, timeout=7200)
    m = re.search(r"^sha ([0-9a-f]{64})$", r.stdout, re.M)
    if r.returncode or not m:
        raise ValueError({3: "it is missing or can't be read", 4: "it lies in a temporary folder itself", 5: "it changed while it was read"}.get(r.returncode, "no answer (rc %s)" % r.returncode))
    return m.group(1)


def own_holder(st):
    """a process of our user that has the file open or mapped, or None.  The guard's scan leaves out the caller and its parents: here the calling script counts too"""
    ino, dev = str(st.st_ino), "%02x:%02x" % (os.major(st.st_dev), os.minor(st.st_dev))
    for pid in filter(str.isdigit, os.listdir("/proc")):
        try:
            for fd in os.listdir("/proc/%s/fd" % pid):
                try:
                    o = os.stat("/proc/%s/fd/%s" % (pid, fd))
                except OSError:
                    continue
                if (o.st_dev, o.st_ino) == (st.st_dev, st.st_ino):
                    return pid
            with open("/proc/%s/maps" % pid, errors="replace") as f:
                if any(x[3:5] == [dev, ino] for x in (ln.split(None, 5) for ln in f)):
                    return pid
        except OSError:                                     # gone, or another user's: that one is the guard's part
            continue
    return None


def target_refusal(t):
    """what is wrong with the copy itself -> (reason or None, its lstat)"""
    st = os.lstat(t)
    if not stat.S_ISREG(st.st_mode) or os.path.realpath(t) != t:
        return "it is not a regular file, or its path has a symlink", st
    if st.st_nlink != 1:
        return "it has %d names (hard links)" % st.st_nlink, st
    d = os.path.dirname(t)
    mk = os.path.join(d, MARK)
    try:
        ms, ds = os.lstat(mk), os.lstat(d)
        with open(mk) as f:
            rec = json.load(f)
        job, made = rec["job"], int(rec["created_ns"])
    except (OSError, ValueError, KeyError, TypeError):
        return "its folder was not made with ot-delete --temp-folder", st
    if {st.st_uid, ms.st_uid, ds.st_uid} != {os.getuid()}:
        return "it, or its folder, belongs to another user", st
    if job != job_id():
        return "its folder belongs to another job (%s)" % job, st
    if st.st_ctime_ns < made - 10**7:                       # the clock of a file's times runs in ticks
        return "it is older than its folder", st
    return None, st


def in_use(guard, t, st):
    pid = own_holder(st)
    return "process %s has it open" % pid if pid else guard.live_usage_refusal(t, fresh=True)


def remove(source, target, guard, caller="", dry=False, remote=remote_sha):
    """-> (True, text) when the copy is gone, else (False, reason)"""
    t = os.path.abspath(target)
    try:
        why, st = target_refusal(t)
        if why:
            return False, why
        m = HOST.fullmatch(source)
        me = {guard.self_alias(), os.uname().nodename}
        if m and m.group(1) not in me:
            if m.group(1) not in guard.HOST_ALIAS.values():
                return False, "SOURCE names no host of the fleet: %s" % m.group(1)
            src = None
        else:
            src = os.path.realpath(m.group(2) if m else source)
            if not (m or os.path.isabs(source)):
                return False, "SOURCE has to be an absolute path or HOST:/path"
            ss = os.stat(src)
            if not stat.S_ISREG(ss.st_mode):
                return False, "SOURCE is not a regular file"
            if (ss.st_dev, ss.st_ino) == (st.st_dev, st.st_ino):
                return False, "SOURCE is the same file"
            if os.path.lexists(os.path.join(os.path.dirname(src), MARK)):
                return False, "SOURCE lies in a temporary folder itself"
        why = in_use(guard, t, st)
        if why:
            return False, why
        mine = _sha(t)
        theirs = _sha(src) if src else remote(m.group(1), m.group(2))
        if mine != theirs:
            return False, "SOURCE is different (copy %s, source %s)" % (mine[:12], theirs[:12])
        if src and _ident(os.stat(src)) != _ident(ss):
            return False, "SOURCE changed while it was read"
        why = in_use(guard, t, st)
        if why:
            return False, why
        why, now = target_refusal(t)
        if why or _ident(now) != _ident(st):
            return False, why or "it changed while it was read"
        if dry:
            return True, "WOULD-DELETE %s: same sha256 as %s (%s)" % (t, source, mine)
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, "a") as f:
            f.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "copy": t, "copy_sha256": mine, "source": source,
                                "source_sha256": theirs, "size": st.st_size, "job": job_id(), "caller": caller}) + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.unlink(t)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        return False, "it or SOURCE can't be checked (%s: %s)" % (type(e).__name__, str(e)[:160])
    d = os.path.dirname(t)
    if os.listdir(d) == [MARK]:
        os.unlink(os.path.join(d, MARK))
        os.rmdir(d)
    return True, "DELETED %s: own temporary copy of %s (sha256 %s)" % (t, source, mine)
