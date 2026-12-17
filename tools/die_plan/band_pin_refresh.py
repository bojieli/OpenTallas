#!/usr/bin/env python3
"""STALE-RECORDED-PIN: audit, repair and gate the recorded landing pin against its real port window.

CLASS (lane KV-STALEPIN, 2026-12-16).  `clock.landing_contract.collector_local_sources[].pin_xy_um` is written by
the generator as `clock_landing_plan._bus_xy(t, bus)` -- the centre of the bus's own port window
(clock_landing_plan: `point=_bus_xy(t,bus)`, then `pin_xy_um=point`).  The recorded pin is therefore a COPY of the
window centre by construction, and the window is the authoritative side: `land_reach`'s own contract is that
"port windows and die pins are never moved (they are the die IO contract shared with the abutting type)", and
`die_frame_stretch.map_type` deliberately keeps port / ft windows rigid (TypeMap.window) while it walks every
point (TypeMap.pt) -- which is how a frame cut moves the recorded pin and leaves the window where it was.

Any disagreement between the two is therefore staleness in the record, never a design choice.  That is what makes
a check on their AGREEMENT safe where a check on the recorded reach number is not: this one reads no geometry, no
reach and no area, so no sound band can fail it, whatever its shape, rect count or reach.  (A gate keyed on the
recorded reach number was built, measured to fail sound bands, and dropped -- 49 of 106 over-reach bands in
counted records carried a stale number beside perfectly sound geometry.)

Measured on the four plans of record, 2026-12-16: 1,079 of 4,660 bands that have both a recorded pin and a
derivable window disagree (KV 525, QC 451, S81 103, HEAD 0), but only 7 of them are bands a pin-derived
re-derivation would flip from in-reach to over-reach.  The raw disagreement count is not the blast radius.

WHAT GOES STALE TOGETHER.  The generator writes ONE point into several places, so a repair that touches one of
them leaves the plan disagreeing with itself -- `landing_place` resolves a stale status site by matching
`xy_um == pin_xy_um`, and moving only the pin breaks that match:

    collector_local_sources[].pin_xy_um                  the landing pin
    collector_local_sources[].xy_um                      the ready/fault status site (`xy_um = status or point`,
                                                         so it is the pin unless the status was forced to the
                                                         band centre)
    clock.edge_clocks[port=fclk_in_<bus>].tap_um         the ring write-clock entry (quantised by _scalar)
    buses[fclk_in_<bus>], buses[cland_fstart_in_<bus>]   boundary ports sited from the same point

This tool moves the whole group by one vector and REFUSES when a member sits somewhere the old pin does not
explain: a point that something else moved is not this tool's to move.

NOT IN SCOPE.  `max_pin_to_band_hop_um` is a different defect with its own owners.  It is rewritten only under
--rewrite-hop, off by default, because re-deriving it from the window un-masks bands whose true reach is already
over the limit, and that belongs to the reach class, not to a pin correction.

MODES
    audit PLAN --tree TREE                     measure every band, write a TSV, change nothing
    apply PLAN --tree TREE --out OUT           correct the selected bands; writes OUT and OUT.receipt.json
    gate  PLAN --tree TREE --base BASE         PINWINDOW gate, baseline-relative: a band fails only when this
                                               event touched it and left its pin disagreeing with its window, or
                                               when a band's disagreement GREW.  A pre-existing disagreement the
                                               event did not touch is reported, never failed.

Every input is checked on its own name: a missing, empty, unparseable or structurally wrong input FAILS saying
which input it was, because a check that cannot tell "nothing to check" from "the thing is missing" is not a check.
"""
import argparse
import copy
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SCHEMA = "opentallas.band_pin_refresh.v1"

# Pin agreement tolerance.  Measured over the 4,660 bands of the four plans of record that carry both a recorded
# pin and a derivable window: 1,918 agree exactly, 1,660 more sit in the 1e-4 um decade (the writers' own
# rounding), 3 in the 1e-3 decade, the 1e-2 decade is EMPTY, and the next populated decade starts at 0.1 um.
# 0.01 um therefore sits in a measured gap, not in a judgement.
TOL_UM = 0.01
SCALAR_GRID_UM = 0.432          # clock_landing_plan._scalar quantisation of the fclk entry window
TAP_TOL_UM = SCALAR_GRID_UM * 10
REACH_UM = 405.0 - 2.16         # the plan signal reach, as the band contract uses it
XY_CENTRE_TOL_UM = 1.0          # xy_um counts as "the band centre" within this


