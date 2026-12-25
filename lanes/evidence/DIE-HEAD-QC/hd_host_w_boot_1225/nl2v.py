# nl2v.py <6_final.v> <out.v> <map.json>: gate netlist -> flat simulation Verilog.  Every cell becomes its .lib function;
# clock pins are traced back to the die pin (with polarity), so the clock tree has no simulation races.
import re,sys,glob,gzip,json
src,out,mp=sys.argv[1:4]
fn={};ffs={}
for f in sorted(glob.glob("/home/ubuntu/.local/opentallas-pdk-asap7/lib/NLDM/*RVT_TT*")):
    t=(gzip.open(f,"rt") if f.endswith("gz") else open(f)).read()
    for c in re.split(r"\n\s*cell \(",t)[1:]:
        n=c.split(")")[0].strip().strip('"').rsplit("_",1)[0]
        for p in re.split(r"\n\s*pin \(",c)[1:]:
            q=re.search(r'\n\s*function : "([^"]*)"',p)
            if q: fn.setdefault(n,{})[p.split(")")[0].strip().strip('"')]=q.group(1)
T=open(src).read()
tok=r"(?:\\\S+(?: \[\d+\])?|[A-Za-z_]\w*(?:\[\d+\])?|\d+'[bh][0-9a-fA-F]+)"
ids={};ports={}
m=re.search(r"module (\w+) \(",T);top=m.group(1)
for d,r,n in re.findall(r"^ (input|output) (\[\d+:\d+\] )?(\w+);",T,re.M): ports[n]=(d,r or "")
def nid(x):
    x=x.strip()
    if re.match(r"\d+'",x): return x
    b=re.sub(r"\[\d+\]$","",x)
    if x in ports or b in ports: return x
    return ids.setdefault(x,"n%d"%len(ids))
cells=[]
for m in re.finditer(r"^ (\w+) (\\\S+ |\w+)\s*\((\..*?)\);",T,re.S|re.M):
    c,n,b=m.groups()
    if c in("wire","input","output","assign","module"): continue
    pins={}
    for p,x in re.findall(r"\.(\w+)\s*\(((?:\{[^{}]*\})|(?:\\\S+ (?:\[\d+\])?|[^(){}\\])*)\)",b):
        x=x.strip()
        pins[p]=[nid(y) for y in re.findall(tok,x)] if x.startswith("{") else ([nid(x)] if x else [])
    cells.append((c.rsplit("_ASAP7",1)[0]+"_ASAP7_75t" if "_ASAP7" in c else c,n.strip(),pins))
asg=[(nid(a),nid(b)) for a,b in re.findall(r"^ assign ("+tok+r")\s*=\s*("+tok+r")\s*;",T,re.M)]
drv={}
for i,(c,n,p) in enumerate(cells):
    for k in("Y","H","L","Q","QN"):
        for x in p.get(k,[]): drv[x]=i
adrv=dict(asg)
def clkroot(x,pol=0):
    for _ in range(400):
        if x in adrv: x=adrv[x];continue
        if x not in drv: return x,pol
        c,n,p=cells[drv[x]]
        f=fn.get(c,{}).get("Y","")
        g=re.sub(r"[()\s]","",f)
        if g=="A": x=p["A"][0]
        elif g in("!A","A'"): x=p["A"][0];pol^=1
        else: raise SystemExit("clock gate? %s %s %s"%(c,n,f))
o=["`timescale 1ns/1ps","module %s_gl ("%top+", ".join(ports)+");"]
for n,(d,r) in ports.items(): o.append(" %s wire %s%s;"%(d,r,n))
body=[];regs=[];flops={};skipped={};roots={}
for c,n,p in cells:
    if c.startswith(("FILL","DECAP","TAPCELL")) or not p: skipped[c]=skipped.get(c,0)+1;continue
    if c.startswith("TIEHI"): body.append(" assign %s=1'b1;"%p["H"][0])
    elif c.startswith("TIELO"): body.append(" assign %s=1'b0;"%p["L"][0])
    elif c.startswith("DFF"):
        k,pol=clkroot(p["CLK"][0]);neg=c.startswith("DFFL")
        roots[(k,pol,neg)]=roots.get((k,pol,neg),0)+1
        e="negedge" if pol^neg else "posedge"
        q="f%d"%len(regs);regs.append(q);flops[n]=q
        d=p["D"][0]
        if "ASRHQN" in c: body.append(" always @(%s %s or negedge %s or negedge %s) if(!%s)%s<=1'b0;else if(!%s)%s<=1'b1;else %s<=%s;"%(e,k,p["RESETN"][0],p["SETN"][0],p["RESETN"][0],q,p["SETN"][0],q,q,d))
        else: body.append(" always @(%s %s) %s<=%s;"%(e,k,q,d))
        if p.get("QN"): body.append(" assign %s=~%s;"%(p["QN"][0],q))
        if p.get("Q"): body.append(" assign %s=%s;"%(p["Q"][0],q))
    elif c.startswith("ot_"):
        pp=[]
        for k,x in p.items():
            if k in("wclk","rclk"):
                r,pol=clkroot(x[0]);x=[("~" if pol else "")+r]
            pp.append(".%s(%s)"%(k,"{"+",".join(x)+"}" if len(x)>1 else (x[0] if x else "")))
        body.append(" %s u%d(%s);"%(c,len(body),",".join(pp)))
    elif c in fn:
        for y,f in fn[c].items():
            if not p.get(y): continue
            e=re.sub(r"\s+"," ",f.replace("!","~").replace("*","&").replace("+","|"))
            body.append(" assign %s=%s;"%(p[y][0],re.sub(r"[A-Za-z]\w*",lambda m:p[m.group(0)][0],e)))
    else: raise SystemExit("no model "+c)
for a,b in asg: body.append(" assign %s=%s;"%(a,b))
w=sorted(ids.values(),key=lambda s:int(s[1:]))
o+=[" wire %s;"%",".join(w[i:i+40]) for i in range(0,len(w),40)]
o+=[" reg %s /*verilator public_flat_rw*/;"%q for q in regs if False]
o+=[" reg %s;"%",".join(regs[i:i+40]) for i in range(0,len(regs),40)]
open(out,"w").write("\n".join(o+body+["endmodule",""]))
json.dump({"nets":ids,"flops":flops},open(mp,"w"))
print(top,"cells",len(cells),"flops",len(regs),"clock roots",roots,"skipped",skipped,"nets",len(ids))
