#!/usr/bin/env python3
"""Eight-die bench of qkd_hr_core_peer with its die_id input (define OT_KV_PEER_DIEID).

    python3 gen_tb.py REPO OUT.sv

Derived from rtl/test/mu_qwen_1018/tb_mu_peer_e2e.sv (4 users x 3 rounds = 12 jobs; +ABORT), the way KV-SIGN's
core_peer_rank_1226 bench is: eight identical cores replace the bench's one coordinator and eight rank codecs, and a
package fabric carries each class 9 frame to the die named in it.  In addition, every die's token service takes its
grant, allocation, fence and allocator-fault inputs from its own core, with the one-stage stations of bind/kv_host_wi
parent.sv, and every core takes its coordinator requests from its own die, as the hub does.
Parameters of the bench: WRONG_D/WRONG_ID (die WRONG_D is told WRONG_ID), ALL0 (every die told 0, today's core).
"""
import re
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
t = (repo / "rtl/test/mu_qwen_1018/tb_mu_peer_e2e.sv").read_text()
WRAPPER = sys.argv[3] if len(sys.argv) > 3 else "physical/die_plan/qwen_kvsys/bind/kv_host_wi/wrappers_s/qkd_hr_core_peer/qkd_hr_core_peer.sv"
w = (repo / WRAPPER).read_text()


def sub(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a))
    return s.replace(a, b)


def conns(text):
    """.port(expr) pairs of one instance text, expressions may hold parentheses"""
    r = {}
    for m in re.finditer(r"\.(\w+)\(", text):
        d, k = 1, m.end()
        while d:
            d += {"(": 1, ")": -1}.get(text[k], 0)
            k += 1
        r.setdefault(m[1], text[m.end():k - 1])
    return r


ports = {n: (d, int(h) + 1) for d, h, n in re.findall(r"^\s*(input|output)\s+wire \[(\d+):0\] (\w+);", w, re.M)
         if n != "die_id"}

s = t.index(" // ---------------- coordinator (MU 1)")
s2 = t.index(" qkd_host_tp8_coordinator_mu #(")
e = t.index(");", t.index(".post_pending(", s2)) + 2
co_inst = t[s2:e]
cm = conns(co_inst[co_inst.index("co("):])
r = t.index("  qkd_host_peer_rank_codec #(")
r_end = t.index("  qkd_host_native_token_endpoint", r)
rm = conns(t[t.index("rc(", r):r_end])

# hub-side signals of each die: coordinator port -> per-die expression
HUB_IN = {"token_request_valid": "ts_trv[d]", "token_request_token": "ts_trt[d]",
          "token_request_position": "ts_trp[d]", "token_request_gen": "ts_trg[d]", "token_grant_ready": "ts_tgr[d]"}
core = []
for n, (d, width) in ports.items():
    u, p = n.split("__")
    if p == "por_n":
        v = "por_n"
    elif p == "rst_n":
        v = "rst_n"
    elif u == "u_peer":
        v = {"fault": "lf[d]", "rx_v": "px_v[d]", "rx_d": "px_d[d]", "rx_cr": "px_cr[d]", "tx_v": "pt_v[d]",
             "tx_d": "pt_d[d]", "tx_cr": "pt_cr[d]"}.get(p, "" if d == "output" else "'0")
    elif u == "u_root_mux":
        v = "mf[d]"
    elif u == "u_coordinator":
        if d == "output":
            v = "cof[d]" if p == "fault" else ("co_o_%s[d]" % p if cm.get(p) else "")
        else:
            v = HUB_IN.get(p, cm.get(p))
    elif p == "recovery_clear":
        v = ""
    else:
        v = rm[p]
    assert v is not None, n
    core.append("  .%s(%s)" % (n, v))

decl = t[s:s2]
for p in cm:
    q = "u_coordinator__" + p
    if ports.get(q, ("", 0))[0] == "output" and p != "fault" and cm[p]:
        decl += " wire[%d:0]co_o_%s[0:7];\n" % (ports[q][1] - 1, p)
# die 0's coordinator-side signals keep the bench's names for its checks and monitors
decl += "".join(" assign %s=co_o_%s[0];\n" % (cm[p], p) for p in cm
                if cm[p] and ports.get("u_coordinator__" + p, ("", 0))[0] == "output" and p != "fault")

STN = ["allocated_delivered", "allocated_valid", "identity_fault", "token_grant_epoch", "token_grant_gen",
       "token_grant_position", "token_grant_tag", "token_grant_token", "token_grant_valid"]
