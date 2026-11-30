#!/usr/bin/env python3
"""KV-PCIN row PC-PHY-INGRESS (C-PC-PHY-INGRESS): stage the lane-pad -> PC core input legs of the kv3_pc types.

The measured pc_v1 legs (u_lpad_i_idpc_Q_N_y -> u_kvpc3, -1166 ps at CTS, 62-72 buffers over 2.2 mm) and the PHY return
(i_phy_* -> pc__pi, up to 1.4 mm) had no stages.  Input: a `wire_pipe.ingress_reports` report (core-pin ingress rows UNION
relay_depth core-to-core rows, hop limit 405, --ingress-equal-port pc__pi so every PC takes the same PHY return latency).
Edits: (1) partition_types.<t>.relay_depth = the report's rows; (the report-only ingress_bus
key becomes the row note, so a die tree whose schema predates it still accepts the plan); a port that already takes a
plan clock.core_link_pipe (kv3_pc_v3 qkd_kvs_pcc pc__pc / pc__cfg_stack: bind refuses a second pipe on that sink) gets
its core_link_pipe depth raised by the measured stages instead of a relay_depth row; (2) latency.pc_landing_extra = the pc__pi stage count (the PC
read-landing consumer waits that much longer, kv_static_programme); (3) relay_rank_sites for the position-ID stages whose
source is the ID adder (soft logic: relay_mid.tcl cannot place them) along the channel polyline lane pad -> core
(the KV-INT-R2 11-26 idpc polylines).

usage: rows_kv_pcingress.py IN OUT REPORT INGRESS_REPORT.json"""
import hashlib
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ID_PORTS = {"pc__pc": "pc_pc", "pc__cfg_stack": "pc_cfg_stack"}


def along(poly, f):
    """point at fraction f of the polyline length"""
    seg = [math.dist(a, b) for a, b in zip(poly, poly[1:])]
    d = f * sum(seg)
    for (a, b), n in zip(zip(poly, poly[1:]), seg):
        if d <= n + 1e-9:
            k = d / n if n else 0
            return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        d -= n
    return poly[-1]


def polylines(src, tgt):
    """channel routes lane-pad station -> the four PC cores' ID pins (kv3_pc frame, 1149 x 1521 um)"""
    y_mid, ex = 760.32, 1116.0
    return {0: [src, (src[0], y_mid), (tgt[0][0], y_mid), tgt[0]],
            1: [src, (ex, src[1]), (ex, 238.0), (tgt[1][0], 238.0), tgt[1]],
            2: [src, (ex, src[1]), (ex, 1400.0), (tgt[2][0], 1400.0), tgt[2]],
            3: [src, (src[0], y_mid), (575.0, y_mid), (575.0, 1400.0), (tgt[3][0], 1400.0), tgt[3]]}


def free_point(x, y, blocks, size):
    """nearest point (4 um steps) whose seat window clears every block and the outline margin; None when there is none"""
    w, h = size
    cand = sorted(((dx, dy) for dx in range(-300, 301, 4) for dy in range(-300, 301, 4)),
                  key=lambda d: (abs(d[0]) + abs(d[1]), d))
    for dx, dy in cand:
        px, py = x + dx, y + dy
        if 12 < px < w - 12 and 12 < py < h - 12 and all(
                not (b[0] < px + ox < b[2] and b[1] < py + oy < b[3]) for b in blocks for ox in (-10, 10) for oy in (-4, 12)):
            return round(px, 3), round(py, 3)
    return None


