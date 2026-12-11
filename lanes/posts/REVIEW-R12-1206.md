# REVIEW-R12-1206 (Fable periodic review, READ-ONLY; evidence read 18:25-18:30 PST 12-06 by hub `date`)
Nothing built, launched, held, stopped, deleted or pushed; no sudo. This file is my only write.
Labels: EXTRACTED = I ran the command / read the file, table or process list myself. SAYS = lane post only, not reproduced. ESTIMATE = my arithmetic or projection. INFERRED = cause I did not prove.
Window: 09:40 -> 18:30. Claude was usage-limited 11:35-18:20 (brief); the Codex takeover session ran the push in that time and parked at 18:20.
Headline (EXTRACTED lanes/SIGN-RATE.tsv 18:05): 510 current / 643 any plan (R11: 509 / 640). In 9 h: +1 signed.
Fresh-lane names used below: HEAD, S81-COL, S81-LEAF-SVC, S81-SERDES-SEQHOST, QC, KV-ROUTE, KV-PLAN, COUNT-EXPORT, FLEET-TOOLS, MERGED-TOKEN.

## A. Problems, most severe first (evidence | severity | fresh lane)

1. VISUAL / GEOMETRY REVIEW IS A ROUTE GATE AGAIN (WRONG TRACK, rules 1, 9, 10; owner 11-28 "only sign-off-blocking defects block a build"). It came back during the takeover.
 - EXTRACTED autopilot/kit_wave.json (18:00): `review_before_route` required=true, all_items=true on s81 (403 items, event 33aebeb712), qwen_kvsys and qwen_compute. Top-level visual_gate is "signoff" and wait_visual false, so the wave text says one thing and the per-die key another; the effect of the per-die key in code: not read by me (INFERRED gate).
 - EXTRACTED posts 11:00-18:30: 10 "GEOM VERDICT" entries, 9 BAD + 1 ISSUES-ACCEPT; every BAD ends in "Hold" (LEAF-REG t31 and t44 18:10; SVC-ARRIVAL svc_rs t2 18:10; ...). Lane text: COL-PLAN2 13:42 "must be rendered and reviewed before dispatching further physical steps", 14:10 "Keep the column family hold"; QC-OWNER 12:00 "All are GRT only after visual review. DRT follows review"; S81-QUEUE 16:11 "GRT image review before detailed route"; SERDES-ECO-STG 14:30 "Fresh placement review required before route"; S81-OWN-BKSEL 17:17 "No route before the actual new placement review"; COL-DIEFRAME 11:53/12:02 "No route dispatch"; handoff 18:20 "No new route authorization", West RX "await native PNG".
 - The reasons given for BAD are capture distances (>405 / >580 um) and station deficits = timing/latency smells, i.e. stage 2.
 SEVERITY CRITICAL (it is why 9 h produced so few detailed routes). Lane: every fresh lane routes its placed kits now; FLEET-TOOLS sets review_before_route to report-only on the three dies.

2. STAGE-1 PROFILE IS NOT THE WAVE DEFAULT (R11 A3 PARTLY DONE). EXTRACTED kit_wave.json die_gen_env on s81, s81_head, qwen_compute, qwen_kvsys: OT_GRT_NONPORT_HOLD=1, OT_PREGRT_FF_HOLD_AUTO=-1, OT_TT_SETUP_REPAIR=both. EXTRACTED autopilot/kit_wave_stages.tsv: 0 rows with ROUTED, so the first-class ROUTED status (main 32c12e29d15, 10:53) has not fired once in 7.5 h. SAYS STAGE1-PROFILE (last agent text 10:53): automatic stage-2 spawn NOT landed; whether a sealed wave kit spools its stage-1 export UNVERIFIED; stage1_resume.py refuses kits generated before baaa7cd. SAYS KV-RESET: post-GRT hold repair (the NONPORT knob) took 15 h on hg-rs; OT_GRT_NONPORT_HOLD=0 "untested". COL-PLAN2 asked COORD at ~12:00 which row turns pre-GRT hold repair off; no answer in its post. SEVERITY HIGH. Lane: FLEET-TOOLS (make it the die default, answer COL-PLAN2, prove one wave kit to a spooled export).

