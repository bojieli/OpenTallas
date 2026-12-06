"""Classify actual OpenSTA missing-node diagnostics against its exact input SPEF records."""
import argparse
from collections import Counter,defaultdict
import json
from pathlib import Path
import re

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("log",type=Path)
p.add_argument("summary",type=Path)
p.add_argument("--lane",type=Path,default=Path(__file__).resolve().parents[1])
a=p.parse_args()
by_file=defaultdict(lambda:defaultdict(set))
rx=re.compile(r"Warning 1652: (.+?) line (\d+), pin (.+?):\d+ not found\.")
for line in a.log.read_text().splitlines():
    m=rx.match(line)
    if m: by_file[Path(m[1])][int(m[2])-1].add(m[3])
records={}
for file, locations in by_file.items():
    aliases={k for names in locations.values() for k in names}
    lookup={}
    detail=defaultdict(Counter)
    direct_totals={}
    with file.open() as src:
        for i,line in enumerate(src,1):
            if line.startswith("*C_UNIT "):
                fields=line.split()
                scale=float(fields[1])*{"FF":1,"PF":1000.0}[fields[2].upper()]
            if line.startswith("*D_NET "):
                fields=line.split()
                dnet=lookup.get(fields[1],fields[1])
                if dnet in aliases:
                    direct_totals[dnet]=float(fields[2])*scale
                section=""
            elif line.startswith("*CAP"):
                section="CAP"
            elif line.startswith("*RES"):
                section="RES"
            elif line.startswith("*CONN"):
                section="CONN"
            elif line.startswith("*") and line[1:2].isdigit():
                token,name=line.split(None,1)
                name=name.strip()
                if name in aliases: lookup[token]=name
            if i in locations:
                fields=line.split()
                for alias in locations[i]:
                    scope="own" if alias==dnet else "adjacent"
                    key=scope+"_"+("ground" if len(fields)==3 else "coupled") if section=="CAP" else scope+"_"+section
                    detail[alias][key+"_rows"]+=1
                    if section=="CAP":
                        detail[alias][key+"_fF"]+=float(fields[-1])*scale
                    elif section=="RES":
                        detail[alias][key+"_ohm"]+=float(fields[-1])
    for alias,total in direct_totals.items():
        detail[alias]["dnet_declared_fF"]=total
    records[file.name.split(".core.spef")[0]]=detail
top=(a.lane/"fast/integrated/top.v").read_text()
modules={}; ports={}; sources={}
for m in re.finditer(r"^    (\S+) (\S+) \(\n(.*?)^    \);",top,re.M|re.S):
    t,i,body=m.groups()
    modules[i]=t
    ports[i]=dict(re.findall(r"\.(\w+)\(([^)]*)\)",body))
    for pin,net in ports[i].items():
        if pin.startswith("fclk_out") and net: sources[net]=(i,pin)
targets={}
for group in json.loads((a.lane/"fast/inventory.json").read_text()):
    src,rest=group.split("->")
    dst,pin=rest.split("/")
    if pin.startswith("cland_dn_ready_") or pin.startswith("cland_dn_fault_"):
        pin="cland_dn_"+pin.rsplit("_",1)[1]
    if pin.startswith("cland_fstart_in_"):
        pin=pin.removeprefix("cland_fstart_in_")
    clk="fclk_in_"+pin
    if clk in ports[dst] and ports[dst][clk] in sources:
        driving,p=sources[ports[dst][clk]]
        detail=records.get(modules[driving],{}).get("cland_fwd_"+p,{})
        targets[group]=dict(capture_clock=dst+"/"+clk,driver=driving+"/"+p,warning=detail)
print("FILES",len(by_file),"DISTINCT",sum(map(len,records.values())),"WITH_DIRECT_R",sum(bool(r.get("own_RES_rows")) for d in records.values() for r in d.values()))
print("FORWARDED_TARGETS",len(targets),"POTENTIALLY_AFFECTED",sum(bool(r["warning"].get("own_RES_rows")) for r in targets.values()))
a.summary.write_text(json.dumps(dict(source=str(a.log),by_module=records,forwarded_target_routes=targets),indent=2)+"\n")
