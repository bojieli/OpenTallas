import re,sys,collections
f=sys.argv[1];s=open("/dev/shm/ca2/bk8.py").read().split('print("#####"')[0];exec(s);f=sys.argv[1]
print("#####",f.split("/")[-1],"insts",len(inst))
H=collections.defaultdict(lambda:collections.defaultdict(list))
for n,p,i in pin: H[n][p].append(i)
OUT=set()
for n in sorted(H):
    ma=inst[n][0]
    if not re.search(r"qbank_S|front_roots|cfg7_seq",ma): continue
    print("==",n,ma,"inputs",sorted((p,len(v)) for p,v in H[n].items() if (n,p) not in OUT))
    for p in sorted(H[n]):
        if (n,p) in OUT or re.match(r"(i_|o_)?x\d?$|o_|c\d$|io_|qy|x[ab]|xb_data|ck|clk|VDD|VSS|[de]_r\d",p): continue
        c=collections.Counter()
        for i in H[n][p]:
            d,src,mac,ch,net=back(pin[n,p,i]);c[d,re.sub(r"\[\d+\]","",src),mac,re.sub(r"\[\d+\]","",net)[-60:]]+=1
        for (d,src,mac,e),v in c.most_common(3): print("  ",p,"bits",v,"/",len(H[n][p]),"regs",d,"macros",">".join(mac),"from",src,"at",e)
