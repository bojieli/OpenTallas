import csv,math,collections
old={(r['launcher'],r['port'],r['receiver'],r['rport']):r for r in csv.DictReader(open('seam-trim.tsv'),delimiter='\t')}
R=list(csv.DictReader(open('v2/seam-census.tsv'),delimiter='\t'))
F=[x for x in R if x['kind'] in('forwarded','plain') and x['FF_hold_neg_bits'] not in('0','-','')]
TRIM={"hd_serdes","hd_tile","hd_lep0N_w","hd_host_e","hd_st_str","hd_host_n"}
PADRX={"hd_serdes","hd_st_n4","hd_st_str","hd_host_n","hd_lep0N_w","hd_spn","hd_lep0N","hd_host_w","hd_mesh_e"}
NEWRX={"hd_spn","hd_lep0N","hd_host_w"}
SIGNED_TOUCH=set()
SIGNED=set("hd_ctl hd_mesh hd_ctl_e hd_ctl_n hd_host_n hd_spn_end hd_spn_eshim_rx hd_spn_eshim_tx hd_spn_wshim_rx hd_spn_wshim_tx hd_st_k5 hd_st_m hd_st_turn hd_st_n3_transit hd_st_n3_turn hd_st_n4 hd_st_str hd_turn_a hd_turn_b".split())
out=["launcher\tport\treceiver\trport\tkind\tbits\tneg_bits\tFFhold\tTTsetup\tnew_class\tmix_action\tedited_type\tpad_need_ps\tHB4\tTTsetup_after_est\tFFhold_after_est\tprovisional"]
for x in sorted(F,key=lambda x:float(x['worst_FF_hold_ps'])):
    a,pa,b,pb,kind=[x[k] for k in('typeA','portA','typeB','portB','kind')]
    h,s=float(x['worst_FF_hold_ps']),float(x['worst_TT_setup_ps']); new=(a,pa,b,pb) not in old
    need=n=sa=ha='-'
    if kind=='plain' and b not in NEWRX:
        o=old[a,pa,b,pb]
        if a=="hd_mesh" and b=="hd_mesh_e": act,t,need="receiver pad","hd_mesh_e",-h
        else: act,t,sa,ha="die instance tap shift","-",o['TTsetup_after_est'],o['FFhold_after_est']
    elif new: act,t,need="receiver pad",b,-h
    elif a in TRIM: act,t,sa,ha="launcher fclk trim",a,old[a,pa,b,pb]['TTsetup_after_est'],old[a,pa,b,pb]['FFhold_after_est']
    else:
        assert b in PADRX,(a,b); act,t,need="receiver pad",b,-h
    if need!='-':
        n=math.ceil((need+10)/33.6); sa=round(s-n*62.0,1); ha=round(h+n*33.6,1)
    if t in SIGNED: SIGNED_TOUCH.add(t)
    out.append("\t".join(map(str,[a,pa,b,pb,kind,x['bits'],x['FF_hold_neg_bits'],h,s,int(new),act,t,need,n,sa,ha,int(bool({a,b}&NEWRX))])))
open('seam-trim-v2.tsv','w').write("\n".join(out)+"\n")
rows=[l.split("\t") for l in out[1:]]
print(len(rows),sum(int(r[9]) for r in rows),"signed edited",sorted(SIGNED_TOUCH))
print("min TT after",min(float(r[14]) for r in rows),"min FF after",min(float(r[15]) for r in rows),collections.Counter(r[10] for r in rows))
for r in rows:
    if r[9]=="1": print(" ".join(r[:4]),r[7],r[8],r[11],r[13],r[14],r[15])
