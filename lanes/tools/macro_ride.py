"""macro_ride.py -- riders follow their macro after a HAND edit of a kit macro_place.tcl (S81-DSDV-XSTREET 12-16).

leaf_refloor.py kit carries riders for refloors made through it; a hand-edited macro_place.tcl bypasses that, and FIRM riders
(reset taps / reset tree nodes / landing collector cells) placed in a street the edit closed end up inside a hard macro.

Given the OLD and NEW macro_place.tcl of one kit, every coordinate pair in the kit's coordinate files is classed:
  ATTACHED  inside the OLD footprint of a moved macro (a tap / pin on the core)        -> moves with that macro
  STRANDED  inside the NEW footprint (+HALO) of a moved macro, and free in the old layout -> moves with that macro (keeps offset)
  other                                                                                  -> unchanged
The same coordinate moves identically in every file, so pin / tap cell / PDN cut / contract records stay matched.  Points on
the die faces are never moved (this step assumes no outline change).  VERIFY: after the move, no point may sit inside a final
macro unless it is attached to it (or it was already inside an unmoved macro before; reported as info).

  python3 -I macro_ride.py KIT OLD_MACRO_TCL [--write | --check]
    --prev-die W,H the outline BEFORE an already-applied outline growth (omit when the outline did not change).  Pass it to
                   the dry run, --write AND --check: origins are judged against the PRE-growth core, destinations against
                   the current core (records that started in the core) or the current die (face / margin records).
    --allow-proportional  accept a proportional street-map placement.  Without it a rider that no rigid ride (and no face
                   ride, under --prev-die) can place free and in bounds FAILS VERIFY instead of getting a guessed spot.
    --check        LIMITATION, read this if you run --check standalone on a kit you did not build: --check does NOT run the
                   per-file BLINDNESS detector (it exits before that pass).  It gates only the PAIRED-RECORD TOTAL, so a
                   kit whose format this parser cannot see in ONE file still reports VERIFY 0 here.  The build order
                   dry-run -> --write -> --check covers it, because the dry run fails first; a bare --check does not.
                   read-only, AFTER --write: pairs every record of the written files with its *.preride original and judges it by
                   where it came from (the transform is NOT idempotent: never run --write twice; a second plain run is NOT a
                   check).  Pass = "VERIFY: ...: 0; new macro overlap/out-of-core: 0" and exit 0.
Also checks the NEW macro_place.tcl itself: pairwise footprint overlaps and footprints outside CORE_AREA, and every record this
step MOVES must land inside the CURRENT DIE_AREA (all three fail VERIFY).
OUTLINE GROWTH: grow the outline first (leaf_refloor's face rule), then run this with --prev-die W,H giving the PRE-growth
outline.  Without it a record anchored to the OLD face is interior to the new outline, so it can be ridden by a macro delta and
land off the die (CHANLARGE arm_D: y 1226.88 ridden +103.68 to 1330.56 on a 1278.72 die).  With --prev-die, an exact old-face
anchor takes the FACE delta instead, and a point that is both face-anchored and inside a moved macro is reported, never guessed.
DIE CONTRACT: every io.tcl place_pin location (and its stack13 / pdn twins within 0.05 um) is frozen in every file; a frozen
interior pin over a moved macro passes only if that macro's obs_max is below the pin layer.  Rects {x0 y0 x1 y1} move rigidly;
{idx x y} triplets are indexed points; tcl comments and .tsv records are never touched.
    KIT            the kit dir (its macro_place.tcl is the NEW layout; config.mk DIE_AREA; kit_plan.json for macro sizes)
    OLD_MACRO_TCL  the macro_place.tcl before the hand edit
    --write        apply (refuses when VERIFY fails); originals kept as *.preride; change log KIT/macro_ride.log
Files rewritten: every KIT/*.tcl|json|txt|tsv except macro_place*, *preflight* (reports), kit_assembly_elaborated.json and
backups; kit_plan.json only inside partition_types[<kit dir name>] and never its hard_cores / contents (macro definitions).
Sizes: kit_plan.json partition_types[<kit dir name>] hard_cores + contents outline_um (gen.py kit naming)."""
import glob
import json
import os
import re
import sys

K, OLDF = sys.argv[1], sys.argv[2]
WRITE = "--write" in sys.argv
CHECK = "--check" in sys.argv
ALLOW_P = "--allow-proportional" in sys.argv        # read-only re-verify of a kit ALREADY written: no transform, every point vs the final layout
# --prev-die W,H: the outline BEFORE an outline growth that was applied to this kit before this step (leaf_refloor face rule).
# Records anchored to a face of that old outline take the FACE delta, never their macro's delta.
_pd = [a for a in sys.argv if a.startswith("--prev-die")]
PREV = None
if _pd:
    v = _pd[0].split("=", 1)[1] if "=" in _pd[0] else sys.argv[sys.argv.index(_pd[0]) + 1]
    PREV = tuple(float(x) for x in v.replace(",", " ").split())
FACE_TOL = 0.5
FACE_STRIP = 120.0      # leaf_refloor FACE_STRIP; used ONLY as a fallback for a pushed rider whose rigid rides all leave the die
HALO = 0.5
TYPE = os.path.basename(os.path.realpath(K))
plan = json.load(open(os.path.join(K, "kit_plan.json")))
t = plan["partition_types"][TYPE]
MPAT = re.compile(r"-macro_name \{(\S+)\} -location \{([\d.]+) ([\d.]+)\}")


def load(f):
    return {m.group(1): (float(m.group(2)), float(m.group(3))) for m in MPAT.finditer(open(f).read())}


