"""Diagnostic envelope from measured r22b primary taps plus matched archived type clock arcs."""
import json
from pathlib import Path
import sys

def load(path):
    return json.loads(Path(path).read_text())

def summarize(items):
    grouped = {}
    for row in items:
        cat = row["class"]
        cur = grouped.setdefault(cat, {"pairs": 0, "max_declared_ps": 0, "max_view_bound_ps": 0, "beyond_80": 0})
        cur["pairs"] += 1
        cur["max_declared_ps"] = max(cur["max_declared_ps"], row["declared_ps"])
        cur["max_view_bound_ps"] = max(cur["max_view_bound_ps"], row["view_bound_ps"])
        cur["beyond_80"] += row["view_bound_ps"] > 80
    return grouped

def offset_fit(rows):
    """Minimax two-corner common per-type offsets via difference constraints."""
    types = sorted({r[k] for r in rows for k in ("src_type", "dst_type")})
    ids = {name: i for i, name in enumerate(types)}

    def feasible(ceiling):
        edges = []
        for row in rows:
            a, b = ids[row["src_type"]], ids[row["dst_type"]]
            low, high = row["view_bound_detail_ps"]
            edges.extend(((a, b, ceiling - high), (b, a, ceiling + low)))
        d = [0.0] * len(types)
        for _ in types:
            changed = False
            for a, b, value in edges:
                if d[b] > d[a] + value + 1e-6:
                    d[b] = d[a] + value
                    changed = True
            if not changed:
                return {t: round(d[i] - min(d), 4) for t, i in ids.items()}
        return None

    low, high = 0.0, max((r["view_bound_ps"] for r in rows), default=0.0) + 1
    for _ in range(32):
        mid = (low + high) / 2
        if feasible(mid) is None:
            low = mid
        else:
            high = mid
    offsets = feasible(high)
    return dict(check_at_80=feasible(80) is not None,
                best_aggregate_ceiling_ps=round(high, 3),
                diagnostic_offsets_ps=offsets)


def solve(plan, libs, files, tools):
    sys.path.insert(0, str(tools))
    import die_sta_related as sta
    sta.CPPR_LCA = True
    types = {r["name"]: r["type"] for r in plan["partitions"]}
    forward_ids = {
        edge["id"].removeprefix("cland_clk__")
        for edge in plan["clock"]["landing_network"]["edges"]
        if edge["kind"] == "clock" and edge["id"].startswith("cland_clk__")
    }
    pairs = {}
    for p in plan["ports"]:
        a, b = p["src"]["part"], p["dst"]["part"]
        if a in types and b in types:
            pairs.setdefault((a, b), set()).add("forwarded" if p["id"] in forward_ids else "plain")
    reports, constraint_rows, plain_constraints = {}, [], []
    for corner, file in files.items():
        meta = load(file)
        ranges = sta.clock_cppr_ranges(meta)
        taps = {r["part"]: r for r in meta["taps"] if r["part"] and r["port"] == f"t_{r['part']}__clk"}
        pin = {typ: row[corner]["pins"]["clk"] for typ, row in libs.items()}
        rows = []
        for a, b in pairs:
            at, bt = types[a], types[b]
            if a not in taps or b not in taps or at not in pin or bt not in pin:
                continue
            launch, capture = taps[a], taps[b]
            lo, hi, _, _ = sta.ca_pair_interval(launch, capture, a, b, ranges)
            va, vb = pin[at], pin[bt]
            bound_lo = lo + vb["min_rise"] - va["max_rise"]
            bound_hi = hi + vb["max_rise"] - va["min_rise"]
            cls = ("same-type/" if at == bt else "unlike-type/") + (
                "same-region" if launch["cppr_node"] == capture["cppr_node"] else "cross-region")
            mode = "+".join(sorted(pairs[(a, b)]))
            rows.append(dict(src=a, dst=b, src_type=at, dst_type=bt, mode=mode, **{"class": cls},
                             declared_ps=round(max(abs(lo), abs(hi)), 3),
                             view_bound_ps=round(max(abs(bound_lo), abs(bound_hi)), 3),
                             view_bound_detail_ps=[round(bound_lo, 3), round(bound_hi, 3)],
                             insertion_midpoint_delta_ps=round(0.5 * (vb["min_rise"] + vb["max_rise"] - va["min_rise"] - va["max_rise"]), 3)))
        constraint_rows.extend(rows)
        with_plain = [row for row in rows if "plain" in row["mode"]]
        plain_constraints.extend(with_plain)
        midpoints = {typ: 0.5 * (row["min_rise"] + row["max_rise"]) for typ, row in pin.items()}
        groups = sorted(midpoints, key=midpoints.get)
        reports[corner] = {
            "path": str(file),
            "pairs": len(rows),
            "specialized_pairs": 0,
            "aggregate_warning": "The primary clk aggregate min/max is not the related data-pin launch/capture latency; view_bound widens both endpoints, and is deliberately not a measured path or a rejection criterion.",
            "primary_taps": len(taps),
            "total_plan_pairs": len(pairs),
            "by_class": summarize(rows),
            "forwarded_only_pairs": sum(r["mode"] == "forwarded" for r in rows),
            "plain_pairs": len(with_plain),
            "plain_only_pairs": sum(r["mode"] == "plain" for r in rows),
            "plain_by_class": summarize(with_plain),
            "worst_plain_pair": max(with_plain, key=lambda r: r["view_bound_ps"], default=None),
            "aggregate_insertion_span_ps": round(max(midpoints.values())-min(midpoints.values()), 3),
            "aggregate_insertion_extrema": [groups[0], groups[-1]],
            "max_direct_pair_midpoint_delta_ps": max((abs(r["insertion_midpoint_delta_ps"]) for r in rows), default=None),
            "minimum_archived_clk_tree_early_ps": min(row["min_rise"] for row in pin.values()),
            "maximum_archived_clk_tree_late_ps": max(row["max_rise"] for row in pin.values()),
            "worst_aggregate_bounds": sorted(rows, key=lambda r: r["view_bound_ps"], reverse=True)[:12],
        }
    reports["common_type_offset_fit_all_primary_roots_only"] = offset_fit(constraint_rows)
    reports["common_type_offset_fit_plain"] = offset_fit(plain_constraints) if plain_constraints else None
    return reports

def main():
    plan, libs, tt, ff, tools, out = map(Path, sys.argv[1:7])
    report = solve(load(plan), load(libs), {"tt": tt, "ff": ff}, tools)
    out.write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    for corner, row in report.items():
        print(corner, {k:v for k,v in row.items() if k not in ("aggregate_warning", "worst_aggregate_bounds")} if row else row)
if __name__ == "__main__":
    main()
