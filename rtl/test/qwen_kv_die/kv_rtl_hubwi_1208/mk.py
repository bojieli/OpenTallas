# build the bench sources from the GENERATED parent: kvhw_* modules and the real FIFO-port chain cells.
import re,sys
p=open(sys.argv[1]).read(); out=sys.argv[2]
def mod(n):
    m=re.search(r"^module %s\b.*?^endmodule"%n,p,re.M|re.S); return m.group(0)+"\n"
open(out+"/kvhw_mods.sv","w").write("".join(mod(n) for n in ("kvhw_vp","kvhw_cp","kvhw_fifo2","kvhw_pre_u_hx")))
lines=p.split("\n")
def cells(tag):
    return [l for l in lines if re.match(r"\s*(kvhw_fifo2 .* u_%s_|kvhw_pre_u_hx u_%s_|assign %s_(rd|wr|all_empty|busy)\b)"%(tag,tag,tag),l)]
def declw(ws,w):
    return "".join("  wire [%d:0] %s;\n"%(w-1,x) for x in ws)
def sub(l,pairs):
    for a,b in pairs: l=l.replace(a,b)
    return l
RST=r"\g_mu.u_rank.g_mu.u_qm.u_rsi.reset_pipe [1] "
res=[]
for tag,W in (("kvhw_fpr_hx",514),("kvhw_fpr_ox",289),("kvhw_fpr_rx",256),("kvhw_fpw_ox",289)):
    cs=cells(tag); body="\n".join(cs)
    body=re.sub(r"\.clk\([^)]*\)",".clk(clk)",body); body=re.sub(r"\.rst_n\(\\\S+ \[1\] \)",".rst_n(rst_n)",body)
    s=tag.split("_")[1][-1] if False else tag.split("_")[2]
    if tag.startswith("kvhw_fpr"):
        q=r"\g_mu.u_rank.g_mu.u_qm."
        # consumer side nets
        body=re.sub(r"\.q\(\{kvhw_fpr_hx_pre_q, \{.*?\}\}\)\);",".q({kvhw_fpr_hx_pre_q, cq}));",body)
        body=body.replace(q+s+"_pop ","crd").replace(q+s+"_empty ","cempty").replace(q+s+"_head ","cq")
        wires=set(re.findall(r"\b(%s_a\d*_(?:full|empty|q)|%s_b_full|%s_pre_[dq])\b"%(tag,tag,tag),body))
        dec="".join("  wire %s%s;\n"%("[%d:0] "%(W-1) if x.endswith("_q") and "pre" not in x else "",x) for x in sorted(wires))
        res.append("module dut_%s (input wire clk, input wire rst_n, output wire %s_rd, input wire %s_rempty, input wire [%d:0] %s_rdata,\n"
                   "  input wire crd, output wire cempty, output wire [%d:0] cq, output wire %s_all_empty, output wire precomputed);\n%s%s\n  assign precomputed = %s;\nendmodule\n"
                   %(tag,tag,tag,W-1,tag,W-1,tag,dec,body,"kvhw_fpr_hx_pre_q" if s=="hx" else "1'b0"))
    else:
        q=r"\g_mu.u_rank.g_mu.u_qm."
        body=body.replace(q+"ox_wr ","pwr").replace(q+"ox_w ","pd").replace(q+"ox_full ","pfull")
        wires=set(re.findall(r"\b(%s_[st]\d*_(?:full|empty|q))\b"%tag,body))
        dec="".join("  wire %s%s;\n"%("[%d:0] "%(W-1) if x.endswith("_q") else "",x) for x in sorted(wires))
        res.append("module dut_%s (input wire clk, input wire rst_n, input wire pwr, input wire [%d:0] pd, output wire pfull, output wire kvhw_fpw_ox_ready,\n"
                   "  output wire %s_wr, output wire [%d:0] %s_wdata, input wire %s_wfull, output wire %s_busy);\n%s%s\nendmodule\n"%(tag,W-1,tag,W-1,tag,tag,tag,dec,body))
open(out+"/kvhw_chains.sv","w").write("".join(res))
