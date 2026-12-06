"""Compare the placement calls in two generated S81 leaf kits without evaluating their Tcl."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from tkinter import Tcl

from compare_row import comparison, xy
from leaf_b0gap import MACRO


def read_kit(path):
    files = {}
    def read(name):
        raw = (path / name).read_bytes()
        files[name] = hashlib.sha256(raw).hexdigest()
        return raw.decode()
    split = Tcl().splitlist
    tables = {}
    macros = MACRO.findall(read("macro_place.tcl"))
    tables["macro_sites"] = {n: (*xy((x, y)), o) for n, x, y, o in macros}
    taps = re.findall(r"^place_pin -pin_name (clk\w*) -layer \w+ -location \{([\d.]+) ([\d.]+)\}", read("io.tcl"), re.M)
    tables["clock_pins"] = {n: xy((x, y)) for n, x, y in taps}
    landing = re.findall(r"^set (cland_(?:optional_)?groups) \{\n(.*?)\n\}", read("landing_placement.tcl"), re.M | re.S)
    tables["landing_windows"] = {kind+":"+tag+":"+name: xy(split(rect)) for kind, body in landing
                                 for name, rect, tag in (split(row) for row in split(body))}
    ft = re.findall(r"^dict set ff_bit_sites \{([^}]+)\} \{([\d.]+) ([\d.]+)\}", read("ft_bit_sites.tcl"), re.M)
    tables["ft_bit_sites"] = {name: xy((x,y)) for name,x,y in ft}
    prefix = "rs_place_all [dict create "
    for line in read("istations.tcl").splitlines():
        if line.startswith(prefix):
            fields = split(line.removeprefix(prefix).removesuffix("]"))
            tables["relay_sites"] = {n: xy(split(v)) for n,v in zip(fields[::2], fields[1::2])}
        elif line.startswith("is_soft_cs_banks "):
            points = {}
            for row in split(split(line)[1]):
                name, _, sites, *_ = split(row)
                points.update({f"{name}:{i}": xy(split(v)) for i,v in enumerate(split(sites))})
            tables["native_bank_sites"] = points
        elif line.startswith("is_packed_exact_banks "):
            _, inst, _, _, banks, *_ = split(line)
            if inst.startswith("u_lpad_"):
                bus = inst.removeprefix("u_lpad_")
                tables["bus:"+bus] = {f"{j}:{i}": xy(split(v)) for j, stage in enumerate(split(banks))
                                      for i,v in enumerate(split(stage))}
        elif line.startswith("is_exact_bank "):
            _, inst, _, points, *_ = split(line)
            m = re.fullmatch(r"u_ist_(.+)_(\d+)", inst)
            if m:
                tables.setdefault("bus:"+m[1], {}).update(
                    {f"{m[2]}:{i}": xy(split(v)) for i,v in enumerate(split(points))})
    required = {"macro_sites","clock_pins","landing_windows","ft_bit_sites","relay_sites",
                "native_bank_sites","bus:leafdn_i0","bus:leafup_o0"}
    missing = sorted(k for k in required if not tables.get(k))
    if missing:
        raise ValueError(f"{path}: no placement calls for {missing}")
    return tables, files


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for arg in ("measured", "generated", "report"):
        ap.add_argument(arg, type=Path)
    a = ap.parse_args()
    source, sha_src = read_kit(a.measured)
    emitted, sha_out = read_kit(a.generated)
    diff = {k: comparison(source.get(k,{}),emitted.get(k,{})) for k in sorted(source.keys() | emitted.keys())}
    report = {"measured": str(a.measured), "generated": str(a.generated),
              "measured_sha256": sha_src, "generated_sha256": sha_out, "placement_calls": diff}
    a.report.write_text(json.dumps(report,indent=2)+"\n")
    for k,v in diff.items():
        print(k, v["different"], "/", v["common"])


if __name__ == "__main__":
    main()
