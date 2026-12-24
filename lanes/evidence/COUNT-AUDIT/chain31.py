import json,hashlib,os,shutil,time
L=os.environ["LANES"].rstrip("/")+"/"
LIVE=os.environ.get("LIVE")=="1"
db="016f78086baf43f40bfa035d957479d3796e2de480c71ca0630914223b49bd83"; u="dsdv_eng_rr_h1"
if LIVE:
    BK=L+"evidence/COUNT-AUDIT-BACKUPS-kvtruth-1224/"
    for f in ("DIE-BOUND.tsv","evidence/DRC-TRUTH-RESULTS.tsv"): shutil.copy(L+f,BK+os.path.basename(f)+".pre-rrh1")
src="/srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/DRC-TRUTH-POOL/dsdv_eng_rr_h1-fb5089a9f370.json"
raw=open(src,"rb").read(); j=json.loads(raw)
assert hashlib.sha256(raw).hexdigest().startswith("742a19e8") and j["odb_sha256"]==db and j["real_candidates"]==0 and j["eol_m4_m7_confirmed"]==0 and j["eol_m4_m7_unjudged"]==0
dt=L+"evidence/DRC-TRUTH"
if os.path.islink(dt):
    s=os.path.realpath(dt); os.unlink(dt); os.makedirs(dt)
    for f in os.listdir(s):
        if f.endswith(".json"): shutil.copy(os.path.join(s,f),dt)
rel="DRC-TRUTH/%s__%s.result.json"%(u,db[:12]); open(L+"evidence/"+rel,"wb").write(raw)
t=open(L+"DIE-BOUND.tsv").read()
assert "\t%s\t"%u not in t
if not t.endswith("\n"): t+="\n"
t+="S81\t%s\t%s\tCOUNT-AUDIT 12-24 (COORD GO, .zst-sha field error): the tally sha fb5089a9f370 is the sha256 of the archived 6_final.odb.zst; the raw db is 016f78086baf (zstd -dc, 241,416,984 B; restored base 6_final.odb checked by S81-LEAF-SIGN); signed record ab255b16d6f8 (SIGN-S81-1222, SIGNED, inputs.odb 016f7808, internal hold 0, drc BOUND-RECEIPT 0) replaces the October record 38141e01462b (db named by path only); own-SDC lint PASS errors 0 (main 3416006ee556, SDC sha 44b33f8c8e21 = record sdc_file sha; SDC carries setup uncertainty 60/hold 25, not today policy 0); drc_truth real 0 result 742a19e8 (class-L load-box dismissals M1/M2/M2/M3, none M4-M7, EOL confirmed 0 unjudged 0); DIE-FIT FITS: plan tag de9941149f07 = plan_sha of ports file ports_dsdv_eng_rr_h1.json (sha f5ea682f678d, built by S81-LEAF-SIGN from plan of record 1e6c8da316b8) + slot outline 164.16x267.84; same bytes, no new layout.\n"%(u,db)
open(L+"DIE-BOUND.tsv","w").write(t)
r=[db,u,str(j["report_markers"]),str(j["real_candidates"]),str(j["load_box"]["real_before"]),rel,hashlib.sha256(raw).hexdigest(),j["tool_sha256"],"1",time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())]
tt=L+"evidence/DRC-TRUTH-RESULTS.tsv"
if os.path.islink(tt):
    old=open(tt).read(); os.unlink(tt); open(tt,"w").write(old)
old=open(tt).read()
if not old.endswith("\n"): old+="\n"
open(tt,"w").write(old+"\t".join(r)+"\n"); print("ok",j["report_markers"],j["load_box"]["real_before"])
