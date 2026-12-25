#!/usr/bin/env python3
"""ANCHOR-TOL-ALLOW (COORD ruling A1, 12-22): the gate may honour a RAISED reset_tree_anchor tol_um carried by the CANDIDATE plan
only for (type, tol) pairs COORD issued on the HUB, in lanes/ANCHOR-TOL-ALLOW.tsv (modelled on PLATEAU-ALLOW-REFS: the hub judges
against its own list; a lane cannot issue its own allowance).

Line (tab separated, '#' comments): type  tol_um  coord_ref  plan_sha12  registered_by  expires_utc
  tol_um <= 600 (inclusive); plan_sha12 = first 12 hex of the sha256 of the candidate plan FILE the gate normalizes (the file after the
  rows applied, before normalize; the ROW-GATE line 'plan=<sha12>' of that run); expires_utc = YYYY-MM-DDTHH:MM:SSZ, in the future,
  at most 72 h ahead.  Any malformed / expired / far-future / other-type / other-sha line has no effect (fail closed).

Authority: the file is read ONLY from the hub's own COORD path (directly when this host is the hub, else `ssh HUB cat`).  There is no
env var, plan field, kit file or argument that names another source: every lane-writable input (the plan, its anchor, a lane lanes/
copy, ~/coord on a build host, the environment) is ignored.  The plan sha12 binds the line to one candidate plan: a lane that edits
the plan after COORD issued the line changes the sha12 and loses the allowance.

Effective tol of an allowed type = the candidate's recorded tol (it must be <= the line's tol), never below the base plan's tol.
"""
import hashlib
import json
import os
import pwd
import re
import socket
import stat
import subprocess
import sys
import time

REL = "lanes/ANCHOR-TOL-ALLOW.tsv"
FIELDS = ("type", "tol_um", "coord_ref", "plan_sha12", "registered_by", "expires_utc")
TOL_CAP = 600.0
MAX_AHEAD_S = 72 * 3600
MAX_BYTES = 1 << 20
# TRUST NOTE (COORD 12-22): this guard protects against a lane's own mistake (a variable, a plan field, a local copy naming another authority).  It does not
# defend against a hostile lane: the ssh alias "intel2" resolves through the caller's own ssh config and is trusted.
HUB = "intel2"                       # ssh alias of the hub: a constant (a caller must not choose the authority)
HUB_HOSTNAMES = ("intel2", "tolerant-swine")   # what socket.gethostname() answers on the hub itself
KEY = "reset_tree_anchor"


def _utc(text):
    import calendar
    return calendar.timegm(time.strptime(str(text), "%Y-%m-%dT%H:%M:%SZ"))


def sha12_file(path):
    try:
        return hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]
    except OSError:
        return None


def parse(text, now=None):
    """-> [dict] of the well-formed, unexpired lines (expiry within 72 h ahead).  Never raises."""
    now = time.time() if now is None else now
    out = []
    for ln in str(text or "").splitlines():
        f = [x.strip() for x in ln.split("\t")]
        if len(f) < len(FIELDS) or not f[0] or f[0].startswith("#"):
            continue
        try:
            d = dict(zip(FIELDS, f))
            tol = float(d["tol_um"])
            exp = _utc(d["expires_utc"])
            if not (0 < tol <= TOL_CAP) or not re.fullmatch(r"[0-9a-f]{12}", d["plan_sha12"]):
                continue
            if not (now < exp <= now + MAX_AHEAD_S) or not d["coord_ref"] or not d["registered_by"]:
                continue
            d["tol_um"] = tol
            out.append(d)
        except (ValueError, OverflowError):
            continue
    return out


def _read_hub_local(coord=None):
    # the hub's own coord dir: the home comes from the password database only (a lane controls its process state)
    base = coord if coord is not None else os.path.join(pwd.getpwuid(os.getuid()).pw_dir, "coord")
    p = os.path.join(base, REL)
    fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    try:
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode) or st.st_uid != os.getuid():
            return None
        data = os.read(fd, MAX_BYTES + 1)
        return data.decode(errors="replace") if len(data) <= MAX_BYTES else None
    finally:
        os.close(fd)


def _fetch(hub, hub_hosts, host, coord, run):
    try:
        if host.split(".")[0] in hub_hosts:
            return _read_hub_local(coord)
        r = run(["timeout", "40", "ssh", "-o", "ConnectTimeout=20", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", hub,
                 "cat ~/coord/" + REL], capture_output=True, text=True, timeout=60)
        return r.stdout if r.returncode == 0 and len(r.stdout) <= MAX_BYTES else None
    except (OSError, subprocess.SubprocessError):
        return None


def fetch():
    """-> text of the HUB's list, or None (no list = no allowance).  On the hub: its own file; elsewhere ssh to the hub (read only).
    No parameter and no process-state input: the authority (hub name, hub host names, path) is fixed in this module."""
    return _fetch(HUB, HUB_HOSTNAMES, socket.gethostname(), None, subprocess.run)


def _anchor(t):
    return ((t or {}).get("clock") or {}).get(KEY) or {}


def candidate_raises(base_raw, cand_raw):
    """{type: candidate tol} for the anchored types whose candidate tol is above the base plan's (the only ones an allowance can touch)"""
    out = {}
    for tn, t in (cand_raw.get("partition_types") or {}).items():
        a, b = _anchor(t), _anchor((base_raw.get("partition_types") or {}).get(tn))
        try:
            ct, bt = float(a.get("tol_um") or 0), float(b.get("tol_um") or 0)
        except (TypeError, ValueError):
            continue
        if a and ct > bt:
            out[tn] = ct
    return out


def allowed_tols(lines, raises, plan_sha12, now=None):
    """-> {type: tol} the candidate may use: a valid line for the type with this plan sha12 and a tol >= the candidate's recorded one.
    LINES: parse() output."""
    now = time.time() if now is None else now
    out = {}
    for tn, ct in raises.items():
        for d in lines:
            if d["type"] == tn and d["plan_sha12"] == plan_sha12 and ct <= d["tol_um"] <= TOL_CAP and now < _utc(d["expires_utc"]) <= now + MAX_AHEAD_S:
                out[tn] = ct
                break
    return out


def for_plan(base_raw, cand_raw, plan_path, text=None, now=None, fetch_fn=None):
    """-> ({type: effective tol}, {type: why-not}) for the candidate plan at PLAN_PATH.  Reads the hub only when the candidate raises a
    tol at all.  TEXT / FETCH_FN are for tests; production passes neither."""
    raises = candidate_raises(base_raw, cand_raw)
    if not raises:
        return {}, {}
    if text is None:
        text = (fetch_fn or fetch)()
    ok = allowed_tols(parse(text, now), raises, sha12_file(plan_path) if plan_path else None, now)
    return ok, {tn: f"tol {ct:g} not issued by COORD for this plan sha12 in {REL}" for tn, ct in raises.items() if tn not in ok}


if __name__ == "__main__":
    print(json.dumps(parse(fetch()), indent=1), file=sys.stdout)
