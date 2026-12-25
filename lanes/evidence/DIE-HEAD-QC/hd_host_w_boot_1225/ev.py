import re,sys,pickle,glob,gzip,random
sys.setrecursionlimit(20000)
inst,drv=pickle.load(open(sys.argv[1]+".pkl","rb"))
fn={}
for f in glob.glob("/home/ubuntu/.local/opentallas-pdk-asap7/lib/NLDM/*RVT_TT*")+glob.glob("/home/ubuntu/.cache/opentallas/asap7_nldm/*RVT_TT*"):
    t=(gzip.open(f,"rt") if f.endswith("gz") else open(f)).read()
    for c in re.split(r"\n\s*cell \(",t)[1:]:
        n=c.split(")")[0].strip().strip('"').rsplit("_",1)[0]
        for p in re.split(r"\n\s*pin \(",c)[1:]:
            q=re.search(r'\n\s*function : "([^"]*)"',p)
            if q: fn.setdefault(n,{})[p.split(")")[0].strip().strip('"')]=q.group(1)
def ev(net,env,memo):
    if net in memo: return memo[net]
    if net in env: memo[net]=env[net];return env[net]
    d=drv.get(net)
    if d is None: raise Exception("undriven "+net)
    if d[0]=="assign": r=ev(d[1],env,memo)
    else:
        c,p=inst[d[0]]
        if c.startswith("TIEHI"): r=1
        elif c.startswith("TIELO"): r=0
        elif c.startswith("DFF"): env.setdefault("?",set()).add(net); r=env.get("_def",0)
        else:
            e=fn[c.rsplit("_",1)[0]][d[1]].replace("!","~").replace("*","&").replace("+","|")
            e=re.sub(r"\s+"," ",e); v={k:ev(x,env,memo) for k,x in p.items() if re.search(r"\b"+k+r"\b",e)}
            r=eval(re.sub(r"[A-Za-z]\w*",lambda m:"(%d)"%v[m.group(0)],e))&1
    memo[net]=r;return r
B="\\u_core.boot_edge[%d]";L="\\u_core.u_hbc.g_hbc.u_loader/"
def be(x): return {B%i:x>>i&1 for i in range(48)}
F=2**48-1
if __name__=="__main__":
    tests=[0,2,3,4,2501,2505,2511,F,F-1,F-4,F>>1]+[F^(1<<i) for i in range(48)]+[random.getrandbits(48) for _ in range(300)]
    print("load_slot=1 at boot edges:",[hex(x) for x in tests if ev(L+"g_hbc.load_slot",be(x),{})])
    for k in range(4):
        P=L+"g_hbc.g_clock[%d].u_owner/"%k
        for s in("pending","ready"):
            n=[q for q in inst if q.startswith(P+s+"$") and inst[q][0].startswith("DFF")][0]
            # flop is DFFASRHQN: QN = ~D ; find D for state held 1 vs edge
            out={}
            for x in(0,1,2,3,4,100,F-1,F):
                row=[]
                for st in(0,1):
                    e=be(x);e["_def"]=st
                    row.append(ev(inst[n][1]["D"],e,{}))
                out[hex(x)]=row
            print(k,s,"D(edge) for flop outputs 0/1:",out)
    n=[q for q in inst if q.startswith(L+"g_hbc.u_ctx_a/q$") and inst[q][0].startswith("DFF")][0]
    print("context_valid flop",inst[n])