fab = """ wire[7:0]lf,mf,cof;wire px_cr[0:7],pt_v[0:7];wire[527:0]pt_d[0:7];reg px_v[0:7],pt_cr[0:7];reg[527:0]px_d[0:7];
 assign co_fault=cof[0];
 // package fabric between the eight host ports: a class 9 frame goes to the die named in its destination field [13:11]
 reg[527:0]fq[0:7][0:255];integer fw[0:7],fr[0:7],fc[0:7],nfr[0:7];integer fa,fb,fd;
 initial for(fa=0;fa<8;fa=fa+1)begin fw[fa]=0;fr[fa]=0;fc[fa]=4;nfr[fa]=0;px_v[fa]=0;px_d[fa]=0;pt_cr[fa]=0;end
 always @(negedge ck)for(fb=0;fb<8;fb=fb+1)begin px_v[fb]=0;pt_cr[fb]=0;if(px_cr[fb]===1'b1)fc[fb]=fc[fb]+1;
   if(por_n&&rst_n&&pt_v[fb]===1'b1)begin pt_cr[fb]=1;fd=pt_d[fb][13:11];nfr[fb]=nfr[fb]+1;fq[fd][fw[fd]%256]=pt_d[fb];fw[fd]=fw[fd]+1;end
   if(fr[fb]<fw[fb]&&fc[fb]>0)begin px_v[fb]=1;px_d[fb]=fq[fb][fr[fb]%256];fr[fb]=fr[fb]+1;fc[fb]=fc[fb]-1;end
 end
"""
# one-stage stations of parent.sv between core and token service
for p in STN:
    width = ports["u_coordinator__" + p][1]
    fab += " reg[%d:0]st_%s[0:7];\n" % (width - 1, p)
fab += " always @(posedge ck)for(integer k=0;k<8;k=k+1)begin " + "".join(
    "st_%s[k]<=co_o_%s[k];" % (p, p) for p in STN) + "end\n"
fab += " initial for(integer k=0;k<8;k=k+1)begin " + "".join("st_%s[k]=0;" % p for p in STN) + "end\n"
fab += """ integer n_alloc[0:7],n_ready[0:7],n_bad[0:7],n_gv[0:7];reg av_z[0:7],gv_z[0:7];reg[52:0]alloc_log[0:7][0:63];
 initial for(integer k=0;k<8;k=k+1)begin n_alloc[k]=0;n_ready[k]=0;n_bad[k]=0;n_gv[k]=0;av_z[k]=0;gv_z[k]=0;end
 task summary;begin
  for(integer q=0;q<8;q=q+1)$display("SUMMARY die %0d told %0d: allocations seen %0d grant_valid rises %0d grant_ready cycles %0d token_service_fault %b mux %b codec %b link %b coordinator %b frames sent %0d selection errors %0d",
    q,die_of(q),n_alloc[q],n_gv[q],n_ready[q],ts_fault[q],mf[q],rc_fault[q],lf[q],cof[q],nfr[q],n_bad[q]);
 end endtask
 // end-of-test conditions on every die: no fault, grant taken on die 0 only, and the allocations a die sees are die
 // 0's in die 0's order, ending with die 0's last one.  The allocation is broadcast as the latest state, so a die may
 // skip an intermediate one (counted and printed, not an error).
 function integer die_bad;input integer dummy;integer q,j,k;begin die_bad=0;
  for(q=0;q<8;q=q+1)begin
   if(ts_fault[q]!==1'b0||mf[q]!==1'b0||rc_fault[q]!==1'b0||lf[q]!==1'b0||cof[q]!==1'b0)die_bad=die_bad+1;
   if(n_bad[q]!=0||n_alloc[q]==0||n_alloc[q]>n_alloc[0]||n_alloc[0]>64)die_bad=die_bad+1;
   if((q==0)!=(n_ready[q]!=0))die_bad=die_bad+1;
   k=0;
   for(j=0;j<n_alloc[q]&&j<64;j=j+1)begin while(k<n_alloc[0]&&k<64&&alloc_log[0][k]!==alloc_log[q][j])k=k+1;
    if(k>=n_alloc[0])die_bad=die_bad+1;k=k+1;end
   if(n_alloc[q]>0&&n_alloc[0]>0&&alloc_log[q][n_alloc[q]-1]!==alloc_log[0][n_alloc[0]-1])die_bad=die_bad+1;
  end
 end endfunction
 for(genvar d=0;d<8;d=d+1)begin:g_chk
  // what the token service samples: a new allocation = rise of allocated_valid or a new epoch
  reg[15:0]ep_z=0;
  always @(posedge ck)if(por_n&&rst_n)begin
   if(st_allocated_valid[d][0]&&(!av_z[d]||st_token_grant_epoch[d]!==ep_z))begin
    if(n_alloc[d]<64)alloc_log[d][n_alloc[d]]={st_token_grant_epoch[d],st_token_grant_token[d],st_token_grant_position[d][17:0],1'b0};
    n_alloc[d]=n_alloc[d]+1;ep_z<=st_token_grant_epoch[d];end
   av_z[d]<=st_allocated_valid[d][0];
   if(st_token_grant_valid[d][0]&&!gv_z[d])n_gv[d]=n_gv[d]+1;
   gv_z[d]<=st_token_grant_valid[d][0];
   if(ts_tgr[d])n_ready[d]=n_ready[d]+1;
   // a rank 1..7 die hands its hub the codec's allocation (white box)
   if(d!=0&&!ALL0&&d!=WRONG_D&&g_rk[d].c.u_peer_die_sel.ready_q===1'b1)begin   // from the edge the die number is in force
    if(co_o_allocated_valid[d]!==g_rk[d].c.u_peer_codec.allocated_valid
     ||co_o_token_grant_valid[d]!==(g_rk[d].c.u_peer_codec.allocated_valid&&!g_rk[d].c.u_peer_codec.allocated_delivered)
     ||co_o_token_request_ready[d]!==g_rk[d].c.u_peer_codec.allocated_valid
     ||co_o_token_grant_epoch[d]!==g_rk[d].c.u_peer_codec.allocated_epoch
     ||co_o_identity_fault[d]!==g_rk[d].c.u_peer_codec.fault)begin n_bad[d]=n_bad[d]+1;if(n_bad[d]<=3)$display("BADSEL die %0d t %0t av %b/%b gv %b rr %b epoch %h/%h idf %b/%b",d,$time,co_o_allocated_valid[d],g_rk[d].c.u_peer_codec.allocated_valid,co_o_token_grant_valid[d],co_o_token_request_ready[d],co_o_token_grant_epoch[d],g_rk[d].c.u_peer_codec.allocated_epoch,co_o_identity_fault[d],g_rk[d].c.u_peer_codec.fault);end
   end
  end
 end
"""
inst = """ function [2:0]die_of;input integer q;die_of=ALL0?3'd0:(q==WRONG_D)?3'(WRONG_ID):3'(q);endfunction
 for(genvar d=0;d<8;d=d+1)begin:g_rk
  qkd_hr_core_peer c(.ck(ck),.die_id(die_of(d)),
""" + ",\n".join(core) + ");\n"

