# COORD snapshot 2026-12-24 16:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 575807c6c44f

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 51 live
- FLEET-FIX agent ? last post 2026-12-24 16:14 FLEET-FIX
- M11-SVC-HI agent ? last post 2026-12-24 16:11 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 16:10 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-24 16:10 DIED
- DIE-QC2 agent ? last post 2026-12-24 16:09 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 16:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 16:07 STATE
- SMELL-WATCH agent ? last post 2026-12-24 16:05 SMELL
- svc_lo_helper_rows agent ? last post 2026-12-24 16:04 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 16:03 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 16:03 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 16:03 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:00 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-24 15:58 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 15:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 15:52 STATE
- SIGN-QC-REST agent ? last post 2026-12-24 15:48 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 15:47 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 15:47 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 15:44 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 15:43 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 15:27 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 15:24 STATUS
- OT-TOOLS-SYNC agent ? last post 2026-12-24 15:23 ALERT
- MERGE-QUEUE agent ? last post 2026-12-24 15:22 STATE
- PHY-BRIDGE agent ? last post 2026-12-24 15:22 DIED
- ROWFACTORY agent ? last post 2026-12-24 15:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 15:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 15:17 ALERT
- private agent ? last post 2026-12-24 15:15 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 15:08 DIED
- QCCHECK agent ? last post 2026-12-24 15:08 DIED
- DIE-KV agent ? last post 2026-12-24 15:07 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 15:02 DIED
- SIGN-KV2 agent ? last post 2026-12-24 14:58 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 14:44 DIED
- QC-REBUILD agent ? last post 2026-12-24 14:35 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 14:31 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 14:31 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 14:30 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 14:18 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 14:17 DIED
- SIGN-HEAD agent ? last post 2026-12-24 14:10 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 14:08 DIED
- hub-git-sync agent ? last post 2026-12-24 14:02 FLEET
- QC-PIPE-RTL agent ? last post 2026-12-24 14:02 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 14:01 ALERT
- QC-SLW-PROOF agent ? last post 2026-12-24 13:59 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 13:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 13:28 WAIT-STATE
- QC-RESET-PINS agent ? last post 2026-12-24 13:26 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 16:15 PST)
count_hourly (row 2026-12-24 16:01): signed any plan 653 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 130 (head 1, kv 23, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 54 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (330.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (330.4h) · owner S81-INT-R3
- [ ] STALE.KV 50 (cores 3, types 47) · by owner: OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 13, OPUS-FIX-KV-PV-R7 8, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1095.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (330.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (330.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (329h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (300.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (261.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (190.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3719 commits / missing none
- TOOLS-LAG qwen_kvsys 3719 commits / missing none
- TOOLS-LAG s81 3719 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 16:05 | tolera L176.77/112 units0 free104G | loved- L114.86/96 units32 free430G | outgoi L109.15/96 units36 free225G | renewe L103.70/96 units27 free360G | civil- L97.05/96 units28 free419G | mighty L109.29/96 units29 free260G | exact- L72.54/96 units24 free256G | helped L156.47/112 units40 free156G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    16:15:25 up 61 days, 11:55, 248 users,  load average: 178.36, 189.25, 199.47

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 99 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 8 GB (avail 269, reserve 151.3, fresh 20, peak 41.4) load 104/96 run 32 threads 420/96 root 65% scratch 412 GB
    epyc8 admits 8 GB (avail 87, reserve 0, fresh 0, peak 383.1) load 133/96 waiters 8:440 GB oldest 0.3 h run 34 threads 498/96 root 73% scratch 214 GB
    epyc9 admits 130 GB (avail 274, reserve 0, fresh 0, peak 188.6) load 106/96 run 23 threads 334/96 root 67% scratch 352 GB
    epyc10 admits 107 GB (avail 239, reserve 0, fresh 0, peak 125.7) load 125/96 waiters 2:46 GB oldest 0.0 h run 32 threads 595/96 root 65% scratch 387 GB
    epyc13 admits 219 GB (avail 459, reserve 93.5, fresh 0, peak 98.3) load 99/96 run 27 threads 483/96 root 61% scratch 251 GB
    epyc14 admits 150 GB (avail 305, reserve 0, fresh 0, peak 118.1) load 79/96 run 22 threads 778/96 root 66% scratch 259 GB
    intel3 admits 74 GB (avail 188, reserve 0, fresh 0, peak 0) load 165/112 waiters 1:110 GB oldest 0.0 h run 38 threads 981/112 root 69% scratch 150 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 16:13:19 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 16:13:22 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 16:13:57 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 16:13:57 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 16:14:24 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc10 (most free memory)
    2026-12-24 16:15:28 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 15:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 15:27 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1543035-1798154842 on tolerant-swine: rc=3 after 20 s, ended 15:27:36, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_b_v1__pvc5a85fd4__pv38472fb8/r1/rb/check.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_b_v1__pvc5a85fd4__pv38472fb8/r1/rb --mem 63 --threads 8 -- python3  | class=NO-PATTERN cause=OT-RUN-EVIDENCE
- 2026-12-24 15:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2444301-1798154913 on outgoing-giraffe: rc=127 after 52 s, ended 23:29:19 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/t9ext_c/gen/launch_cts2.log, cmd: --mem 48 --threads 8 --hosts epyc8 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/t9ext_c/gen/ds | class=SETUP cause=bash: run_kit.sh: No su
- 2026-12-24 15:29 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1591): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 15:30 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t1 3_3_place_gp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_b2t1s/kit/gen/svc_lo_dsdv_svc_rs__t1/smell_review/3_3_place_gp-1224-1530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix n
- 2026-12-24 15:31 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 15:32 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 GRT on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C5/gen/dsdv_slice_c1x_C__t4/vis_review/grt-1224-1530PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:
- 2026-12-24 15:33 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 23:33Z: MemAvailable 176 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 15:33 PST FLEET-FIX [FLEET-FIX -> COORD] 23:33Z epyc9 scratch2 free 321.4 GB (+9.8 GB/h since watch start); epyc8 scratch2 free 251 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 15:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1204853-1798152929 on ubuntu: rc=137 after 2323 s, ended 15:34:02, log none, cmd: --mem 48 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_pk/trial_rst5_ftfix_blk/gen -- b | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./svc_hi_dsdv_svc_rs__t5/review/ppr.log: ot-run: -> epyc8 ./svc_hi_dsdv_svc_rs
- 2026-12-24 15:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4009157-1798153738 on ubuntu: rc=137 after 1524 s, ended 15:34:05, log none, cmd: --mem 48 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6_blk/gen -- bash /srv/opental | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./svc_hi_dsdv_svc_rs__t6/run_cts.log: [INFO CTS-0037] Total number of delay bu
- 2026-12-24 15:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1874728-1798155231 on tolerant-swine: rc=1 after 39 s, ended 15:34:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_rstg/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_rstg -- env OT_AUTO_EXPORT=0 py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN
- 2026-12-24 15:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1866542-1798155226 on tolerant-swine: rc=1 after 55 s, ended 15:34:37, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_qbank_S/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_qbank_S -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT 
- 2026-12-24 15:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1861711-1798155223 on tolerant-swine: rc=1 after 78 s, ended 15:34:56, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_node_NNfd/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_node_NNfd -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NO
- 2026-12-24 15:42 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-2743962-1798155383 on outgoing-giraffe: rc=1 after 397 s, ended 23:42:46, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/t7bind/bind.log, cmd: --mem 80 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/t7bind -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log: F
- 2026-12-24 15:43 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-1602253-1798141178 on ubuntu: rc=1 after 14660 s, ended 15:43:54, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_pv_v2e.run.log, cmd: --mem 55 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_pv_v2e/so_194048.lo
- 2026-12-24 15:44 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-1207240-1798152933 on outgoing-giraffe: rc=1 after 3283 s, ended 23:44:58, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_bsM4c/dry2/bind.log, cmd: --mem 60 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_bsM4c/dry2 -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1  | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT s
- 2026-12-24 15:45 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-2947879-1798155822 on outgoing-giraffe: rc=1 after 113 s, ended 23:45:25, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/t7bind/bind2.log, cmd: --mem 80 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/t7bind -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind2.log: ValueE
- 2026-12-24 15:46 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): chk check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 15:46 PST RENDER [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_g3/gen/hd_lep0N/vis_review/place-gp-1224-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-24 15:47 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 23:47Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 15:47 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-210774-1798137360 on tolerant-swine: rc=2 after 18689 s, ended 15:47:22, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_lepz/armb_lepz/gen/launch.log, cmd: --mem 65 --threads 12 --hosts intel2 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_lepz/armb_le | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./launch.log:
- 2026-12-24 15:47 PST RENDER [SMELL-WATCH -> QC-SLW-PROOF; cc COORD] 1 checkpoint render(s) started: slw_st_a_v2 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb5run1/gen/slw_st_a_v2__clf4365a62/vis_review/grt-1224-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-24 15:47 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-2586857-1798155153 on outgoing-giraffe: rc=143 after 882 s, ended 23:47:09, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc/cmp.log, cmd: --mem 60 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc -- bash /srv/opentallas-scratch2/claude/TOOLFIX-re | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidenc
- 2026-12-24 15:48 PST DIED [SIGN-QC-REST] ot-run otrun-loved-redfish-3087285 on loved-redfish: rc=78 after 8 s, ended 23:48:25, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbf_q00__cl870de686/so/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbf_q00__cl870de686/so --mem 40 --threads 8 -- python3 -I /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentalla
- 2026-12-24 15:48 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t2 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t2/vis_review/place-gp-1224-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-
- 2026-12-24 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 15:52 PST: 221 running jobs, PROGRESSING 206, PLATEAU 2, SLOW 10, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 15:53 PST FLEET-FIX [FLEET-FIX -> COORD] 23:53Z epyc9 scratch2 free 369.1 GB (+11.3 GB/h since watch start); epyc8 scratch2 free 236 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 15:54 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3092841-1798140972 on tolerant-swine: rc=3 after 15498 s, ended 15:54:23, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf3/slice_station__t42__cl4bd1432c/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf3/slice_station__t42__cl4bd1432c/rb --mem 72 --threads 8 -- python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r
- 2026-12-24 15:54 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2053103-1798152055 on renewed-glider: rc=3 after 4429 s, ended 23:54:40, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/rb.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/rb --mem 64 --threads 8 -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route_binding
- 2026-12-24 15:55 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1743314-1798153749 on outgoing-giraffe: rc=2 after 2783 s, ended 23:55:26, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kitn3/bindn3.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innern3.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitn3/bindn3.log: bind: pla
- 2026-12-24 15:56 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1741658-1798153747 on outgoing-giraffe: rc=2 after 2856 s, ended 23:56:37, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kitn2/bindn2.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innern2.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitn1/bindn1.log: bind: pla
- 2026-12-24 15:56 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1744873-1798153751 on outgoing-giraffe: rc=2 after 2855 s, ended 23:56:40, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kitn1/bindn1.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innern1.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitn2/bindn2.log: ot-run: R
- 2026-12-24 15:58 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3506019-1798143064 on civil-redfish: rc=137 after 13677 s, ended 23:58:55, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/armb_c3xb7/gen/launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/armb_c | class=OOM cause=SIGKILL (rc 137), memory limi
- 2026-12-24 16:00 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1586256-1798156827 on civil-redfish: rc=10 after 10 s, ended 00:00:33 env=wave+6, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/t5_do3place.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_band/kit/gen/svc_lo_dsdv_svc_rs__t5 --stage /srv/o | class=SETUP cause=FAIL_PREFLOOR stage resume: goal do-3_place un
- 2026-12-24 16:01 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 16:01 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1628): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 16:01 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t4C5 5_1_grt [GRT] epyc14: overflow 1077 at iteration 10 (> 1000 at iteration >= 10); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C5/gen/dsdv_slice_c1x_C__t4/smell_review/5_1_grt-1224-1601PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-12-24 16:02 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2767350-1798156267 on tolerant-swine: rc=1 after 668 s, ended 16:02:11, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_v41_rom_elem_q_qxpq_w10_gb_hw/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_v41_rom_elem_q_qxpq_w10_gb_hw --  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-24 16:02 PST RENDER [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/HEAD-REBUILD/arm2_cts/gen/hd_lep0N/vis_review/place-gp-1224-1600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, n
- 2026-12-24 16:02 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1650738-1798156944 on civil-redfish: rc=10 after 10 s, ended 00:02:29 env=wave+6, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/t5_do3place2.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_band/kit/gen/svc_lo_dsdv_svc_rs__t5 --hosts epyc10 | class=SETUP cause=FAIL_PREFLOOR stage resume: goal do-3_place u
- 2026-12-24 16:02 PST DIED [DIE-QC2] ot-run oth-ubuntu-3015305-1798155972 on outgoing-giraffe: rc=143 after 994 s, ended 00:02:40, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4b_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cl | class=BIND-FAIL cause=EMIT 1/1 types (done, 102 s)
- 2026-12-24 16:02 PST DIED [DIE-QC2] ot-run oth-ubuntu-1201593-1798155969 on civil-redfish: rc=143 after 999 s, ended 00:02:43, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4a_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=BIND-FAIL cause=EMIT 1/1 types (done, 86 s)
- 2026-12-24 16:02 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-955887-1798155386 on civil-redfish: rc=1 after 1594 s, ended 00:02:54 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t42/D/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t42/D --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_L | class=DESIGN-FAIL cause=- hold_ff: NOT RUN | e
- 2026-12-24 16:03 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-4021191-1798135820 on civil-redfish: rc=2 after 21205 s, ended 00:03:41 env=wave+6, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_b2t1s/place_own.out, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_b2t1s/kit/gen/svc_lo_dsdv_svc_rs__t1 --stage /srv/o | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-24 16:03 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/pvt1_b2_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1/vis_review/place-gp-1224-1600PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your 
- 2026-12-24 16:03 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1682602-1798157014 on civil-redfish: rc=10 after 12 s, ended 00:03:40 env=wave+6, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/t5_do3place3.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_band/kit/gen/svc_lo_dsdv_svc_rs__t5 --hosts epyc10 | class=SETUP cause=FAIL_PREFLOOR stage resume: goal do-3_place u
- 2026-12-24 16:03 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1504827-1798152409 on mighty-parakeet: rc=1 after 4630 s, ended 00:03:51, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16w/so.log, cmd: --mem 50 --threads 8 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16w -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence=.
- 2026-12-24 16:04 PST DIED [svc_lo_helper_rows] ot-run oth-ubuntu-3178443-1798157003 on mighty-parakeet: rc=1 after 54 s, ended 00:04:12, log /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6r15g/bind.out, cmd: --mem 54 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6r15g -- sg ubuntu -c env PYTHONDONTWRITEBYTEC | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expe
- 2026-12-24 16:05 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t2 PLACE-GP: WNS -4391.1 ps, TNS -3173449, 2444 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t2/vis_review/place-gp-1224-1545PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 16:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 198 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 136, 'NO-DATA': 41, 'KEEP': 9, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 dsdv_slice_c1x_C__t4 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1077 at round 10 > 1000] 
- 2026-12-24 16:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 16:08 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3937360-1798135580 on civil-redfish: rc=2 after 21714 s, ended 00:08:06 env=wave+6, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10sp4i/route.launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10sp4i/gen -- bash | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./d
- 2026-12-24 16:09 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 00:09Z: MemAvailable 318 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 16:09 PST DIED [DIE-QC2] ot-run oth-ubuntu-3425285-1798156841 on outgoing-giraffe: rc=143 after 566 s, ended 00:09:59, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4b_i_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cl | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 16:09 PST DIED [DIE-QC2] ot-run oth-ubuntu-1597366-1798156838 on civil-redfish: rc=143 after 565 s, ended 00:09:59, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4a_i_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 16:10 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3341296-1798157406 on mighty-parakeet: rc=3 after 10 s, ended 00:10:10, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rb72/ot_s81sl_leaf__t12/rb.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rb72/ot_s81sl_leaf__t12 --mem 72 --threads 8 -- python3 -I /srv/opentalla | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom e8f56012eb
- 2026-12-24 16:10 PST DIED [HEAD-START-SOLVE] ot-run oth-ubuntu-3033355-1798156002 on outgoing-giraffe: rc=1 after 1453 s, ended 00:10:43, log /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/t7bind/bind3.log, cmd: --mem 80 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-START-SOLVE/t7bind -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind3.log
- 2026-12-24 16:11 PST DIED [M11-SVC-HI] ot-run otrun-outgoing-giraffe-3447585 on outgoing-giraffe: rc=1 after 577 s, ended 00:11:01, log none, cmd: --hosts epyc8 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/M11-SVC-HI -- docker run --rm --user 1000:1000 -v /sr | class=NO-LOG cause=rc 1 after 577 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 16:14 PST FLEET-FIX [FLEET-FIX -> COORD] 00:14Z epyc9 scratch2 free 356.1 GB (+10.8 GB/h since watch start); epyc8 scratch2 free 214 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1

