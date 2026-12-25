"""KV-PVFIX 12-06: control-only trunk repair (derived from rtl/test/kv_pvalign_join/full_trunk.py @81b88d8fc10).
Mode balanced_ctl = the balanced repair WITHOUT the pads on the held join data y[255:0] of the inject nodes
(ot_qwen_tp8_pv_join_t holds y until its next result; qkd_rlyi_258s samples it only on its select).  Negative controls:
_nc_s (one select pad one stage short), _nc_a (one stream pad one stage short), _nc_nohold (join data NOT held: must fail,
proves the repair rests on the hold).
Replay all result injectors and the native header from one frozen sink graph.

The boundary is the join output. Each join emits its uniquely tagged, held
512-bit word and a one-cycle valid at its actual cmd[31] depth plus the
common join latency. The as-built comparison restores pre-bind edge depths.
"""
import argparse
from collections import defaultdict
import hashlib
import json
import mmap
from pathlib import Path
import re
import subprocess

NC_S = "T0Q1_30_r0"
NC_A = "T0Q0_3_r0"
INST = r"pvw_[01]__u_(?:T[01]Q[01]_\d+_r0|RH_r0)"
SINK = re.compile(rb'"('+INST.encode()+rb'|pvw_[01]__u_s\d+_j)\.(\w+)\[(\d+)\]": (\[[^\]]*?\](?:", [^\]]+\])?)')
PORT = re.compile(r"(\w+)\.(\w+)\[(\d+)\]")


def load_graph(bind):
    depths={}
    bg=json.loads((bind/"bus_groups.json").read_text())
    rows=[(g["sink"],m) for g in bg["landing"] for m in g["members"]]
    rows += [(m["sink"],m) for m in bg["internal"]]
    for inst,m in rows:
        if not (re.fullmatch(INST,inst) or inst.endswith("_j") and m["sink_port"]=="join_go"):
            continue
        for lo,hi in m["sink_bits"]:
            for k in range(lo,hi+1):
                depths[inst,m["sink_port"],k]=m["asbuilt_stages"],m["landed_stages"]
    pipes=json.loads((bind/"bind_core_input_pipe.json").read_text())
    inputs=defaultdict(lambda:defaultdict(dict))
    go={}
    with (bind/"bind_sinks.json").open("rb") as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as data:
        for match in SINK.finditer(data):
            inst,port,k,raw=match.groups()
            inst,port,k=inst.decode(),port.decode(),int(k)
            if inst.endswith("_j") and port!="join_go" or port=="ck":
                continue
            v=json.loads(raw)
            assert v[0]=="pin", (inst,port,v)
            _,source,depth,invert=v
            assert not invert
            source,sport,sbit=PORT.fullmatch(source).groups()
            a,z=depths.get((inst,port,k),(depth,depth))
            assert z==depth
            key=inst+"."+port
            z+=pipes.get(f"{key}[{k}]",pipes.get(key,0))
            if inst.endswith("_j"):
                assert sport=="cmd" and int(sbit)==31
                go[inst]=(a,z,z-depth)
            else:
                inputs[inst][port][k]=(source,sport,int(sbit),a,z)
    assert len(go)==64 and len(inputs)==130,(len(go),len(inputs))
    return inputs,go


