#!/usr/bin/env python3
"""m11_ledger_push: the hub's lanes/M10-M11-EXCEPTIONS.tsv -> a SNAPSHOT on every build host (P9 host fix, COORD 12-19).

WHY.  tools/fleet/ot_m12_hold.py judges an M10 / M11 build against ~/coord/lanes/M10-M11-EXCEPTIONS.tsv, which exists only on the hub: on a build host
(epyc7, epyc13 ... ~/coord is a stub) the hold read no row, so every non-probe M11 run there was refused whatever the ledger said.  kit_wave staging would
miss private lane kits and an rt promotion ships a stale tree, so the hub pushes the ledger itself, every 10 min (tools/fleet/systemd/m11-ledger-push.timer):

    ~/.local/state/ot-m11/EXCEPTIONS.snapshot.tsv         the hub ledger's bytes
    ~/.local/state/ot-m11/EXCEPTIONS.snapshot.tsv.meta.json   {sha256, source, hub_mtime_utc, written_utc}

Both are written copy + mv (the meta last).  The reader (ot_m12_hold.ledger_path / exception_rows, shared by stack13_postgen) uses the hub ledger when the host has
it, else a snapshot whose bytes match meta.sha256 and whose written_utc is under 2 h old; anything else is NO rows = held (fail closed).  The rows are judged
exactly as before: bind kit + macro_place sha256 + 48 h expiry for provisional rows.

FORGERY, honestly.  All lanes on a host run as one uid: a lane with a shell can edit the snapshot AND its meta, so this is NOT an access control.  What a
forged row still needs: a bound row grants only the kit dir it names and only while that kit's macro_place sha256 is the bound one (the writer refuses a free-text
`[bind`, the readers take one last bind); a forged PROVISIONAL row also dies after its own expiry; a forged FULL row (no expiry) for the forger's own kit
is possible.  The control is DETECTIVE: every push first compares the host's current snapshot bytes with the sha256 in its own meta (what the hub last wrote)
and reports `TAMPER <host>` (exit 1) when they differ, before overwriting it; the hub timer's journal and the post it prints name the host.

    m11_ledger_push.py push [--hosts H,H] [--ledger FILE] [--dry-run]       (hub only; exit 1 on a tamper or an unreachable host)
Install on the hub:  cp m11_ledger_push.py ~/.local/lib/ot-m11/; cp systemd/m11-ledger-push.{service,timer} ~/.config/systemd/user/;
                     systemctl --user enable --now m11-ledger-push.timer"""
import argparse
import hashlib
import json
import os
import socket
import subprocess
import sys
import time

HOSTS = ("epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3")     # build hosts; the hub (intel2) reads its own ledger
LEDGER = os.path.expanduser("~/coord/lanes/M10-M11-EXCEPTIONS.tsv")
DIR = "~/.local/state/ot-m11"
FILE = DIR + "/EXCEPTIONS.snapshot.tsv"
META = FILE + ".meta.json"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def meta_for(data, mtime):
    return {"schema": "opentallas.m11_ledger_snapshot.v1", "sha256": sha(data), "source": socket.gethostname(),
            "hub_mtime_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(mtime)), "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


def default_run(host, cmd, data=None):
    """ssh HOST CMD with DATA on stdin -> (rc, stdout bytes)"""
    p = subprocess.run(["ssh", "-n" if data is None else "-T", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", host, cmd],
                       input=data, capture_output=True, timeout=60)
    return p.returncode, p.stdout


def push_one(host, data, meta, run=default_run, dry=False):
    """-> ("ok" | "tamper" | "error", note).  A tampered or corrupt host snapshot is reported and still replaced."""
    rc, cur = run(host, "cat %s 2>/dev/null; true" % FILE)
    rc2, cm = run(host, "cat %s 2>/dev/null; true" % META)
    if rc or rc2:
        return "error", "ssh failed (rc %s/%s)" % (rc, rc2)
    status, note = "ok", ""
    if cur:
        try:
            want = json.loads(cm.decode())["sha256"]
        except (ValueError, KeyError):
            want = None
        if want != sha(cur):
            status, note = "tamper", "host snapshot sha256 %s is not the %s its meta names" % (sha(cur)[:12], (want or "unreadable meta")[:12])
    if dry:
        return status, note + " (dry run: nothing written)"
    # data first, meta last: a reader that sees the new meta sees the new data; a crash between the two leaves a pair that does not verify (held)
    for name, body in ((FILE, data), (META, (json.dumps(meta, indent=1) + "\n").encode())):
        tmp = "%s.new.%d" % (name, os.getpid())
        r, _ = run(host, "mkdir -p %s && cat > %s && mv -T %s %s" % (DIR, tmp, tmp, name), body)
        if r:
            return "error", "write %s failed (rc %s)" % (name, r)
    return status, note


def push(hosts, ledger=LEDGER, run=default_run, dry=False, out=sys.stdout):
    try:
        data, mt = open(ledger, "rb").read(), os.stat(ledger).st_mtime
    except OSError as exc:
        print("m11_ledger_push: cannot read the hub ledger %s (%s): nothing pushed" % (ledger, exc), file=out)
        return 2
    meta, bad = meta_for(data, mt), 0
    for h in hosts:
        st, note = push_one(h, data, meta, run, dry)
        print("%s %s %s %s" % ("TAMPER" if st == "tamper" else "ERROR" if st == "error" else "ok", h, meta["sha256"][:12], note), file=out)
        bad += st != "ok"
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("push",))
    ap.add_argument("--hosts", default=",".join(HOSTS))
    ap.add_argument("--ledger", default=LEDGER)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    hosts = [h for h in a.hosts.split(",") if h]
    if any(not h.replace("-", "").replace(".", "").isalnum() for h in hosts):
        print("bad host name", file=sys.stderr)
        return 2
    return push(hosts, a.ledger, dry=a.dry_run)


if __name__ == "__main__":
    sys.exit(main())
