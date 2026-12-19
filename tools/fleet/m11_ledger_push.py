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

FORGERY, honestly.  All lanes on a host run as one uid: a lane with a shell can edit the snapshot AND its meta, so this is NOT an access control.  Limits of what
a forger gets: (1) the hold uses the hub-path ledger only on the hub itself (hostname); a file a lane puts at ~/coord/lanes/ on a build host is ignored and the next
push reports it; (2) a snapshot grants BOUND rows only (never by unit name): a bound row admits the one kit dir it names, and postgen also needs that kit's current
macro_place sha256; (3) a provisional row's expiry is capped by the READER at 48 h + 5 min from now, so a forged expires=2099 is refused; (4) a forged FULL row (no
expiry) for the forger's own kit dir is possible.  The control is DETECTIVE: every push compares the host's snapshot with the sha256 its own meta names and reports
`TAMPER <host>` before replacing it; `check` lists hosts whose snapshot does not verify (a dead timer shows as STALE within 2 h).  A file+meta edited together is
invisible to the push.  Exit codes: 1 a tamper, 3 only errors (unreachable host, failed write), 2 no hub ledger; one failing or hung host never stops the others.

    m11_ledger_push.py push [--hosts H,H] [--ledger FILE] [--dry-run]       (hub only; exit 1 tamper, 3 only errors, 2 no hub ledger)
    m11_ledger_push.py check [--hosts H,H]                                  (read-only: STALE per host whose snapshot does not verify; for fleet-watch)
HOSTNAME CHECK IS SPOOFABLE.  "The hub-path ledger is trusted only on the hub" is a hostname comparison (ot_m12_hold.HUB_HOSTNAME): `unshare -r -u` and `hostname
tolerant-swine` make any host look like the hub to a process, with no privilege.  It stops the accidental / casual case (a stub ~/coord with a copied file), not a lane that
means it.  What a lane that does it gets: a file it writes at the hub path is then READ as the hub ledger, and a row in it with NO bind grants by unit name, i.e.
ANOTHER lane's kit whose path carries that name is admitted at the hold (the snapshot's bound-rows-only filter does not apply to the hub path).  Same effect as
OT_LAYER_PROBE=1 for the forger's own kits, wider for the name grant; the control is detective (the push reports a file at the hub path on any host), not preventive.

A PUSH KILLED BETWEEN ITS TWO RENAMES (data renamed, meta not) leaves a pair that does not verify: the hold refuses (fail closed) until the next push, and that next push
reports `TAMPER <host>` once for it (the host file is not what its meta names), then replaces both; the push after that is clean.  Not made idempotent on purpose: a
pair that does not verify must read as suspect.

