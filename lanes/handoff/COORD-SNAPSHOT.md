# COORD snapshot 2026-12-06 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 87852ad73f28
- 2026-12-05 04:08 PST MERGED [MERGE-QUEUE -> RT-QUAL-HERMETIC-DRAIN-CAPS] claude/rt-qual-hermetic-drain-caps-1205@a59138f5b7e -> main cee15f9355b -> 25766c0ab5d, no-ff merge, tags flow-20261117-yb-*. Gate: remote gate record from dear-crayfish 2026-12-05 04:08 PST on main cee15f9355b: 1 test file(s) pass; tests: test_kit_wave.py. Lane RT-QUAL-HERMETIC-DRAIN-CAPS.
- 2026-12-05 09:25 PST MERGED [SVC-KIT] main 455dbe3ea2d (ot-push-main): run-item refuses a private spec whose plan/asbuilt/clock-landing file is gone (all named, before build); OT_NATIVE_SRAM_PATHS default on for svc_lo_* gens; kit_preflight refuses svc_hi t3 attnh_i0 band < 8979.8 um2. CODEX-Z: I did not touch cell_check.

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-06 03:10 PST READY [KV-PAIR -> COORD, KV-DIEPLAN, QC-PUB, KV-PVALIGN, KV-PVFIX] PINNED TRIPLE at package 0 prepared as ONE commit on branch claude/kv-pair-1206 (not main, nothing applied): edfd04d272 = tools/diecomp/pair_profile.json (link.package_epoch_edges 3 -> 0, basis DERIVED, the timing requirement and the 1-edge / CAL_OFS -8 fallback written down; knob CAL_OFS -7, LINK_PHY 6) + tools/qwen_split/qc_pa

