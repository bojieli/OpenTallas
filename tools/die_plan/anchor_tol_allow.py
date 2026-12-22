"""ANCHOR-TOL-ALLOW 12-22 (COORD ruling A1, PLAN-GROWTH-2: the real gate for t1_rs failed on ot_s81sl_kv_leaf__t2, five anchored reset relays with no relay inside tol 300 um).

landing_remap (the gate's LANDREMAP / normalize step) takes the anchor tolerance from the BASE plan and puts the base anchor back afterwards.  `anchor_tol.py set --tol N` writes N into the
CANDIDATE plan's anchor and the bind (reset_anchor.resolve) reads that key, so the two disagreed.  The gate may now read tol_um from the CANDIDATE plan, but ONLY for a (type, tol) pair
listed in a COORD-issued allowlist, lanes/ANCHOR-TOL-ALLOW.tsv, that never leaves the hub:

    type <tab> tol_um <tab> coord_ref ("OWNER MM-DD ...") <tab> plan_sha12 <tab> registered_by <tab> expires

  * tol_um in (0, 600] (600 inclusive), a finite number: the line's tol is the MOST the candidate may ask for;
  * plan_sha12 = the first 12 hex of the sha256 of the CANDIDATE plan FILE (the line is for exactly that plan: another plan, another sha, nothing happens);
  * expires: an epoch (seconds) or an ISO date-time with a time of day, in the future and at most 72 h ahead of NOW (a long-lived line is invalid);
  * any other type keeps the base tolerance; the tolerance never lowers (max with the base); the first valid line of a (type, plan) wins.

WHERE the list is read: only from the hub tree (HUB_ALLOW below, a fixed path that exists on the hub only), or passed in as PARSED ROWS by the gate launcher running on the hub.  The CLI has
no flag and no environment variable that names a list: a lane cannot point the tool at a file it wrote.  On a host with neither, nothing is allowed (the base tolerance stands)."""
import datetime
import math
import os
import re

HUB_ALLOW = "/srv/opentallas-scratch2/claude/hub-coord/lanes/ANCHOR-TOL-ALLOW.tsv"
TOL_CAP_UM = 600.0
MAX_AHEAD_S = 72 * 3600
_REF = re.compile(r"^OWNER \d\d-\d\d\b")
_ISO = re.compile(r"^\d{4}-\d\d-\d\d[T ]\d\d:\d\d(:\d\d(\.\d+)?)?(Z|[+-]\d\d:?\d\d)?$")


def _expiry(v):
    v = (v or "").strip()
    try:
        if _ISO.match(v):
            d = datetime.datetime.fromisoformat(v.replace("Z", "+00:00"))
            if d.tzinfo is None:
                d = d.replace(tzinfo=datetime.timezone.utc)
            return d.timestamp()
        f = float(v)
    except (ValueError, OverflowError):
        return None
    return f if math.isfinite(f) and 1e9 <= f <= 1e11 else None


def parse(lines, now):
    """-> [dict(type, tol_um, plan_sha12, ref, by, expires)] of the valid lines of the allowlist text (an iterable of lines); the first valid line of a (type, plan_sha12) wins"""
    out, seen = [], set()
    for line in lines:
        if line.startswith("#"):
            continue
        f = [x.strip() for x in line.rstrip("\n").split("\t")]
        if len(f) < 6 or not f[0]:
            continue
        try:
            tol = float(f[1])
        except ValueError:
            continue
        exp = _expiry(f[5])
        if not (math.isfinite(tol) and 0 < tol <= TOL_CAP_UM and _REF.match(f[2]) and re.fullmatch(r"[0-9a-f]{12}", f[3]) and len(f[4]) >= 3
                and exp is not None and now < exp <= now + MAX_AHEAD_S):
            continue
        key = (f[0], f[3])
        if key in seen:
            continue
        seen.add(key)
        out.append(dict(type=f[0], tol_um=tol, ref=f[2], plan_sha12=f[3], by=f[4], expires=exp))
    return out


def load_hub(now, path=None):
    """the hub's list, parsed; a missing or unreadable file (every host but the hub) allows nothing"""
    try:
        with open(path or HUB_ALLOW) as fh:
            return parse(fh, now)
    except OSError:
        return []


def effective_tol(tn, base_tol, cand_tol, plan_sha12, allow):
    """-> (tol, note): the tolerance the gate uses for type tn.  base_tol = the base plan's (or the caller's); cand_tol = the CANDIDATE plan's own anchor tol_um (0 / None = none written);
    only an allowlisted (type, tol, plan sha12) pair raises it, never above the line's tol or 600, never below base_tol"""
    base = float(base_tol or 0)
    try:
        cand = float(cand_tol or 0)
    except (TypeError, ValueError):
        return base_tol, ""
    if not (math.isfinite(cand) and cand > base and cand <= TOL_CAP_UM and plan_sha12 and allow):
        return base_tol, ""
    for row in allow:
        if row["type"] == tn and row["plan_sha12"] == plan_sha12 and cand <= row["tol_um"]:
            return cand, "anchor tol %g -> %g um (ANCHOR-TOL-ALLOW %s by %s, plan %s, line tol %g)" % (base, cand, row["ref"], row["by"], plan_sha12, row["tol_um"])
    return base_tol, ""
