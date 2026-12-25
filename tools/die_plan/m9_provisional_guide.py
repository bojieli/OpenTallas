#!/usr/bin/env python3
"""m9_provisional_guide.py PLAN OUT.guide --types REGEX [--types REGEX ...] [--half-um 0.54]      (PV-WIDEN 12-06, COORD ruling)

PROVISIONAL die clock guide for layer_budget.type_m9_grant (m8_grant.py) on a plan that has NO routed die clock yet (a widened KV
plan: the clock of record is in the old frame).  m8_grant refuses an M9 grant without die clock guides (check_m9_clock, fail closed);
this tool does not weaken that check: it writes the die clock use the PLAN implies, in OpenROAD write_guides form, so the grant
subtracts it, and it records the lock check that must be run against the real die clock route when that exists.

Rule (frame independent: only the taps of the plan itself are read): for every placed instance of a type matching --types and every
clock tap port of the type (schema.tap_grid ports + early core taps), ONE net `clk_PROVISIONAL_<part>__<port>` with
  * an M9 box 2 x half-um wide centred on the tap x over the FULL instance height (a die leg may reach the tap from N or S), and
  * an M8 box 2 x half-um high centred on the tap y over the FULL instance width (its horizontal partner).
m8_grant.route_demand then reserves the clock NDR tracks (+ 1 guard) of each tap in those bands, on every instance of the type.
Die RESET (OWNER 12-06 "1 yes": the die plan first reserves the M9 tracks its power, clock and reset need): every die reset / START
hop of die_infra.reset_wires that touches a matching instance box is added as `rst_PROVISIONAL_<net>` on the die L route (M8 at the
source y, M9 at the destination x), one track each (m8_grant RESET_NET_RE).  PG straps are not in the guide: m8_grant takes them from
die.pg.  A type whose taps do not solve on a row output that is not normalized yet (stale added-tap sites) is read UNVALIDATED (base
taps + the added_taps rows as written) and listed in OUT.json `taps_unvalidated`; a reset model that does not solve is recorded as
`reset: NOT_MODELLED` with the error, never silently dropped.
NOT modelled: a die trunk that crosses a type without ending on one of its taps.  That is what the lock is for: OUT.json holds
`provisional: true`, the plan sha, the per-type tap counts and the command `m8_grant.py lock --plan PLAN --grant <kit m8_grant.json>
--guide <REAL die clock route guide>`; a die track of the real route on a granted type track is a lock violation (the die routes
elsewhere or the type is rebuilt with the real guide).  A kit built on this guide is a stage-1 candidate, never a die sign-off input."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
DBU = 1000
SCHEMA = "opentallas.m9_provisional_guide.v1"


UNVALIDATED = {}          # type -> why its taps were read without the legality checks (filled by tap_ports)


def tap_ports(P, tn):
    """[(port, x, y)] type frame: grid / density / explicit taps + early core taps.  A type whose validated tap solve refuses
    (ValueError: added-tap site / name of a row output before normalize) is read unvalidated and recorded in UNVALIDATED."""
    import schema as S
    try:
        out = [(n, float(x), float(y)) for n, x, y in S.tap_grid(P, tn)]
    except ValueError as e:
        import taps as TP
        ck = P.types[tn].get("clock", {}) or {}
        mode = ck.get("tap_mode")
        if mode == "density":
            base = [(r[0], float(r[1]), float(r[2])) for r in TP._density_base(P, tn)]
        elif mode == "grid+explicit":
            base = [(n, float(x), float(y)) for n, x, y in S._grid_taps(P, tn)]
        else:
            raise
        out = base + [(f"clk_t{len(base) + i}", float(a["xy"][0]), float(a["xy"][1])) for i, a in enumerate(ck.get("added_taps") or [])]
        UNVALIDATED[tn] = str(e)[:200]
    out += [(r[0], float(r[1]), float(r[2])) for r in S.core_taps(P, tn)]
    return out


def reset_boxes(P, regexes, half_um=0.54, wires=None):
    """{net: boxes} of the die reset / START hops touching an instance of a matching type (die L route: M8 at the source y, M9 at
    the destination x), + the hop count"""
    import die_infra as DI
    wires = wires if wires is not None else DI.reset_wires(P)[1]
    rects = [P.rect(n) for n, q in P.parts.items() if any(re.search(rx, q["type"]) for rx in regexes)]
    G = {}
    for i, (net, _kind, a, b) in enumerate(wires):
        bx = DI.l_rects(tuple(map(float, a)), tuple(map(float, b)), 2 * half_um)
        if any(x0 < r[2] and r[0] < x1 and y0 < r[3] and r[1] < y1 for _, x0, y0, x1, y1 in bx for r in rects):
            G[f"rst_PROVISIONAL_{i}_{re.sub(chr(92) + 'W', '_', net)}"] = bx
    return G, len(wires)


def boxes(P, regexes, half_um=0.54, taps=None):
    """{net: [(layer, x0, y0, x1, y1) um, die frame]} + {type: taps} for the matching placed types"""
    taps = taps or tap_ports
    types = sorted({q["type"] for q in P.parts.values() if any(re.search(rx, q["type"]) for rx in regexes)})
    G, count = {}, {}
    for tn in types:
        tp = taps(P, tn)
        count[tn] = len(tp)
        for part in sorted(n for n, q in P.parts.items() if q.get("type") == tn):
            x0, y0, x1, y1 = P.rect(part)
            for port, tx, ty in tp:
                dx, dy = P.to_die(part, (tx, ty))
                G[f"clk_PROVISIONAL_{part}__{port}"] = [
                    ("M9", max(x0, dx - half_um), y0, min(x1, dx + half_um), y1),
                    ("M8", x0, max(y0, dy - half_um), x1, min(y1, dy + half_um))]
    return G, count


def write_guides(G, path):
    """the dialect die_infra.read_guides reads: net, (, `x0 y0 x1 y1 LAYER` in DBU, )"""
    with open(path, "w") as f:
        for net in sorted(G):
            f.write(net + "\n(\n")
            for L, a, b, c, d in G[net]:
                f.write(f"{round(a * DBU)} {round(b * DBU)} {round(c * DBU)} {round(d * DBU)} {L}\n")
            f.write(")\n")


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    regexes = [a[i + 1] for i, v in enumerate(a) if v == "--types"]
    half = float(a[a.index("--half-um") + 1]) if "--half-um" in a else 0.54
    kv = ("--types", "--half-um", "--repo-root", "--as-plan-path")
    pos = [v for i, v in enumerate(a) if not v.startswith("--") and (i == 0 or a[i - 1] not in kv)]
    if len(pos) != 2 or not regexes:
        raise SystemExit(__doc__.splitlines()[0])
    plan, out = pos
    import schema as S
    raw = json.loads(Path(plan).read_text())
    # --repo-root DIR / --as-plan-path PATH (a gate row: the input is work/apply_N.json, but the repository-relative inputs of the plan
    # - sink bins, hard-core pin tables - live in the gate tree): the tree root and the plan_of_record path the plan is read AS
    if "--repo-root" in a:
        import os
        os.environ["OT_REPO_ROOT"] = str(Path(a[a.index("--repo-root") + 1]).resolve())
    as_path = Path(a[a.index("--as-plan-path") + 1]) if "--as-plan-path" in a else Path(plan)
    P = S.Plan(raw, as_path.absolute())
    UNVALIDATED.clear()
    G, count = boxes(P, regexes, half)
    if not G:
        raise SystemExit(f"m9_provisional_guide: --types {regexes} match no placed type with clock taps")
    n_clock = len(G)
    try:
        R, hops = reset_boxes(P, regexes, half)
        G.update(R)
        reset = dict(state="PROVISIONAL", die_hops=hops, nets_over_types=len(R))
    except Exception as e:  # noqa: BLE001  recorded: the reservation says what it does not hold
        reset = dict(state="NOT_MODELLED", error=f"{type(e).__name__}: {str(e)[:300]}")
    write_guides(G, out)
    doc = dict(schema=SCHEMA, provisional=True, plan=str(Path(plan).resolve()),
               plan_sha256=hashlib.sha256(Path(plan).read_bytes()).hexdigest(),
               guide=str(Path(out).resolve()), guide_sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest(),
               types=regexes, half_um=half, nets=len(G), clock_nets=n_clock, taps_per_type=count, taps_unvalidated=dict(UNVALIDATED),
               reservation=dict(pg="die.pg straps, taken by m8_grant from the plan (not in this guide)", clock="PROVISIONAL (this guide)",
                                reset=reset),
               rule="per placed instance and tap: M9 box at the tap x over the full instance height + M8 box at the tap y over the full width",
               not_modelled="die clock trunks crossing a type without ending on one of its taps; die clock buffers",
               lock=dict(state="PENDING real die clock route",
                         command="m8_grant.py lock --plan PLAN --grant <kit>/m8_grant.json --guide <real die clock route guide>",
                         rule="any die track of the real route on a granted type track = violation: the die routes elsewhere or the type is rebuilt"))
    Path(str(out) + ".json").write_text(json.dumps(doc, indent=1) + "\n")
    print(f"M9-PROVISIONAL-GUIDE types {len(count)} nets {len(G)} taps {sum(count.values())} unvalidated {len(UNVALIDATED)} "
          f"reset {reset['state']} {reset.get('nets_over_types', '')} -> {out} (PROVISIONAL; lock PENDING, {out}.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
