#!/usr/bin/env python3
# start_sn_gate.py: DIE-S81's startgate.py (sha256 550a6e6c93e4) unchanged below; start_sn_emit check --gate runs it on the
# tree read back from the emitted netlist.
"""startgate.py TREE.tsv RINGS.tsv GROUPS.tsv OUT.tsv [--fault NAME] : hard stop for the START tree. TREE.tsv = hybrid8 and later (one line per station and block), RINGS.tsv = ringtab.py, GROUPS.tsv = S81-STREET's table (group, block, rel_start_cycle, start_final). Writes start_range (block, group, cycles, extra registers, min, max, synchronizers) and ends with exit code 1 if anything is wrong:
 1 every block of the groups is reached   2 each group hangs on one entry, no synchronizer and no step without timing behind it   3 hold and setup >= 0 in every corner on every exact step (also between groups)
 4 the start cycles inside a group have the wanted differences   5 last start <= 200, shift <= 150, no group earlier than on T29   6 every ring starts and ends behind the same synchronizer output
 --selftest runs six planted faults, each must turn it red"""
import sys,csv,collections,copy
rd=lambda f:list(csv.DictReader((l for l in open(f) if l[0]!="#"),delimiter="\t")); blk=lambda p:p[2:p.rfind("__clk")]
def run(H,R,G,out=None,quiet=False):
    bad=collections.defaultdict(list); D={}
    for r in H:
        if r["node"] in D: bad["node twice"].append(r["node"])
        D[r["node"]]=r
    want={}; 
    for r in G:
        if r["block"] in want: bad["block in two groups"].append(r["block"])
        want[r["block"]]=(r["group"],int(r["rel_start_cycle"]),int(r["start_final"]))
    B={blk(r["node"]):r for r in H if r["kind"]=="block"}; ent={}; cyc={}; syn={}
    def back(k):
        o=[]
        while k and k!="None":
            o.append(k); k=D[k]["parent"] if k in D else None
            if len(o)>400: return None
        return o
    for b in want:
        if b not in B: bad["block not reached"].append(b); continue
        p=back(B[b]["node"])
        if not p or D[p[-1]]["step"]!="root": bad["no way to the root"].append(b); continue
        e=next((k for k in p if D[k]["kind"]=="entry"),None)
        if not e: bad["no entry"].append(b); continue
        i=p.index(e); ent[b]=e
        if any(D[k]["step"]!="exact" for k in p[:i]): bad["step inside a group without timing"].append(b)
        if D[e]["group"]!=want[b][0]: bad["entry of another group"].append(b)
        # cycles counted again from the steps
        cyc[b]=sum(2 if D[k]["step"]=="SYNC" else 1+int(D[k]["extra_cycles"]) for k in p[:-1] if k!=e or True); syn[b]=sum(D[k]["step"]=="SYNC" for k in p[:-1])
        if cyc[b]!=int(B[b]["cycle_min"]): bad["cycle in the table is not the sum of the steps"].append((b,cyc[b],B[b]["cycle_min"]))
    cc=[c for c in H[0] if c.startswith(("hold_","setup_"))]
    for r in H:
        if r["step"]=="exact":
            v=[r[c] for c in cc]
            if "-" in v or min(map(float,v))<0: bad["hold or setup below 0"].append((r["node"],r["parent"]))
    es=collections.defaultdict(set); [es[want[b][0]].add(e) for b,e in ent.items()]; [bad["group on two entries"].append((g,sorted(s))) for g,s in es.items() if len(s)>1]
    gb=collections.defaultdict(list); [gb[want[b][0]].append(b) for b in cyc]; O=[]
    for g,L in gb.items():
        base={want[b][2]-want[b][1] for b in L}
        if len(base)!=1: bad["T29 starts of a group do not fit its differences"].append(g)
        k29=max(base); K=max([k29]+[cyc[b]-want[b][1] for b in L])
        for b in L:
            x=K+want[b][1]-cyc[b]; r=B[b]; x_=int(r["extra_regs"]) if r.get("extra_regs","-") not in("-",None,"") else x
            if x_!=x or x<0: bad["start difference inside the group"].append((g,b,x_,x))
            s=cyc[b]+x_; O.append((b,g,want[b][1],cyc[b],x_,s,s+syn[b],syn[b],ent[b],want[b][2]))
            if s+syn[b]>200: bad["last start over 200"].append((b,s+syn[b]))
            if s<want[b][2]: bad["earlier than on T29"].append(b)
            if s+syn[b]-want[b][2]>150: bad["shift over 150"].append((b,s+syn[b]-want[b][2]))
    n=0
    for r in R:
        a,b=r["sender_start_from"],r["receiver_start_from"]; n+=1
        if "," in a+b or a not in want or b not in want: bad["ring end without a block"].append(r["ring"]); continue
        if want[a][0]!=want[b][0] or r["verdict"]!="same": bad["ring across two groups"].append(r["ring"]); continue
        if a not in ent or b not in ent: bad["ring without a start"].append(r["ring"])
        elif ent[a]!=ent[b]: bad["ring on two synchronizer outputs"].append(r["ring"])
    if n<900: bad["fewer than 900 rings"].append(n)
    if out: open(out,"w").write("# startgate.py: START range per block. start_min/start_max = cycles after the START root with the smallest and largest number of synchronizer cycles; exact only inside a group. extra_regs = registers S81-STREET adds before the block. Calculated, DO_NOT_COUNT\nblock\tgroup\trel_start_cycle\ttree_cycles\textra_regs\tstart_min\tstart_max\tsynchronizers\tentry\tstart_T29\n"+"".join("\t".join(map(str,o))+"\n" for o in sorted(O,key=lambda o:(int(o[1]),o[0]))))
    if not quiet:
        print("blocks",len(want),"reached",len(B),"groups",len({v[0] for v in want.values()}),"with every block",sum(all(b in cyc for b in want if want[b][0]==g) for g in {v[0] for v in want.values()}),"rings",n,"latest start",max([o[6] for o in O] or [0]),"most synchronizers in a row",max([o[7] for o in O] or [0]),"most extra registers",max([o[4] for o in O] or [0]))
        for k,v in bad.items(): print("  RED",k,len(v),v[:6])
        print("STARTGATE","FAIL" if bad else "PASS")
    return bad