def seats(rows, src, pins, blocks, size):
    """rows = {(core index, port): (D, [bit run, ...])} of the position-ID sink rows; pins = {core index: (x, y)}.
    -> ({rank-site key: record}, {core: [stage points]})"""
    way = polylines(src, pins)
    out, pts = {}, {}
    for (c, port), (d, runs) in sorted(rows.items()):
        if c not in pts or len(pts[c]) != d:
            pts[c] = []
            for j in range(d):
                p = free_point(*along(way[c], (j + 1) / (d + 1)), blocks, size)
                if p is None:
                    raise SystemExit(f"PC-PHY-INGRESS: no free seat for core {c} stage {j}")
                pts[c].append(p)
        half, dy = (4.0, 0.0) if port == "pc__pc" else (1.5, 6.0)
        for r in range(len(runs)):
            for j, (x, y) in enumerate(pts[c]):
                out[f"u_y_xd_kvpc{c}_{ID_PORTS[port]}_{r}_{j}.q"] = dict(
                    line_um=[[round(x - half, 3), round(y + dy, 3)], [round(x + half, 3), round(y + dy, 3)]], order="asc",
                    note="position-ID stage seat (KV-PCIN): channel polyline lane pad -> kvpc " + port)
    return out, pts


def lane_pad(plan, plan_dir, tn):
    """where the position-ID lane ends: its last internal station (pc_v1 landing ring), else the face pins of the bus
    (pc_v3: no station, u_bin / u_lpad sit at the face)"""
    st = [e for e in plan["partition_types"][tn].get("internal_stations") or [] if e.get("conn") == "bus:i_idpc_Q_N_y"]
    if st:
        return tuple(st[0]["to_um"])
    import schema as S
    import street_lanes as SL
    at = list((SL.pins_by_bus(S.Plan(plan, Path(plan_dir) / "plan.json"), tn).get("i_idpc_Q_N_y") or {}).values())
    if not at:
        raise SystemExit(f"PC-PHY-INGRESS {tn}: no i_idpc lane-pad station or face pins to start the ID polyline")
    return (sum(v[0] for v in at) / len(at), sum(v[1] for v in at) / len(at))


def link_pipe_ports(plan, reports):
    """ingress rows whose sink port already carries a clock.core_link_pipe move into that pipe's depth (one config per leaf
    module and port, so every selected type holding the module must need the same stages).  Edits the plan's core_link_pipe
    and drops those rows from the reports.  -> {"<module>.<port>": [old D, new D]}"""
    cfg = (plan.get("clock") or {}).get("core_link_pipe") or {}
    mods = cfg.get("modules") or {}
    need = {}
    for rep in reports:
        tn = rep["type"]
        if not (cfg.get("all") and tn not in (cfg.get("except") or [])) and tn not in (cfg.get("types") or []):
            continue
        mod = {h["inst"]: h.get("module") for h in plan["partition_types"][tn].get("hard_cores") or []}
        keep = []
        for r in rep["rows_data"]:
            m = mod.get(r["inst"])
            if r.get("side") == "sink" and r.get("port") in (mods.get(m) or {}):
                if not r.get("ingress_bus"):
                    raise SystemExit(f"PC-PHY-INGRESS {tn}: core-to-core row on the link-piped port {r['inst']}.{r['port']}")
                need.setdefault((m, r["port"]), {}).setdefault(tn, set()).add(r["D"])
            else:
                keep.append(r)
        rep["rows_data"] = keep
    done = {}
    for (m, port), by_type in sorted(need.items()):
        holders = {tn for tn in plan["partition_types"]
                   if (tn in (cfg.get("types") or []) or cfg.get("all") and tn not in (cfg.get("except") or []))
                   and any(h.get("module") == m for h in plan["partition_types"][tn].get("hard_cores") or [])}
        ds = set().union(*by_type.values())
        old = mods[m][port]
        if holders != set(by_type) or len(ds) != 1 or not isinstance(old, int) or old + max(ds) > 4:
            raise SystemExit(f"PC-PHY-INGRESS: core_link_pipe {m}.{port} (D {old}) cannot take {sorted(ds)} for "
                             f"{sorted(by_type)} of its holders {sorted(holders)}")
        mods[m][port] = old + ds.pop()
        done[f"{m}.{port}"] = [old, mods[m][port]]
    return done


