#!/usr/bin/env python3 -I
"""ms_append.py LANE "text"   (LEDGER-INTEG 12-05)
Atomic one-line append to lanes/posts/MILESTONES.md: flock on a sidecar lock file, newline-collapsed single line,
a missing trailing newline of the file is repaired first (a glued line was one way entries became unreadable), one os.write on an O_APPEND fd.
Stamp = hub clock PST/PDT. Library use: append_line(path, line).  No commit here (bin/milestone.sh commits)."""
import fcntl, os, re, subprocess, sys, time

DEF = os.path.join(os.environ.get("COORD_DIR", os.path.expanduser("~/coord")), "lanes/posts/MILESTONES.md")

def append_line(path, line):
    line = " ".join(line.replace("\r", " ").split("\n")).rstrip()
    data = (line + "\n").encode("utf-8")
    lk = os.open(path + ".lock", os.O_CREAT | os.O_RDWR, 0o664)
    try:
        fcntl.flock(lk, fcntl.LOCK_EX)
        fd = os.open(path, os.O_RDWR | os.O_APPEND | os.O_CREAT, 0o664)
        try:
            size = os.fstat(fd).st_size
            if size:
                last = os.pread(fd, 1, size - 1)
                if last != b"\n":
                    data = b"\n" + data
            os.write(fd, data)
            os.fsync(fd)
        finally:
            os.close(fd)
    finally:
        os.close(lk)

def stamp():
    env = dict(os.environ, TZ="America/Los_Angeles")
    return subprocess.run(["date", "+%Y-%m-%d %H:%M %Z"], env=env, capture_output=True, text=True).stdout.strip()

if __name__ == "__main__":
    a = sys.argv[1:]
    path = os.environ.get("MS_FILE", DEF)
    if len(a) != 2 or not re.match(r"^[A-Za-z0-9][A-Za-z0-9._-]*$", a[0]) or not a[1].strip():
        sys.exit('usage: ms_append.py LANE "problem | MEASURED result vs milestone | host:path"')
    append_line(path, "%s | %s | %s" % (stamp(), a[0], a[1]))
