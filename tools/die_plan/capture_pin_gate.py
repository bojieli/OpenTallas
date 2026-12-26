"""Pre-bind plan check (warns; OT_CAPTURE_PIN_STOP=1 makes it refuse): the capture registers of a source-forwarded input (its clock-landing ring band) sit beside the input's pins.

Hop = the farthest pin of the bus's port window -> the nearest point of the band rect (Manhattan).  Limit OT_CAPTURE_PIN_MAX_UM,
default 200 um (COORD 12-26).  No register lies between the pin and the ring, so this hop is pure wire on every bit.
QC su_c 12-26: the rows kept x_su_l1_p1_i's band up to 396 um from its pins; after placement 1,324 TT ends failed on it (worst -217 ps),
seen only then, because band_reach.py (far corner, 402.84 um) is report-only.  The far corner cannot separate a wide band beside its pins
from a band far away from them; the near edge can.

Same scope as ft_leg_gate: the type(s) a bind builds (bind.py --types / OT_BIND_ONLY_TYPES) are named band by band; every other type is only
reported in one summary line.  COORD 12-26: a long wire costs timing, it does not make the logic wrong, so the bind goes on with a loud warning.
Only OT_CAPTURE_PIN_STOP=1 refuses.  bind_check() is the one call for bind.py: nothing that goes wrong in here ends a bind without that setting.  A bus window comes from the type, else from the die port (path given); a band
with neither is listed as not judged, never silently passed.  Bands with several rects
(rects_um) are judged on each rect, because every rect holds bits.  monitor_* bands have no pins and are skipped.
"""
import math
import os

from ft_leg_gate import resolve_targets  # noqa: F401 - bind.py uses one target rule for both gates

DEFAULT_LIMIT_UM = 200.0
ENV_LIMIT = "OT_CAPTURE_PIN_MAX_UM"
ENV_STOP = "OT_CAPTURE_PIN_STOP"


class CapturePinError(ValueError):
    pass


def limit_um(environ=None):
    """(limit, source); unset or empty = default; not a positive finite number -> CapturePinError"""
    v = (os.environ if environ is None else environ).get(ENV_LIMIT)
    if v is None or v.strip() == "":
        return DEFAULT_LIMIT_UM, "default"
    try:
        x = float(v)
    except ValueError:
        x = math.nan
    if not math.isfinite(x) or x <= 0:
        raise CapturePinError("%s=%r is not a positive number of um" % (ENV_LIMIT, v))
    return x, "env %s=%s" % (ENV_LIMIT, v)


def with_port_windows(plan, path):
    """(plan copy with the windows that only the die ports or slots declare, notes); a fill that cannot run is a note, never a failure"""
    import copy

    import clock_landing_plan as L
    plan, notes = copy.deepcopy(plan), []
    table = {"ports": [{"port": p["id"]} for p in (plan.get("ports") or []) if isinstance(p, dict) and "id" in p]}
    for name, fill in (("slot", lambda: L._fill_ft_windows(plan, str(path))), ("port", lambda: L._fill_port_windows(plan, str(path), table))):
        try:
            fill()
        except Exception as exc:       # noqa: BLE001 - optional enrichment; the bands it would have opened are listed as not judged
            notes.append("%s window fill did not run (%s: %s)" % (name, type(exc).__name__, str(exc)[:80]))
    return plan, notes


def bus_window(ty, bus):
    """(face, window_um) of a bus or feed-through input on its type, or None when neither type nor die port declares it"""
    g = (ty.get("_cland_geom") or {}).get(bus)
    if g and g.get("window_um") and g.get("face"):
        return g["face"], g["window_um"]
    for b in ty.get("buses") or []:
        if b.get("name") == bus and b.get("window_um") and b.get("face"):
            return b["face"], b["window_um"]
    for s in ty.get("ft_slots") or []:
        if "%s_i" % s.get("name") == bus and s.get("in_window_um") and s.get("in_face"):
            return s["in_face"], s["in_window_um"]
    return None


def near_hop(rect, face, window, outline):
    """farthest window end -> nearest point of the rect, Manhattan"""
    w, h = outline
    x0, y0, x1, y1 = rect
    hops = []
    for a in window:
        px, py = {"N": (a, h), "S": (a, 0.0), "E": (w, a), "W": (0.0, a)}[face]
        hops.append(max(x0 - px, px - x1, 0.0) + max(y0 - py, py - y1, 0.0))
    return max(hops)