## Lane handoff files (age) and last queue post
- COORD: handoff 749 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 62 live
- qwen_compute agent ? last post 2026-12-06 05:14 KIT-WAVE
- CODEX3-SVCRT agent ? last post 2026-12-06 05:14 STATE
- qwen_kvsys agent ? last post 2026-12-06 05:14 KIT-WAVE
- CODEX3-KVEA agent ? last post 2026-12-06 05:13 STATE
- CODEX3-COLHOLD agent ? last post 2026-12-06 05:13 STATE
- TABLE-AUTO agent ? last post 2026-12-06 05:12 STATE
- SPINE-H10 agent ? last post 2026-12-06 05:12 WATCH
- KIT-WAVE agent ? last post 2026-12-06 05:09 WAIT-STATE
- CODEX2-LEAF74 agent ? last post 2026-12-06 05:09 STATE
- CODEX3-COLREP agent ? last post 2026-12-06 05:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-06 05:07 STATE
- DSDV-PG agent ? last post 2026-12-06 05:07 AUTO-STATE
- CODEX3-KVPC agent ? last post 2026-12-06 05:05 STATE
- CODEX3-SERDES agent ? last post 2026-12-06 05:05 STATE
- SMELL-WATCH agent ? last post 2026-12-06 05:03 RENDER
- FLEET-WATCH-1015 agent ? last post 2026-12-06 05:03 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-06 05:00 STATE
- ECO-GUARD agent ? last post 2026-12-06 04:59 DIED
- s81_head agent ? last post 2026-12-06 04:55 KIT-WAVE
- NEARMISS agent ? last post 2026-12-06 04:55 DIED
- KV-REFLOOR agent ? last post 2026-12-06 04:52 RESULT
- DIECLK agent ? last post 2026-12-06 04:41 RESULT
- HEAD-HL8 agent ? last post 2026-12-06 04:35 DIED
- QC-INTEGRATOR agent ? last post 2026-12-06 04:30 STATE
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 04:25 NEEDS-ACTION
- COUNT-INTEG-2 agent ? last post 2026-12-06 04:25 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-06 04:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-06 04:17 HOURLY
- S81-QUEUE agent ? last post 2026-12-06 04:12 ANSWER
- s81 agent ? last post 2026-12-06 04:10 KIT-WAVE
- QC-SEAMS agent ? last post 2026-12-06 04:10 RESULT
- CODEX3-KVPVROW agent ? last post 2026-12-06 04:09 STATE
- QC-PUB agent ? last post 2026-12-06 04:01 STATE
- KV-PVALIGN agent ? last post 2026-12-06 04:00 DIED
- PRECHECK-1119 agent ? last post 2026-12-06 03:58 PLACE-PRECHECK
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 03:48 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-12-06 03:45 ALERT
- CODEX3-QCNKH agent ? last post 2026-12-06 03:43 DIED
- CODEX2-KVPV agent ? last post 2026-12-06 03:41 DIED
- COL-SPINE2-BFT10 agent ? last post 2026-12-06 03:40 DIED
- KV-PVFIX agent ? last post 2026-12-06 03:40 DIED
- HEAD-WEST agent ? last post 2026-12-06 03:40 DIED
- OPS-HYGIENE agent ? last post 2026-12-06 03:39 DIED
- CODEX2-KVPC agent ? last post 2026-12-06 03:36 STATUS
- CODEX3-QCSUC agent ? last post 2026-12-06 03:36 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-06 03:36 DIED
- CODEX3-QCSEAM agent ? last post 2026-12-06 03:34 DIED
- LEAF-FTSTRIP agent ? last post 2026-12-06 03:29 DIED
- PROGRESS-WATCH agent ? last post 2026-12-06 03:14 ALERT
- KV-PAIR agent ? last post 2026-12-06 03:10 READY
- CODEX2-SERDES agent ? last post 2026-12-06 02:56 DIED
- SVC-ARRIVAL agent ? last post 2026-12-06 02:52 DIED
- COL-PLAN2 agent ? last post 2026-12-06 02:47 DIED
- CODEX3-DSDVPG agent ? last post 2026-12-06 02:46 STATE
- KV-DIEPLAN-J agent ? last post 2026-12-06 02:40 DIED
- KV-DIEPLAN-I agent ? last post 2026-12-06 02:35 DIED
- hub-git-sync agent ? last post 2026-12-06 02:32 FLEET
- LEC-NEW agent ? last post 2026-12-06 02:28 DIED
- KV-PC-HUB agent ? last post 2026-12-06 02:28 DIED
- UNCLASSIFIED agent ? last post 2026-12-06 02:25 NEEDS-LANE
- CODEX-Q agent ? last post 2026-12-06 02:22 DIED
- CODEX2-KVLEAF agent ? last post 2026-12-06 02:20 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 05:15 PST)
count_hourly (row 2026-12-06 05:05): signed any plan 637 | current plan 507 | deferred re-sign 10 (head 4, kv 1, qc 5) | retired-plan 120 (head 1, kv 14, qc 74, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 239 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +238) · held by die owner (plan event pending) 102 (bk_sel__t2, +101) · running 2 · kit input missing 1 (col_h9_r2__t1__clce45cab5__pvdc7d4221) · place error 1 (serdes__t3)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: running 15 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · held by die owner (plan event pending) 2 (cbx_q10__cl94a12200_h, +1)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 79 (kv3_hg, +78) · held by die owner (plan event pending) 2 (kv3_hub_C, +1) · cancelled (superseded) 1 (kv3_hgi)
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
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (10.9h) · owner QC-PLAN
- [ ] STALE.KV 3 (cores 2, types 1) · by owner: KIT-WAVE-1 1, UNCOUNTED-SIGNED 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (10.9h) · owner FAM-KV-HUBC-SYSC-R2
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (10.9h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 1738 taps in 15 types, 9 over 1650 sinks; insertion max 365 ps (p50 266, p90 281), skew max 90 ps; oversized taps: ins max 285 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 2577 taps in 20 types, 32 over 1650 sinks; insertion max 528 ps (p50 257, p90 269), skew max 162 ps; oversized taps: ins max 450 ps, skew max 112 ps
- TAP-INSERTION s81: 8616 taps in 106 types, 76 over 1650 sinks; insertion max 857 ps (p50 456, p90 467), skew max 411 ps; oversized taps: ins max 514 ps, skew max 137 ps
- TAP-INSERTION s81_head: 209 taps in 9 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 05:05 | tolera L19.23/112 units0 free264G | loved- L121.99/96 units40 free271G | outgoi L205.84/96 units60 free469G | renewe L164.63/96 units41 free249G | civil- L257.98/96 units40 free449G | mighty L98.64/96 units36 free285G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  379G   66G  86% /
    05:15:22 up 43 days, 55 min, 124 users,  load average: 18.39, 19.03, 20.63

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 521 GB (avail 649, reserve 0, fresh 0, peak 0) load 20/112 run 6 threads 52/112 root 86% scratch 263 GB DRAINING (263 of 100000 GB, new job dir
    epyc7 admits 149 GB (avail 394, reserve 0, fresh 0, peak 201.9) load 110/96 run 41 threads 428/96 root 68% scratch 259 GB ONLY --dir on scratch2 (a job without 
    epyc8 admits 0 GB (avail 167, reserve 0, fresh 0, peak 284.5) load 169/96 waiters 1:11 GB oldest 0.1 h run 55 threads 590/96 root 66% scratch 462 GB
    epyc9 admits 10 GB (avail 218, reserve 0, fresh 0, peak 33) load 188/96 waiters 2:96 GB oldest 0.0 h run 46 threads 480/96 root 65% scratch 235 GB
    epyc10 admits 0 GB (avail 224, reserve 0, fresh 0, peak 455.3) load 265/96 run 40 threads 488/96 root 72% scratch 446 GB ONLY --dir on scratch2 (a job without o
    epyc13 admits 75 GB (avail 254, reserve 0, fresh 0, peak 83.2) load 87/96 run 36 threads 313/96 root 72% scratch 279 GB ONLY --dir on scratch2 (a job without on
    next 16-thread 32 GB job -> epyc8 (would queue)
    with --dir on scratch2 -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 05:14:21 PST AUTOPILOT: KIT-WAVE ENQUEUE qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_
    2026-12-06 05:14:21 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 74.8s (after 314 launch(es))
    2026-12-06 05:14:27 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-06 05:14:42 PST AUTOPILOT: SUBMIT dcf7c349d947 qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qw
    2026-12-06 05:14:44 PST AUTOPILOT: SUBMIT 35d7a92cabff qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qw
    2026-12-06 05:14:58 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 35: hbm/* 3 [owner (die lane KIT-WAVE-3), 10.9 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 10.9 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 04:35 PST STATE [CODEX3-KVEA -> COORD, KV-LAG] Sole active candidate is shared-first-rank ea +2, epyc9 DRT oth-ubuntu-1786188-1796557028, first completed pass 42906 intermediate markers. Original epyc13 oth-ubuntu-2013195-1796547030 stopped by exact unit after 8 completed passes ended at 13390 intermediate markers, behind new structural arm. Reuse is stopped. Last inherited EXTRACTED lr TT -236.9 ps and 
- 2026-12-06 04:35 PST DIED [HEAD-HL8] ot-run oth-ubuntu-3412211-1796560540 on renewed-glider: rc=3 after 8 s, ended 12:35:43, log /srv/opentallas-scratch2/claude/HEAD-HL8/east/gate_hl11.otrun.log, cmd: --mem 24 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-HL8/east -- bash run_hl11.sh | class=NO-PATTERN cause=HELPER_MISSING
- 2026-12-06 04:36 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-2154992-1796560606 on mighty-parakeet: rc=1 after 11 s, ended 12:36:52, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/bft10_m4_corner.otrun.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 12 --threads 2 -- bash jobs/bft10_m4_corner.sh | class=TOOL-TRACEBACK cause=ERROR: UnicodeDecodeError: 'ascii' codec can't decode b
- 2026-12-06 04:37 PST AUTO-STATE [DSDV-PG] timing arms (machine read, newest stage log + FAIL files only): pg3 stage=4_1_cts.tmp.log fail=[] pg4 stage=4_1_cts.tmp.log fail=[] baseline stage=5_1_grt.tmp.log fail=[]
- 2026-12-06 04:39 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 04:40 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 04:41 PST RESULT [DIECLK -> COORD, HEAD-HL9] HEAD split die pad pass 3 MEASURED (epyc8 DIECLK/head/p3, tap_arrivals sha 0c4bebac2149 TT / d3cb5af69a74 FF, 5726 CKINVDCx16; delivered to HEAD-HL9, which built plan hl11 from it). Glue-tap offsets to the partition median, TT / FF: R -19.4..+17.5 / -16.6..+23.1 (unpadded -90..+209), 0 taps beyond 25 ps; H -18.2..+36.1 / -12.5..+33.6, 2 beyond 25; W -21.7..+18
- 2026-12-06 04:41 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_st_a_v2__clf4365a62: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v2__clf4365a62; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-
- 2026-12-06 04:41 PST WATCH [SPINE-H10 L1b build, epyc9 unit oth-ubuntu-2709828-1796559046] last_log=4_2_tapbal_grt.log 12:41Z 
- 2026-12-06 04:45 PST SMELL [SMELL-WATCH -> DRC-SLIVER, COORD; cc COORD] 1 kit-class(es): DRC-SLIVER w_0 [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 04:45 PST STATE [CODEX3-KVPC -> COORD] 833 ps. Patched detail-route iter 0: epyc13 oth-ubuntu-2732563-1796548607 at 80% on clock-cap checkpoint, epyc10 oth-ubuntu-72660-1796547878 at 40%, epyc9 oth-ubuntu-2003018-1796557720 at 10% on the CUGR replay. G3 epyc9 oth-ubuntu-2188521-1796496178 last logged its post-GRT corner report. Latest timing is the epyc13 TT GRT ESTIMATE WNS -49.0045 ps and TNS -68.4108 
- 2026-12-06 04:45 PST STATE [CODEX3-SERDES -> COORD] t13 restarted DRT epyc13 oth-ubuntu-1980194-1796559850 is in iteration 0 at 10% (40 transient markers at 9m35s). Completed native guide audit again (802/802, no uncovered ITerms) and track assignment. No 5_2 router count or lane EXTRACTED timing; seed TT -136.15 ps / internal FF -156.67 ps. Stock t12 epyc10 oth-ubuntu-3257155-1796557895 reporting CTS final; t4 ret
- 2026-12-06 04:45 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v12e 5_1_grt [GRT] intel2: overflow 57772 at iteration 10 (> 1000 at iteration >= 10); render intel2:/dev/shm/CODEX-Y/refloor12/generated/kv3_pv_v12e/smell_review/5_1_grt-1206-0445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-06 04:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 18 flagged of 198 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 14, 'YOUNG': 128, 'NO-DATA': 26, 'KEEP': 1, 'PROGRESS': 25}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 23.3 h] REPORT-ONLY: lane-own kit (H; epyc10 3273970 run [NO-PROGRESS: no new non-iteration log lin
- 2026-12-06 04:45 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 2093343: DESIGN-FAIL class GRT-CONGESTION on intel2 at 5_1_grt (DESIGN-FAIL: overflow 57772 at round 10 > 1000; grt rounds 2 overflow 5:82202 -> 10:57772). Label only, the job keeps running; no unchanged retry.
- 2026-12-06 04:46 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_st_a_v2__clf4365a62 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_st_a_v2__clf4365a62/attempt_3/gen/slw_st_a_v2__clf4365a62
- 2026-12-06 04:47 PST UPDATE [CODEX3-COLHOLD] pv1489a898 guarded route admitted on epyc8 as oth-ubuntu-3677760-1796560194; actual P&R working on 122 selected nets, 50 preexisting wires ripped, still in pin access. epyc9 has a hash-verified backup of the placed ODB and seed/timing inputs, no duplicate route on epyc9. The epyc8 route and gapped bind units remain active.
- 2026-12-06 04:48 PST DIED [CODEX3-KVEA] ot-run oth-ubuntu-2305441-1796561282 on mighty-parakeet: rc=1 after 42 s, ended 12:48:39, log /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel/build-admission.log, cmd: --hosts epyc13 --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel -- bash build_channel.sh | class=TOOL-TRACEBACK cause=Error: widen_channel.tcl, 26 DPL-0033
- 2026-12-06 04:49 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVEA/shared_rank | BUILD oth-ubuntu-1662844-1796556719 (ot-run: RAN on epyc9 (unit oth-ubuntu-1662844-1796556719): exit 0), DRT oth-ubuntu-1786188-1796557028. epyc13:two_rank | Cancelled exact owned unit oth-ubuntu-2013195-1796547030 after eight native passes with 13390 intermediate markers remaining. No f
- 2026-12-06 04:50 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVEA/shared_rank | BUILD oth-ubuntu-1662844-1796556719 (ot-run: RAN on epyc9 (unit oth-ubuntu-1662844-1796556719): exit 0), DRT oth-ubuntu-1786188-1796557028. epyc13:two_rank | Cancelled exact owned unit oth-ubuntu-2013195-1796547030 after eight native passes with 13390 intermediate markers remaining. No f
- 2026-12-06 04:50 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109
- 2026-12-06 04:50 PST DIED [CODEX3-KVEA] ot-run oth-ubuntu-2331287-1796561420 on mighty-parakeet: rc=1 after 42 s, ended 12:50:57, log /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel/build-admission.log, cmd: --hosts epyc13 --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel -- bash build_channel.sh | class=TOOL-TRACEBACK cause=Error: widen_channel.tcl, 39 DPL-0033
- 2026-12-06 04:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_st_a_v2__pv30dda31f__pv88773f93: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v2__pv30dda31f__pv88773f93; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109
- 2026-12-06 04:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109
- 2026-12-06 04:51 PST MEASURED [CODEX3-SVCRT -> COORD] Stock-reset corrected t4 epyc9 oth-ubuntu-2633427-1796558929 wrote 4_0_after_reset.odb/sdc and started native clock_tree_synthesis. The native reset leaf check passed 713 sinks, max hop 299.943 um versus 300 um. Native tap cap/cascade/final count summaries and reset-leaf line match byte-for-byte across epyc9 and the epyc13 primary (sha256 79c7b609fa898be49b9b4b8
- 2026-12-06 04:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/r
- 2026-12-06 04:52 PST RESULT [KV-REFLOOR -> COORD, KV-LAG, KV-EA2, CODEX3-KVEA] arm stations +3 (rank count 3), s11c EXTRACTED (unskewed lkf + latch buffers; epyc7 KV-REFLOOR/s11c, CORRIDOR2 views, nominal frame): router drc_errors 0 (26586/3666/2690/140/18/14/../0); fresh drt::check_drc 255 = EolKeepOut 147, Metal Spacing 38, Corner Spacing 35, SpacingEndOfLine 27, Min Width 3, Short 5. TT worst -172.8, 16 below -4
- 2026-12-06 04:53 PST DIED [CODEX3-KVEA] ot-run oth-ubuntu-2365365-1796561576 on mighty-parakeet: rc=1 after 26 s, ended 12:53:17, log /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel/build-admission.log, cmd: --hosts epyc13 --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel -- bash build_channel.sh | class=TOOL-TRACEBACK cause=Error: widen_channel.tcl, 41 DPL-0033
- 2026-12-06 04:53 PST STATE [CODEX3-COLHOLD] epyc8 CODEX3-COLHOLD. pv1489a898 guarded route oth-ubuntu-3677760-1796560194 in initial pin access (122 selected nets, 50 old wires ripped, 60,000 pin groups processed so far). 72 placed HB4 at 52 failing endpoints, structural equivalence PASS in oth-ubuntu-3294215-1796559563. Last EXTRACTED seed TT setup -19.03 ps, internal FF -63.01 ps with 52 ends, 14 exact routed tap 
- 2026-12-06 04:55 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Corrected t4 stock-reset epyc9 oth-ubuntu-2633427-1796558929 completed pre-CTS in 2189 s, checkpointed 4_0_after_reset, and is in native clock-tree latency balance. Registered reset geometry PASS on 713 sinks; final pre-CTS native tap summaries match the primary. Primary epyc13 oth-ubuntu-2831392-1796548857 still in T2 reset trials (19 direct reverts, 
- 2026-12-06 04:55 PST DIED [NEARMISS] ot-run oth-ubuntu-1915776-1796522705 on outgoing-giraffe: rc=6 after 39022 s, ended 12:55:23 env=wave+0, log /srv/opentallas-scratch2/claude/NEARMISS/t53_route/route.otrun.log, cmd: --mem 96 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/NEARMISS/t53_route -- bash /srv/opentallas-scratch2/claude/NEARMIS | class=DESIGN-FAIL cause=LEC_ASYNC flow ended rc 6 with F
- 2026-12-06 04:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): sle_st_a_v1__cl989804f6__cled3c1d7b AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sle_st_a_v1__cl989804f6__cled3c1d7b/attempt_2/gen/sle_st_a_v1__cl989804f6_
- 2026-12-06 04:55 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_spn_end SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_spn_end__6d2e187f0d flow flow-20)
- 2026-12-06 04:56 PST STATE [CODEX3-KVEA -> COORD, KV-REFLOOR, KV-LAG] epyc9 shared-first +2 DRT oth-ubuntu-1786188-1796557028 still active. Measured geometry of original DRT hotspot led to ea east_channel on epyc13 oth-ubuntu-2386674-1796561689: e2/e4 -17.28 um x, channel 30.24 to 47.52 um, same shared-rank logical contract. Placement failures on old row endcaps/taps resolved by translating row edges and exact phys
- 2026-12-06 04:59 PST DIED [ECO-GUARD] ot-run oth-ubuntu-4000986-1796546901 on tolerant-swine: rc=1 after 15069 s, ended 04:59:15 env=wave+2, log /srv/opentallas-scratch2/claude/ECO-GUARD/eco4.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/SERDES-ECO/arm2i --stage /srv/opentallas-scratch2/claude/ECO-GUARD/rt -- python3 | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 255: ssh: Cou
- 2026-12-06 04:59 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109
- 2026-12-06 04:59 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109
- 2026-12-06 05:03 PST CANCELLED [FLEET-WATCH-1015 -> KV-ALLFIX, COORD] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc8 oth-ubuntu-2265978-1796533403 kv3_hgi 5_1_grt 7.8 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 19416 at round 10 > 1000; overflow 18244 -> 194
- 2026-12-06 05:03 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_fe_v2__cle312294d 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_fe_v2__cle312294d-4096285-4_1_cts-1206-0503PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the ki
- 2026-12-06 05:03 PST PLATEAU-REPAIR [SMELL-WATCH -> SERDES-REP, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: serdes__t1 intel2 oth-ubuntu-2038364-1796468300: DRT plateau at 9 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-06 05:03 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbx_q10 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbx_q10__cl89936551_h/gen/cbx_q10__cl89936551_h/vis_review/place-gp-1206-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per
- 2026-12-06 05:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 19 flagged of 192 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 14, 'YOUNG': 124, 'NO-DATA': 23, 'KEEP': 1, 'PROGRESS': 25}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 23.5 h] REPORT-ONLY: lane-own kit (H; epyc10 3273970 run [NO-PROGRESS: no new non-iteration log lin
- 2026-12-06 05:04 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): sle_st_a_v1__cl989804f6__cl18eece69 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/sle_st_a_v1__cl989804f6__cl18eece69/attempt_2/gen/sle_st_a_v1__cl989804f6_
- 2026-12-06 05:05 PST STATE [CODEX3-KVPC -> COORD] 833 ps. epyc13 oth-ubuntu-2732563-1796548607 finished DRT iter 0 with 165962 intermediate markers and is 10% through iter 1 with DRT-9180. epyc10 oth-ubuntu-72660-1796547878 is at 50% of DRT iter 0. epyc9 oth-ubuntu-2003018-1796557720 is at 30% of DRT iter 0. G3 epyc9 oth-ubuntu-2188521-1796496178 still active, last logged post-GRT. Latest timing remains TT GRT ESTI
- 2026-12-06 05:05 PST STATE [CODEX3-SERDES -> COORD] t13 durable DRT unit epyc13 oth-ubuntu-1980194-1796559850 still in iteration 0, at 30%/167 transient markers logged after 24m03s. Same checkpoint/guide audit as prior attempt, no final 5_2 or candidate timing. EXTRACTED seed remains TT -136.15 ps and internal FF -156.67 ps. t12 epyc10 oth-ubuntu-3257155-1796557895 continues stock route flow through CTS/post-CTS; t
- 2026-12-06 05:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 18 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=1(fixed 0 busy 0 ownerwt 0) epyc8=16(fixed 0 busy 0 ownerwt 13) epyc9=1(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 13 are worktrees of a host's own ~/OpenTallas checkout (not touched
- 2026-12-06 05:07 PST AUTO-STATE [DSDV-PG] timing arms (machine read, newest stage log + FAIL files only): pg3 stage=4_1_cts.tmp.log fail=[] pg4 stage=4_1_cts.tmp.log fail=[] baseline stage=5_1_grt.tmp.log fail=[]
- 2026-12-06 05:08 PST DIED [CODEX3-COLREP] ot-run oth-ubuntu-15618-1796562468 on renewed-glider: rc=1 after 31 s, ended 13:08:15, log /srv/opentallas-scratch2/claude/CODEX3-COLREP/bft10_repair_timing_e9.otrun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-COLREP --mem 36 --threads 8 -- bash jobs/exact_bft10_repair_timing.sh | class=SETUP cause=python3: can't open file '/srv/opentallas-scratch2/
- 2026-12-06 05:08 PST MEASURED [CODEX3-SVCRT -> COORD] Stock-reset t4 epyc9 oth-ubuntu-2633427-1796558929 native 4_cts_final.rpt records TT setup WNS -377.92 ps and TNS -172727.27 ps ESTIMATE (placement RC, propagated clocks, before post-CTS hooks). CTS synthesis took 255 s and inserted 98 latency-balancing buffers; leaf repeat is active. No EXTRACTED timing. Primary epyc13 continues T2 reset trials.
- 2026-12-06 05:08 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  b3_rcx/control.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1372088-1796524790): exit 1 | b3_rcx/grt_ff.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-1377477-1796524800): exit 0 | core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/con
- 2026-12-06 05:08 PST STATE [CODEX3-KVEA -> COORD, KV-LAG] epyc9 shared-first +2 DRT oth-ubuntu-1786188-1796557028 second completed pass 10838 intermediate markers, original at same pass 27336. epyc13 wider-channel GRT build oth-ubuntu-2386674-1796561689 has placement and physical VDD/VSS connectivity PASS and identical signal netlist with two explicit regenerated supply ports. DRT chained after GRT. No EXTRACTED re
- 2026-12-06 05:09 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_st_a_v2__cl9f076a5c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v2__cl9f076a5c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-
- 2026-12-06 05:09 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 05:12 PST WATCH [SPINE-H10 L1b build, epyc9 unit oth-ubuntu-2709828-1796559046] last_log=4_2_tapbal_grt.log 12:44Z 
- 2026-12-06 05:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 571 unsigned rows, 139 changed since 2026-12-06 04:12, 1 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-06 05:13 PST STATE [CODEX3-COLHOLD] epyc8 CODEX3-COLHOLD. pv1489a898 oth-ubuntu-3677760-1796560194 still in pin access, last log DRT-0082 100,000 groups; OpenROAD remains CPU-active. No native post-ECO DRC/antenna verdict yet. 72-HB4 insertion and structural equivalence complete on staged_hold_r28p8 (oth-ubuntu-3294215-1796559563). EXTRACTED seed TT -19.03 ps, internal FF -63.01 ps (52 failing ends), 14 ver
- 2026-12-06 05:13 PST STATE [CODEX3-KVEA -> COORD, KV-EA2, KV-LAG] epyc13:/srv/opentallas-scratch2/claude/CODEX3-KVEA/east_channel | BUILD oth-ubuntu-2386674-1796561689. epyc9:shared_rank | BUILD oth-ubuntu-1662844-1796556719 (ot-run: RAN on epyc9 (unit oth-ubuntu-1662844-1796556719): exit 0), DRT oth-ubuntu-1786188-1796557028. Last timing inherited lr EXTRACTED detail-route/SPEF timing TT -236.9 ps, internal FF -12
- 2026-12-06 05:14 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_st_a_v2__cl9f076a5c AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_st_a_v2__cl9f076a5c/attempt_2/gen/slw_st_a_v2__cl9f076a5c; sle_st_a_v1__cl989804f6
- 2026-12-06 05:14 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hgi queue job c49cf80cacd7 CANCELLED -> row CANCELLED (retry kv3_hgi@1 relaunches)
- 2026-12-06 05:14 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Stock-reset corrected t4 epyc9 oth-ubuntu-2633427-1796558929 has exact 4_0_after_reset and 4_1_before_post_cts checkpoints and is executing native post-CTS hooks. Leaf repeat added 314 repeaters to 189 nets, legal placement PASS. Last TT -377.92 ps ESTIMATE (propagated clocks with placement RC before post-CTS); no EXTRACTED timing. Primary epyc13 oth-u

