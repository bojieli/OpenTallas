import re,statistics,collections
B="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/"
arr=collections.defaultdict(dict)
for l in open(B+"headdie/arr_TT.txt"):
    if not l.startswith("T "): continue
    f=l.split(); m=re.match(r"t_(sl_[WE]\d_su_l0)__(clk\w*)",f[1])
    if m: arr[m.group(1)][m.group(2)]=float(f[2])
P={"slw_su_l0__cl76fb247e__ax_c2521d89e6":["sl_W5_su_l0","sl_W3_su_l0","sl_W1_su_l0"],"sle_su_l0__cl7a55c676__ax_5e4d3826ac":["sl_E0_su_l0","sl_E1_su_l0","sl_E2_su_l0","sl_E3_su_l0","sl_E4_su_l0"],"sle_su_l0__cl086d85ba__ax_be220b0aff":["sl_E5_su_l0"]}
for u,insts in P.items():
    t=open(f"{B}qcviews/{u}/6_final.sdc").read(); d={}
    for m in re.finditer(r"set_clock_latency -source (?:-(early|late) )?(-?[\d.]+)\s+-clock \[get_clocks \{clk\}\] \[get_ports \{(clk[_a-z0-9]*)\}\]",t):
        d.setdefault(m.group(3),{})[m.group(1) or "late"]=float(m.group(2))
    sm=statistics.median([v["late"] for k,v in d.items() if k.startswith("clk_t")])
    srel=[d[f"clk_c{n}"]["late"]-sm for n in range(4)]
    print(u.split("__ax")[0],"SDC rel late (c0..c3 vs clk_t median):",[round(x,1) for x in srel])
    for i in insts:
        a=arr[i]; tm=statistics.median([v for k,v in a.items() if k.startswith("clk_t")])
        trel=[a[f"clk_c{n}"]-tm for n in range(4)]
        X=[round(trel[n]-srel[n],1) for n in range(4)]
        print(" ",i,"tree rel",[round(x,1) for x in trel],"X(tree-SDC)",X,"COMBO","/".join(str(x) for x in X))
