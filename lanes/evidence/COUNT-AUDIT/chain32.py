import os,shutil,json
L=os.environ["LANES"].rstrip("/")+"/"
dt=L+"evidence/DRC-TRUTH"
if os.environ.get("SIM") and os.path.islink(dt):
    src=os.path.realpath(dt); os.unlink(dt); os.makedirs(dt)
    for f in os.listdir(src):
        if f.endswith(".json"): shutil.copy(os.path.join(src,f),dt)
if os.environ.get("LIVE")=="1": shutil.copy(L+"MERGED-DRC.tsv",L+"evidence/COUNT-AUDIT-BACKUPS-kvtruth-1224/MERGED-DRC.tsv.pre-hhe")
V="/srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-KRUN/mdrc_res_hhe/verdict.json"
d=json.load(open(V)); cs=d["core_sha256"]["ot_s81hd_he_epc"]
assert d["verdict"]=="PASS" and d["new_hardcore"]==0 and cs.startswith("1d9d8d2b865e")
db="3bc2808210f1f52159a2266b33dc6d17e5f672d297a0ebc07148c99b8f89fa42"; rec="949fb7abdd960ac93f92262d038047d648a91f6c4690d62bc69e852915586e77"
t=open(L+"MERGED-DRC.tsv").read()
if not t.endswith("\n"): t+="\n"
row="\t".join([db,rec,"intel2:/srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-KRUN/mdrc_res_hhe/verdict.json","s81_head","hd_host_e","PASS","flat-windows-location-v1; core ot_s81hd_he_epc (GDS and odb sha equal); new_hardcore 0; gating {}; merged markers 178014; same-pin SHORT.M5 293 / M6 9 / M7 59 all witnessed; parent_def_sha 8bc09fac6680; verdict.json sha256 c5421f56680ea713f932c6f51a2de024abc33d7d75a6c4d5d2f6ed4df7800569; QC-KRUN-2 15:47:03Z; newer row, supersedes the 12-04 unknown-core row","2026-12-24","3113669bcc8d","exact=true;ot_s81hd_he_epc=%s:%s"%(cs,cs)])
open(L+"MERGED-DRC.tsv","w").write(t+row+"\n"); print("ok")
