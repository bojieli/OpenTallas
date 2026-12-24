"""Pre-bind PLAN GATE: feed-through (ft) slot legs of the TARGET type of a bind must not exceed OT_FT_LEG_MAX_UM (default 405 um).

Leg = window centre of the in face -> each station (regs_um, type frame) -> window centre of the out face, Manhattan.
Ported from S81-OUTLINE-FIT ftscan.py / ftscan_type.py.  Repair tool for a failing slot: respace_ft.py, hub
~/coord/lanes/evidence/RECIPES/respace_ft/respace_ft.py (not part of this repo).

COORD 12-24: no routed/unrouted classification.  The type(s) a bind builds (bind.py --types / OT_BIND_ONLY_TYPES) are by
definition not routed: a leg over the limit FAILS the bind.  Every other type with a leg over the limit (and every type of a
die kit, where all types are abstract: write_kit passes no target) is only REPORTED in one summary line, never a failure.
`kit-rtl --type` is intentionally NOT gated by ft_leg_gate (only bind / all via --types).
"""
import fnmatch
import math
import os

DEFAULT_LIMIT_UM = 405.0
ENV_LIMIT = "OT_FT_LEG_MAX_UM"
REPAIR_TOOL = "~/coord/lanes/evidence/RECIPES/respace_ft/respace_ft.py (hub)"

class FtLegError(ValueError):
    pass


def limit_um(environ=None):
    """(limit, source).  Empty OT_FT_LEG_MAX_UM = unset (said in the source text); non-numeric / non-finite / <= 0 -> FtLegError"""
    v = (os.environ if environ is None else environ).get(ENV_LIMIT)
    if v is None:
        return DEFAULT_LIMIT_UM, "default"
    if v.strip() == "":
        return DEFAULT_LIMIT_UM, "default; %s is set but empty: treated as unset" % ENV_LIMIT
    try:
        x = float(v)
    except ValueError:
        x = None
    if x is None or not math.isfinite(x) or x <= 0:
        raise FtLegError("%s=%r is not a positive number of um (unset it for the default %g)" % (ENV_LIMIT, v, DEFAULT_LIMIT_UM))
    return x, "env %s=%s" % (ENV_LIMIT, v)


def _face_point(face, win, w, h):
    c = (win[0] + win[1]) / 2
    return {"N": (c, h), "S": (c, 0.0), "E": (w, c), "W": (0.0, c)}[face]


def _man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def slot_legs(ty, s):
    w, h = ty["outline_um"]
    pts = [_face_point(s["in_face"], s["in_window_um"], w, h)] + [tuple(x) for x in s["regs_um"]] + \
          [_face_point(s["out_face"], s["out_window_um"], w, h)]
    return [_man(a, b) for a, b in zip(pts, pts[1:])]


def resolve_targets(types, req):
    """type names a bind --types / OT_BIND_ONLY_TYPES request (comma list of fnmatch patterns) builds; None/empty = no target"""
    if not req:
        return set()
    pats = [r.strip() for r in (req.split(",") if isinstance(req, str) else req) if r and r.strip()]
    out = set()
    if not isinstance(types, dict):
        raise FtLegError("ft_leg_gate FAILED (1):\n  cannot judge type <plan>: partition_types is %s, not an object (a --types target was requested)"
                         % type(types).__name__)
    for tn, t in types.items():
        keys = {tn, (t.get("split_of") if isinstance(t, dict) else None) or tn, tn.split("__v")[0]}
        if any(fnmatch.fnmatchcase(k, p) for k in keys for p in pats):
            out.add(tn)
    return out


def scan(plan, limit):
    """-> (over, unjudged): over = {type: [(slot, max_leg, where)]} for every slot over the limit; unjudged = [(type, slot, kind, why)]
    kind 'malformed' (the type / slot cannot be read) or 'no-window' (stations but no in/out window: not judged, never a failure).
    A slot without regs_um has no station to judge and is silent."""
    T = plan.get("partition_types") if isinstance(plan, dict) else None
    over, unjudged = {}, []
    if T is None:
        return over, unjudged
    if not isinstance(T, dict):
        return over, [("<plan>", None, "malformed", "partition_types is %s, not an object" % type(T).__name__)]
    for t, ty in T.items():
        if not isinstance(ty, dict):
            unjudged.append((t, None, "malformed", "type is %s, not an object" % type(ty).__name__))
            continue
        slots = ty.get("ft_slots")
        if slots is None:
            continue
        if not isinstance(slots, list):
            unjudged.append((t, None, "malformed", "ft_slots is %s, not a list" % type(slots).__name__))
            continue
        for s in slots:
            name = s.get("name") if isinstance(s, dict) else None
            try:
                if not s.get("regs_um"):
                    continue
                if not (s.get("in_window_um") and s.get("out_window_um")):
                    unjudged.append((t, name, "no-window", "has stations but no in/out window: leg not judged"))
                    continue
                legs = slot_legs(ty, s)
            except Exception as exc:       # noqa: BLE001 - a malformed plan is a named finding, never a traceback
                unjudged.append((t, name, "malformed", "%s: %s" % (type(exc).__name__, str(exc)[:80])))
                continue
            m = max(legs)
            if m > limit:
                i = legs.index(m)
                where = "in->s0" if i == 0 else ("sN->out" if i == len(legs) - 1 else "s%d->s%d" % (i - 1, i))
                over.setdefault(t, []).append((name, m, where))
    return over, unjudged


def check(plan, targets=None, environ=None, log=print):
    """targets: type names this run builds (bind --types).  A target with a leg over the limit, a malformed type/slot, or a bad
    OT_FT_LEG_MAX_UM raises FtLegError naming it.  Other types: one summary line (count + names), never a failure.  No targets =
    report only: nothing raises (a bad limit or a malformed plan is a 'cannot judge' warning line, the default limit is used)."""
    targets = set(targets or ())
    try:
        lim, src = limit_um(environ)
    except FtLegError as exc:
        if targets:
            raise
        log("ft_leg_gate: WARNING %s; using the default %g um" % (exc, DEFAULT_LIMIT_UM))
        lim, src = DEFAULT_LIMIT_UM, "default; bad %s ignored" % ENV_LIMIT
    over, unjudged = scan(plan, lim)
    others = sorted(t for t in over if t not in targets)
    log("ft_leg_gate: leg limit %g um (%s); target type(s): %s" % (lim, src, ", ".join(sorted(targets)) or "none (report only)"))
    if others:
        log("ft_leg_gate: %d other type(s) with ft legs > %g um (report only, %d slot(s)): %s"
            % (len(others), lim, sum(len(over[t]) for t in others), ", ".join(others)))
    msgs = []
    for t, n, kind, why in unjudged:
        line = "type %s%s: %s" % (t, " slot %s" % n if n else "", why)
        if kind == "malformed" and (t in targets or t == "<plan>" and targets):
            msgs.append("cannot judge " + line)
        else:
            log("ft_leg_gate: cannot judge (%s) %s" % (kind, line))
    msgs += ["type %s slot %s: ft leg %s %.3f um > limit %g um (%s)" % (t, n, wh, m, lim, src)
             for t in sorted(targets) for n, m, wh in over.get(t, [])]
    if msgs:
        raise FtLegError("ft_leg_gate FAILED (%d):\n  %s\nrepair: %s" % (len(msgs), "\n  ".join(msgs), REPAIR_TOOL))
    return over
