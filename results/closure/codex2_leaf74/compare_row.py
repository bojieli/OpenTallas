"""Compare generated t74 placement data to the records consumed by the measured kit."""
import argparse
import json
import re
import sys
import tkinter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/die_plan"))
import ft_bit_sites
import gen_phys
import landing_place
import leaf_b0gap
import macro_grid_snap
import schema
import soft_cs_placement
import kit_istations


def comparison(measured, generated):
    common = sorted(measured.keys() & generated.keys())
    changed = [k for k in common if measured[k] != generated[k]]
    return dict(common=len(common), different=len(changed), examples=[
        [k, measured[k], generated[k]] for k in changed[:16]],
        only_measured=sorted(measured.keys() - generated.keys())[:8],
        only_generated=sorted(generated.keys() - measured.keys())[:8])


def xy(p):
    return tuple(round(float(v), 4) for v in p)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ("plan", "kit", "root", "out"):
        ap.add_argument(key, type=Path)
    a = ap.parse_args()
    path = a.kit
    bound = leaf_b0gap.read(path / "bound_macro_paths.json")
    names = {r["inst"]: r["physical_inst"] for r in bound["rows"]}
    tn = bound["type"]
    doc = schema.Plan(leaf_b0gap.read(a.plan), str(a.plan))
    t = doc.types[tn]
    result = {}

    observed = {n: (*xy((x, y)), o) for n, x, y, o in leaf_b0gap.MACRO.findall((path / "macro_place.tcl").read_text())}
    macros, _ = gen_phys.pinband_macros(doc, tn, gen_phys.type_macros(doc, tn, a.root), a.root)
    placed = []
    for n, master, lef, _, x, y, orient in macros:
        physical = names[n]
        staged_lef = path / "macros" / Path(lef).name
        if not staged_lef.is_file():
            raise ValueError(f"missing staged LEF for {n}: {staged_lef}")
        placed.append(dict(inst=physical, inst_db=physical, master=master, lef=staged_lef, x=x, y=y, o=orient))
    placed, snaps = macro_grid_snap.snap_all(placed, t["outline_um"], macro_grid_snap.tracks_for(gen_phys.make_tracks_tcl(doc)))
    macro_grid_snap.refuse_unrealizable(tn, snaps)
    result["macro_sites"] = comparison(observed, {p["inst"]: (*xy((p["x"], p["y"])), p["o"]) for p in placed})

    measured_taps = {n: xy((x, y)) for n, x, y in re.findall(
        r"^place_pin -pin_name (clk\w*) -layer \w+ -location \{([\d.]+) ([\d.]+)\}", (path / "io.tcl").read_text(), re.M)}
    try:
        result["clock_pins"] = comparison(measured_taps, {n: xy((x, y)) for n, x, y in gen_phys.tap_pins(doc, tn) if n.startswith("clk")})

    except ValueError as exc:
        result["clock_pins"] = {"generation_error": str(exc)}
        local = [row for row in t["clock"]["taps"] if row.get("kind") != "core"]
        core = [row for row in t["clock"]["taps"] if row.get("kind") == "core"]
        raw_pins = {row["name"]: xy(row["xy"]) for row in local}
        raw_pins.update({f"clk_c{i}": xy(row["xy"]) for i, row in enumerate(core)})
        result["declared_clock_sites"] = comparison(measured_taps, raw_pins)

    split = tkinter.Tcl().splitlist
    def landings(text):
        groups = re.findall(r"^set (cland_(?:optional_)?groups) \{\n(.*?)\n\}", text, re.M | re.S)
        return {kind + ":" + tag + ":" + name: xy(split(rect)) for kind, body in groups
                for name, rect, tag in (split(row) for row in split(body))}

    result["landing_windows"] = comparison(landings((path / "landing_placement.tcl").read_text()),
                                           landings(landing_place.tcl(doc, tn)))
    ist = (path / "istations.tcl").read_text().splitlines()
    line = next(l for l in ist if l.startswith("is_soft_cs_banks "))
    def bank_points(line):
        points = {}
        for row in split(split(line)[1]):
            name, _, sites, *_ = split(row)
            points.update({f"{name}:{i}": xy(split(pt)) for i, pt in enumerate(split(sites))})
        return points
    emitted = soft_cs_placement.emit(t["clock"]["soft_reg_banks"])[-1]
    result["native_bank_sites"] = comparison(bank_points(line), bank_points(emitted))

    prefix = "rs_place_all [dict create "
    def relay_points(lines):
        line = next(l for l in lines if l.startswith(prefix))
        items = split(line.removeprefix(prefix).removesuffix("]"))
        return {k: xy(split(v)) for k, v in zip(items[::2], items[1::2])}
    result["relay_sites"] = comparison(relay_points(ist), relay_points(kit_istations.relay_sites_lines(tn, t)))
    def ft(text):
        return {n: xy((x, y)) for n, x, y in re.findall(
            r"^dict set ff_bit_sites \{([^}]+)\} \{([\d.]+) ([\d.]+)\}", text, re.M)}
    result["ft_bit_sites"] = comparison(ft((path / "ft_bit_sites.tcl").read_text()), ft(ft_bit_sites.table(t["ft_slots"])))
    _, measured = leaf_b0gap.kit_geometry(t, tn, path)
    for bus, banks in measured.items():
        e = next(e for e in t["internal_stations"] if e["conn"] == bus)
        points = lambda b: {f"{j}:{i}": xy(p) for j, stage in enumerate(b) for i, p in enumerate(stage)}
        result[bus] = comparison(points(banks), points(e["bit_sites_um"]))
    a.out.write_text(json.dumps(result, indent=2) + "\n")
    for k, v in result.items():
        print(k, v["different"], "/", v["common"], "changed") if "different" in v else print(k, v)


if __name__ == "__main__":
    main()