Install on the hub (tools/fleet/install_m11_ledger_push.sh does exactly this, dry by default): BOTH m11_ledger_push.py AND ot_m12_hold.py go into ~/.local/lib/ot-m11/
(`check` imports the hold, so the pusher alone fails with ModuleNotFoundError), the two units into ~/.config/systemd/user/, then
`systemctl --user enable --now m11-ledger-push.timer`.  Only after the rt promotion that carries the snapshot reader has reached the hosts."""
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
    """ssh HOST CMD with DATA on stdin -> (rc, stdout bytes); a hung or failing ssh is rc 255 (never an exception: one host must not stop the others)"""
    try:
        p = subprocess.run(["ssh", "-n" if data is None else "-T", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", host, cmd],
                           input=data, capture_output=True, timeout=60)
    except (subprocess.TimeoutExpired, OSError):
        return 255, b""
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
        except (ValueError, KeyError, TypeError, UnicodeDecodeError):
            want = None
        if want != sha(cur):
            status, note = "tamper", ("host snapshot sha256 %s is not the %s its meta names" % (sha(cur)[:12], want[:12]) if want
                                      else "host snapshot sha256 %s has an unreadable meta" % sha(cur)[:12])
    rc3, loc = run(host, "test -e ~/coord/lanes/M10-M11-EXCEPTIONS.tsv && echo present; true")
    if rc3 == 0 and loc.strip() == b"present":
        # a ledger file at the hub path on a build host is a lane's own file: the hold ignores it off the hub (ot_m12_hold.ledger_path); say so
        status, note = "tamper", (note + "; " if note else "") + "a file at ~/coord/lanes/M10-M11-EXCEPTIONS.tsv exists on this host (ignored by the hold, not the hub's)"
    if dry:
        return status, note + " (dry run: nothing written)"
    # both files go to temp names first, then BOTH are renamed in ONE remote command (data, then meta): a push interrupted before the rename leaves the old, matching
    # pair; the window between the two renames is two syscalls in one shell (a reader that sees the new data with the old meta holds, fail closed)
    tag = "%d.%d" % (os.getpid(), time.time_ns() % 10 ** 9)
    tmps = []
    for name, body in ((FILE, data), (META, (json.dumps(meta, indent=1) + "\n").encode())):
        tmp = "%s.new.%s" % (name, tag)
        r, _ = run(host, "mkdir -p %s && cat > %s" % (DIR, tmp), body)
        if r:
            run(host, "rm -f %s" % " ".join("%s.new.%s" % (n, tag) for n in (FILE, META)))
            return "error", "write %s failed (rc %s)" % (name, r)
        tmps.append((tmp, name))
    r, _ = run(host, " && ".join("mv -T %s %s" % t for t in tmps))
    if r:
        run(host, "rm -f %s" % " ".join(t[0] for t in tmps))
        return "error", "rename failed (rc %s)" % r
    return status, note


def push(hosts, ledger=LEDGER, run=default_run, dry=False, out=sys.stdout):
    """-> 0 all ok, 1 a TAMPER on some host, 3 only errors (unreachable / failed write), 2 no hub ledger.  A summary line closes the output."""
    try:
        data, mt = open(ledger, "rb").read(), os.stat(ledger).st_mtime
    except OSError as exc:
        print("m11_ledger_push: cannot read the hub ledger %s (%s): nothing pushed" % (ledger, exc), file=out)
        return 2
    meta, tam, err = meta_for(data, mt), 0, 0
    for h in hosts:
        try:
            st, note = push_one(h, data, meta, run, dry)
        except Exception as exc:                  # one host's failure never stops the others
            st, note = "error", "%s: %s" % (type(exc).__name__, exc)
        print("%s %s %s %s" % ("TAMPER" if st == "tamper" else "ERROR" if st == "error" else "ok", h, meta["sha256"][:12], note), file=out)
        tam += st == "tamper"
        err += st == "error"
    print("SUMMARY hosts=%d tamper=%d error=%d sha256=%s" % (len(hosts), tam, err, meta["sha256"][:12]), file=out)
    return 1 if tam else 3 if err else 0


def check(hosts, run=default_run, out=sys.stdout, now=None):
    """read-only staleness check of every host's snapshot (a dead timer is otherwise silent): -> 0 all verify, 1 otherwise.  Prints `STALE <host> <why>` per host."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import tempfile
    try:
        import ot_m12_hold as H
    except ImportError:
        print("m11_ledger_push check: ot_m12_hold.py must sit beside this file (install both into ~/.local/lib/ot-m11/)", file=out)
        return 4
    bad = 0
    for h in hosts:
        rc, d = run(h, "cat %s 2>/dev/null; true" % FILE)
        rc2, m = run(h, "cat %s 2>/dev/null; true" % META)
        if rc or rc2:
            print("STALE %s ssh failed" % h, file=out)
            bad += 1
            continue
        with tempfile.TemporaryDirectory() as t:
            f, mf = os.path.join(t, "s.tsv"), os.path.join(t, "s.tsv.meta.json")
            open(f, "wb").write(d)
            open(mf, "wb").write(m)
            ok, why = H.snapshot_ok(f, mf, now)
        print("%s %s %s" % ("ok" if ok else "STALE", h, why), file=out)
        bad += not ok
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("push", "check"))
    ap.add_argument("--hosts", default=",".join(HOSTS))
    ap.add_argument("--ledger", default=LEDGER)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    hosts = [h for h in a.hosts.split(",") if h]
    if any(not h.replace("-", "").replace(".", "").isalnum() for h in hosts):
        print("bad host name", file=sys.stderr)
        return 2
    return check(hosts) if a.cmd == "check" else push(hosts, a.ledger, dry=a.dry_run)


if __name__ == "__main__":
    sys.exit(main())