class InputError(Exception):
    """an input is missing, empty or not what it claims to be -- never reported as a zero result"""


def _bytes(path, label):
    if not path:
        raise InputError(f"{label}: no path given")
    if not os.path.exists(path):
        raise InputError(f"{label}: MISSING {path}")
    if os.path.isdir(path):
        raise InputError(f"{label}: {path} is a directory, not a file")
    b = open(path, "rb").read()
    if not b:
        raise InputError(f"{label}: EMPTY (0 bytes) {path}")
    return b


def _same_file(a, b):
    """True when two paths name one file: the same resolved path (symlinks followed) or the same inode (hard link)."""
    if os.path.realpath(a) == os.path.realpath(b):
        return True
    try:
        return os.path.samefile(a, b)
    except OSError:
        return False                    # the output does not exist yet, so it cannot be the input


def load_plan(path, label="plan"):
    """-> (raw, sha256, nbytes, compact).  `compact` keeps the input's own json style on write."""
    b = _bytes(path, label)
    try:
        raw = json.loads(b)
    except ValueError as e:
        raise InputError(f"{label}: UNREADABLE (not json) {path}: {e}") from None
    if not isinstance(raw, dict):
        raise InputError(f"{label}: SCHEMA -- top level is {type(raw).__name__}, not an object")
    if not raw.get("partition_types"):
        raise InputError(f"{label}: SCHEMA -- no non-empty 'partition_types' in {path}")
    return raw, hashlib.sha256(b).hexdigest(), len(b), not b.lstrip()[:2].endswith(b"\n")


def dump_plan(raw, compact):
    if compact:
        return json.dumps(raw, sort_keys=True, separators=(",", ":")).encode()
    return json.dumps(raw, sort_keys=True, indent=1).encode()


def check_tree(tree):
    if not os.path.isdir(tree or ""):
        raise InputError(f"tree: MISSING or not a directory {tree!r}")
    if not os.path.exists(os.path.join(tree, "physical")):
        raise InputError(f"tree: {tree} has no 'physical' subtree -- not a kit tree, so the ft / port windows "
                         f"cannot be materialised and every port-sited band would wrongly refuse NO-WINDOW")
    return tree


def fill_windows(raw, tree):
    """materialise the ft / port windows exactly as the generator does; -> the clock_landing_plan module"""
    import clock_landing_plan as C
    if tree is None:
        return C
    check_tree(tree)
    C._fill_ft_windows(raw, tree)
    ports = [{"port": p["id"]} for p in (raw.get("ports") or []) if isinstance(p, dict) and "id" in p]
    if not ports:
        raise InputError("plan: SCHEMA -- no 'ports' entry carries an id, so the port-window fill is a no-op "
                         "and every port-sited band would wrongly refuse NO-WINDOW")
    C._fill_port_windows(raw, tree, {"ports": ports})
    return C


def far_hop(rect, p):
    """the band contract's own measure: the far corner, Manhattan (clock_landing_plan._hop)"""
    return max(abs(x - p[0]) for x in (rect[0], rect[2])) + max(abs(y - p[1]) for y in (rect[1], rect[3]))


def rects_of(band):
    rs = band.get("rects_um") or ([band["rect_um"]] if band.get("rect_um") else [])
    return [r for r in rs if isinstance(r, (list, tuple)) and len(r) == 4]


def _point(v):
    return ([float(v[0]), float(v[1])] if isinstance(v, (list, tuple)) and len(v) == 2
            and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v) else None)


