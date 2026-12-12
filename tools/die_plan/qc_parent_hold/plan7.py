import re,glob,math,collections
d="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/sweep7_sle_su_l0__cl7a55c676__ax_5e4d3826ac/"
need=collections.defaultdict(float); per=collections.defaultdict(dict)
for f in sorted(glob.glob(d+"neg_to_*.rpt")):
    i=f.split("neg_to_")[1][:-4]
    for l in open(f):
        m=re.match(r"(u_bound\.u_lane\d/\S+) \(.*?\)\s+\S+\s+\S+\s+(-?[\d.]+) \(VIOLATED\)",l)
        if m:
            p=m.group(1); s=-float(m.group(2)); per[i][p]=s
            need[p]=max(need[p],s)
st=collections.Counter(); lane=collections.defaultdict(collections.Counter)
rows=["pin\tworst_need_ps_over_5_instances\tstages_hb4"]
for p,s in sorted(need.items()):
    k=math.ceil((s+5)/37.41); st[k]+=1; lane[p.split("/")[0]][k]+=1; rows.append(f"{p}\t{s:.2f}\t{k}")
open("/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/plan_hb4_realtree_7a55c676.tsv","w").write("\n".join(rows)+"\n")
print("ends",len(need),"stages",dict(sorted(st.items())))
for l,c in sorted(lane.items()): print(l,dict(sorted(c.items())))
for i,v in per.items(): print(i,len(v),"worst",round(max(v.values()),2))
sdc=0
