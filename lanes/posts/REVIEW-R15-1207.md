# REVIEW-R15-1207 (periodic review, READ-ONLY; evidence read 03:53-04:05 PST 12-07)
Nothing built, launched, held, stopped, deleted or pushed; no sudo. This file is my only write.
Labels: EXTRACTED = I read the file / table / process list / transcript time myself. SAYS = lane post only. ESTIMATE = my arithmetic or judgement. INFERRED = cause not proven.
Window: 00:45 -> ~04:00 (R14 was 00:50).

## 0. Headline
- Signed off: 521 current / 643 any, unchanged since R14 (flapped 520 at 02:55-03:03). New own-record sign-offs since 00:45: 0 (SIGN-RATE).
- Stage 1: 450 of 878 non-HBM units, 428 open (S81 331, KV 82, QC 14, HEAD 1). R14: 448 / 430. Net +2 = +3 S81 column BACKFILLS of old routed databases, -1 QC (sle_ctl credit removed: record was a child macro).
- Newly credited units by name: col_h9_r2__t1__clce45cab5__pva8c07948, col_h9_r2__t1__clb8d86cd5__pv6a2b031b, col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 (its 5_2_route.odb is dated 12-04). Units newly credited from a route finished in this window: 0.
- Needed: 428 / ~24.8 days = 17.3 per day = about 2.3 per 3.2 h. Fresh-route units delivered: 0 (cbn_q00__cl622f65d2 routed DRC 0, record pending).
- Fleet health is much better than R14: 0 paused jobs, thread cap holds, no host out of memory, intel2 scratch2 69 -> 59 %.
- Consolidation: PARTLY. Eight of nine named owners were active in the last 40 min, HEAD-BLOCK was not; many jobs of lanes outside the list still run; several families run many arms.

## 1. Exports since 00:45 (AUTO-EXPORT, EXTRACTED)
| time | export | counts a new unit? |
|---|---|---|
| 00:46 | s81/ot_s81_spine_h9r2__t1 ax_4f6f97d28c | no (column tile) |
| 01:13 | s81/ot_s81_bfwing__t1 ax_8d42660c6a (new record) | no (already counted) |
| 01:25 | s81/ot_s81_spine_h9r2__t1 ax_a44f242fb2 | no (tile) |
| 02:00 | qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 | no (already counted) |
| 02:10 | qwen_kvsys/qkd_ectlk_q2 ax_655ec82e20 | no (already counted) |
| 02:15 | s81/ot_s81_spine_h9r0c__t1 ax_16df255bf6 | no (tile) |
| 02:35 | s81/col_h9_r2__...pv6a2b031b ax_2947b569b7 | YES (backfill) |
| 02:40 | s81/phy__t1 ax_dfc500b0f7 (routed 00:14) | NO ROW in STAGE1-TALLY |
| 02:45 | s81/col_h9_r0_p3__...pv1489a898 ax_6401fd8910 | YES (backfill) |
| 03:20 | s81_head/hd_spn_wshim_rx ax_472425ca5b | no (already counted) |
| 03:50 | s81/ot_s81_spine_h9r2__t1 ax_36d9509773 and ax_7b169cb9bd | no (tiles) |
pva8c07948 (third backfill) was exported before 00:45.