def make_top(inputs,go,pair,mode,output,bank_extra=0):
    prefix=f"pvw_{pair}__u_"
    nodes={n:v for n,v in inputs.items() if n.startswith(prefix)}
    shift={prefix+"ctl":0}
    lines=["`timescale 1ps/1fs","module tb; reg clk=0; always #416.5 clk=~clk;",
           "integer c,j,k; reg [511:0] by[0:31]; reg [31:0] start;",
           "wire [511:0] data;wire valid;wire [4:0] beat;wire [15:0] epoch;",
           f"reg [15:0] {prefix}ctl_out_epoch=0;" ]
    lat={}
    for j in range(32):
        n=prefix+f"s{j}_j"
        a,z,local_go_pipe=go[n]
        if mode=="balanced_join_repaired":
            z+=bank_extra-local_go_pipe
        # Generator rs_timing requires head columns 0 and 8 to have equal
        # valid age. Restore this invariant only on the generator reference.
        # The asbuilt case retains the actual command-strip repeater schedule.
        ideal = go[prefix+"s0_j"][0] if j==8 else a
        shift[n]=z-ideal
        lat[j]=ideal if mode=="gold" else a if mode=="asbuilt" else z
        lines+= [f"wire [511:0] {n}_y=by[{j}];wire [0:0] {n}_y_valid=start[{j}];"]
    lines.append("initial begin start=0; for(j=0;j<32;j=j+1) by[j]=0; for(c=0;c<800;c=c+1) begin @(negedge clk);")
    lines.append('if(valid) $display("Y %0d %h %h %h",c,beat,epoch,data);start=0;')
    lines.append(f"if(c==60) {prefix}ctl_out_epoch=16'h61ed; if(c==260) {prefix}ctl_out_epoch=16'h5f02;")
    for j in range(32):
        # +27 sampled in tb_join; offset 60 permits all unreset pipelines to flush.
        lines.append(f"if(c=={87+lat[j]} || c=={287+lat[j]}) begin start[{j}]=1;"
                     f"for(k=0;k<16;k=k+1) by[{j}][32*k+:32]=32'hc0de0000+{j}*32+k+(c=={287+lat[j]}?32'h10000:0);end"
                     + (f" else if(c=={88+lat[j]} || c=={288+lat[j]}) by[{j}]=0;" if mode.endswith("_nc_nohold") else ""))
    lines.append("end $finish; end")
    pending=set(nodes)
    slack={}
    count=0
    extra=[]
    # A single wire transports each consecutive range with identical depth.
    for n in nodes:
        if "_T" in n:
            lines.append(f"wire [257:0] {n}_b;")
    while pending:
        before=len(pending)
        for n in sorted(pending.copy()):
            specs=nodes[n]
            edges=[r for bits in specs.values() for r in bits.values()]
            if any(r[0] not in shift for r in edges):
                continue
            pending.remove(n)
            shift[n]=max(shift[src]+z-a for src,_,_,a,z in edges)
            wires=[]
            for port,bits in specs.items():
                indices=sorted(bits)
                assert indices==list(range(len(bits)))
                wire=f"{n}_i_{port}"
                lines.append(f"wire [{len(bits)-1}:0] {wire};")
                wires.append(f".{port}({wire})")
                def edge(k):
                    src,sp,bit,a,z=bits[k]
                    d=a if mode in ("gold","asbuilt") else a+shift[n]-shift[src] if mode.startswith("balanced") else z
                    assert not mode.startswith("balanced") or d>=z
                    if mode.startswith("balanced_ctl"):
                        if port=="y" and k<=255 and not n.endswith("RH_r0"):
                            assert src.endswith("_j") and sp=="y"
                            slack[n,k]=d-z
                            d=z                     # held join data: bound depth, no pad
                        if mode.endswith("_nc_s") and n.endswith(NC_S) and port=="s":
                            assert d>z; d-=1
                        if mode.endswith("_nc_a") and n.endswith(NC_A) and port=="a":
                            assert d>z; d-=1
                    return src,sp,bit,d
                lo=0
                while lo<len(bits):
                    src,sp,bit,d=edge(lo)
                    hi=lo
                    while hi+1<len(bits) and edge(hi+1)==(src,sp,bit+hi+1-lo,d):
                        hi+=1
                    a=f"{src}_{sp}[{bit+hi-lo}:{bit}]"
                    q=f"{wire}[{hi}:{lo}]"
                    if mode.startswith("balanced"):
                        for bit_index in range(lo,hi+1):
                            added=d-bits[bit_index][-1]
                            assert added>=0 or "_nc_" in mode
                            if added==0:
                                continue
                            if extra and extra[-1][:2]==[n,port] and extra[-1][3]==bit_index-1 and extra[-1][4]==added:
                                extra[-1][3]=bit_index
                            else:
                                extra.append([n,port,bit_index,bit_index,added])
                    if d:
                        lines.append(f"ot_dp_dly #(.W({hi-lo+1}),.D({d})) d{count}(.clk(clk),.d({a}),.q({q}));")
                        count+=1
                    else:
                        lines.append(f"assign {q}={a};")
                    lo=hi+1
            hdr=n.endswith("RH_r0")
            if hdr:
                wires.extend([".o_beat(beat)",".o_valid(valid)",".o_data(data)",".o_epoch(epoch)"])
            else:
                wires.append(f".b({n}_b)")
            wires.append(".ck(clk)")
            module="qkd_pv_rs_hd_f" if hdr else "qkd_rlyi_258s"
            lines.append(module+" "+n+"("+",".join(wires)+");")
        assert len(pending)<before,pending
    lines.append("endmodule")
    output.write_text("\n".join(lines))
    if slack:
        v=list(slack.values())
        output.with_suffix(".slack.json").write_text(json.dumps(dict(held_y_bits=len(v),min_early=min(v),max_early=max(v),
            pad_bits_avoided=sum(v)))+"\n")
    if mode.startswith("balanced"):
        # Private row proposal: exact positive input-pad intervals. Source
        # paths, stage counts and signed receiver timing stay separately auditable.
        output.with_suffix(".pads.json").write_text(json.dumps({
            "fields":["instance","port","lo","hi","additional_cycles"],
            "intervals":extra,"header_additional_cycles":shift[prefix+"RH_r0"]
        },indent=1)+"\n")
    return shift[prefix+"RH_r0"]


