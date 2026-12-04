"""Passes for a type split (first customer: LEP0N-EAST-SPLIT-1).  Input = the STOCK type_split.py output (plan +
sidecar), which leaves the two pieces' landing rows RAW_RECOMPOSE_REQUIRED.

  legalise     local reset taps of the pieces: inside the outline, off blockages, distinct from every clock tap
  scoped       compose the landing network on the whole split plan (existing generator), then keep ONLY the two pieces'
               rows; every other type of plan and sidecar stays byte-identical (checked)

    python3 split_pieces.py --plan plan_c.json --sidecar side.json --pieces R,H --tools DIR --out DIR"""
import argparse
import contextlib
import copy
import hashlib
import io
import json
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE))
sys.path.append(str(HERE.parent / "autoloop"))


class SplitPassError(ValueError):
    pass


def canon(v):
    return json.dumps(v, sort_keys=True)


def canon_sha(v):
    return hashlib.sha256(canon(v).encode()).hexdigest()


def under(name, prefix):
    """literal hierarchical membership (never a regex: brackets in instance names are characters, not classes)"""
    return name == prefix or (name.startswith(prefix) and name[len(prefix)] in "./[")


def check_assignment(base_type, pieces, assign):
    """assign = {literal instance prefix: piece type}.  Every hard core of the unsplit type must match exactly one
    prefix, every prefix must match something, and each piece must hold exactly the cores assigned to it.
    pieces = {piece type: its type dict}.  -> {prefix: matched count}"""
    names = [c["inst"] for c in base_type.get("hard_cores", [])]
    count = {p: 0 for p in assign}
    want = {t: set() for t in pieces}
    for n in names:
        hit = [p for p in assign if under(n, p)]
        if len(hit) != 1:
            raise SplitPassError(f"hard core {n} matches {len(hit)} of the assigned prefixes")
        count[hit[0]] += 1
        want[assign[hit[0]]].add(n)
    empty = [p for p, c in count.items() if not c]
    if empty:
        raise SplitPassError(f"assigned prefix matches no hard core: {empty}")
    for tn, t in pieces.items():
        got = {c["inst"] for c in t.get("hard_cores", [])}
        if got != want[tn]:
            raise SplitPassError(f"{tn}: holds {len(got)} hard cores, assignment says {len(want[tn])} "
                                 f"(missing {sorted(want[tn] - got)[:3]}, foreign {sorted(got - want[tn])[:3]})")
    return count


def legalise_taps(plan, pieces, S, RT, plan_path):
    """move a piece's reset.local_taps_um entries that collide with a clock tap / another entry / a blockage to the
    nearest free site on the 2.16-um grid.  -> [dict(type, from, to)]"""
    moved = []
    P = S.Plan(copy.deepcopy(plan), plan_path)
    for tn in pieces:
        t = plan["partition_types"][tn]
        extra = t.get("reset", {}).get("local_taps_um", [])
        if not extra:
            continue
        w, h = t["outline_um"]
        clear = RT.CLEAR_UM
        boxes = RT.blockages(P.types[tn])
        taken = [(a, b) for _, a, b in RT._taps(P, tn)]

        def free(x, y):
            return (clear <= x <= w - clear and clear <= y <= h - clear
                    and RT._free((x, y), boxes, (clear, clear, w - clear, h - clear))
                    and not any(abs(x - a) < 1e-6 and abs(y - b) < 1e-6 for a, b in taken))
        for j, (x, y) in enumerate(extra):
            if not free(x, y):
                new = None
                for k in range(1, 400):
                    d = round(k * 2.16, 6)
                    for dx, dy in ((0, d), (d, 0), (0, -d), (-d, 0), (d, d), (-d, d), (d, -d), (-d, -d)):
                        if free(round(x + dx, 6), round(y + dy, 6)):
                            new = [round(x + dx, 6), round(y + dy, 6)]
                            break
                    if new:
                        break
                if not new:
                    raise SplitPassError(f"{tn}: no legal reset tap site near {[x, y]}")
                moved.append(dict(type=tn, **{"from": [x, y], "to": new}))
                extra[j] = new
                x, y = new
            taken.append((x, y))
    return moved


def port_windows(plan, tn):
    """[dict(face, window_um)] in the type frame from the die ports of the type's (R0) partitions: a turned or split bus
    carries its geometry on the port, not on the type bus"""
    opp = {"N": "S", "S": "N", "E": "W", "W": "E"}
    own = {p["name"]: p["origin_um"] for p in plan["partitions"] if p["type"] == tn and p.get("orient", "R0") == "R0"}
    out = []
    for pr in plan["ports"]:
        if "face" not in pr or "window_um" not in pr:
            continue
        for side in ("src", "dst"):
            origin = own.get(pr[side]["part"])
            if origin is None:
                continue
            face = pr["face"] if side == "src" or pr["src"]["part"] == "@die" else opp[pr["face"]]
            base = origin[1] if face in "EW" else origin[0]
            out.append(dict(face=face, window_um=[v - base for v in pr["window_um"]]))
    return out


