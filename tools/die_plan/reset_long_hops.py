#!/usr/bin/env python3
"""reset_long_hops.py PLAN OUT LEDGER [--parts a,b] [--no-pin-move] [--max-cands 6]    (S81-HOPS-RESET 12-11)

Rows for the G0 error "reset wavefront: N partitions have no neighbour rst_o within hop_um (300) of their reset IN pin" (reset_tree.check,
W["long_hops"]).  What the plan fields mean (reset_tree.py):
  reset.in_sites[type]  [x, y] type frame: the reset IN pin (arst_n) of a SOFT type; without an entry the solver picks one of the type's face
                        sites.  partition_types[T].reset.tap_um is the same thing for a HARD type (a hard core's reset pin); it is not read for
                        a soft type, so moving it does nothing for svc_13 / fE0_p1_b0.
  reset.parent_pins     {part: parent}: the part keeps that parent while the parent has a rst_o face site within hop_um - 25 of its IN pin.
  reset.keep_outs       {type: [site]}: the rst_o face sites a type publishes (pins are uniform per type).
  reset.die_relays      {part: {parent, site, sites_um}}: registered relay flops on the L path parent rst_o -> child IN pin; the hop G0 judges
                        is then the longest segment of that chain (each relay is one more release cycle for the part and its subtree).
A part is "long" when its solved parent is farther than hop_um from the IN pin and the declared relay chain still has a segment > hop_um.
Two rows, tried in this order for every long part (the chain is cheaper than a pin move because no type pin changes):
  1. replan_relays: reset_tree.plan_die_relays for that part (every segment <= hop_um - 25, off hard boxes and tap columns); taken only when
     the planned chain is not over_hard.
  2. pin_move: the IN pin of the part's type moves to the face site with the nearest rst_o site of a neighbour (soft partition, any face site;
     candidates ranked by distance, existing published outs first); the part's die_relays entry is dropped; kept at the first candidate whose
     wf_solve parent table puts the part within hop_um.  wf_solve's own "unreachable" list is solver bookkeeping (parts the first Dijkstra
     pass could not seat before the nearest-fallback attach ran; on this die, 351 of 406 parts are in it even when their fallback parent sits
     a few tens of um away) -- NOT the G0 criterion, so it is not read here.  wf_plan's reachable-from-root DFS (the real criterion
     reset_tree.check uses) and the actual consequence for every other part run once, in the final before/after summary and in the caller's
     own G0 run on the written plan: that is the gate a kept pin_move is actually checked against.
"""
import argparse
import copy
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
import reset_tree as RT  # noqa: E402
import schema as S  # noqa: E402
import plan_prov as PROV  # noqa: E402


def load_plan(raw, plan_path):
    return S.Plan(raw, Path(plan_path).parent / "die_plan.json")


def long_parts(P):
    W = RT.wf_plan(P)
    return W, {p: (src, h) for p, src, h in W["long_hops"]}


def replan_relays(P, raw, part, ledger):
    decl, rows = RT.plan_die_relays(P)
    row = next((r for r in rows if r["part"] == part), None)
    if row is None or row["over_hard"] or part not in decl:
        ledger.append(dict(part=part, row="replan_relays", ok=False, why="no chain" if row is None else "over_hard (a hard box on the L path)",
                           planned=row))
        return False
    old = (raw["reset"].get("die_relays") or {}).get(part)
    raw["reset"].setdefault("die_relays", {})[part] = decl[part]
    ledger.append(dict(part=part, row="replan_relays", ok=True, relays_before=len(old["sites_um"]) if old else 0,
                       relays_after=len(decl[part]["sites_um"]), max_segment_um=row["max_segment_um"]))
    return True


def pin_candidates(P, raw, part, sol, hp, limit):
    tn = P.parts[part]["type"]
    cur = tuple(raw["reset"].get("in_sites", {}).get(tn) or sol["choice"][tn])
    used = {q: set(sol["outs"].get(P.parts[q]["type"], [])) for q in P.parts if not P.types[P.parts[q]["type"]].get("hard")}
    cands = []
    for i, s in enumerate(RT.face_sites(P, tn)):
        if abs(s["xy"][0] - cur[0]) + abs(s["xy"][1] - cur[1]) < 1e-3:
            continue
        X, Y = P.to_die(part, s["xy"])
        best = None
        for q, pq in P.parts.items():
            if q == part or P.types[pq["type"]].get("hard"):
                continue
            for j, t in enumerate(RT.face_sites(P, pq["type"])):
                qx, qy = P.to_die(q, t["xy"])
                d = abs(qx - X) + abs(qy - Y)
                if d <= hp - 1e-6:
                    key = (0 if j in used[q] else 1, d, q, j)
                    if best is None or key < best:
                        best = key
        if best:
            cands.append((best, [round(v, 3) for v in s["xy"]]))
    cands.sort()
    return [c for _, c in cands[:limit]]