if __name__=="__main__":
    a=[x for x in sys.argv[1:] if x!="--selftest"]; H,R,G=map(rd,a[:3]); bad=run(H,R,G,a[3])
    if "--selftest" in sys.argv:   # each fault must add a kind of red that the clean run does not show in the same number
        base={k:len(v) for k,v in bad.items()}; ok=True; O={r["block"]:r for r in rd(a[3])}
        def t(name,f):
            global ok
            h,r,g=copy.deepcopy(H),copy.deepcopy(R),copy.deepcopy(G); f(h,r,g); z=run(h,r,g,None,True); new={k:len(v) for k,v in z.items() if len(v)>base.get(k,0)}; print("  control",name,"RED "+str(new) if new else "NOT SEEN"); ok&=bool(new)
        def f1(h,r,g):   # one block one cycle late
            for x in h:
                if x["kind"]=="block" and sum(o["group"]==O[blk(x["node"])]["group"] for o in O.values())>1: x["extra_regs"]=str(int(O[blk(x["node"])]["extra_regs"])+1); return
        def f2(h,r,g): next(x for x in h if x["kind"]=="block")["step"]="SYNC"
        def f3(h,r,g): x=next(x for x in h if x["step"]=="exact"); x[[c for c in x if c.startswith("hold_")][0]]="-1.0"
        def f4(h,r,g):   # a ring end moved to a block of another group
            q={x["block"]:x["group"] for x in g}; r[0]["receiver_start_from"]=next(b for b in O if q[b]!=q.get(r[0]["sender_start_from"]))
        def f5(h,r,g): h.remove(next(x for x in h if x["kind"]=="block"))
        def f6(h,r,g):   # a second entry inside a group
            D={x["node"]:x for x in h}; b=next(x for x in h if x["kind"]=="block" and D[x["parent"]]["kind"]=="group" and sum(o["group"]==x["group"] for o in O.values())>1); D[b["parent"]]["kind"]="entry"
        for q in (("block one cycle late",f1),("synchronizer inside a group",f2),("hold -1 ps",f3),("ring across groups",f4),("block missing",f5),("two entries",f6)): t(*q)
        print("SELFTEST","PASS" if ok else "FAIL")
        if not ok: sys.exit(2)
    sys.exit(1 if bad else 0)
