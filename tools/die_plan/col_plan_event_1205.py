#!/usr/bin/env python3
"""col_plan_event_1205.py PLAN_IN PLAN_OUT --tree TREE [--types REGEX] [--gap-um G | --abutted] [--report R.json]   (COL-PLAN 12-05)
col_plan_event_1205.py --check PLAN --tree TREE [--types REGEX] [--gap-um G | --abutted]                (report only, writes nothing)

The S81 column plan event of 2026-12-05: ONE delta on the plan of record that carries every measured column fix whose
form is a plan row.  Each step is the owner lane's own tool; this file only composes them and checks the result.

  1. ROM-input two-flop form (XTAP-HOLD, rows_s81_col_romin_flop.py, row C-XTAP-HOLD-ROMIN-FLOP): every relay_depth sink row
     {D, lockup, lockup_cycles >= 1} becomes {D + lockup_cycles}; declared cycles per port unchanged (checked there).
  2. col3_c pin-sliver view (WING-NM, abstract_detail.demote_pin_slivers): every bound LEF of ot_v41_bf_col3_c gets a
     derived view with its sub-minimum pin fragments moved PIN -> OBS, written under
     physical/die_plan/s81/col_plan_1205/views/<master>/<lef sha256[:12]>/ (LEF new; GDS and other sidecars are the
     same bytes, linked); the type pointers move to it.  A LEF without a fragment keeps its pointer.
  3. COL3 power (COL3-PG, PG-CORECONN-4 on main 9ad0c1a7d85): every matched type that holds a col3_c must say
     core_pg_connect true; the event refuses a plan where one does not (the generator then connects both COL3).
  4. Geometry = GAPPED, default 39.744 um between each half pair and its col3_c (COORD 12-05 after WING-NM s1: the
     39.85-um wing is the only form measured at merged DRC 0 + router DRC 0 + internal FF hold clean with the pad off;
     the 13.07-um wing c1 could not legalise 66 of 1028 long-wire buffers at 90.7 % utilisation).  col3_c moves away from
     its halves, its clock taps with it; the halves stay.  39.744 um = 828 M4/M5 pitches = 1104 M3 pitches = 736 sites,
     so col3_c keeps its track phase and no snap moves it (39.852 is a quarter M5 pitch off).  --gap-um sets another
     value; --abutted keeps the 0-um pin-to-pin form of the old plan of record as the control.
What is NOT a plan row and is carried by the wave setting of the event (printed in the report as wave_env):
  OT_HOLD_PAD_BLOCK=0      no hold pad on a hard-macro input pin (STATION-PILE: 81 of 81 padded column kits end at
                           58-23,021 router markers, 17 of 19 unpadded at 0-5)
  OT_ABUT_GAP_UM=G+5       abut_nets.tcl: macro pins facing each other across at most that gap are one seam net,
                           dont_touch and never padded (without it the guard only sees touching pins)
  OT_ROUTER_TECH_RULES=prl the parallel-run column of M4/M5 in the router tech (WING-NM / MDRC-ABSTRACT)
Pin normalisation (PIN-NORM pin_norm.py) changes the boundary pins of a kit whose face follows a hard core behind it
(the BFWING tile).  In a flat column type the halves and col3_c face each other pin to pin on the same tracks at any
gap, so no bus is touched; the report lists the types that already carry pin_um buses (0 expected).
"""
import argparse
import copy
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abstract_detail as AD  # noqa: E402
import rows_s81_col_romin_flop as ROMIN  # noqa: E402

EVENT = "C-COL-PLAN-1205"
COL3 = "ot_v41_bf_col3_c"
HALF = "ot_v41_bf16_half"
VIEWS_REL = "physical/die_plan/s81/col_plan_1205/views"
WAVE_ENV = {"OT_HOLD_PAD_BLOCK": "0", "OT_ROUTER_TECH_RULES": "prl"}


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sliver_view(tree, lef_rel, write=True):
    """-> (new lef path relative to the tree or lef_rel when nothing is demoted, report)"""
    tree = Path(tree)
    old = tree / lef_rel
    lines, rep = AD.demote_pin_slivers(old.read_text().splitlines(keepends=True))
    if not rep["demoted_rects"]:
        return lef_rel, rep
    text = "".join(lines)
    sha = hashlib.sha256(text.encode()).hexdigest()
    master = old.stem
    new_dir = tree / VIEWS_REL / master / sha[:12]
    new = new_dir / old.name
    rep = dict(rep, base_lef=lef_rel, base_lef_sha256=_sha(old), lef_sha256=sha, lef=str(new.relative_to(tree)))
    if write and not new.is_file():
        new_dir.mkdir(parents=True, exist_ok=True)
        new.write_text(text)
        files = {old.name: sha}
        for side in sorted(old.parent.iterdir()):
            if side.is_file() and side.name not in (old.name, "receipt.json"):
                os.link(side, new_dir / side.name)             # same bytes (GDS: the metal is unchanged, only its LEF class)
                files[side.name] = _sha(side)
        rec = {"schema": "opentallas.view_receipt.v1", "master": master, "lane": "COL-PLAN", "date": "2026-12-05",
               "base_view": lef_rel, "base_lef_sha256": rep["base_lef_sha256"],
               "defect": "abstract pin fragment shorter than the min wire length next to a foreign pin line end "
                         "(WING-NM 12-05: Lef58EolKeepOut M4 h_w_a[118] / h_x_a[118], router flat at 1)",
               "steps": ["abstract_detail.demote_pin_slivers: fragment rects PIN -> OBS on the same layer; every other line unchanged"],
               "demoted": rep["pins"], "files": files}
        base_rec = old.parent / "receipt.json"
        if base_rec.is_file():
            rec["base_receipt_sha256"] = _sha(base_rec)
            try:
                rec["source_db"] = json.loads(base_rec.read_text()).get("source_db")
            except ValueError:
                pass
        (new_dir / "receipt.json").write_text(json.dumps(rec, indent=1) + "\n")
    return rep["lef"], rep


