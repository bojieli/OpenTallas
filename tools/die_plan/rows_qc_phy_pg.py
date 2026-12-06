#!/usr/bin/env python3
"""QC PHY-PG row (COORD 12-06, PWR-PRECHECK): a VDDPHY supply region per QC PHY macro, modelled on the S81 / KV / HEAD die.pg.domains.

The QC plan (plan_roll_qwen_compute_r00*) has die.pg.domains absent, so gen_phys.phy_pg_domains() is empty for coll_ucie, phy_serdes,
phy_serdes_b and phy_ucie_kv: their PHY views carry VDD/VSS only on M4 under blanket M1-M5 OBS, no tile strap can land, and pg_precheck
reports them UNPOWERED.  With a domain over the PHY body the kit gets the ot_phy_pg_K region grid + ot_phy_pg_K_macro grid
(gen_phys, PHY PG hook) and pg_precheck judges the macro on that grid.

The row adds ONLY (1) die.pg.domains: one domain per placed PHY macro (rect = its die.io window, i.e. the PHY body (ucie) or partition (serdes), bumps = the same rect,
45 um power_ground rows, M8/M9 VDDPHY/VSS die grid as the KV domains) and (2) phy_pg_macros = [macro inst] on the four types.  Nothing
else of the plan is touched.  A plan that already has die.pg.domains is refused (the row is not an overlay).

usage: rows_qc_phy_pg.py IN OUT REPORT [--types T,T,..]"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
TYPES = ("coll_ucie", "phy_serdes", "phy_serdes_b", "phy_ucie_kv")
GRID = [dict(layer=ly, nets=["VDDPHY", "VSS"], offset_um=4.32, pitch_um=8.64, width_um=0.48) for ly in ("M8", "M9")]
NOTE = ("PWR-PRECHECK 12-06 (COORD): separate PHY supply for the QC PHY macro; its view carries VDD/VSS on M4 under blanket M1-M5 OBS, so the "
        "tile grid cannot power it (pg_precheck UNPOWERED); same form as the KV / S81 PHY domains; 45-um bump assumption retained, not vendor "
        "escape qualification")


def phy_macro(ptype):
    """the type's one placed PHY macro: the placed content whose module is the type's PHY (hard, origin + outline)"""
    c = [x for x in ptype.get("contents", []) if x.get("origin_um") and x.get("outline_um")
         and ("_phy" in x.get("module", "") or x.get("module") == ptype.get("module"))]
    if len(c) != 1:
        raise SystemExit(f"QC-PHY-PG: expected one placed PHY macro in the type, found {[x.get('inst') for x in c]}")
    return c[0]


def apply(plan, types=TYPES, windows=None):
    die_pg = plan["die"].setdefault("pg", {})
    if die_pg.get("domains"):
        raise SystemExit("QC-PHY-PG: die.pg.domains already present; this row only adds the first domains")
    import schema as S
    P = S.Plan(plan, Path("."))
    win = {}
    for w in (plan["die"].get("io") or windows or []):          # die.io, else the plan dir's die_io.json sidecar (G0 reads it the same way)
        win.setdefault(w.get("part"), []).append(w)
    doms, done = [], {}
    for tn in types:
        t = plan["partition_types"][tn]
        mac = phy_macro(t)
        x0, y0 = mac["origin_um"]
        w, h = mac["outline_um"]
        insts = sorted(n for n, p in P.parts.items() if p["type"] == tn)
        if not insts:
            raise SystemExit(f"QC-PHY-PG: type {tn} has no placed partition")
        for n in insts:
            if len(win.get(n, [])) != 1:
                raise SystemExit(f"QC-PHY-PG: partition {n} needs exactly one die.io window (found {len(win.get(n, []))})")
            r = [float(v) for v in win[n][0]["rect_um"]]          # the window is the PHY body (ucie) or its partition (serdes): the domain covers it
            doms.append(dict(name=f"phy_{n}", nets=["VDDPHY", "VSS"], io=[win[n][0]["name"]], rect_um=r,
                             bumps=dict(pitch_um=45.0, rect_um=list(r), use="power_ground", note=NOTE), grid=[dict(g) for g in GRID], note=NOTE))
        t["phy_pg_macros"] = [mac["inst"]]
        done[tn] = dict(macro=mac["inst"], module=mac["module"], partitions=insts)
    die_pg["domains"] = doms
    return done, doms


def main(argv):
    src, dst, rep = argv[:3]
    types = tuple(argv[4].split(",")) if len(argv) > 4 and argv[3] == "--types" else TYPES
    raw = Path(src).read_bytes()
    plan = json.loads(raw)
    side = Path(src).resolve().parent / "die_io.json"
    done, doms = apply(plan, types, json.loads(side.read_text()) if side.is_file() else None)
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
        f.write("\n")
    Path(rep).write_text(json.dumps(dict(row="QC-PHY-PG", base_sha256=hashlib.sha256(raw).hexdigest(), types=done,
                                         domains=[d["name"] for d in doms]), indent=1) + "\n")
    print(f"QC-PHY-PG: {len(doms)} domains over {len(done)} types")


if __name__ == "__main__":
    main(sys.argv[1:])
