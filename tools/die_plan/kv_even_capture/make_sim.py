"""Produce a latency-aware testbench from the canonical even-tile port list."""
import json
import re
from pathlib import Path

ports = re.findall(r"^\s*(input|output)\s+wire\s+(?:\[(\d+):0\]\s+)?(\w+)", Path("ports.sv").read_text(), re.M)
rank_file = Path("input_rank_cycles")
ranks = int(rank_file.read_text()) if rank_file.exists() else 1
assert ranks in (1, 2)
clocks = {"clk", "clk_t1", "clk_t2", "clk_t3", "clk_c1", "clk_c2", "clk_c3", "clk_c4"}
inputs = [(p, int(n or 0) + 1) for kind, n, p in ports if kind == "input" and p not in clocks]
outputs = [(p, int(n or 0) + 1) for kind, n, p in ports if kind == "output"]
assert sum(w for _, w in inputs) == 3060
assert set(p for _, _, p in ports if p in clocks) == clocks
# The logical macro stubs model one synchronous edge. The gated physical views
# expose unused legacy clock pins. Verify those pins have no loads in the
# source ODB named by the corridor receipt before accepting the single-edge model.
def physical_clocks(match):
    master, body = match.groups()
    lef = Path("macros", master + ".lef").read_text()
    physical = set(re.findall(r"^  PIN (\w+__clk)\[0\]$", lef, re.M))
    logical = set(re.findall(r"input wire \[0:0\] (\w+__clk)", body))
    assert len(logical) == 1 and logical <= physical, master
    edge = next(iter(logical))
    extra = sorted(physical - logical)
    header, logic = body.split(");", 1)
    header += "".join(",\n    input wire [0:0] " + name for name in extra)
    receipt = json.loads(Path("macros", master + ".gds.json").read_text())
    trace = json.loads(Path("clock_loads", master + ".json").read_text())
    assert trace["master"] == master and trace["odb_sha256"] == receipt["db_sha256"]
    assert trace["ports"][edge+"[0]"]["direct"] > 0
    for p in extra:
        assert trace["ports"][p+"[0]"]["direct"] == 0
    checks = f"\n    integer good_edges=0; always @(posedge {edge}) good_edges=good_edges+1;"
    checks += '\n    final if (good_edges<100) $fatal(1,"active hard clock did not toggle");'
    for name in extra:
        checks += f"\n    always @({edge}) begin #1; if ({name} !== 1'bz) $fatal(1, \"unused clock {name} unexpectedly driven\"); end"
    return f"module {master} ({header});{logic}{checks}\nendmodule"


stub = Path("stubs.sv").read_text()
stub, count = re.subn(r"module (kv3_head_eighth_e[026]) \((.*?)endmodule", physical_clocks, stub, flags=re.S)
assert count == 3
Path("stubs.sim.sv").write_text("`timescale 1ns/1ps\n" + stub)
lines = ["`timescale 1ns/1ps", "module TAPCELL_ASAP7_75t_R(); endmodule", "module ranked_tb;", "reg clk = 0;", "integer cyc, errs=0, unknowns=0, toggles=0;",
         "wire bypass=$test$plusargs(\"bypass\");", "always #5 clk=~clk;"]
for p, w in inputs:
    lines += [f"reg [{w-1}:0] {p}=0, delayed_{p}=0;", f"always @(posedge clk) delayed_{p}<={p};"]
    if ranks == 2:
        lines += [f"reg [{w-1}:0] second_{p}=0;", f"always @(posedge clk) second_{p}<=delayed_{p};"]
for p, w in outputs:
    lines.append(f"wire [{w-1}:0] gold_{p}, gate_{p};")
    lines.append(f"reg [{w-1}:0] last_{p};")
for version, prefix in (("before", "gold"), ("after", "gate")):
    original = Path(version + ".v").read_text()
    renamed, count = re.subn(r"\bmodule\s+\S+?\s*\(", f"module kv_{version} (", original, count=1)
    assert count == 1
    Path(version + ".sim.v").write_text(renamed)
    conns = [f".{p}(clk)" for p in sorted(clocks)]
    for p, _ in inputs:
        v = p if version == "after" else ("delayed_" if ranks == 1 else "second_") + p
        if p == "a_bt_i" and version == "before":
            early = p if ranks == 1 else "delayed_" + p
            v = f"bypass ? {early} : {v}"
        conns.append(f".{p}({v})")
    conns.extend(f".{p}({prefix}_{p})" for p, _ in outputs)
    lines.append(f"kv_{version} {prefix} (\n" + ",\n".join(conns) + ");")
lines += ["initial begin", "for (cyc=0; cyc<112; cyc=cyc+1) begin", "@(negedge clk); #1;"]
for p, w in inputs:
    if p == "rel_i":
        lines.append("rel_i = cyc>=12 && !(cyc>=76 && cyc<81);")
    elif p == "strap_hid":
        lines.append("strap_hid = (cyc<76) ? 2'b10 : 2'b01;")
    else:
        for k in range(0, w, 32):
            lines.append(f"{p}[{min(w-1,k+31)}:{k}] = $random;")
lines += ["#1;", "if (cyc>=32) begin"]
for p, _ in outputs:
    lines.extend([f"if (gold_{p} !== gate_{p}) begin",
                  f'  if (errs<5) $display("MISMATCH {p} cycle %0d",cyc); errs=errs+1; end',
                  f"if ($isunknown(gold_{p}) || $isunknown(gate_{p})) begin",
                  f'  if (unknowns<5) $display("UNKNOWN {p} cycle %0d",cyc); unknowns=unknowns+1; end',
                  f"if (last_{p} !== gate_{p}) toggles=toggles+1;",
                  f"last_{p}=gate_{p};"])
lines += ["end", "end", '$display("RANK_SIM cycles=80 bus_mismatches=%0d unknown_bus_samples=%0d changed_bus_samples=%0d",errs,unknowns,toggles);',
          'if (unknowns==0 && toggles>0 && !bypass && errs==0) $display("RANK_SIM PASS");',
          'if (unknowns==0 && toggles>0 && bypass && errs>0) $display("RANK_SIM DETECTED");',
          "$finish;", "end", "endmodule"]
Path("compare.sv").write_text("\n".join(lines)+"\n")
