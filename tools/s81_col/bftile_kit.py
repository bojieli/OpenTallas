from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re


@dataclass(frozen=True)
class Port:
    direction: str
    name: str
    width: int


PORT = re.compile(r"^\s*(input|output)\s+wire\s+(?:\[(\d+):0\]\s+)?(\w+)\s*,?\s*$", re.M)
INSTANCE = re.compile(
    r"^\s*(dsfd_bf_front_roots|dsfd_bf_col|ot_s81_cfg7_seq_bfp|"
    r"ot_s81_sstn_base566|ot_s81_sstn_payload536|ot_rom_4096x72_m8)"
    r"\s+(?:#\([^;]*?\)\s+)?(\w+)\s*\(", re.M,
)
CORE_NAMES = {
    "dsfd_bf_front_roots": ("u_u_e15",),
    "dsfd_bf_col": ("u_u_e15e", "u_u_e15w"),
    "ot_s81_cfg7_seq_bfp": ("u_u_s15",),
    "ot_s81_sstn_base566": ("u_u_t9",),
    "ot_s81_sstn_payload536": ("u_u_t9_payload",),
    "ot_rom_4096x72_m8": tuple(f"u_u_c15_{i}" for i in range(7)),
}


def ports(text: str) -> list[Port]:
    header = re.sub(r"//[^\n]*", "", text).split(");", 1)[0]
    result = [Port(direction, name, int(msb) + 1 if msb else 1)
              for direction, msb, name in PORT.findall(header)]
    if not result or len({p.name for p in result}) != len(result):
        raise ValueError("Expected unique ANSI wire ports in the cut")
    return result


def canonicalize_cores(text: str) -> tuple[str, dict[str, str]]:
    matches = list(INSTANCE.finditer(text))
    if Counter(m[1] for m in matches) != Counter({k: len(v) for k, v in CORE_NAMES.items()}):
        raise ValueError("BFTILE cut and h10r2 floorplan have different core inventories")
    names = {}
    for master, targets in CORE_NAMES.items():
        found = sorted(m[2] for m in matches if m[1] == master)
        if master == "dsfd_bf_col" and not (found[0].endswith("e") and found[1].endswith("w")):
            raise ValueError("Cannot identify the east and west BF columns")
        if master == "ot_rom_4096x72_m8" and [n.rsplit("_", 1)[1] for n in found] != list("0123456"):
            raise ValueError("Expected ROM sites numbered 0 through 6")
        names.update(zip(found, targets))
    occupied = re.findall(r"^\s*\w+\s+(?:#\([^;]*?\)\s+)?(\w+)\s*\(", text, re.M)
    if set(names.values()) & (set(occupied) - names.keys()):
        raise ValueError("Canonical core placement name collides with a cut instance")

    def rename(match: re.Match[str]) -> str:
        offset = match.start(2) - match.start()
        return match[0][:offset] + names[match[2]] + match[0][offset + len(match[2]):]

    return INSTANCE.sub(rename, text), names


def make_wrapper(bound: str, module: str, tap_ports: list[str], reset: str):
    cut_ports = ports(bound)
    inputs = {p.name: p.width for p in cut_ports if p.direction == "input"}
    if inputs.get("i_clk") != 1 or inputs.get(reset) != 1 or reset == "i_clk":
        raise ValueError("Expected one scalar cut clock and an identified scalar reset")
    mapping = {"i_clk": "clk", reset: "arst_n"}
    external = [Port("input", name, 1) for name in tap_ports]
    buses = [p for p in cut_ports if p.name not in mapping]
    external.extend(Port(p.direction, mapping.get(p.name, p.name), p.width) for p in cut_ports)
    if len({p.name for p in external}) != len(external):
        raise ValueError("Cut port collides with a floorplan clock or reset port")
    decl = ",\n".join(f"    {p.direction} wire " + (f"[{p.width - 1}:0] " if p.width > 1 else "") + p.name
                       for p in external)
    conn = ",\n".join(f"        .{p.name}({mapping.get(p.name, p.name)})" for p in cut_ports)
    wrapper = (f"`default_nettype none\nmodule {module} (\n{decl}\n);\n"
               f"    {module}_bound u_bound (\n{conn}\n    );\nendmodule\n`default_nettype wire\n")
    return wrapper, buses


