# COUNT 12-25 (COORD: a copy counts only with a full sha read of that file). Collects all full reads of today, checks that the file still exists with the read size, writes the proven tables
import os,re,glob,collections,subprocess,sys
O="/srv/opentallas-scratch2/claude/COUNT/simout/";H=os.path.expanduser("~/coord/");L=H+"lanes/";C=L+"evidence/COUNT-AUDIT/";F=H+"evidence/FLEET/"
X=re.compile(r"^[0-9a-f]{64}$");rd=lambda p:[l.rstrip("\n").split("\t") for l in open(p,errors="replace") if l.strip() and l[0]!="#"]
R={}
def add(s,h,p,src):
    if X.match(s) and p.startswith("/") and not p.startswith("/dev/shm"): R.setdefault((s,h,re.sub(r"/{2,}","/",p)),src)
for f in glob.glob(O+"h4_*.out"):
    for l in open(f): add(l[:64],os.path.basename(f)[3:-4],l[66:].strip(),"COUNT h4")
for r in rd(O+"extra_copies.tsv"):
    if len(r)>3: add(r[2],r[0],r[3],"COUNT/owner read extra_copies")
for f in glob.glob(F+"hash44-1225-*.tsv"):
    for r in rd(f):
        if len(r)>5 and r[2]=="MATCH": add(r[3],r[1],r[5],"FLEET hash44")
for r in rd(F+"fleet-read-copies-1225.tsv"):
    if len(r)>4 and X.match(r[1]): add(r[1],r[3],r[4],"FLEET fleet-read-copies")
for r in rd(F+"counted-copies-mdrc-rec-1225.tsv"):
    if len(r)>3 and "OK full sha" in r[3]: add(r[0],r[1],r[2],"FLEET mdrc-rec")
A=F+"agidock-check-1225/"
for r in rd(A+"HASHES-ORDER-1225.tsv"):
    if len(r)>4 and r[3]=="MATCH" and r[1]==r[2]: add(r[2],"agidock",r[4],"FLEET order")
for r in rd(A+"HASH-ORDER-4-RESULT-1225.tsv"):
    if len(r)>5 and r[0]=="MATCH" and r[2]==r[3]: add(r[3],"agidock",r[5],"FLEET order 4")
for r in rd(A+"READ22-RESULT-1225.tsv"):
    if len(r)>5 and r[0]=="MATCH" and r[3]==r[4]: add(r[4],"agidock",r[5],"FLEET read22")
for r in rd(A+"FEW-RESULT-1225.tsv"):
    if len(r)>4 and r[0]=="MATCH" and r[2]==r[3]: add(r[3],"agidock",r[4],"FLEET few")
for h in ("epyc7","epyc9","epyc13","epyc14","intel3"):
    for l in subprocess.run(["ssh","-n","-o","BatchMode=yes","-o","ConnectTimeout=10",h,"cat /dev/shm/hf22.out 2>/dev/null"],capture_output=True,text=True).stdout.split("\n"):
        q=l.split(" ",3)
        if q[0]=="MATCH" and len(q)==4 and q[1]==q[2]: add(q[2],h,q[3],"FLEET hf22")
for r in rd(F+"DRCPOOL-30-HASH-1225.tsv"):
    if len(r)>6 and r[4]=="MATCH" and ":" in r[6]: h,p=r[6].split(":",1);add(r[5],h,p,"FLEET drcpool 30")
for r in rd(F+"FULL-READS-1225.tsv"):
    if len(r)>6 and X.match(r[0]): add(r[0],r[4],r[5],"FLEET full-reads "+r[6])
by=collections.defaultdict(list)
for s,h,p in R: by[h].append(p)
ex=set();bad=[]
for h,ps in by.items():
    c="while IFS= read -r p; do [ -f \"$p\" ] && stat -Lc '%i %s %n' \"$p\"; done; echo END"
    cmd=["bash","-c",c] if h=="intel2" else ["ssh","-o","BatchMode=yes","-o","ConnectTimeout=10",h,c]
    q=subprocess.run(cmd,input="\n".join(ps)+"\n",capture_output=True,text=True,timeout=100).stdout.split("\n")
    if "END" not in q: bad.append(h);continue
    for l in q:
        a=l.split(" ",2)
        if len(a)==3: ex.add((h,a[2],a[0]))
