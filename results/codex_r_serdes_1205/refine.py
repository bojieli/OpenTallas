"""Size an additional repair using the fixed-placement prediction and seed FF census."""
import csv
import gzip
from pathlib import Path
import sys
s, out = map(Path,sys.argv[1:])
def slacks(f):
    values={}
    for row in csv.DictReader(f,delimiter="\t"):
        n=row["endpoint"]
        v=float(row["slack_ps"])
        values[n]=min(values.get(n,v),v)
    return values
tt=slacks((s/"preview/census_tt/paths.tsv").open())
ff=slacks((s/"preview/census_ff/paths.tsv").open())
old=slacks(gzip.open(s/"seed_ff.tsv.gz","rt"))
rows=list(csv.reader((s/"arm1/plan.tsv").open(),delimiter="\t"))
by_key={(r[0],r[1],r[2]):r for r in rows}
def add(kind,inst,pin,master):
    key=(kind,inst,pin)
    if key in by_key: by_key[key][3]+=","+master
    else:
        row=[*key,master]
        rows.append(row)
        by_key[key]=row
new_d=new_ck=0
for n,h in ff.items():
    if h<20 and (h<0 or old[n]-h>0.2):
        name,pin=n.rsplit("/",1)
        assert pin=="D" and tt[n]>100
        add("D",name,pin,"HB4xp67_ASAP7_75t_R")
        new_d+=1
for n,t in tt.items():
    if t<-31:
        name,pin=n.rsplit("/",1)
        assert pin=="D" and ff[n]>150
        add("CK",name,"CLK","BUFx4_ASAP7_75t_R")
        new_ck+=1
with (out/"plan.tsv").open("w") as f:
    csv.writer(f,delimiter="\t",lineterminator="\n").writerows(rows)
print(f"Additional data {new_d} and clock {new_ck} buffers on {len(rows)} total pin targets.")