def pin_keepouts(t, depth=10.8):
    """the strip in front of every bus pin window of the type: a hard core there blocks the pins' access"""
    w, h = t["outline_um"]
    out = []
    for b in t.get("buses", []) + t.get("_port_windows", []):
        if "face" not in b or "window_um" not in b:
            continue
        a, z = b["window_um"]
        out.append({"W": (0.0, a, depth, z), "E": (w - depth, a, w, z), "S": (a, 0.0, z, depth),
                    "N": (a, h - depth, z, h)}[b["face"]])
    return out


def legalise_macros(t, tn, gap=4.32, step=2.16, edge=4.32, tap_clear=8.64):
    """remove hard-core overlaps inside a piece: large macros first, each moved the least distance (multiples of
    `step`, which keeps its track phase) to a site `gap` away from every placed core, `edge` inside the outline and
    clear of the clock tap points.  -> [dict(inst, from, to, um)]"""
    w, h = t["outline_um"]
    taps = [tp["xy"] for tp in t.get("clock", {}).get("taps", []) if "xy" in tp]
    placed, moved = [], []
    keep = pin_keepouts(t)

    def free(x, y, mw, mh):
        if x < edge or y < edge or x + mw > w - edge or y + mh > h - edge:
            return False
        if any(x < c + gap and a < x + mw + gap and y < d + gap and b < y + mh + gap for a, b, c, d in placed):
            return False
        if any(x < c and a < x + mw and y < d and b < y + mh for a, b, c, d in keep):
            return False
        return not any(x - tap_clear < px < x + mw + tap_clear and y - tap_clear < py < y + mh + tap_clear
                       for px, py in taps)
    cores = sorted(t.get("hard_cores", []), key=lambda c: (-c["outline_um"][0] * c["outline_um"][1],
                                                           c["origin_um"][1], c["origin_um"][0], c["inst"]))
    reach = int(max(w, h) / step) + 1
    offsets = sorted(((i, j) for i in range(-int(w / step) - 1, int(w / step) + 2) for j in range(-reach, reach + 1)),
                     key=lambda ij: (abs(ij[0]) + abs(ij[1]), abs(ij[1]), ij))
    for c in cores:
        (x, y), (mw, mh) = c["origin_um"], c["outline_um"]
        for i, j in offsets:
            nx, ny = round(x + i * step, 6), round(y + j * step, 6)
            if free(nx, ny, mw, mh):
                break
        else:
            raise SplitPassError(f"{tn}: no legal site for {c['inst']} ({mw} x {mh}) in {w} x {h}")
        if (nx, ny) != (x, y):
            moved.append({"type": tn, "inst": c["inst"], "from": [x, y], "to": [nx, ny], "um": round(abs(nx - x) + abs(ny - y), 3)})
            c["origin_um"] = [nx, ny]
        placed.append((nx, ny, nx + mw, ny + mh))
    return moved


def pins_of(plan, tn):
    return plan["partition_types"][tn]["clock"].get("landing_contract", {}).get("pins", [])


def keep_sites(plan, base_plan, pieces):
    """a pin the stock split already carries keeps its physical row (hand relay seats survive the recompose);
    only pins new in this compose take the composed site.  -> count restored"""
    n = 0
    for tn in pieces:
        old = {p["name"]: p for p in pins_of(base_plan, tn)}
        rows = pins_of(plan, tn)
        for k, p in enumerate(rows):
            if p["name"] in old and canon(old[p["name"]]) != canon(p):
                rows[k] = copy.deepcopy(old[p["name"]])
                n += 1
    return n


