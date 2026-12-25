#!/usr/bin/env python3
"""restore_worker (FLEET-OPS-R, COORD 11-17): runs on rtx-pro (localhost) from cron, COPY ONLY.  Reads the hub's RESTORE-NEEDED queue over ssh, pushes each hash-checked file from
~/signed-export-1114 to the named fleet host, appends a done row on the hub.  The bulk of the export lives on AGIdock (LOCAL-ARCHIVE 12-06): a database the local export does not
hold is read from there, one stream, read only, found by its sha256 (export_restore.db_sources), and goes straight to the target host, which checks the sha256 before the file gets its
name.  No database is unpacked on this machine; with less than 50 GB free on / the worker does nothing.  No key leaves rtx-pro, nothing signed is mirrored on the fleet beyond the one requested file.
usage: restore_worker.py [--hub hub] [--export ~/signed-export-1114] [--archive user@host | --archive ''] [--dry]"""
import argparse, json, os, shlex, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import export_restore as E

QUEUE = ".local/state/restore_needed.jsonl"
DONE = ".local/state/restore_done.jsonl"
CORRECTIONS = "coord/lanes/ARCHIVE-INDEX-CORRECTIONS.tsv"
ARCHIVE_HOST = "ubuntu@155.103.253.53"          # as in ot-local-archive/local_archive.py
ARCHIVE_SSH = ["ssh", "-i", os.path.expanduser("~/.ssh/agidock_ot"), "-o", "IdentitiesOnly=yes", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30", "-o", "ServerAliveInterval=30",
               "-o", "ControlPath=none"]


