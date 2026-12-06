"""Read explicit physical sites from an S81 leaf kit. No extracted Tcl is evaluated."""
import re
from collections import Counter
from tkinter import Tcl


def import_sites(t, kit):
    split = Tcl().splitlist
    xy = lambda fields: list(map(float, fields))
    lines = (kit / "istations.tcl").read_text().splitlines()

    def one(prefix):
        rows = [line for line in lines if line.startswith(prefix)]
        if len(rows) != 1:
            raise ValueError(f"expected one {prefix.strip()} record")
        return rows[0]

    soft = {b["id"]: b for b in t["clock"]["soft_reg_banks"]}
    groups = split(split(one("is_soft_cs_banks "))[1])
    if len(groups) != len(soft):
        raise ValueError("measured and planned native bank counts differ")
    seen = set()
    for group in groups:
        name, glob, points, w, h = split(group)
        b = soft[name]
        sites = [xy(split(p)) for p in split(points)]
        if (name in seen or len(sites) != len(b["bit_sites_um"]) or
                xy((w, h)) != b["bit_site_cell_um"] or glob != b["cell_glob"]):
            raise ValueError(f"{name}: measured and planned bank identities differ")
        seen.add(name)
        b["bit_sites_um"] = sites

    prefix = "rs_place_all [dict create "
    args = split(one(prefix).removeprefix(prefix).removesuffix("]"))
    relays = {k: xy(split(v)) for k, v in zip(args[::2], args[1::2])}
    if relays.keys() != t["relay_sites"].keys():
        raise ValueError("measured and planned relay names differ")
    t["relay_sites"] = relays

    slots = {s["name"]: s for s in t["ft_slots"]}
    counts = Counter()
    for line in (kit / "ft_bit_sites.tcl").read_text().splitlines():
        if not line.startswith("dict set ff_bit_sites "):
            continue
        _, _, _, key, pt = split(line)
        name, stage, bit = key.split(",")
        slot = slots[name]
        j = int(stage) - (len(slot["bit_sites_um"]) != int(slot["stations"]))
        i = int(bit)
        if j < 0 or i != counts[name, j]:
            raise ValueError(f"unexpected feedthrough stage/bit {key}")
        slot["bit_sites_um"][j][i] = xy(split(pt))
        counts[name, j] += 1
    expected = {(n, j): len(b) for n, s in slots.items() for j, b in enumerate(s.get("bit_sites_um", []))}
    if counts != expected:
        raise ValueError("measured and planned feedthrough site counts differ")
    for line in (kit / "ft_stations.txt").read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        name, depth, _in_face, _out_face, *coords = line.split()
        slot = slots[name]
        if len(coords) != 2 * len(slot["regs_um"]) or int(depth) != slot["stations"]:
            raise ValueError(f"{name}: feedthrough stage depth differs")
        slot["regs_um"] = [xy(pair) for pair in zip(coords[::2], coords[1::2])]

    landing = (kit / "landing_placement.tcl").read_text()
    groups = re.search(r"^set cland_groups \{\n(.*?)\n\}", landing, re.M | re.S)[1]
    windows = {}
    for record in split(groups):
        _, rect, tag = split(record)
        if tag.startswith("collector:rst_rl_"):
            x0, y0, x1, y1 = xy(split(rect))
            if abs(x1 - x0 - 4.32) > 1e-6 or abs(y1 - y0 - 4.32) > 1e-6:
                raise ValueError(f"{tag}: collector window has a different footprint")
            windows[tag.split(":")[1]] = [round((x1 + x0) / 2, 5), round((y1 + y0) / 2, 5)]
    tree = t["clock"]["landing_contract"]["collector_tree"]
    for node in tree["relays"]:
        if node["q"] in windows:
            node["xy"] = windows[node["q"]]

    pins = {n: xy((x, y)) for n, x, y in re.findall(
        r"^place_pin -pin_name (clk\w*) -layer \w+ -location \{([\d.]+) ([\d.]+)\}", (kit / "io.tcl").read_text(), re.M)}
    clock = t["clock"]
    cores = [row for row in clock["taps"] if row.get("kind") == "core"]
    for j, core in enumerate(cores):
        core["xy"] = pins[f"clk_c{j}"]
    locals_ = {n for n in pins if n == "clk" or re.fullmatch(r"clk_t\d+", n)}
    names = ["clk"] + [f"clk_t{i}" for i in range(1, len(locals_))]
    if set(names) != locals_:
        raise ValueError("clock names differ from ordered explicit taps")
    clock["tap_mode"] = "explicit"
    clock.pop("added_taps", None)
    clock["taps"] = cores + [{"kind": "local", "name": n, "xy": pins[n]} for n in names]
    return {"native_banks": len(soft), "relays": len(relays), "ft_sites": sum(counts.values()),
            "collector_windows": len(windows), "clock_pins": len(pins)}