def seat_relays(plan, existing=()):
    """one origin driving several relay partitions: each further cland_relay__<part> edge gets its own out pin
    cland_rstart_out_<n> (existing form, clock_landings.py), seated on the face that abuts <part>, with <part>'s
    cland_rstart_in directly opposite.  Only abutting pairs are seated; others are left as composed."""
    parts = {p["name"]: p for p in plan["partitions"]}
    size = {n: plan["partition_types"][p["type"]]["outline_um"] for n, p in parts.items()}
    edges = [e for e in plan["clock"]["landing_network"]["edges"] if str(e["id"]).startswith("cland_relay__")]
    used, seated = {}, []
    for e in sorted(edges, key=lambda e: (e["id"] not in existing, e["id"])):   # existing relays keep their pin
        a, b = e["src"]["part"], e["dst"]["part"]
        used.setdefault(a, set())
        if e["src"]["bus"] not in used[a]:
            used[a].add(e["src"]["bus"])
            continue
        (ax, ay), (bx, by) = parts[a]["origin_um"], parts[b]["origin_um"]
        if abs(ay - by) > 1e-3 or parts[a].get("orient", "R0") != "R0" or parts[b].get("orient", "R0") != "R0":
            continue
        if abs(ax + size[a][0] - bx) < 1e-3:
            fa, fb = "E", "W"
        elif abs(bx + size[b][0] - ax) < 1e-3:
            fa, fb = "W", "E"
        else:
            continue
        name = f"cland_rstart_out_{len(used[a])}"
        ta, tb = parts[a]["type"], parts[b]["type"]
        src = next(p for p in pins_of(plan, ta) if p["name"] == "cland_rstart_out")
        dst = next(p for p in pins_of(plan, tb) if p["name"] == "cland_rstart_in")
        y = src["xy_um"][1]
        x = {"E": lambda t: round(plan["partition_types"][t]["outline_um"][0] - 2.656, 6), "W": lambda t: 2.656}
        pins_of(plan, ta).append(dict(copy.deepcopy(src), name=name, xy_um=[x[fa](ta), y]))
        dst["xy_um"] = [x[fb](tb), y]
        e["src"]["bus"] = name
        used[a].add(name)
        seated.append(dict(edge=e["id"], pin=name, y_um=y, faces=[fa, fb]))
    return seated


def restore_exports(plan, side, rows, keep_type, pieces, cut_um, axis=0):
    """the raw-reset START export rows the split spec dropped: each goes to the piece that holds its (re-floored) site
    along the cut axis; die uses of a row that moved to another partition are renamed with it (network start_tree and
    sidecar start_pins).  pieces = [keep piece, other piece].  -> [dict(port, piece)]"""
    part_of = {p["type"]: p["name"] for p in plan["partitions"] if p["type"] in pieces}
    done, renamed = [], {}
    for row in rows:
        k = 1 if row["xy_um"][axis] >= cut_um else 0
        tn = pieces[k]
        new = copy.deepcopy(row)
        if k:
            new["xy_um"][axis] = round(new["xy_um"][axis] - cut_um, 6)
        plan["partition_types"][tn].setdefault("reset_start_raw_exports", []).append(new)
        done.append(dict(port=row["port"], piece=tn))
        if tn != keep_type:
            renamed[(part_of[keep_type], row["port"])] = part_of[tn]
    for u in plan["clock"]["landing_network"].get("start_tree", {}).get("uses", []):
        to = renamed.get((u["part"], u["pin"]))
        if to:
            u["part"], u["net"] = to, f"wr_{to}__{u['pin']}"
    for e in side.get("count_aligned", {}).get("start_pins", {}).get("reset_inputs", []):
        to = renamed.get((e["src_part"], e.get("src_port")))
        if to:
            e["src_part"], e["net"] = to, f"wr_{to}__{e['src_port']}"
    return done


def shift_stacks(t, tn, offset_um, axis=0):
    """clock.reserved_sites_um stack windows a split left in the unsplit frame (the rect moved, stack_um did not):
    translate them by the piece offset; anything still outside its rect is an error.  -> count moved"""
    n = 0

    def inside(s, r):
        return s[0] >= r[0] - 1e-3 and s[1] >= r[1] - 1e-3 and s[2] <= r[2] + 1e-3 and s[3] <= r[3] + 1e-3
    for row in t.get("clock", {}).get("reserved_sites_um", []):
        st = row.get("stack_um") or []
        for s in ([st] if st and isinstance(st[0], (int, float)) else st):
            if inside(s, row["rect_um"]):
                continue
            moved = list(s)
            moved[axis] = round(moved[axis] - offset_um, 6)
            moved[axis + 2] = round(moved[axis + 2] - offset_um, 6)
            if not inside(moved, row["rect_um"]):
                raise SplitPassError(f"{tn}: reserved stack window {s} outside its rect {row['rect_um']} (also after "
                                     f"the piece offset {offset_um})")
            s[:] = moved
            n += 1
    return n


