"""rewrite lanes/SLOT-CHECK.tsv (the slot_fit mark) from lanes/DIE-FIT.tsv, one rule, with its coverage"""
import os,csv,shutil
L=os.path.expanduser("~/coord/lanes/")
fit=[l.rstrip("\n").split("\t") for l in open(L+"DIE-FIT.tsv") if not l.startswith("#")][1:]
full={r['odb_sha256'][:12]:r['odb_sha256'] for r in csv.DictReader([l for l in open(L+"STAGE1-TALLY.tsv") if not l.startswith('#')],delimiter='\t',quoting=3) if r['odb_sha256']}
ACT={"OUTLINE":"wrong outline: not counted (held)","PORT-MISSING":"plan ports missing from this layout: routed credit stays, off signed until rebuilt","PIN-MOVED":"signal pins off the plan: routed credit stays; off signed once the die lane confirms",
     "CLOCK-TAP-ONLY":"clock tap pins differ: die tap view pending","STRAP-OR-TAP-POSITION":"strap / tap positions differ: die tap view pending"}
out=[]; checked=0; nc=0
for f in fit:
    die,u,s1,sg,db,v=f[:6]
    if v.startswith("NOT-CHECKED"): nc+=1; out.append((die,u,full.get(db,db),"NOT-CHECKED",v[12:] or "not read")); continue
    checked+=1
    if v in ACT and full.get(db): out.append((die,u,full[db],v,ACT[v]))
ok={tuple(l.split("\t")[:3]) for l in open(L+"SLOT-CLEARED.tsv")} if os.path.exists(L+"SLOT-CLEARED.tsv") else set()
out=[x for x in out if x[:3] not in ok]
shutil.copy(L+"SLOT-CHECK.tsv",L+"evidence/RECORDS-HYGIENE/SLOT-CHECK.before-r26.tsv")
open(L+"SLOT-CHECK.tsv","w").write("# from DIE-FIT.tsv (database pins and outline against the assembly plan): checked %d of %d counted, not checked %d; a unit with no row among the checked fits\n"%(checked,len(fit),nc)+"die\tunit\tdb_sha256\tverdict\taction\n"+"".join("\t".join(x)+"\n" for x in out))
import collections
print("checked",checked,"of",len(fit),"not checked",nc,dict(collections.Counter(x[3] for x in out)))
