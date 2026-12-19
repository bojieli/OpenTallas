# COORD snapshot 2026-12-19 15:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4913d2f7347b

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-19 15:29 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-19 15:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-19 15:17 ALERT
- SMELL-WATCH agent ? last post 2026-12-19 15:16 SMELL
- AUTO-CLOSE agent ? last post 2026-12-19 15:08 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-19 14:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-19 14:30 NOTICE
- S81-DSDV-XSTREET agent ? last post 2026-12-19 14:27 DIED
- KV-PV-REBUILD agent ? last post 2026-12-19 14:13 DIED
- CLOSURE-DSDV-A agent ? last post 2026-12-19 13:52 DIED
- S81-SVC-PLAN agent ? last post 2026-12-19 13:13 DIED
- SIGNOFF-CENSUS agent ? last post 2026-12-19 13:09 DIED
- kw43-wave-1109n agent ? last post 2026-12-19 13:06 DIED
- hub-git-sync agent ? last post 2026-12-19 13:02 FLEET
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-19 12:41 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-19 15:30 PST)
count_hourly (row 2026-12-19 15:05): signed any plan 641 | current plan 501 | deferred re-sign 19 (head 1, kv 2, qc 11, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 13 (cbn_q00__cldbcda913, +12) · held by die owner (plan event pending) 3 (sle_su_l1__clc6d66f5b, +2) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · running 1
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (209.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (209.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (209.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (209.6h) · owner QC-PLAN
- [ ] STALE.KV 54 (cores 0, types 54) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 9, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, unowned 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (209.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (208.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (179.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (140.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (69.4h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2461 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 7526 taps in 86 types, 43 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-19 15:05 | tolera L474.11/112 units0 free244G | loved- L406.81/96 units32 free2956G | outgoi L420.58/96 units41 free339G | renewe L295.33/96 units46 free1057G | civil- L20.85/96 units10 free626G | mighty L9.94/96 units8 free2937G | exact- L67.59/96 units13 free1798G | helped L248.08/112 units26 free151G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  77% /
    15:30:31 up 56 days, 11:10, 208 users,  load average: 481.63, 493.88, 492.59

## ot-run status
    ot-run status: localhost admits 0 GB (avail 55, reserve 0, fresh 0, peak 0) load 482/112 waiters 21:289 GB oldest 0.2 h run 50 threads 466/112 root 77% scratch 
    epyc7 admits 0 GB (avail 59, reserve 0, fresh 0, peak 63.2) load 418/96 waiters 33:2333 GB oldest 6.6 h run 32 threads 430/96 root 55% scratch 2955 GB
    epyc8 admits 0 GB (avail 62, reserve 0, fresh 0, peak 136.9) load 410/96 waiters 2:96 GB oldest 0.1 h run 41 threads 384/96 root 68% scratch 343 GB
    epyc9 admits 70 GB (avail 182, reserve 0, fresh 0, peak 261.5) load 245/96 waiters 1:48 GB oldest 0.0 h run 44 threads 606/96 root 69% scratch 1045 GB
    epyc10 admits 480 GB (avail 653, reserve 0, fresh 0, peak 255.9) load 17/96 run 11 threads 250/96 root 55% scratch 624 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 374 GB (avail 650, reserve 0, fresh 0, peak 551.4) load 60/96 run 13 threads 576/96 root 20% scratch 1791 GB
    intel3 admits 25 GB (avail 113, reserve 0, fresh 0, peak 60.5) load 254/112 run 26 threads 346/112 root 8% scratch 150 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 285 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/review: 15:
    ot-run status: BLOCKED 270 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/vis_review/
    ot-run status: BLOCKED 269 min SIGNOFF-CENSUS /srv/opentallas-scratch2/claude/SIGNOFF-CENSUS/restage/restore/ot_s81sl_leaf__t15/kit/smell_review/stage2_queue.si
    ot-run status: BLOCKED 255 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t5x_m11/gen/dsdv_slice_c1x_C__t5/smell_review/3_5_place_dp
    ot-run status: BLOCKED 255 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/iqx_m11/gen/dsdv_slice_iq_C__t1/smell_review/4_1_cts-1219-
    ot-run status: BLOCKED 240 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t1x_m11/gen/dsdv_slice_c1x_C__t1/smell_review/4_1_cts-1219
    ot-run status: BLOCKED 240 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/c3xx_m11/gen/dsdv_slice_c3x_C__t1/smell_review/3_5_place_d
    ot-run status: BLOCKED 195 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/t9_halo/halo/kit/smell_review/3_5_place_dp-1219-1215PST: 15:29 --di
    ot-run status: BLOCKED 179 min S81-LEAF-OVF /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t5/armB_relayout/kit/gen/ot_s81sl_leaf__t5/smell_review/stage2_queue.si
    ot-run status: BLOCKED 150 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t10x_m11/gen/dsdv_slice_c1x_C__t10/smell_review/3_5_place_
    ot-run status: BLOCKED 150 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/iq_ins/gen/dsdv_slice_iq_C__t1/smell_review/5_2_route-1219-1300PST:
    ot-run status: BLOCKED 150 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/lepwx_m11/gen/dsdv_slice_lepw_mu_C__t1/smell_review/4_1_ct
    ot-run status: BLOCKED 135 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/smell_revie
    ot-run status: BLOCKED 125 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_i15m11/gen/kv3_pv_v4n: 15:29 --disk 20 GB (default); epyc10: n
    ot-run status: BLOCKED 125 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_i15m9/gen/kv3_pv_v4n: 15:20 --disk 20 GB (default); epyc10: no
    ot-run status: BLOCKED 124 min KV-HUBC /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/pri
    ot-run status: BLOCKED 124 min KV-HUBC /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/pri
    ot-run status: BLOCKED 120 min S81-OVFSTOP-10 /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t8x_m11/gen/dsdv_slice_c1x_C__t8/smell_review/4_1_cts-1219
    ot-run status: BLOCKED 120 min SIGNOFF-CENSUS /srv/opentallas-scratch2/claude/SIGNOFF-CENSUS/restage/restore/ot_s81sl_leaf__t17/kit/smell_review/stage2_queue.si
    ot-run status: BLOCKED 105 min SIGNOFF-CENSUS /srv/opentallas-scratch2/claude/SIGNOFF-CENSUS/restage/restore/ot_s81sl_leaf__t16/kit/smell_review/stage2_queue.si

## KIT-WAVE (autopilot log, last 6)
    2026-12-19 15:30:07 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-19 15:30:31 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 
    2026-12-19 15:30:32 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t3: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-19 15:30:32 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_lo_dsdv_svc_rs__t4: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-19 15:30:33 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc10 670e96a4501da576: ERROR FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bin
    2026-12-19 15:30:33 PST AUTOPILOT: KIT-WAVE bind preflight qwen_kvsys UNKNOWN (fail closed, rows not launched): FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/R

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-19 13:44 PST DIED [S81-DSDV-XSTREET] ot-run oth-ubuntu-3562511-1797685412 on ubuntu: rc=21 after 31253 s, ended 13:44:07, log /tmp/xstreet-tools/appair_m9.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/ApPair/m9/gen -- bash run_kit.sh /srv/opentallas | class=CANCEL cause=make: *** [Makefile:585: /work/run/results/asap7/dp_dsdv_slice_lepw_mus_C__t1
- 2026-12-19 13:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T13:34:20-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 13:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, SIGNOFF-CENSUS, COORD; cc S81-INT-R3] 1 kit-class(es): kit stage2_queue.signoff-census [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/SIGNOFF-CENSUS/restage/restore/ot_s81sl_leaf__t16/kit/smell_review/stage2_queue.signoff-census-1219-1345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the struc
- 2026-12-19 13:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-140161-1797715526 on civil-redfish: rc=1 after 1310 s, ended 21:47:12, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p2__t1__cl0045af7b__pva2793873/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p2__t1__cl0045af7b__pva2793873 - | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-19 13:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T13:47:14-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 13:52 PST DIED [CLOSURE-DSDV-A] ot-run oth-ubuntu-3642025-1797698181 on tolerant-swine: rc=1 after 18988 s, ended 13:52:47 env=wave+0, log /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/iq_pair/m11ctl.launch.log, cmd: --mem 48 --threads 8 --hosts intel2 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/iq_pair -- env OT_ORFS_IMA | class=ROUTE-FAIL cause=make: *** [Makefile:585
- 2026-12-19 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-19 13:52 PST: 203 running jobs, PROGRESSING 166, PLATEAU 0, SLOW 24, NO-PROGRESS 13, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-19 13:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T13:47:14-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 13:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T13:47:14-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:00 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-632141-1797716201 on mighty-parakeet: rc=1 after 1410 s, ended 22:00:07, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t32/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t32 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-19 14:00 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:00:12-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:00 PST SMELL [SMELL-WATCH -> CLOSURE-DSDV-B; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t1 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/CLOSURE-DSDV-B/t1x_d02/gen/dsdv_slice_c1x_C__t1/smell_review/4_1_cts-1219-1400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT
- 2026-12-19 14:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 2 kit-class(es): t5x_m11 4_1_cts [CTS] intel2: CTS stage 2.1 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t5x_m11/gen/dsdv_slice_c1x_C__t5/smell_review/4_1_cts-1219-1400PST (rendering) | t7x_m11 4_1_cts [CTS] intel2: CTS stage 2.1 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/S
- 2026-12-19 14:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 196 containers {'NO-PROGRESS': 7, 'YOUNG': 57, 'NO-DATA': 22, 'KEEP': 94, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-i
- 2026-12-19 14:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:00:12-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:07 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1193319-1797716848 on civil-redfish: rc=1 after 1231 s, ended 22:07:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 - | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-19 14:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:07:57-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:13 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1473676-1797705524 on tolerant-swine: rc=143 after 13724 s, ended 14:13:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v3_1219054241_nosnap/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_p17m/gen/kv3_pv_v3 --stage /srv/opentallas-scratch2/cla
- 2026-12-19 14:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:07:57-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 191 containers {'NO-PROGRESS': 8, 'YOUNG': 50, 'NO-DATA': 24, 'KEEP': 93, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-i
- 2026-12-19 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-19 14:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:07:57-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:07:57-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:25 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1068260-1797717790 on mighty-parakeet: rc=1 after 1319 s, ended 22:25:05, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t43/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t43 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-19 14:27 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2209531-1797718091 on civil-redfish: rc=1 after 1152 s, ended 22:27:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8 - | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-19 14:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:27:21-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:27 PST DIED [S81-DSDV-XSTREET] ot-run oth-ubuntu-3580467-1797685457 on ubuntu: rc=21 after 33814 s, ended 14:27:32, log /tmp/xstreet-tools/appair_m11.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/ApPair/m11/gen -- bash run_kit.sh /srv/opentalla | class=CANCEL cause=OT-RUN-EVIDENCE ./dsdv_slice_lepw_mus_C__t1/run_grt.log: make: *** [Makefile
- 2026-12-19 14:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:27:21-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:30 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_pt (epyc7 None bind, job 8.8 h): no new non-iteration log line for 7.0 h (cpu idle: hung); last meaningful line 7.0 h ago (3606/3606 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-19 14:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 kit-class(es): kv512x_m11 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/kv512x_m11/gen/dsdv_slice_kv512_C__t1/smell_review/4_1_cts-1219-1431PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-12-19 14:30 PST NOTICE [NOPROG-WATCHDOG -> KV-HUBC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-HUBC/hubC_pt (epyc7 None bind, job 8.8 h): no new non-iteration log line for 7.0 h (cpu idle: hung); last meaningful line 7.0 h ago (3606/3606 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-19 14:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:27:21-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:27:21-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:39 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_col_h9_r2__t1__clb8d86cd5__pv982ec12c: FAILED: pads: RESTORE: the step's database has 285 shorts (short scan FAIL) (0 setup ends, 3318 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 45.16, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -109.35, "internal_hold_ends": 3318, "port_hold_e
- 2026-12-19 14:39 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2349186-1797708310 on mighty-parakeet: rc=3 after 11659 s, ended 22:39:26 env=wave+0, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r2__t1__clb8d86cd5__pv982ec12c/col_h9_r2__t1__clb8d86cd5__pv982ec12c_fz1219b/ot-run.signoff-census.log, cmd: --mem 160 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h
- 2026-12-19 14:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:27:21-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:45 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1429553-1797719130 on mighty-parakeet: rc=1 after 1216 s, ended 22:45:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t46/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t46 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-19 14:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:45:48-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:52 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3241560-1797719401 on civil-redfish: rc=1 after 1362 s, ended 22:52:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079 - | class=DESIGN-FAIL cause=OT-RUN
- 2026-12-19 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-19 14:52 PST: 189 running jobs, PROGRESSING 147, PLATEAU 0, SLOW 29, NO-PROGRESS 13, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-19 14:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:52:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 14:54 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pv7466df46: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 25 GB; cause not classified; pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 5136 internal hold ends still open) | timed from fresh (no record of this database)
- 2026-12-19 14:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:52:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:52:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:05 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T14:52:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:07 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1790726-1797720489 on mighty-parakeet: rc=1 after 1190 s, ended 23:07:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t52/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t52 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-19 15:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T15:08:01-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:08 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_kv3_pc_v1__cl4ea58a5c__r8ef700d7c: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 35 GB; cause not classified; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 33 GB; cause not classified; setup: step failed: i
- 2026-12-19 15:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T15:08:01-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:13 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-122733-1797720775 on civil-redfish: rc=1 after 1263 s, ended 23:13:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a - | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-19 15:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T15:13:56-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:15 PST SMELL [SMELL-WATCH -> SIGNOFF-CENSUS; cc COORD] 1 kit-class(es): kit stage2_queue.signoff-census [SILENT] epyc7: log silent 1.0 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/SIGNOFF-CENSUS/restage/restore/ot_s81sl_leaf__t2/kit/smell_review/stage2_queue.signoff-census-1219-1515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; t
- 2026-12-19 15:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, CLOSURE-DSDV-A, COORD; cc S81-INT-R3] 1 kit-class(es): kit 5_1_grt [SILENT] intel2: log silent 1.0 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/iq_pair/m9/kit/smell_review/5_1_grt-1219-1515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT canc
- 2026-12-19 15:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 kit-class(es): lepex_m11 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/lepex_m11/gen/dsdv_slice_lepe_mu_C__t1/smell_review/4_1_cts-1219-1515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-12-19 15:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-19 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-19 15:17 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-19 15:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T15:13:56-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T15:13:56-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_
- 2026-12-19 15:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T15:13:56-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_

