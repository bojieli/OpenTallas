#!/usr/bin/env python3
# COUNT 12-25 (COORD order): rewrites lanes/evidence/COUNT-AUDIT/KEEP-DBS-1225.tsv every 30 min. Rows are only ever added; a shrink or a bad input stops the write,
# the file then gets older than one hour and deletions stop by COORD's rule.  python3 -I keeplist.py [--dry]
import os,re,sys,json,glob,time,collections
H="/home/ubuntu/coord/";L=H+"lanes/";C=L+"evidence/COUNT-AUDIT/";F=C+"KEEP-DBS-1225.tsv";ST="/srv/opentallas-scratch2/claude/COUNT/keep/keeplist.state";AL=C+"KEEP-DBS-ALERT.txt"
X=re.compile(r"^[0-9a-f]{64}$");dry="--dry" in sys.argv;now=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
def stop(w):
    print("STOP",w)
    if not dry: open(AL,"a").write("%s STOPPED, list not rewritten: %s\n"%(now,w))
    sys.exit(1)
def rows(p): return [l.rstrip("\n").split("\t") for l in open(p) if l.strip() and l[0]!="#"]
old=collections.OrderedDict()
for r in rows(F):
    if X.match(r[0]): old[r[0]]=(r+[""]*5)[:5]
last=json.load(open(ST)) if os.path.exists(ST) else {"rows":len(old)}
if len(old)<last["rows"]: stop("the file on disk has %d rows, the last write had %d"%(len(old),last["rows"]))
T=[t for t in rows(L+"STAGE1-TALLY.tsv") if len(t)>8 and t[3]=="yes"]
four=[t for t in T if t[0] in("S81","HEAD","QC","KV")];bad=[t[1] for t in T if not X.match(t[8])]
if len(four)<800 or [t for t in four if not X.match(t[8])]: stop("counted table looks wrong: %d four-die rows, without full sha: %s"%(len(four),[t[1] for t in four if not X.match(t[8])][:5]))
new=collections.OrderedDict();cnt=collections.OrderedDict()
def add(s,cl,u,src):
    if not X.match(s or ""): return
    if s not in new: new[s]=[s,cl,u,src,""]
    elif cl=="COUNTED": new[s][1]=cl;new[s][2]=u
for t in T: add(t[8],"COUNTED",t[0]+"/"+t[1],"STAGE1-TALLY.tsv"+(" signed" if t[5]=="yes" else ""))
def many(n,p,f):
    a=len(new);k=0
    for r in rows(p):
        z=f(r)
        if z: add(*z);k+=1
    cnt[n]=k
many("DIE-BOUND",L+"DIE-BOUND.tsv",lambda r:(r[2],"CANDIDATE, BASE OR RECORD",r[0]+"/"+r[1],"DIE-BOUND.tsv") if len(r)>2 else None)
many("waiting for the archive",C+"ARCHIVE-WAITING-1225.tsv",lambda r:(r[3],"WAITING CANDIDATE",r[0]+"/"+r[1],"ARCHIVE-WAITING-1225.tsv") if len(r)>3 and X.match(r[3]) else None)
many("FLEET list",C+"FLEET-COUNTED-DBS-1225.tsv",lambda r:(r[0],"CANDIDATE, BASE OR RECORD","/".join(r[1:3]),"FLEET-COUNTED-DBS-1225.tsv "+r[-1]) if X.match(r[0]) else None)
p=L+"evidence/ARCHIVE-SPACE/CANDIDATES-WAITING-1224.tsv"
if os.path.exists(p): many("waiting 12-24",p,lambda r:next(((x,"CANDIDATE, BASE OR RECORD","","CANDIDATES-WAITING-1224.tsv") for x in r if X.match(x)),None))
many("extra",C+"KEEP-EXTRA-1225.tsv",lambda r:(r[0],"BASE OF A RUNNING REPAIR" if "base" in r[2] else "PACKET OR ITS BASE",r[1],"KEEP-EXTRA-1225.tsv: "+r[2]) if X.match(r[0]) else None)
k=0
for p in glob.glob(L+"evidence/PIN-GAP/trim-packets/*/summary.json"):
    try: S=json.load(open(p))
    except ValueError: continue
    for q in("new_db_sha256","old_db_sha256"): add(S.get(q),"PACKET OR ITS BASE",S.get("unit",""),"trim-packets "+q);k+=1
cnt["trim packets"]=k
k=0
for p in glob.glob(L+"evidence/CAND-RUNNER/pindump-*/*/*.json"):
    s=os.path.basename(p)[:-5]
    if X.match(s): add(s,"CANDIDATE, BASE OR RECORD",os.path.basename(os.path.dirname(p)),"pin dump "+p.split("/")[-3]);k+=1