def main():
    p=argparse.ArgumentParser();p.add_argument("bind",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--trunk-rtl",type=Path,required=True)
    p.add_argument("--bank-extra",type=int,default=0,help="uniform added bank command/data latency; replay canonical and integrated corrected trunk only")
    args=p.parse_args()
    out=args.out;out.mkdir(exist_ok=True,parents=True)
    inputs,go=load_graph(args.bind)
    trunk="rtl/qwen_sys/split_20261014/qkd_pv_rtrunk.sv"
    src=args.trunk_rtl.read_bytes()
    md=json.loads((args.bind/"bind_sources.json").read_text())
    assert {v for k,v in md["sha256"].items() if k.endswith("/"+trunk)}=={hashlib.sha256(src).hexdigest()}
    lib=out/"rtrunk.sv";lib.write_bytes(src)
    summary={}
    for pair in range(2):
        expected=None
        modes=("gold","bound","balanced","balanced_ctl","balanced_ctl_nc_s","balanced_ctl_nc_a","balanced_ctl_nc_nohold")
        for mode in modes:
            stem=f"p{pair}-{mode}"
            top=out/(stem+".sv");image=out/(stem+".vvp")
            shift=make_top(inputs,go,pair,mode,top,args.bank_extra)
            subprocess.run(["iverilog","-g2012","-s","tb","-o",image,top,lib,args.bind/"rtl/bind_cells.sv"],check=True)
            raw=subprocess.check_output(["vvp",image],text=True);(out/(stem+".log")).write_text(raw)
            ys=[line.split() for line in raw.splitlines() if line.startswith("Y ")]
            seq={int(r[1]):tuple(r[2:]) for r in ys}
            if mode=="gold":
                expected=seq
                assert len(expected)==64, (pair,len(expected))
                for idx,(beat,epoch,data) in enumerate(expected.values()):
                    assert int(beat,16)==idx%32 and int(epoch,16)==(0x61ed if idx<32 else 0x5f02)
                    want=sum((0xc0de0000+(idx//32)*0x10000+(idx%32)*32+k)<<(32*k) for k in range(16))
                    assert int(data,16)==want,(pair,idx,data,hex(want))
            offset=(0 if mode=="gold" else min(seq)-min(expected)) if seq else 0
            aligned={k-offset:v for k,v in seq.items()}
            summary[stem]=dict(count=len(seq),shift=offset,computed_fix_shift=shift,
                               wrong_edges=len(set(expected)^set(aligned)),
                               wrong_values=sum(expected[k]!=aligned[k] for k in expected.keys()&aligned.keys()))
            print(stem,summary[stem],flush=True)
            ok=shift==offset and expected==aligned
            summary[stem]["pass"]=ok
            if mode in ("balanced","balanced_ctl"):
                assert ok
                iv=json.loads((out/(stem+".pads.json")).read_text())["intervals"]
                summary[stem]["pad_bits"]=sum((h-l+1)*c for _,_,l,h,c in iv)
                summary[stem]["max_pad"]=max(c for *_,c in iv)
                if (out/(stem+".slack.json")).exists():
                    summary[stem]["held_y"]=json.loads((out/(stem+".slack.json")).read_text())
            elif mode.startswith("balanced_ctl_nc"):
                assert not ok,(stem,"negative control passed")
        (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")


if __name__=="__main__":
    main()