n = t[:s] + decl + fab + inst + t[r_end:]

# token service of die d: inputs from its own core
TS = {"token_wrap_fence_valid": "co_o_recovery_complete[d]", "token_wrap_drained": "co_o_recovery_complete[d]",
      "token_wrap_link_reset_seen": "co_o_recovery_complete[d]", "token_wrap_retraining_done": "co_o_recovery_complete[d]",
      "token_allocator_fault": "st_identity_fault[d]", "token_request_ready": "co_o_token_request_ready[d]",
      "token_grant_valid": "st_token_grant_valid[d]", "token_grant_epoch": "st_token_grant_epoch[d]",
      "token_grant_token": "st_token_grant_token[d]", "token_grant_position": "st_token_grant_position[d]",
      "token_grant_generation": "st_token_grant_gen[d]", "token_grant_tag": "st_token_grant_tag[d]",
      "allocated_valid": "st_allocated_valid[d]", "allocated_delivered": "st_allocated_delivered[d]",
      "allocated_epoch": "st_token_grant_epoch[d]", "allocated_token": "st_token_grant_token[d]",
      "allocated_position": "st_token_grant_position[d]", "allocated_generation": "st_token_grant_gen[d]"}
a = n.index("ts(", n.index("qkd_host_ctrl_token_service_packet_collected_mu #("))
b = n.index(".terminal_accepted(c_acc[d]));", a)
body = n[a:b]
old = conns(body[3:])
for p, v in TS.items():
    body = sub(body, ".%s(%s)" % (p, old[p]), ".%s(%s)" % (p, v))
n = n[:a] + body + n[b:]
n = sub(n, "module tb_mu_peer_e2e;", "module tb_mu_peer_e2e;\n parameter integer WRONG_D=-1;\n parameter integer WRONG_ID=0;\n parameter integer ALL0=0;")
n = sub(n, " parameter integer UIDSLOT=0;", " parameter integer UIDSLOT=1;")
n = re.sub(r"\bco\.", "g_rk[0].c.u_coordinator.", n)
n = re.sub(r"(g_rk\[\w+\])\.rc\.", r"\1.c.u_peer_codec.", n)
n = n.replace("$finish;", "begin summary;$finish; end ")
# a die fault, a missing allocation or a selection error fails the run even where die 0's job checks pass
n = sub(n, "   if(fails==0)$display(\"PASS MU_PEER_ABORT", "   if(fails==0&&die_bad(0)==0)$display(\"PASS MU_PEER_ABORT")
n = sub(n, "  else if(fails==0)\n", "  else if(fails==0&&die_bad(0)==0)\n")
if "qkd_host_peer_rank_codec_r3" in w:          # the _r3 coordinator has the same names without the generate scopes
    for a, b in (("u_coordinator.g_mu.u_lifecycle.g_mu.u_lifecycle.g_mu.", "u_coordinator.u_lifecycle.u_lifecycle."),
                 ("u_coordinator.g_mu.u_lifecycle.post_", "u_coordinator.post_"), ("u_coordinator.g_mu.", "u_coordinator."), ("u_coordinator.u_peer.g_mu.", "u_coordinator.u_peer.")):
        n = n.replace(a, b)
    assert "u_coordinator.g_mu" not in n
out.write_text(n)
