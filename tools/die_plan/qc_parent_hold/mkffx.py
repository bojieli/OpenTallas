import re,statistics
B="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/"
ff={}
for l in open("/tmp/ffoff.txt"):
    m=re.match(r"SUFF (\S+) c0 FF (\S+) .*?c1 FF (\S+) .*?c2 FF (\S+) .*?c3 FF (\S+)",l)
    if m: ff[m.group(1)]=[float(m.group(i)) for i in (2,3,4,5)]
P={"slw_su_l0__cl76fb247e__ax_c2521d89e6":("slw_su_l0__cl76fb247e","0,1,2,3",["sl_W5_su_l0","sl_W3_su_l0","sl_W1_su_l0"]),
"sle_su_l0__cl7a55c676__ax_5e4d3826ac":("sle_su_l0__cl7a55c676","0,1,2,3",["sl_E0_su_l0","sl_E1_su_l0","sl_E2_su_l0","sl_E3_su_l0","sl_E4_su_l0"]),
"sle_su_l0__cl086d85ba__ax_be220b0aff":("sle_su_l0__cl086d85ba","0,1,2,3",["sl_E5_su_l0"]),
"slw_su_l0__cl1a1c1f8f__ax_18f47304c3":("slw_su_l0__cl1a1c1f8f","0,1,2,3",["sl_W0_su_l0"]),
"slw_su_l0__cl1e5219ea__ax_5e65039630":("slw_su_l0__cl1e5219ea","0,1,2,3",["sl_W4_su_l0","sl_W2_su_l0"]),
"sle_su_l1__clc6d66f5b__ax_99885276b8":("sle_su_l1__clc6d66f5b","4,5,6,7",["sl_E1_su_l1","sl_E2_su_l1","sl_E3_su_l1","sl_E4_su_l1","sl_E5_su_l1"])}
for u,(mod,lanes,insts) in P.items():
    t=open(f"{B}qcviews/{u}/6_final.sdc").read(); d={}
    for m in re.finditer(r"set_clock_latency -source (?:-(early|late) )?(-?[\d.]+)\s+-clock \[get_clocks \{clk\}\] \[get_ports \{(clk[_a-z0-9]*)\}\]",t):
        d.setdefault(m.group(3),{})[m.group(1) or "late"]=float(m.group(2))
    sm=statistics.median([v["late"] for k,v in d.items() if k.startswith("clk_t")])
    srel=[d[f"clk_c{n}"]["late"]-sm for n in range(4)]
    combos=[]
    for i in insts:
        combos.append("/".join(str(round(ff[i][n]-srel[n],1)) for n in range(4)))
    print(u,mod,lanes,",".join(combos))