TARGETS = {"intel2", "tolerant-swine", "intel3", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14"}      # the only hosts this worker writes to; never the archive host or this machine
ROOT_FREE = 50 << 30                            # free bytes / must have (COORD 12-25: rtx-pro is the user's machine)
WORK_DIRS, WORK_MAX = ("/dev/shm",), 8 << 30   # a small stored .zst record is unpacked here, one at a time
MOVED_MAX = 100 << 20                           # an original-kit file fetch_moved may bring back to the local export


class ArchiveStore:
    """AGIdock, read only: its index, which of some paths exist, and the command that prints one file"""
    def __init__(self, ssh):
        self.ssh, self._rows = ssh, None

    def text(self, cmd):
        r = subprocess.run(self.ssh + [cmd], capture_output=True, text=True, timeout=300)
        if r.returncode:
            raise OSError("archive host: rc %d %s" % (r.returncode, r.stderr[-120:]))
        return r.stdout

    @property
    def rows(self):
        if self._rows is None:
            self._rows = E.parse_index(self.text("cat " + shlex.quote(E.ARCHIVE_ROOT + "/INDEX.tsv")).splitlines())
        return self._rows

    def sizes(self, paths):
        out = self.text("for p in %s; do if [ -f \"$p\" ]; then stat -Lc '%%s %%n' -- \"$p\" || exit 1; fi; done" % " ".join(map(shlex.quote, paths)))
        return {ln.split(" ", 1)[1]: int(ln.split(" ", 1)[0]) for ln in out.splitlines()}

    def cat(self, path):
        return self.ssh + ["cat -- " + shlex.quote(path)]


def fetch_moved(todo, index, root):
    """LOCAL-ARCHIVE 12-06: export bulk lives on AGIdock; bring a requested original-kit file back (sha256 checked by local_archive.py) before resolving it."""
    base = os.path.expanduser("~/bin/ot-local-archive/")
    size = {}
    try:
        with open(base + "ledger.tsv") as f:
            for c in (ln.rstrip("\n").split("\t") for ln in f):
                if len(c) >= 7 and c[1] == "VERIFIED":
                    size[c[3]] = int(c[4])
    except OSError:
        return
    want = set()
    for r in todo:
        if r.get("key") != "original-kit":
            continue
        for x in (x for x in index if E.same_record(x.get("record") or "", r.get("record") or "")):
            d = E.record_files(x, root)[1]
            p = os.path.join(d, os.path.basename(r.get("path") or "")) if d else None
            if p and not p.endswith((".odb", ".odb.zst")) and not os.path.exists(p) and size.get(os.path.relpath(p, root), MOVED_MAX + 1) <= MOVED_MAX:
                want.add(p)                     # small records only: / of this machine is small
    tool = base + "local_archive.py"
    if want and os.path.isfile(tool):
        subprocess.run([sys.executable, "-I", tool, "fetch"] + sorted(want), timeout=800)


def send(host, dst, source, zst, sha, need):
    ssh = ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", "-o", "ServerAliveInterval=30", host]
    return E.pipe_file(source, zst, ssh + [E.sink_script(dst, sha, need)])


def read_corrections(hub):
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", hub, f"cat ~/{CORRECTIONS}"], capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise OSError("cannot read ~/%s on %s: %s" % (CORRECTIONS, hub, r.stderr[-120:]))     # without it a wrongly named core could go out: try again next run
    return E.parse_corrections(r.stdout)


def ssh_read(hub, rel):
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", hub, f"cat ~/{rel} 2>/dev/null"], capture_output=True, text=True, timeout=120)
    return [json.loads(x) for x in r.stdout.splitlines() if x.strip().startswith("{")]


def push(host, src, dst):
    ssh = ["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ConnectTimeout=20", host]
    if src is None:
        if subprocess.run(ssh + [f"mkdir -p {shlex.quote(dst)}"], capture_output=True).returncode:
            raise OSError("mkdir failed")
        return
    if subprocess.run(ssh + [f"mkdir -p {shlex.quote(os.path.dirname(dst))}"], capture_output=True).returncode:
        raise OSError("mkdir failed")
    r = subprocess.run(["rsync", "-a", "--ignore-existing", "-e", "ssh -o ConnectTimeout=20 -o BatchMode=yes -o ControlPath=none", src, f"{host}:{dst}"], capture_output=True)
    if r.returncode:
        raise OSError("rsync failed")
    h = subprocess.run(ssh + [f"sha256sum {shlex.quote(dst)}"], capture_output=True, text=True).stdout.split()
    if not h or h[0] != E.sha256_file(src):
        raise OSError("sha256 mismatch after the copy")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hub", default="hub"); ap.add_argument("--export", default=os.path.expanduser("~/signed-export-1114")); ap.add_argument("--dry", action="store_true")
    ap.add_argument("--archive", default=ARCHIVE_HOST, help="host with the export's bulk; '' = local export only")
    a = ap.parse_args(argv)
    q, d = ssh_read(a.hub, QUEUE), ssh_read(a.hub, DONE)
    other = [r for r in E.pending(q, d) if r["host"] not in TARGETS]
    for h in sorted({r["host"] for r in other}):
        print("NOT A TARGET HOST %s: %d requests stay pending" % (h, sum(r["host"] == h for r in other)))
    q = [r for r in q if r["host"] in TARGETS]
    todo = E.pending(q, d)
    print(f"queue {len(q)} pending {len(todo)}")
    if not todo or a.dry:
        return 0
    free = shutil.disk_usage("/").free
    if free < ROOT_FREE:
        print(f"STOP: {free >> 30} GB free on /, {ROOT_FREE >> 30} GB needed; the requests stay pending")
        return 1
    index, corrections = E.load_index(a.export), read_corrections(a.hub)
    fetch_moved(todo, index, a.export)

    def record(row):                                # one row at a time: a run ended by cron's timeout keeps what it finished
        subprocess.run(["ssh", "-o", "ConnectTimeout=20", "-o", "BatchMode=yes", "-o", "ControlPath=none", a.hub, f"mkdir -p ~/.local/state && cat >> ~/{DONE}"],
                       input=json.dumps(row, sort_keys=True) + "\n", text=True, timeout=120, check=True)

    done = E.work(q, d, index, a.export, push, corrections=corrections, store=ArchiveStore(ARCHIVE_SSH + [a.archive]) if a.archive else None, on_done=record,
                  send=send, work_dirs=WORK_DIRS, work_max=WORK_MAX)
    for r in done:
        print(r["status"], r["host"], r["path"][-70:], r.get("why", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
