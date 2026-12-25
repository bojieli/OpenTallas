#!/usr/bin/env python3
"""Bypass the declared tree-sum, fault and go pipes at bound KV join receivers in a private RTL copy."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

JOIN = re.compile(r"    // as-built (pvw_[01]__u_s\d+_j)\n    ot_qwen_tp8_pv_join_t [^\n]+ u_(\w+) \(\n(.*?)\n    \);", re.S)
CELL = re.compile(r"^    ot_dp_dly #\(\.W\((\d+)\), \.D\((\d+)\)\) \w+ \(\.clk\(clk\), \.d\((.*?)\), \.q\((lp_(\w+_j)_(ts[0-3]|sf|join_go)_\d+(?:_s\d+)?)\)\);  // (?:relay_depth|core_link_pipe):[^\n]+$", re.M)
PORT = re.compile(r"        \.(ts[0-3]|sf|join_go)\(([^\n]+)\),")
NET = re.compile(r"\b(?:lp_|w_|pd\d+_|d\d+_|i_)\w+")


def bypass(cell):
    return f"    assign {cell[4]} = {cell[3]};"


def fixture(name, body, cells):
    """Retain emitted wiring; independently label canonical slice/flag pins by pair and half."""
    pins = dict(PORT.findall(body))
    ports = ["ts3", "ts2", "ts1", "ts0", "sf", "join_go"]
    if set(pins) != set(ports):
        raise ValueError(name)
    declarations = {}
    cells_out = {c[4]: int(c[1]) for c in cells}
    inputs = set(NET.findall(" ".join(list(pins.values()) + [c[3] for c in cells]))) - cells_out.keys()
    for net in inputs:
        bankpin = re.fullmatch(r"w_pvg\d+_p(\d)_s([01])_(ts|fault)", net)
        if bankpin:
            pair, half, kind = bankpin.groups()
            slot = 2*int(pair) + int(half)
            width, expr = (512, f"data[{512*slot}+:512]") if kind == "ts" else (1, f"faults[{slot}]")
        elif re.search(r"_cmd_(?:p_)?31(?:_|$)", net):
            width, expr = 1, "go"
        else:
            raise ValueError(f"{name}: unexpected producer {net}")
        declarations[net] = f"wire [{width-1}:0] {net} = {expr};"
    for net, width in cells_out.items():
        declarations[net] = f"wire [{width-1}:0] {net};"
    lines = [f"module {name} #(parameter RAW=0)(input clk,go,input [4095:0] data,input [7:0] faults, output [4104:0] pins);"]
    lines.extend(declarations.values())
    for c in cells:
        lines.extend(["if (RAW) begin", c[0], "end else begin", bypass(c), "end"])
    lines.append("assign pins={" + ",".join(pins[k] for k in ports) + "}; endmodule")
    return "\n".join(lines)


def test(out, fixtures, cells):
    lines = ["`timescale 1ps/1ps", *fixtures.values(), "module tb;",
             "reg clk=0; always begin #416 clk=1; #417 clk=0; end",
             "reg [4095:0] data=0; reg [7:0] faults=0; reg go=0; integer i,j,seed=20261205;",
             "wire [4104:0] refpins={data,faults,go}; reg [4104:0] delayed;",
             "always @(posedge clk) delayed <= refpins;"]
    for name in sorted(fixtures):
        lines.extend([f"wire [4104:0] fixed_{name},raw_{name};",
                      f"{name} a_{name}(clk,go,data,faults,fixed_{name});",
                      f"{name} #(1) b_{name}(clk,go,data,faults,raw_{name});",
                      f"integer bad_{name}=0;"])
    lines.extend(["initial begin for(i=0;i<48;i=i+1)begin @(negedge clk);",
                  "go=(i%6==0); faults=$random(seed);",
                  "for(j=0;j<128;j=j+1)data[32*j+:32]=$random(seed); #1;",
                  "if(i>=8) begin if(delayed===refpins)$fatal(1,\"one-stage mutant escaped\");"])
    for name in sorted(fixtures):
        lines.extend([f"if(fixed_{name}!==refpins)$fatal(1,\"{name} pin mismatch\");",
                      f"if(raw_{name}!==refpins)bad_{name}=bad_{name}+1;"])
    lines.append("end end")
    for name in sorted(fixtures):
        lines.append(f"if(!bad_{name})$fatal(1,\"{name} original pipes undetected\");")
    lines.append('$display("64 join receivers x 40 edges x 4105 pins matched all golden words, all original receivers and one-stage mutants detected"); $finish; end endmodule')
    src = out / "receiver_test.sv"
    src.write_text("\n".join(lines) + "\n")
    binary = out / "test.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", binary, cells, src], check=True)
    subprocess.run(["vvp", binary], check=True)


def generate(bind, out, run_test, overlay=None):
    out.mkdir(parents=True, exist_ok=False)
    fixtures, records = {}, []
    for path in sorted((bind/"rtl").glob("kv3_pv*.sv")):
        input_path = overlay/path.name if overlay and (overlay/path.name).is_file() else path
        text = input_path.read_text()
        cells = list(CELL.finditer(text))
        if not cells:
            if input_path != path:
                (out/path.name).hardlink_to(input_path)
            continue
        known = set()
        for name, instance, body in JOIN.findall(text):
            attached = [c for c in cells if c[5] == instance]
            if name in fixtures or not attached:
                raise ValueError(name)
            fixtures[name] = fixture(name, body, attached)
            known.add(instance)
        if known != {c[5] for c in cells}:
            raise ValueError(path)
        fixed = CELL.sub(bypass, text)
        (out/path.name).write_text(fixed)
        records.append(dict(file=path.name, original=hashlib.sha256(text.encode()).hexdigest(),
                            fixed=hashlib.sha256(fixed.encode()).hexdigest(), cells=len(cells),
                            bypassed_register_bits=sum(int(c[1])*int(c[2]) for c in cells)))
    if set(fixtures) != {f"pvw_{p}__u_s{s}_j" for p in range(2) for s in range(32)}:
        raise ValueError("incomplete join census")
    (out/"files.json").write_text(json.dumps(records, indent=2)+"\n")
    print("joins", len(fixtures), "files", len(records), "cells", sum(r["cells"] for r in records),
          "register_bits", sum(r["bypassed_register_bits"] for r in records), flush=True)
    if run_test:
        test(out, fixtures, bind/"rtl"/"bind_cells.sv")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bind",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("--test",action="store_true")
    parser.add_argument("--input-overlay",type=Path,help="Read modified PV RTL here before applying the join repair.")
    args=parser.parse_args()
    generate(args.bind,args.out,args.test,args.input_overlay)
