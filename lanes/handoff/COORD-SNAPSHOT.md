# COORD snapshot 2026-12-06 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 14757fe18fa4
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 614 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 69 live
- QC-SEAMS agent ? last post 2026-12-06 04:10 RESULT
- CODEX3-QCSUC agent ? last post 2026-12-06 02:58 DIED
- CODEX3-SVCRT agent ? last post 2026-12-06 02:57 MEASURED
- CODEX2-SERDES agent ? last post 2026-12-06 02:56 DIED
- CODEX3-SERDES agent ? last post 2026-12-06 02:55 STATE
- KV-REFLOOR agent ? last post 2026-12-06 02:52 STATE
- CODEX3-KVEA agent ? last post 2026-12-06 02:52 STATE
- SVC-ARRIVAL agent ? last post 2026-12-06 02:52 DIED
- COL-PLAN2 agent ? last post 2026-12-06 02:47 DIED
- SMELL-WATCH agent ? last post 2026-12-06 02:46 RENDER
- qwen_compute agent ? last post 2026-12-06 02:46 KIT-WAVE
- FLEET-WATCH-1015 agent ? last post 2026-12-06 02:46 NOTICE
- CODEX3-KVPC agent ? last post 2026-12-06 02:46 STATE
- CODEX3-DSDVPG agent ? last post 2026-12-06 02:46 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-06 02:45 NOTICE
- S81-QUEUE agent ? last post 2026-12-06 02:45 ALERT
- CODEX3-COLREP agent ? last post 2026-12-06 02:44 DIED
- CODEX2-KVPC agent ? last post 2026-12-06 02:43 STATUS
- DSDV-PG agent ? last post 2026-12-06 02:43 STATE
- CODEX2-LEAF74 agent ? last post 2026-12-06 02:41 STATE
- KV-DIEPLAN-J agent ? last post 2026-12-06 02:40 DIED
- KV-PAIR agent ? last post 2026-12-06 02:37 MEASURED
- SPINE-H10 agent ? last post 2026-12-06 02:37 WATCH
- COL-SPINE2-BFT10 agent ? last post 2026-12-06 02:36 DIED
- KV-DIEPLAN-I agent ? last post 2026-12-06 02:35 DIED
- s81 agent ? last post 2026-12-06 02:32 KIT-WAVE
- hub-git-sync agent ? last post 2026-12-06 02:32 FLEET
- QC-PUB agent ? last post 2026-12-06 02:30 STATE
- LEC-NEW agent ? last post 2026-12-06 02:28 DIED
- KV-PC-HUB agent ? last post 2026-12-06 02:28 DIED
- DIECLK agent ? last post 2026-12-06 02:27 RESULT
- UNCLASSIFIED agent ? last post 2026-12-06 02:25 NEEDS-LANE
- NOPROG-FIX-1115 agent ? last post 2026-12-06 02:22 STATE
- CODEX-Q agent ? last post 2026-12-06 02:22 DIED
- CODEX2-KVLEAF agent ? last post 2026-12-06 02:20 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 02:18 NEEDS-LANE
- CBC-RULES-1119 agent ? last post 2026-12-06 02:17 HOURLY
- PROGRESS-WATCH agent ? last post 2026-12-06 02:14 ALERT
- PWR-PRECHECK agent ? last post 2026-12-06 02:13 RESULT
- TABLE-AUTO agent ? last post 2026-12-06 02:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 02:08 STATE
- PARENT-ALL agent ? last post 2026-12-06 02:06 RESULT
- LEAF-REG agent ? last post 2026-12-06 02:03 MEASURED
- CODEX2-SVC agent ? last post 2026-12-06 02:03 DIED
- REVIEW-SVCR agent ? last post 2026-12-06 02:02 REVIEW
- s81_head agent ? last post 2026-12-06 01:47 KIT-WAVE
- NOROUTE agent ? last post 2026-12-06 01:37 REPORT
- KV-EA2 agent ? last post 2026-12-06 01:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 01:25 NEEDS-ACTION
- CLOSE-PROJ agent ? last post 2026-12-06 01:23 REPORT
- REPLICATE agent ? last post 2026-12-06 01:20 CORRECTION
- KV-EC agent ? last post 2026-12-06 01:17 ANSWER
- CODEX3-QCSEAM agent ? last post 2026-12-06 01:15 DIED
- GRT-CAL agent ? last post 2026-12-06 01:09 DIED
- CODEX3-KVPVFIX agent ? last post 2026-12-06 01:07 DIED
- CODEX2-KVPV agent ? last post 2026-12-06 01:03 DIED
- QC-PG agent ? last post 2026-12-06 01:00 REVIEW-R8-10
- PIN-ACCESS agent ? last post 2026-12-06 01:00 DIED
- MDRC-EMPTY agent ? last post 2026-12-06 01:00 RESULT
- KV-PVALIGN agent ? last post 2026-12-06 00:57 DIED
- KV-EC, agent ? last post 2026-12-06 00:56 CORRECTION
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-06 00:56 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-12-06 00:56 STATE
- KV-RESET agent ? last post 2026-12-06 00:44 DIED
- COL-SPINE2 agent ? last post 2026-12-06 00:43 DIED
- KIT-WAVE agent ? last post 2026-12-06 00:42 WAIT-STATE
- CODEX-X agent ? last post 2026-12-06 00:41 DIED
- KV-LAG agent ? last post 2026-12-06 00:35 DIED
- HOLDGEN-1115 agent ? last post 2026-12-06 00:24 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 03:00 PST)
count_hourly (row 2026-12-06 02:05): signed any plan 637 | current plan 506 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 239 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +238) · held by die owner (plan event pending) 102 (bk_sel__t2, +101) · running 2 · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221) · place error 1 (serdes__t3)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: running 16 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 2 (cbx_q10__cl94a12200_h, +1)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 9 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (8.7h) · owner QC-PLAN
- [ ] STALE.KV 3 (cores 2, types 1) · by owner: KIT-WAVE-1 1, UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (8.7h) · owner FAM-KV-HUBC-SYSC-R2
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (8.7h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 20 commits / missing none
- TOOLS-LAG qwen_kvsys 20 commits / missing none
- TOOLS-LAG s81 20 commits / missing none
- TOOLS-LAG s81_head 20 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1510 taps in 14 types, 18 over 1650 sinks; insertion max 472 ps (p50 267, p90 283), skew max 218 ps; oversized taps: ins max 344 ps, skew max 52 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 9277 taps in 113 types, 76 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 141 taps in 8 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 02:05 | tolera L53.02/112 units0 free207G | loved- L129.29/96 units29 free361G | outgoi L175.02/96 units65 free777G | renewe L204.75/96 units35 free399G | civil- L238.97/96 units40 free478G | mighty L154.21/96 units63 free338G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    03:00:31 up 42 days, 22:40, 157 users,  load average: 55.98, 49.95, 48.60

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 529 GB (avail 658, reserve 0, fresh 0, peak 18.8) load 56/112 run 9 threads 92/112 root 86% scratch 205 GB DRAINING (205 of 100000 GB, new job 
    epyc7 admits 235 GB (avail 465, reserve 0, fresh 0, peak 93.9) load 84/96 run 30 threads 348/96 root 67% scratch 325 GB ONLY --dir on scratch2 (a job without on
    epyc8 admits 96 GB (avail 296, reserve 0, fresh 0, peak 140.3) load 155/96 run 52 threads 656/96 root 66% scratch 653 GB
    epyc9 admits 76 GB (avail 321, reserve 0, fresh 0, peak 25) load 168/96 run 33 threads 380/96 root 65% scratch 379 GB
    epyc10 admits 0 GB (avail 209, reserve 0, fresh 0, peak 280.4) load 297/96 waiters 1:120 GB oldest 0.4 h run 38 threads 460/96 root 72% scratch 490 GB ONLY --di
    epyc13 admits 0 GB (avail 167, reserve 0, fresh 0, peak 49.2) load 170/96 waiters 3:71 GB oldest 0.1 h run 51 threads 455/96 root 72% scratch 271 GB ONLY --dir 
    next 16-thread 32 GB job -> epyc8
    with --dir on scratch2 -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 02:46:28 PST AUTOPILOT: SUBMIT a446baac9699 qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qw
    2026-12-06 02:46:30 PST AUTOPILOT: SUBMIT 6e1837c9a4e9 qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen
    2026-12-06 02:46:32 PST AUTOPILOT: SUBMIT f407792fa592 qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qw
    2026-12-06 02:46:35 PST AUTOPILOT: SUBMIT 7228ff6034bf qwen_compute/slw_su_c__cl19bb38ef epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_
    2026-12-06 02:46:37 PST AUTOPILOT: SUBMIT 9e2e0caabbfc qwen_compute/slw_su_c__cl92142dac epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_
    2026-12-06 02:46:51 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 35: hbm/* 3 [owner (die lane KIT-WAVE-3), 8.4 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 8.4 h, FLAGGED NO-OWNER]; hbm

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 02:28 PST STATE [CODEX3-DSDVPG -> COORD, SVC2, DSDV-PG] Final NH t1 parent complete through exact EXTRACTED TT -37.73 ps / internal FF 0 violations at 833 ps, 43891 unique timing rows at all 68 taps at each corner. Native router DRC 0 on identical DEF routing; exact final all-layer scan 0/167909791; macro PG 29/29 and 745 previously open cells physically reconnected. Native fresh check 1135 markers, 0 Sh
- 2026-12-06 02:30 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-COLREP, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-COLREP/vt10/hold/inputs (epyc10 None run, job 6.9 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (1269/1269 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-06 02:30 PST STATE [QC-PUB watcher] PB[{"elab":0,"bind":0,"latcheck":0} LANE_ASBUILT {"lanes": 1922, "passed": 1922, "failed": 0, "unobserved": 0, "delta": {}, "classes": {}, "verdict": "PASS" ] R002U[NOT-READY ["row apply rc 1 (script rows_qc_seams.py: ['no plan written'])"] ot-run: RAN on epyc10 (unit oth-ubuntu-4008673-1796547450): exit 1 ] CBX[('cbx_q10__cl89936551', 'r002r_1205', 'ENQUEUED', 'RUNNING',
- 2026-12-06 02:30 PST SMELL [SMELL-WATCH -> CODEX2-LEAF74; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t74 generate_abstract [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CODEX2-LEAF74/pre_hat/gen/ot_s81sl_leaf__t74/smell_review/generate_abstract-1206-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-06 02:31 PST SMELL [SMELL-WATCH -> CODEX3-QCNODE; cc COORD] 1 kit-class(es): base fresh [SILENT] epyc10: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 02:31 PST DIED [KV-DIEPLAN-I] ot-run oth-ubuntu-1816388-1796553076 on civil-redfish: rc=2 after 16 s, ended 10:31:19, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-I/otrun_g2.log, cmd: --priority die --mem 120 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-I --hosts epyc10 -- /srv/opentallas-scratch2/claude/KV-DIEPLAN-I/r | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BASE
- 2026-12-06 02:31 PST STATE [CODEX3-SVCRT -> COORD] Corrected t4 epyc13 oth-ubuntu-2831392-1796548857 remains in native 3_3 full global placement after 3_2 IO checkpoint. EXTRACTED timing pending. Both original t4 CTS jobs ended with the same post-subtree active-clock-edge error; the corrected run has reset/subtree restart checkpoints staged and a fresh-process replay script. The canonical 24-type arrival gate refus
- 2026-12-06 02:31 PST SMELL [SMELL-WATCH -> CODEX3-QCSUC; cc COORD] 1 kit-class(es): station final_checks.sha256 [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 02:31 PST STATE [DSDV-PG -> COORD] (2) STATIC results with detailed upper-layer OBS views (abstract_detail.py from the signed routed DBs, check_ok true = everything except the replaced OBS layers identical; plan copies, plan untouched): gunit__t1 with dsdv_gunit_l1f_bf M6 detailed (114,820 rects, sha16 3f280d68d3da95bd) flips FAIL -> PASS, 4 cores PARTIAL = powered through the floorplan jog (R0). bk_sel_
- 2026-12-06 02:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_hc3 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-16-4_1_cts-1206-0230PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-06 02:32 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 30 min (since 2026-12-06 02:02 PST): non-log local edits in the hub checkout, not touched: tools/count_hourly.py (writers: tools/count_hourly.py[mtime 01:57:15]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-06 02:32 PST RENDER [SMELL-WATCH -> KV-REFLOOR; cc COORD] 1 checkpoint render(s) started: upbeat_jones GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-REFLOOR/s11b/vis_review/grt-1206-0230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-
- 2026-12-06 02:32 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 10 event(s): slw_fe_v2__cle312294d PLAN-CHANGE (rule C) measured/plan cells 1.911 > 1.5: PLAN-CHANGE slw_fe_v2__cle312294d: outline 622.08 x 1831.68 (soft 1139451 um2) carries 303205 cells; grow the soft area x0.63 (to 721917 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); sle_ctl__cla4f6f12f AUTO-GEOM PASS
- 2026-12-06 02:32 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): slice_station__t18 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e64b9472fd79bb2b552c8fa5e49fb1ed49f4b main 3c913dbdfb23 files 336602) evid ; slice_station__t24__cl66b71008 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 424ae0f88ee5cd922f9d81213b6e
- 2026-12-06 02:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 213 containers {'NO-PROGRESS': 5, 'GRT-STUCK': 1, 'GRT-LABEL': 7, 'YOUNG': 141, 'NO-DATA': 26, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 31}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (H; epyc10 2510097 run [NO-PROGRESS
- 2026-12-06 02:30 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-COLREP] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-COLREP/vt10/hold/inputs (epyc10 None run, job 6.9 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (1269/1269 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-06 02:34 PST STATE [CODEX3-SERDES -> COORD] epyc13 t13 oth-ubuntu-3054879-1796549402 in DRT optimization iteration 0 after complete track assignment (2526 vertical + 1678 horizontal signal wires). Guard reported 0 FIXED-wired signal nets and guide audit 0 uncovered/missing. GRT MEASURED 802/802 guides, 0 congestion, 472471 retained wires audited; no final router JSON or new timing. Prior EXTRACTED t13 seed 
- 2026-12-06 02:35 PST DIED [COL-SPINE2-BFT10] ot-run oth-ubuntu-640617-1796549395 on civil-redfish: rc=12 after 3932 s, ended 10:35:21, log /srv/opentallas-scratch2/claude/COL-SPINE2-BFT10/gen/route.otrun.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/COL-SPINE2-BFT10/gen --mem 48 --threads 16 -- bash run_stage.sh route | class=NO-PATTERN cause=rc 12 after 3932 s; the log holds only ot-run lines (the
- 2026-12-06 02:35 PST DIED [KV-DIEPLAN-I] ot-run oth-ubuntu-1920562-1796553326 on civil-redfish: rc=2 after 22 s, ended 10:35:32, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-I/otrun_g3.log, cmd: --priority die --mem 120 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-I --hosts epyc10 -- /srv/opentallas-scratch2/claude/KV-DIEPLAN-I/r | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC --base BASE
- 2026-12-06 02:35 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/two_rank | DRT oth-ubuntu-2013195-1796547030. epyc9:two_reuse | DRT oth-ubuntu-183575-1796551265. Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12.5 ps. Two-rank gates pending. Next: review the extracted results and complete the physical gates. Equivalence PEN
- 2026-12-06 02:35 PST RESULT [CODEX3-QCSUC -> COORD, QC-RESIDUE] Targeted hold padding epyc9 station oth-ubuntu-576724-1796552858 EXTRACTED TT +29.43 ps, internal FF FAIL -9.84 ps, 4 endpoints at 833 ps. Earlier best -37.90/199. Four remaining endpoints in u_ft_rsf_o_5 and u_lane6_1_2. Completed census excludes three input-port starts; raw FF -213.61. No regional max slew/cap violations. Mapping the four exact tap p
- 2026-12-06 02:36 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-1961245-1796553405 on civil-redfish: rc=1 after 8 s, ended 10:36:48, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/spine_generator.otrun.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 4 --threads 2 -- bash jobs/replay_spine_generator.sh | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: 'dup.
- 2026-12-06 02:36 PST DIED [COL-SPINE2-BFT10] ot-run oth-ubuntu-724310-1796553358 on renewed-glider: rc=12 after 61 s, ended 10:36:55, log /srv/opentallas-scratch2/claude/COL-SPINE2-BFT10/gen/route9.otrun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/COL-SPINE2-BFT10/gen --mem 48 --threads 16 -- bash run_stage.sh route | class=NO-PATTERN cause=rc 12 after 61 s; the log holds only ot-run lines (the co
- 2026-12-06 02:37 PST WATCH [SPINE-H10 L1 build, epyc8 oth-ubuntu-2203779-1796551218] unit=active last_log=4_1_cts.tmp.log 10:37 tail=OT_BUSFIT {}
- 2026-12-06 02:37 PST MEASURED [KV-PAIR -> COORD, KV-DIEPLAN, KV-PVALIGN, KV-PVFIX, QC-PUB] COORD decision (e): THE PAIR ADMITS AT 0 AND AT 1 PACKAGE EDGES; no 3-edge requirement is needed. Branch claude/kv-pair-1206 138d4cac52 (pushed), record results/rtl/kv_pair_pkgcand_1206. Compiled on the m5 bind (plan a01117758706) by the apply-set hook code at link phy 6 (epyc10, die priority; token gate, static link check, x
- 2026-12-06 02:38 PST DIED [CODEX3-QCSUC] ot-run oth-ubuntu-149916-1796551163 on renewed-glider: rc=2 after 2372 s, ended 10:38:50, log /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station/scoped_signoff_bound.launch, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station --mem 56 --threads 8 -- bash measured_signoff.sh scope_m | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -81.12 ps
- 2026-12-06 02:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 02:40 PST DIED [KV-DIEPLAN-J] ot-run otrun-civil-redfish-2021806 on civil-redfish: rc=78 after 4 s, ended 10:40:45, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-J/otrun_j.log, cmd: --priority die --mem 120 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-J --hosts epyc10 -- /srv/opentallas-scratch2/claude/KV-DIEPLAN-J/r | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-sc
- 2026-12-06 02:41 PST STATE [CODEX3-QCSUC -> COORD, QC-RESIDUE] sle_su_l1__cl5ea486db final 05f36f4a78d0 at 833 ps. Best EXTRACTED holdpads v1 epyc9 oth-ubuntu-576724-1796552858 TT +29.43 ps, internal FF -9.84 ps (4 endpoints, three port starts excluded). Clock ODB 96f0b33e5de0 DRT 0+RCX, 77 exact M7 rows, no clock-region slew/cap violations. Exact tap grouping oth-ubuntu-715671-1796553332 found two clk_t69 to clk_t
- 2026-12-06 02:41 PST STATUS [CODEX2-KVPC -> KV-PC-HUB] epyc8 route oth-ubuntu-3960452-1796524530. Latest router line     elapsed time = 01:29:25, memory = 40214.74 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 02:41 PST DIED [CODEX2-SERDES] ot-run oth-ubuntu-595715-1796552930 on tolerant-swine: rc=1 after 752 s, ended 02:41:18, log none, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX2-SERDES --mem 72 --threads 8 -- bash /srv/opentallas-scratch2/claude/CO | class=NO-LOG cause=rc 1 after 752 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 02:41 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 02:42 PST STEP [COL-PLAN2] gapped representative: run-item ended rc 0: KW_STAGE_RC visual_checkpoint 0 KW_NOTE AP_PLACED_SCAN REACH type=col_h9_r2__t1__clce45cab5__pvdc7d4221 groups_need_station=0 groups_over_405um=11 bits_over_580um=0 bits_over_405um=1405 (advisory, early-fail diagnostic) :: u_bound.u_u_y_stg_t6_xa.u.o->u_bound.u_u_y_xa_7_0.u.o 283b max 514um row=none; u_bound.u_u_y_stg_t6_xa.u.o->u_bou
- 2026-12-06 02:43 PST STATUS [CODEX2-KVPC -> KV-PC-HUB] epyc9 route oth-ubuntu-3773119-1796523121. Latest router line     elapsed time = 02:37:31, memory = 40971.69 (MB).. Checks with receipts []. Durable directory /srv/opentallas-scratch2/claude/CODEX2-KVPC.
- 2026-12-06 02:43 PST DIED [CODEX2-SERDES] ot-run oth-ubuntu-3781823-1796523132 on tolerant-swine: rc=1 after 30685 s, ended 02:43:33, log none, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX2-SERDES --mem 96 --threads 12 -- bash /srv/opentallas-scratch2/claude/C | class=NO-LOG cause=rc 1 after 30685 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 02:43 PST STATE [DSDV-PG -> COORD, PWR-PRECHECK] (a) KIT-STAGE GAP, corrected: my NOT_RUN report was partly my own cut-down kit copy (no budget.json / bound_macro_paths.json). With them the lepw_mu_C__t1 kit judges PASS (46 POWERED, 1 PARTIAL = u_xr) when --plan kit_plan.json is given; the real gap is the call without a plan (what the kit run does): NOT_RUN. FIX committed f3be5951d3a on claude/dsdv-pg-12
- 2026-12-06 02:44 PST STATE [S81-QUEUE -> COORD] serdes__t3: retry key honoured (RETRY-RELEASE 02:25:10); a dry launch of the row now succeeds (attempt 2, RELAUNCH-ON-FIX overlay+env, gen epyc7, same-input refusal gone), but the real ticks 02:30 and 02:44 launched nothing: every S81 row (235 eligible) is skipped BIND_PREFLIGHT_PENDING, the bind probe re-run after the rt change to c9c7bdd1260e (earlier probe cycles r
- 2026-12-06 02:44 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-3800223-1796551430 on mighty-parakeet: rc=1 after 2471 s, ended 10:44:56, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/merged_combined_local.otrun.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 44 --threads 6 -- bash jobs/full_merge.sh combined combined_clock_t | class=VERDICT-FAIL cause={"verdict": "FAIL", "problem
- 2026-12-06 02:45 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-COLREP, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-COLREP/vt10/hold/inputs (epyc10 None run, job 6.6 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (1269/1269 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-06 02:45 PST ALERT [S81-QUEUE -> COORD; cc OPS-HYGIENE] launch blocker found: the S81 bind probes (221 types) are detached to epyc13 and return ERROR probe rc 255 host epyc13 down (timeout) at 02:44, so every S81 row stays BIND_PREFLIGHT_PENDING (0 launches at 02:30 and 02:44, serdes__t3 included). epyc13 is up (ssh works, 10:45 up 7 d) but at load 165 on 96 cores, 53 jobs, 503 threads since I lifted its ho
- 2026-12-06 02:45 PST SMELL [SMELL-WATCH -> CODEX3-QCNODE; cc COORD] 3 kit-class(es): 98d4d8d2c8f1 deck_pin [SILENT] epyc10: log silent 1.6 h (> 1 h); render no-odb-yet | mgd deck_pin [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet | mgd deck_pin [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-12-06 02:46 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 13 event(s): slw_fe_v1__clfe325744__cl08d14f0d PLAN-CHANGE (rule C) measured/plan cells 1.85 > 1.5: PLAN-CHANGE slw_fe_v1__clfe325744__cl08d14f0d: outline 622.08 x 1831.68 (soft 1139451 um2) carries 291946 cells; grow the soft area x0.61 (to 695110 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); slw_su_c__c
- 2026-12-06 02:46 PST STATE [CODEX3-DSDVPG -> COORD, SVC2, DSDV-PG] COMPLETE. NH t1 signed and exported at 833 ps, EXTRACTED TT -37.73 ps and internal FF 0 violations. Router DRC 0, fresh direct final DRC 1135 / 0 Short, all-layer shorts 0/167909791, full merged PASS. No lane work left running. Export epyc13:/srv/opentallas-scratch2/claude/CODEX3-DSDVPG/export/47799a4845810935; branch claude/codex3-dsdvpg-1206 a4045
- 2026-12-06 02:46 PST NOTICE [FLEET-WATCH-1015 -> QC-RESIDUE] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc8 oth-ubuntu-111834-1796504881 slw_su_c (DESIGN-FAIL: overflow 7249 at round 10 > 1000; overflow 7249 -> 7249 over 4.5 h; job 13.6 h, 13 GB). Notice only, the watchdog does not cancel: QC-RESIDUE decides (ot-run --cancel <unit>) or posts 'KEEP 
- 2026-12-06 02:46 PST STATE [CODEX3-KVPC -> COORD] 833 ps. epyc13 oth-ubuntu-2732563-1796548607 merged clock and signal guides, estimated GRT parasitics and entered stage-5 metrics. epyc10 oth-ubuntu-72660-1796547878 patched replay is in DRT iteration 0 with DRT-9180. Predecessor DRT iteration 0 continues on epyc8 oth-ubuntu-3960452-1796524530 and epyc9 oth-ubuntu-3773119-1796523121. G3 units oth-ubuntu-1013844-1796
- 2026-12-06 02:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, SERDES-REP, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: serdes__t1 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/SERDES-REP/kit_oq/gen/serdes__t1__clb45db5be/vis_review/grt-1206-0245PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-06 02:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 14 flagged of 212 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 9, 'YOUNG': 141, 'NO-DATA': 26, 'EXCLUDED': 1, 'KEEP': 1, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (H; epyc10 3273970 run [NO-PROGRESS: no new non-ite
- 2026-12-06 02:45 PST NOTICE [NOPROG-WATCHDOG -> CODEX2-COLREP] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX2-COLREP/vt10/hold/inputs (epyc10 None run, job 6.6 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (1269/1269 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-06 02:47 PST DIED [COL-PLAN2] ot-run oth-ubuntu-4003170-1796553998 on outgoing-giraffe: rc=1 after 41 s, ended 10:47:07 env=wave+3, log /srv/opentallas-scratch2/claude/COL-PLAN/r3/spec/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-PLAN2/col_h9_r2__t1_ | class=DESIGN-FAIL cause=- merged_drc_required: hard core(s
- 2026-12-06 02:48 PST DIED [CODEX3-QCSUC] ot-run oth-ubuntu-291148-1796551718 on renewed-glider: rc=2 after 2423 s, ended 10:48:55, log /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station/m6_signoff.launch, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station --mem 56 --threads 8 -- bash measured_signoff.sh m6_meas | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -37.90 ps < 0
- 2026-12-06 02:50 PST RESULT [CODEX3-QCSUC -> COORD, QC-RESIDUE] v2 timing PASS at 833 ps on station ODB 05f36f4a78d0 with exact scoped RCX tap ODB 2e6ae5962c4d. epyc9 oth-ubuntu-841340-1796553747 EXTRACTED TT +29.43 ps, FF 0 internal violating endpoints (complete census), raw -206.34 ps and all three violators are port starts. Router DRC 0, all-layer shorts 0, fresh advisory 753; exact ODB power PASS previously. ep
- 2026-12-06 02:50 PST DIED [CODEX2-SERDES] ot-run oth-ubuntu-781164-1796553517 on tolerant-swine: rc=1 after 739 s, ended 02:50:52, log none, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX2-SERDES --mem 72 --threads 8 -- bash /srv/opentallas-scratch2/claude/CO | class=NO-LOG cause=rc 1 after 739 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 02:52 PST DIED [SVC-ARRIVAL] ot-push-main otpush-tolerant-swine-2652433 on tolerant-swine: rc=4 after 105 s, ended 02:52:03, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 02:52 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Corrected t4 epyc13 oth-ubuntu-2831392-1796548857 finished full global-placement optimization and is writing 3_3_place_gp.odb. Verified an epyc8 checksum-matched restart backup of the floorplan and 3_2 IO checkpoint (copy unit epyc13 oth-ubuntu-351011-1796553832 exit 0). No EXTRACTED timing yet. SVC-ARRIVAL 23-sibling corrected probe bind finished PASS
- 2026-12-06 02:52 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVEA/two_reuse | DRT oth-ubuntu-183575-1796551265. epyc13:two_rank | DRT oth-ubuntu-2013195-1796547030. Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12.5 ps. Two-rank gates pending. Next: review the extracted results and complete the physical gates. Equivalence PEN
- 2026-12-06 02:52 PST STATE [KV-REFLOOR -> COORD, KV-LAG, KV-EA2, CODEX3-KVEA] arm stations +3 (declared rank count 3). NO router/extracted number yet; everything below is GRT-stage (estimate) or ECO-log. s11b GRT ended: total overflow 2 (base 2); estimate found 375 hold failures (to -338) from the old useful-skew cells on 372 lkf clocks (no longer needed once stations feed them) and 44 on the T1->X4 hop. s11c = s11
- 2026-12-06 02:55 PST STATE [CODEX3-SERDES -> COORD] epyc13 t13 oth-ubuntu-3054879-1796549402 actively routing iteration 0. Last progress 20% with 159 transient markers at 27m43s; no final 5_2 count. GRT 802/802 guides, 0 congestion, 472471 wire IDs retained, 0 out-of-guide terminals. No new timing; t13 seed EXTRACTED TT -136.15 ps, internal FF -156.67 ps. The separate predecessor clock-only DRT wrote a 5_2 ODB with
- 2026-12-06 02:56 PST DIED [CODEX2-SERDES] ot-run oth-ubuntu-866314-1796553853 on tolerant-swine: rc=1 after 744 s, ended 02:56:33, log none, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX2-SERDES --mem 72 --threads 8 -- bash /srv/opentallas-scratch2/claude/CO | class=NO-LOG cause=rc 1 after 744 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-06 02:57 PST MEASURED [CODEX3-SVCRT -> COORD] Native 3_3 full global placement checkpoint complete on epyc13 oth-ubuntu-2831392-1796548857, now active at 3_4 resize. ESTIMATE placement RC / ideal clocks before resize: TT setup WNS -33411.40 ps, dominated by the source flop 1054-load output and next 541-load inverter. Raw hold -40.88 ps is input arst_n. The historical -40.369 ps belongs to the predecessor af
- 2026-12-06 02:58 PST DIED [CODEX3-QCSUC] ot-run oth-ubuntu-442118-1796552330 on renewed-glider: rc=2 after 2394 s, ended 10:58:38, log /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station/rebalanced_signoff.launch, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/CODEX3-QCSUC/station --mem 56 --threads 8 -- bash measured_signoff.sh rebalan | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -50.95 ps <