## 2. Wrong tracks and overclaims
2.1 CRITICAL. 12 tile-composed S81 columns are counted SIGNED OFF while TILE-COMPOSED-TIERS (00:41, EXTRACTED) has signed_all_tiles = 0 on all 38 rows (e.g. ot_s81_etile__t2 NOT SIGNED), and COL-CREDIT 03:0x says they DO NOT FIT THEIR OUTLINE and have NO ASSEMBLED ROUTED DATABASE. Owner 12-03: counts when tiles signed; 11-29: signed = no known defect. Either re-verify the tiles against the newest records and regenerate the table, or report 509 + 12 provisional. Also the same 12 are counted stage 1.
2.2 CRITICAL. The column geometry itself is open: merge needs 1451.52 x 2194.56 um (SAYS COL-CREDIT: S81 die about +17.4 mm in y, +306 mm2). DIE-ASSEMBLY 03:10 has a static "option 2" that fits but needs spine re-pin and re-harden per class. Meanwhile spine classes of the current geometry are being routed (29 h9_r0 classes alone). No decision, and I saw no question put to the owner. One of the two sets of spines will be thrown away.
2.3 HIGH. Seam merge (first ever; real progress) has no result: CUGR GRT overflow 1127 (over the 1000 stop rule used elsewhere), detail route 0th iteration since 03:28, 735 covered pin shapes opened in the abstracts. A clean result would still carry that limitation.
2.4 MEDIUM. COL-CREDIT 00:57 says 26 col_h9_r1 types are routed + routed+DRC; STAGE1-TALLY has col_h9_r1 stage1 0 of 60. One of the two is wrong (rule 8 or 2.1).
2.5 HIGH. DIE-ASSEMBLY's HEAD few-tile detail proof runs on the M4-M9 database (SAYS, transcript 03:58): that is the superseded stack (M8/M9 die clock). The tile router does not handle M10-M14 and the work is not started. "Overflow 0 on all four dies" (03:48) is global route only, stand-ins on S81/KV, 65 of 130 types real on QC; no die is detail-routed.
2.6 MEDIUM. 14-layer is still provisional where it matters: KV kits carry "pad pattern PROVISIONAL ... do not replicate until confirmed"; no die plan / die_pg_build / m8_grant file models M13/M14 (SAYS DIE-ASSEMBLY); STACK-TOOLS die PG check is connectivity only (no clock shorts, DRC, IR, PHY domains). First routed 14-layer block does not exist: hgi and hg in CTS, pv in placement (EXTRACTED 03:57).
2.7 MEDIUM. HEAD H arm (HEAD-WIDEN/h_x10, a 10x widen arm) is spending its GRT in hold repair (RSZ-0060 max buffer 13 times, EXTRACTED): stage-2 work inside a stage-1 build.
2.8 MEDIUM. Stage 2/3 jobs still take slots while stage 1 is at zero rate: CODEX3-LEAFREP t74 STA/merged-trim, ECTLK-REHARDEN two LEC jobs (about 10 h), CODEX3-QCNODE merged DRC (18 h).

