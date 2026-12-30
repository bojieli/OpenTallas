#!/usr/bin/env python3
"""col_route_gate: no S81 column sign-off without a route check of the database that is signed (COL4PG-FIX 12-30).

col4pg.sh edits the routed database after routing (dropshort3.sh takes out / replaces V5.M6 supply vias).  Its old tail wrote a
router receipt for the EDITED bytes from the report written BEFORE the edit, so signoff.py read BOUND-RECEIPT, DRC 0, without any
measurement; the `route_bind.py check` it ran afterwards only had its exit code printed (pvc6132d1e c834d856f173: signed DRC 0,
check refuses router-rewired; 20 of 21 logs: base-sha-mismatch, nothing checked).  Here the only receipt is the one
`route_bind.py check` writes itself, and every other outcome is a STOP (exit 6).

  preflight  before any routing: the counted base database the check compares obstructions with, and the job's memory
  check      route_bind.py check of the edited database; passes only on `ROUTE_BIND OK sha <this db> drc 0`
  record     after sign-off: signoff.json is bound to exactly these bytes by that receipt, DRC 0
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

STOP = 6
BOUND = ("BOUND-RECEIPT", "BOUND-IDENTICAL")


class Stop(Exception):
    pass


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def preflight(a):
    """-> the route_bind base arguments, written to --args-out.  The counted sha is NAMED by the work folder (counted.sha, tally
    col 9), never computed from a base at hand; a candidate is only used when its bytes hash to it."""
    sys.path.insert(0, a.die_plan)
    import route_bind as RB
    import route_bind_need as RBN
    args, largest = [], 0
    cands = [Path(c) for c in a.candidate if c and Path(c).is_file()]
    if a.no_base:
        if not cands:
            raise Stop("no database to size the route check by: %s" % " ".join(a.candidate))
        largest = max(c.stat().st_size for c in cands)
    else:
        try:
            want = Path(a.counted_sha_file).read_text().split()[0].lower()
        except (OSError, IndexError):
            raise Stop("no counted database sha in %s: the routed column holds design obstructions, so route_bind check refuses "
                       "without the counted base; write the counted record's sha there (tally col 9), or set NOBASE=1 for a "
                       "database without obstructions" % a.counted_sha_file)
        if not re.fullmatch(r"[0-9a-f]{64}", want):
            raise Stop("%s does not hold a 64-hex sha256: %r" % (a.counted_sha_file, want[:80]))
        base = next((c for c in cands if sha256(c) == want), None)
        if base is None:
            raise Stop("no database hashes to the counted sha %s (tried %s): set CBASE to the counted database"
                       % (want[:12], " ".join(map(str, cands)) or "nothing"))
        args = ["--base-odb", str(base.resolve()), "--base-sha256", want]
        largest = max(c.stat().st_size for c in cands)
    need, have = RBN.demand_gb(largest), RB.mem_cap_gb()
    if have < need:
        raise Stop("the job is admitted with %d GB, route_bind check of a %d MB database needs %d GB: submit with ot-run --mem %d "
                   "or more (route peak or check, whichever is larger)" % (have, largest // 10 ** 6, need, need))
    Path(a.args_out).write_text("\n".join(args) + "\n" if args else "")
    print("C3 GATE preflight ok: check needs %d GB of %d, base %s" % (need, have, args[1] if args else "none (NOBASE)"))


def check(a):
    """route_bind.py check of --odb; its own receipt is the only one.  Anything but `OK sha <odb> drc 0` with exit 0 stops."""
    odb = Path(a.odb)
    sha = sha256(odb)
    extra = Path(a.args_file).read_text().split("\n") if a.args_file else []
    cmd = [sys.executable, "-I", str(Path(a.die_plan) / "route_bind.py"), "check", "--odb", str(odb), "--image", a.image,
           "--docker", a.docker] + [x for x in extra if x]
    q = subprocess.run(cmd, capture_output=True, text=True)
    text = q.stdout + q.stderr
    Path(a.log).write_text(text)
    ok = re.findall(r"^ROUTE_BIND OK sha ([0-9a-f]{12}) drc (\d+) .*$", q.stdout, re.M)
    last = next((ln for ln in reversed(text.strip().splitlines()) if ln.startswith("ROUTE_BIND ")),
                (text.strip().splitlines() or ["no output"])[-1])
    if q.returncode or not ok:
        raise Stop("route check of the edited database %s did not pass (rc %d): %s [log %s]" % (sha[:12], q.returncode, last[:600], a.log))
    if ok[-1][0] != sha[:12] or sha256(odb) != sha:
        raise Stop("route check receipt names %s, the database to sign is %s" % (ok[-1][0], sha[:12]))
    if int(ok[-1][1]):
        raise Stop("route check of the edited database %s counts %s DRC marker(s) [log %s]" % (sha[:12], ok[-1][1], a.log))
    print("C3 GATE check ok: " + last)


def record(a):
    sha = sha256(a.odb)
    try:
        b = json.loads(Path(a.signoff).read_text())["route"]["binding"]
        state, got, drc = b["state"], b["odb_sha256"], b["drc"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise Stop("%s holds no route binding (%s): do not count" % (a.signoff, type(e).__name__))
    if got != sha or state not in BOUND or drc != 0:
        raise Stop("sign-off binding is state %s drc %s sha %s, wanted %s drc 0 of %s: do not count"
                   % (state, drc, str(got)[:12], "/".join(BOUND), sha[:12]))
    print("C3 GATE record ok: %s drc 0 sha %s" % (state, sha[:12]))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("preflight")
    p.add_argument("--die-plan", required=True)
    p.add_argument("--counted-sha-file", required=True)
    p.add_argument("--candidate", action="append", default=[])
    p.add_argument("--no-base", action="store_true")
    p.add_argument("--args-out", required=True)
    c = sub.add_parser("check")
    c.add_argument("--die-plan", required=True)
    c.add_argument("--odb", required=True)
    c.add_argument("--image", required=True)
    c.add_argument("--docker", default="docker")
    c.add_argument("--args-file")
    c.add_argument("--log", required=True)
    r = sub.add_parser("record")
    r.add_argument("--odb", required=True)
    r.add_argument("--signoff", required=True)
    a = ap.parse_args(argv)
    try:
        {"preflight": preflight, "check": check, "record": record}[a.cmd](a)
    except Stop as e:
        print("C3 STOP %s" % " ".join(str(e).split()), flush=True)
        return STOP
    except Exception as e:  # noqa: BLE001 - a gate that crashes must not let the sign-off run
        print("C3 STOP gate %s failed: %s: %s" % (a.cmd, type(e).__name__, str(e)[:300]), flush=True)
        return STOP
    return 0


if __name__ == "__main__":
    sys.exit(main())
