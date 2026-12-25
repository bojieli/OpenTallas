# COUNT 12-25: units that fail in the die as bound although built to their own source; separate from the logic faults (COORD 12-25). Report only, no mark
import os
H=os.path.expanduser("~/coord/lanes/");E=H+"evidence/COUNT-AUDIT/"
T={(t[0],t[1]):t for t in (l.rstrip("\n").split("\t") for l in open(H+"STAGE1-TALLY.tsv")) if len(t)>8 and t[3]=="yes"}
rd=lambda p:[l.rstrip("\n").split("\t") for l in open(p) if not l.startswith("#")][1:]
LF={(r[0],r[1]) for r in rd(E+"LOGIC-FAULTS-1225.tsv")}
R=[]
def add(die,u,sha,g,proof,cure):
    t=T[(die,u)];assert t[8].startswith(sha) and len(sha)>=12,(u,sha,t[8]);R.append((g,die,u,t[8],t[5],proof,cure))
hd=[l.rstrip("\n").split("\t") for l in open(E+"QC-SU-LANE-UNITS-1225.tsv")]
for r in hd:
    u=next((x for x in r if ("QC",x) in T),None);s=next((x for x in r if len(x)==64),None)
    if u: add("QC",u,s or T[("QC",u)][8],"1 lane cores","simulated on source, slice E0 and W0 as bound wrong; cure right in simulation in E0 and W0 (W0: wrom program with the cure still running)","new lane cores with the right read wait (wrom answer one clock more), levelling in the gap blocks of the die; the nine su types by exchange, planned, not proven")
for r in rd(E+"QC-STATION-UNITS-1225.tsv"):
    b=r[3]=="st_b"
    add("QC",r[0],r[1],"2b stations st_b" if b else "2a stations (cores, st_a)","simulated on source with the delays of bind8, tiles as a timing model","on the die, no rebuild: near word +41, S pair +1 (QC-SIGN-A, shown on three counted netlists); r5 to r7 open; 1 of 12 types not yet read" if b else "near word 41 clocks later (24 of 24 right; 40 and 42 fail)")
for u,s in(("qfd_tile_nl_a0c","2fa6fa0a9c21"),("cbx_q10__cl89936551_h","e30c31447553"),("cbx_q10__cl89936551","19bd41672305"),("cbx_q10__cl94a12200_h","b46255cf0c0a")):
    add("QC",u,s,"3 C16","simulated on source, all 48 clusters wrong as built, all 48 right with 4 clocks more (QC-SIGN-B; logs of all 48 to follow)","nl rebuilt with 4 stages more; three parents follow")
add("S81","dsdv_bksel_c","11f32154a370","9 calculated only, not in the sum","calculated: 6 wait stages, T29 row asks for 18 by the source rule","core 18e1374ae095")
for u,s in(("qkd_ectlk_q0","f2a913dd3c9b"),("qkd_ectlk_q1","526342d08f5b"),("qkd_ectlk_q2","fbdad447fa52"),("qkd_ectlk_q3","b298ae9b8e66")):
    add("KV",u,s,"9 calculated only, not in the sum","KV-HG: fixed value below the plan's round trip of 31 clocks"+("; built values of q3 not read by KV-HG" if u.endswith("3") else ""),"rebuild by KV-HG")
def rb(r):
    g,u=r[0],r[2]
    if g[0]=="1": return "yes" if "_su_lane_w_l" in u else "no, exchange with the new cores planned, not proven"
    if g[0:2]=="2a": return "no, cure on the die"
    if g[0:2]=="2b": return "no, cure on the die, as far as simulated"
    if g[0]=="3": return "yes, one core, by insertion" if u=="qfd_tile_nl_a0c" else "no, exchange with the new nl"
    return "yes, core 18e1374ae095 is built" if u=="dsdv_bksel_c" else "yes, KV-HG"
S={}
for r in R: S.setdefault((r[1],r[2]),[]).append(r[0])
dup={k:v for k,v in S.items() if len(v)>1};ov=[k for k in S if k in LF]
o=open(E+"FAILS-AS-BOUND-1225.tsv","w");o.write("# COUNT 12-25 (COORD): counted units that fail in the die as bound, blocks built to their own source. SEPARATE from the logic faults in LOGIC-FAULTS-1225.tsv; no mark, no number change\ngroup\tdie\tunit\tdb_sha256\tsigned\tproof\tcure\talso_in_logic_faults\tblock_itself_has_to_be_rebuilt\n")
for r in sorted(R): o.write("\t".join(r)+"\t"+("yes" if (r[1],r[2]) in LF else "no")+"\t"+rb(r)+"\n")
o.close()
for g in sorted({r[0] for r in R}): print(g,sum(r[0]==g for r in R),"signed",sum(r[0]==g and r[4]=="yes" for r in R))
A=[r for r in R if not r[0].startswith("9")];print("three groups",len({r[2] for r in A}),"signed",sum(r[4]=="yes" for r in A),"in two groups",dup,"also in the logic faults",ov,"logic faults",len(LF))
import collections
print(collections.Counter((r[0],rb(r),r[4]) for r in A))