def private_plan(plan, module: str, buses: list[Port]):
    [(old, tile)] = plan["partition_types"].items()
    [part] = plan["partitions"]
    if part["type"] != old or len(tile["contents"]) != 1 or not buses:
        raise ValueError("Expected a single fully specified BFTILE template")
    ref = tile["buses"][0]
    lo = min(bus["window_um"][0] for bus in tile["buses"])
    hi = max(bus["window_um"][1] for bus in tile["buses"])
    # The reference fits its narrow south pin window. Larger cuts also
    # expose frame and station-return buses, so use the available south edge.
    if sum(p.width for p in buses) > sum(bus["width"] for bus in tile["buses"]):
        lo, hi = 20.0, tile["outline_um"][0] - 20.0
    occupied_width = sum(max(16, p.width) for p in buses)
    pitch = (hi - lo - 0.10 * (len(buses) - 1)) / occupied_width
    if pitch <= 0:
        raise ValueError("The south boundary has no available pin window")
    tile["buses"] = []
    plan["ports"] = []
    plan["lanes"] = []
    for p in buses:
        width = max(16, p.width) * pitch
        d = "in" if p.direction == "input" else "out"
        tile["buses"].append(dict(ref, name=p.name, dir=d, width=p.width,
                                  window_um=[round(lo, 3), round(lo + width, 3)]))
        inner = {"part": part["name"], "bus": p.name}
        outer = {"part": "@die", "bus": p.name}
        src, dst = (outer, inner) if d == "in" else (inner, outer)
        plan["ports"].append(dict(id=f"p_{p.name}", kind="data", width=p.width, src=src, dst=dst))
        plan["lanes"].append(dict(id=f"l_{p.name}", ports=[f"p_{p.name}"], fixed_cycles=0))
        lo += width + 0.10
    tile["contents"][0]["bind"] = {"clk": "clk", **{p.name: "bus:" + p.name for p in buses}}
    # Relay sites in the BFT10 floorplan refer to the region's names.
    tile.pop("relay_rank_sites", None)
    tile["module"] = module
    part["type"] = module
    plan["partition_types"] = {module: tile}
    tap_windows = plan.get("clock", {}).get("tap_window", {}).get("per_type_ps", {})
    if old in tap_windows:
        tap_windows[module] = tap_windows.pop(old)
    if "latency" in plan:
        plan["latency"]["lanes"] = {
            lane["id"]: dict(cycles=1, stations=0, boundary=1, faces=1, fixed=0,
                             natural=1, pad=0, param="LAT_" + lane["id"].upper())
            for lane in plan["lanes"]
        }
    return plan


def main():
    parser = argparse.ArgumentParser(description="Build a private BFTILE kit spec from a recomposed region cut")
    parser.add_argument("--cut", required=True, type=Path)
    parser.add_argument("--template-plan", required=True, type=Path)
    parser.add_argument("--template-wrapper", required=True, type=Path)
    parser.add_argument("--reset", required=True, help="Reset port in the emitted cut, for example i_d8_7_Y")
    parser.add_argument("--module", required=True)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"ot_s81_bftile_\w+__t\d+", args.module):
        parser.error("Use a distinct ot_s81_bftile_<form>__tN name")
    original = args.cut.read_text()
    bound, renamed = canonicalize_cores(original)
    bound, count = re.subn(r"(?m)^module\s+ot_s81_bftile_cut_bound\b",
                           f"module {args.module}_bound", bound)
    if count != 1:
        raise ValueError("Expected the BFTILE cut bound module")
    tap_ports = [p.name for p in ports(args.template_wrapper.read_text())
                 if re.fullmatch(r"clk_(?:c|t)\d+", p.name) and p.direction == "input" and p.width == 1]
    if not tap_ports:
        raise ValueError("Template wrapper supplied no clock taps")
    wrapper, buses = make_wrapper(bound, args.module, tap_ports, args.reset)
    plan = private_plan(json.loads(args.template_plan.read_text()), args.module, buses)
    args.out.mkdir(parents=True, exist_ok=False)
    (args.out / f"{args.module}.sv").write_text(wrapper)
    (args.out / f"{args.module}_bound.sv").write_text(bound)
    (args.out / "mini.bftile.json").write_text(json.dumps(plan, indent=2) + "\n")
    (args.out / "cut_binding.json").write_text(json.dumps({
        "cut_sha256": hashlib.sha256(args.cut.read_bytes()).hexdigest(),
        "template_plan_sha256": hashlib.sha256(args.template_plan.read_bytes()).hexdigest(),
        "core_instance_map": renamed,
        "clock_port": "i_clk",
        "reset_port": args.reset,
        "buses": [p.__dict__ for p in buses],
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()

