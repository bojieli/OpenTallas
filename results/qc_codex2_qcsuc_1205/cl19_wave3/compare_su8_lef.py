"""Compare complete textual LEF declarations and rectangle multisets."""
import argparse
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("historic",type=Path)
parser.add_argument("r4",type=Path)
args=parser.parse_args()
def parse(path):
    tokens, rects = [], Counter()
    pin = layer = None
    for line in path.read_text().splitlines():
        row=line.split()
        if not row:
            continue
        if row[0]=="PIN":
            pin=row[1]
        elif row[0]=="OBS":
            pin="<OBS>"
        elif row[0]=="LAYER":
            layer=row[1]
        if row[0]=="RECT":
            rects[(pin,layer,*row[1:-1])]+=1
        else:
            tokens.append(tuple(row))
    return tokens,rects
old_s,old=parse(args.historic)
new_s,new=parse(args.r4)
print("non-RECT statements identical",old_s==new_s)
print("total rectangles historic",sum(old.values()),"R4",sum(new.values()))
for action,changes in (("added",new-old),("removed",old-new)):
    groups=Counter()
    sigpins=set()
    for (pin,layer,*_),n in changes.items():
        category=pin if pin in {"VDD","VSS","<OBS>"} else "SIGNAL"
        groups[(category,layer)]+=n
        if category=="SIGNAL":
            sigpins.add(pin)
    print(action,"total",sum(changes.values()),"distinct signal pins",len(sigpins))
    for (group,layer),n in sorted(groups.items()):
        print(action,group,layer,n)
