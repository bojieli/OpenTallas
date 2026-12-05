#!/usr/bin/env python3
"""HUBWI-RETIME 12-05: lockstep bench of OT_KVS_GRP_LVREG in qkd_kvs_grp_r2c (bind/kv45/group_r2c_native.sv).
The unchanged release core is replaced by a port-only stub; the retimed local view u_core.i_ctl (and every wrapper
output) of the DUT is compared each cycle with the default build.  The strap slg__cfg_group is constant within an
episode (it is a die ID strap) and changes only with a settle window.  usage: gen_kvs_grp_lvreg_tb.py ROOT OUT"""
import re, sys
from pathlib import Path

root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
src = (root / "physical/die_plan/qwen_kvsys/bind/kv45/group_r2c_native.sv").read_text()
mod = src[src.index("module qkd_kvs_grp_r2c ("):src.index("\nendmodule", src.index("module qkd_kvs_grp_r2c (")) + 10]
ports = re.findall(r"^\s*(input|output)\s+wire\s*(?:\[(\d+):0\])?\s*(\w+),?\s*(?://.*)?$", mod[:mod.index(");")], re.M)
W = {n: int(h) + 1 if h else 1 for _d, h, n in ports}
ref = mod.replace("module qkd_kvs_grp_r2c (", "module qkd_kvs_grp_r2c_ref (").replace("`ifdef OT_KVS_GRP_LVREG\n", "`ifdef OT_KVS_GRP_LVREG_NEVER\n")
(out / "dut.sv").write_text("`timescale 1ns/1ps\n" + mod); (out / "ref.sv").write_text("`timescale 1ns/1ps\n" + ref)
inst = mod[mod.index("qkd_kvs_grp u_core ("):]; inst = inst[:inst.index(");")]
conns = re.findall(r"\.(\w+)\(", inst)
extra = {"y__est__0_1": 1, "y__tok": 18, "y__tep": 16, "o_ctl": 144, "o_dn": 271, "i_up": 144}
stub = []
for c in conns:
    w = W.get(c, extra.get(c))
    isout = (c in W and next(d for d, _h, n in ports if n == c) == "output")
    stub.append(f"  {'output' if isout else 'input'} wire [{w - 1}:0] {c}")
(out / "stub.sv").write_text("`timescale 1ns/1ps\nmodule qkd_kvs_grp (\n" + ",\n".join(stub) + "\n);\nendmodule\n")
t = ["`timescale 1ns/1ps", "module tb_kvs_grp_lvreg;", "  reg ck=0; always #5 ck=~ck;"]
ins = [(n, W[n]) for d, _h, n in ports if d == "input" and n not in ("ck", "hck")]
outs = [(n, W[n]) for d, _h, n in ports if d == "output"]
for n, w in ins: t.append(f"  reg [{w-1}:0] {n}='0;")
for n, w in outs: t.append(f"  wire [{w-1}:0] d_{n}, r_{n};")
for p, m, nm in (("d_", "qkd_kvs_grp_r2c", "dut"), ("r_", "qkd_kvs_grp_r2c_ref", "refm")):
    t.append(f"  {m} {nm}(.ck(ck),.hck(ck)," + ",".join([f".{n}({n})" for n, _ in ins] + [f".{n}({p}{n})" for n, _ in outs]) + ");")
t += ["  integer cyc, errors=0, hold=0, settle=0, checks=0, live=0; reg [7:0] taps=0;", "  function [319:0] rnd(); for(int j=0;j<10;j++) rnd[32*j+:32]=$urandom; endfunction",
      "  initial begin", "    for(cyc=0;cyc<200000;cyc++) begin", "      @(negedge ck);",
      "      if(hold==0) begin slg__cfg_group=3'($urandom); hold=$urandom_range(60,900); settle=40; end", "      hold--;"]
for n, w in ins:
    if n != "slg__cfg_group": t.append(f"      {n}={w}'(rnd());")
cmp_ = "dut.u_core.i_ctl!==refm.u_core.i_ctl" + "".join(f" || d_{n}!==r_{n}" for n, _ in outs)
t += ["      @(posedge ck); #1;", "      if(settle>0) settle--; else if(cyc>80) begin checks++; taps[slg__cfg_group]=1'b1; if(|dut.u_core.i_ctl[193:0]) live++;",
      f"        if({cmp_}) begin errors++; if(errors<10) $display(\"MISMATCH @%0d group %0d\",cyc,slg__cfg_group); end", "      end",
      "      // between edges too: the view must not depend on the input pins combinationally", "      @(negedge ck); #1;",
      "      for(int z=0;z<9;z++) i_ctl[32*z+:30]=$urandom; #1;",
      f"      if(settle==0 && cyc>80 && ({cmp_})) begin errors++; if(errors<10) $display(\"MISMATCH comb @%0d\",cyc); end",
      "    end", "    if(checks<100000||live<10000||taps!=8'hff) begin errors++; $display(\"NOCOVER %0d %0d %h\",checks,live,taps); end",
      "    if(errors==0) $display(\"BENCH PASS checks %0d\",checks); else $display(\"BENCH FAIL errors %0d\",errors);", "    $finish;", "  end", "endmodule", ""]
(out / "tb.sv").write_text("\n".join(t))
