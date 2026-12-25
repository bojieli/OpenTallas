import re,sys,pickle,os
V=sys.argv[1]
P=V+".pkl"
if os.path.exists(P): inst,drv=pickle.load(open(P,"rb"))
else:
    inst={};drv={}
    t=open(V).read()
    for m in re.finditer(r"^ (\w+_ASAP7_75t_\w+|ot_sram\w+) (\\\S+ |\w+)\s*\((.*?)\);",t,re.S|re.M):
        c,n,b=m.groups();n=n.strip()
        if c.startswith(("FILL","DECAP","TAPCELL")): continue
        pins={p:x.strip() for p,x in re.findall(r"\.(\w+)\s*\(\s*((?:\\\S+ (?:\[\d+\])?|[^()\\]*?))\s*\)",b)}
        inst[n]=(c,pins)
        for p in ("Y","Q","QN","H","L","CON","SN","GCLK"):
            if p in pins: drv[pins[p]]=(n,p)
    # assigns
    for a,b in re.findall(r"^ assign (\S+(?: \[\d+\])?)\s*=\s*(\S+(?: \[\d+\])?)\s*;",t,re.M): drv.setdefault(a,("assign",b))
    pickle.dump((inst,drv),open(P,"wb"))
if __name__=="__main__":
    pat=re.compile(sys.argv[2]);depth=int(sys.argv[3]) if len(sys.argv)>3 else 3
    def show(net,d,ind):
        n=drv.get(net)
        if not n: print(ind+net+" <- PORT/undriven");return
        if n[0]=="assign": print(ind+net+" = "+n[1]);return show(n[1],d,ind+" ")
        c,p=inst[n[0]]
        print(ind+c.split("_")[0]+" "+n[0][-90:]+" ->"+net[-60:])
        if d>0 and not c.startswith(("DFF","TIE","ot_")):
            for k,x in p.items():
                if k not in("Y","CON","SN"): show(x,d-1,ind+"  "+k+":")
    for n,(c,p) in inst.items():
        if pat.search(n):
            print("##",c,n)
            for k,x in p.items():
                if k in("D","ENA"): show(x,depth,"  ")