O, N = load(OLDF), load(os.path.join(K, "macro_place.tcl"))
assert set(O) == set(N), "macro sets differ between old and new macro_place.tcl"
# sizes: contents by exact (escaped) inst; hard_cores by the flattened inst tail (kit names differ per type:
# u_bound.u_u_s_0S_u_sl_<tail>, u_bound.u_u_s_1S_u_lp_<tail>, ...), as leaf_refloor.apply_kit matches them
exact = {c["inst"].replace("[", "\\[").replace("]", "\\]"): (tuple(c["outline_um"]), c.get("obs_max"))
         for c in (t.get("contents") or []) if c.get("outline_um")}
tails = [(re.sub(r"^u_c_", "", h["inst"].replace("].", "_").replace("[", "_").replace("]", "").replace(".", "_")),
          (tuple(h["outline_um"]), h.get("obs_max"))) for h in (t.get("hard_cores") or [])]
size, obs = {}, {}
for n in N:
    if n in exact:
        size[n], obs[n] = exact[n]
        continue
    flat = n.replace("\\[", "_").replace("\\]", "").replace("[", "_").replace("]", "").replace(".", "_")
    cand = [s for tl, s in tails if flat.endswith("_" + tl)]
    if len(cand) == 1:
        size[n], obs[n] = cand[0]


def lnum(layer):
    m = re.match(r"M(\d+)$", str(layer or ""))
    return int(m.group(1)) if m else 99          # unknown obstruction: assume it blocks everything
miss = [n for n in N if n not in size]
assert not miss, ("no unique size in kit_plan.json for", miss)
cfg = open(os.path.join(K, "config.mk")).read()
W, H = map(float, re.search(r"^export DIE_AREA = 0 0 ([\d.]+) ([\d.]+)", cfg, re.M).groups())


def rect(P, n):
    return (P[n][0], P[n][1], P[n][0] + size[n][0], P[n][1] + size[n][1])


moved = {n: (N[n][0] - O[n][0], N[n][1] - O[n][1]) for n in N if N[n] != O[n]}
RO = {n: rect(O, n) for n in N}
RN = {n: rect(N, n) for n in N}
_core = tuple(map(float, re.search(r"^export CORE_AREA = ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", cfg, re.M).groups()))


def macro_issues(R):
    """pairwise footprint overlaps and footprints outside CORE_AREA"""
    out = [("OUT_OF_CORE", n) for n, r in R.items()
           if r[0] < _core[0] - 1e-6 or r[1] < _core[1] - 1e-6 or r[2] > _core[2] + 1e-6 or r[3] > _core[3] + 1e-6]
    L = list(R.items())
    for i, (a, ra) in enumerate(L):
        for b, rb in L[i + 1:]:
            if ra[0] < rb[2] - 1e-6 and rb[0] < ra[2] - 1e-6 and ra[1] < rb[3] - 1e-6 and rb[1] < ra[3] - 1e-6:
                out.append(("OVERLAP", a, b))
    return out


MI_OLD, MI_NEW = macro_issues(RO), macro_issues(RN)
print(f"MACROS {len(N)} (moved {len(moved)}): overlap / out-of-core issues old {len(MI_OLD)}, NEW {len(MI_NEW)} {MI_NEW[:4]}")
if PREV:
    print(f"PREV-DIE {PREV[0]} x {PREV[1]} -> current {W} x {H}: face delta ({W - PREV[0]:+.3f}, {H - PREV[1]:+.3f})")


def ins(r, p, h=0.0):
    return r[0] - h < p[0] < r[2] + h and r[1] - h < p[1] < r[3] + h


CORE = tuple(map(float, re.search(r"^export CORE_AREA = ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", cfg, re.M).groups()))


def street_map(p, ax):
    """new coordinate on axis ax (0 = x, 1 = y) of a free point: its old street (between the nearest old macro faces either
    side, among the macros whose span on the other axis holds the point; core edges otherwise) is mapped linearly onto that
    same street in the new layout, so the point stays inside the street even when the street shrank."""
    o = 1 - ax
    lo, dlo, hi, dhi = CORE[ax], 0.0, CORE[ax + 2], 0.0
    for n, r in RO.items():
        if not (r[o] - 1e-6 <= p[o] <= r[o + 2] + 1e-6):
            continue
        d = moved.get(n, (0.0, 0.0))[ax]
        if r[ax + 2] <= p[ax] + 1e-9 and r[ax + 2] > lo:
            lo, dlo = r[ax + 2], d
        elif r[ax] >= p[ax] - 1e-9 and r[ax] < hi:
            hi, dhi = r[ax], d
    if hi - lo <= 1e-9:
        return p[ax]
    return (lo + dlo) + (p[ax] - lo) * ((hi + dhi) - (lo + dlo)) / (hi - lo)


# DIE CONTRACT: every io.tcl place_pin location is fixed (face pins and interior pins such as the die-spine clock taps, which
# sit over macros BY DESIGN: the die spine / stack13 drop lands there).  A coordinate equal to one of them stays fixed in every
# file (stack13 taps, pdn drop points, landing contract pins, reset sources), so the parent contract is untouched.
FIXED = {}                                       # (x, y) -> lowest pin layer number placed there
_io = os.path.join(K, "io.tcl")
if os.path.exists(_io):
    for m in re.finditer(r"place_pin -pin_name (?:\{[^}]*\}|\S+) -layer (\w+) -location \{([\d.]+) ([\d.]+)\}", open(_io).read()):
        key = (round(float(m.group(2)), 3), round(float(m.group(3)), 3))
        FIXED[key] = min(FIXED.get(key, 99), lnum(m.group(1)))


def neighbours(p):
    """moved-or-not old macros flanking p on each axis (the street it stands in)"""
    out = []
    for ax in (0, 1):
        o = 1 - ax
        lo = hi = None
        for n, r in RO.items():
            if not (r[o] - 1e-6 <= p[o] <= r[o + 2] + 1e-6):
                continue
            if r[ax + 2] <= p[ax] + 1e-9 and (lo is None or r[ax + 2] > RO[lo][ax + 2]):
                lo = n
            elif r[ax] >= p[ax] - 1e-9 and (hi is None or r[ax] < RO[hi][ax]):
                hi = n
        out += [x for x in (lo, hi) if x]
    return out