def placed_sites(t, face_flops, placed_dump, initial_dump):
    """Name joins use the same unescaped names and dictionary order as is_soft_cs_banks."""
    names = {}
    for line in placed_dump.read_text().splitlines():
        name, master, x0, y0, x1, y1 = line.split("\t")
        key = name.replace("\\", "")
        if key in names:
            raise ValueError(f"duplicate ODB name {key}")
        names[key] = (int(x0)/1000, int(y0)/1000, (int(x1)-int(x0))/1000)
    widths = {}
    for line in initial_dump.read_text().splitlines():
        name, _, x0, _, x1, _ = line.split("\t")
        widths[name.replace("\\", "")] = (int(x1)-int(x0))/1000
    by_bank = {}
    by_ft = {}
    for line in face_flops.read_text().splitlines():
        name, kind, _x, _y, port = line.split("\t")
        name = name.replace("\\", "")
        if kind.startswith("softcs:"):
            by_bank.setdefault(kind[7:], []).append(name)
        elif m := re.fullmatch(r"(l?)st(\d+)", kind):
            pin = re.fullmatch(r"(ft\d+)_i\[(\d+)\]", port)
            if pin:
                by_ft[(pin[1], int(m[2]), int(pin[2]))] = names.get(name)
    order = Tcl()
    sites = {}
    missing = 0
    for bank in t["clock"]["soft_reg_banks"]:
        bid = bank["id"]
        sorted_names = order.call("lsort", "-dictionary", tuple(by_bank[bid]))
        if len(sorted_names) > len(bank["bit_sites_um"]):
            raise ValueError(f"{bid}: more registered names than allocated sites")
        # A missing name prevents reproduction of is_cs_edge_reorder's width test.
        # Wider masters swap with the first open edge in the current site ordering.
        if any(n not in widths for n in sorted_names):
            missing += 1
            continue
        points = bank["bit_sites_um"]
        perm = list(range(len(points)))
        used = set()
        for i, name in enumerate(sorted_names):
            width = widths[name]
            if width <= bank["bit_site_cell_um"][0] + 0.001:
                continue
            for pos, index in enumerate(perm):
                if pos in used:
                    continue
                x, y = points[index]
                if not any(abs(sy-y)<1e-6 and x+1e-6<sx<x+width-1e-6 for sx,sy in points):
                    perm[i], perm[pos] = perm[pos], perm[i]
                    used.add(i)
                    break
            else:
                raise ValueError(f"{bid}: legacy edge reorder cannot place {name}")
        for i, name in enumerate(sorted_names):
            if name in names:
                sites[bid, perm[i]] = names[name][:2]
    return sites, {k:v[:2] for k,v in by_ft.items() if v}, missing


def restore_clock(t, legalized, emitted, expected):
    """Keep the native grid; restore measured pins individually if the native rules permit."""
    import copy
    import leaf_resite as R
    clock = t["clock"]
    for key in ("taps", "tap_mode", "added_taps"):
        if key in legalized["clock"]:
            clock[key] = copy.deepcopy(legalized["clock"][key])
        else:
            clock.pop(key, None)
    if clock["tap_mode"] != "grid+explicit":
        raise ValueError("measured-clock repair expects grid+explicit clock geometry")
    added = {r["name"]: r for r in clock.get("added_taps", [])}
    cores = {f"clk_c{i}": r for i, r in enumerate(r for r in clock["taps"] if r.get("kind") == "core")}
    inherited_added = set(R.H.added_tap_errors(t))
    inherited_core = set(R.H.core_tap_errors(t))
    restored, retained = [], []
    for name, wanted in expected.items():
        if name not in emitted or all(abs(a-b)<1e-5 for a,b in zip(wanted,emitted[name])):
            continue
        record = added.get(name) or cores.get(name)
        if record is None:      # grid taps are determined by the native grid generator
            retained.append(name)
            continue
        old = record["xy"]
        record["xy"] = list(wanted)
        if set(R.H.added_tap_errors(t)) - inherited_added or set(R.H.core_tap_errors(t)) - inherited_core:
            record["xy"] = old
            retained.append(name)
        else:
            restored.append(name)
    return {"restored_clock_records": restored, "retained_native_clock_records": retained}


