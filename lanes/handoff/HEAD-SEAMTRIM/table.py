import json,csv,math
w=json.load(open('walk.json'))
BUF_FF,BUF_TT=16.4,22.0; M=10
RESIGN=set("hd_lep0N hd_host_e hd_tile hd_spn hd_host_w hd_lep0N_w hd_serdes hd_mesh_e".split())
# measured port totals / die-align residual (ports2.py)
die={"hd_ctl_n w3d_o":76.1,"hd_host_e coll_o1":61.3,"hd_host_n ad_o":16.5,"hd_host_n bd_o":18.3,"hd_host_n bu_o":8.6,"hd_lep0N_w coll_o1":9.0,"hd_lep0N_w coll_o2":21.8,"hd_mesh coll_oa":70.0,"hd_mesh coll_ob":53.5,"hd_serdes coll_o0":127.2,"hd_spn_end hd_o":23.6,"hd_st_n3_transit d2_o":1.6,"hd_st_n3_transit u2_o":93.2,"hd_st_n3_turn d1_o":56.5,"hd_st_n3_turn u1_o":79.1,"hd_st_n4 u1_o":10.5,"hd_st_n4 u2_o":37.5,"hd_st_str d_o":94.9,"hd_st_str u_o":143.4,"hd_tile o":37.2}
plain={("hd_ctl","n_tx_o"):(0.0,590.2),("hd_ctl","unit_o0"):(0.0,586.6),("hd_mesh","m_rx_o"):(-20.0,644.6),("hd_mesh_e","m_tx_ft_o"):(0.0,582.3),("hd_spn_wshim_rx","link_o"):(0.0,449.6),("hd_spn_end","xe_o"):(0.0,611.3),("hd_spn_end","xw_o"):(0.0,467.7)}
R=list(csv.DictReader(open('seam-census.tsv'),delimiter='\t'))
F=[x for x in R if x['kind'] in('forwarded','plain') and x['FF_hold_neg_bits'] not in('0','-','')]
need={}
for x in F:
    if x['kind']=='forwarded':
        k=(x['typeA'],x['portA']); need[k]=max(need.get(k,0),-float(x['worst_FF_hold_ps']))
out=["launcher\tport\treceiver\trport\tkind\tbits\tneg_bits\tFFhold_before\tTTsetup_before\ttrim_bufs\tFFhold_after_est\tTTsetup_after_est\tform\tlauncher_class\tdie_tap_only_FFhold"]
for x in sorted(F,key=lambda x:float(x['worst_FF_hold_ps'])):
    a,pa,b,pb,kind=[x[k] for k in('typeA','portA','typeB','portB','kind')]
    h,s=float(x['worst_FF_hold_ps']),float(x['worst_TT_setup_ps'])
    cl="resign" if a in RESIGN else "signed/other"
    if kind=='forwarded':
        n=need[a,pa]; k=math.ceil((n+M)/BUF_FF)
        c=w[a]["fclk_out_"+pa]["chain"]; br=[i for i,e in enumerate(c) if e['fanout']>1]; fwb=sum('fwb' in e['inst'] for e in c[max(br,default=-1)+1:])
        form=f"delete {k} of {fwb} private ot_fwb" if k<=fwb else f"delete {fwb} private ot_fwb + re-fork {k-fwb} stages earlier"
        out.append("\t".join(map(str,[a,pa,b,pb,kind,x['bits'],x['FF_hold_neg_bits'],h,s,k,round(h+k*BUF_FF,1),round(s-k*BUF_TT,1),form,cl,-die[a+" "+pa]])))
    else:
        ah,as_=plain[a,pa]
        out.append("\t".join(map(str,[a,pa,b,pb,kind,x['bits'],x['FF_hold_neg_bits'],h,s,0,ah,as_,"die instance tap shift" if ah>=0 else "NOT die-fixable: receiver pad mesh_e",cl,ah])))
open('seam-trim.tsv','w').write("\n".join(out)+"\n")
print("\n".join(out))