3. DELETIONS STILL DESTROY INPUTS AND RESULTS (R11 A2/A10 NOT CLOSED).
 - EXTRACTED epyc10 18:29: unit oth-ubuntu-67247-1796547863 (the only flat full-column detail route; iteration 1, 28 violations at 10:07) is inactive; /srv/opentallas-scratch2/claude/{CODEX3-COLREP, COL-FULLROUTE-WATCH, TILES2/colroute_export} all absent; no post states its outcome after 12:36. INFERRED lost with its harvest chain.
 - SAYS VIEW-CANARY 17:17 (in QC-PUB): 41 counted child views have no live copy at any staged path (6 QC, 16 KV, 19 S81); kits that bind them fail INFRA-VIEW-MISSING.
 - SAYS FLEET-OPS-R 18:05: epyc8 ot-sweep cleared snap_s81_head at 17:13; HEAD count source read 0/13 pin tables at 17:35; restored 18:05.
 - EXTRACTED localhost rtx.log 18:25: 3 units PENDING-LOST "record kept, no retry": cbx_q10__cl94a12200_h, sle_hc0__..__pvcaa93304, dsfd_node_NNfu. cbx_q10__cl89936551_h failed every pull until 16:30. Of R11's 13 lost units: slw_fe, hd_ctl_n, hd_spn_end re-enqueued from autopilot/closed (SAYS EXPORT-RESCUE 11:05); ET tiles replaced by CODEX3-TILES exports (SAYS); etile__t5, bftile__t1, t48: not checked.
 - EXTRACTED epyc10 journal 18:13: ot-sweep "Permission denied" on root-owned trees (XTAP-HOLD, kit-fwdclk-sdc, kv-int-r4): undeletable without sudo.
 SEVERITY CRITICAL. Lane: FLEET-TOOLS (sweep must skip source snapshots and counted views); S81-COL states the fate of 67247; COUNT-EXPORT re-routes or writes off the 3 PENDING-LOST.

4. S81 COLUMNS (216): credit still 0. EXTRACTED kit_wave.json family_hold s81-columns lifted=false (the other five families lifted=true); ROUTED-TIER-RATE 18:05 signed_off_tile_composed=0 on every die. SAYS TILES2 (stamped 18:30, written before 18:24 = clock ahead): composition_check 1 of 192 qualifies (col_h10_r2 cl1f5d6c2a pvec003743); BF00/02/03/04 exported, router DRC 0; all remaining waits are spines; h9r2 spine FAILED GRT, h9r1 in DRT, spine n sign-off relaunching. SPINE-H10 L2/L3: watcher lines only, in 5_2 since 15:11. Gapped representative: placed 14:10, then held for review (item 1); handoff: "E8 2218972 DRT >=30% first iter". COL-DIEFRAME successor adds +249 programmed settle and is gated on reset reach = latency budget (rule 2). 24 flat h10 types: no route (item 3). SEVERITY HIGH. Lane: S81-COL (one owner; lift the family hold; get the one qualifying type into the counter with COUNT-EXPORT).

5. KV PV (31): NO DECISION, NO ROUTE (R11 A4 NOT DONE). SAYS PV-GROW 14:39: g10x3 / g10xB4 NOT-READY (2,087 colliding coordinate writes); DEPTH 32 arm "parked pending this shared fix"; PV-ELASTIC e2d bind admitted 11:54, no result posted in 6.5 h, last agent text 11:54; KV-DIEPLAN 17:45: PV v1n killed by earlyoom in synth; KV-PVFIX trunk ledger v3 never bound. R11 owner question D3 unanswered. SEVERITY HIGH. Lane: KV-PLAN.

6. KV ROUTES. First stage-1 results: CODEX3-KVPC 18:26 root_hold_clockcap12 exported, router DRC 56 (NOT 0), shorts 0, EXTRACTED TT -483.31 / FF internal -27.59 (SAYS; routed tier only); ECTLK q3 wide ROUTED, router 0, shorts 0, PG PASS, TT +265.41 (SAYS; record flow_tag=UNRESOLVED, release_qualified=false = paperwork holding credit, rule 7); repaired qkd_hr_cdc_ch 295c7f93 router 0, TT +38.20 / FF +5.10 (SAYS MERGED-DRC 15:48). HG: hg-rs and hg-rk2 have not started 5_2 (KV-RESET 18:06 UTC; no post since 10:06 PST = 8 h silent). ECTLK q1/q2 died DRT-0255; hub Wi killed by earlyoom. SEVERITY HIGH. Lane: KV-ROUTE.

