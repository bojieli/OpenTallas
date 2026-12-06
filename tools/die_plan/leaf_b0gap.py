#!/usr/bin/env python3
"""S81 leaf SRAM-gap placement row. Use with row_gate script arguments {in} {out} {report}.

--kit KIT imports a measured leaf's snapped macro moves and its per-bit face stations.
For a new leaf, --bound-rtl TOP.sv traces the VS g_v/g_c/g_d inputs back to
leafdn_i0_q. Alternatively supply --vs-bits bits.json for a separately traced
target. Rank the face bits from this type's plan pins (or --pins pins.json). The south-face two-stage form seats r at the
input and q in the SRAM gap, with VS consumers beside VN-A. Existing lane court,
hard-macro, hop, bank and tap rules qualify the new coordinates before writing.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaf_resite as R

GRID = 4.32
POINT = re.compile(r"\{(-?\d+(?:\.\d+)?) (-?\d+(?:\.\d+)?)\}")
MACRO = re.compile(r"^place_macro -macro_name \{([^}]+)\} -location \{([\d.]+) ([\d.]+)\} -orientation (\w+)", re.M)


def read(path):
    return json.loads(Path(path).read_text())


def file_identity(path):
    with path.open("rb") as f:
        return {"path": str(path.resolve()), "sha256": hashlib.file_digest(f, "sha256").hexdigest()}


def vs_consumer_bits(rtl, module):
    """Follow the direct packed GRAM command inputs on the selected bound VS macro.
    Other emitted connection forms need an independently traced explicit --vs-bits.
    """
    from kit_assembly import _masked_rtl
    text = _masked_rtl(rtl)
    mod = re.findall(r"\bmodule\s+" + re.escape(module) + r"(?:_bound)?\b(.*?)\bendmodule\b", text, re.S)
    if len(mod) != 1:
        raise ValueError(f"expected exactly one bound {module} module")
    instances = re.findall(r"(?m)^\s*ot_s81sl_vs\s+(?:#\([^;]*?\)\s*)?\w+\s*\(([^;]*)\)\s*;", mod[0], re.S)
    if len(instances) != 1:
        raise ValueError("expected one explicit ot_s81sl_vs instance")
    bits = set()
    paths = {}
    for port, expected_width in (("g_v", 1), ("g_c", 2), ("g_d", 32)):
        fanin = re.findall(r"\." + port + r"\s*\(\s*(\w+)\[(\d+)(?::(\d+))?\]\s*\)", instances[0])
        if len(fanin) != 1:
            raise ValueError(f"{port}: expected one direct input slice")
        wire, hi, lo = fanin[0]
        hi, lo = int(hi), int(lo or hi)
        if hi - lo + 1 != expected_width:
            raise ValueError(f"{port}: expected {expected_width} bits")
        if wire != "leafdn_i0_q":
            aliases = re.findall(r"\bassign\s+" + re.escape(wire)
                                 + r"\s*=\s*leafdn_i0_q\[(\d+):(\d+)\]\s*;", mod[0])
            decl = re.findall(r"\bwire\s+\[(\d+):0\]\s+" + re.escape(wire) + r"\s*;", mod[0])
            if len(aliases) != 1 or len(decl) != 1:
                raise ValueError(f"{port}: cannot prove packed alias {wire} to leafdn_i0_q")
            top, bot = map(int, aliases[0])
            if top - bot < hi or hi > int(decl[0]):
                raise ValueError(f"{port}: slice exceeds packed alias")
            hi, lo = hi + bot, lo + bot
        selected = set(range(lo, hi + 1))
        if bits & selected:
            raise ValueError(f"{port}: alias overlaps another VS port")
        bits.update(selected)
        paths[port] = {"via": wire, "leafdn_i0_q": [hi, lo]}
    return sorted(bits), paths


def grid_delta(actual, base, pitch):
    return round((actual - base) / pitch) * pitch


def kit_geometry(t, tn, kit):
    paths = read(kit / "bound_macro_paths.json")
    if paths["type"] != tn:
        raise ValueError(f"kit binds {paths['type']}, row requests {tn}")
    physical = {row["inst"]: row["physical_inst"] for row in paths["rows"]}
    coords = {name: (float(x), float(y), orient)
              for name, x, y, orient in MACRO.findall((kit / "macro_place.tcl").read_text())}
    moves = {}
    for h in t["hard_cores"]:
        name = h["inst"]
        x, y, orient = coords[physical[name]]
        if orient != h.get("orient", "R0"):
            raise ValueError(f"{name}: measured orientation differs from source")
        origin = h["origin_um"]
        offset = h.get("track_offset_um", [0, 0])
        # Preserve the macro's own track and native site phase. The LEF origin
        # correction and pin grid snap are less than one half floorplan step.
        delta = [grid_delta(v, a + b, GRID) for v, a, b in zip((x, y), origin, offset)]
        residual = [v - a - b - d for v, a, b, d in zip((x, y), origin, offset, delta)]
        if max(map(abs, residual)) > 0.4:
            raise ValueError(f"{name}: unrecognized non-lattice macro move {residual}")
        if any(delta):
            moves[name] = [round(a + d, 4) for a, d in zip(origin, delta)]

    tcl = (kit / "istations.tcl").read_text().splitlines()
    banks = {}
    for e in t["internal_stations"]:
        conn = e["conn"]
        if not conn.startswith("bus:") or not e.get("bit_sites_um"):
            continue
        name = conn[4:]
        width = e["bits"]
        packed = [l for l in tcl if l.startswith(f"is_packed_exact_banks {{u_lpad_{name}}} ")]
        if packed:
            if len(packed) != 1:
                raise ValueError(f"{conn}: ambiguous packed station")
            header = packed[0].split(maxsplit=4)
            if (int(header[2]) + 1, int(header[3])) != (width, len(e["bit_sites_um"])):
                raise ValueError(f"{conn}: packed payload width or depth differs from plan")
            sites = [list(map(float, pair)) for pair in POINT.findall(packed[0])]
            banks[conn] = [sites[i:i + width] for i in range(0, len(sites), width)]
        else:
            banks[conn] = []
            for j in range(len(e["bit_sites_um"])):
                lines = [l for l in tcl if l.startswith(f"is_exact_bank {{u_ist_{name}_{j}}} ")]
                if len(lines) != 1:
                    raise ValueError(f"{conn}: no unique exact stage {j}")
                if int(lines[0].split(maxsplit=3)[2]) + 1 != width:
                    raise ValueError(f"{conn}: stage {j} payload width differs from plan")
                banks[conn].append([list(map(float, pair)) for pair in POINT.findall(lines[0])])
    if "bus:leafdn_i0" not in banks:
        raise ValueError("missing face station for leafdn_i0")
    return moves, banks


def packed_sites(count, anchor, order, cell):
    sites = [None] * count
    x0, y0 = anchor
    for rank, bit in enumerate(order):
        col, row = divmod(rank, 13)
        sites[bit] = [round(x0 + col * (2 * cell[0]), 4), round(y0 + row * (3 * cell[1]), 4)]
    return sites


def derive(t, pins, vs_bits):
    bus = next(b for b in t["buses"] if b["name"] == "leafdn_i0")
    if bus["face"] != "S":
        raise ValueError("SRAM gap form requires a south leafdn input")
    e = next(e for e in t["internal_stations"] if e["conn"] == "bus:leafdn_i0")
    if len(e.get("bit_sites_um", [])) != 2:
        raise ValueError("SRAM gap form requires two packed stages")
    count = e["bits"]
    if any(type(i) is not int or not 0 <= i < count - 1 for i in vs_bits) or len(set(vs_bits)) != len(vs_bits):
        raise ValueError("VS consumer bits must be distinct payload indices")
    face_pins = [p for p in pins if p["bus"] == bus["name"]]
    xs = {p["bit"]: p["x"] for p in face_pins}
    if len(xs) != len(face_pins) or any(p["face"] != "S" for p in face_pins):
        raise ValueError("leafdn pin map contains a duplicate or wrong-facing bit")
    if not set(range(count - 1)) <= xs.keys():
        raise ValueError("pin map is missing a payload bit")
    order = sorted(range(count - 1), key=lambda i: (xs[i], i)) + [count - 1]
    hc = {h["inst"]: h for h in t["hard_cores"]}
    vb, va = hc["u_lf.u_vn.u_b"], hc["u_lf.u_vn.u_a"]
    # The lower SRAM is b1 on some leaf forms. Select by source position.
    ram = min((hc["u_lf.u_vp.u_b0"], hc["u_lf.u_vp.u_b1"]), key=lambda h: h["origin_um"][1])
    vx, vy = vb["origin_um"]
    ax, ay = va["origin_um"]
    vw, vh = vb["outline_um"]
    if vy >= ay:
        raise ValueError("VN-B must be on the input side of VN-A")
    new_y = min(vy, vy + grid_delta(ay - vh - 32 * GRID, vy, GRID))
    if new_y < GRID:
        raise ValueError("insufficient room below VN-B for the south-facing court")
    ram_x, ram_y = ram["origin_um"]
    ram_x += grid_delta(vx + vw / 2, ram_x, GRID)
    ram_y += grid_delta(new_y + vh + 57.24, ram_y, GRID)
    moves = {vb["inst"]: [vx, round(new_y, 4)], ram["inst"]: [round(ram_x, 4), round(ram_y, 4)]}
    rect = R.court_rect(t)
    if rect:
        intruders = R.intruders(t, rect)
        court, missing = R.court_slots(t, rect, intruders)
        if missing:
            raise ValueError(f"no legal lane court slots for {missing}")
        moves.update(court)
    cell = e["bit_site_cell_um"]
    def seat(x, y):
        return [round(round(x / 0.054) * 0.054, 4), round(round(y / 0.27) * 0.27, 4)]
    window_start = bus["window_um"][0]
    r = packed_sites(count, seat(window_start + 0.648, 30.24), order, cell)
    q = packed_sites(count, seat(ram_x + 0.864, ram_y - 45.36), order, cell)
    west = packed_sites(count, seat(ax - 19.44, ay + 11.34), sorted(vs_bits), cell)
    for bit in vs_bits:
        q[bit] = west[bit]
    return moves, {e["conn"]: [r, q]}


def check_face_sites(t):
    """Validate complete leaf face cells against all other planned physical footprints."""
    obstacles = R.hard_rects(t, halo=0)
    occupied = R.Occ()
    for bank in t.get("clock", {}).get("soft_reg_banks", []):
        for rect in R.cells(bank["bit_sites_um"], bank["bit_site_cell_um"]):
            occupied.add(rect)
    for slot, _, sites in R.ft_groups(t):
        for rect in R.cells(sites, slot["bit_site_cell_um"]):
            occupied.add(rect)
    w, h = t["outline_um"]
    for e in t["internal_stations"]:
        for j, sites in enumerate(e.get("bit_sites_um", [])):
            if not e["conn"].startswith("bus:"):
                continue
            for i, rect in enumerate(R.cells(sites, e["bit_site_cell_um"])):
                x, y, x1, y1 = rect
                valid = (0 <= x < x1 <= w and 0 <= y < y1 <= h
                         and abs(x - round(x / 0.054) * 0.054) < 1e-7
                         and abs(y - round(y / 0.27) * 0.27) < 1e-7)
                if not valid or occupied.hit(rect) or any(R.hit(rect, ob, -1e-7) for ob in obstacles):
                    raise ValueError(f"{e['conn']} stage {j} bit {i}: illegal footprint {rect}")
                occupied.add(rect)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("plan_in", type=Path)
    p.add_argument("plan_out", type=Path)
    p.add_argument("report", type=Path)
    p.add_argument("--type", required=True)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--kit", type=Path)
    source.add_argument("--bound-rtl", type=Path)
    source.add_argument("--vs-bits", type=Path)
    p.add_argument("--bound-reset", type=Path, help="explicit original bound reset receipt when absent beside the source RTL")
    p.add_argument("--as-drawn", action="store_true", help="import measured soft, FT, clock and collector geometry; write diagnostic plan even if static validation refuses it")
    p.add_argument("--repair-with", type=Path, metavar="PLACED.tsv", help="import measured fields and repair obstructed sites with mapped placed ODB locations")
    p.add_argument("--initial-masters", type=Path, metavar="FLOORPLAN.tsv", help="floorplan ODB instance widths needed to reconstruct original soft bank bit ordering")
    p.add_argument("--pins", type=Path)
    p.add_argument("--root", type=Path)
    a = p.parse_args()
    if bool(a.repair_with) != bool(a.initial_masters):
        p.error("--repair-with and --initial-masters must be supplied together")
    if a.repair_with and (not a.kit or a.as_drawn):
        p.error("--repair-with requires --kit and is incompatible with --as-drawn")
    if a.as_drawn and not a.kit:
        p.error("--as-drawn requires --kit")
    if a.pins and a.kit:
        p.error("--kit imports the measured face banks directly")
    if len({path.resolve() for path in (a.plan_in, a.plan_out, a.report)}) != 3:
        p.error("plan input, output and report must be distinct")
    plan = read(a.plan_in)
    tn = a.type if a.type.startswith("ot_s81sl_leaf__") else "ot_s81sl_leaf__" + a.type
    t = plan["partition_types"][tn]
    try:
        provenance = {"type": tn}
        if a.kit:
            provenance["kit"] = str(a.kit.resolve())
            provenance["kit_files"] = [file_identity(a.kit / f) for f in
                                       ("bound_macro_paths.json", "istations.tcl", "macro_place.tcl")]
            original = a.kit / "kit_plan.json"
            if not a.plan_in.samefile(original) and read(original)["partition_types"][tn] != t:
                raise ValueError(f"{tn}: input type differs from the measured kit's source plan")
            moves, banks = kit_geometry(t, tn, a.kit)
        else:
            if a.bound_rtl:
                bits, traces = vs_consumer_bits(a.bound_rtl.read_text(), t["module"])
                provenance["vs_inputs"] = dict(file_identity(a.bound_rtl), connections=traces)
            else:
                bits = read(a.vs_bits)
                provenance["vs_inputs"] = dict(file_identity(a.vs_bits), mode="explicit target bit list")
            provenance["vs_bits"] = bits
            if a.pins:
                pins = read(a.pins)
                provenance["pins"] = file_identity(a.pins)
            else:
                import gen_phys
                import schema
                model = schema.Plan(plan, str(a.plan_in))
                pins = [dict(bus=b, bit=i, x=x, face=f) for b, i, _, x, _, f in gen_phys.type_pins(model, tn)]
                provenance["pins"] = {"source": "gen_phys.type_pins", "type": tn}
            moves, banks = derive(t, pins, bits)
        if a.as_drawn or a.repair_with:
            import copy
            base = copy.deepcopy(t)
        result = R.apply_moves(plan, tn, moves, a.root, face_banks=banks)
        result["inputs"] = provenance
        if result["result"] == "moved":
            check_face_sites(t)
            result["cycles_added"] = 0
            result["stage_balance"] = "report"
            report_types = plan.setdefault("budgets", {}).setdefault("stage_balance_report_types", [])
            if tn not in report_types:
                report_types.append(tn)
            actual = {e["conn"]: e["bit_sites_um"] for e in t["internal_stations"] if e["conn"] in banks}
            result["face_site_counts"] = {name: [len(stage) for stage in stages] for name, stages in banks.items()}
            result["face_sites_relocated_by_planner"] = {
                name: [sum(tuple(v) != tuple(w) for v, w in zip(src, dst)) for src, dst in zip(stages, actual[name])]
                for name, stages in banks.items()}
            if a.as_drawn or a.repair_with:
                import gen_phys
                import leaf_kit_sites
                import schema
                if a.repair_with:
                    legalized = copy.deepcopy(t)
                    native = schema.Plan(plan, str(a.plan_in))
                    emitted = {name: (x, y) for name,x,y in gen_phys.tap_pins(native, tn) if name.startswith("clk")}
                result["measured_fields"] = leaf_kit_sites.import_sites(t, a.kit)
                provenance["kit_files"].extend(file_identity(a.kit / f) for f in
                    ("ft_stations.txt", "ft_bit_sites.tcl", "landing_placement.tcl", "io.tcl"))
                if a.repair_with:
                    logged = a.kit / "run/results/asap7" / ("dp_" + tn) / "base/ot_face_flops.txt"
                    result["placement_inputs"] = [file_identity(p) for p in (logged, a.repair_with, a.initial_masters)]
                    result["placement_repair"] = leaf_kit_sites.repair_sites(t, legalized, logged, a.repair_with, a.initial_masters, emitted)
                result["measured_field_checks"] = R.check_type(tn, t, base)
                errors = list(result["measured_field_checks"]["fail"])
                try:
                    check_face_sites(t)
                except ValueError as exc:
                    errors.append(str(exc))
                try:
                    list(gen_phys.tap_pins(schema.Plan(plan, str(a.plan_in)), tn))
                except ValueError as exc:
                    errors.append(str(exc))
                if errors:
                    result["physical_errors"] = errors
                    result["result"] = "REFUSED measured-field physical geometry; diagnostic plan written"
            receipt = a.bound_reset
            if receipt is None and a.kit:
                candidate = a.kit / "rtl" / "bound_reset.json"
                if candidate.is_file():
                    receipt = candidate
            if receipt is None and a.bound_rtl:
                candidate = a.bound_rtl.with_suffix(".reset_tree.json")
                if candidate.is_file():
                    receipt = candidate
            if receipt:
                import bound_reset_contract as BRC
                source_record = read(receipt)
                if a.bound_rtl and source_record.get("bound_rtl_sha256") != file_identity(a.bound_rtl)["sha256"]:
                    raise ValueError("bound reset receipt differs from the supplied RTL")
                BRC.pin_native_tree(t, tn, source_record)
                result["bound_native_reset"] = dict(file_identity(receipt),
                    tree_sha256=source_record["tree_sha256"], bound_rtl_sha256=source_record["bound_rtl_sha256"])
            a.plan_out.write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    except (OSError, KeyError, ValueError, StopIteration) as exc:
        result = {"type": tn, "result": f"REFUSED {exc}"}
    a.report.write_text(json.dumps(result, indent=2) + "\n")
    print(tn, result["result"])
    return 0 if result["result"] == "moved" else 2


if __name__ == "__main__":
    sys.exit(main())