def free(q):
    return not any(ins(r, q, HALO) for r in RN.values())


def in_core(p):
    """inside the CURRENT CORE_AREA (where a record may land)"""
    return _core[0] <= p[0] <= _core[2] and _core[1] <= p[1] <= _core[3]


def started_in_core(p):
    """inside the core the record was LAID OUT in: the pre-growth core under --prev-die, else the current one.  Judging an
    origin against the grown core is wrong: the old die edge (y 1226.88 on arm_D) lies inside a grown core (top 1274.4)."""
    if PREV:
        dW, dH = W - PREV[0], H - PREV[1]
        return _core[0] <= p[0] <= _core[2] - dW and _core[1] <= p[1] <= _core[3] - dH
    return in_core(p)


def in_bound(q, p):
    """a record that started inside the core must stay inside the CURRENT core (cell sites need rows); one that started in
    the die margin or on a face (frame / face records) must stay inside the CURRENT DIE_AREA.  Used to choose a ride and to
    VERIFY it."""
    if started_in_core(p):
        return in_core(q)
    return 0.0 <= q[0] <= W and 0.0 <= q[1] <= H


def near_moved_face(p):
    """face delta when p lies within leaf_refloor's FACE_STRIP of a face that this kit's (pre-step) growth moved"""
    if not PREV:
        return None
    dW, dH = W - PREV[0], H - PREV[1]
    dx = dW if (dW > 0 and PREV[0] - FACE_STRIP <= p[0] <= PREV[0] + FACE_TOL) else 0.0
    dy = dH if (dH > 0 and PREV[1] - FACE_STRIP <= p[1] <= PREV[1] + FACE_TOL) else 0.0
    return (dx, dy) if (dx or dy) else None


PIN_TOL = 0.05     # stack13 taps / pdn drop points are grid-snapped twins of their pin (8-16 nm off): same contract point


def pin_at(p):
    """layer number of a frozen die-contract pin within PIN_TOL of p, else None"""
    k = (round(p[0], 3), round(p[1], 3))
    if k in FIXED:
        return FIXED[k]
    for (x, y), lay in FIXED.items():
        if abs(x - p[0]) <= PIN_TOL and abs(y - p[1]) <= PIN_TOL:
            return lay
    return None


def face_delta(p):
    """-> (dx, dy) when p is anchored to a face of the PRE-growth outline that this kit has already been grown past"""
    if not PREV:
        return None
    dW, dH = W - PREV[0], H - PREV[1]
    if dW <= 0 and dH <= 0:
        return None
    # EXACT match on the old face line only.  A record already at the NEW face, or in the strip the growth created, was placed
    # by the growth step and is already correct; a ">= old face" test would sweep all of those up too.
    dx = dW if (dW and abs(p[0] - PREV[0]) <= FACE_TOL) else 0.0
    dy = dH if (dH and abs(p[1] - PREV[1]) <= FACE_TOL) else 0.0
    return (dx, dy) if (dx or dy) else None
    # NOTE: records merely NEAR a moved face (leaf_refloor's 120 um FACE_STRIP frame rows) are NOT handled here; apply that
    # rule with leaf_refloor before this step, as the growth itself must be.  Only an EXACT pre-growth face anchor is caught.


face_only = []          # pre-growth face anchors this step does NOT move: the growth step owns them
prop_refused = []       # riders only a proportional map could place: BAD unless --allow-proportional


def classify(p, cell=False):
    """-> None, or (kind, macro, new point).  cell=True: a cell footprint centre, never frozen by a pin at the same spot"""
    if CHECK:
        return None
    fd = face_delta(p)
    if fd and not any(ins(RN[n], p, HALO) and not any(ins(r, p) for r in RO.values()) for n in moved) \
            and not any(ins(RO[n], p, 0.01) for n in moved):
        face_only.append(p)           # face-anchored but not a rider of any moved macro: out of this step's scope, warned
        return None
    if not (0.5 < p[0] < W - 0.5 and 0.5 < p[1] < H - 0.5):
        return None
    if not cell and pin_at(p) is not None:
        return None
    if fd:                            # BOTH face-anchored and a rider: the face delta wins (a macro delta puts it off the die)
        return ("FACE-RIDER", next(n for n in moved if ins(RN[n], p, HALO) or ins(RO[n], p, 0.01)),
                (p[0] + fd[0], p[1] + fd[1]))
    for n in moved:
        if ins(RO[n], p, 0.01):
            dx, dy = moved[n]
            return ("ATTACHED", n, (p[0] + dx, p[1] + dy))
    for n in moved:
        if ins(RN[n], p, HALO) and not any(ins(r, p) for r in RO.values()):
            # RIGID first (keeps FIRM clusters and cell spacing intact): ride with the covering macro, else with one of the
            # macros flanking the old street, smallest displacement first; PROPORTIONAL street map only when no rigid ride is free
            rig = []
            for m in [n] + neighbours(p):
                d = moved.get(m, (0.0, 0.0))
                q = (p[0] + d[0], p[1] + d[1])
                if q != p and free(q) and in_bound(q, p):
                    rig.append((abs(d[0]) + abs(d[1]), q))
            if rig:
                return ("STRANDED", n, min(rig)[1])
            # every rigid ride is blocked or leaves the core/die.  Near a face the growth moved, the FACE delta is the next
            # candidate (COORD 12-16: a macro delta must never carry a record off the die).  NOT first: inside the 120 um strip
            # sit rows that are not face-anchored (CHANLARGE arm_D: 4 x 61 records at y 1130-1210, irregular), so a face-first
            # rule would move records that a moved macro merely pushed by the wrong delta.
            fd = near_moved_face(p)
            if fd:
                q = (p[0] + fd[0], p[1] + fd[1])
                if free(q) and in_bound(q, p):
                    return ("STRANDED-FACE", n, q)
            sx, sy = street_map(p, 0), street_map(p, 1)
            dx, dy = moved[n]
            for q in ((sx, sy), (sx, p[1] + dy), (p[0] + dx, sy)):
                if free(q) and in_bound(q, p):
                    if not ALLOW_P:
                        # no rigid ride and no face ride lands free and in bounds.  A proportional street map is a guess;
                        # on a grown kit WITHOUT --prev-die it is exactly how an old-face record gets a legal-looking but
                        # wrong interior spot.  Refuse loudly; --allow-proportional accepts the guess deliberately.
                        prop_refused.append((p, short(n), q))
                    return ("STRANDED-P", n, q)
            return ("STRANDED", n, (sx, sy))      # nothing free and in bounds: VERIFY reports it
    return None