def derive_exports(plan, old_plan_path, tools, workdir, env_root):
    """head_reset_exports.py fix OLD IN OUT (existing generator): re-derive every export row and its pin from the
    solved reset tree.  -> (plan, log tail)"""
    src, out = Path(workdir) / "exports_in.json", Path(workdir) / "exports_out.json"
    src.write_text(json.dumps(plan))
    tool = Path(tools).parent / "s81_head" / "head_reset_exports.py"
    env = dict(os.environ)
    if env_root:
        env["OT_PLAN_ROOT"] = os.pathsep.join(x for x in (str(env_root), env.get("OT_PLAN_ROOT")) if x)
    r = subprocess.run([sys.executable, "-B", str(tool), "fix", str(old_plan_path), str(src), str(out)],
                       capture_output=True, text=True, env=env)
    if r.returncode or not out.is_file():
        raise SplitPassError("head_reset_exports fix: " + (r.stderr or r.stdout)[-500:])
    log = [x for x in r.stdout.splitlines() if x and not x.startswith("TAP-LIMIT")]
    return json.loads(out.read_text()), log


def restore_straps(plan, refloored, keep_type, pieces, cut_um, axis=0):
    """count / id strap pin sites the split dropped: same strap name, the re-floored site in the piece's frame"""
    n = 0
    for k, tn in enumerate(pieces):
        t, off = plan["partition_types"][tn], cut_um if k else 0.0
        for key in ("count_straps", "id_straps"):
            old = {x["name"]: x for x in refloored["partition_types"][keep_type].get(key, [])}
            for strap in t.get(key, []):
                src = old.get(strap["name"])
                if not src or "sites_um" in strap or "sites_um" not in src:
                    continue
                sites = [list(p) for p in src["sites_um"]]
                for p in sites:
                    p[axis] = round(p[axis] - off, 6)
                if all(0 <= p[axis] <= t["outline_um"][axis] for p in sites):
                    strap.update(sites_um=sites, **({"layer": src["layer"]} if "layer" in src else {}))
                    n += 1
    return n


