# COUNT 12-25 (COORD): counted units routed against (view) or judged with another version of a core than the counted one. Source: MERGED-DRC rows (column 10 <core>=<view db>:<judged db>) of the counted database, newest naming row per core. REPORT ONLY, no mark
import os,re,collections
L=os.path.expanduser("~/coord/lanes/");X=re.compile(r"^[0-9a-f]{64}$")
T=[r for r in(l.rstrip("\n").split("\t") for l in open(L+"STAGE1-TALLY.tsv")) if len(r)>8 and r[3]=="yes"]
C=collections.defaultdict(set)
for r in T:
    if X.match(r[8]): C[r[1]].add(r[8])
V=collections.defaultdict(dict)
for l in open(L+"MERGED-DRC.tsv"):
    f=l.rstrip("\n").split("\t")
    if l[0]=="#" or len(f)<10: continue
    for q in f[9].split(";"):
        if "=" not in q or ":" not in q: continue
        m,p=q.split("=",1);v,j=(p.split(":")+[""])[:2];v=v if X.match(v) else "";j=j if X.match(j) else ""
        o=V[f[0]].get(m,("","","",""));V[f[0]][m]=(v or o[0],j or o[1],f[7] if (v or j) else o[2],f[5] if (v or j) else o[3])
M={("kv3_hub_C","qkd_kvs_ctl"):("a210638ca761ccdb69a3c45bcf4219a2bba322d875e4e69fc8d5ba468cdb73ad","TOOLFIX helper 12-25: against a210638ca761 0 overlaps and 0 open pins; against the counted core 158 overlaps"),("cbn_q00__cl622f65d2","qfd_tile_nk_a0c"):("","TOOLFIX helper 12-25: one signal short against the counted core f13163598a4b, same kind as kv3_hub_C")}
R=[];st=collections.Counter()
for r in T:
    if r[0] not in("S81","HEAD","QC","KV"): continue
    d=V.get(r[8],{})
    if not d: st["no core named in any row"]+=1
    seen=set()
    for m,(v,j,dt,res) in sorted(d.items()):
        if m in ("exact",): continue
        if m not in C: st["core pair: core not a counted unit"]+=1;continue
        if not v and not j: st["core pair: row names no sha"]+=1;continue
        c=C[m]
        if v and v not in c: cl="A routed against another version"
        elif not v and j not in c: cl="B judged with another version, version routed against not recorded"
        elif v and j and j not in c: cl="C routed against the counted version, judged with another"
        else: st["core pair: counted version" if v else "core pair: judged with the counted version, version routed against not recorded"]+=1;continue
        n=M.get((r[1],m));seen.add(m)
        R.append([cl,r[0],r[1],r[8],r[5],m,v or "-",j or "-",",".join(sorted(c)),dt,res,n[1] if n else ""])
    for (u,m),n in M.items():
        if u==r[1] and m not in seen: R.append(["A routed against another version" if n[0] else "B judged with another version, version routed against not recorded",r[0],u,r[8],r[5],m,n[0] or "-","-",",".join(sorted(C[m])),"2026-12-25","-",n[1]])
R.sort()
o=L+"evidence/COUNT-AUDIT/ROUTED-AGAINST-OTHER-CORE-1225.tsv"
open(o,"w").write("# COUNT 12-25 (COORD): counted units and cores where the core version is known to differ from the counted core. REPORT ONLY, no mark, no number change. Not a proof of a fault: only a comparison of the wiring with the counted core shows that\nclass\tdie\tunit\tdb_sha256\tsigned\tcore\tcore_db_routed_against\tcore_db_judged_in_merged_drc\tcore_db_counted\trow_date\trow_result\tnote\n"+"".join("\t".join(x)+"\n" for x in R))
for k in "ABC":
    q=[x for x in R if x[0][0]==k];u={(x[1],x[2],x[4]) for x in q};print(k,"pairs",len(q),"units",len(u),"signed",sum(z[2]=="yes" for z in u),collections.Counter(z[0] for z in u))
u={(x[1],x[2],x[4]) for x in R};print("units together",len(u),"signed",sum(z[2]=="yes" for z in u));print(collections.Counter(x[5] for x in R).most_common(25));print(dict(st))
print([x for x in R if x[2] in("kv3_hub_C","cbn_q00__cl622f65d2")])