def apply(plan, reports, plan_dir):
    import kit_istations as KI
    import relay_depth as RD
    types = plan["partition_types"]
    link_pipe_ports(plan, reports)
    done = {}
    for rep in reports:
        tn = rep["type"]
        if rep.get("error") or rep.get("overlap") or rep.get("unfixed") or rep.get("skipped"):
            raise SystemExit(f"PC-PHY-INGRESS {tn}: the report is not clean")
        t = types[tn]
        old = {(r["inst"], r.get("port"), tuple(r.get("bits") or ())): r["D"] for r in t.get("relay_depth") or []}
        new = {(r["inst"], r.get("port"), tuple(r.get("bits") or ())): r["D"] for r in rep["rows_data"]}
        lost = sorted(k for k in old if new.get(k, 0) < old[k])
        if lost:
            raise SystemExit(f"PC-PHY-INGRESS {tn}: the report drops or shortens base relay_depth rows {lost[:3]} (re-measure)")
        t["relay_depth"] = [{**{k: v for k, v in r.items() if k != "ingress_bus"},
                             **({"note": "core-pin ingress from face bus " + r["ingress_bus"]} if "ingress_bus" in r else {})}
                            for r in rep["rows_data"]]
        ids = {}
        for r in rep["rows_data"]:
            if r.get("ingress_bus", "").startswith("i_idpc") and r["port"] in ID_PORTS:
                k = (int(r["inst"][4:]), r["port"])
                d, runs = ids.get(k, (r["D"], []))
                ids[k] = (d, runs + [r["bits"]])
        nseat = 0
        if any(p == "pc__pc" for _, p in ids):
            hcs = {h["inst"]: h for h in t["hard_cores"]}
            pins = {}
            for c in sorted({c for c, _ in ids}):
                tab = RD._pin_table(hcs[f"kvpc{c}"], plan_dir)
                xy = [list(tab[p].values()) for p in ID_PORTS]
                cen = [(sum(v[0] for v in q) / len(q), sum(v[1] for v in q) / len(q)) for q in xy]
                pins[c] = ((cen[0][0] + cen[1][0]) / 2, cen[0][1])
            rs, _ = seats(ids, lane_pad(plan, plan_dir, tn), pins, KI.rank_line_blocks(t, halo=8.64), t["outline_um"])
            have = t.get("relay_rank_sites") or {}
            clash = sorted(set(rs) & set(have))
            if clash:
                raise SystemExit(f"PC-PHY-INGRESS {tn}: seat keys already present {clash[:3]}")
            t["relay_rank_sites"] = {**have, **rs}
            nseat = len(rs)
        done[tn] = dict(rows=len(rep["rows_data"]), added=len(new) - len(old), seats=nseat)
    pi = {r["D"] for rep in reports for r in rep["rows_data"] if r.get("port") == "pc__pi"}
    if len(pi) > 1:
        raise SystemExit(f"PC-PHY-INGRESS: pc__pi takes several stage counts {sorted(pi)} (--ingress-equal-port pc__pi)")
    extra = max(pi, default=0)
    lat = plan.setdefault("latency", {})
    lat["pc_landing_extra"] = max(extra, lat.get("pc_landing_extra", 0))
    return done, lat["pc_landing_extra"]


def main(argv):
    src, dst, rep, ing = argv
    raw = open(src, "rb").read()
    plan = json.loads(raw)
    reports = json.loads(Path(ing).read_text())
    done, extra = apply(plan, reports, Path(src).resolve().parent)
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1, ensure_ascii=False)
        f.write("\n")
    json.dump({"row": "PC-PHY-INGRESS", "base_sha256": hashlib.sha256(raw).hexdigest(),
               "ingress_report_sha256": hashlib.sha256(Path(ing).read_bytes()).hexdigest(), "types": done,
               "pc_landing_extra": extra, "intended_drops": []}, open(rep, "w"), indent=1)
    print(f"PC-PHY-INGRESS: {len(done)} types, +{sum(v['added'] for v in done.values())} relay_depth rows, "
          f"{sum(v['seats'] for v in done.values())} ID seats, latency.pc_landing_extra {extra}")


if __name__ == "__main__":
    main(sys.argv[1:])