7. HEAD. SAYS HEAD-DECKFIX2 18:11: strict stitch 137 of 775 cuts, 0 opens / 0 spacing / 0 shorts on the joined part, 638 cuts outstanding; rate 15 cuts per 28 min -> about 20 h more (ESTIMATE). R: CODEX3-HEADCLK first-pass EXTRACTED TT -381.72 / FF -184.92; local clock ck_b284 8 shorts in 3 pairs; HL11 R clock-first arm ended GRT-0116 (overflow 50,491 -> 60,196). H: no exported route. West w13: GRT overflow 0, "route chain live" (12:06, no later text). REPLICATION row still quotes R "on measured taps TT -186" = ESTIMATE (placement RC). HEAD-HL8 post: mtime 18:18 but newest agent text is 12-05. East RX: "formal same-ODB route binding refused" keeps a DRC0/short0/PG PASS combined ODB un-promoted (paperwork, rule 7; original stage-1 record stays). EXTRACTED: 18 failed codex3-headclk-* user units (epyc8 12, epyc9 2, epyc10 2, epyc13 2); two hd_lep0N_h containers on epyc9 (16 h, 12 h). SEVERITY HIGH. Lane: HEAD.

8. QC. SAYS QC-SEAMS 17:41: W4 BAD verdict then re-seat; regional cut 16/20 ODBs, 4 cutters killed by earlyoom, controller stopped; SC v2 and Q01 killed, "No duplicate ... under current worker pressure" (jobs not requeued = unattended, rule 10). QC-OWNER: five resumes "GRT only after visual review" (item 1). QC-INTEGRATOR: "promotion remains gated" on ISTPRICE/bind/latency (latency gate, rule 2). CODEX3-QCSEAM: W3 EXTRACTED TT +21.84 / FF +10.09, 12 of 2,193 tile route receipts. r002t landing sibling candidate waits for a "standard publication gate". QC-RESIDUE: no agent text since 12-05 (coll_core, sle_ctl, sle_fe, su_c ownerless). SEVERITY MEDIUM-HIGH. Lane: QC.

9. S81 LEAF / HICHAIN / SVC / DSDV / SERDES. Leaf: t31, t44 BAD-held; t74 clock-seat reroute in DRT iteration 0; frozen t74 EXTRACTED TT +8.49 / FF internal -208.93 (SAYS); t53, t60 reroutes live; hichain t3 in 5_2 pin access, t11/t69 in one-thread 5_1 PA. SVC: no type routed; CODEX3-SVCRT T2 DRT optimization 0 at 50% / 64,928 violations after 6.3 h; epyc13 unit 2831392 still in pre-GRT TIMING repair about 18 h (stage 2 inside a "route-first" arm); svc_rs t2 BAD-held; svc_lo no owner. DSDV-PG: auto-state lines only until 15:38, then nothing; pg3/pg4 in 4_1_cts for 9+ h = ghost lane (R11 A11 NOT DONE). SERDES: t13 m5 routed form NOT replicated to the 10 rows in 9 h (rule 10); t3/t15 killed by earlyoom at 3_3, held for placement review; t13 round 2 ended rc2 (earlyoom, 17,683 markers). Seqhost: stage-1 recheck rc3, short/PG helpers rc137, "no fresh Stage1 credit". PHY t1: GRT overflow 0, in DRT (ISSUES-ACCEPT). SEVERITY HIGH in volume. Lanes: S81-LEAF-SVC (takes DSDV), S81-SERDES-SEQHOST.

10. FLEET. EXTRACTED 18:26 load/96: epyc10 519, epyc13 313, epyc7 306, epyc8 279, epyc9 214; admits 0 GB on epyc7/8/13; epyc13 MemAvailable 30-53 GB with 11 waiters asking 896 GB; SwapFree 0 on 4 of 5. HOST-WATCH: epyc13 down 5-7 min at 17:28, 17:43, 18:24; epyc7 at 17:30. Posts 11:00-18:30: 8 entries name earlyoom kills, 10 name rc137 / Error 247 / 241 / rc143 (SAYS). About 208 of 407 ot-run clients carry --hosts (EXTRACTED pgrep, includes wrappers). One client BLOCKED 60 min: --dir on the root filesystem. Kill class owner: still NONE (R11 A6); R11 owner question D1 (rent hosts) unanswered. SEVERITY HIGH. Lane: FLEET-TOOLS; capacity = owner decision.

