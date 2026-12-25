#!/usr/bin/env python3
"""Generate a private kv3_hub_Wi bound file with one delayed boot flag per quadrant.

Run kit_hubwi_boot.py KIT_RTL NEW_DIRECTORY. The input stays untouched. Use
only on the audited host binding before synthesis. A fresh kit, placement,
routing, STA and DRC are needed for the candidate. No plan is opted in.

The pinned parent consumes slice_boot_done and slice_boot_ok solely through
two reduction ANDs. Other occurrences are dead aliases. Replicating a
quadrant's AND on its 32 internal port bits therefore preserves both visible
flags. No individual boot bit may have another reader. Every bit in a group
has the same unreset, positive-edge delay. AND commutes with that delay,
including X during pipeline fill. No clock, reset, fault or latency change.
"""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

BOUND = "kv3_hub_Wi_part_bound.sv"
AUDITED_BOUND = "eff027d686525183a8f7320e381706550cff412b29fbe46a69cf4fd42aec6201"
PARENT = "61c322393d8f5232fc856cf1a9937e4a47f4bf207b746ad3becd76961396d68c"
DLY = "27554c36bb39a13bc180daecd47adf80fb97e2c3928293110af42c175b81455c"
HOST = ("qkd_host_root_admission_obsx_bo1_c45 #(.D2D_BOOT_ORDER(1), "
        ".ENABLE_NATIVE(1), .ENABLE_SERVICE(1), .ENABLE_TOKEN(1), .NL(2), "
        ".REQUIRE_MISSION_START(1)) u_host (")
GROUPS = {"done": ("sdo", (2, 2, 1, 4)), "ok": ("soo", (4, 3, 2, 6))}
QUADS = ("EN", "ES", "WN", "WS")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def transform(text, parent, cells):
    require(digest(parent) == PARENT, "unaudited host parent")
    defs = re.findall(rb"^module ot_dp_dly #.*?^endmodule\n", cells, re.M | re.S)
    require(len(defs) == 1 and digest(defs[0]) == DLY, "unaudited delay module")
    lines = text.splitlines(keepends=True)
    require(text.count("module kv3_hub_Wi_part_bound (") == 1, "wrong bound type")
    require(text.count(HOST) == 1 and text.count(" u_host (") == 1, "wrong host")
    host = text.split(HOST, 1)[1].split(");", 1)[0]
    ids = Counter(re.findall(r"[a-zA-Z_$][\w$]*", text))
    occurrences = Counter(line.strip() for line in lines)
    changes = {}
    depths = {}

    def replace(old, new):
        require(occurrences[old] == 1 and old not in changes, f"unexpected line {old[:90]}")
        changes[old] = new

    for output, (kind, delays) in GROUPS.items():
        old_bits = []
        new_groups = []
        port = f".slice_boot_{output}("
        require(text.count(port) == 1, f"unexpected {port} readers")
        for quad, depth in zip(QUADS, delays):
            bus = f"i_hsl_{quad}_N_{kind}"
            flag = f"wi_boot_{output}_{quad}"
            require(not ids[flag] and not ids["u_" + flag], f"collision {flag}")
            require(occurrences[f"wire [31:0] {bus}_q;"] == 1, f"wrong width {bus}")
            depths[flag] = depth
            new_groups.append(f"{{32{{{flag}}}}}")
            for bit in reversed(range(32)):
                pad = f"pd{depth}_{bus}_{bit}"
                require(ids[pad] == 3 and ids["u_" + pad] == 1, f"shared or missing {pad}")
                old_bits.append(f"{pad}[0]")
                old = (f"ot_dp_dly #(.W(1), .D({depth})) u_{pad} (.clk(clk), "
                       f".d({bus}_q[{bit}]), .q({pad}));  // landing pad: as-built relative timing")
                new = (f"ot_dp_dly #(.W(1), .D({depth})) u_{flag} (.clk(clk), "
                       f".d(&{bus}_q), .q({flag}));")
                replace(f"wire [0:0] {pad};", f"wire {flag};" if bit == 0 else "")
                replace(old, new if bit == 0 else "")
        conn = port + "{" + ", ".join(old_bits) + "}),"
        require(conn in host, f"wrong host connectivity {output}")
        replace(conn, port + "{" + ", ".join(new_groups) + "}),")

    out = []
    for line in lines:
        key = line.strip()
        if key not in changes:
            out.append(line)
        elif changes[key]:
            out.append(line.replace(key, changes[key]))
    return "".join(out), depths


def generate(rtl, dest):
    files = {p: (rtl / p).read_bytes() for p in (BOUND, "bind_cells.sv", "parent.sv")}
    require(digest(files[BOUND]) == AUDITED_BOUND, "unaudited bound source")
    changed, depths = transform(files[BOUND].decode(), files["parent.sv"], files["bind_cells.sv"])
    receipt = {
        "status": "DO_NOT_COUNT",
        "inputs": {p: digest(content) for p, content in files.items()},
        "bound_sha256": digest(changed.encode()),
        "depths": depths,
        "original_flops": 32 * sum(depths.values()),
        "candidate_flops": sum(depths.values()),
    }
    dest.mkdir()
    (dest / "DO_NOT_COUNT").touch()
    (dest / BOUND).write_bytes(changed.encode())
    (dest / "boot_reduction.json").write_text(json.dumps(receipt, indent=2) + "\n")
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rtl", type=Path)
    parser.add_argument("dest", type=Path)
    args = parser.parse_args()
    print(json.dumps(generate(args.rtl, args.dest)))
