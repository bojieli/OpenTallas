import re,sys,collections
f=sys.argv[1];s=open("/dev/shm/ca2/dep.py").read().split('W=re.search')[0]
sys.argv=[f,f,"x"];exec(s)
s2=open("/dev/shm/ca2/dep.py").read();a=s2.index("sink=collections");b=s2.index("def trace");exec(s2[a:b])
drv={}
for n,(ma,P) in inst.items():
    for p,v in P:
        if p in OUT: drv[v.replace(" ","")]=n
for k,v in asg.items():
    for x in v: drv.setdefault(x,"="+k)
tgt=[n for n,(ma,P) in inst.items() if any(p.startswith("xb_data") for p,_ in P)]
print(f.split("/")[-1],"consumer",[(n,inst[n][0]) for n in tgt])
SEQ=re.compile("DFF|DLL|DHL")
hard=lambda ma:"ASAP7" not in ma
macout={}
for n,(ma,P) in inst.items():
    if hard(ma):
        for p,v in P:
            es=[e.strip().replace(" ","") for e in v[1:-1].split(",")] if v.startswith("{") else [v.replace(" ","")]
            for i,e in enumerate(es): macout.setdefault(e,[]).append((n,ma,p,len(es)-1-i))
def back(net):
    d=0;ch=[]
    for _ in range(400):
        n=drv.get(net)
        if n is None:
            o=[(re.sub(r"\d+","#",x[0]) if 0 else x[0],x[1],x[2]) for x in macout.get(net,[]) if x[0] not in tgt]
            return d,("PORT "+re.sub(r"\[\d+\]","",net) if not o else "MACRO "+o[0][0]+"."+o[0][2]),tuple(ch),net
        if n[0]=="=": net=n[1:];continue
        ma,P=inst[n]
        if SEQ.match(ma):
            d+=1;ch.append(re.sub(r"\[[0-9]+\]","[]",re.sub(r"\$_.*","",n)))
            net=[v for p,v in P if p=="D"][0].replace(" ","")
        elif re.match(r"(BUF|HB|INV|CKINV)",ma): net=[v for p,v in P if p=="A"][0].replace(" ","")
        else: return d,"LOGIC "+re.sub(r"_ASAP.*","",ma),tuple(ch),net
    return d,"LOOP",tuple(ch),net
for n in tgt:
    pins=collections.defaultdict(list)
    for p,v in inst[n][1]:
        es=[e.strip().replace(" ","") for e in v[1:-1].split(",")] if v.startswith("{") else [v.replace(" ","")]
        for i,e in enumerate(es): pins[p].append((len(es)-1-i,e))
    print(n,{p:len(v) for p,v in pins.items()})
    for p in pins:
        if not re.match(r"xb|x0|xai|.*(vld|valid|idx|meta|start|last|_v$)",p): continue
        c=collections.defaultdict(list)
        for i,e in pins[p]:
            d,src,ch,net=back(e);c[d,src.split("[")[0],ch[:9]].append(i)
        for (d,src,ch),v in sorted(c.items(),key=lambda z:-len(z[1]))[:7]: print("  ",p,"bits",len(v),"min",min(v),"max",max(v),"regs",d,"from",src,"| nearest first:",[x[-46:] for x in ch[:7]])
