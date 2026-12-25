import re,glob,math,collections,json,sys
base="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/"
REC={"sle_su_l1__clc6d66f5b":"0ee7f2c48f3a","slw_su_l0__cl1a1c1f8f":"47f59df87872","slw_su_l0__cl1e5219ea":"6893bd29d5f8",
"sle_su_l0__cl086d85ba":"1f4b558412db","sle_su_l0__cl7a55c676":"0be0e0b34468","slw_su_l0__cl76fb247e":"1dd85185b1bc"}
rows=[];bits=["parent\tlane\tpin\tslack_ps\tstages_needed"]
for d in sorted(glob.glob(base+"*/")):
    u=d.rstrip("/").split("/")[-1]; t=u.split("__ax_")[0]
    L=collections.defaultdict(list)
    for l in open(d+"lane_hold_ends.rpt"):
        m=re.match(r"u_bound\.u_lane(\d)/(c_i\[\d+\]) \(.*?\)\s+(\S+)\s+(\S+)\s+(-?[\d.]+) \((MET|VIOLATED)\)",l)
        if m: L[m.group(1)].append((float(m.group(5)),m.group(2)))
    for k,v in sorted(L.items()):
        w=min(v)[0]; neg=sum(1 for s,_ in v if s<0)
        need=round(max(0.0,-w),2)
        for s,p in sorted(v): bits.append(f"{t}\tl{k}\t{p}\t{s}\t{math.ceil((-s+5)/37.41) if s<0 else 0}")
        note=(f"DIE-PORT-HOLD 12-12 RE-MEASURED FF, original archived 6_final.v/spef + record's own 6_final.sdc + counted lane _ff.lib, propagated clock; "
              f"evidence epyc13 DIE-PORT-HOLD/qcout/{u}/lane_hold_ends.rpt (ends<=100 ps listed: {len(v)}); per-bit table lanes/evidence/DIE-PORT-HOLD/qc_c_i_per_bit.tsv; supersedes the 12-06 ideal-clock row")
        rows.append("\t".join(["QC",t,REC[t],"PAIR: lane-core capture hold (parent station flop -> lane-core c_i), propagated clock",f"u_bound.u_lane{k} (qfd_qc_su_lane_w_l{k}) c_i","parent c_i station flops","1",str(neg),str(w),"","",str(need),"","","UNAFFECTED (count rule: port-start hold is parent job); parent pad applied at die level, never inside the counted db",note]))
open(sys.argv[1],"w").write("\n".join(rows)+"\n"); open(sys.argv[2],"w").write("\n".join(bits)+"\n")
print(len(rows),len(bits)-1)
