# EPYC8-DISK post 2026-12-11 ~17:56 (lane EPYC8-DISK, COORD opentallas-6b)

## Free space on epyc8 scratch2+docker (EXTRACTED, df)
17:48:55 189G | 17:51:35 189.1G | 17:52:34 186.9G | 17:52:43 186.7G | 17:52:55 186.2G | 17:53:08 185.6G | 17:53:53 184.4G | 17:55:01 180.5G | 17:55:07 179.7G | 17:55:17 178.6G | 17:55:27 180.6G
Free is NOT monotonic: it fell about 10 GB in 7 min then rose 2 GB in 10 s. Pattern = churn (jobs write large temp, then delete), not a single leak. Stop line 220 is already crossed; /var/lib/docker is the same filesystem (182G free).

## Per-writer attribution
EXTRACTED: bind-mounted work dirs of the 35 running containers grew only ~0.65 GB in 45 s (du x2). Top by delta:
1. 0.47 GB/45s (~38 GB/h) PLACE-KV/pv/c5ex/kv3_pv_v12e_pv2 s2close eco_try2 so_out/tt (container so_* sta, KV chain)
2. 0.11 GB/45s (~9 GB/h) ot-jobs/glue-route-outgoing-giraffe-3135422 (container dpkit-glue-3326580 / 7cfaf18bf7da, work 13 GB)
3. 0.06 GB/45s so_out/ff same eco_try2 as #1
4. 0.02 GB/45s PLACE-KV/pv/c5ex/kv3_pv_v12e_f3 (dpkit-kv3_pv_v12e-2456300, c807fa804367, 4.2 GB)
5. ~0 : cbn_q01__clab6e67f2 route (dpkit-cbn_q01-2321131, 6438618644a5, 15.1 GB work)
Visible writers explain only about half of the 1.2 GB/45 s fall: the rest is short-lived sta/eco processes (not caught by /proc io) or writable layers (overlay2 not readable without root, not measured). /proc write_bytes over 60 s showed nothing above 0.01 GB/h, so no long-running process is a sustained writer.
Cumulative docker BlockIO writes (EXTRACTED, since container start, not rate): dpkit-col_h9_r0_p1__t1 (8ee16bf021d6, COL-FP) 19.5 GB; dpkit-cbn_q01 11.8 GB; dpkit-glue 9.9 GB; dpkit-kv3_pv_v4ne 5.1 GB; kv3_hgi_v6 prd-s2eco 4.5 GB. Containers churn within minutes, so per-container GB/h is not stable.
Static trees (du, ESTIMATE: hardlinks make du attribution order-dependent, DIE-S81-KV read 195 GB then 318 GB depending on argument order) are the big consumers: AUTO-CLOSE 263-277, DIE-S81-KV 186-318, CODEX3-HICHAIN 165-173, COL-CREDIT 154-162, COL-DIEFRAME 106-111.

## Paused
Nothing. No single sustained writer; the biggest visible writers are KV chain (kv3_pv_v12e s2close, glue/cbn route), which are in scope. Reporting to COORD instead.

## Candidate trees (DELETE NOTHING). ESTIMATE sizes (du -sk, nice/ionice, 17:48-17:51); age = hours since dir mtime (EXTRACTED stat)
INDEX column: searched maxdepth 4 for INDEX*/SIGNED*/EXPORT*: none found in any tree -> no verified signed/exported INDEX record for any row. COORD must confirm before removal.
| path under /srv/opentallas-scratch2/claude | GB | lane | age h | writes last 60 min | INDEX verified |
|---|---|---|---|---|---|
| DIE-S1-OTHERS | 61 | DIE-S1-OTHERS | 49 | no | none found |
| CODEX2-COLREP | 30 | CODEX2-COLREP | 134 | no | none found |
| ATTEND | 21 | ATTEND | 99 | no | none found |
| CODEX3-QCNODE | 13 | CODEX3-QCNODE | 118 | no | none found |
| HGI-WIDEN | 11 | HGI-WIDEN | 96 | no | none found |
| BLK-S81-LPADRST | 9 | BLK-S81-LPADRST | 122 | no | none found |
| CODEX-S81-CLAND-1203 | 7 | CODEX-S81-CLAND-1203 | 121 | no | none found |
| CODEX-Q | 5 | CODEX-Q | 121 | no | none found |
| ECTLK-REHARDEN | 1 | ECTLK-REHARDEN | 87 | no | none found |
Subtotal old idle candidates: ~158 GB.
Needs lane-owner decision (large, idle, but recent or KV/HEAD/QC related, not recommended without owner confirm): CODEX3-HICHAIN 165 GB (17 h idle), COL-DIEFRAME 106 GB (19 h idle), AUTO-CLOSE 263 GB (live writes; AUTO-CLOSE2 live), COL-CREDIT 154 GB (live writes), DIE-S81-KV 186 GB (1 h old). Adds ~874 GB if all later proven finished.
Excluded: COREGDS-PACK (mounted into running containers), CODEX3-COLHOLD (writes in last 60 min).
Note: du over 178 lane dirs takes ~2.5 min; hardlinks distort per-dir numbers, so use `du -x` per dir singly before deleting.