## 3. Consolidation
3.1 HIGH. HEAD-BLOCK (a4dd31d5df15af168) transcript silent since 01:35 (EXTRACTED), no HEAD post since 01:22; it ended waiting on a watcher. Meanwhile W finished detail route with router DRC 0 and its stage-1 backfill ran 11:39Z (03:39), R is in detail route (12,599 violations), H is in hold repair. The last HEAD unit has no attending owner.
3.2 HIGH. KV PC family: about 10 CODEX3-KVPC arms still running on epyc8/9/10/13 (agent handed over 01:22, no codex process), plus KV-DISPATCH PC specs, wave PC items and CODEX-G3 monitor. This is the largest breach of "one example per family"; I saw no KV-owner statement adopting or stopping them.
3.3 HIGH. CODEX3-HICHAIN (the only race lane still alive, 20 h, no route): t69 on three hosts, t11 twice, t3; arms started 11:17-11:29Z (03:17-03:29), after the 01:12 stop-new-arms note. Leaf family is S81-BLOCKS' job.
3.4 HIGH. ot_s81sl_leaf__t74 (already stage 1) is worked by CODEX3-LEAFREP (about 8 containers, several variants), AUTO-CLOSE, LEAF-VP/b0gap and a wave attempt, all stage 2/3. Of 74 open leaves, none gained since t74.
3.5 MEDIUM. Other duplicates: spine h9r0a twice (SPINE-HARDCORE epyc7, CODEX3-SPINE recut epyc9); flat col_h10_r0 twice in CODEX3-SPINE although COL-CREDIT declares its own one example per family (whose two h10 rows show "route queue").
3.6 MEDIUM. COL-CREDIT 03:52 says h9r0a/b1/b2 "resumed from GRT" although FLEET 01:32 forbade resumes past overflow 1000; b1 was stopped again at 03:35 with overflow 19,942.
3.7 MEDIUM. M9-only / widen arms the owner superseded still run: ATTEND/svc_t4_m9 (since 00:04, in GRT extra iterations; CODEX3-SVCRT stopped its own twin as superseded), QC-WIDEN slectl a100 / coll a100 / cbf00s2 b345, CONG-CLASS real/lepw, HEAD h_x10. Keep only those a current decision needs, and say which.
3.8 MEDIUM. Codex lanes ended leaving only jobs/watchers: LEAFREP, KVPC, SPINE, TILES, QCSEAM, QCNODE, SERDES, PAIRABS (posts still appear; only HICHAIN, the takeover session pid 4053287 and a reviewer are live codex processes). Takeover session (danger-full-access, since 12-06 11:35) is still alive although Claude is not limited.
3.9 MEDIUM. Owners post under old names (S81-BLOCKS = S81-DISPATCH, KV = KV-DISPATCH, QC = ATTEND, FLEET = FLEET-TRIAGE), and no table was re-pointed: STAGE1-SUMMARY 03:14 still assigns KV-DIEPLAN 58, CODEX-G3 24, CODEX-Q 20, CODEX-R 9, CLK-REBAL, UNOWNED; BLOCKERS 03:20 counts 130 open units with a non-live table owner; its live_lanes list is built from post mtimes, so it still lists ended Codex lanes; FLEET-OPS/ SMELL-WATCH / FAIL-ROUTE route to KV-INT-R3, S81-INT-R3 (dead) and hand classes open up to 1190 min to "COORD".
3.10 LOW-MEDIUM. Dead monitor loops still repost one line: CODEX-W (SIGTERM line every 30 min), CODEX-X, CODEX2-SERDES, CODEX2-LEAF74, CODEX-G3, CBC-RULES hourly "unsigned none", PLATEAU-ECO every 14 min "not armed: no usable kit path". Two priority mechanisms (FLEET-TRIAGE and FLEET-TOOLS watcher) remain.

## 4. Stuck, failing, ownerless
4.1 HIGH. KV: 53 of 82 open units DEAD, 3 queued, 26 running (GAP-UNITS 03:20). 58 wait on a family route. Retry loop with unchanged inputs: kv3_hgi, kv3_hgi_v7, hgi_v2__cle0015330 etc. 9-11 attempts at kit_rtl (PROGRESS-WATCH 03:36; state RETRY-INFRA). Nothing stops it.
4.2 HIGH. CODEX-G3 03:52 still says banked-rows synthesis "held at COORD request pending owner SRAM ruling"; owner ruled 12-05 (SRAM may be empty). R14 item, NOT DONE.
4.3 HIGH. S81 family_hold 's81-columns' still in kit_wave.json with the 12-03 text and a lift_on private kit (R12, R13, R14: NOT DONE). Column wave now: 70 cancelled, 129 FAIL, 3 enqueued, 1 running (116 of the fails "unclassified @src_manifest").
4.4 MEDIUM-HIGH. S81 leaf congestion stops continue (t37 overflow 35,261, t14); S81-DISPATCH classifies many as NOT-CONGESTED with row_written=False. t60/t42 repairs running. serdes: 10 open incl. 3 "kit staging bug", 1 stale follower hold. dsdv 20 open (table owner dead). svc 24 open: no routed example, CODEX3-SVCRT handed over at 02:24 and I saw no S81-BLOCKS pickup of the 14-layer svc example (INFERRED from posts).
4.5 MEDIUM. SVC-ARRIVAL: two svc_lo place jobs (one 9-11 h in global place) with no live lane.
4.6 MEDIUM. Old jobs (EXTRACTED docker): epyc10 otc-2721853 43 h (6 violations, flat for hours; listed R11-R14; PLATEAU-ECO cannot arm); epyc9 XTAP-HOLD dpkit-KIT 34 h (R13, R14); epyc9 CODEX3-QCNODE mgd otc-3784154 18 h (11-13 parents ERROR); epyc10 CODEX3-SERDES otc-2749177 15 h; epyc7 ten QC-wave containers 22-24 h (now running, not paused).
4.7 MEDIUM. phy__t1 routed and exported but has no STAGE1-TALLY row (S81-DISPATCH saw it 03:33): either the unit frame misses a type or the build was not needed.
4.8 MEDIUM. 9 of 215 records have the wrong outline for their type (SAYS DIE-ASSEMBLY); slice_station t8/t44/t45/t47 need builds but stay counted because the counter pins the older plan (FLEET 03:10-03:25).

