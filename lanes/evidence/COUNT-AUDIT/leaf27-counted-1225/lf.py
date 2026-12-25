import re,sys,collections
f=sys.argv[1];s=open("/dev/shm/ca2/bk8.py").read().split('print("#####"')[0];exec(s)
f=sys.argv[1]
W={"u_vq":["u","u_v","u_i","y","y_v","y_i"],"u_vsw":["i_w","i_lim","i_v","i_d"],"u_rxsf":["i_x","i_v"],"u_vn_u_b":["c_v","c_s"]}
print("#####",f.split("/")[-1],"insts",len(inst),"macros",len({n for n,p,i in pin}))
H=sorted({n for n,p,i in pin})
if len(sys.argv)>2: print([(n,inst[n][0]) for n in H if "sram" not in inst[n][0]][:80])
for r,P in W.items():
    for n in [n for n in H if re.search(r"(^|[._/\\])%s\s*$"%r,n.strip())]:
        R={}
        for p in P+(sorted({q for m,q,i in pin if m==n and q not in P and re.match(r"c_|c$|a|b|x",q)})[:12] if r=="u_vn_u_b" else []):
            k=[i for m,q,i in pin if m==n and q==p];c=collections.Counter()
            for i in k:
                d,src,mac,ch,net=back(pin[n,p,i]);rel=sum(1 for x in ch if re.search(r"_xd_|u_xr|u_rl|rrl|relay",x))
                m=re.match(r"MACRO (\S+?)\.",src);c[d,rel,re.sub(r"\[?\d+\]?$","",src)[:46]]+=1
            print(r,n[-26:],inst[n][0],p,"bits",len(k),"; ".join("%dx regs %d (relay %d) from %s"%(v,d,q,x) for (d,q,x),v in c.most_common(5)))
