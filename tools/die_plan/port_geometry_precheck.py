#!/usr/bin/env python3
"""Port-geometry precheck: the G0 schema rule 'port/src type/dst type geometry != ... in the die frame', run alone.

    python3 tools/die_plan/port_geometry_precheck.py PLAN [--json OUT.json] [--detail N]

Loads PLAN with schema.Plan and, for every port (= abutting pair), applies schema.port_geom_conflicts, the SAME function
schema.validate() (G0) uses to produce those errors, so the numbers match the G0 report by construction.  Adds what the
G0 message lacks: the src / dst TYPE names and the die-frame offset.  Needs no bind, no views, no check.py run; read-only.

Output: table grouped by (src type, dst type, face, die-frame offset in um = dst window lo - src window lo) with the
number of ports and of G0 errors; then the totals by port family.  Exit 1 if any pair is off (or the plan fails the
structure check), 0 otherwise.
"""
import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent / "autopilot"))      # schema.Plan -> landing_contract -> gen_phys imports goal_table
import schema as S  # noqa: E402


def family(pid):
    """port id -> family: leading tokens up to the first token with a digit, that token with digits -> '*'
    (rt_W1_in_0__4 -> rt_W*, up_s_3__0 -> up_s, x_W1_out__0 -> x_W*)."""
    out = []
    for tok in re.sub(r"__\d+$", "", pid).split("_"):
        if re.search(r"\d", tok):
            out.append(re.sub(r"\d+.*$", "", tok) + "*")
            break
        out.append(tok)
    return "_".join(out)


def _type_of(P, part):
    return "DIE" if part == S.DIE_PART else P.parts[part]["type"]


def scan(raw):
    """-> (rows, n_ports, n_errors).  One row per port with at least one geometry conflict."""
    P = S.Plan(raw)
    rows, nports, nerr = [], 0, 0
    for pr in raw["ports"]:
        nports += 1
        conf = S.port_geom_conflicts(P, pr)
        if not conf:
            continue
        nerr += len(conf)
        geoms = dict(S.port_geom_decls(P, pr))
        a, b = geoms.get("src type"), geoms.get("dst type")
        if not (a and b):                       # one-sided type geometry: compare as the schema paired them
            _, a, _, b = conf[0]
        if a[0] != b[0]:
            kind = f"face {a[0]}->{b[0]}"
        elif a[2] != b[2] or a[3] != b[3]:
            kind = "layers/order"
        else:
            kind = "window"
        d_lo, d_hi = b[1][0] - a[1][0], b[1][1] - a[1][1]
        rows.append(dict(port=pr["id"], family=family(pr["id"]), src_type=_type_of(P, pr["src"]["part"]),
                         dst_type=_type_of(P, pr["dst"]["part"]), src_part=pr["src"]["part"],
                         dst_part=pr["dst"]["part"], face=a[0], kind=kind, offset_um=round(d_lo, 3),
                         size_delta_um=round(d_hi - d_lo - (a[1][1] - a[1][0]), 3), g0_errors=len(conf)))
    return rows, nports, nerr


def group(rows):
    g = defaultdict(lambda: dict(ports=0, g0_errors=0, examples=[]))
    for r in rows:
        k = (r["src_type"], r["dst_type"], r["face"], r["kind"], r["offset_um"])
        e = g[k]
        e["ports"] += 1
        e["g0_errors"] += r["g0_errors"]
        if len(e["examples"]) < 2:
            e["examples"].append(r["port"])
    return g


def render(rows, nports, nerr, detail=0):
    g = group(rows)
    out = [f"PORT-GEOMETRY-PRECHECK ports {nports}  ports off {len(rows)}  G0 errors {nerr}"]
    out.append(f"{'src type':34} {'dst type':34} {'face':4} {'kind':12} {'offset um':>10} {'ports':>5} {'G0err':>5}  example")
    for k, e in sorted(g.items(), key=lambda kv: (-kv[1]["ports"], kv[0])):
        out.append(f"{k[0]:34} {k[1]:34} {k[2]:4} {k[3]:12} {k[4]:10.3f} {e['ports']:5d} {e['g0_errors']:5d}  "
                   + ",".join(e["examples"]))
    for title, key in (("offset um", lambda r: r["offset_um"]), ("face", lambda r: r["face"]),
                       ("family", lambda r: r["family"]),
                       ("types", lambda r: tuple(sorted({r["src_type"], r["dst_type"]})))):
        c, ce = Counter(), Counter()
        for r in rows:
            c[key(r)] += 1
            ce[key(r)] += r["g0_errors"]
        out.append(f"BY {title}: " + "; ".join(f"{k}: {c[k]} ports/{ce[k]} err" for k in sorted(c, key=lambda k: (-c[k], str(k)))))
    for r in rows[:detail]:
        out.append("  " + json.dumps(r))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("--json", help="write rows + groups here")
    ap.add_argument("--detail", type=int, default=0, help="also print the first N per-port rows")
    a = ap.parse_args(argv)
    raw = S.load(a.plan)
    errs = S.validate_structure(raw)
    if errs:
        print("PORT-GEOMETRY-PRECHECK structure errors:", *errs[:20], sep="\n  ")
        return 1
    rows, nports, nerr = scan(raw)
    print(render(rows, nports, nerr, a.detail))
    if a.json:
        g = group(rows)
        Path(a.json).write_text(json.dumps(dict(plan=str(a.plan), ports=nports, ports_off=len(rows), g0_errors=nerr,
                                                groups=[dict(src_type=k[0], dst_type=k[1], face=k[2], kind=k[3],
                                                             offset_um=k[4], **v) for k, v in g.items()],
                                                rows=rows), indent=1))
    return 1 if rows else 0


if __name__ == "__main__":
    sys.exit(main())