ok={(h,p) for h,p,i in ex}
T=[t for t in rd(L+"STAGE1-TALLY.tsv") if len(t)>8 and t[3]=="yes" and t[0] in("S81","HEAD","QC","KV")]
P=collections.defaultdict(lambda:collections.defaultdict(list))
gone=0
for (s,h,p),src in R.items():
    if (h,p) in ok: P[s][h].append((p,src))
    elif h not in bad: gone+=1
open(C+"PROVEN-READS-1225.tsv","w").write("# COUNT 12-25: files read in full today whose sha equals the named one and that still exist. Existence re-checked, content not read again\nodb_sha256\thost\tpath\tsource\n"+"".join("\t".join((s,h,p,src))+"\n" for s in P for h in P[s] for p,src in P[s][h]))
rows=[];c=collections.Counter()
W={r[3]:r for r in rd(C+"COPIES-847-1225.tsv")[1:]}
for t in T:
    hs=P.get(t[8],{});n=len(hs);c[(min(n,2),t[5])]+=1
    w=W.get(t[8]);un=(",".join(x for x in (w[7]!="none" and "agidock" or "",w[8],w[9]) if x) if w else "")
    un=",".join(x for x in dict.fromkeys(un.split(",")) if x and x not in hs)
    if n<2: rows.append((str(n),t[0],t[1],t[8],t[5],w[5] if w else "-"," | ".join("%s:%s"%(h,hs[h][0][0]) for h in hs) or "NONE",un or "-"))
rows.sort(key=lambda r:(r[0],r[4]!="yes",r[1],int(r[5]) if r[5].isdigit() else 0))
open(C+"FEWER-THAN-TWO-PROVEN-1225.tsv","w").write("# COUNT 12-25: counted databases with fewer than two proven copies (different machines, file read in full today with the right sha). not_a_copy_until_hashed = machines where a file matches only by name, folder or size\nproven_copies\tdie\tunit\todb_sha256\tsigned\tsize_bytes\tproven_place\tnot_a_copy_until_hashed\n"+"".join("\t".join(r)+"\n" for r in rows))
print("reads",len(R),"gone since",gone,"hosts not reached",bad);print({k:v for k,v in sorted(c.items())});print("fewer than two",len(rows),"without any path at all",[r[2] for r in rows if r[0]=="0" and r[7]=="-"])
print("GB of 0-proven",sum(int(r[5]) for r in rows if r[0]=="0" and r[5].isdigit())/1e9,"signed",sum(int(r[5]) for r in rows if r[0]=="0" and r[4]=="yes" and r[5].isdigit())/1e9)
# labels in COPIES-847
OC={r[3]+":"+r[4] for r in rd(C+"OTHER-CONTENT-1225.tsv") if len(r)>4}
if "--label" in sys.argv:
    f=C+"COPIES-847-1225.tsv";ls=open(f).read().split("\n");o=[]
    for l in ls:
        r=l.split("\t")
        if l.startswith("#"): 
            if "RULE FROM 12-25" not in l: l+=". RULE FROM 12-25 13:15 PST (COORD): only the column proven_on counts as a copy; every other path is NOT A COPY until hashed"
        elif r[0]=="class": l="\t".join(r[:15]+["proven_on","rule"])
        elif len(r)>13:
            hs=sorted(P.get(r[3],{}));r[13]=("OTHER CONTENT, NOT A COPY: "+r[13]) if r[13] in OC else r[13];l="\t".join((r+[""]*15)[:15]+[",".join(hs) or "NONE","proven on %d machine(s); all others NOT A COPY until hashed"%len(hs)])
        o.append(l)
    open(f+".ca","w").write("\n".join(o));os.replace(f+".ca",f)