def repair_sites(t, legalized, face_flops, placed_dump, initial_dump, emitted):
    """Preserve unobstructed measured sites. Visit conflicted sites after reserving all good rows."""
    import leaf_resite as R
    soft, ft, skipped = placed_sites(t, face_flops, placed_dump, initial_dump)
    result = {"banks_with_unresolved_odb_names": skipped, "from_odb": 0, "nearest_free": 0}
    expected = {r["name"]: r["xy"] for r in t["clock"]["taps"] if r.get("kind") != "core"}
    expected.update({f"clk_c{i}": r["xy"] for i,r in enumerate(
        r for r in t["clock"]["taps"] if r.get("kind") == "core")})
    result.update(restore_clock(t, legalized, emitted, expected))
    hard = R.hard_rects(t, halo=0)
    occ = R.Occ()
    for e in t["internal_stations"]:
        for bank in e.get("bit_sites_um", []):
            if e["conn"].startswith("bus:"):
                for rect in R.cells(bank, e["bit_site_cell_um"]):
                    occ.add(rect)
    rows = [(b["bit_sites_um"], b["bit_site_cell_um"], lambda i,b=b: soft.get((b["id"], i)))
            for b in t["clock"]["soft_reg_banks"]]
    rows += [(bank, slot["bit_site_cell_um"], lambda i,s=slot,j=j: ft.get((s["name"], j, i)))
             for slot,j,bank in R.ft_groups(t)]
    w, h = t["outline_um"]
    def free(rect):
        return (0 <= rect[0] and 0 <= rect[1] and rect[2] <= w and rect[3] <= h
                and not occ.hit(rect) and not any(R.hit(rect, ob, -1e-6) for ob in hard))
    blocked = []
    for row, cell, lookup in rows:
        for i, rect in enumerate(R.cells(row, cell)):
            if free(rect):
                occ.add(rect)
            else:
                blocked.append((row, i, cell, lookup(i)))
    for row, i, cell, actual in blocked:
        if actual and free(R.cells([actual], cell)[0]):
            row[i] = list(actual)
            result["from_odb"] += 1
        else:
            preferred = actual or row[i]
            d = R.legalise(t, [preferred], cell, (0,0), hard, occ, reach=160.)
            if d is None:
                raise ValueError(f"no legal repair of measured bit at {row[i]}")
            row[i] = R.shift_sites([preferred], *d)[0]
            result["nearest_free"] += 1
        occ.add(R.cells([row[i]], cell)[0])

    # A station represents all bits in one stage. Choose the nearest interpolated
    # centroid consistent with each row's actual endpoints, obstacles and hop bound.
    centers = {}
    for b in t["clock"]["soft_reg_banks"]:
        if m := R.BANK_RE.search(b["id"]):
            centers[int(m[1]), m[2], int(m[3])] = R.centroid(b)
    for (c, inst), es in R.lane_groups(t).items():
        n = int(re.search(r"g_ln\[(\d+)\]", inst)[1])
        depth = max(len(e["regs_um"]) for e in es)
        for e in es:
            orig = e["regs_um"]
            target = [centers.get((n, c, j if c=="hi" else depth-j-1), q) for j,q in enumerate(orig)]
            # Independent per-stage candidates also work when a whole row cannot translate.
            for _ in range(3):
                for j, end in enumerate(target):
                    start = orig[j]
                    for frac in range(20,0,-1):
                        q = [round(a+(b-a)*frac/20,4) for a,b in zip(start,end)]
                        prev = orig[j-1] if j else e["from_um"]
                        after = orig[j+1] if j+1 < len(orig) else e["to_um"]
                        if max(R.md(prev,q), R.md(after,q)) > R.HOP+.000001:
                            continue
                        if any(x0<q[0]<x1 and y0<q[1]<y1 for x0,y0,x1,y1 in hard):
                            continue
                        orig[j]=q
                        break
    return result