def _wing(inst):
    return inst.rsplit(".", 1)[0]


def gap(t, gap_um):
    """move every col3_c gap_um away from the half pair of its wing (R0: +x, MY: -x), with its clock taps; -> moved"""
    n = 0
    for c in t.get("hard_cores") or []:
        if c["module"] != COL3:
            continue
        halves = [h for h in t["hard_cores"] if h["module"] == HALF and _wing(h["inst"]) == _wing(c["inst"])]
        if not halves:
            raise SystemExit(f"{EVENT}: {c['inst']}: no half pair in its wing")
        dx = gap_um if halves[0]["origin_um"][0] < c["origin_um"][0] else -gap_um
        c["origin_um"] = [round(c["origin_um"][0] + dx, 4), c["origin_um"][1]]
        for tap in (t.get("clock") or {}).get("taps") or []:
            if str(tap.get("name", "")).startswith(c["inst"] + "."):
                tap["xy"] = [round(tap["xy"][0] + dx, 4), tap["xy"][1]]
        n += 1
    return n


GAP_UM = 39.744
TAP_STEP_UM = 0.54          # 10 sites
TAP_MAX_UM = 60.0
TAP_FAR_UM = 160.0          # second pass (COL-PLAN2): h9_r2 clk_t39 is boxed in the 11-um gutter west of u_e13; site 144 um east


def resite_covered_taps(plan, plan_path, types):
    """An ADDED clock tap that the moved col3_c now covers (inside its placement box + the type tap clearance, the rule of
    taps.grid_explicit_sites as added_tap_recentre.legal states it) steps away from the core in x, TAP_STEP_UM at a time,
    to the first legal site (col_h10_r0_p1 pv67036687 clk_t82: 46.5 um west of col3_c before the move, 6.8 um after,
    clearance 8.64); a tap with no site along x takes the nearest legal site of a 2.16-um lattice.  Grid taps never move.  -> ({type: [[tap, old xy, new xy]]}, {type: why}): a type with a tap that finds no site
    within TAP_FAR_UM is returned as failed and the caller puts it back to the abutted form.  (added_tap_recentre --covered-from judges each type with a check that also names other types of the cohort,
    so it reports a moved tap as unfixable while any other type is still covered.)"""
    import added_tap_recentre as ATR
    import schema as S
    P = S.Plan(plan, plan_path)
    # the R4 grid depends on outline / cores only, never on the added taps moved here, but legal() re-derives it on every
    # call (0.11 s on a column type: 25 s per type, over 2 h for 216): one read per type for the length of this search
    orig, memo = getattr(S, "_grid_taps", None), {}

    def grid(plan_obj, tn):
        if plan_obj is not P:
            return orig(plan_obj, tn)
        if tn not in memo:
            memo[tn] = orig(plan_obj, tn)
        return list(memo[tn])

    if orig is not None:
        S._grid_taps = grid
    try:
        out, failed = _resite(ATR, plan, P, types)
    finally:
        if orig is not None:
            S._grid_taps = orig
    return out, failed


