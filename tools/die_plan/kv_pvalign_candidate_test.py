"""Exercise the candidate's actual ot_dp_dly instances and final bank wiring.

The cut points are the original input expression and, for a shortened tap, the
local vport producer. The source generates distinct rolling 128-bit values at
each half, including on adjacent cycles. Compare the bank pin with source history.
"""
import argparse
import collections
import json
import re
import subprocess
from pathlib import Path
from kv_pvalign_candidate import BANK


def run(bind, manifest, out, strip_map=None):
    strip = json.loads(strip_map.read_text()) if strip_map else {}
    changes = json.loads((out/"candidate.json").read_text())["changes"]
    rows = {(r["sink"],r["port"],r["lo"]):r for r in json.loads(manifest.read_text())}
    ports = collections.defaultdict(list)
    for c in changes:
        ports[c["file"], c["sink"], c["port"]].append(c)
    sinks = json.loads((bind/"bind_sinks.json").read_bytes())
    bench = ["""`timescale 1ps/1ps
module test;
reg clk=0;
always begin #416 clk=1; #417 clk=0; end
integer tick=0, checks=0;
wire mutant=$test$plusargs("mutant");
function automatic [127:0] tag(input integer t, input integer lane);
    reg [31:0] bits;
    begin
        bits = (t+17)*32'h374a7c15 ^ lane*32'h27d4eb2f;
        tag = {bits, ~bits, bits ^ 32'h925ba850, bits + lane};
    end
endfunction
"""]
    max_target = 0
    current = None
    for idx, ((fname, sink, port), members) in enumerate(ports.items()):
        if fname != current:
            current = fname
            text = (out/fname).read_text()
            receivers = {m[1]:(m[2],m[3]) for m in BANK.finditer(text)}
            dlys = {m[1]:m[0] for m in re.finditer(r"^    ot_dp_dly [^\n]+ u_(align_\w+) \([^\n]+$", text, re.M)}
        instance, body = receivers[sink]
        stem = f"align_{instance}_{port}"
        bench.append(f"if (1) begin : p{idx}")
        bench.append(f"wire [255:0] {stem}_in;")
        for half in (0,128):
            r = rows[sink,port,half]
            bench.append(f"assign {stem}_in[{half}+:128]=tag(tick-{r['land_v']},{2*idx+half//128});")
        for c in members:
            lo = c["lo"]
            r = rows[sink,port,lo]
            sig = c["signal"]
            tap = c["source"]
            if not tap.startswith(stem+"_in["):
                net = tap.split("[")[0]
                sk = f"{sink}.{port}[{lo}]"
                pin = sinks[sk][1]
                bit = int(pin.rsplit("[",1)[1][:-1])
                bench.extend([f"wire [511:0] {net};",
                              f"assign {net}[{bit}+:128] = tag(tick,{2*idx+lo//128});"])
            bench.extend([f"wire [127:0] {sig};", dlys[sig]])
        expr,=re.findall(r"\."+port+r"\(([^\n]+)\)",body)
        bench.append(f"wire [255:0] bank_v={expr};")
        bench.append("reg [127:0] extra_q; always @(posedge clk) extra_q<=bank_v[127:0];")
        bench.append(f"wire [255:0] observed=(mutant && {idx}==0) ? {{bank_v[255:128],extra_q}} : bank_v;")
        for lo in (0,128):
            row=rows[sink,port,lo]
            extra=strip[f"{sink}.{port}"][0] if strip_map else 0
            target=row["asb_v"] + row["land_c"]-row["asb_c"] + row["land_h"]-row["asb_h"] + extra
            max_target=max(max_target,target)
            bench.append(f"""always @(posedge clk) if(tick>={target+4}) begin
  if (observed[{lo}+:128] !== tag(tick-{target},{2*idx+lo//128}))
    $fatal(1,"receiver {sink}.{port}[{lo}] tick=%0d",tick);
  checks=checks+1;
end""")
        bench.append("end")
    bench.append(f"""initial begin
  repeat ({max_target+40}) begin @(negedge clk); tick=tick+1; end
  $display("matched %0d half-words at {len(ports)} receiver ports",checks);
  $finish;
end
endmodule""")
    src=out/"candidate_tb.sv"
    src.write_text("\n".join(bench)+"\n")
    sim=out/"candidate.vvp"
    subprocess.run(["iverilog","-g2012","-s","test","-o",sim,src,bind/"rtl/bind_cells.sv"],check=True)
    subprocess.run(["vvp",sim],check=True)
    neg=subprocess.run(["vvp",sim,"+mutant"],capture_output=True,text=True)
    if neg.returncode==0 or "receiver " not in neg.stdout:
        raise RuntimeError("mutant escaped or failed for unexpected reason: "+neg.stdout)
    print("negative control rejected: "+neg.stdout.splitlines()[0], flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("bind","manifest","out"):
        p.add_argument(arg,type=Path)
    p.add_argument("--strip-map",type=Path)
    a=p.parse_args()
    run(a.bind,a.manifest,a.out,a.strip_map)