cnt["pin dumps"]=k
ix=collections.defaultdict(list);sz=collections.defaultdict(set)
try:
    for l in json.load(open("/home/ubuntu/.local/state/fleet-viz/agidock_archive_index.json"))["agidock_index_tsv"].split("\n"):
        c=l.split("\t")
        if len(c)>7:
            if c[6].isdigit() and int(c[6])>0: sz[c[7]].add(int(c[6]))
            for v in c[4:6]:
                if v.startswith("/") and v not in ix[c[7]]: ix[c[7]].append(v)
except (OSError,ValueError,KeyError) as e: print("index not read",e)
for p in glob.glob(L+"evidence/PIN-GAP/trim-packets/*/summary.json"):
    o=os.path.dirname(p)+"/new.odb"
    if os.path.exists(o): sz[json.load(open(p)).get("new_db_sha256")].add(os.path.getsize(o))
for q in rows(C+"KEEP-EXTRA-1225.tsv"):
    if len(q)>3 and q[3].isdigit(): sz[q[0]].add(int(q[3]))
for s,r in old.items():
    if s in new: new[s][4]=r[4]; new[s][1]=new[s][1] if new[s][1]=="COUNTED" or r[1]=="COUNTED" else r[1]
    else: new[s]=[s,"NO LONGER COUNTED, KEEP" if r[1]=="COUNTED" else r[1]]+r[2:]
for s,r in new.items():
    if ix.get(s): r[4]=" | ".join(ix[s])
un={r[0] for r in rows(C+"COPY-UNCLEAR-1225.tsv")} if os.path.exists(C+"COPY-UNCLEAR-1225.tsv") else set()
for s,r in new.items():
    q=[x for x in r[4].split(" | ") if x and not x.startswith("/home/ubuntu/signed-export-1114/") and x!="NONE NAMED IN THE INDEX"]
    r[4]=" | ".join(q) or "NONE NAMED IN THE INDEX"
    r[3]=r[3].replace("; LAST KNOWN COPY UNCLEAR","")+("; LAST KNOWN COPY UNCLEAR" if s in un else "")
for s,r in new.items(): r[4:]=[r[4],str(min(sz[s])) if len(sz.get(s,()))==1 else "-"]
RL=collections.defaultdict(list)
for x in rows(C+"KEEP-RELEASES-1225.tsv") if os.path.exists(C+"KEEP-RELEASES-1225.tsv") else []:
    if len(x)>2 and X.match(x[0]) and x[2]=="COUNT" and re.match(r"^[a-z0-9]+:/",x[1]) and x[1] not in RL[x[0]]: RL[x[0]].append(x[1])
for s,r in new.items(): r.append(" | ".join(RL.get(s,())) or "-")
if len(new)<max(len(old),last["rows"]): stop("new list %d rows, before %d"%(len(new),max(len(old),last["rows"])))
cl=collections.Counter(r[1] for r in new.values());sg=sum(1 for t in four if t[5]=="yes")
head="# written %s rows %d counted %d (S81 HEAD QC KV %d, of these signed %d) added since the last write %d\n"%(now,len(new),cl["COUNTED"],len(four),sg,len(new)-len(old))
head+="# COUNT: databases that must not lose their last copies. size_bytes = unpacked size from the archive index or the packet file, - if unknown or contradictory. Rewritten every 30 min by keeplist.py; rows are only added. Older than 60 min, or KEEP-DBS-ALERT.txt newer than this file: delete nothing. Paths from the archive index only, not checked for existence; workstation paths are left out since 12-25 11:00, the files are gone there (OWNER 12-23: archive only on agidock). A database missing here is NOT proven free: ask its lane. released_host_paths: single working copies with a release row in KEEP-RELEASES-1225.tsv, so they may be gone; the condition in that row (COORD's yes) still applies, every other copy and the database itself stay protected.\n"
print(head.split("\n")[0]);print("sizes known",sum(1 for r in new.values() if r[5]!="-"),"conflicting sizes",sum(1 for s in new if len(sz.get(s,()))>1));print(dict(cl),dict(cnt),"counted rows of other dies without full sha",bad[:5])
if dry: sys.exit(0)
open(F+".ca","w").write(head+"odb_sha256\tclass\tunit\tsource\tindex_paths\tsize_bytes\treleased_host_paths\n"+"".join("\t".join(r)+"\n" for r in new.values()));os.replace(F+".ca",F)
open(ST+".ca","w").write(json.dumps({"rows":len(new),"at":now}));os.replace(ST+".ca",ST)