## 5. Count integrity
- 2.1 and 2.4 (composed columns).
- 59 units still "signoff_only" in STAGE1 (proven stage 1 = 379 EVIDENCE + 12 composed). ORPHANS 01:15 reports its backfill found 58 of 59 ROUTED, but the 03:14 tally still shows 59: result not applied.
- Slice_station outline mismatch counted (4.8).
- 02:55 current 521 -> 520 -> 521 with no per-record diff ("record of delta not identified", HOURLY-WRITEUP).
- ROUTED-TIER-RATE still carries die "?" rows.
- RELEASE_TREE / TASK_WATCH show 69 STALE tasks with evidence 700-1000 h old: the release page is not usable as status. ~/coord/MILESTONES.md (12-06 08:13) and lanes/MILESTONES.md (12-05) are stale; posts/MILESTONES.md is the live one.
- Checked and OK: the SHORT-SCAN-ALERT databases that I cross-checked (sle_hc0 pvcaa93304, slw_hc1, slw_fw_v1 clf51) are held; the counted records use other databases. Child-macro guard is in.

## 6. Memory, disk, safety
- EXTRACTED 03:54: intel2 avail 447 GB, no swap, load 146/112; root 82 % (83 GB free, same since R11); /dev/shm 99 GB of CODEX-R/X/Y/G3/AA (R14, NOT DONE); scratch2 59 %. epyc9 avail 139 GB, swap full; epyc13 swap 6/7; epyc7/8/10 swap 3-5/7. Epyc scratch 34-49 %, roots 36-68 %. localhost 168 GB avail, 32 % disk.
- Brief SSH-down: epyc13 01:42-01:47, epyc8 03:42-03:46 (HOST-WATCH).
- EARLYOOM-WATCH reposts the identical victim list in every 30 min window (EXTRACTED): its counts cannot be used. Kill count for this window: NOT MEASURED by me (journal unreadable without sudo).
- KV-GATES (about 01:10, SAYS) killed other lanes' watchers on intel2 by grep match; plain holders it placed expire after 6-12 h (first about 07:10): check each of those dirs has a live process or owner before then (rule 16).
- Failed units: intel2 signed-store-ingest (NEW; still tries intel1 and epyc2, terminated), physloop-enqueue (R13, R14), attend-qcgen-sle_fw_v3 (sle_fw_v3 bind_plan failed); epyc8 explorer-count-watch, explorer2-health, explorer2-refresh. stall_watch also still probes intel1/epyc2.
- VIEW-CANARY 02:17: 39 counted child views with no live copy (R14, NOT DONE); kits binding them fail.
- Codex sessions run danger-full-access (unchanged).

