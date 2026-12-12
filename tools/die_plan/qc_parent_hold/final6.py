import re,glob,math,collections,os
Q="/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/"
ORDER={"slw_su_l0__cl76fb247e__ax_c2521d89e6":["sl_W5_su_l0","sl_W3_su_l0","sl_W1_su_l0"],
"sle_su_l0__cl7a55c676__ax_5e4d3826ac":["sl_E0_su_l0","sl_E1_su_l0","sl_E2_su_l0","sl_E3_su_l0","sl_E4_su_l0"],
"sle_su_l0__cl086d85ba__ax_be220b0aff":["sl_E5_su_l0"],
"slw_su_l0__cl1a1c1f8f__ax_18f47304c3":["sl_W0_su_l0"],
"slw_su_l0__cl1e5219ea__ax_5e65039630":["sl_W4_su_l0","sl_W2_su_l0"],
"sle_su_l1__clc6d66f5b__ax_99885276b8":["sl_E1_su_l1","sl_E2_su_l1","sl_E3_su_l1","sl_E4_su_l1","sl_E5_su_l1"]}
def first(f):
    try: t=open(f).read()
    except Exception: return None
    m=re.findall(r"(-?\d+\.\d+) \((?:MET|VIOLATED)\)",t); return float(m[0]) if m else None
# FF combos in the order launched (ffcombos.txt) -> report file suffix
ff=collections.defaultdict(list)
for l in open("/tmp/ffcombos.txt"):
    u,mod,lanes,combos=l.split()
    for c in combos.split(","): ff[u].append(c.replace("/","_").replace("-","m"))
for u,insts in ORDER.items():
    d7=Q+"sweep7_"+u+"/"; d6=Q+"sweep6_"+u+"/"
    fail=collections.Counter(); need={}; rows=[]
    for k,i in enumerate(insts):
        ends=0
        for l in open(d7+f"neg_to_{i}.rpt"):
            m=re.match(r"(u_bound\.u_lane\d/\S+) \(.*?\)\s+\S+\s+\S+\s+(-?[\d.]+) \(VIOLATED\)",l)
            if m:
                ends+=1; s=-float(m.group(2)); need[m.group(1)]=max(need.get(m.group(1),0),s)
        tt_i=first(d7+f"h_to_{i}.rpt"); tt_o=first(d7+f"h_from_{i}.rpt")
        s=ff[u][k]; ff_i=first(d6+f"h_to_{s}.rpt"); ff_o=first(d6+f"h_from_{s}.rpt")
        rows.append((i,ends,tt_i,tt_o,ff_i,ff_o))
    mix=collections.Counter(math.ceil((v+5)/37.41) for v in need.values())
    cells=sum(k*c for k,c in mix.items())
    print("==",u.split("__ax")[0],"instances",len(insts),"union failing ends",len(need),"stage mix",dict(sorted(mix.items())),"pad cells",cells)
    for i,e,ti,to,fi,fo in rows:
        # tree alternative: delay clk_t legs by D to fix into (needs D = -ff_i + 5); feasible only if D <= out margin ff_o
        D=-fi+5; el=D/14.21; ok="fits" if D<=fo else "NO (exceeds out margin by %.1f)"%(D-fo)
        print(f"  {i}: ends_neg_TTperport {e}; into TTperport {ti} FF {fi}; out TTperport {to} FF {fo}; clk_t delay needed (FF) {D:.0f} ps = {el:.1f} tree elements; vs out margin: {ok}")