def legalise_stations(t, tn, step=2.16, reach=405.0, sweeps=3):
    """internal station sites inside a hard core are re-seated: each takes the free point that minimises the longer of
    its two legs (swept over the chain).  No station is added or removed.  -> (moved rows, longest leg after)"""
    w, h = t["outline_um"]
    boxes = [(c["origin_um"][0], c["origin_um"][1], c["origin_um"][0] + c["outline_um"][0],
              c["origin_um"][1] + c["outline_um"][1]) for c in t.get("hard_cores", [])]
    taken = {tuple(p) for x in t.get("internal_stations", []) for p in x.get("regs_um", [])}

    def inside(x, y):
        return any(a - 1e-6 < x < c + 1e-6 and b - 1e-6 < y < d + 1e-6 for a, b, c, d in boxes)

    def man(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    moved, worst = [], 0.0
    for row in t.get("internal_stations", []):
        regs = row.get("regs_um", [])
        bad = [i for i, (x, y) in enumerate(regs) if inside(x, y)]
        ends = "from_um" in row and "to_um" in row
        if bad:
            before = {i: list(regs[i]) for i in bad}
            lo = [min(p[k] for p in [row["from_um"], row["to_um"], *regs]) - reach for k in (0, 1)]
            hi = [max(p[k] for p in [row["from_um"], row["to_um"], *regs]) + reach for k in (0, 1)]
            free = [(round(i * step, 6), round(j * step, 6))
                    for i in range(max(1, int(lo[0] / step)), int(min(hi[0], w - step) / step) + 1)
                    for j in range(max(1, int(lo[1] / step)), int(min(hi[1], h - step) / step) + 1)]
            free = [p for p in free if not inside(*p)]
            if not free:
                raise SplitPassError(f"{tn}: no free site for the stations of {row['conn']}")
            for _ in range(sweeps):
                for i in bad:
                    prev = regs[i - 1] if i else (row["from_um"] if ends else before[i])
                    nxt = regs[i + 1] if i + 1 < len(regs) else (row["to_um"] if ends else before[i])
                    best = min((p for p in free if p not in taken or list(p) == regs[i]),
                               key=lambda p: (max(man(prev, p), man(p, nxt)), man(p, before[i]), p))
                    taken.discard(tuple(regs[i]))
                    regs[i] = list(best)
                    taken.add(best)
            moved += [{"type": tn, "conn": row["conn"], "from": before[i], "to": regs[i]} for i in bad]
        if ends:
            chain = [row["from_um"], *regs, row["to_um"]]
            worst = max([worst] + [man(a, b) for a, b in zip(chain, chain[1:])])
    return moved, round(worst, 3)


def apply_constant_edits(plan, edits):
    """head_loops plan_edits [{type, inst, param, old, new}] on contents params; a value that is not `old` is an error"""
    for e in edits:
        hit = [c for c in plan["partition_types"][e["type"]].get("contents", []) if c["inst"] == e["inst"]]
        if len(hit) != 1:
            raise SplitPassError(f"{e['type']}.{e['inst']}: constant edit target not found")
        have = hit[0].setdefault("params", {}).get(e["param"])
        if have is not None and int(have) not in (e["old"], e["new"]):
            raise SplitPassError(f"{e['type']}.{e['inst']}.{e['param']} is {have}, expected {e['old']}")
        hit[0]["params"][e["param"]] = str(e["new"]) if isinstance(have, str) or have is None else e["new"]
        # the native stage groups record the parameters of their content and the placement step requires equality
        ng = plan["partition_types"][e["type"]].get("clock", {}).get("landing_contract", {}).get("native_stage_groups")
        if ng:
            for head in ng.get("contents", [ng]):
                if head.get("content") == e["inst"] and "params" in head:
                    head["params"] = copy.deepcopy(hit[0]["params"])
    return len(edits)


def credit_loops(plan, tool, workdir, plan_path):
    """head_loops.py derive (the credit-loop lag consumer) on the candidate: a round trip above the hard maximum is a
    compile refusal naming the lanes; otherwise the constant it asks for is written into the plan.  -> report"""
    import gen
    import schema as S
    with contextlib.redirect_stdout(io.StringIO()):
        table = gen.latency_table(S.Plan(copy.deepcopy(plan), plan_path))
    plan["latency"] = dict(lanes=table)
    src, lanes, rec = (Path(workdir) / n for n in ("loops_plan.json", "loops_lanes.json", "loops_record.json"))
    src.write_text(json.dumps(plan))
    lanes.write_text(json.dumps(dict(lanes=table)))
    r = subprocess.run([sys.executable, "-B", str(tool), "derive", "--plan", str(src), "--lane-cycles", str(lanes),
                        "--out", str(rec)], capture_output=True, text=True)
    if not rec.is_file():
        raise SplitPassError("credit loops: " + (r.stderr or r.stdout)[-400:])
    k = json.loads(rec.read_text())["kcred"]
    rtt = (r.stdout.strip().splitlines() or [""])[-1]
    if k["need"] > k["hard_max"]:
        over = [lane for lane, left in k.get("station_budget_cycles", {}).items() if left < 0]
        raise SplitPassError(f"credit round trip {k['need']} > hard maximum {k['hard_max']} (lanes {over or '?'}): {rtt}")
    for name in (src, lanes):
        name.unlink()
    changed = apply_constant_edits(plan, k.get("plan_edits", []))
    return dict(need=k["need"], hard_max=k["hard_max"], live=k["live"], station_budget_cycles=k["station_budget_cycles"],
                constant_edits=changed, types_edited=sorted({e["type"] for e in k.get("plan_edits", [])}), summary=rtt)


def declare_drops(base_plan, plan, keep_type, other, split_report, dropped_keys):
    """seal plan[compose_drop_list] (existing COMPOSEDROP form) with ONLY the drops that can be proven: the item is in
    the other piece, renamed with the count conserved, replaced by a cut leg, or named by the split spec.  Everything
    else stays unnamed and PRE keeps failing on it.  -> report"""
    import compose_drop_guard as G
    plan.pop(G.SEALED_KEY, None)
    t0 = base_plan["partition_types"][keep_type]
    ta, tb = plan["partition_types"][keep_type], plan["partition_types"][other]

    def child(root, parts):
        cur = root
        for k in parts:
            ch = G._children(cur)
            ch = {str(a): b for a, b in ch.items()} if ch is not None else None
            if ch is None or str(k) not in ch:
                return None
            cur = ch[str(k)]
        return cur
    taps_conserved = len(t0["clock"].get("taps", [])) == len(ta["clock"].get("taps", [])) + len(tb["clock"].get("taps", []))
    legs = {x["conn"] for x in split_report["types"][keep_type].get("legs", [])}
    leg_buses = {row[1].split(" -> ")[-1].split()[0] for row in split_report.get("gen_leg_leaves", [])}
    lines, unnamed, why = [], [], {}
    for p in G.drops(base_plan, plan):
        text = G.show(p)
        reason = None
        if p[:2] == ("partition_types", keep_type):
            sub = p[2:]
            last = str(sub[-1])
            if child(tb, sub) is not None:
                reason = f"moved to {other}"
            elif len(sub) == 3 and sub[:2] == ("clock", "taps") and taps_conserved:
                reason = "tap renamed by the split (tap count conserved over the pieces)"
            elif len(sub) == 2 and sub[0] == "clock" and sub[1] in dropped_keys:
                reason = "split spec drop_clock_keys"
            elif sub[0] == "internal_stations" and any(f"conn={c}]" in "".join(map(str, sub[:2])) + "]" or c in last for c in legs):
                reason = "replaced by cut legs (type_split report)"
            elif sub[0] == "buses" and last == "leaf" and any(b in str(sub[1]) for b in leg_buses):
                reason = "bus leaf replaced by a generated feed leg"
        if reason:
            lines.append(f"DROP {G.literal_pat(text)}  # {reason}")
            why[reason] = why.get(reason, 0) + 1
        else:
            unnamed.append(text)
    if lines:
        plan[G.SEALED_KEY] = lines
    return dict(declared=len(lines), by_reason=why, unnamed=len(unnamed), unnamed_paths=unnamed)


BAND_ATTRS = ("ring_place", "dsel_cone")


def restore_band_attrs(plan, side, base_plan, base_type, pieces):
    """the composed landing bands of a piece lose ring_place / dsel_cone of the unsplit type's bands (H place probe stopped
    on kit_preflight ring_ff): copy them back by band name, in the piece plan and in the sidecar.  -> [(piece, band, attr)]"""
    src = base_plan["partition_types"][base_type]["clock"]["landing_contract"]["bands"]
    done = []
    for tn in pieces:
        for bands in (plan["partition_types"][tn]["clock"]["landing_contract"]["bands"],
                      side["collector"]["types"][tn]["bands"]):
            for name, band in bands.items():
                for a in BAND_ATTRS:
                    if name in src and a in src[name] and a not in band:
                        band[a] = copy.deepcopy(src[name][a])
                        done.append((tn, name, a))
    return done


def phase_bind_clone(phase_bind, source_part, new_part, why):
    """reset_entry record for a part the bind never saw: a CLONE of the source part's record, labelled; NOT a measurement
    (the phase score needs the die clock arrivals at the new part's entry cell)"""
    out = copy.deepcopy(phase_bind)
    rec = copy.deepcopy(out["reset_entry"][source_part])
    rec["provenance"] = f"CLONE of {source_part}, not measured: {why}"
    out["reset_entry"][new_part] = rec
    return out


def graft(base_plan, base_side, full_plan, full_side, pieces):
    """-> (plan, sidecar, report): the stock split output with only the pieces' composed rows taken from the full
    compose.  Network edges are the full compose's only where an end touches a piece."""
    plan, side = copy.deepcopy(base_plan), copy.deepcopy(base_side)
    names = {p["name"] for p in plan["partitions"] if p["type"] in pieces}
    extra_types = set(full_plan["partition_types"]) - set(plan["partition_types"])
    if extra_types:
        raise SplitPassError(f"compose cloned types {sorted(extra_types)[:4]}: pieces are not uniform hardware")
    for tn in pieces:
        t, f = plan["partition_types"][tn], full_plan["partition_types"][tn]
        if "buses" in f:
            t["buses"] = copy.deepcopy(f["buses"])
        if "count_straps" in f:             # per strap: composed fields over the split's (sites / layer survive)
            old_s = {x["name"]: x for x in t.get("count_straps", [])}
            t["count_straps"] = [dict(old_s.get(x["name"], {}), **copy.deepcopy(x)) for x in f["count_straps"]]
        if "landing_contract" in f["clock"]:    # keys compose does not produce (native_stage_groups ...) survive
            t["clock"]["landing_contract"] = dict(t["clock"].get("landing_contract", {}),
                                                  **copy.deepcopy(f["clock"]["landing_contract"]))
            t["clock"]["landing_contract"].pop("status", None)
        if "edge_clocks" in f["clock"]:
            t["clock"]["edge_clocks"] = copy.deepcopy(f["clock"]["edge_clocks"])
        side["collector"]["types"][tn] = copy.deepcopy(full_side["collector"]["types"][tn])
        side["collector"].setdefault("tree_bus", {})[tn] = full_side["collector"].get("tree_bus", {}).get(tn)
    for pn in names:
        for key in ("parts", "base_type_by_part"):
            if pn in full_side["collector"].get(key, {}):
                side["collector"].setdefault(key, {})[pn] = copy.deepcopy(full_side["collector"][key][pn])
    old = {e["id"]: e for e in plan["clock"]["landing_network"]["edges"]}
    new = {e["id"]: e for e in full_plan["clock"]["landing_network"]["edges"]}
    touches = lambda e: e["src"]["part"] in names or e["dst"]["part"] in names  # noqa: E731
    changed_far = [k for k in set(old) | set(new)
                   if canon(old.get(k)) != canon(new.get(k)) and not touches(old.get(k) or new.get(k))]
    merged = [e for k, e in old.items() if not touches(e)] + [e for e in new.values() if touches(e)]
    plan["clock"]["landing_network"]["edges"] = merged
    restored = keep_sites(plan, base_plan, pieces)
    relays = seat_relays(plan, {e["id"] for e in old.values()})
    side.pop("recompose_required", None)
    others = [t for t in base_plan["partition_types"] if t not in pieces]
    if any(canon(base_plan["partition_types"][t]) != canon(plan["partition_types"][t]) for t in others) or any(
            canon(base_side["collector"]["types"].get(t)) != canon(side["collector"]["types"].get(t)) for t in others):
        raise SplitPassError("a type outside the pieces changed")
    rep = dict(pin_sites_kept=restored, relays_seated=relays, pieces=sorted(pieces), partitions=sorted(names), edges_before=len(old), edges_after=len(merged),
               edges_changed_touching=sum(canon(old.get(k)) != canon(new.get(k)) for k in set(old) | set(new)) - len(changed_far),
               edges_full_compose_would_change_elsewhere=len(changed_far), other_types_identical=len(others))
    return plan, side, rep


def run(plan_path, side_path, pieces, outdir, observer=None, monitor="region", floor=(), base=None, assign=None, reset_parents=None,
        exports_from=None, cut_um=None, tools=None, split_report=None, dropped_keys=(), die_lock=None, phase_bind=None):
    import clock_landing_plan as LP
    import reset_tree as RT
    import schema as S
    base_plan = json.loads(Path(plan_path).read_text())
    base_side = json.loads(Path(side_path).read_text())
    matched = None
    if assign:
        base_type = json.loads(Path(base).read_text())["partition_types"][pieces[0]]
        matched = check_assignment(base_type, {tn: base_plan["partition_types"][tn] for tn in pieces}, assign)
    if reset_parents:                          # keep the reset wavefront of untouched types: the new piece hangs off its sibling
        base_plan["reset"].setdefault("parent_pins", {}).update(reset_parents)
    work = copy.deepcopy(base_plan)
    floored = []
    for tn in floor:
        t = work["partition_types"][tn]
        floored += legalise_macros(dict(t, _port_windows=port_windows(work, tn)), tn)   # moves t's hard_cores in place
    moved = legalise_taps(work, pieces, S, RT, plan_path)
    base_plan = copy.deepcopy(work)
    obs = dict(observer or base_plan["clock"]["landing_network"]["root_observer"])
    part = obs.pop("part")
    LP.clear_generated_landing_infra(work)
    with contextlib.redirect_stdout(io.StringIO()):
        full_plan, full_side = LP.compose(work, copy.deepcopy(base_side), plan_path=str(plan_path), observer_part=part,
                                          observer=obs, monitor=monitor)
    plan, side, rep = graft(base_plan, base_side, full_plan, full_side, pieces)
    rep["reset_parents"] = reset_parents or {}
    if cut_um:
        rep["reserved_stack_windows_moved"] = shift_stacks(plan["partition_types"][pieces[1]], pieces[1], cut_um)
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    if exports_from:
        rows = json.loads(Path(exports_from).read_text())["partition_types"][pieces[0]].get("reset_start_raw_exports", [])
        rep["exports_restored"] = restore_exports(plan, side, rows, pieces[0], pieces, cut_um)
        before = {tn: canon(t.get("reset_start_raw_exports")) for tn, t in plan["partition_types"].items()}
        # OLD = the split plan itself: a new piece has no entry in the unsplit plan (the tool skips such types), and
        # every other type then re-derives against its own unchanged rows
        old = out / "exports_old.json"
        old.write_text(json.dumps(plan))
        plan, log = derive_exports(plan, old, tools, out, Path(plan_path).parent)
        rep["exports_derived_types_changed"] = [tn for tn, t in plan["partition_types"].items()
                                                if tn not in pieces and canon(t.get("reset_start_raw_exports")) != before[tn]]
        rep["exports_log"] = log[-3:]
        rep["straps_restored"] = restore_straps(plan, json.loads(Path(exports_from).read_text()), pieces[0], pieces, cut_um)
    rep["hard_cores_by_prefix"] = matched
    rep["reset_taps_moved"] = moved
    rep["macros_moved"] = dict(count=len(floored), max_um=max((m["um"] for m in floored), default=0),
                               total_um=round(sum(m["um"] for m in floored), 1), rows=floored)
    moved_st, longest = [], {}
    for tn in pieces:
        m, longest[tn] = legalise_stations(plan["partition_types"][tn], tn)
        moved_st += m
    rep["stations_moved"] = moved_st
    rep["station_longest_leg_um"] = longest
    if base and split_report:
        keys = set(json.loads(Path(split_report).with_name("spec.json").read_text()).get("drop_clock_keys", [])) \
            if Path(split_report).with_name("spec.json").is_file() else set(dropped_keys or ())
        rep["compose_drops"] = declare_drops(json.loads(Path(base).read_text()), plan, pieces[0], pieces[1],
                                             json.loads(Path(split_report).read_text()), keys | set(dropped_keys or ()))
    loops = HERE / "head_loops.py"
    if loops.is_file() and any(p["name"] == "lep0N" for p in plan["partitions"]):
        rep["credit_loops"] = credit_loops(plan, loops, out, plan_path)
    else:
        rep["credit_loops"] = dict(not_run="no head_loops.py beside this tool")
    if base:
        bandfix = restore_band_attrs(plan, side, json.loads(Path(base).read_text()), pieces[0], pieces)
        rep["band_attrs_restored"] = len(bandfix)
    if phase_bind and any(p["name"] == "lep0N_h" for p in plan["partitions"]):
        pb = json.loads(Path(phase_bind).read_text())
        (out / "phase_bind_split.json").write_text(json.dumps(
            phase_bind_clone(pb, "lep0N", "lep0N_h", "split piece; re-measure on the split die's built clock"), indent=1) + "\n")
        rep["phase_bind"] = "lep0N_h cloned from lep0N (NOT measured)"
    if die_lock:                                    # measured extra stages (count-align etc.), generated, not hand edits
        import lock_stages as LS
        import cutreq as C
        lock = C.load_lock(die_lock, "HEAD")
        record_file = out / "loops_record.json"
        record = json.loads(record_file.read_text()) if record_file.is_file() else None
        blocked = LS.blocked_by_loops(plan, lock, record)
        plan, done = LS.apply(plan, lock, blocked)
        plan["latency"] = dict(lanes=LS.latency(plan, plan_path))
        (out / "EQUIVALENCE_PENDING.json").write_text(json.dumps(LS.pending(done, canon_sha(plan), [
            "lane calendars without a consumer", "count-align K / straps from one START + count-align solve"]), indent=1) + "\n")
        rep["die_lock"] = dict(applied=done, blocked=blocked, loops_checked=bool(record))
    (out / "plan_split.json").write_text(json.dumps(plan, indent=1) + "\n")
    (out / "sidecar_split.json").write_text(json.dumps(side) + "\n")
    (out / "split_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--sidecar", required=True)
    ap.add_argument("--pieces", required=True)
    ap.add_argument("--tools", required=True, help="tools/die_plan matching the plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--base", help="the unsplit plan (for --assign and the export re-derivation)")
    ap.add_argument("--reset-parent", default="", help="child=parent partition,...: reset.parent_pins")
    ap.add_argument("--exports-from", help="re-floored unsplit plan holding the raw-reset START export rows to restore")
    ap.add_argument("--cut", type=float, help="cut position along x (um), for --exports-from")
    ap.add_argument("--split-report", help="type_split report.json: declare the provable compose drops")
    ap.add_argument("--phase-bind", help="W14a phase_bind.json: write phase_bind_split.json with lep0N_h (cloned, labelled)")
    ap.add_argument("--die-lock", help="die_lock.json: apply its measured extra stages (lock_stages.py)")
    ap.add_argument("--split-spec", help="diecomp split spec (its type_split.drop_clock_keys are declared drops)")
    ap.add_argument("--assign", help="literal prefix=piece,...: checked against the base type's hard cores")
    ap.add_argument("--legalise-macros", default="", help="pieces whose hard cores are re-floored without overlap")
    a = ap.parse_args(argv)
    sys.path[:0] = [a.tools, str(Path(a.tools).parent)]
    try:
        rep = run(a.plan, a.sidecar, a.pieces.split(","), a.out, floor=[x for x in a.legalise_macros.split(",") if x], base=a.base,
                  assign=dict(x.split("=") for x in a.assign.split(",")) if a.assign else None,
                  reset_parents=dict(x.split("=") for x in a.reset_parent.split(",")) if a.reset_parent else None,
                  exports_from=a.exports_from, cut_um=a.cut, tools=a.tools, split_report=a.split_report, die_lock=a.die_lock, phase_bind=a.phase_bind,
                  dropped_keys=json.loads(Path(a.split_spec).read_text())["type_split"].get("drop_clock_keys", [])
                  if a.split_spec else ())
        rep["macros_moved"].pop("rows")
        if "compose_drops" in rep:
            rep["compose_drops"]["unnamed_paths"] = rep["compose_drops"]["unnamed_paths"][:8]
        print(json.dumps(rep))
    except SplitPassError as exc:
        print("split_pieces FAIL:", exc)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
