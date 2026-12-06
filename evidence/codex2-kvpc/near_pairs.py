from collections import defaultdict
import sys
groups=defaultdict(list)
for line in open(sys.argv[1]):
    group,slack,sp,ep,pin,master,x,y,arrival=line.rstrip().split("\t")
    if float(slack)<-38 and ("u_hsl3." in ep or "u_hsl1.u_slice.u_boot" in ep):
        groups[group].append((pin,master,int(x),int(y)))
pairs=set()
for points in groups.values():
    outputs=[row for row in points if row[0].endswith(("/Y","/QN"))]
    for a,b in zip(outputs,outputs[1:]):
        if a[1].startswith("BUF") and b[1].startswith("BUF") and abs(a[2]-b[2])+abs(a[3]-b[3])<=6000:
            pairs.add((a[0].rsplit("/",1)[0],b[0].rsplit("/",1)[0]))
with open(sys.argv[2],"w") as f:
    for a,b in sorted(pairs): print(a,b,sep="\t",file=f)