## 7. R14 items
| R14 # | item | now |
|---|---|---|
| 1 | over-admission | DONE (0 paused, cap on used threads) |
| 2 | same measurement by many lanes | MOSTLY DONE (arms stopped 01:32; 3.7 left) |
| 3 | column merge, family_hold | PARTLY (merge running; hold key NOT DONE) |
| 4 | HEAD die and lep0N owners | PARTLY (single owners named; HEAD-BLOCK idle) |
| 5 | widened plans | SUPERSEDED by 14-layer |
| 6 | M9 / layers estimates | PARTLY (still GRT only) |
| 7 | KV | PARTLY (one owner, 3 representatives; plan fork, SRAM hold, KVPC INDEX not seen done) |
| 8 | S81 leaf/svc/dsdv/serdes | PARTLY (dead owner names remain) |
| 9 | die level, reset/relay | PARTLY (owner exists; stand-ins remain) |
| 10 | count integrity | NOT DONE |
| 11 | governor mislabels | PARTLY |
| 12 | old jobs | NOT DONE |
| 13 | monitor loops | PARTLY (CODEX-R/AC, HEAD-DECKFIX stopped) |
| 14 | GAP rows | PARTLY |
| 15 | AUTO-CLOSE | DONE for closing (bfwing, serdes t1, etile t5 PASS); physloop NOT DONE |
| 16 | deletions / views | NOT DONE (39 views) |
| 17 | intel2 root, /dev/shm | NOT DONE (scratch2 improved) |
| 18 | Codex lanes | PARTLY (agents ended; jobs left) |
| 19 | rate | NOT IMPROVED |

## 8. Per-die outlook, stage 1 >= 90 % of open units by Dec 31 (ESTIMATE)
| die | open | need/day | seen this window | chance | what decides it |
|---|---|---|---|---|---|
| S81 | 331 (columns 195, leaf 74, svc 24, dsdv 20, serdes 10, other 8) | 13.4 | +3 backfill, 0 fresh | 10 % | column geometry decision + one seam proof; one routed svc / dsdv / serdes example; leaf replication |
| KV | 82 (pv 31, pc 24, hg/hgi 23, other 4) | 3.3 | 0 | 10 % | first routed 14-layer hg/pv block; one PC arm; stop the retry loop |
| QC | 14 | 0.6 | -1 | 60 % | cbn_q00 record, cbx_q10 route, sle_ctl own build |
| HEAD | 1 | 0.04 | 0 (W part routed) | 65 % | R routes; an owner attending |
| all | 428 | 17.3 | +2 net | under 5 % | batch credit from columns is the only large step |
Die-level routed export with real views and PG by Dec 31: HEAD 30 %, QC 15 %, KV 10 %, S81 5 % (no die detail route yet; 14-layer tile router not written).

