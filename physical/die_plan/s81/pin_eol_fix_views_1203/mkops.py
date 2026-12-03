#!/usr/bin/env python3
"""Guarded pointer ops: every dsfd_node_NNfd_1b30415d LEF/lib/gds reference -> the 8b35d3fe view.  mkops.py PLAN NEWDIR OUT.json"""
import json,sys,collections
plan,new,out=sys.argv[1:]
O="physical/die_plan/s81/pin_eol_fix_views_1129/dsfd_node_NNfd_1b30415d/"
esc=lambda k:str(k).replace("~","~0").replace("/","~1")
ops=[]
def walk(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+"/"+esc(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+"/%d"%i)
    elif isinstance(o,str) and o.startswith(O): ops.append(dict(op="replace",path=p,old=o,value=new.rstrip("/")+"/"+o[len(O):]))
walk(json.load(open(plan)),"")
json.dump(dict(ops=ops),open(out,"w"))
print("ops",len(ops),"types",len({x["path"].split("/")[2] for x in ops if x["path"].startswith("/partition_types/")}),"non-type",sum(not x["path"].startswith("/partition_types/") for x in ops))
