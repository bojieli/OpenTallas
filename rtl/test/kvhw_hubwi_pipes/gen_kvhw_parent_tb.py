#!/usr/bin/env python3
"""KVT-HUBWI: testbench of the generated kv3_hub_Wi host parent itself (bind/kv_host_wi/parent.sv) with the hr cores replaced by
stubs whose outputs the bench drives.  Every module input and core output is random each cycle.  Checked against
parent_stations.json:
  reset relays   every leaf net, every core reset pin on a leaf and the module output assert asynchronously with the core's
                 reset output and release together, exactly `stages` clock edges after it (short pulses never release);
  follow         boot_go = the core output `stages` edges later, cleared while die_rst_n is asserted;
  stations       the net a stationed core output drives = that output `stages` edges earlier, bit for bit (all PHY tx_flit
                 slices and tx_v with one depth, end to end to the module ports);
  input stations the core pin = the parent expression that fed it `stages` edges earlier.
usage: gen_kvhw_parent_tb.py BINDDIR OUT [MUTANT]   writes OUT/stubs.sv, OUT/parent_mut.sv, OUT/tb.sv"""
import glob, json, re, sys
from pathlib import Path

MUT = {  # name: (cell instance, old, new)
    "rel_early": ("u_kvhw_rr_host_rst_n_c_qkd_hr_core_tx", "_m1)", "_m0)"),
    "no_async": ("u_kvhw_rr_host_rst_n_m0", ".arst_n(kvhw_rr_host_rst_n_raw)", ".arst_n(1'b1)"),
    "follow_noclr": ("u_kvhw_fl_boot_go_0", ".arst_n(kvhw_rr_link_rst_n_raw)", ".arst_n(1'b1)"),   # the spec's follow reset
    "txv_short": ("u_kvhw_st_qkd_hr_phy_adp_3__tx_v", ".D(3)", ".D(2)"),
    "exec_long": ("u_kvhw_is_qkd_hr_core_prompt__u_program__execution_active", ".D(1)", ".D(2)"),
    "fault_short": ("u_kvhw_is_qkd_hr_core_guard__u_guard__physical_faults", ".D(2)", ".D(1)"),
    # HUBWI-RETIME retime spec only
    "nr_early": ("u_kvhw_nr0_c_qkd_hr_cdc_ci", "_m1)", "_m0)"),
    "nr_noasync": ("u_kvhw_nr0_m0", ".arst_n(\\g_mu.u_rank.g_mu.u_qm.u_rsi.reset_pipe [1] )", ".arst_n(1'b1)"),
    "pf_short": ("u_kvhw_st_qkd_hr_core_prompt__u_records__fault", ".D(3)", ".D(2)"),
}
TOP = "qkd_host_root_admission_obsx_bo1_c45"


