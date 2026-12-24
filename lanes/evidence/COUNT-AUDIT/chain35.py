import os,shutil,hashlib
L=os.environ["LANES"].rstrip("/")+"/"
dt=L+"evidence/DRC-TRUTH"
if os.environ.get("SIM") and os.path.islink(dt):
    src=os.path.realpath(dt); os.unlink(dt); os.makedirs(dt)
    for f in os.listdir(src):
        if f.endswith(".json"): shutil.copy(os.path.join(src,f),dt)
OLD="/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205/physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002t.json"
NEW="/srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/PLANS/plan_roll_qwen_compute_r002t.7180415f8a94.json"
assert hashlib.sha256(open(NEW,"rb").read()).hexdigest().startswith("7180415f8a94")
if os.environ.get("LIVE")=="1": shutil.copy(L+"SLOT-OUTLINES.tsv",L+"evidence/COUNT-AUDIT-BACKUPS-kvtruth-1224/SLOT-OUTLINES.tsv.pre-plan")
t=open(L+"SLOT-OUTLINES.tsv").read().split("\n"); n=0
for i,l in enumerate(t):
    if l.startswith("#") or OLD not in l: continue
    c=l.split("\t"); assert len(c)==5 and c[4]==OLD; c[4]=NEW; t[i]="\t".join(c); n+=1
assert n==199
open(L+"SLOT-OUTLINES.tsv","w").write("\n".join(t)); print("ok",n)
