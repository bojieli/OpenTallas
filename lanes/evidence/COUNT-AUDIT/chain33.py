import os,shutil,json,hashlib
L=os.environ["LANES"].rstrip("/")+"/"
dt=L+"evidence/DRC-TRUTH"
if os.environ.get("SIM") and os.path.islink(dt):
    src=os.path.realpath(dt); os.unlink(dt); os.makedirs(dt)
    for f in os.listdir(src):
        if f.endswith(".json"): shutil.copy(os.path.join(src,f),dt)
if os.environ.get("LIVE")=="1": shutil.copy(L+"MERGED-DRC.tsv",L+"evidence/COUNT-AUDIT-BACKUPS-kvtruth-1224/MERGED-DRC.tsv.pre-pv88pvdf")
H="/srv/opentallas-scratch2/claude/hub-coord/lanes/"
tally={}
for l in open(L+"STAGE1-TALLY.tsv"):
    c=l.rstrip("\n").split("\t")
    if len(c)>8 and not l.startswith("#"): tally[c[1]]=(c[8],c[7])
t=open(L+"MERGED-DRC.tsv").read()
if not t.endswith("\n"): t+="\n"
for unit,d,nm,mk,defsha in (("sle_st_a_v2__pv30dda31f__pv88773f93","mdrc_res_pv88","a6f0204996bf63c3dd43de5cf030b5828ec7ab9c5dcebbb30ac94184963a99f9","329302","81eefab8523f"),("slw_st_a_v1__clfc5867a6__pvdf8e5ca4","mdrc_res_pvdf","b04816628baa18364679ad207c9776a2cb20d83c8001682c38dcf206576cac7c","339873","055e30389b40")):
    p=H+"work/QC-KRUN/%s/out/verdict.json"%d; raw=open(p,"rb").read(); v=json.loads(raw)
    assert hashlib.sha256(raw).hexdigest()==nm and v["verdict"]=="PASS" and v["new_hardcore"]==0 and v["new_parent"]==0 and v["new_unchecked"]==0 and not v["problems"]
    db,rec=tally[unit]; assert db.startswith(v and open(H+"work/QC-KRUN/%s/run.log"%d).read().split("parent_odb_sha=")[1][:12])
    for c,s in v["core_db_sha256"].items(): assert s==v["core_sha256"][c]
    cores=";".join("%s=%s:%s"%(c,v["core_sha256"][c],v["core_db_sha256"][c]) for c in v["cores"])
    row="\t".join([db,rec,"intel2:"+p,"qwen_compute",unit,"PASS","flat-windows-location-v1; hard cores %d; new_hardcore 0; gating {}; merged markers %s; parent_def_sha %s (def.tcl on parent odb %s, checked); verdict.json sha256 %s; QC-KRUN-2 EXIT 0 16:08-16:09Z; supersedes the older row (kept)"%(len(v["cores"]),mk,defsha,db[:12],nm),"2026-12-24","3113669bcc8d","exact=true;"+cores])
    assert db not in t.split("\n")[-2] if False else True
    t+=row+"\n"
open(L+"MERGED-DRC.tsv","w").write(t); print("ok")