11. COUNT INTEGRITY.
 - Derivation (EXTRACTED SIGN-RATE 18:05): 510 = s81 72+49, head 5+26, qc 69+102, kv 83+10, hbm 90+4 (94 parked HBM -> 416 non-HBM). 643 = 510 + retired 122 (head 1, kv 15, qc 75, s81 31) + deferred 11 (head 4, kv 1, qc 6).
 - Deltas since R11 unattributed: kv cores 82 -> 83 at 16:05 (HOURLY-WRITEUP: "Record of delta not identified"; INFERRED repaired qkd_hr_cdc_ch); qc 68+103 -> 69+102; retired kv 14 -> 15; deferred qc 5 -> 6.
 - Tiers still not nested on 4 dies (EXTRACTED 18:05 signed_off / routed): qc 522 / 476, kv 153 / 117, head 199 / 182, hbm 104 / 100; s81 416 / 429 is now nested. Gap 245 -> 103 records; cause still unposted. routed_unverified 76 (s81 47, head 14, qc 11). SHORT-SCAN.tsv last written 11:31.
 - Known shorts: 12 short-bearing records (EXTRACTED SHORT-SCAN.tsv: QC 8, S81 3 slice_station t40/t42/t50, KV 1 cdc_ch historic 5,591); each name has a COUNT-REVOKED row. NOT verified: that no unit is credited only through one of them; slice_station t40/t42/t50 are in the s81 72 unless revoked by sha. 9 cbx_q10 records stay held.
 - No per-type stage-1 headline exists (rule 1 "report stage 1 first"): tile-composed 0 while TILES2 says 1 qualifies; private stage-1 exports (KVPC, ECTLK q3, cdc_ch, BF00-04, W3) are not in any type tally.
 SEVERITY MEDIUM for closure, HIGH for the report. Lane: COUNT-EXPORT.

12. STUCK / DUPLICATE / OWNERLESS JOBS (EXTRACTED docker ps 18:26).
 - epyc10 otc-2721853 (label TOOL-ORPATCH, 5_2 detail_route): 33 h (R11: 25 h), no lane; otc-73227 TOOL-ORPATCH 17 h; dpkit cbf_q00_s2 25 h, spread_wide_vb 22 h, slw_su_l1 x2 18 h, cbn_q11 17 h, leaf t60 15 h.
 - epyc8 slw_hc2__cla3497502__cl16607c7a: TWO route jobs of the same type, 26 h and 17 h (ot-jobs ...3149535 and ...539158) = duplicate; slw_hc3 18 h; cbn_q01 21 h.
 - epyc9 dpkit-KIT 25 h, otc x2 24 h, spread_clear_vb 19 h. epyc13 otc x2 18 h, dpkit-kit 17 h. epyc7: 16 QC wave kits 13-17 h.
 - hub (coordination-only): 3 dpkit containers 9-10 h + otc 23 h still running.
 - CODEX3-QCNODE: codex agent ended 12:19, post still auto-writes "live watch" with 11 parent recoveries on epyc9/10/13 and 3 ERROR: jobs with no agent. KVPC epyc10 72660 (R11: 6 h at 197k markers) still alive.
 - Cleared since R11: col_h10_r0_p1 3-day job, codex2-colrep-route.
 SEVERITY MEDIUM. Lane: FLEET-TOOLS (unit -> lane table); QC takes the QCNODE units and slw_hc2 duplicate.

13. COORDINATION TABLES ARE STALE. EXTRACTED: lanes/LIVE-LANES.tsv mtime 09:52 (hub unit class-track-livelanes.service FAILED): 8.5 h old, lists dead lanes live. REPLICATION.tsv (17:46) still in the old frame: W0-W3, lift evidence = timing / merged / signed pilot; rows cite "family_hold s81-leaf / kv-types" that are lifted; CAPACITY row says "every host is already over the 90% disk rule" next to measured 29-65% used. Root MILESTONES.md: no entry since the untimed P3 line. Hub failed units: physloop-enqueue, signed-store-ingest, ot-git-mirror, queue-view. PARK-STALE 118 rows. LI-IMPL-A (rule-2 implementation) last post 10:50. PARENT-HOLD-BUF still a 0-byte post (tool files sit untracked in the local checkout). SEVERITY MEDIUM. Lane: FLEET-TOOLS; MERGED-TOKEN takes LI-IMPL-A / pair TX.

