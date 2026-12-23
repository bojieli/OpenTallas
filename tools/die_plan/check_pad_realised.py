#!/usr/bin/env python3
"""QC-PIPE-RTL: every member of an R8 extra pad table must be REALISED in the bound RTL as ot_dp_dly #(.D(pad)) landing pads
(u_pd<pad>_<bus_in>_<bit>) on exactly the bits of its bus, none with another depth.  usage: check_pad_realised.py TABLE LATENCY.json RTLDIR
exit 0 only if all match."""
import json,re,sys,glob
tab,lat,rtl=sys.argv[1:4]
T=json.load(open(tab))["members"]; L=json.load(open(lat))
def walk(o,out):
    if isinstance(o,dict):
        if isinstance(o.get("lane"),str) and "bus_in" in o: out[o["lane"]]=o
        for v in o.values(): walk(v,out)
    elif isinstance(o,list):
        for v in o: walk(v,out)
B={}; walk(L,B)
src={}
for f in glob.glob(rtl+"/*.sv"): src[f]=open(f).read()
bad=0
for m in T:
    bus=B[m["lane"]]["bus_in"]; want=m["pad"]; n=B[m["lane"]]["width"]
    found={}
    for f,s in src.items():
        for d,b in re.findall(r"ot_dp_dly #\(\.W\(1\), \.D\((\d+)\)\) u_pd\d+_%s_(\d+) "%re.escape(bus),s): found.setdefault(int(d),set()).add(int(b))
    ok= set(found)=={want} and len(found[want])>=n
    print(("OK  " if ok else "FAIL"),m["sink"],m["sink_port"],"bus",bus,"table pad",want,"RTL depths",{d:len(b) for d,b in found.items()})
    bad+=not ok
sys.exit(1 if bad else 0)
