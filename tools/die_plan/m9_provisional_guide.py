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


def tap_ports(P, tn):
    """[(port, x, y)] type frame: grid / density / explicit taps + early core taps"""
    import schema as S
    out = [(n, float(x), float(y)) for n, x, y in S.tap_grid(P, tn)]
    out += [(r[0], float(r[1]), float(r[2])) for r in S.core_taps(P, tn)]
    return out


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
    pos = [v for i, v in enumerate(a) if not v.startswith("--") and (i == 0 or a[i - 1] not in ("--types", "--half-um"))]
    if len(pos) != 2 or not regexes:
        raise SystemExit(__doc__.splitlines()[0])
    plan, out = pos
    import schema as S
    raw = json.loads(Path(plan).read_text())
    P = S.Plan(raw, Path(plan).absolute())
    G, count = boxes(P, regexes, half)
    if not G:
        raise SystemExit(f"m9_provisional_guide: --types {regexes} match no placed type with clock taps")
    write_guides(G, out)
    doc = dict(schema=SCHEMA, provisional=True, plan=str(Path(plan).resolve()),
               plan_sha256=hashlib.sha256(Path(plan).read_bytes()).hexdigest(),
               guide=str(Path(out).resolve()), guide_sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest(),
               types=regexes, half_um=half, nets=len(G), taps_per_type=count,
               rule="per placed instance and tap: M9 box at the tap x over the full instance height + M8 box at the tap y over the full width",
               not_modelled="die clock trunks crossing a type without ending on one of its taps; die clock buffers",
               lock=dict(state="PENDING real die clock route",
                         command="m8_grant.py lock --plan PLAN --grant <kit>/m8_grant.json --guide <real die clock route guide>",
                         rule="any die track of the real route on a granted type track = violation: the die routes elsewhere or the type is rebuilt"))
    Path(str(out) + ".json").write_text(json.dumps(doc, indent=1) + "\n")
    print(f"M9-PROVISIONAL-GUIDE types {len(count)} nets {len(G)} taps {sum(count.values())} -> {out} (PROVISIONAL; lock PENDING, {out}.json)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
