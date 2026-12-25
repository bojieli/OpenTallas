# COORD snapshot 2026-12-24 19:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4199b6843476

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- DIE-HEAD-PIPE agent ? last post 2026-12-24 19:13 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 19:13 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 19:13 DIED
- FLEET-FIX agent ? last post 2026-12-24 19:11 KEEP-SWEEP
- CLOSURE-SVC-LO agent ? last post 2026-12-24 19:11 DIED
- private agent ? last post 2026-12-24 19:09 DIED
- DIE-QC2 agent ? last post 2026-12-24 19:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 19:07 STATE
- SIGN-S81-1222 agent ? last post 2026-12-24 19:06 DIED
- SMELL-WATCH agent ? last post 2026-12-24 19:05 SMELL
- DRC-TRUTH-POOL agent ? last post 2026-12-24 19:05 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 19:01 DIED
- SIGN-HEAD agent ? last post 2026-12-24 19:00 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 19:00 DIED
- LECFS-HDCTL agent ? last post 2026-12-24 18:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 18:52 STATE
- RS-T6-ROWS agent ? last post 2026-12-24 18:52 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 18:47 ALERT
- COLUMNS-STAGE2 agent ? last post 2026-12-24 18:41 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 18:40 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 18:39 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 18:37 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 18:29 STATUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 18:25 NEEDS-ACTION
- QC-IDLE-5 agent ? last post 2026-12-24 18:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 18:17 HOURLY
- KV-TIME-SIGN agent ? last post 2026-12-24 18:17 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 18:16 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 17:57 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 17:52 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 17:50 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-24 17:45 ALARM
- TOOLFIX-packproof agent ? last post 2026-12-24 17:35 DIED
- M11-SVC-HI agent ? last post 2026-12-24 17:33 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 17:30 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 17:29 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 17:17 PLATEAU-ACT
- MERGE-QUEUE agent ? last post 2026-12-24 17:07 STATE
- FLEET-OPS-R agent ? last post 2026-12-24 16:59 ALERT
- S81-COLUMNS-1221 agent ? last post 2026-12-24 16:55 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 16:48 DIED
- QC-REBUILD-3 agent ? last post 2026-12-24 16:43 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:30 STATE
- SIGN-KV2 agent ? last post 2026-12-24 16:30 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 19:15 PST)
count_hourly (row 2026-12-24 19:05): signed any plan 655 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 61 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.4h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 3, types 54) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 15, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 3, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1098.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (332h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (264.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3814 commits / missing none
- TOOLS-LAG qwen_kvsys 3814 commits / missing none
- TOOLS-LAG s81 3814 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 19:05 | tolera L125.81/112 units0 free104G | loved- L92.96/96 units26 free75G | outgoi L63.18/96 units23 free106G | renewe L78.46/96 units24 free208G | civil- L74.24/96 units29 free239G | mighty L124.41/96 units38 free213G | exact- L96.63/96 units23 free182G | helped L84.51/112 units21 free138G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    19:15:20 up 61 days, 14:55, 226 users,  load average: 96.02, 104.13, 115.90

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 98 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 250 GB (avail 408, reserve 0, fresh 0, peak 109.8) load 70/96 run 23 threads 427/96 root 63% scratch 156 GB
    epyc8 admits 415 GB (avail 539, reserve 0, fresh 0, peak 209) load 49/96 run 17 threads 340/96 root 72% scratch 86 GB DRAINING (86 of 90 GB, new job dirs refuse
    epyc9 admits 450 GB (avail 583, reserve 0, fresh 0, peak 255.7) load 62/96 run 23 threads 272/96 root 66% scratch 169 GB
    epyc10 admits 66 GB (avail 176, reserve 0, fresh 0, peak 296.1) load 67/96 waiters 2:24 GB oldest 0.0 h run 29 threads 769/96 root 66% scratch 220 GB
    epyc13 admits 166 GB (avail 378, reserve 48, fresh 0, peak 115.4) load 124/96 run 35 threads 718/96 root 60% scratch 206 GB
    epyc14 admits 100 GB (avail 228, reserve 0, fresh 0, peak 199.9) load 82/96 run 20 threads 1000/96 root 66% scratch 176 GB
    intel3 admits 268 GB (avail 487, reserve 0, fresh 0, peak 226.1) load 72/112 run 21 threads 901/112 root 69% scratch 122 GB
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 19:13:07 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 19:13:08 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4864 (every 3, rt tools:0f55f0): last measurement reused
    2026-12-24 19:13:53 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 19:13:53 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 39.8s (after 21 launch(es))
    2026-12-24 19:13:55 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 19:14:05 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 333.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 333.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w292_ns_abd47_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w292_ns_abd47/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w1057_ew_94a44_golden1224_rb signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w1057_ew_94a44/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:26 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3136789-1798165600 on outgoing-giraffe: rc=10 after 7 s, ended 02:26:43 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/route_t15b.log, cmd: --mem 50 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15 --hosts epyc8 --strict-host -- bash /srv/op | class=SETUP cause=FAIL_PREFLOOR stage resume: goal do-5_
- 2026-12-24 18:26 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 18:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 18:30 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3867760-1798152690 on civil-redfish: rc=2 after 13136 s, ended 02:30:22, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_slice_c1x_C__t6-d28a1555ac70/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_slice_c1x_C__t6-d28a1555ac70 -- env OT_DRC_TRU | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-24 18:30 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD-OWN; cc COORD] 1 kit-class(es): TILELAYERS_DO_NOT_COUNT otrun [SILENT] epyc13: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:31 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:31 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-3321257-1798165912 on renewed-glider: rc=1 after 5 s, ended 02:31:54, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/col_h9_r0_p6__t1__pvea45abf3/eco6/ot-run.log, cmd: --mem 60 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/col_h9_r0_p6__t1__pvea45abf3/eco | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-24 18:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 02:32Z: MemAvailable 32 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 18:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, CLOSURE-SVC-LO, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t4 GRT on intel3: intel3:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/kit/gen/svc_lo_dsdv_svc_rs__t4/vis_review/grt-1224-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Laun
- 2026-12-24 18:33 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3356619-1798160648 on civil-redfish: rc=3 after 5349 s, ended 02:33:10, log /srv/opentallas-scratch2/claude/SIGN-HEAD/dt_hd_spn/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/dt_hd_spn -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH FAILED Called
- 2026-12-24 18:35 PST DIED [private] ot-run oth-ubuntu-3296672-1798165974 on outgoing-giraffe: rc=3 after 128 s, ended 02:34:59, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_s3g.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE 
- 2026-12-24 18:37 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-59014-1798162662 on civil-redfish: rc=3 after 3596 s, ended 02:37:33, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rbq/slw_su_l0__cl1a1c1f8f-779aec274dbf/check.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rbq/slw_su_l0__cl1a1c1f8f-779aec274dbf --mem 56 --threads 8  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c
- 2026-12-24 18:39 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2600502-1798164408 on outgoing-giraffe: rc=1 after 1938 s, ended 02:39:01, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4j/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4j -- sg ubuntu -c env PYTHOND | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-24 18:39 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3289587-1798165953 on outgoing-giraffe: rc=1 after 421 s, ended 02:39:31, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9y/fs_scan.log, cmd: --mem 30 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9y -- env OT_REPO_ROOT=/srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fs_scan.log: FSTART_DEPTH_SC
- 2026-12-24 18:39 PST FLEET-FIX [FLEET-FIX -> COORD] 02:39Z epyc9 scratch2 free 271.7 GB (+7.3 GB/h since watch start); epyc8 scratch2 free 126 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 18:39 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1755): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 18:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2928717-1798166145 on mighty-parakeet: rc=1 after 269 s, ended 02:40:10, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/probe_pic/v10_cut_all.log, cmd: --mem 40 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/probe_pic -- docker run --rm -v /srv/o | class=TOOL-TRACEBACK cause=Error: cut_all.tcl, 26 expected i
- 2026-12-24 18:40 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3988575-1798135722 on civil-redfish: rc=2 after 30706 s, ended 02:40:23 env=wave+6, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8sp1i/route.launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8sp1i/gen -- bash  | class=TOOL-TRACEBACK cause=Error: resize.tc
- 2026-12-24 18:41 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-3081076-1798166501 on mighty-parakeet: rc=4 after 5 s, ended 02:41:43 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/pvea_work/ot-run.log, cmd: --mem 100 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/pvea_work -- env OT_LANE=S81-C | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot-run.
- 2026-12-24 18:45 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1503812-1798166646 on loved-redfish: rc=1 after 104 s, ended 02:45:45, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run2.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run2.sh | class=RUNTIME-INPUT-MISSING cause=cut: g600/CHECK.tsv: No such file or directory | evidenc
- 2026-12-24 18:45 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc7: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:46 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD-OWN; cc COORD] 1 kit-class(es): odb otrun [SILENT] epyc13: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:47 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: 3311679 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v1nB_pv_v1n_1224/c5_v1n_v1nB_1224/gen/kv3_pv_v1n/vis_review/place-gp-1224-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-24 18:47 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6629 min, rt/current 252bbfd04d7c: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 18:51 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3122432-1798151623 on tolerant-swine: rc=3 after 15492 s, ended 18:51:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf2/slice_station__t27/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf2/slice_station__t27/rb --mem 80 --threads 8 -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route_binding
- 2026-12-24 18:52 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1769217-1798167029 on loved-redfish: rc=1 after 114 s, ended 02:52:18, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run_g450.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run_g450.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g450/z.log: gaps 3 under60 3 util9>0.5; j
- 2026-12-24 18:52 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1769227-1798167029 on loved-redfish: rc=1 after 126 s, ended 02:52:30, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run_g600b.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run_g600b.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g600b/z.log: gaps 3 under60 3 util9>0.5
- 2026-12-24 18:52 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1769203-1798167029 on loved-redfish: rc=1 after 127 s, ended 02:52:31, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run_g450b.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run_g450b.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g450b/z.log: gaps 3 under60 3 util9>0.5
- 2026-12-24 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 18:52 PST: 176 running jobs, PROGRESSING 166, PLATEAU 0, SLOW 5, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 18:53 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:53Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 18:57 PST DIED [private] ot-run oth-ubuntu-3497641-1798166465 on outgoing-giraffe: rc=3 after 977 s, ended 02:57:19, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_s3g2.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./l
- 2026-12-24 18:57 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3790969-1798167254 on outgoing-giraffe: rc=1 after 203 s, ended 02:57:34, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk/run.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk  | class=TOOL-TRACEB
- 2026-12-24 18:58 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2649407-1798150162 on civil-redfish: rc=137 after 17326 s, ended 02:58:02 env=wave+6, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t2v10c/place_own.out, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t2v10c/kit/gen/svc_lo_dsdv_svc_rs__t2 --stage /srv/ | class=OOM cause=SIGKILL (rc 137), m
- 2026-12-24 18:58 PST DIED [LECFS-HDCTL] ot-run oth-ubuntu-3887221-1798167502 on outgoing-giraffe: rc=3 after 11 s, ended 02:58:29 env=wave+0, log /srv/opentallas-scratch2/claude/LECFS-HDCTL/run_good.log, cmd: --hosts epyc8 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LECFS-HDCTL -- python3 /srv/opentallas-scratch2/claude/LECFS-HDCTL/ | class=SETUP cause=OT-RUN-EVIDENCE ./run_good.log: LEC ERROR: ot_s8
- 2026-12-24 18:58 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2992191-1798165055 on renewed-glider: rc=1 after 2469 s, ended 02:58:40, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_v4_PAD/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_v4_PAD --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tru
- 2026-12-24 18:58 PST DIED [LECFS-HDCTL] ot-run oth-ubuntu-3891167-1798167513 on outgoing-giraffe: rc=3 after 8 s, ended 02:58:38 env=wave+0, log /srv/opentallas-scratch2/claude/LECFS-HDCTL/run_swap.log, cmd: --hosts epyc8 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LECFS-HDCTL -- python3 /srv/opentallas-scratch2/claude/LECFS-HDCTL/ | class=SETUP cause=OT-RUN-EVIDENCE ./run_swap.log: LEC ERROR: ot_s81
- 2026-12-24 19:00 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1762067-1798160720 on loved-redfish: rc=137 after 6907 s, ended 03:00:19 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_relaunch_place.log, cmd: --mem 48 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_pv_1224/c5_v5e_v5eW/gen/kv3_pv_v5e | class=OOM cause=SIGKILL (rc 137), memory limit | e
- 2026-12-24 19:00 PST FLEET-FIX [FLEET-FIX -> COORD] 03:00Z epyc9 scratch2 free 227.6 GB (+5.9 GB/h since watch start); epyc8 scratch2 free 109 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 19:00 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-973090-1798161677 on mighty-parakeet: rc=3 after 5969 s, ended 03:00:42, log /srv/opentallas-scratch2/claude/SIGN-HEAD/rb_hd_spn_wshim_tx/rb.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/rb_hd_spn_wshim_tx/b --mem 55 --threads 8 -- python3 -I /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./route_binding.6123686adf0f7
- 2026-12-24 19:01 PST SMELL [SMELL-WATCH -> KV-DIE-KIT; cc COORD] 2 kit-class(es): bays_tk6k71kx dump [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet | bays_lb5xx02b dump [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-an
- 2026-12-24 19:01 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3894363-1798167520 on outgoing-giraffe: rc=1 after 175 s, ended 03:01:33, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk/run.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk  | class=TOOL-TRACEB
- 2026-12-24 19:01 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 19:02 PST SMELL [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 kit-class(es): slw_fe_v1__cl95cd1d0c 5_2_route [DRT] epyc10: iteration-3 violations 2940 (> 1500); render render-skipped: MemAvailable 134 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence
- 2026-12-24 19:03 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t30 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t30/vis_review/place-gp-1224-1900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-24 19:03 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 3965814 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224143811/gen/hd_lep0N/vis_review/place-gp-1224-1900PST (floorplan.png, density.png, SMELL.txt with the 
- 2026-12-24 19:05 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t30 PLACE-GP: WNS -3573.8 ps, TNS -2475373, 1665 endpoints < -150; intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t30/vis_review/place-gp-1224-1900PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 19:05 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3756095-1798167089 on renewed-glider: rc=3 after 860 s, ended 03:05:45, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_io_cor_v1-0e5f5164187f/run.log, cmd: --mem 57 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_io_cor_v1-0e5f5164187f -- env OT_DRC_TRUTH_LOAD_ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-24 19:06 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3496954-1798166463 on outgoing-giraffe: rc=1 after 1554 s, ended 03:06:54 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/dsdv_slice_lepw_mu_LP__t2/D/so.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/dsdv_slice_lepw_mu_LP__t2/D --mem 60 --threads 8 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=- hold_ff: 
- 2026-12-24 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 19:07 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 03:07Z: MemAvailable 185 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 19:08 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3611250-1798168076 on civil-redfish: rc=1 after 8 s, ended 03:08:00, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/bandprobe_c3xc13f_24.tsv.log, cmd: --mem 12 --threads 2 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222 -- docker run --rm -v /srv/opentallas-scra | class=TOOL-TRACEBACK cause=Error: bandprobe.tcl, 3
- 2026-12-24 19:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-401487-1798159509 on outgoing-giraffe: rc=1 after 8587 s, ended 03:08:09, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4b_o_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2
- 2026-12-24 19:09 PST DIED [private] ot-run oth-ubuntu-4063698-1798167896 on outgoing-giraffe: rc=1 after 269 s, ended 03:09:22, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_so.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 60 --threads 16 --max-wai | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lo
- 2026-12-24 19:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1765): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 19:11 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3534450-1798166557 on outgoing-giraffe: rc=1 after 1755 s, ended 03:11:47, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4n/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4n -- sg ubuntu -c env PYTHOND | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-24 19:13 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-185405-1798168390 on renewed-glider: rc=1 after 8 s, ended 03:13:13, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/auto_v2e/ties_ot.log, cmd: --mem 30 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/auto_v2e -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ties_ot.log: TIES_RC=1;
- 2026-12-24 19:13 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2370535-1798164868 on mighty-parakeet: rc=3 after 3559 s, ended 03:13:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16rbA/rb.log, cmd: --mem 60 --threads 8 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16rbA -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED obstru
- 2026-12-24 19:13 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2626724-1798165390 on mighty-parakeet: rc=1 after 3050 s, ended 03:13:54, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_st_a_v2_PIN/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_st_a_v2_PIN --mem 48 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t