def pin_move(P, raw, part, plan_path, ledger, limit):
    """Try each candidate IN site in place on the SAME raw (mutate / restore; no deepcopy of the 152 MB die-plan JSON): kept at the
    first candidate whose wf_solve parent table puts `part` within hop_um.  wf_solve's own "unreachable" list is NOT read as a screen
    here: on this die 351 of 406 parts sit in it even at their final, well-within-reach fallback parent (it marks which parts needed
    the nearest-fallback attach in wf_solve's own two-phase assignment, not which parts G0 will flag), so comparing it before/after a
    candidate is noise, not a regression signal.  wf_plan's reachable-from-root DFS (the real criterion reset_tree.check uses) and the
    consequence for every other part run once, in the final before/after summary and in the caller's own G0 run on the written plan:
    that full run is still the gate a kept pin_move is actually checked against."""
    tn = P.parts[part]["type"]
    hp = RT.hop_um(P) - RT.MARGIN_UM
    sol = RT.wf_solve(P)
    had_site = tn in (raw["reset"].get("in_sites") or {})
    old_site = raw["reset"].get("in_sites", {}).get(tn)
    had_relay = part in (raw["reset"].get("die_relays") or {})
    old_relay = raw["reset"].get("die_relays", {}).get(part)

    def restore():
        if had_site:
            raw["reset"]["in_sites"][tn] = old_site
        else:
            raw["reset"].get("in_sites", {}).pop(tn, None)
        if had_relay:
            raw["reset"]["die_relays"][part] = old_relay
        else:
            raw["reset"].get("die_relays", {}).pop(part, None)

    for xy in pin_candidates(P, raw, part, sol, hp, limit):
        raw["reset"].setdefault("in_sites", {})[tn] = xy
        raw["reset"].get("die_relays", {}).pop(part, None)
        try:
            P2 = load_plan(raw, plan_path)
            sol2 = RT.wf_solve(P2)
        except Exception as e:                      # a stale declaration of another part, a native contract: this candidate is out
            ledger.append(dict(part=part, row="pin_move", site=xy, ok=False, why=str(e)[:200]))
            restore()
            continue
        pr = sol2["parent"].get(part)
        ok = bool(pr) and pr[2] <= hp + 1e-6
        ledger.append(dict(part=part, row="pin_move", site=xy, ok=ok, parent=list(pr[:2]) if pr else None,
                           hop_um=pr[2] if pr else None))
        if ok:
            return True
        restore()
    return False


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("out"); ap.add_argument("ledger")
    ap.add_argument("--parts", help="comma list (default: every long part)")
    ap.add_argument("--no-pin-move", action="store_true"); ap.add_argument("--max-cands", type=int, default=6)
    a = ap.parse_args(argv)
    raw = json.loads(Path(a.plan).read_text())
    P = load_plan(raw, a.plan)
    W, longp = long_parts(P)
    want = a.parts.split(",") if a.parts else sorted(longp)
    led = dict(before={p: list(v) for p, v in longp.items()}, rows=[])
    for part in want:
        if part not in longp:
            led["rows"].append(dict(part=part, row="none", ok=True, why="not a long hop"))
            continue
        ok = replan_relays(P, raw, part, led["rows"])
        if not ok and not a.no_pin_move:
            ok = pin_move(P, raw, part, a.plan, led["rows"], a.max_cands)
        P = load_plan(raw, a.plan)
    W2, after = long_parts(P)
    led["after"] = {p: list(v) for p, v in after.items()}
    PROV.stamp(raw, "S81-HOPS-RESET", __file__, a.plan, argv)
    Path(a.out).write_text(json.dumps(raw) + "\n")
    Path(a.ledger).write_text(json.dumps(led, indent=1) + "\n")
    print("reset long hops before:", sorted(longp), "after:", sorted(after))
    return 0 if not after else 1


if __name__ == "__main__":
    sys.exit(main())
