# COORD snapshot 2026-12-24 01:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9f514288e3c5

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 31 live
- FLOW-HEALTH-1 agent ? last post 2026-12-24 01:14 ALERT
- FLEET-FIX agent ? last post 2026-12-24 01:12 FLEET-FIX
- HEAD-DRC-FIX agent ? last post 2026-12-24 01:11 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 01:10 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 01:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 01:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 01:07 STATE
- DIE-QC2 agent ? last post 2026-12-24 01:06 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 01:06 STATUS
- CLOSURE-SVC-LO agent ? last post 2026-12-24 01:06 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 01:04 DIED
- SIGN-HEAD agent ? last post 2026-12-24 01:04 DIED
- SMELL-WATCH agent ? last post 2026-12-24 01:01 SMELL
- private agent ? last post 2026-12-24 00:59 DIED
- SIGN-KV2 agent ? last post 2026-12-24 00:55 DIED
- PIN-GAP agent ? last post 2026-12-24 00:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 00:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-24 00:50 ALERT
- DIE-HEAD-PIPE agent ? last post 2026-12-24 00:45 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 00:45 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-24 00:39 ALERT
- M11-SVC-HI agent ? last post 2026-12-24 00:39 DIED
- SIGN-S81 agent ? last post 2026-12-24 00:35 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 00:29 DIED
- TRUTH-RECHECK agent ? last post 2026-12-24 00:21 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 00:20 DIED
- VIEW-CANARY agent ? last post 2026-12-24 00:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-24 00:17 HOURLY
- WS-DISK agent ? last post 2026-12-24 00:10 FLEET-FIX
- KV-WIDE agent ? last post 2026-12-24 00:03 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 00:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 01:15 PST)
count_hourly (row 2026-12-24 01:05): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 20 (cbn_q00__cldbcda913, +19) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 70 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (315.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.4h) · owner S81-INT-R3
- [ ] STALE.KV 65 (cores 2, types 63) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1080.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (315.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (314h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (285.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (246.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3351 commits / missing none
- TOOLS-LAG qwen_kvsys 3895 commits / missing none
- TOOLS-LAG s81 3895 commits / missing none
- TOOLS-LAG s81_head 10 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 01:05 | tolera L77.69/112 units0 free115G | loved- L135.55/96 units33 free291G | outgoi L111.63/96 units32 free443G | renewe L33.29/96 units30 free92G | civil- L64.66/96 units37 free302G | mighty L51.99/96 units20 free177G | exact- L127.37/96 units37 free488G | helped L116.24/112 units29 free97G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    01:15:22 up 60 days, 20:55, 259 users,  load average: 72.46, 69.24, 66.43

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 127 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 41 GB (avail 268, reserve 130.4, fresh 0, peak 48.3) load 124/96 waiters 1:48 GB oldest 0.0 h run 32 threads 350/96 root 64% scratch 273 GB
    epyc8 admits 161 GB (avail 322, reserve 0, fresh 0, peak 432.3) load 102/96 waiters 2:100 GB oldest 0.1 h run 32 threads 318/96 root 72% scratch 437 GB
    epyc9 admits 266 GB (avail 484, reserve 0, fresh 0, peak 109.2) load 82/96 run 39 threads 540/96 root 66% scratch 68 GB DRAINING (68 of 90 GB, new job dirs refu
    epyc10 admits 166 GB (avail 410, reserve 0, fresh 0, peak 403.5) load 62/96 waiters 10:685 GB oldest 1.3 h run 36 threads 420/96 root 69% scratch 284 GB
    epyc13 admits 208 GB (avail 627, reserve 237.3, fresh 0, peak 133.6) load 72/96 run 30 threads 285/96 root 60% scratch 150 GB
    epyc14 admits 131 GB (avail 277, reserve 0, fresh 0, peak 26.3) load 128/96 run 33 threads 437/96 root 60% scratch 509 GB
    intel3 admits 58 GB (avail 164, reserve 0, fresh 0, peak 197.3) load 132/112 run 29 threads 691/112 root 69% scratch 91 GB
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 01:14:24 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 01:14:27 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 01:14:30 PST AUTOPILOT: KIT-WAVE CONFIG-DRIFT autopilot/kit_wave.json differs from origin/coord/state for 2 ticks (9 min), content 557fcd0fff61
    2026-12-24 01:15:01 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 01:15:01 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 01:15:03 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:07880e1bdcb6 -> tools:432d5e4dd3ee (rt 6e66ef9ba860): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 00:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 302c490acc00 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 00:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 92 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:31 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_t6rsa 5_1_grt [SILENT] epyc13: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the
- 2026-12-24 00:31 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2275693 on mighty-parakeet: rc=78 after 0 s, ended 08:30:53, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 -- bash -c [ -f /srv/opentall | class=NOT-RUN cause=NOT-RUN every re
- 2026-12-24 00:31 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): ptB 3_3_place_gp [PLACE] epyc13: timing-driven repair looping: 17 timing-driven passes (> 8); render epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/smell_review/3_3_place_gp-1224-0030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-24 00:31 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1219): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1034866-1798101082 oth-ubuntu-103605
- 2026-12-24 00:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 93 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:32 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): armb_t4X4 sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | armb_t8Xc sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-24 00:33 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl19bb38ef_1224032425/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1224-0030PST (floorplan.png, density.p
- 2026-12-24 00:33 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 97 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:35 PST DIED [SIGN-S81] ot-run otrun-mighty-parakeet-2396797 on mighty-parakeet: rc=78 after 1 s, ended 08:35:02, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/hrow/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/hrow --mem 24 --threads 8 -- python3 ../tf919s/tools/die_plan/signoff.py  | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-STA
- 2026-12-24 00:36 PST FLEET-FIX [FLEET-FIX -> COORD] 08:36Z epyc9 scratch2 free 45.9 GB (+0.8 GB/h since watch start); epyc8 scratch2 free 576 GB; epyc9 root 156 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 00:38 PST DIED [private] ot-run oth-ubuntu-3503125-1798101458 on outgoing-giraffe: rc=2 after 52 s, ended 08:38:24, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e -- env OT_REPO_ROOT=/bind_s4 OT_PL | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: bind: TREE-PRECH
- 2026-12-24 00:39 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 116769a32105: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 00:39 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-264782-1798096581 on renewed-glider: rc=1 after 6200 s, ended 08:39:26, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl95cd1d0c/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl95cd1d0c --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - ho
- 2026-12-24 00:39 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3506708-1798060080 on mighty-parakeet: rc=21 after 41504 s, ended 08:39:37 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t6rsa -- bash -c docker run --r | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun_rr.log:
- 2026-12-24 00:41 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 08:41Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 00:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:42Z: MemAvailable 387 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 00:45 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3901127-1798099476 on civil-redfish: rc=143 after 2462 s, ended 08:45:34, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_rt/route_B.log, cmd: --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_rt --hosts epyc10 -- python3 -B /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-24 00:45 PST DIED [private] ot-run oth-ubuntu-800799-1798101548 on civil-redfish: rc=1 after 395 s, ended 08:45:38, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim2/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim2 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_T
- 2026-12-24 00:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_v2_nc_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1224-0045PST (rendering) | svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h);
- 2026-12-24 00:46 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-937283-1798101786 on civil-redfish: rc=1 after 196 s, ended 08:46:17, log none, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fe2fix/geo --mem 40 --disk 2 --threads 2 -- bash /srv/opentallas-scratch2/ | class=NO-LOG cause=rc 1 after 196 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:46 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): out2 deck_pin [SILENT] epyc9: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 00:46 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: so_2890515_tt_21735 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t4o3/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/grt-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: 
- 2026-12-24 00:47 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: slw-sc-v1--cl64543eaf--cl5e017c6f-dump PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc2/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there).
- 2026-12-24 00:47 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: glue PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/vis_review/place-gp-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; la
- 2026-12-24 00:48 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_lepw_mu_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/armb_lepwM2/gen/dsdv_slice_lepw_mu_C__t1/vis_review/place-gp-1224-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/O
- 2026-12-24 00:48 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1075674-1798102024 on civil-redfish: rc=1 after 101 s, ended 08:48:43, log none, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fe2fix/geo --mem 40 --disk 2 --threads 2 -- bash /srv/opentallas-scratch2/ | class=NO-LOG cause=rc 1 after 101 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:49 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl19bb38ef PLACE-GP: WNS -718.8 ps, TNS -574509, 977 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl
- 2026-12-24 00:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 188 containers {'NO-PROGRESS': 1, 'YOUNG': 146, 'NO-DATA': 31, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 dsdv_slice_lepe_mu_C__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.2354 vs 0.2153 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S
- 2026-12-24 00:49 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1135260-1798102133 on civil-redfish: rc=1 after 51 s, ended 08:49:40, log none, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/fe2fix/geo --mem 40 --disk 2 --threads 2 -- bash /srv/opentallas-scratch2/ | class=NO-LOG cause=rc 1 after 51 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10960 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 00:52 PST: 196 running jobs, PROGRESSING 179, PLATEAU 2, SLOW 9, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 00:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc13 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc9: rt/current e46b3d1cbc8f != hub 37690721dcde. Any live fix must
- 2026-12-24 00:54 PST DIED [PIN-GAP] ot-run oth-ubuntu-2836357-1798102415 on mighty-parakeet: rc=134 after 65 s, ended 08:54:35, log /srv/opentallas-scratch2/claude/PIN-GAP/census/job.log, cmd: --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PIN-GAP/census --mem 8 -- docker run --rm --network none -u 1000:1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./job.log: /w/run.sh: line 1: 7 Aborted /Op
- 2026-12-24 00:55 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1532470-1798102458 on tolerant-swine: rc=1 after 54 s, ended 00:55:10, log /srv/opentallas-scratch2/claude/SIGN-KV2/signeddrc1224/w/qkd_hr_phy_pad/ot-run.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/signeddrc1224/w/qkd_hr_phy_pad --hosts intel2 -- bash /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-24 00:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T00:29:00-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 00:57 PST FLEET-FIX [FLEET-FIX -> COORD] 08:57Z epyc9 scratch2 free 66.0 GB (+2.1 GB/h since watch start); epyc8 scratch2 free 475 GB; epyc9 root 152 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 00:59 PST DIED [private] ot-run oth-ubuntu-3535111-1798101532 on outgoing-giraffe: rc=2 after 1259 s, ended 08:59:46, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_q00e -- env OT_REPO_ROOT=/srv/opentalla | class=BIND-FAIL cause=bind: 16 WARN-OUT-OF-SCOPE finding(s) on typ
- 2026-12-24 01:00 PST SMELL [SMELL-WATCH -> QC-KRUN; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc7: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 01:01 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): cbx_q10__cl89936551_h deck_pin [SILENT] intel2: log silent 6.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 01:01 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t7 gen_lint_yosys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 01:02 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1321116-1798097936 on outgoing-giraffe: rc=1 after 5605 s, ended 09:02:08, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc/submit_ctl.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_ctl.log: - d
- 2026-12-24 01:02 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1784241-1798099062 on loved-redfish: rc=1 after 3880 s, ended 09:02:10, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pve230954c/submit_ctl.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pve230954c --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_ctl.log: - drc:
- 2026-12-24 01:03 PST DIED [DIE-QC2] ot-run oth-ubuntu-1532759-1798102778 on civil-redfish: rc=2 after 239 s, ended 09:03:34, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/vwcseat/bind19/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_ | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv
- 2026-12-24 01:03 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1240): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1034866-1798101082 oth-ubuntu-103605
- 2026-12-24 01:04 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2861351-1798102471 on mighty-parakeet: rc=1 after 584 s, ended 09:04:11, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/soG.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk --mem 34 --threads 8 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./soG.log: - hold_ff: FAIL WNS -33.27 ps < 
- 2026-12-24 01:04 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3173382-1798103061 on mighty-parakeet: rc=4 after 6 s, ended 09:04:23, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_eco_r15/eco/chain.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_eco_r15/eco --mem 60 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=4; job log t
- 2026-12-24 01:06 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2049552-1798102960 on tolerant-swine: rc=1 after 223 s, ended 01:06:20, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/hrow/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/hrow --mem 91 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN-S81 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | eviden
- 2026-12-24 01:06 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3825801-1798026786 on mighty-parakeet: rc=21 after 76411 s, ended 09:06:34 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T2wA/handoff_grt.log, cmd: --mem 96 --threads 16 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T2wA/kit/g | class=CANCEL cause=OT-RUN-EVIDENCE
- 2026-12-24 01:06 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T00:29:00-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 01:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-4139696-1798102780 on outgoing-giraffe: rc=2 after 426 s, ended 09:06:40, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/vwcseat/bind92/bind.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /
- 2026-12-24 01:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 01:07 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-529244-1798103093 on renewed-glider: rc=3 after 170 s, ended 09:07:40, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t3sp.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_lepw8.log: DONE; job log tail: .
- 2026-12-24 01:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc9: rt/current e46b3d1cbc8f != hub 37690721dcde
- 2026-12-24 01:10 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2276838-1798103397 on renewed-glider: rc=1 after 7 s, ended 09:10:01, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad --mem 32 --threads 8 -- docker run --rm --network none -- | class=TOOL-TRACEBACK cause=Error: route.tcl, 213 OT_HEI_ROUT
- 2026-12-24 01:10 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3316570-1798103403 on mighty-parakeet: rc=3 after 8 s, ended 09:10:07, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t27/s2.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t27 --mem 100 --threads 16 -- env OT_AUTO | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit/s2close_r1
- 2026-12-24 01:11 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2313984-1798103467 on renewed-glider: rc=1 after 13 s, ended 09:11:17, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv_qkd_hr_phy_pad --mem 32 --threads 8 -- docker run --rm --network none -- | class=TOOL-TRACEBACK cause=Error: route.tcl, 213 OT_HEI_ROU
- 2026-12-24 01:12 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 09:12Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 01:14 PST ALERT [FLOW-HEALTH-1 -> COORD] kit_wave.json DRIFT: the working autopilot/kit_wave.json (sha1 557fcd0fff61) differs from origin/coord/state for 2 ticks (9 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json