---
# EPYC8-DISK second post 2026-12-11 ~18:10: three-way classification of the 158 GB "old and idle" trees (DELETE NOTHING)
Method: hub grep of lanes/*.tsv, lanes/*.md, STALLS.txt for `claude/<tree>/`; sha256 of up to 40 *.odb/*.odb.gz/*.db (<3 GB each) per tree against hub lanes/*.tsv|md; epyc8 ps + docker mounts for live paths; find for .keep/.ot-keep-until/leases; du -s per dir singly (EXTRACTED). Lease value = epoch in .ot-keep-until vs epoch now 1797012366.
Result: ZERO trees are SAFE. The earlier "idle" label was wrong for several (live processes). Older "lastwrite" for BLK-S81-LPADRST/CODEX-S81-CLAND/CODEX-Q = 03:16:27 today is a sweep touch, not real work.
Not found: lanes/COUNT-DO-NOT-COUNT.tsv, STAGE1-TALLY.tsv, DIE-OBLIGATION.tsv, PROTECTED-DBS.txt contain no path in these trees except the CODEX2-COLREP row below. The signed-export-1114 INDEX (SIGNED-DB-AUDIT.tsv) has no row in any of the nine trees (EXTRACTED, count 0).

| tree | GB (du -s, EXTRACTED) | class | evidence |
|---|---|---|---|
| DIE-S1-OTHERS | 61 | REFERENCED (live process) | live: ot-run --dir DIE-S1-OTHERS/cnt/chain3 and worker_cnt4.sh epyc14, 8 copies each; last write 03:14 today; hub refs only PD-LINT/SMELL/STALLS (advisory) |
| CODEX2-COLREP | 30 | REFERENCED (counted) | COUNT-DO-NOT-COUNT.tsv CLEARED row + MERGED-DRC.tsv PASS rows for wing/match/ot_s81_bfwing__t1/s2close/so0 (epyc8 path); 12 db shas match MERGED-DRC.tsv/RECORD-DB.tsv, COLUMN-CORES.tsv/COLUMN-CORE-BUILDS.tsv, LEC-EVIDENCE/LEC-UNIT, DB-OUTLINE, EQUIVALENCE-PENDING; no live process; last write 12-10 08:38 |
| ATTEND | 21 | REFERENCED (live + lease + db match) | live stage2_close.py for ATTEND/svc_t4_m9/kit (S81 svc_hi_dsdv_svc_rs__t4, in scope); .ot-keep-until valid +33 h (FLEET keep_renew); 7 db shas match DB-OUTLINE/EQUIVALENCE-PENDING/LAYERS-MEASURED/COORD-REVIEW-QUEUE; QC slw_su_c__cl19bb38ef routed-db rescue row (epyc9 path) |
| CODEX3-QCNODE | 13 | REFERENCED (db match + live holder) | 3 dbs match LEC-EVIDENCE (baafcca6...), MERGED-DRC, EQUIVALENCE-PENDING; live archive-holder process codex-baafcca6 in parent-repaired/retries/qwen_compute__cbf_q01__baafcca6; PIN-RELAUNCH-LEDGER row |
| HGI-WIDEN | 11 | UNKNOWN | no live process, no lease; refs CLASS-OWNERS/PD-LINT/SMELL/VIS-QUEUE for kv3_hgi_v1__cl42bc8b12 (KV chain, advisory tables); dbs not hashed in this pass; need KV owner OK |
| BLK-S81-LPADRST | 9 | UNKNOWN | no live process; 0 dbs; lock files only; hub rows (LEAF-REG-classes, ts_leaf, SMELL) name epyc10 copies as CANCELLED/old-plan, a t53 row is HELD; likely removable but no owner statement |
| CODEX-S81-CLAND-1203 | 7 | UNKNOWN (lease) | zero hub refs, no live process; h10-gate-r2/.ot-keep-until valid +15 h (FLEET auto marker, lane-root entry); 0 dbs |
| CODEX-Q | 5 | UNKNOWN (lease) | btstream/.ot-keep-until valid +15 h; hub refs PHYSLOOP/PLATEAU-ACT/SMELL; mus_eco row dsdv_slice_lepw_mus_LP__t2 (epyc8 path) HELD-REDESIGN; 14 dbs, none matched a hub sha |
| ECTLK-REHARDEN | 1 | UNKNOWN | no live, no lease; 130 dbs, first 40 hashed: no hub sha match; refs WAITS/VIS-QUEUE/NOPROG/PD-LINT |
Totals: SAFE 0 GB; REFERENCED 125 GB; UNKNOWN 33 GB. Sha comparison against hub copies of exported databases: not possible for any tree, no exported copy of these paths on the hub (hub sha matches are record references, not copies).
Closest to SAFE after one owner statement: BLK-S81-LPADRST 9 GB, ECTLK-REHARDEN 1 GB, CODEX-S81-CLAND-1203 7 GB (after lease expires or FLEET renewer stops), HGI-WIDEN 11 GB (KV owner).

## glue-route-outgoing-giraffe writer (EXTRACTED)
Job dir ot-jobs/glue-route-outgoing-giraffe-3135422-1796987037, container dpkit-glue-3326580 (7cfaf18bf7da), unit oth-ubuntu-3130057-1796987035, started 11:05 UTC, launched through ot-job run with an admission-tools spec from lane autopilot. Payload: kit-wave run qwen_compute / qwen_compute_qc_r002t_cland23_1209, item glue attempt_3, design dp_glue (qfd_qc_glue_part). It is a Stage-1 route (route + short scan + PG + export) of a QC/Qwen compute glue kit, i.e. the QC chain, in scope. Owner lane name is not recorded in the job dir; likely the qc_r002t cland23 run owner (QC). Work dir grew 13.0 GB (17:53) to 14.5 GB (18:03) = about 9 GB/h; it is now in the final abstract-LEF step (abstract_exact.py, 1.2 GB .lef.blanket), so growth should end soon. Leave running.

---
# EPYC8-DISK third post 2026-12-11 ~18:15: relief plan (copy-then-verify; NOTHING copied, moved or deleted)
## 1. Host room (EXTRACTED, df at 18:06-18:07; epyc8 now 162 GB free)
| host | scratch2 free | used | same fs as docker | other fs | RTT note | can take ~60 GB |
|---|---|---|---|---|---|---|
| epyc10 | 2532 GB | 66% | yes (nvme0n1p1) | scratch3 = root fs 222 GB free | 0.13 ms from hub/epyc8-class, ~80 MB/s per ssh stream | YES (best) |
| epyc7 | 2351 GB | 69% | yes (nvme1n1p1) | scratch3 = root 216 GB | DC-local | YES |
| intel3 | 1013 GB | 70% | yes (nvme0n1) | root 423 GB | DC-local | YES |
| epyc14 | 617 GB | 92% | scratch2 separate (nvme1n1), root 414 GB | | 119 ms RTT (FLEET R34), slow | room yes, but slow and 92% full: not advised |
Recommendation: epyc10 first, epyc7 second. 43 GB at ~80 MB/s per stream is ~9 min single stream; parallel streams faster. Docker and scratch2 share one filesystem on epyc10/7/intel3, so 60 GB there costs those hosts 60 GB of job headroom of 2.3-2.5 TB, not a concern.

## 2. Copy plan for the two REFERENCED trees with no live process (NOT started; awaiting COORD approval)
Trees: CODEX2-COLREP 30 GB, CODEX3-QCNODE 13 GB. Exclude from copy: CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbf_q01__baafcca6 while the live codex-baafcca6 archive-holder process (bind cwd there) runs: copy that subdir last, after the holder is stopped by its owner, or leave it (it is the part that holds the 3 matched dbs? see below).
Steps:
1. On epyc8: `find <tree> -type f -print0 | nice ionice -c3 xargs -0 sha256sum > /srv/opentallas-scratch2/claude/EPYC8-DISK-manifest/<tree>.sha256` (manifest written to hub too).
2. Copy with ot-copy-par (not found on PATH of epyc8 or the hub: COORD to confirm its location; fallback is `rsync -a --partial` from epyc8 to epyc10 over the same-DC link, nice/ionice, one connection per tree) to epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/<tree>/ keeping relative layout.
3. On epyc10: `sha256sum -c` against the manifest; compare file count and byte total; zero mismatches required. Also re-hash the 12 (COLREP) + 3 (QCNODE) matched db shas explicitly against the hub values listed below.
4. Do not touch the source until COORD OKs the redirect edits are live and a record reader (signed_store.load_records / merged-DRC audit) resolves the new path. Then source removal is a separate COORD decision (replace with a stub symlink pointing at the epyc10 copy is NOT possible across hosts; leave as removal).
Hub records:
| file | rows pointing into the trees (EXTRACTED grep) | edit needed |
|---|---|---|
| COUNT-DO-NOT-COUNT.tsv | 1 row: `epyc8:/srv/opentallas-scratch2/claude/CODEX2-COLREP/wing/match/ot_s81_bfwing__t1/s2close/so0/` CLEARED (MDRC-CORES 12-08) | replace `epyc8:` + path prefix with `epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/` |
| MERGED-DRC.tsv | 3 rows, same so0 dir, db sha 03d93f71..., result sha f459b1e2... (UNVERIFIABLE / FAIL / PASS 12-08 row 9669a1b17c0d) | same prefix replacement; the PASS row is the live one |
| RECORD-DB.tsv | keyed by 12-hex record id + db sha256 (5fceed57a55e / cf177137f5e8 for COLREP 6e611fdf... and 8484e2f6...; 56d105a0e32e for QCNODE baafcca6...), no path column | none if sha-keyed lookup; verify signed_store has no host-path index |
| LEC-EVIDENCE.tsv | keyed by db sha (baafcca6cc2b... EQUIVALENT auto-export-ledger; others for COLREP 4bcf0ec3.., 625a3c96..) | none (sha keyed) |
| LEC-UNIT, DB-OUTLINE, EQUIVALENCE-PENDING, LAYERS-MEASURED, COLUMN-CORES, COLUMN-CORE-BUILDS | sha-matched (13+ db shas), no tree path found by path grep | none expected; the editor must grep by sha after copy |
| PIN-RELAUNCH-LEDGER.tsv | 1 row for CODEX3-QCNODE/parent/timing, status SKIP (epyc10 dir) | none (SKIP, epyc10 path) |
Editor: COORD or RECORDS-HYGIENE (lane named in KV-AREA-HUB cc) edits hub TSVs; the MERGED-DRC row writer was MDRC-CORES (12-08) and the DNC CLEARED row was also MDRC-CORES. I do not edit hub records without COORD approval; I can prepare the exact sed once the target host is chosen. Total moved: 43 GB, frees 43 GB on epyc8.
Caveat: the sha-keyed records mean the copy is verifiable by hash; if any reader needs the epyc8 host path to exist, the DNC and MERGED-DRC rows are the only path-bearing ones.

## 3. Owner asks (posted below to the successor lanes; all owner lanes are dead in DEAD-LANES.tsv)
- BLK-S81-LPADRST (9 GB): lane stood down 12-05, successor LEAF-VP2 (also dead 12-06). Hub rows (LEAF-REG-classes, ts_leaf) show its kits CANCELLED/old plan; t53 row is HELD (owner LEAF-VP2). Ask posted to posts/LEAF-VP2.md and to COORD: can it go (copy to epyc10 first)?
- HGI-WIDEN (11 GB): lane dead since 12-07; VIS-QUEUE rows for kv3_io_cor_v1 render dirs (place-gp-1209, grt-1209) point into HGI-WIDEN/gP1c/...; representative kv3_hgi_v2 stopped after synthesis. Ask posted to posts/KV-AREA-HUB.md (successor for KV) and COORD.
Owner OK required before anything moves.

## 4. Does KV-AREA-HUB's superseded-intermediates list let us avoid moving counted-record trees?
Not available: posts/KV-AREA-HUB.md holds one STATE line (02:55 PST, varF2/varP6 status); no superseded-intermediates list exists on the hub and VISUAL-SUPERSEDED-1204.tsv (280 rows) has 0 paths in these four trees. So it cannot yet shrink the CODEX2-COLREP / CODEX3-QCNODE moves. The ask is posted to KV-AREA-HUB; if it delivers a list, supersede-only dirs inside these trees (not the so0 / baafcca6 db dirs) can be copied or dropped first and the counted-record dirs stay.

---
# EPYC8-DISK fourth post 2026-12-11 ~18:20 (host clock): copies DONE and VERIFIED; sources untouched; hub records NOT edited
## Free space (EXTRACTED df, scratch2 = docker fs)
| time | epyc8 free | epyc10 free |
|---|---|---|
| 18:09:07 before | 163.1 GB (163107M) | 2589.5 GB (2589534M) |
| 18:17:41 after | 156.4 GB (156412M) | 2516.7 GB (2516745M) |
epyc8 fell 6.7 GB during the copy although the copy only reads there (rsync/sha256 read-only): that is other jobs (same churn as before). epyc10 fell 72.8 GB of which 60.3 GB is the copies (rest = other jobs; copy is inflated vs source because hardlinks were not preserved, see below).
## Copies (rsync -a --partial, nice/ionice -c3, one stream per tree, epyc8 -> epyc10 direct; ot-copy-par not on PATH, QC-CL622B gives no exact command line)
| tree | dest | files in source manifest | rsync rc | sha256 -c on epyc10 | note |
|---|---|---|---|---|---|
| CODEX2-COLREP | epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/ | 9373 | 0 | rc 0, zero mismatches; 9373 files on epyc10 | 42.9 GB on epyc10 vs 30 GB du on epyc8: 1105 hardlinked files expanded (no -H) |
| CODEX3-QCNODE (excluding parent-repaired/retries/qwen_compute__cbf_q01__baafcca6) | .../EPYC8-RELIEF/CODEX3-QCNODE/ | 160 | 0 | rc 0, zero mismatches | 161 files on epyc10: the extra is `./.ot-keep-until` created on epyc10 by the FLEET lane-root marker, not copied; 17.4 GB vs 14.3 GB source du (129 hardlinked files expanded) |
Manifests: epyc8:/srv/opentallas-scratch2/claude/EPYC8-DISK-manifest/<tree>.sha256 and .log; copy on epyc10 at EPYC8-RELIEF/<tree>.sha256. Symlinks copied by rsync -a, not hashed. The 3 matched databases of CODEX3-QCNODE live in the excluded baafcca6 subdir (live holder), so that part is still epyc8-only; COLREP's 12 matched dbs are all verified.
Hub records to redirect, line numbers at 18:19 (COORD asked "1 + 3"): COUNT-DO-NOT-COUNT.tsv line 815 and MERGED-DRC.tsv lines 238, 258, 261. All carry the same prefix epyc8:/srv/opentallas-scratch2/claude/CODEX2-COLREP/ . Exact sed (RECORDS-HYGIENE; make a .bak first; sha columns must not change):
cp lanes/COUNT-DO-NOT-COUNT.tsv lanes/COUNT-DO-NOT-COUNT.tsv.bak-e8relief; cp lanes/MERGED-DRC.tsv lanes/MERGED-DRC.tsv.bak-e8relief
sed -i '815s#epyc8:/srv/opentallas-scratch2/claude/CODEX2-COLREP/#epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/#' lanes/COUNT-DO-NOT-COUNT.tsv
sed -i '238s#epyc8:/srv/opentallas-scratch2/claude/CODEX2-COLREP/#epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/#;258s#epyc8:/srv/opentallas-scratch2/claude/CODEX2-COLREP/#epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/#;261s#epyc8:/srv/opentallas-scratch2/claude/CODEX2-COLREP/#epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/#' lanes/MERGED-DRC.tsv
Then confirm with: grep -c 'CODEX2-COLREP' both files (still 1 and 3, all epyc10). CODEX3-QCNODE has no counted path-bearing row to edit (PIN-RELAUNCH-LEDGER line 39 already names an epyc10 dir; the ~28 SMELL.tsv rows are advisory). Merged-DRC row semantics: the PASS row names the so0 dir; its db sha 03d93f71... lives in so0 and was in the verified manifest. A record reader should re-check one row after the edit before any epyc8 source is removed (separate COORD OK).
## Superseded-intermediates table (posts/KV-AREA.md, 12-11 18:10 UTC) folded in
SAFE or one-owner-word on epyc8 under KV-AREA/hgiland/c5land (EXTRACTED from that table): varH 82.7 (ask PLACE-KV: SAFE once kv3_hg_v3 ends), pv3ch 14.6 (SAFE-candidate), kvGarm+kvG2a+kvG2b 39.4 (SAFE after copying bind_report/pre.json), pre3916b 12.0 (SAFE after successor archives pre.json), e17 8.2 (SAFE-candidate), launch.7ae741e2d64f + launch.9b4e 1.0 (SAFE) = ~158 GB; views of superseded chains varF2/varP5/varP6/hubV1d/pvwestA4/B3 ~420 GB more (re-creatable, each needs 65 GB free). KEEP: varF3, gateC5, c5land/north. COORD says 63 GB of this is already approved by exact path; I could not find that approval in posts (grep "63 GB", "approved"): please give the paths, I assume it is pv3ch 14.6 + kvGarm/G2a/G2b 39.4 + launch 1.0 + e17 8.2 = 63.2 GB (ESTIMATE of which items).
Effect on my plan: these KV intermediates (about 158 GB, no counted records) are the better relief than moving the counted-record trees: removing/archiving them frees more than the 43 GB copied and touches no counted record. After the KV items go, the COLREP/QCNODE epyc8 sources do not need removal for space.
## Owner replies: none posted yet (BLK-S81-LPADRST 9 GB via posts/LEAF-VP2.md, HGI-WIDEN 11 GB via posts/KV-AREA-HUB.md); nothing moved.
## Open items: 1) COORD OK + RECORDS-HYGIENE apply sed. 2) baafcca6 retries subdir remains on epyc8 until its holder stops. 3) hardlinks not preserved (-H) so epyc10 copy is ~17 GB larger than the 43 GB; rerun with -H if disk matters.

---
# EPYC8-DISK fifth post 2026-12-11 18:25 (host clock): CODEX2-COLREP source removal NOT done, condition failed
- epyc10 copy re-verified 18:21: sha256sum -c rc 0, 0 mismatches, 9373 files + the .ot-keep-until marker. epyc8 free 152.4 GB (152420M) at 18:21; nothing removed, so no after reading.
- Live process names the epyc8 path (EXTRACTED): pid 3421784 `python3 -u dispatch.py`, ppid 1, started ~12-06 (elapsed 484903 s), cwd /srv/opentallas-scratch2/claude/CODEX2-COLREP/final_tests, 0 CPU. It is the dead CODEX2-COLREP lane's polling dispatcher: ROOT is the epyc8 tree, it checks arms (hold/hbfinish, hold/hbfinish4, merged/combined4, vt10/...) for 6_final.odb and would submit ot-run final-check jobs and post to posts/CODEX2-COLREP.md. A short-lived `sleep` (pid 1950557, cwd merged/combined4) belonged to it and has since ended. No docker mount names the tree; no .keep/.ot-keep-until inside the epyc8 source.
- I did not kill it (no authority; kill is not in my brief). Options for COORD: (a) say "stop pid 3421784" and I TERM that exact pid after re-reading its cmdline, then re-check and ot-delete the tree; (b) leave it and the source stays. Deleting under it would only make it fail on polls, but your condition says no live process, so I stopped here.

---
# EPYC8-DISK sixth post 2026-12-11 18:30 (host clock): ledger + second blocker, source still NOT removed
LEDGER 18:26 STOP pid=3421784 owner lane=CODEX2-COLREP (dead, parent pid 1, 484934 s old) cmdline=`python3 -u dispatch.py` cwd=/srv/opentallas-scratch2/claude/CODEX2-COLREP/final_tests reason=idle polling dispatcher blocking source removal; COORD order "stop pid 3421784". Pre-checks (EXTRACTED): no 6_final.odb or 6_final.v in hold/hbfinish, hold/hbfinish4, merged/combined4 on epyc8, nor vt10/hold/vtgrid14, vtcoalesced on epyc10 at that path; no container named final/colrep/hbfinish/combined4 on epyc8 or epyc10. TERM sent, process gone after 3 s.
LEDGER NOTE: after the epyc8 source is removed the epyc10 copy epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/ (sha256 manifest EPYC8-RELIEF/CODEX2-COLREP.sha256, re-verified 18:28 rc 0) is the ONLY copy.
Free space epyc8: 151.9 GB at 18:24:51, 148.0 GB at 18:28:29 (other jobs); nothing deleted yet.
Epyc10 copy re-verified 18:28: sha256sum -c rc 0.
BLOCKER 2: ot-delete --dry says "SKIP .../CODEX2-COLREP: too shallow to be a job folder" (guard needs >=5 path components), so the tree must be renamed into /srv/opentallas-scratch2/claude/epyc8-retired-1210/CODEX2-COLREP first (same filesystem, instant). I did not rename yet because of BLOCKER 3.
BLOCKER 3: a second orphan from the same dead lane is live: pid 3457577 (parent 1, 485123 s old) `bash -c d=.../CODEX2-COLREP; cd "$d/merged/combined4"; while ! test -s 5_2_route.json || ! grep -q "^COMBINED_ROUTED drvs=0 " run.log; do ... sleep 20; done; for ext in odb def json; do ln "5_2_route.$ext" "$d/hold/hbfinish4/..."` plus its current `sleep` child (cwd merged/combined4). It waits for a route result in combined4 and would only hardlink files into hold/hbfinish4; it is not the dispatcher you named. The guard would refuse the tree while it runs. Awaiting COORD: "stop pid 3457577" (I will TERM that exact pid and its sleep child by exact pid, after re-reading cmdline), then rename + ot-delete.

---
# EPYC8-DISK seventh post 2026-12-11 18:35 (host clock): CODEX2-COLREP source REMOVED from epyc8
LEDGER 18:31 STOP pid=3457577 owner lane=CODEX2-COLREP (dead) parent=1 age 485155 s cwd=.../CODEX2-COLREP/merged/combined4 cmdline=`bash -c d=/srv/opentallas-scratch2/claude/CODEX2-COLREP; cd "$d/merged/combined4"; while ! test -s 5_2_route.json || ! grep -q "^COMBINED_ROUTED drvs=0 " run.log ...` reason=orphan waiter, run.log ends "Completing 20% with 43 violations" so COMBINED_ROUTED drvs=0 never comes; TERM, gone.
LEDGER 18:31 STOP pid=2174590 (its child `sleep 20`, same cwd, 6 s old) TERM by exact pid (loop parent was stopped first, no respawn).
No other process (lsof +D, ps) and no docker mount named the tree after that. No further orphan appeared.
epyc10 sha check 18:33: sha256sum -c rc 0 on EPYC8-RELIEF/CODEX2-COLREP (9373 files).
Renamed (same fs) to /srv/opentallas-scratch2/claude/epyc8-retired-1210/CODEX2-COLREP, ot-delete by exact path: DELETED, df before 279.7 GB after 308.5 GB (ot-delete reading, +28.8 GB); manifest ~/.local/state/delete-manifests/2026-12-11/183328-ot-delete-srv_opentallas-scratch2_claude_epyc8-retired-1210_CODEX2-COLREP.jsonl.gz on epyc8. My own df: 286368M at 18:33:28, 315892M at 18:34:07. (Free space on epyc8 was rising before from other removals, e.g. 148.0 GB at 18:28.)
LEDGER NOTE: epyc10:/srv/opentallas-scratch2/claude/EPYC8-RELIEF/CODEX2-COLREP/ is now the ONLY copy; hub rows already point there. CODEX3-QCNODE untouched on epyc8.