def _resite(ATR, plan, P, types):
    out, failed = {}, {}
    for tn in types:
        if ATR._mode(P, tn) not in ATR.MODES:
            continue
        t = plan["partition_types"][tn]
        cols = [c for c in t.get("hard_cores") or [] if c["module"] == COL3]
        for name in ATR.covered(P, tn):
            ent = next(e for e in ATR._table(plan, P, tn) if e["name"] == name)
            x0, y0 = map(float, ent["xy"])
            # away from the nearest col3_c centre
            cx = min((c["origin_um"][0] + c["outline_um"][0] / 2 for c in cols), key=lambda v: abs(v - x0))
            sgn = -1.0 if x0 < cx else 1.0
            cand = []
            for reach in (TAP_MAX_UM, TAP_FAR_UM):        # the near pass first: its sites stay what a 60-um search finds
                n = int(reach / TAP_STEP_UM)
                cand += [(round(x0 + sgn * k * TAP_STEP_UM, 4), y0) for k in range(1, n + 1)]
                # then any direction (a tap boxed in along x, col_h10_r1 clk_t52): a 4-step lattice, nearest first
                m = n // 4
                ring = sorted((abs(i) + abs(j), i, j) for i in range(-m, m + 1) for j in range(-m, m + 1) if j)
                cand += [(round(x0 + 4 * i * TAP_STEP_UM, 4), round(y0 + 4 * j * TAP_STEP_UM, 4)) for _d, i, j in ring]
                if reach == TAP_MAX_UM:
                    cand += [(round(x0 - sgn * k * TAP_STEP_UM, 4), y0) for k in range(1, int(TAP_FAR_UM / TAP_STEP_UM) + 1)]
            for x, y in cand:
                if ATR.legal(P, tn, x, y, name):
                    ent["xy"] = [x, y]
                    ATR.S_reset_cache(P)
                    out.setdefault(tn, []).append([name, [x0, y0], [x, y]])
                    break
            else:
                failed[tn] = f"covered added tap {name} has no legal site within {TAP_FAR_UM:g} um"
                break
    return out, failed


def apply(plan, tree, types_re=r"^col_", gap_um=GAP_UM, write=True, plan_path=None):
    """-> report; the plan is edited in place"""
    rx = re.compile(types_re)
    types = {tn: t for tn, t in sorted((plan.get("partition_types") or {}).items()) if rx.search(tn)}
    rep = {"event": EVENT, "types_re": types_re, "types": len(types), "geometry": "gapped %g um" % gap_um if gap_um else "abutted",
           "wave_env": dict(WAVE_ENV, **({"OT_ABUT_GAP_UM": "%g" % (gap_um + 5)} if gap_um else {}))}
    rep["romin_flop"] = {k: v for k, v in ROMIN.apply(plan, types_re).items() if k != "types"}
    views, moved, no_pg, no_col3, gapped, pin_norm, tap_moves, saved = {}, 0, [], [], 0, {}, {}, {}
    for tn, t in types.items():
        cols = [c for c in t.get("hard_cores") or [] if c["module"] == COL3]
        if not cols:
            no_col3.append(tn)
            continue
        if not t.get("core_pg_connect"):
            no_pg.append(tn)
        for c in cols:
            if c["lef"] not in views:
                views[c["lef"]] = sliver_view(tree, c["lef"], write)
            new, _ = views[c["lef"]]
            if new != c["lef"]:
                c["lef"] = new
                moved += 1
        if gap_um:
            saved[tn] = (copy.deepcopy(t["hard_cores"]), copy.deepcopy(t.get("clock")))
            gapped += gap(t, gap_um)
        nb = sum(1 for b in t.get("buses") or [] if b.get("pin_um") is not None)
        if nb:
            pin_norm[tn] = nb
    deferred = {}
    if gap_um and plan_path:
        tap_moves, deferred = resite_covered_taps(plan, plan_path, list(types))
        for tn in deferred:
            # no room for its clock taps beside the moved col3_c: this type keeps the abutted geometry in this event
            # (rows, view and power still apply) and is listed for the outline growth it needs
            t = types[tn]
            t["hard_cores"], t["clock"] = saved[tn]
            tap_moves.pop(tn, None)
            gapped -= sum(1 for c in t["hard_cores"] if c["module"] == COL3)
            for c in t["hard_cores"]:
                if c["module"] == COL3 and c["lef"] in views:
                    c["lef"] = views[c["lef"]][0]
    if no_pg:
        raise SystemExit(f"{EVENT}: {len(no_pg)} type(s) hold {COL3} without core_pg_connect (COL3 unpowered), first {no_pg[:3]}")
    rep["col3_views"] = {k: {"lef": v[0], "demoted_rects": v[1]["demoted_rects"], "pins": v[1]["pins"]} for k, v in views.items()}
    rep.update(col3_pointers_moved=moved, col3_pg_types=len(types) - len(no_col3), types_without_col3=no_col3,
               col3_moved=gapped, added_taps_moved=tap_moves, gap_deferred=deferred, pin_um_buses=pin_norm)
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--tree", required=True)
    ap.add_argument("--types", default=r"^col_")
    ap.add_argument("--gap-um", type=float, default=GAP_UM)
    ap.add_argument("--abutted", action="store_true")
    ap.add_argument("--report")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    if not a.check and not a.out:
        ap.error("PLAN_OUT is required without --check")
    plan = json.load(open(a.plan))
    rep = apply(plan, a.tree, a.types, 0.0 if a.abutted else a.gap_um, write=not a.check, plan_path=a.plan)
    if not a.check:
        with open(a.out, "x") as f:
            json.dump(plan, f, separators=(",", ":"))
            f.write("\n")
        rep["plan_sha256"] = _sha(a.out)
    if a.report:
        with open(a.report, "w") as f:
            json.dump(rep, f, indent=1)
            f.write("\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "col3_views"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