def classify_rect(r):
    """a 4-number rect moves RIGIDLY by the move of its centre (a proportional map would resize a cell footprint)"""
    c = ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
    k = classify(c, cell=True)
    if not k:
        return None
    d = (k[2][0] - c[0], k[2][1] - c[1])
    q = (r[0] + d[0], r[1] + d[1], r[2] + d[0], r[3] + d[1])
    if not free(((q[0] + q[2]) / 2, (q[1] + q[3]) / 2)) or any(
            ins(RN[m], (x, y), 0) for m in RN for x, y in ((q[0], q[1]), (q[2], q[3]), (q[0], q[3]), (q[2], q[1])) if m != k[1] or k[0] != "ATTACHED"):
        return (k[0] + "-RECTBAD", k[1], q)
    return (k[0], k[1], q)


def short(n):
    return n.split("u_sl_")[-1]


NUM = r"-?\d+(?:\.\d+)?"
PAIR = re.compile(r"(?<![\w.])(" + NUM + r")(\s*,\s*|\s+)(" + NUM + r")(?![\w.])")


def fmt(v, tok):
    if "." in tok:
        return ("%." + str(len(tok.split(".")[1])) + "f") % v
    return "%d" % round(v) if abs(v - round(v)) < 1e-9 else "%.4f" % v


SKIP = re.compile(r"^(macro_place.*|.*preflight.*|kit_assembly_elaborated\.json|kit_plan\.json|macro_ride\.log"
                  r"|.*\.(preride|orig|armB|nf|f9orig)|.*\.bak.*)$")
files = sorted(f for f in glob.glob(os.path.join(K, "*"))
               if os.path.isfile(f) and re.search(r"\.(tcl|json|txt)$", f)   # .tsv = historical records (e.g. s81dsdv_moved.tsv), not flow inputs
               and not SKIP.match(os.path.basename(f)) and os.path.getsize(f) < 400_000_000)
log, per, final = [], {}, []
FMT = {"tcl {x0 y0 x1 y1} rect": 0, "tcl {idx x y} triplet": 0, "tcl bare x y": 0, "json [x,y]/[x0,y0,x1,y1]": 0,
       "json interval (frozen)": 0}
# v9 (S81-DSDV-XSTREET 12-17): a JSON number pair/quad under an INTERVAL key is a span along a face or an axis ([lo, hi] or
# [lo, hi] x 2), not a point.  v8 read e.g. buses[*].window_um [683.328, 826.34] (an N-face port window, die contract) as the
# point (683.328, 826.34), found it inside a moved macro and "rode" lo by +38.88, leaving hi: 8 die-contract port windows
# corrupted in kit_plan.json on the x-street lineage.  Such lists are now FROZEN and counted per key, in both passes.
# v10: a grant partitions track indices into inclusive runs. Their bounds never move with a macro.
INTERVAL_KEY = re.compile(r"(?:^die_runs|^type_runs|(window|span|range|extent|interval|lohi|bands?)(_um)?)$", re.I)
FROZEN_IV = {}


def count(fname, kind):
    per.setdefault(fname, {}).setdefault(kind, 0)
    per[fname][kind] += 1


TCL_COMMENT = re.compile(r"^\s*#|;\s*#")
RECT = re.compile(r"\{\s*(" + NUM + r")\s+(" + NUM + r")\s+(" + NUM + r")\s+(" + NUM + r")\s*\}")
TRIP = re.compile(r"\{\s*(\d+)\s+(" + NUM + r")\s+(" + NUM + r")\s*\}")