14. LATENCY / RULE 3 TRACKS (R11 A5 NOT DONE; Codex rev11 #13). Pair link TX identity still missing (PAIR-ELASTIC 16:29); TOKEN "strict LAT receipt" needed before the compiler follower; SVC R3 "compiler adoption ROOT_GO_UNPROVEN"; QC "1922 latency PASS" as gate; multicycle proposed on SVC/hichain/PC data legs conflicts with rule 3 (not re-read today). SEVERITY MEDIUM. Lanes: MERGED-TOKEN, KV-PLAN.

15. DISK / SAFETY. EXTRACTED: hub root 82% (84 GB free), scratch2 50% (R11 A1 DONE); epyc7 30%, epyc8 49%, epyc9 29%, epyc10 45%, epyc13 65% scratch, epyc13 root 81%; localhost 81%, 701 GB free, no DISK HOLD since 07:00; but ~/signed-export-1114 is still 1.9 TB on localhost (rule 7: tiny records only; NOT DONE). rt/current 89e86166e414 and ot-heavy-reconcile bb170e02b339 identical on all 5 build hosts (R11 A9 DONE there; hub copy not checked). ot-run --status no longer lists epyc2 / intel1 (R11 A15 DONE). Passwordless sudo / shared key / firewall: unchanged, owner-accepted.

16. CODEX RACE. EXTRACTED localhost ps 18:26: 7 `codex exec` race lanes live (KVPC, HEADCLK, SVCRT, LEAFREP, COLHOLD, QCSEAM since 07:17; HICHAIN since 07:35), all logs written 18:27-18:28; rev12 reviewer started 18:25; takeover session pid 4053287 (since 11:35) still alive, parked. QCNODE_r2 ended 12:19, SERDES_r2 12:33. Usage-limit hits: 0 real in the 9 logs (matches are prompt text only); no "os error 28". Yield in 11 h: 1 new stage-1 export (KVPC, DRC 56), t3 hichain in 5_2, W3 timing; HEADCLK / SVCRT / COLHOLD no new export. Codex posts are receipt-heavy ("exact", "strict", "paid") and it is the source of the review holds in item 1. SEVERITY LOW (running), except item 1.

17. EVIDENCE LABELS. "MEASURED-tap" R -186 (HEAD-HL8, REPLICATION) = ESTIMATE. SVCRT -351.17 = ESTIMATE (placement RC; labelled so). TILES2 "1 of 192 qualifies" = static composition check, no seam route, not in the counter. KVPC "Stage 1 ROUTED" carries router DRC 56. ECTLK "Minimal SIGNED is provisional". Time stamps: TILES2 "18:30 PST" before 18:24; Codex posts mix UTC "2026-12-07T02:.." with PST lines.

## B. R11 items (Fable A1-A19, Codex rev11)
DONE: A1 hub disk; A15 terminated hosts; A9 tool skew on build hosts; col 3-day job.
PARTLY: A2 (3 units rescued, 3 written off, new losses today); A3 (tool exists, not default, review gate added); A7 (BF tiles exported, 1/192 qualifies, credit 0, family held); A8 (tier gap 245 -> 103; deltas unattributed); A11 (KVPC export, t3 in 5_2); A12; A13.
NOT DONE: A4 PV decision; A5 latency-insensitive implementations; A6 kill class + capacity; A10 lean sealed trees (41 views missing, snapshot swept); A14 LIVE-LANES; A18 REPLICATION frame; owner questions D1-D3; serdes t13 replication; DSDV owner; svc_lo owner.
Codex rev11 not acted on: #2 publish route-capable column rows without a visual gate; #3 one corrected KV bind; #5 tile parent credit; #10 physical PG defects (QC PHY VDDPHY grid, HGI MX power, COL3 PG omission: not re-checked by me); #13 multicycle vs rule 3; per-type stage-1 tally; exact +1 diffs.

## C. Stage-1 outlook for Dec 31 (ALL ESTIMATE; 25 days left)
| class | types | stage-1 today | chance >=90% of class by Dec 31 |
|---|---|---|---|
| S81 columns via tiles | 192 | 1 qualifies statically, credit 0 | 55% (spines pace it) |
| S81 flat h10 | 24 | 0, flat route gone | 20% |
| S81 leaf + hichain | 80 | t74 | 30% |
| S81 svc | 24 | 0 | 20% |
| S81 serdes | 10 | t13 m5 | 60% |
| S81 dsdv + misc | ~23 | NH t1 | 35% |
| KV pc | 24 | 1 (DRC 56) | 55% |
| KV hg/hgi | 23 | 0 | 25% |
| KV pv | 31 | 0 | 10% |
| KV hub/sys | 6 | ectlk q3, cdc_ch, ahub | 45% |
| QC | 25 | most | 70% |
| HEAD | 1 | 0 (stitch 137/775) | 40% |
All four dies: under 10%. Biggest levers: remove the review gate (item 1), stage-1 default (item 2), stop sweeps eating inputs (item 3).

## D. Questions for the owner
1. Capacity (repeat of R11 D1): rent 3-4 more hosts for 25 days? Recommend yes.
2. PV (repeat of R11 D3): DEPTH 32 + coarse early launch, outline grown 10x in one step? Recommend yes.

## E. Not checked
AGIdock; code path of review_before_route; whether the 12 short-bearing records still carry any credited unit; fate of etile__t5 / bftile__t1 / t48 exports; hub ot-heavy-reconcile sha; noprog kills; Claude-lane model census; rev12 Codex review (started 18:25).
