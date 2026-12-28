# black.py WORK ROUTERPT : add to WORK/black.json every planned move within 100 nm of a non clock/PG router marker
import sys,re,json
W,rpt=sys.argv[1:]; t=open(rpt).read(); P=json.load(open(W+"/../plan.json" if False else W+"/plan.json"))
bl=json.load(open(W+"/black.json")) if __import__("os").path.exists(W+"/black.json") else []
M=[]
for src,x0,y0,x1,y1 in re.findall(r"srcs: (.*)\n\s*bbox = \(\s*([\d.]+), ([\d.]+)\) - \(\s*([\d.]+), ([\d.]+)\)",t):
    nets=re.findall(r"net:(\S+)",src)
    if nets and all(n in("VDD","VSS") or n.startswith("clknet") for n in nets): continue
    M.append((float(x0),float(y0),float(x1),float(y1)))
n=0
for p in P:
    if any(m[0]-.1<=p["x"]<=m[2]+.1 and m[1]-.06<=p["y"]<=m[3]+.06 for m in M):
        bl.append([round(p["x"],4),round(p["y"],4),p["dx_nm"]]); n+=1
json.dump(bl,open(W+"/black.json","w")); print("MARKERS",len(M),"moves blacklisted",n)
