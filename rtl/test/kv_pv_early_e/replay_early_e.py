#!/usr/bin/env python3
"""Replay real Vports, ASTK owner chains, EP RTL and mapped SRAM at 833 ps."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess


def delay(name, width, edges, source, sink):
    return f"pv_replay_delay #(.W({width}),.D({edges})) {name}(clk,{source},{sink});"


def stack_rtl(s, stack, rows):
    lines = [f"if (1) begin : stack_{stack}"]
    lines.append("wire [47:0] launch;")
    for vp, row in sorted(rows["vports"].items()):
        if row["stack"] != stack:
            continue
        lane = row["lane"]
        i = 4*s+lane
        rt,dq = row["rt"], row["dq"]
        sw = rows["fork"]["pv_start_wait"]
        vw = rows["fork"]["v_request_wait"]
        head = row["request"]
        stage = row["e_wait"]
        lines.extend([
            f"if (1) begin : vport_{lane}",
            f"wire [13:0] tag=14'(256*(cycle/16)+16*{lane}+cycle%16+128*({s}%2));",
            "wire [14:0] shifted, pr, old_pr, get0, get1, rsp0, rsp1, rsp0o, rsp1o;",
            "wire fault, old_fault;",
            f"wire [14:0] original;",
            f"wire [1023:0] actual_v;",
            delay("start_shift",15,sw,"{active,tag}","shifted"),
            delay("v_wait",15,vw,"shifted","pr"),
            "assign old_pr={active,tag};",
        ])
        for arm, pins in (("new",("pr","get0","get1","rsp0","rsp1",f"out_tag[{i}]","fault","actual_v")),
                          ("old",("old_pr","get0o","get1o","rsp0o","rsp1o","original","old_fault",""))):
            pr,g0,g1,r0,r1,out,f,v = pins
            if arm=="old":
                lines.append("wire [14:0] get0o,get1o;")
            vhi = v+"[1023:512]" if v else ""
            vlo = v+"[511:0]" if v else ""
            lines.extend([delay(f"{arm}_rq0",15,rt,g0,r0), delay(f"{arm}_rq1",15,rt,g1,r1),
                f"""qkd_pv16_vport_b #(.DQ({dq}),.RT({rt})) {arm}_port(
  .ck(clk),.rst_n(rst_n),.cfg_age({{8'd{dq},8'd{rt}}}),.pr_valid({pr}[14]),.pr_t({pr}[13:0]),
  .vq0_valid({g0}[14]),.vq0_t({g0}[13:0]),.vq1_valid({g1}[14]),.vq1_t({g1}[13:0]),
  .in0_valid({r0}[14]),.in0_vflag({r0}[14]),.in0_t({r0}[13:0]),.in0_epoch(16'd9),.in0_d(vword({r0}[13:0])),
  .in1_valid({r1}[14]),.in1_vflag({r1}[14]),.in1_t({r1}[13:0]),.in1_epoch(16'd9),.in1_d(vword({r1}[13:0])),
  .out_valid({out}[14]),.out_t({out}[13:0]),.out_epoch(),.out_v_hi({vhi}),.out_v_lo({vlo}),.fault({f}));"""])
        lines.extend([
            "wire [11:0] raw_er, tap, tap_late;",
            "qkd_pv_er_request request_fork(.ck(clk),.rst_n(rst_n),.pr_valid(shifted[14]),"
            ".pr_t(shifted[13:0]),.er_valid(raw_er[11]),.er_addr(raw_er[10:0]));",
            delay("er_tap",12,stage,"raw_er","tap"),
            delay("wrong_tap",12,1,"tap","tap_late"),
            f"wire [11:0] er=mode==1 ? {{out_tag[{i}][14],address(out_tag[{i}][13:0])}} : "
            f"(mode==2 && {i}==0 ? tap_late : tap);",
            delay("er_route",12,head,"er",f"launch[{12*lane}+:12]"),
            delay("baseline_v",15,sw+vw,"original","baseline"),
            "wire [14:0] baseline;",
            f"""always @(negedge clk) if(rst_n) begin
  if(fault || old_fault) $fatal(1,"Vport fault {vp}");
  if(baseline[14]===1'b1 || out_tag[{i}][14]===1'b1) begin
    if(out_tag[{i}]!==baseline || actual_v!==vword(baseline[13:0])) $fatal(1,"Vport lockstep {vp}");
  end
end""",
            "end"
        ])
    path = rows["stacks"][stack]
    for i in range(8):
        lines.extend([f"wire [47:0] f{i},next{i};",
                      f"wire [303:0] b{i},response{i};"])
        if not i:
            vector = ",".join(f"launch[{12*j}+:11]" for j in reversed(range(4)))
            valid = ",".join(f"launch[{12*j+11}]" for j in reversed(range(4)))
            lines += [f"assign f0={{{vector},{valid}}};", "assign b0=304'd0;"]
        else:
            lines.append(delay(f"fwd{i}",48,path["forward"][i-1],f"next{i-1}",f"f{i}"))
            lines.append(delay(f"bwd{i}",304,path["backward"][i-1],f"response{i-1}",f"b{i}"))
        lines.append(f"""wire [12:0] aso{i};
wire [632:0] ep{i};
wire fault{i};
qkd_astk_er_owner_st er{i}(
  .ck(clk),.rst_n(rst_n),.owner_id(3'd{i}),.read_v(f{i}[3:0]),.read_addr(f{i}[47:4]),
  .prev_v(b{i}[3:0]),.prev_addr(b{i}[47:4]),.prev_data(b{i}[303:48]),.prev_fault(1'b0),
  .next_v(next{i}[3:0]),.next_addr(next{i}[47:4]),.response_v(response{i}[3:0]),
  .response_addr(response{i}[47:4]),.response_data(response{i}[303:48]),
  .fault(fault{i}),.eso_v(1'b0),.aso(aso{i}),.com(ep{i}[552:537]),.esi(ep{i}[632:569]));
qkd_astk_ep_s mem{i}(.cal_exp(16'hffff),.eo(8'd0),.ck(clk),.rst_n(rst_n),.sq(5'd{i}),
  .so({{399'd0,aso{i}}}),.sf(1'b0),.si(ep{i}),.qi({{557'd0,14'd8192,1'b0}}),
  .xi(267'd0),.xo(),.zi(651'd0),.zo(),.ri(write_ep[{s}][{i}]),.xa(),.xe(136'd0));
always @(negedge clk) if(rst_n && fault{i}) $fatal(1,"ASTK owner fault {stack}.{i}");
""")
    lines.extend([f"assign {{e_data[{s}],e_addr[{s}],e_valid[{s}]}}=response7;", "end"])
    return lines


def emit(rows, template, stack_filter=None):
    stacks = sorted(rows["stacks"])
    lines = []
    for s, stack in enumerate(stacks):
        if stack_filter is None or stack_filter == stack:
            lines.extend(stack_rtl(s, stack, rows))
    max_v = max(r["hdr"]+r["cmd"] for r in rows["receivers"])
    max_e = max(r["e_return"] for r in rows["receivers"])
    lines.extend([
        f"reg [14:0] v_history[0:15][0:{max_v}];",
        f"reg [303:0] e_history[0:3][0:{max_e}];",
        f"""always @(posedge clk) begin
  for(integer v=0;v<16;v++) begin
    v_history[v][1]<=out_tag[v];
    for(integer n=2;n<={max_v};n++) v_history[v][n]<=v_history[v][n-1];
  end
  for(integer e=0;e<4;e++) begin
    e_history[e][1]<={{e_data[e],e_addr[e],e_valid[e]}};
    for(integer n=2;n<={max_e};n++) e_history[e][n]<=e_history[e][n-1];
  end
end""",
    ])
    checks = 0
    for j,row in enumerate(rows["receivers"]):
        p=rows["vports"][row["vport"]]
        if stack_filter is not None and stack_filter != p["stack"]:
            continue
        checks += 64
        s=stacks.index(p["stack"])
        lane=p["lane"]
        v=s*4+lane
        lo=row["source_bit"]
        q=(lo%64)//16
        dest=f'{row["sink"]}.{row["port"]}.{row["half"]}'
        lines.extend([
            f"if (1) begin : receiver_{j}",
            "wire [14:0] bank_v;",
            "wire [27:0] bank_e;",
            f"wire [10:0] a=address(bank_v[13:0]);",
            f"wire [63:0] golden_e=eword({s},int'(a[5:3]),int'({{a[10:7],a[6]}}),int'(a[2:0]));",
            (f"assign bank_v=v_history[{v}][{row['hdr']+row['cmd']}];"
             if row["hdr"]+row["cmd"] else f"assign bank_v=out_tag[{v}];"),
            (f"assign bank_e={{e_history[{s}][{row['e_return']}][{lane}],"
             f"e_history[{s}][{row['e_return']}][{4+lane*11}+:11],"
             f"e_history[{s}][{row['e_return']}][{48+lo}+:16]}};" if row["e_return"] else
             f"assign bank_e={{e_valid[{s}][{lane}],e_addr[{s}][{lane*11}+:11],e_data[{s}][{lo}+:16]}};"),
            f"""always @(negedge clk) if(rst_n && bank_v[14]===1'b1) begin
  checks=checks+1;
  if(bank_e!=={{1'b1,a,golden_e[{q*16}+:16]}}) begin
    if(mismatches==0) $display("E phase mismatch {dest} at %0t got=%h want=%h",$time,bank_e,{{1'b1,a,golden_e[{q*16}+:16]}});
    mismatches=mismatches+1;
  end
end""",
            "end"
        ])
    return template.replace("// GENERATED STACKS AND RECEIVERS", "\n".join(lines)).replace(
        "EXPECTED_CHECKS", str(checks))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("rows", "tree", "out"):
        p.add_argument(name,type=Path)
    p.add_argument("--stack", choices=("EN", "ES", "WN", "WS"), help="isolate a production-width ASTK stack")
    p.add_argument("--sim", choices=("iverilog", "verilator"), default="iverilog")
    p.add_argument("--jobs", type=int, default=1)
    a=p.parse_args()
    t=a.tree
    src=[
        t/"rtl/qwen_sys/kv_bootage_20261019/qkd_pv16_vport_b.sv",
        t/"rtl/qwen_sys/split_20261014/qkd_astk_er_owner_st.sv",
        t/"rtl/qwen_sys/split_20261014/qkd_astk_static_leaves.sv",
        t/"rtl/hdc/ot_hdc_fastfp.sv",
        t/"rtl/hdc/ot_hdc_fp32_add_lat.sv",
        t/"rtl/hdc/ot_hdc_fp32_add_lat_nr.sv",
        t/"rtl/hdc/ot_hdc_delay.sv",
        Path(__file__).resolve().parents[2]/"qwen_sys/kv_bootage_20261019/qkd_pv_er_request.sv",
        t/"rtl/hdc/ot_hdc_prefix.sv",
    ]
    for mem in ("ot_sram_1r1w_64x128_m1_r2c2","ot_sram_1r1w_256x128_m1_r2c2"):
        src.append(t/"physical/qkd_astk_strip/macros"/mem/(mem+".v"))
    a.out.mkdir()
    rows=json.loads(a.rows.read_bytes())
    test=a.out/"gen.sv"
    test.write_text(emit(rows,Path(__file__).with_name("tb_early_e.sv").read_text(), a.stack))
    env = dict(os.environ, TMPDIR=str(a.out.resolve()))
    if a.sim == "verilator":
        obj = a.out.resolve()/"obj"
        binary = obj/"Vtb_early_e"
        compile_cmd = ["verilator", "--binary", "--timing", "--assert", "-Wno-fatal",
                       "-j", str(a.jobs), "--output-split", "8000", "--output-split-cfuncs", "1500",
                       "--Mdir", obj, "--top-module", "tb_early_e", test, *src]
        run_cmd = [binary]
    else:
        binary = a.out/"replay.vvp"
        compile_cmd = ["iverilog", "-g2012", "-s", "tb_early_e", "-o", binary, test, *src]
        run_cmd = ["vvp", binary]
    subprocess.run(compile_cmd, check=True, env=env)
    (a.out/"sources.json").write_text(json.dumps({str(f):hashlib.sha256(f.read_bytes()).hexdigest()
                                                  for f in [a.rows,test,*src]},indent=2)+"\n")
    for mode in (0,1,2) if a.stack in (None, "EN") else (0,1):
        subprocess.run([*run_cmd, f"+mode={mode}"], check=True, env=env)


if __name__=="__main__":
    main()
