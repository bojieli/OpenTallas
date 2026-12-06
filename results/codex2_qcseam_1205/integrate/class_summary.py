"""Tabulate verified parent timing by originally failing capture class."""
import argparse
from collections import defaultdict
import json
from pathlib import Path

def classify(row):
    end=row["worst_to"]
    if row["setup_tt_ps"] < -42:
        return "SC to STM setup"
    if row["bus"] == "arst_n":
        return "Reset"
    if row["bus"] == "start_i":
        return "Start"
    if "u_cland_monitor" in end:
        return "Landing monitor"
    if "u_cland" in end:
        return "Landed data/control"
    if "u_bin_" in end:
        return "Input bank"
    if "u_ft_" in end:
        return "Feedthrough"
    raise ValueError(f"unclassified {end}")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("receipt",type=Path)
    p.add_argument("verified",type=Path)
    a=p.parse_args()
    orig={r["port"]:r for r in json.loads(a.receipt.read_text())["ports"]}
    groups=defaultdict(list)
    for k,r in json.loads(a.verified.read_text())["groups"].items():
        groups[classify(orig[k])].append(r)
    for name,rows in sorted(groups.items()):
        slacks={}
        for c in ("TT","FF"):
            vals=[r[c]["worst_ps"] for r in rows if r["timing"]!="INCOMPLETE"]
            slacks[c]=min(vals, default=None)
        print(name,json.dumps(dict(groups=len(rows),passed=sum(r["timing"]=="PASS" for r in rows),
                                   missing=sum(r["timing"]=="INCOMPLETE" for r in rows),worst_ps=slacks)))
