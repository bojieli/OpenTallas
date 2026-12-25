import re,sys,collections
f=sys.argv[1];s=open("/dev/shm/ca2/bk8.py").read().split('print("#####"')[0];exec(s);f=sys.argv[1]
H=collections.defaultdict(lambda:collections.defaultdict(int))
for n,p,i in pin: H[n][p]+=1
print("#####",f.split("/")[-1])
if 0:
    for n in sorted(H):
        if re.search("sstn",inst[n][0]): print(n,inst[n][0],sorted((p,v) for p,v in H[n].items() if v<40))
    print(sorted(H["u_bound.u_u_s10"].items()) if "u_bound.u_u_s10" in H else [k for k in H if "s10" in k])
    exit()
for a,b in (("cc","cci"),("e0","ei0")): pass
PASS["cc"]=[p for p in ("cci","ci","cc_i") if any(p in H[n] for n in H if "sstn" in inst[n][0])][0]
for r in ("s10","s11","s12","s13","s14"):
    n=[k for k in H if k.endswith("u_u_"+r)][0]
    for p in ("lc","rst_n","st"):
        c=collections.Counter()
        for i in range(H[n].get(p,0)):
            d,src,mac,ch,net=back(pin[n,p,i]);c[d,re.sub(r"\[\d+\]","",src),mac,re.sub(r"\[\d+\]","",net)[-60:]]+=1
        for (d,src,mac,e),v in c.most_common(3): print(r,inst[n][0],p,"bits",v,"/",H[n][p],"regs",d,"macros",">".join(mac),"from",src,"at",e)