def main():
    b, out = Path(sys.argv[1]), Path(sys.argv[2])
    mut = sys.argv[3] if len(sys.argv) > 3 else ""
    out.mkdir(parents=True, exist_ok=True)
    src = (b / "parent.sv").read_text()
    rec = json.loads((b / "parent_stations.json").read_text())
    if mut:
        cell, old, new = MUT[mut]
        if mut == "rel_early" and any(r.get("chain") for r in rec["rows"]):
            cell += "_h0"            # relay with private chains: the first chain flop takes an earlier mid flop
        lines = src.split("\n")
        hit = [i for i, l in enumerate(lines) if re.search(r"\b%s \(" % re.escape(cell), l)]
        assert len(hit) == 1 and old in lines[hit[0]], (mut, len(hit))
        lines[hit[0]] = lines[hit[0]].replace(old, new)
        src = "\n".join(lines)
    (out / "parent_mut.sv").write_text(src)
    stubs, outs = [], {}
    for f in sorted(glob.glob(str(b / "wrappers_s/*/*.sv"))):
        s = Path(f).read_text()
        s = s[s.index("module "):]
        name = re.match(r"module\s+(\w+)", s).group(1)
        ports = re.findall(r"^\s*(input|output)\s+wire\s*(\[(\d+):(\d+)\])?\s*(\w+)\s*;", s, re.M)
        outs[name] = {p[4]: (int(p[2]) - int(p[3]) + 1 if p[1] else 1) for p in ports if p[0] == "output"}
        decl = ",\n".join(f"  {d} {'reg' if d == 'output' else 'wire'} {r} {n}" for d, r, _h, _l, n in ports)
        stubs.append(f"module {name} (\n{decl}\n);\n  initial begin\n" +
                     "".join(f"    {n} = '0;\n" for d, *_x, n in ports if d == "output") + "  end\nendmodule\n")
    (out / "stubs.sv").write_text("".join(stubs))
    # parse the form that is simulated (KVHW_WIRE not defined): a core removed by the optional bypass has no stub instance
    live = re.sub(r"`ifdef KVHW_WIRE\n(?:(?!`else|`endif).)*?\n`else\n((?:(?!`endif).)*?)`endif", r"\1", src, flags=re.S)
    insts = {m.group(2): m.group(1) for m in re.finditer(r"^\s*(qkd_hr_\w+)\s+(host__\w+)\s*\(", live, re.M)}
    top = live[live.index(f"module {TOP}"):]
    top = top[:top.index("\nendmodule")]
    ins = re.findall(r"^  input\s*(\[\d+:\d+\])?\s*(\w+)\s*;", top, re.M)
    relays = [r for r in rec["rows"] if r["kind"] == "reset_relay"]
    follows = [r for r in rec["rows"] if r["kind"] == "follow"]
    stations = [r for r in rec["rows"] if r["kind"] == "station"]
    istn = [r for r in rec["rows"] if r["kind"] == "input_station"]
    raw_ports = {(r["inst"], r["port"]) for r in relays}
    clocks = [n for _r, n in ins if n == "clk" or n.startswith("ck_")]
    def dut(e):  # every identifier of a parent expression, referenced inside the DUT (escaped names need their space)
        e = re.sub(r"(\\[^\s,{}]+)\s*", r"\1 ", e)
        return re.sub(r"(\\\S+ |(?<![\w'$.\\])[A-Za-z_]\w*)", r"dut.\1", e)
    t = ["`timescale 1ns/1ps", "module tb_kvhw_parent;", "  reg clk = 0; always #5 clk = ~clk;"]
    conns = []
    for r, n in ins:
        if n in clocks:
            w = int(re.match(r"\[(\d+)", r).group(1)) + 1 if r else 1
            conns.append(f".{n}({{{w}{{clk}}}})")
        else:
            t.append(f"  reg {r} {n} = '0;")
            conns.append(f".{n}({n})")
    t.append(f"  {TOP} dut ({', '.join(conns)});")
    t.append("  integer errors = 0, cyc = 0, checks = 0;")
    t.append("  task bad(input string w); begin errors++; if (errors < 25) $display(\"MISMATCH %s @%0d\", w, cyc); end endtask")
    drive, check_async, edge_model, check_edge, cover = [], [], [], [], []

    def rnd(name, w):
        if w <= 32:
            return f"    {name} = {w}'($urandom);"
        return f"    {name} = {w}'({{{', '.join(['$urandom'] * ((w + 31) // 32))}}});"

    for r, n in ins:
        if n not in clocks:
            w = int(re.match(r"\[(\d+):(\d+)", r).group(1)) + 1 if r else 1
            drive.append(rnd(n, w))
    for inst, mod in sorted(insts.items()):
        for p, w in outs[mod].items():
            if (inst, p) not in raw_ports:
                drive.append(rnd(f"dut.{inst}.{p}", w))
    for k, r in enumerate(relays):
        net, D, raw = r["net"], r["release_cycles"], f"dut.{r['inst']}.{r['port']}"
        t.append(f"  integer rc{k} = 0, rl{k} = 0, ru{k} = 0;")
        drive.append(f"    if (rl{k} == 0) begin {raw} = ~{raw}; rl{k} = {raw} ? $urandom_range(1, 14) : $urandom_range(1, 5); ru{k}++; end\n    rl{k}--;\n    if (!{raw}) rc{k} = 0;")
        obs = [f"dut.{net}"]
        for g in r["leaves"]:
            if g != "port":
                obs.append(f"dut.kvhw_rr_{net}_{g}")
        for m in re.finditer(r"^\s*(qkd_hr_\w+)\s+(host__\w+)\s*\((.*?)\n\s*\);", top, re.S | re.M):
            for p in re.findall(r"\.(\w+)\(kvhw_rr_%s_c_\w+\)" % net, m.group(3)):
                obs.append(f"dut.{m.group(2)}.{p}")
        for o in obs:
            chk = f"    if ({o} !== (rc{k} == {D})) bad(\"{net} {o.split('.', 1)[1]}\"); checks++;"
            check_async.append(chk)
            check_edge.append(chk)
        edge_model.append(f"    if ({raw}) begin if (rc{k} < {D}) rc{k}++; end else rc{k} = 0;")
        cover.append((f"{net} releases", f"ru{k}"))
    nets = [r for r in rec["rows"] if r["kind"] == "net_reset_relay"]
    for k, r in enumerate(nets):
        net, D = r["net"] + " ", r["stages"]
        root = f"dut.{net}"
        t.append(f"  integer nc{k} = 0, nu{k} = 0;")
        obs = [f"dut.kvhw_nr{k}_{g}" for g in r["leaves"]]
        for m in re.finditer(r"^\s*(qkd_hr_\w+)\s+(host__\w+)\s*\((.*?)\n\s*\);", top, re.S | re.M):
            for p in re.findall(r"\.(\w+)\(kvhw_nr%d_c_\w+ ?\)" % k, m.group(3)):
                obs.append(f"dut.{m.group(2)}.{p}")
        for o in obs:
            chk = f"    if (!{root}) nc{k} = 0;\n    if ({o} !== (nc{k} == {D})) bad(\"net reset {o.split('.', 1)[1]}\"); checks++;"
            check_async.append(chk)
            check_edge.append(chk)
        edge_model.append(f"    if ({root}) begin if (nc{k} < {D}) begin nc{k}++; if (nc{k} == {D}) nu{k}++; end end else nc{k} = 0;")
        cover.append((f"net reset {k} releases", f"nu{k}"))
    for k, r in enumerate(follows):
        D, rr = r["cycles"], next(x for x in relays if x["net"] == r["reset"])
        raw, src_ = f"dut.{rr['inst']}.{rr['port']}", f"dut.{r['inst']}.{r['port']}"
        t.append(f"  reg [{D - 1}:0] fs{k} = '0; integer fh{k} = 0;")
        drive.append(f"    if (!{raw}) fs{k} = '0;")
        edge_model.append(f"    if (!{raw}) fs{k} = '0; else fs{k} = {{fs{k}[{D - 2}:0], {src_}}};")
        c = f"    if (dut.{r['net']} !== fs{k}[{D - 1}]) bad(\"follow {r['net']}\"); checks++;"
        check_async.append(c)
        check_edge.append(c + f"\n    if (fs{k}[{D - 1}]) fh{k}++;")
        cover.append((f"follow {r['net']} high", f"fh{k}"))
    for k, r in enumerate(stations + istn):
        D, W = r["cycles"], r["width"]
        if r["kind"] == "station":
            source, sink = f"dut.{r['inst']}.{r['port']}", dut(r["net"])
        else:
            source, sink = dut(r["net"]), f"dut.{r['inst']}.{r['port']}"
        t.append(f"  reg [{W - 1}:0] h{k} [0:{D - 1}]; integer ch{k} = 0;")
        shift = "".join(f"h{k}[{i}] = h{k}[{i - 1}]; " for i in range(D - 1, 0, -1))
        edge_model.append(f"    if ({D > 1:d}) begin {shift}end\n    h{k}[0] = {source};")
        if D > 1:
            edge_model[-1] = f"    {shift}h{k}[0] = {source};"
        else:
            edge_model[-1] = f"    h{k}[0] = {source};"
        check_edge.append(f"    if (cyc > 8) begin if ({sink} !== h{k}[{D - 1}]) bad(\"{r['kind']} {r['inst']}.{r['port']}\"); checks++; if (h{k}[{D - 1}] !== '0) ch{k}++; end")
        cover.append((f"{r['inst']}.{r['port']}", f"ch{k}"))
    t += ["  task drive; begin"] + drive + ["  end endtask",
          "  task check_async; begin"] + check_async + ["  end endtask",
          "  task model; begin"] + edge_model + ["  end endtask",
          "  task check_edge; begin"] + check_edge + ["  end endtask",
          "  initial begin", "    for (cyc = 0; cyc < 6000; cyc++) begin",
          "      @(negedge clk); drive(); #1; check_async();",
          "      model(); @(posedge clk); #1; check_edge();", "    end"]
    for what, v in cover:
        t.append(f"    if ({v} < 3) begin errors++; $display(\"NOCOVER {what} %0d\", {v}); end")
    t += [f"    if (errors == 0) $display(\"PASS relays {len(relays)} follow {len(follows)} stations {len(stations)} input_stations {len(istn)} net_resets {len(nets)} checks %0d\", checks);",
          "    else $display(\"FAIL errors %0d\", errors);", "    $finish;", "  end", "endmodule", ""]
    (out / "tb.sv").write_text("\n".join(t))


if __name__ == "__main__":
    main()
