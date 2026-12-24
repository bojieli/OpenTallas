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
import os

DEFAULT_LIMIT_UM = 405.0
ENV_LIMIT = "OT_FT_LEG_MAX_UM"
REPAIR_TOOL = "~/coord/lanes/evidence/RECIPES/respace_ft/respace_ft.py (hub)"

def limit_um(environ=None):
    v = (os.environ if environ is None else environ).get(ENV_LIMIT)
    return (float(v), "env %s=%s" % (ENV_LIMIT, v)) if v not in (None, "") else (DEFAULT_LIMIT_UM, "default")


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


class FtLegError(ValueError):
    pass


def resolve_targets(types, req):
    """type names a bind --types / OT_BIND_ONLY_TYPES request (comma list of fnmatch patterns) builds; None/empty = no target"""
    if not req:
        return set()
    pats = [r.strip() for r in (req.split(",") if isinstance(req, str) else req) if r and r.strip()]
    out = set()
    for tn, t in types.items():
        keys = {tn, (t or {}).get("split_of") or tn, tn.split("__v")[0]}
        if any(fnmatch.fnmatchcase(k, p) for k in keys for p in pats):
            out.add(tn)
    return out


def scan(plan, limit):
    """{type: [(slot, max_leg, where)]} of every slot over the limit, for every type with ft slots that have stations + windows"""
    T = plan.get("partition_types") or {}
    over = {}
    for t, ty in T.items():
        for s in ty.get("ft_slots", []):
            if not (s.get("regs_um") and s.get("in_window_um") and s.get("out_window_um")):
                continue
            legs = slot_legs(ty, s)
            m = max(legs)
            if m > limit:
                i = legs.index(m)
                where = "in->s0" if i == 0 else ("sN->out" if i == len(legs) - 1 else "s%d->s%d" % (i - 1, i))
                over.setdefault(t, []).append((s.get("name"), m, where))
    return over


def check(plan, targets=None, environ=None, log=print):
    """targets: type names this run builds (bind --types).  A target with a leg over the limit raises FtLegError naming type,
    slot, leg length and limit.  Other types: one summary line (count + names), never a failure.  No targets = report only."""
    lim, src = limit_um(environ)
    over = scan(plan, lim)
    targets = set(targets or ())
    others = sorted(t for t in over if t not in targets)
    log("ft_leg_gate: leg limit %g um (%s); target type(s): %s" % (lim, src, ", ".join(sorted(targets)) or "none (report only)"))
    if others:
        log("ft_leg_gate: %d other type(s) with ft legs > %g um (report only, %d slot(s)): %s"
            % (len(others), lim, sum(len(over[t]) for t in others), ", ".join(others)))
    msgs = ["type %s slot %s: ft leg %s %.3f um > limit %g um (%s)" % (t, n, wh, m, lim, src)
            for t in sorted(targets) for n, m, wh in over.get(t, [])]
    if msgs:
        raise FtLegError("ft_leg_gate FAILED (%d):\n  %s\nrepair: %s" % (len(msgs), "\n  ".join(msgs), REPAIR_TOOL))
    return over