## 9. Problem table
| # | problem | evidence | severity | existing owner |
|---|---|---|---|---|
| 1 | Fresh stage-1 units 0 in 3 h; need 17.3/day | sec 0, 1 | CRITICAL | COORD |
| 2 | 12 composed columns counted signed with signed_all_tiles 0, not fitting outline, no assembled db | TILE-COMPOSED-TIERS 00:41; COL-CREDIT 03:0x | CRITICAL | S81-COLUMNS (table), FLEET (counter) |
| 3 | Column geometry undecided (+306 mm2 vs spine redesign) while spines are routed | COL-CREDIT; DIE-ASSEMBLY 03:10 | CRITICAL | S81-COLUMNS + DIE-ASSEMBLY; COORD asks owner |
| 4 | Seam merge no result; GRT overflow 1127; 735 pins opened | COL-CREDIT 03:52 | HIGH | S81-COLUMNS |
| 5 | HEAD-BLOCK idle 2.4 h while its arms finish / misbehave; W routed part needs record and views | transcript 01:35; epyc10/13 logs | HIGH | HEAD-BLOCK |
| 6 | About 10 CODEX3-KVPC arms + other PC builds | docker ps 03:57 | HIGH | KV |
| 7 | KV 53/82 DEAD; hgi kit_rtl retried 11x with unchanged inputs | GAP-UNITS; PROGRESS-WATCH 03:36 | HIGH | KV (retry loop: FLEET) |
| 8 | Stale SRAM hold on KV PC | CODEX-G3 03:52 | HIGH | KV |
| 9 | HICHAIN 6 arms, new ones after stop order, no route in 20 h | docker ps; CODEX3-HICHAIN | HIGH | S81-BLOCKS / COORD |
| 10 | t74 worked by 4 parties (stage 2/3); 74 leaves unmoved | docker ps | HIGH | S81-BLOCKS; timing AUTO-CLOSE2 only |
| 11 | svc/dsdv/serdes: no routed example, dead table owners, staging bugs | STAGE1-TALLY; REPLICATION | HIGH | S81-BLOCKS |
| 12 | HEAD die proof on superseded M4-M9; no M10-M14 tile router | DIE-ASSEMBLY transcript 03:58 | HIGH | DIE-ASSEMBLY + STACK-TOOLS |
| 13 | 14-layer pad pattern provisional; no die plan models M13/M14; no routed 14-layer block | KV config.mk; DIE-ASSEMBLY | MEDIUM-HIGH | STACK-TOOLS + DIE-ASSEMBLY |
| 14 | family_hold s81-columns still configured | kit_wave.json | MEDIUM-HIGH | S81-COLUMNS / FLEET |
| 15 | h9_r1 26 types: routed in COL-CREDIT, 0 in tally | COL-CREDIT 00:57; REPLICATION 03:14 | MEDIUM | S81-COLUMNS |
| 16 | 59 signoff-only units; backfill result not applied | STAGE1-SUMMARY; ORPHANS 01:15 | MEDIUM | FLEET (tally owner) |
| 17 | phy__t1 export has no tally row; 9 wrong-outline records; slice_station builds | S81-DISPATCH 03:33; FLEET 03:25 | MEDIUM | FLEET; S81-BLOCKS |
| 18 | Owner names not in tables / watchers; routing to dead lanes; release tree 69 STALE | STAGE1-SUMMARY; BLOCKERS; SMELL / FAIL-ROUTE | MEDIUM | FLEET |
| 19 | Superseded M9 / widen arms running | docker ps | MEDIUM | S81-BLOCKS (svc_t4_m9), QC, HEAD-BLOCK |
| 20 | Spine duplicates; h9r0 resumes against overflow rule | docker ps; COL-CREDIT 03:52 | MEDIUM | S81-COLUMNS |
| 21 | Old / ownerless jobs (otc-2721853 43 h, XTAP 34 h, QCNODE, SERDES, SVC-ARRIVAL) | docker ps | MEDIUM | FLEET |
| 22 | Ended Codex lanes leave jobs and monitor loops; takeover session alive | ps; posts | MEDIUM | FLEET / COORD |
| 23 | Stage 2/3 jobs and in-build hold repair while stage 1 stalls | docker ps; HEAD h_x10 log | MEDIUM | HEAD-BLOCK, FLEET |
| 24 | 39 counted child views missing | VIEW-CANARY 02:17 | MEDIUM | FLEET |
| 25 | EARLYOOM-WATCH repeats the same victims; kill count unknown | EARLYOOM-WATCH.tsv | MEDIUM | FLEET |
| 26 | intel2 root 82 %, 99 GB /dev/shm; epyc9 swap full | df / free | MEDIUM | FLEET |
| 27 | Failed units; tools still probe terminated hosts | systemctl; UNIT-FAIL 03:25 | LOW-MEDIUM | FLEET |
| 28 | Watchers killed by grep; temporary holders expire about 07:10 onward | KV-GATES handover | MEDIUM | FLEET |

## 10. Not checked
AGIdock; per-tile current sign-off records behind the 12 composed columns (only the tier table); whether CODEX3-KVPC arms were formally adopted by KV; real earlyoom kills; HBM; full text of long watcher posts (tails and greps only).
