import re,sys,collections
f=sys.argv[1];s=open("/dev/shm/ca2/bk8.py").read().split('print("#####"')[0];exec(s)
f=sys.argv[1] if len(sys.argv)>1 else f
G=collections.defaultdict(collections.Counter)
for (n,p,i),net in pin.items():
    ma=inst[n][0]
    if "sstn" in ma or p in("ck","rs"): continue
    d,src,mac,ch,e=back(net)
    if not src.startswith("PORT frame_int"): continue
    w=re.search(r"\[(\d+)\]$",e)
    if not w: continue
    w=int(w[1]);g="x0" if 66<=w<=348 else "x1" if 349<=w<=614 else None
    if g: G[ma,re.sub(r"^.*u_u_","",n)][g,d]+=1
print("#####",f.split("/")[-1])
for (ma,n),c in sorted(G.items()): 
    a={d for g,d in c if g=="x0"};b={d for g,d in c if g=="x1"}
    print(ma,n,"x0",dict((d,v) for (g,d),v in sorted(c.items()) if g=="x0"),"x1",dict((d,v) for (g,d),v in sorted(c.items()) if g=="x1"),"" if not a or not b else "EQUAL" if a==b and len(a)==1 else "DIFFERENT")