def scan(plan, limit):
    """-> (judged, over {type: [(band, hop)]}, unjudged [(type, band, kind, why)]); kind 'malformed' or 'no-window'"""
    judged, over, unjudged = 0, {}, []
    types = plan.get("partition_types") if isinstance(plan, dict) else None
    if not isinstance(types, dict):
        return judged, over, [("<plan>", None, "malformed", "partition_types is %s, not an object" % type(types).__name__)]
    for tn, ty in types.items():
        try:
            bands = (((ty.get("clock") or {}).get("landing_contract")) or {}).get("bands") or {}
            items = list(bands.items())
        except Exception as exc:       # noqa: BLE001 - a malformed plan is a named finding, never a traceback
            unjudged.append((tn, None, "malformed", "%s: %s" % (type(exc).__name__, str(exc)[:80])))
            continue
        for bn, b in items:
            if bn.startswith("monitor_"):
                continue
            try:
                rects = b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else [])
                if not rects:
                    continue
                win = bus_window(ty, bn)
                if win is None:
                    unjudged.append((tn, bn, "no-window", "neither the type nor a die port declares a pin window for this input"))
                    continue
                hop = max(near_hop(r, win[0], win[1], ty["outline_um"]) for r in rects)
            except Exception as exc:   # noqa: BLE001 - ditto
                unjudged.append((tn, bn, "malformed", "%s: %s" % (type(exc).__name__, str(exc)[:80])))
                continue
            judged += 1
            if hop > limit:
                over.setdefault(tn, []).append((bn, hop))
    return judged, over, unjudged


def check(plan, targets=None, environ=None, log=print, path=None):
    """A target type with a band over the limit, or one that cannot be read, raises CapturePinError; other types: one summary line."""
    targets = set(targets or ())
    try:
        lim, src = limit_um(environ)
    except CapturePinError as exc:
        if targets:
            raise
        log("capture_pin_gate: WARNING %s; using the default %g um" % (exc, DEFAULT_LIMIT_UM))
        lim, src = DEFAULT_LIMIT_UM, "default; bad %s ignored" % ENV_LIMIT
    if path is not None and isinstance(plan, dict):
        plan, notes = with_port_windows(plan, path)
        for n in notes:
            log("capture_pin_gate: " + n)
    judged, over, unjudged = scan(plan, lim)
    log("capture_pin_gate: pin to capture band limit %g um (%s); %d band(s) judged; target type(s): %s"
        % (lim, src, judged, ", ".join(sorted(targets)) or "none (report only)"))
    others = sorted(t for t in over if t not in targets)
    if others:
        log("capture_pin_gate: %d other type(s) with capture bands > %g um from their pins (report only, %d band(s)): %s"
            % (len(others), lim, sum(len(over[t]) for t in others),
               ", ".join("%s (worst %.0f)" % (t, max(h for _, h in over[t])) for t in others)))
    msgs, quiet = [], 0
    for t, b, kind, why in unjudged:
        line = "type %s%s: %s" % (t, " band %s" % b if b else "", why)
        if kind == "malformed" and targets and t in targets | {"<plan>"}:
            msgs.append("cannot judge " + line)
        elif t in targets or kind == "malformed":
            log("capture_pin_gate: cannot judge (%s) %s" % (kind, line))
        else:
            quiet += 1
    if quiet:
        log("capture_pin_gate: %d band(s) of other types not judged (no pin window known)" % quiet)
    msgs += ["type %s band %s: farthest pin to capture band %.1f um > limit %g um (%s)" % (t, b, h, lim, src)
             for t in sorted(targets) for b, h in over.get(t, [])]
    if msgs:
        raise CapturePinError("capture_pin_gate FAILED (%d):\n  %s\nrepair: move the band beside its pins in the row (rect_um), with the "
                              "reader-start stages of that input" % (len(msgs), "\n  ".join(msgs)))


def bind_check(plan, req, path=None, environ=None, log=print):
    """-> True when the bind must refuse: only with OT_CAPTURE_PIN_STOP=1 and a finding or a check that could not run."""
    env = os.environ if environ is None else environ
    stop = env.get(ENV_STOP, "").strip() == "1"
    try:
        targets = resolve_targets((plan.get("partition_types") if isinstance(plan, dict) else None) or {}, req)
        try:
            check(plan, targets, environ=env, log=log, path=path)
            return False
        except CapturePinError as exc:
            why = str(exc)
            if not stop and ENV_LIMIT in why and "FAILED" not in why:      # an unreadable limit must not hide the bands: judge with the default
                log("bind: WARNING: capture_pin_gate: " + why + "; using the default %g um" % DEFAULT_LIMIT_UM)
                try:
                    check(plan, targets, environ={}, log=log, path=path)
                    return False
                except CapturePinError as exc2:
                    why = str(exc2)
    except Exception as exc:       # noqa: BLE001 - a defect of this check is a named warning, never the end of a bind
        why = "capture_pin_gate could not judge the plan: %s: %s" % (type(exc).__name__, str(exc)[:200])
    if stop:
        log("bind: REFUSED: " + why)
        return True
    log("bind: WARNING: " + why + "\nbind: goes on (%s=1 would refuse)" % ENV_STOP)
    return False
