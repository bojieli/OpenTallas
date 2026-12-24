"""Pre-bind PLAN GATE: feed-through (ft) slot legs of UNROUTED types must not exceed OT_FT_LEG_MAX_UM (default 405 um).

Leg = window centre of the in face -> each station (regs_um, type frame) -> window centre of the out face, Manhattan.
Ported from S81-OUTLINE-FIT ftscan.py (epyc7 .../DIE-S81/joint/P2/helperA/proof2/ftscan.py) and ftscan_type.py (epyc8
.../S81-OUTLINE-FIT/ftscan/).  Repair tool for a failing slot: respace_ft.py, hub ~/coord/lanes/evidence/RECIPES/respace_ft/respace_ft.py
(not part of this repo).

!!! STALE-LIST WARNING !!!  UNROUTED_PATTERNS is a hand-copied snapshot of windows_rederive.is_unrouted (epyc7
.../DIE-S81/joint/P2/windows/windows_rederive.py, 12-24).  It does NOT follow the routing state of the die: when a type is
routed (or a new type is left unrouted) this list must be edited by hand.  That is why the gate is COMPLETE: a type with
ft slots that matches neither UNROUTED_PATTERNS nor ROUTED_PATTERNS FAILS the gate instead of being silently skipped.
ROUTED_PATTERNS is derived from the type names of plans in this repo and is NOT the real routed set: COORD must confirm it.
"""
import os
import re

DEFAULT_LIMIT_UM = 405.0
ENV_LIMIT = "OT_FT_LEG_MAX_UM"
REPAIR_TOOL = "~/coord/lanes/evidence/RECIPES/respace_ft/respace_ft.py (hub)"

UNROUTED_PATTERNS = (
    r"col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97.*",
    r"col_h10_r0_p1__t1__cl911743eb.*",
    r"dsdv_slice_c1x_C__t(3|4|5|7|8|9|10)",
    r"dsdv_slice_c3x_C__t1", r"dsdv_slice_iq_C__t1", r"dsdv_slice_kv512_C__t1", r"ot_s81sl_kv_leaf__t2",
    r"dsdv_slice_lepe_mu_.*", r"dsdv_slice_lepw_mu_.*",
    r"svc_hi_dsdv_svc_pvso_entry__t1", r"svc_hi_dsdv_svc_pvso_entry__t1_rs",
    r"svc_hi_dsdv_svc_pvso_entry__t2", r"svc_hi_dsdv_svc_pvso_entry__t2_rs",
    r"svc_hi_dsdv_svc_rs__(t1|t3|t4_att|t5|t5_att|t6|t6_rs)",
    r"svc_lo_dsdv_svc_rs__t[1-7]", r"svc_lo_dsdv_svc_rs_w__t1",
)
# derived from partition_types of plan JSONs in the repo that carry ft_slots (examples/, pinface_derive/); TO BE CONFIRMED BY COORD
ROUTED_PATTERNS = (
    r"sle_su_l[01]__cl[0-9a-f]+", r"slw_su_l[01]__cl[0-9a-f]+",   # pinface_derive/su_*_delta.json
    r"tf", r"fa", r"mid",                                         # examples/ tiny plans
)
_U = [re.compile(p) for p in UNROUTED_PATTERNS]
_R = [re.compile(p) for p in ROUTED_PATTERNS]


def is_unrouted(t):
    return any(r.fullmatch(t) for r in _U)


def is_routed(t):
    return any(r.fullmatch(t) for r in _R)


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


def scan(plan, limit):
    """(violations, unclassified, unrouted_checked) -- every type used by a partition that has a slot with stations"""
    T = plan.get("partition_types") or {}
    used = {p.get("type") for p in plan.get("partitions", [])}
    viol, unclassified, checked = [], [], []
    for t, ty in T.items():
        if t not in used:
            continue
        slots = [s for s in ty.get("ft_slots", []) if s.get("regs_um") and s.get("in_window_um") and s.get("out_window_um")]
        if not slots:
            continue
        u, r = is_unrouted(t), is_routed(t)
        if u and r:
            unclassified.append((t, "is on BOTH the unrouted and the routed list of ft_unrouted.py"))
        elif not u and not r:
            unclassified.append((t, "is neither on the unrouted nor on the routed list of ft_unrouted.py"))
        if not u:
            continue
        checked.append(t)
        for s in slots:
            legs = slot_legs(ty, s)
            m = max(legs)
            if m > limit:
                i = legs.index(m)
                where = "in->s0" if i == 0 else ("sN->out" if i == len(legs) - 1 else "s%d->s%d" % (i - 1, i))
                viol.append((t, s.get("name"), m, where))
    return viol, unclassified, checked


def check(plan, environ=None, log=print):
    """raise SystemExit naming type, slot, leg length and limit; log the limit (+ source) and the exact unrouted type names checked"""
    lim, src = limit_um(environ)
    viol, unclassified, checked = scan(plan, lim)
    log("ft_unrouted: leg limit %g um (%s); unrouted types checked (%d): %s" % (lim, src, len(checked), ", ".join(sorted(checked)) or "none"))
    msgs = ["type %s %s" % (t, why) for t, why in unclassified]
    msgs += ["type %s slot %s: ft leg %s %.3f um > limit %g um (%s)" % (t, n, wh, m, lim, src) for t, n, m, wh in viol]
    if msgs:
        raise SystemExit("ft_unrouted plan gate FAILED (%d):\n  %s\nrepair: %s" % (len(msgs), "\n  ".join(msgs), REPAIR_TOOL))
