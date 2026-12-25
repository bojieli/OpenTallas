import re,sys,collections
f=sys.argv[1];s2=open("/dev/shm/ca2/back.py").read()
_a=s2.split("tgt=[n for")[0];_b=s2[s2.index("SEQ=re.compile"):s2.index("def back(net)")]
exec(_a);tgt=[];exec(_b)
pin={}
for n,(ma,P) in inst.items():
    if hard(ma):
        for p,v in P:
            es=[e.strip().replace(" ","") for e in v[1:-1].split(",")] if v.startswith("{") else [v.replace(" ","")]
            for i,e in enumerate(es): pin[n,p,len(es)-1-i]=e
PASS={"xa":"xai","xb":"xbi","o":"i"}
def back(net):
    d=0;ch=[];mac=[]
    for _ in range(3000):
        n=drv.get(net)
        if n is None:
            o=[x for x in macout.get(net,[]) if x[2] in PASS and "sstn" in x[1]]
            if o:
                x=o[0];mac.append(re.sub(r"^.*u_u_","",x[0]));net=pin.get((x[0],PASS[x[2]],x[3]),"?");continue
            o=[x for x in macout.get(net,[])]
            return d,("PORT "+re.sub(r"\[\d+\]","",net)) if re.match(r"frame_int",net) or not o else "MACRO "+"/".join(sorted({x[1]+"."+x[2] for x in o}))[:120],tuple(mac),tuple(ch),net
        if n[0]=="=": net=n[1:];continue
        ma,P=inst[n]
        if SEQ.match(ma):
            d+=1;ch.append(re.sub(r"\$_.*","",n));net=[v for p,v in P if p=="D"][0].replace(" ","")
        elif re.match(r"(BUF|HB|INV|CKINV)",ma): net=[v for p,v in P if p=="A"][0].replace(" ","")
        else: return d,"LOGIC "+re.sub(r"_ASAP.*","",ma),tuple(mac),tuple(ch),net
    return d,"LOOP",tuple(mac),tuple(ch),net
print("#####",f.split("/")[-1],"insts",len(inst))
for n,(ma,P) in sorted(inst.items()):
    if not re.search(r"qbank|front_roots",ma): continue
    for p in ("x0","x1","d_r0","d_r1","d_st","e_r0","e_r1","e_st"):
        k=[i for (m,q,i) in pin if m==n and q==p]
        if not k: continue
        c=collections.Counter()
        for i in k:
            d,src,mac,ch,net=back(pin[n,p,i]);w=re.search(r"\[(\d+)\]$",net);c[d,src,mac,(int(w[1])-i) if w and src.startswith("PORT") else None]+=1
        for (d,src,mac,off),v in c.most_common(4): print(n[-14:],ma,p,"bits",v,"/",len(k),"regs",d,"macros",len(mac),">".join(mac),"from",src,"offset",off)
    if n==sorted(m for m in inst if re.search("qbank",inst[m][0]))[0]: print("   pins",sorted({q for (m,q,i) in pin if m==n}))