def _delta(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def _lc(t):
    return ((t.get("clock") or {}).get("landing_contract")) or {}


def _source(t, bn):
    return next((s for s in (_lc(t).get("collector_local_sources") or [])
                 if isinstance(s, dict) and s.get("name") == bn), None)


def select_types(raw, names=None, pattern=None):
    """Resolve a type selection to EXACT full names.

    TYPE NAMES COLLIDE BY PREFIX IN THIS PLAN: `kv3_pv_v2`, `kv3_pv_v2e`, `kv3_pv_v2n` and `kv3_pv_v2ne` are four
    different types owned by two different lanes, and `kv3_io_cor` is a prefix of `kv3_io_cor_v1`.  A substring or
    unanchored-regex selection on "kv3_pv_v2" silently takes all four.  So `names` is matched with `==` only, and
    `pattern` with `re.fullmatch`, never `re.search`.  A name that is not a type in this plan is an error, not an
    empty selection: a typo must not read as "nothing to do"."""
    have = set(raw.get("partition_types") or {})
    if names:
        want = [n.strip() for n in names if n.strip()]
        miss = sorted({n for n in want if n not in have})
        if miss:
            raise InputError(f"types: {miss} name no partition type in this plan; the closest names present are "
                             f"{sorted(h for h in have for m in miss if h.startswith(m[:8]))[:8]} -- refusing a "
                             f"selection that would silently match nothing")
        return sorted({n for n in want})                      # exact equality, nothing else
    if pattern is not None:
        rx = re.compile(pattern)
        sel = sorted(t for t in have if rx.fullmatch(t))      # anchored both ends, never re.search
        if not sel:
            raise InputError(f"types-regex: {pattern!r} fullmatches no partition type in this plan")
        return sel
    return sorted(have)


def band_rows(raw, C, types=None, tol=TOL_UM):
    """One row per landing band of every selected partition type: where the pin is recorded against where the
    port window says it is, plus the two reach relations that make a stale pin dangerous.

    `types` is a list of EXACT type names (None = every type).  No substring, no prefix, no unanchored regex."""
    pick = None if types is None else set(types)
    out = []
    for tn in sorted(raw.get("partition_types") or {}):
        if pick is not None and tn not in pick:
            continue
        t = raw["partition_types"][tn]
        if not isinstance(t, dict):
            continue
        for bn in sorted(_lc(t).get("bands") or {}):
            b = _lc(t)["bands"][bn]
            if not isinstance(b, dict):
                continue
            row = dict(type=tn, band=bn, verdict="", pin_delta_um="", window_pin="", recorded_pin="",
                       recorded_hop=b.get("max_pin_to_band_hop_um"), hop_from_window="", hop_from_recorded="",
                       rects=len(rects_of(b)), flips_over_reach="", masks_over_reach="", why="")
            try:
                w = [round(v, 6) for v in C._bus_xy(t, bn)]
            except Exception as e:                                    # noqa: BLE001
                row.update(verdict="NO-WINDOW", why=f"{type(e).__name__}: {e}"[:160])
                out.append(row)
                continue
            row["window_pin"] = json.dumps(w)
            s = _source(t, bn)
            if s is None:
                row.update(verdict="NO-PIN-RECORD", why="no collector_local_sources row names this band")
                out.append(row)
                continue
            q = _point(s.get("pin_xy_um"))
            if q is None:
                row.update(verdict="BAD-PIN", why=f"pin_xy_um is {s.get('pin_xy_um')!r}")
                out.append(row)
                continue
            d = _delta(q, w)
            row.update(recorded_pin=json.dumps(q), pin_delta_um=round(d, 6),
                       verdict="AGREE" if d <= tol else "STALE-PIN")
            rs = rects_of(b)
            if rs:
                hw, hq = max(far_hop(r, w) for r in rs), max(far_hop(r, q) for r in rs)
                rec = row["recorded_hop"]
                row.update(hop_from_window=round(hw, 3), hop_from_recorded=round(hq, 3),
                           flips_over_reach="yes" if hw <= REACH_UM < hq else "no",
                           masks_over_reach="yes" if (isinstance(rec, (int, float)) and not isinstance(rec, bool)
                                                      and hw > REACH_UM >= rec) else "no")
            out.append(row)
    return out


def point_group(t, bn, q):
    """-> (members, refusals).  members = [(label, holder, key)] of every place the generator put the same point
    and that the old pin `q` explains; refusals name a member it does not."""
    s = _source(t, bn)
    members, refusals = [], []
    if s is None:
        return [], ["NO-PIN-RECORD"]
    members.append(("collector_local_sources.pin_xy_um", s, "pin_xy_um"))
    xy = _point(s.get("xy_um"))
    if xy is not None:
        if _delta(xy, q) <= 1e-9:
            members.append(("collector_local_sources.xy_um", s, "xy_um"))
        else:
            band = s.get("band") if isinstance(s.get("band"), dict) else (_lc(t).get("bands") or {}).get(bn) or {}
            r = band.get("rect_um")
            centre = ([round((r[0] + r[2]) / 2, 3), round((r[1] + r[3]) / 2, 3)]
                      if isinstance(r, (list, tuple)) and len(r) == 4 else None)
            if centre is None or _delta(xy, centre) > XY_CENTRE_TOL_UM:
                refusals.append(f"XY-UNEXPLAINED: xy_um {xy} is neither the recorded pin {q} nor the band centre "
                                f"{centre}; another writer owns that point")
    for e in ((t.get("clock") or {}).get("edge_clocks") or []):
        if not isinstance(e, dict) or e.get("port") != "fclk_in_" + bn:
            continue
        tp = _point(e.get("tap_um"))
        if tp is None:
            refusals.append(f"TAP-UNEXPLAINED: edge_clocks fclk_in_{bn} tap_um is {e.get('tap_um')!r}")
        elif _delta(tp, q) <= TAP_TOL_UM:
            members.append(("clock.edge_clocks.tap_um", e, "tap_um"))
        else:
            refusals.append(f"TAP-UNEXPLAINED: edge_clocks fclk_in_{bn} tap_um {tp} is {_delta(tp, q):.3f} um "
                            f"from the recorded pin {q}, more than {TAP_TOL_UM:g}")
    for b in (t.get("buses") or []):
        if isinstance(b, dict) and b.get("name") in ("fclk_in_" + bn, "cland_fstart_in_" + bn):
            refusals.append(f"PORT-PRESENT: the type still carries boundary bus {b['name']}; correcting the pin "
                            f"would move a built boundary port, which this tool does not do")
    return members, refusals


def apply(raw, C, sel, tol=TOL_UM, rewrite_hop=False, derive=None):
    """Correct the recorded pin group of every selected band.  -> (changed, refused); `raw` changed in place.

    `derive` is the plan the window is READ from -- pass the window-filled copy and `raw` the pristine one, so
    `_fill_port_windows`' injected `_cland_geom` never reaches the plan that gets written."""
    changed, refused = [], []
    src_plan = derive if derive is not None else raw
    for tn, bn in sel:
        t = (raw.get("partition_types") or {}).get(tn)
        if not isinstance(t, dict):
            refused.append(dict(type=tn, band=bn, why="TYPE-ABSENT"))
            continue
        b = (_lc(t).get("bands") or {}).get(bn)
        if not isinstance(b, dict):
            refused.append(dict(type=tn, band=bn, why="BAND-ABSENT"))
            continue
        td = (src_plan.get("partition_types") or {}).get(tn)
        if not isinstance(td, dict):
            refused.append(dict(type=tn, band=bn, why="TYPE-ABSENT-IN-DERIVE-PLAN"))
            continue
        try:
            w = [round(v, 6) for v in C._bus_xy(td, bn)]
        except Exception as e:                                        # noqa: BLE001
            refused.append(dict(type=tn, band=bn, why=f"NO-WINDOW: {type(e).__name__}: {e}"[:200]))
            continue
        s = _source(t, bn)
        q = _point((s or {}).get("pin_xy_um"))
        if q is None:
            refused.append(dict(type=tn, band=bn, why="NO-PIN-RECORD" if s is None
                                else f"BAD-PIN: {s.get('pin_xy_um')!r}"))
            continue
        d = _delta(q, w)
        if d <= tol:
            refused.append(dict(type=tn, band=bn, why=f"ALREADY-AGREES: {d:.6f} um <= {tol:g}"))
            continue
        members, grefs = point_group(t, bn, q)
        if grefs:
            refused.append(dict(type=tn, band=bn, why="; ".join(grefs)[:400]))
            continue
        dx, dy = round(w[0] - q[0], 6), round(w[1] - q[1], 6)
        moved = []
        for label, holder, key in members:
            old = _point(holder.get(key))
            new = list(w) if key in ("pin_xy_um", "xy_um") else [round(old[0] + dx, 6), round(old[1] + dy, 6)]
            holder[key] = new
            moved.append(dict(field=label, before=old, after=new))
        row = dict(type=tn, band=bn, pin_before=q, pin_after=list(w), delta_um=round(d, 6),
                   shift_um=[dx, dy], fields=moved)
        if rewrite_hop:
            hops = []
            for label, holder in (("clock.landing_contract.bands", b),
                                  ("collector_local_sources.band", (s or {}).get("band"))):
                if not isinstance(holder, dict) or "max_pin_to_band_hop_um" not in holder:
                    continue
                rs = rects_of(holder)
                if not rs:
                    continue
                before = holder["max_pin_to_band_hop_um"]
                holder["max_pin_to_band_hop_um"] = round(max(far_hop(r, w) for r in rs), 3)
                hops.append(dict(copy=label, before=before, after=holder["max_pin_to_band_hop_um"],
                                 over_reach="yes" if holder["max_pin_to_band_hop_um"] > REACH_UM else "no"))
            row["hop_rewritten"] = hops
        changed.append(row)
    return changed, refused


def gate(base_raw, out_raw, C_base, C_out, tol=TOL_UM):
    """PINWINDOW gate, baseline-relative.  -> (findings, pre_existing, agree_count).

    A band FAILS only when this event touched it (its recorded pin, its rect count or either hop changed) and it
    is left with the pin disagreeing with its window, or when a band's disagreement GREW.  A disagreement the
    event did not touch is PRE-EXISTING: reported, never failed.  So the gate judges the event, not the history,
    and it cannot fail a band the event had nothing to do with."""
    a = {(r["type"], r["band"]): r for r in band_rows(base_raw, C_base, tol=tol)}
    b = {(r["type"], r["band"]): r for r in band_rows(out_raw, C_out, tol=tol)}
    find, pre, ok = [], [], 0
    for k in sorted(b):
        nb, ob = b[k], a.get(k)
        if nb["pin_delta_um"] == "":
            continue
        db = float(nb["pin_delta_um"])
        da = None if ob is None or ob["pin_delta_um"] == "" else float(ob["pin_delta_um"])
        if db <= tol:
            ok += 1
            continue
        touched = ob is None or any(ob[f] != nb[f] for f in
                                    ("recorded_pin", "rects", "recorded_hop", "hop_from_window"))
        if da is not None and db > da + 1e-9:
            find.append(f"FAIL PINWINDOW {k[0]}/{k[1]}: recorded pin {nb['recorded_pin']} is {db:.3f} um from "
                        f"its port window {nb['window_pin']}, worse than the {da:.3f} um it came in at")
        elif touched:
            find.append(f"FAIL PINWINDOW {k[0]}/{k[1]}: this event changed the band and left its recorded pin "
                        f"{nb['recorded_pin']} {db:.3f} um from its port window {nb['window_pin']} (tolerance "
                        f"{tol:g} um; the generator writes the pin AS the window centre)")
        else:
            pre.append(f"PRE-EXISTING PINWINDOW {k[0]}/{k[1]}: {db:.3f} um, untouched by this event")
    return find, pre, ok


def write_tsv(path, rows):
    cols = list(rows[0].keys())
    with open(path, "w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join("" if r[c] is None else str(r[c]) for c in cols) + "\n")


def receipt(args, sha_in, out_sha, sel, changed, refused, picked=None):
    return dict(schema=SCHEMA, tool=os.path.basename(__file__),
                selection=dict(bands=args.bands, types=args.types, types_regex=args.types_regex,
                               allow_regex_select=bool(args.allow_regex_select),
                               resolved_types=picked,
                               matching="exact: type and band names are compared with == / dict lookup; "
                                        "--types-regex uses re.fullmatch, never re.search"),
                tool_sha256=hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(),
                plan_in=os.path.abspath(args.plan), plan_in_sha256=sha_in,
                out=os.path.abspath(args.out), out_sha256=out_sha,
                tree=os.path.abspath(args.tree) if args.tree else None,
                tol_um=args.tol, reach_um=REACH_UM, rewrite_hop=bool(args.rewrite_hop), why=args.why,
                pin_source="clock_landing_plan._bus_xy after _fill_ft_windows + _fill_port_windows -- the same "
                           "derivation the generator writes pin_xy_um from; no hand coordinates",
                selected=len(sel), applied=len(changed), refused=refused, bands=changed)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mode", choices=("audit", "apply", "gate"))
    ap.add_argument("plan")
    ap.add_argument("--tree", help="kit tree whose ports materialise the ft / port windows")
    ap.add_argument("--no-tree", action="store_true",
                    help="run without a tree: only type-declared bus windows resolve, every port-sited band "
                         "refuses NO-WINDOW")
    ap.add_argument("--out", help="apply mode: the plan to write")
    ap.add_argument("--base", help="gate mode: the plan this event started from")
    ap.add_argument("--tsv")
    ap.add_argument("--types", help="comma-separated EXACT partition type names (matched with ==, never by "
                                    "prefix or substring; an unknown name is an error). Default: every type.")
    ap.add_argument("--types-regex", help="instead of --types: a regex applied with re.fullmatch, anchored at "
                                          "both ends. 'kv3_pv_v2' selects kv3_pv_v2 alone, NOT v2e / v2n / v2ne; "
                                          "write 'kv3_pv_v2.*' if you mean the family.")
    ap.add_argument("--allow-regex-select", action="store_true",
                    help="apply mode: permit --types-regex to choose what gets WRITTEN. Off by default: four KV "
                         "types differ by one or two characters and belong to two lanes, so a pattern must not "
                         "decide a write without the resolved list being seen.")
    ap.add_argument("--bands", help="apply mode: comma-separated type/band, matched with == on the full type and "
                                    "band name; default every STALE-PIN band of the selected types")
    ap.add_argument("--tol", type=float, default=TOL_UM)
    ap.add_argument("--rewrite-hop", action="store_true",
                    help="also rewrite max_pin_to_band_hop_um from the window, on both band copies (off by "
                         "default: it un-masks the reach class, which has its own owners)")
    ap.add_argument("--why", default="", help="recorded verbatim in the receipt")
    a = ap.parse_args(argv)

    errs, raw, sha_in, n_in, compact, pristine = [], None, None, None, True, None
    try:
        raw, sha_in, n_in, compact = load_plan(a.plan, "plan")
        # a second, untouched parse: the window fill injects `_cland_geom` into every type, and the plan that
        # gets written must be the input plus the pin correction and nothing else
        pristine = json.loads(open(a.plan, "rb").read())
    except InputError as e:
        errs.append(str(e))
    if not a.tree and not a.no_tree:
        errs.append("tree: no --tree given; pass one, or --no-tree to accept that every port-sited band refuses")
    elif a.tree:
        try:
            check_tree(a.tree)
        except InputError as e:
            errs.append(str(e))
    base = base_sha = None
    if a.mode == "gate":
        try:
            base, base_sha, _nb, _bc = load_plan(a.base, "base plan")
        except InputError as e:
            errs.append(str(e))
    if a.mode == "apply" and not a.out:
        errs.append("out: apply mode needs --out")
    elif a.mode == "apply" and _same_file(a.plan, a.out):
        # a plan of record is never rewritten in place: the receipt keeps the input's sha, but the bytes it names would be gone
        errs.append(f"out: --out {a.out} is the input plan {a.plan} (same file); a plan of record is never overwritten in "
                    f"place -- write to a new path")
    if errs:
        for e in errs:
            print(f"FAIL INPUT {e}", file=sys.stderr)
        return 2

    print(f"plan {a.plan}")
    print(f"     {n_in} bytes sha256 {sha_in} types {len(raw['partition_types'])}")
    try:
        C = fill_windows(raw, a.tree)
    except InputError as e:
        print(f"FAIL INPUT {e}", file=sys.stderr)
        return 2

    if a.mode == "gate":
        bc = copy.deepcopy(base)
        try:
            Cb = fill_windows(bc, a.tree)
        except InputError as e:
            print(f"FAIL INPUT base plan: {e}", file=sys.stderr)
            return 2
        find, pre, ok = gate(bc, raw, Cb, C, a.tol)
        for f in find:
            print(f)
        print(f"PRE-EXISTING (reported, never failed): {len(pre)}")
        print(f"PINWINDOW-GATE {'FAIL' if find else 'PASS'} base={base_sha[:16]} plan={sha_in[:16]} "
              f"findings={len(find)} agree={ok} pre_existing={len(pre)}")
        return 1 if find else 0

    if a.types and a.types_regex:
        print("FAIL INPUT types: give --types (exact names) or --types-regex, not both", file=sys.stderr)
        return 2
    try:
        picked = select_types(raw, a.types.split(",") if a.types else None, a.types_regex)
    except InputError as e:
        print(f"FAIL INPUT {e}", file=sys.stderr)
        return 2
    if a.types or a.types_regex:
        print(f"types selected ({'exact names' if a.types else 'fullmatch ' + repr(a.types_regex)}): "
              f"{len(picked)} -- {picked if len(picked) <= 12 else picked[:12] + ['...']}")
    rows = band_rows(raw, C, picked, a.tol)
    if not rows:
        print(f"FAIL INPUT plan: no landing band in the {len(picked)} selected type(s) -- refusing to report a "
              f"clean audit of nothing", file=sys.stderr)
        return 2
    v = {}
    for r in rows:
        v[r["verdict"]] = v.get(r["verdict"], 0) + 1
    print(f"bands {len(rows)}  " + "  ".join(f"{k} {v[k]}" for k in sorted(v)))
    print(f"flips in-reach -> over-reach when re-derived from the recorded pin: "
          f"{sum(1 for r in rows if r['flips_over_reach'] == 'yes')}")
    print(f"recorded number masks a real over-reach: {sum(1 for r in rows if r['masks_over_reach'] == 'yes')}")
    if a.tsv:
        write_tsv(a.tsv, rows)
        print(f"wrote {a.tsv}")
    if a.mode == "audit":
        for r in rows:
            if r["verdict"] == "STALE-PIN":
                print(f"  STALE-PIN {r['type']}/{r['band']}: recorded {r['recorded_pin']} vs window "
                      f"{r['window_pin']} = {r['pin_delta_um']} um; hop window {r['hop_from_window']} "
                      f"recorded-pin {r['hop_from_recorded']} field {r['recorded_hop']} "
                      f"flip={r['flips_over_reach']}")
        return 0

    if a.bands:
        sel = []
        for s in a.bands.split(","):
            if "/" not in s:
                print(f"FAIL INPUT bands: {s!r} is not type/band", file=sys.stderr)
                return 2
            tn, bn = s.split("/", 1)
            sel.append((tn.strip(), bn.strip()))
        bad = sorted({tn for tn, _ in sel if tn not in (raw.get("partition_types") or {})})
        if bad:
            print(f"FAIL INPUT bands: {bad} name no partition type in this plan (exact match only)",
                  file=sys.stderr)
            return 2
    else:
        if a.types_regex and not a.allow_regex_select:
            print(f"FAIL INPUT types-regex: a pattern must not decide what gets written. It fullmatched "
                  f"{len(picked)} type(s): {picked}. Re-run with --types naming them exactly, with --bands, or "
                  f"with --allow-regex-select if that list is what you mean.", file=sys.stderr)
            return 2
        sel = [(r["type"], r["band"]) for r in rows if r["verdict"] == "STALE-PIN"]
    if not sel:
        print("FAIL INPUT plan: no STALE-PIN band selected -- refusing to write a plan that changes nothing",
              file=sys.stderr)
        return 2
    print(f"selected {len(sel)} band(s)")
    changed, refused = apply(pristine, C, sel, a.tol, a.rewrite_hop, derive=raw)
    for r in refused:
        print(f"  REFUSED {r['type']}/{r['band']}: {r['why']}")
    if not changed:
        print(f"FAIL: all {len(refused)} selected band(s) refused; nothing written", file=sys.stderr)
        return 1
    stray = sorted({k for t in (pristine.get("partition_types") or {}).values() if isinstance(t, dict)
                    for k in t if k.startswith("_")})
    if stray:
        print(f"FAIL: the plan to be written carries derivation artifacts {stray}; refusing to write a plan "
              f"that is not the input plus the pin correction", file=sys.stderr)
        return 1
    blob = dump_plan(pristine, compact)
    open(a.out, "wb").write(blob)
    out_sha = hashlib.sha256(open(a.out, "rb").read()).hexdigest()
    open(a.out + ".receipt.json", "w").write(
        json.dumps(receipt(a, sha_in, out_sha, sel, changed, refused, picked), indent=1) + "\n")
    for r in changed:
        print(f"  FIXED {r['type']}/{r['band']}: {r['pin_before']} -> {r['pin_after']} "
              f"({r['delta_um']} um, {len(r['fields'])} field(s))")
    print(f"wrote {a.out}")
    print(f"      {len(blob)} bytes sha256 {out_sha}")
    print(f"wrote {a.out}.receipt.json  applied {len(changed)} refused {len(refused)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
