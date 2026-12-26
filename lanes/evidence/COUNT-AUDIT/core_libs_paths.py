import subprocess,collections,json,re,os,concurrent.futures as cf
s=open("/dev/shm/ca2/lh.py").read().split('W=[];' if False else "P=sorted(")[0];exec(s)
OBF=os.path.expanduser("~/coord/lanes/evidence/OPEN-BOARD/");PP={}
for f in ("CORE-PROOF-LIBS-1224.tsv","CORE-PROOF-LIBS-NEW23-1224.tsv","CORE-PROOF-LIBS-EXTRA-1224.tsv"):
    for l in open(OBF+f):
        g=l.rstrip("\n").split("\t")
        if len(g)>4 and ":" in g[4] and g[1] in CDB.get(g[0],set()): 
            for c in("tt","ff"):
                q=g[4].split(":",1)[1];q=q.replace("{ff,tt}",c);q=re.sub(r"_ff\.lib",("_%s.lib"%c),q);PP[g[0],c]=(q,g[2 if c=="ff" else 3])
# also units with sha that differ
for x in T:
    if x["die"]=="KV" or x["signed"]!="yes": continue
    d=R.get((x["unit"],x["die"]))
    if not d or not d.get("library_files"): continue
    for c in("tt","ff"):
        for p in ((d.get("corners") or {}).get(c) or {}).get("macro_libs") or []:
            n=re.sub(r"(_(tt|ff|tc|bc|TT|FF))?\.lib(\.gz)?$","",os.path.basename(p))
            if (n,c) in PP and not re.search(r"(^|_)(sram|rom)_\d",n): W.append((x["die"],x["unit"],n,c,p,""))
P=sorted({w[4] for w in W}|{v[0] for v in PP.values()})
code='''
import sys,os,re,hashlib,json
for p in sys.stdin.read().split("\\n"):
    if not p or not os.path.isfile(p): continue
    b=open(p,"rb").read();h=hashlib.sha256(b).hexdigest();t=b.decode("latin1")
    n=re.sub(r"(?m)^\\s*(date|comment|revision)\\s*:.*$","",t);n=re.sub(r"(?m)^\\s*library\\s*\\(.*$","",n)
    v=[float(x) for m in re.finditer(r'timing_type\\s*:\\s*"?(?:min|max)_clock_tree_path"?.*?values\\s*\\(\\s*\\\\?\\s*"([^"]*)"',t,re.S) for x in m[1].split(",")[:1]]
    print(json.dumps([p,h,hashlib.sha256(n.encode()).hexdigest(),t.count("clock_tree_path"),(min(v),max(v)) if v else None,len(t)]))
'''
open("/dev/shm/ca2/ln_r.py","w").write(code)
def g(h):
    if h!="intel2": subprocess.run(["scp","-q","/dev/shm/ca2/ln_r.py",h+":/dev/shm/COUNT_ln_r.py"],timeout=60)
    c=["python3","-I","/dev/shm/ca2/ln_r.py"] if h=="intel2" else ["ssh","-o","BatchMode=yes",h,"python3 -I /dev/shm/COUNT_ln_r.py"]
    r=subprocess.run(c,input="\n".join(P)+"\n",capture_output=True,text=True,timeout=500);return h,r.stdout,r.stderr[-200:]
I=collections.defaultdict(list)
for h,o,e in cf.ThreadPoolExecutor(8).map(g,["intel2","intel3","epyc7","epyc8","epyc9","epyc10","epyc13","epyc14"]):
    print(h,o.count("\n"),e)
    for l in o.split("\n"):
        if l: j=json.loads(l);I[j[0]].append(j[1:]+[h])
SH={}
for x in T:
    d=R.get((x["unit"],x["die"])) or {}
    for c in("tt","ff"):
        for e in (d.get("library_files") or {}).get(c) or []: SH[x["unit"],os.path.basename(e["path"])]=e["sha256"]
out=[]
for die,u,n,c,p,_ in sorted(set(W)):
    pr=PP.get((n,c));pi=next((i for i in I.get(pr[0],[]) if i[0]==pr[1]),None) if pr else None
    want=SH.get((u,os.path.basename(p)));me=next((i for i in I.get(p,[]) if not want or i[0]==want),None)
    if want and pr and want==pr[1]: k="PROVEN"
    elif not me: k="FILE GONE"+(" sha differs" if want else "")
    elif not pr: k="NO PROOF ROW"
    elif me[0]==pr[1]: k="PROVEN"
    elif not pi: k="PROOF FILE NOT FOUND"
    elif me[1]==pi[1]: k="SAME TEXT, OTHER DATE"
    else: k="DIFFERENT TEXT"
    al=[i for i in I.get(p,[]) if me and i[0]==me[0]];pl=[i for i in I.get(pr[0],[]) if i[0]==pr[1]] if pr else []
    out.append((die,u,n,c,k,str(me and (me[2],me[3])),str(pi and (pi[2],pi[3])),",".join(i[-1] for i in al) or "-",p,me[0] if me else (want or "-"),"file read" if me else ("sha from record" if want else "no sha in record"),",".join(i[-1] for i in pl) or "-",pr[0] if pr else "-",pr[1] if pr else "-"))
open("/dev/shm/ca2/ln2.tsv","w").write("\n".join("\t".join(o) for o in out)+"\n")
print(collections.Counter(o[4] for o in out))
z=collections.defaultdict(set)
for o in out: z[o[0],o[1]].add(o[4])
for k,v in sorted(z.items()): print(k,sorted(v))
for o in out:
    if o[4]=="DIFFERENT TEXT" and o[3]=="tt": print(o)