def sub_text(s, fname):
    tcl = not fname.endswith(".json")
    lines = s.split("\n")
    for i, line in enumerate(lines):
        code, tail = line, ""
        if tcl:                       # never touch comments: they hold prose numbers ("393,127 buffers", "119,844 nets")
            m0 = TCL_COMMENT.search(line)
            if m0:
                code, tail = line[:m0.start()], line[m0.start():]

        def rect_rep(m, i=i, line=line):
            r = tuple(float(m.group(k)) for k in (1, 2, 3, 4))
            if not (r[2] > r[0] and r[3] > r[1]):
                return m.group(0)
            FMT["tcl {x0 y0 x1 y1} rect"] += 1
            c = classify_rect(r)
            if not c:
                final.append((fname, i + 1, ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), None))
                return m.group(0)
            q = c[2]
            count(fname, c[0] + "(rect)")
            log.append(f"{fname}:{i + 1} {c[0]} rect {short(c[1])} {r} -> ({q[0]:.4f},{q[1]:.4f},{q[2]:.4f},{q[3]:.4f}) | {line.strip()[:160]}")
            # .extend, never `+=`: an augmented assignment inside this nested function would bind log_moves LOCALLY and
            # raise UnboundLocalError (it fires only when a rect actually moves, so it hid until the lowxr arm)
            log_moves.extend([(fname, i + 1, (r[0], r[1]), (q[0], q[1])), (fname, i + 1, (r[2], r[3]), (q[2], q[3]))])
            if c[0].endswith("RECTBAD"):
                bad_rect.append((fname, i + 1, r, q))
            final.append((fname, i + 1, ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2), c[1] if c[0].startswith("ATTACHED") else None))
            toks = [m.group(k) for k in (1, 2, 3, 4)]
            return "{" + " ".join(fmt(v, tok) for v, tok in zip(q, toks)) + "}"

        def trip_rep(m, i=i, line=line):    # {idx x y}: the leading integer is an index, never a coordinate
            p = (float(m.group(2)), float(m.group(3)))
            FMT["tcl {idx x y} triplet"] += 1
            c = classify(p)
            if not c:
                final.append((fname, i + 1, p, None))
                return m.group(0)
            q = c[2]
            count(fname, c[0])
            log.append(f"{fname}:{i + 1} {c[0]} {short(c[1])} ({p[0]},{p[1]}) -> ({q[0]:.4f},{q[1]:.4f}) [idx {m.group(1)}]")
            final.append((fname, i + 1, q, c[1] if c[0] == "ATTACHED" else None))
            log_moves.append((fname, i + 1, p, q))
            return "{" + m.group(1) + " " + fmt(q[0], m.group(2)) + " " + fmt(q[1], m.group(3)) + "}"

        def rep(m, i=i, line=line):
            if tcl and "," in m.group(2):
                return m.group(0)     # tcl coordinates are whitespace separated; a comma pair is prose / a list of scalars
            p = (float(m.group(1)), float(m.group(3)))
            FMT["tcl bare x y" if tcl else "json [x,y]/[x0,y0,x1,y1]"] += 1
            c = classify(p)
            if not c:
                final.append((fname, i + 1, p, None))
                return m.group(0)
            q = c[2]
            count(fname, c[0])
            log.append(f"{fname}:{i + 1} {c[0]} {short(c[1])} ({p[0]},{p[1]}) -> ({q[0]:.4f},{q[1]:.4f}) | {line.strip()[:160]}")
            final.append((fname, i + 1, q, c[1] if c[0].startswith("ATTACHED") else None))
            log_moves.append((fname, i + 1, p, q))
            return fmt(q[0], m.group(1)) + m.group(2) + fmt(q[1], m.group(3))
        if tcl:
            # brace groups first: a 4-number group is a rect (rigid), an {int x y} group is an indexed point; the protected
            # results are parked as placeholders so the pair pass cannot re-read them
            park = []

            def keep(s):
                park.append(s)
                return "\x00%d\x00" % (len(park) - 1)
            code = RECT.sub(lambda m: keep(rect_rep(m)), code)
            code = TRIP.sub(lambda m: keep(trip_rep(m)), code)
            code = PAIR.sub(rep, code)
            code = re.sub("\x00(\\d+)\x00", lambda m: park[int(m.group(1))], code)
            lines[i] = code + tail
        else:
            lines[i] = PAIR.sub(rep, code) + tail
    return "\n".join(lines)


def walk(o, path, fname, skip_top=()):
    """JSON structural pass: a list of exactly 2 (point) or 4 (rect = 2 corners) numbers is coordinates; nothing else is."""
    if isinstance(o, dict):
        return {k: (v if (k in skip_top and path == "") else walk(v, path + "/" + k, fname)) for k, v in o.items()}
    if isinstance(o, list):
        key = re.sub(r"(\[\])+$", "", path).rsplit("/", 1)[-1]
        if len(o) in (2, 4) and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in o) and INTERVAL_KEY.search(key):
            FMT["json interval (frozen)"] += 1
            FROZEN_IV[key] = FROZEN_IV.get(key, 0) + 1
            return o
        if len(o) == 4 and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in o) and o[2] > o[0] and o[3] > o[1]:
            FMT["json [x,y]/[x0,y0,x1,y1]"] += 1
            c = classify_rect(tuple(float(v) for v in o))       # [x0, y0, x1, y1]: rigid
            ctr = ((o[0] + o[2]) / 2, (o[1] + o[3]) / 2)
            if not c:
                final.append((fname, path, ctr, None))
                return o
            q = [round(v, 4) for v in c[2]]
            count(fname, c[0] + "(rect)")
            log.append(f"{fname}{path} {c[0]} rect {short(c[1])} {o} -> {q}")
            if c[0].endswith("RECTBAD"):
                bad_rect.append((fname, path, o, q))
            final.append((fname, path, ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2), c[1] if c[0].startswith("ATTACHED") else None))
            return q
        if len(o) in (2, 4) and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in o):
            res = list(o)
            FMT["json [x,y]/[x0,y0,x1,y1]"] += 1
            for j in range(0, len(o), 2):
                p = (float(o[j]), float(o[j + 1]))
                c = classify(p)
                if c:
                    res[j], res[j + 1] = round(c[2][0], 4), round(c[2][1], 4)
                    count(fname, c[0])
                    log.append(f"{fname}{path} {c[0]} {short(c[1])} {p} -> ({res[j]},{res[j + 1]})")
                    final.append((fname, path, (res[j], res[j + 1]), c[1] if c[0] == "ATTACHED" else None))
                    log_moves.append((fname, path, p, (res[j], res[j + 1])))
                else:
                    final.append((fname, path, p, None))
            return res
        return [walk(v, path + "[]", fname) for v in o]
    return o


def dump_like(obj, text):
    """re-serialise keeping the file's indent (pretty) or compact form"""
    if "\n" not in text.strip():
        return json.dumps(obj)
    m = re.search(r"\n( +)\S", text)
    return json.dumps(obj, indent=len(m.group(1)) if m else 1) + ("\n" if text.endswith("\n") else "")


bad_rect = []
log_moves = []       # (file, line/path, old point, new point) for every record this step actually moved
out = {}


checked_grants = set()


def reset_skip(doc, path):
    """v11. A captured native reset tree is an RTL receipt, never a placement overlay."""
    if os.path.basename(path).removesuffix(".preride") != "bound_native_reset.json":
        return ()
    if not isinstance(doc, dict) or not doc.get("source_authority"):
        return ()  # unbound legacy kit
    authority = doc["source_authority"]
    expected = authority.get("tree_sha256")
    # Match tools/die_plan/bound_reset_contract.digest on deserialized JSON.
    for label, obj in [("source_authority.tree", authority), ("tree", doc)]:
        actual = hashlib.sha256(json.dumps(obj.get("tree"), sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        if not obj.get("tree") or actual != expected:
            sys.exit(f"VERIFY: FAIL {path}: reset {label} sha mismatch (expected {expected}, got {actual})")
    receipt = os.path.join(K, "rtl", "bound_reset.json")
    if os.path.isfile(receipt):
        with open(receipt) as f:
            captured = json.load(f)
        if expected != captured.get("tree_sha256") or captured.get("tree") != doc["tree"]:
            sys.exit(f"VERIFY: FAIL {path}: reset tree differs from {receipt}")
    # A proposed physical_nodes ride still needs a separate sites-only overlay and review.
    return ("tree", "source_authority", "placement_review", "placement_sites")


def check_grant(doc, path):
    """Catch old damaged grants even when the ride that wrote them left no backup."""
    payload = {k: v for k, v in doc.items() if k != "sha"}
    digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]
    if "sha" in doc and doc["sha"] != digest:
        sys.exit(f"VERIFY: FAIL {path}: grant sha mismatch (expected {doc['sha']}, got {digest})")
    runs = doc["die_runs"] + doc["type_runs"]
    n = doc["n_tracks"]
    cursor = 0
    for run in runs:
        if not isinstance(run, list) or len(run) != 2 or any(type(i) is not int for i in run):
            sys.exit(f"VERIFY: FAIL {path}: non-integer or malformed grant run {run}")
    for lo, hi in sorted(runs):
        if lo != cursor or hi < lo or hi >= n:
            sys.exit(f"VERIFY: FAIL {path}: grant runs do not partition {n} tracks at {cursor}")
        cursor = hi + 1
    if cursor != n:
        sys.exit(f"VERIFY: FAIL {path}: grant runs cover {cursor} of {n} tracks")


def run_pass(pre=False):
    """parse (and, unless CHECK, transform) every coordinate file; pre=True reads the *.preride originals where they exist"""
    for f in files:
        src = f + ".preride" if pre and os.path.exists(f + ".preride") else f
        s = open(src, errors="surrogateescape").read()
        b = os.path.basename(f)
        if b.endswith(".json"):          # structural: pretty-printed JSON splits [x, y] over lines, a line regex misses it
            try:
                doc = json.loads(s)
            except ValueError:
                if b == "bound_native_reset.json":
                    sys.exit(f"VERIFY: FAIL {src}: invalid reset JSON")
                print(f"WARN {b}: not valid JSON, skipped")
                continue
            if isinstance(doc, dict) and doc.get("schema") == "ot.m8_grant.v1":
                check_grant(doc, src)
                checked_grants.add(f)
                # Freeze the complete grant including its outline. Only its runs count as intervals.
                for key in ("die_runs", "type_runs"):
                    n = len(doc[key])
                    FROZEN_IV[key] = FROZEN_IV.get(key, 0) + n
                    FMT["json interval (frozen)"] += n
                continue
            frozen = reset_skip(doc, src)
            new = walk(doc, "", b, skip_top=frozen)
            if frozen:
                print(f"RESET {src}: captured tree verified. Physical moves are proposals only. "
                      "Review sites and regenerate the bound reset placement before adoption.")
            if new != doc:
                out[f] = dump_like(new, s)
            continue
        n = sub_text(s, b)
        if n != s:
            out[f] = n
    kp = os.path.join(K, "kit_plan.json")
    tt = json.load(open(kp + ".preride" if pre and os.path.exists(kp + ".preride") else kp))["partition_types"][TYPE]
    return walk(tt, "", "kit_plan.json[type]", skip_top=("hard_cores", "contents"))


# STRAGGLER COPIES (CHANLARGE 12-16; check-mode gap found by S81-DSDV-MUS-RACE): kits carry second copies of rider files
# outside the top level (rtl/reset_tree.tcl, ...).  This step rewrites only top-level files, so a same-named copy elsewhere that
# still matches the ORIGINAL is un-ridden.  Harmless only if the flow never consumes it -- which this step cannot know.  Runs in
# BOTH the main pass and --check, and ALWAYS prints its count: a check that is silent when it passes looks like one that never ran.
import hashlib


def _sha(f):
    return hashlib.sha256(open(f, "rb").read()).hexdigest()


def straggler_report():
    found, scanned = [], 0
    for f in files:
        if not os.path.exists(f + ".preride") and f not in out:
            continue                                # this step does not change the file: copies are not ours
        scanned += 1
        orig = _sha(f + ".preride" if os.path.exists(f + ".preride") else f)
        b = os.path.basename(f)
        for root, dirs, fs in os.walk(K):
            dirs[:] = [d for d in dirs if d not in ("run", "preflight_history", "stale_reports", "__pycache__")]
            if os.path.abspath(root) == os.path.abspath(K):
                continue
            if b in fs and _sha(os.path.join(root, b)) == orig:
                found.append(os.path.relpath(os.path.join(root, b), K))
    print(f"STRAGGLER: {scanned} rewritten file(s) checked for un-ridden same-named copies elsewhere in the kit: {len(found)} found"
          + (f" {found[:6]} -- NOT rewritten by this step; confirm the flow never sources them (grep the kit tcl / run_kit.sh). "
             f"Filename match only: a RENAMED copy needs a whole-kit grep for one unshifted coordinate." if found else ""))


if CHECK:
    # pair every point of the written files with the same record in its *.preride original (same parse order), then judge
    # each written point by where it CAME FROM: inside a moved macro's new footprint is legal only for a record that was
    # inside that macro before and moved by exactly its delta (a macro pin), a frozen pin above the obstruction, or a point
    # already inside an unmoved macro and unchanged.  Anything else (a stranded rider left in place) is BAD.
    run_pass(pre=True)
    old_pts = [(f, ln, p) for f, ln, p, _ in final]
    final.clear()
    run_pass(pre=False)
    new_pts = [(f, ln, p) for f, ln, p, _ in final]
    assert len(old_pts) == len(new_pts), f"record count changed {len(old_pts)} -> {len(new_pts)}: files are not a ride of their originals"
    cbad, crode, cpin, cpre = [], 0, 0, 0
    cmoved = coff = ccore = cface = 0
    cface_files = {}
    fw, fh = (PREV[0], PREV[1]) if PREV else (W, H)       # the face the records were laid out against
    for (f, ln, po), (_, _, pn) in zip(old_pts, new_pts):
        if pn != po:
            cmoved += 1
            if abs(po[0] - fw) <= FACE_TOL or abs(po[1] - fh) <= FACE_TOL:
                cface += 1
                cface_files[f] = cface_files.get(f, 0) + 1
        if pn != po and not in_bound(pn, po):
            if started_in_core(po):
                ccore += 1
                cbad.append((f, ln, po, pn, "OFF-CORE (started inside CORE_AREA %s)" % (_core,)))
            else:
                coff += 1
                cbad.append((f, ln, po, pn, f"OFF-DIE (die 0 0 {W} {H})"))
            continue
        for n, r in RN.items():
            if not ins(r, pn):
                continue
            d = moved.get(n, (0.0, 0.0))
            if n in moved and ins(RO[n], po, 0.01) and abs(pn[0] - po[0] - d[0]) < 1e-3 and abs(pn[1] - po[1] - d[1]) < 1e-3:
                crode += 1
                continue
            pin = pin_at(pn)
            if pin is not None and pn == po and lnum(obs.get(n)) < pin:
                cpin += 1
                continue
            if n not in moved and ins(RO[n], po) and pn == po:
                cpre += 1
                continue
            cbad.append((f, ln, po, pn, short(n)))
    moved_recs = sum(1 for a, b in zip(old_pts, new_pts) if a[2] != b[2])
    print(f"CHECK (written files vs *.preride): {len(new_pts)} records paired, {moved_recs} moved; macro pins that rode {crode}, "
          f"frozen pins over a lower obstruction {cpin}, pre-existing inside unmoved macros {cpre}")
    # COORD-RULE-VACUOUS-CHECK-1216: a check that examined nothing must FAIL, not pass green.  Zero paired records means
    # this check verified nothing at all (no *.preride, an empty file set, or a parser blind to every format present).
    if not new_pts:
        print("VERIFY: FAIL -- 0 records paired: this check examined NOTHING (no *.preride backups, empty file set, or the "
              "parser read no format in this kit). A green exit here would be vacuous.")
        sys.exit(1)
    print(f"BOUNDS: {cmoved} moved record(s) checked (CORE_AREA {_core} if they started in it, else DIE_AREA 0 0 {W} {H}); "
          f"off-core {ccore}; off-die {coff}; moved-from-face {cface}" + (f" {cface_files}" if cface_files else ""))
    print(f"FORMATS parsed: {dict(FMT)}  (a format the parser cannot see reports ZERO here, not an error)")
    print(f"INTERVALS frozen (JSON [lo,hi] spans, never ridden): {dict(sorted(FROZEN_IV.items()))}")
    if not sum(FMT.values()):
        print("VERIFY: FAIL -- 0 coordinate records parsed: the parser is blind to this kit's formats.")
        sys.exit(1)
    straggler_report()
    print(f"VERIFY: records inside a macro they do not belong to: {len(cbad)}; new macro overlap/out-of-core: {len(MI_NEW)}")
    for b in cbad[:15]:
        print("   BAD", b)
    sys.exit(1 if (cbad or MI_NEW) else 0)

t2 = run_pass()
bad, pre, pins_ok, pre_pin_obs = [], 0, 0, set()
# BOUNDS: a record this step MOVED must land inside the CURRENT DIE_AREA.  Catches a face-anchored record ridden by a macro
# delta after an outline growth (CHANLARGE arm_D: y 1226.88 = the pre-growth die top, ridden +103.68 to 1330.56, off a
# 1278.72 die) whatever the cause, including causes not yet thought of.  Only moved records: unmoved ones are not ours, and
# face pins legitimately sit ON the die edge, outside CORE_AREA.
off_die = off_core = 0
for f, ln, p, q in log_moves:
    if not in_bound(q, p):
        if started_in_core(p):
            off_core += 1
            bad.append(("OFF-CORE", f, ln, p, q, "started inside CORE_AREA %s" % (_core,)))
        else:
            off_die += 1
            bad.append(("OFF-DIE", f, ln, p, q, f"die 0 0 {W} {H}"))
print(f"BOUNDS: {len(log_moves)} moved record(s) checked (CORE_AREA {_core} if they started in it, else DIE_AREA 0 0 {W} {H}); "
      f"off-core {off_core}; off-die {off_die}")
print(f"FORMATS parsed: {dict(FMT)}  (a format the parser cannot see reports ZERO here, not an error)")
print(f"INTERVALS frozen (JSON [lo,hi] spans, never ridden): {dict(sorted(FROZEN_IV.items()))}")
# COORD-RULE-VACUOUS-CHECK-1216: per-FILE blindness.  A zero TOTAL is near-unreachable (kit_plan.json always contributes
# coordinates), so a total-only gate would NOT have caught either historical defect -- both were ONE file silently reading
# zero while others parsed fine (istations.tcl bare tokens; pretty-printed JSON split over lines).  So: a file that holds
# coordinate-LOOKING numbers (>= 2 decimals, inside the die, outside tcl comments) from which NO form parsed a single
# record is treated as a blind parser and FAILS.  Per-FORM zeros stay informational: a file set with no rects, or no
# {idx x y} triplets, is normal and failing on that would block honest kits.
COORDISH = re.compile(r"(?<![\w.])(\d+\.\d{2,})(?![\w.])")
parsed_per_file = {}
for rec in final:
    parsed_per_file[rec[0]] = parsed_per_file.get(rec[0], 0) + 1
blind = []
for f in files:
    b_ = os.path.basename(f)
    if parsed_per_file.get(b_) or f in checked_grants:
        continue
    src = f + ".preride" if os.path.exists(f + ".preride") else f
    try:
        txt = open(src, errors="replace").read()
    except OSError:
        continue
    if not b_.endswith(".json"):
        txt = "\n".join(l.split("#")[0] for l in txt.split("\n"))
    n = sum(1 for m in COORDISH.finditer(txt) if 0.0 < float(m.group(1)) <= max(W, H))
    if n >= 4:
        blind.append((b_, n))
if blind:
    for b_, n in blind:
        bad.append(("BLIND-PARSER", b_, "%d coordinate-looking numbers but 0 records parsed: the parser does not see this "
                                        "file's format, so its VERIFY contribution is vacuous" % n))
print("BLINDNESS: %d of %d coordinate files parsed >= 1 record; %d hold coordinate-looking numbers but parsed none%s"
      % (len(parsed_per_file), len(files), len(blind), (" " + str(blind[:4])) if blind else ""))
for f, ln, q, att in final:
    hit = [n for n, r in RN.items() if ins(r, q)]
    pin = pin_at(q) if att is None else None
    for n in hit:
        if n == att:
            continue
        if CHECK and n in moved and ins(RO[n], (q[0] - moved[n][0], q[1] - moved[n][1]), 0.01):
            continue          # a macro pin / on-core tap that rode with its macro
        if att is None and n not in moved and ins(RO[n], q):
            pre += 1          # already inside this unmoved macro before the edit: not this step's business
            if pin is not None and lnum(obs.get(n)) >= pin:
                pre_pin_obs.add((q, short(n), obs.get(n), pin))
            continue
        if pin is not None:              # a frozen die-contract pin over a macro: legal iff the macro obstructs below the pin
            if lnum(obs.get(n)) < pin:
                pins_ok += 1
                continue
            bad.append((f, ln, q, short(n), f"PIN M{pin} under obs {obs.get(n)}"))
            continue
        if att is None and n not in moved and ins(RO[n], q):
            pre += 1          # already inside an unmoved macro before the edit: not this step's business
            continue
        bad.append((f, ln, q, short(n)))
print(f"KIT {K}\nmoved macros {len(moved)}; files scanned {len(files)} + kit_plan.json[{TYPE}]")
for f, d in sorted(per.items()):
    print(f"  {f}: {d}")
for r in bad_rect:
    bad.append(("RECT-INVERTED",) + r)
for m in MI_NEW:
    bad.append(("MACRO",) + m)
for p, n, q in prop_refused:
    bad.append(("PROPORTIONAL-ONLY", p, n, q, "no rigid/face ride lands free and in bounds; outline grown? pass --prev-die W,H; else re-check geometry or pass --allow-proportional"))
_kinds = {}
for b in bad:
    _kinds[b[0]] = _kinds.get(b[0], 0) + 1
_geo = len(bad) - _kinds.get("BLIND-PARSER", 0)
# v9: one number used to mix geometry findings with parser-blind files (13 BLIND-PARSER read as "13 points inside macros").
# The total stays the gate; the split says WHICH kind of finding it is.
print(f"VERIFY: points inside a macro they are not attached to / rects inverted by a split corner move: {len(bad)} "
      f"(geometry {_geo}, parser-blind files {_kinds.get('BLIND-PARSER', 0)}; by kind {dict(sorted(_kinds.items()))})")
for b in bad[:15]:
    print("   BAD", b)
print(f"(info) points already inside an unmoved macro before the edit, unchanged: {pre}")
print(f"(info) frozen die-contract pin records over a moved macro whose obstruction stops below the pin layer (legal): {pins_ok}")
straggler_report()
if face_only:
    ys = sorted({round(p[1], 3) for p in face_only})
    xs = sorted({round(p[0], 3) for p in face_only})
    print(f"WARN --prev-die: {len(face_only)} record(s) sit on the PRE-growth face and are NOT riders of a moved macro, so this "
          f"step leaves them (lines x={xs[:4]} y={ys[:4]}).  If they are face-anchored, the GROWTH step must move them "
          f"(leaf_refloor face rule); this step only carries riders of moved macros.")
if pre_pin_obs:
    print(f"(info, PRE-EXISTING, not caused by this edit) {len(pre_pin_obs)} distinct pin points sit over an UNMOVED macro that "
          f"obstructs the pin layer, e.g. {sorted(pre_pin_obs)[:3]}")
open(os.path.join(K, "macro_ride.log"), "w").write("\n".join(log) + "\n")
if bad and not WRITE:
    sys.exit(1)          # COORD-RULE-VACUOUS-CHECK-1216: a report that found problems must not exit green either
if WRITE:
    assert not bad, "refusing to write: VERIFY failed"
    for f, s in out.items():
        if not os.path.exists(f + ".preride"):
            os.rename(f, f + ".preride")
        open(f, "w", errors="surrogateescape").write(s)
    if t2 != t:
        kp = os.path.join(K, "kit_plan.json")
        if not os.path.exists(kp + ".preride"):
            os.rename(kp, kp + ".preride")
        plan["partition_types"][TYPE] = t2
        json.dump(plan, open(kp, "w"), indent=1)
    print(f"WROTE {len(out)} files" + (" + kit_plan.json" if t2 != t else "") + " (originals *.preride)")
