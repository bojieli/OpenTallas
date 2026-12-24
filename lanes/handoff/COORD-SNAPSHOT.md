# COORD snapshot 2026-12-24 00:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 116769a32105

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 20 live
- SIGN-QC-SLE agent ? last post 2026-12-24 00:29 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 00:29 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 00:29 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 00:28 ALERT
- FLEET-FIX agent ? last post 2026-12-24 00:26 FLEET-FIX
- M11-SVC-HI agent ? last post 2026-12-24 00:22 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 00:21 DIED
- TRUTH-RECHECK agent ? last post 2026-12-24 00:21 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 00:20 ALERT
- S81-COL-STAGE2 agent ? last post 2026-12-24 00:20 DIED
- VIEW-CANARY agent ? last post 2026-12-24 00:18 ALERT
- SMELL-WATCH agent ? last post 2026-12-24 00:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-24 00:17 HOURLY
- private agent ? last post 2026-12-24 00:13 DIED
- WS-DISK agent ? last post 2026-12-24 00:10 FLEET-FIX
- MERGE-QUEUE-1 agent ? last post 2026-12-24 00:07 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 00:05 STATUS
- KV-WIDE agent ? last post 2026-12-24 00:03 DIED
- DIE-QC2 agent ? last post 2026-12-24 00:02 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 00:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 00:30 PST)
count_hourly (row 2026-12-24 00:05): signed any plan 647 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 75 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (314.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.6h) · owner QC-FW
- [ ] STALE.KV 71 (cores 3, types 68) · by owner: OPUS-FIX-KV-PV-R7 24, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, KIT-WAVE-1 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, unowned 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1080.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (314.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (313.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (284.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (245.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (174.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3331 commits / missing none
- TOOLS-LAG qwen_kvsys 3875 commits / missing none
- TOOLS-LAG s81 3875 commits / missing none
- TOOLS-LAG s81_head 32 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 00:05 | tolera L61.66/112 units0 free86G | loved- L123.50/96 units28 free166G | outgoi L95.73/96 units36 free649G | renewe L72.81/96 units36 free35G | civil- L60.64/96 units29 free382G | mighty L16.39/96 units11 free302G | exact- L145.92/96 units35 free362G | helped L130.64/112 units22 free126G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    00:30:26 up 60 days, 20:10, 221 users,  load average: 55.59, 56.60, 63.91

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 86 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 10 GB (avail 165, reserve 75.5, fresh 0, peak 31.4) load 118/96 waiters 11:703 GB oldest 0.3 h run 28 threads 508/96 root 64% scratch 262 GB
    epyc8 admits 88 GB (avail 209, reserve 0, fresh 0, peak 295.9) load 130/96 waiters 17:1028 GB oldest 0.3 h run 35 threads 431/96 root 72% scratch 611 GB
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 19 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 87 GB (avail 288, reserve 0, fresh 0, peak 156.5) load 57/96 waiters 14:898 GB oldest 0.9 h run 32 threads 351/96 root 69% scratch 406 GB
    epyc13 HELD (HOLD DISK-STALL FLEET-FIX 12-23 (COORD rule): epyc13 io PSI full avg300 above 10% or scratch2 free under 150 GB: no new ot-run jobs, running jobs u
    epyc14 admits 44 GB (avail 142, reserve 0, fresh 0, peak 94.5) load 142/96 run 39 threads 451/96 root 60% scratch 431 GB
    intel3 admits 212 GB (avail 400, reserve 0, fresh 0, peak 41.1) load 151/112 run 26 threads 610/112 root 69% scratch 100 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 53 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fe8210_hyb_NOT_FOR_COUNT: 00:28 --disk 20 GB (default); no refusal on the 
    ot-run status: BLOCKED 48 min HEAD-REBUILD /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N: 00:22 --disk 20 GB (default); localhost: scratch disk /srv/openta

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 00:30:08 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/sle_su_l0__cl086d85ba: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for sle_su_l0__cl086d85ba: not held [+7 identical line(s) in the last h
    2026-12-24 00:30:08 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 00:30:08 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/sle_su_l0__cl086d85ba: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-24 00:30:08 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 00:30:08 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 00:30:09 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4735 (every 3, rt tools:ebf8c0): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 23:58 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3807676-1798098983 on renewed-glider: rc=3 after 105 s, ended 07:58:04, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause="max_disp_um": 820.8
- 2026-12-23 23:58 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 89 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:00 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1193): oth-ubuntu-1000542-1798089243 oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-104248
- 2026-12-24 00:00 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:00 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 00:01 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-24 00:01 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2179619-1798099242 on outgoing-giraffe: rc=1 after 78 s, ended 08:01:52, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_lepml/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc8c/bind_lepml -- sg ubuntu -c e | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: 
- 2026-12-24 00:01 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v7 run [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 00:02 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5stft_pvt1_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1/vis_review/place-gp-1224-0000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-24 00:02 PST DIED [DIE-QC2] ot-run oth-ubuntu-1983118-1798098927 on outgoing-giraffe: rc=2 after 447 s, ended 08:02:49, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s5/logs/bind_base.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s5 -- env OT_TOOLSTALE_RT=/srv/opentallas-scratch | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/bind_base.log: bind: pla
- 2026-12-24 00:03 PST DIED [KV-WIDE] ot-run oth-ubuntu-2039823-1798099021 on outgoing-giraffe: rc=1 after 377 s, ended 08:03:15, log /srv/opentallas-scratch2/claude/KV-WIDE/pv3q8b.ot-run.log, cmd: --strict-host --no-spill --hosts epyc8 --mem 64 --threads 4 --disk 20 --max-wait 7200 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_pv/ | class=NO-PATTERN cause=port L2435_0: port geometry ('W', [5282.496, 5293.296], 
- 2026-12-24 00:04 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 86 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:05 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 85 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:05 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T23:31:46-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 00:06 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 0 GB free (step 2 GB: at 0 every lane stops) at 2026-12-24T08:05:01Z. Grew most since the last run: /home/ubuntu/.codex +52119MB; /home/ubuntu/s81colst2 +49685MB; /home/ubuntu/signed-export-1114 +32329MB; /home/ubuntu/PR-REVIEW-3-work +10046MB; /tmp/pytest-of-ubuntu +2089MB; /home/ubuntu/kvhgv3-clone-scripts +6808MB; . Largest session dirs: /
- 2026-12-24 00:06 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 08:06Z epyc9 scratch2 free 32.9 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-24 00:06 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3839563-1798099138 on renewed-glider: rc=143 after 472 s, ended 08:06:46, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-24 00:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 00:07 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:07Z: MemAvailable 246 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 00:08 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 84 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 80 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:09 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 08:09Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 00:10 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (52 GB) at 2026-12-24T08:10:01Z.
- 2026-12-24 00:11 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 82 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:12 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3960852-1798095221 on renewed-glider: rc=1 after 5326 s, ended 08:12:16, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r09/run_plan/submit.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r09/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (
- 2026-12-24 00:13 PST DIED [private] ot-run oth-ubuntu-634866-1798096925 on outgoing-giraffe: rc=1 after 3116 s, ended 08:13:56, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_resign/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_resign --mem 70 --threads 8 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log:
- 2026-12-24 00:14 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 81 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:15 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: glue PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptA/glue/vis_review/place-gp-1224-0015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; la
- 2026-12-24 00:16 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3947602-1798099629 on renewed-glider: rc=143 after 541 s, ended 08:16:06, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-24 00:16 PST FLEET-FIX [FLEET-FIX -> COORD] 08:16Z epyc9 scratch2 free 30.6 GB (-0.3 GB/h since watch start); epyc8 scratch2 free 646 GB; epyc9 root 159 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 00:16 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 GRT on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4/gen/dsdv_slice_c1x_C__t4/vis_review/grt-1224-0015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-24 00:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-24 00:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224055156/gen/slw_su_c__cl92142dac/vis_review/place-gp-1224-0015PST (floorplan.png, density.png
- 2026-12-24 00:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-24 00:17 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4057826-1798095472 on renewed-glider: rc=1 after 4775 s, ended 08:17:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r11b/run_plan/submit.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r11b/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=ot-run: ADVISORY epyc9 (admitted, not
- 2026-12-24 00:18 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 80 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-24 00:18 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-76686-1798096065 on renewed-glider: rc=1 after 4878 s, ended 08:18:56, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r15b/run_plan/submit.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r15b/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (d
- 2026-12-24 00:19 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4150391-1798095697 on renewed-glider: rc=1 after 4664 s, ended 08:19:18, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r19b/run_plan/submit.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r19b/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=ot-run: ADVISORY epyc9 (admitted, not
- 2026-12-24 00:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 11042 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 00:20 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-2600147-1798084362 on outgoing-giraffe: rc=1 after 16701 s, ended 08:20:54, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pv0c1de895/run8.log, cmd: --mem 40 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pv0c1de895 -- python3 -I /srv/opentallas-scratc | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run8.log: MDR
- 2026-12-24 00:21 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-4063047-1798100185 on renewed-glider: rc=143 after 327 s, ended 08:21:46, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_lepw3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1958447-1798100299 on mighty-parakeet: rc=1 after 209 s, ended 08:21:43, log none, cmd: --die --mem 43 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/slw_su_l1__clcc9d0155-9c531766129a -- p | class=NO-LOG cause=rc 1 after 209 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2853744-1798100402 on outgoing-giraffe: rc=1 after 121 s, ended 08:21:49, log none, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/sle_st_a_v1__cl989804f6__cl18eece69-32c9 | class=NO-LOG cause=rc 1 after 121 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-1962821-1798100305 on mighty-parakeet: rc=1 after 210 s, ended 08:21:48, log none, cmd: --die --mem 43 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/coll_ft__cla4a25d77-58a9891160cc -- pyt | class=NO-LOG cause=rc 1 after 210 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:21 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2869387-1798100412 on outgoing-giraffe: rc=1 after 114 s, ended 08:21:52, log none, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dt1224/sle_st_a_v2__pv4242de79-d1fd73cad5de --  | class=NO-LOG cause=rc 1 after 114 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 00:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-875263-1798051820 on tolerant-swine: rc=21 after 48727 s, ended 00:22:20 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2a/otrun_rr.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2a -- bash -c docker run  | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun_rr.log
- 2026-12-24 00:24 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-384880-1798091696 on civil-redfish: rc=1 after 8976 s, ended 08:24:29, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc/submit_gold.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pv0e7b1dcc --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - hol
- 2026-12-24 00:25 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-442016-1798096996 on renewed-glider: rc=1 after 6172 s, ended 08:25:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvffd43fdc/submit_gold.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvffd43fdc --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - ho
- 2026-12-24 00:26 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 08:26Z epyc9 scratch2 free 25.3 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-24 00:27 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 84 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:27 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2173413 on mighty-parakeet: rc=78 after 0 s, ended 08:26:39, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:28 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2187190 on mighty-parakeet: rc=78 after 0 s, ended 08:27:18, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:28 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays e46b3d1cbc8f: RuntimeError: /srv/opentallas-scratch2/claude/rt: 83 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 00:28 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4072572-1798095505 on renewed-glider: rc=1 after 5418 s, ended 08:28:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r03/run_plan/submit2.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_r03/run_plan --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=ot-run: ADVISORY epyc9 (admitted, not
- 2026-12-24 00:28 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2199272 on mighty-parakeet: rc=78 after 0 s, ended 08:28:02, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:29 PST DIED [CLOSURE-SVC-LO] ot-run otrun-mighty-parakeet-2228426 on mighty-parakeet: rc=78 after 0 s, ended 08:29:10, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-IB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=NOT-RUN cause=NOT-RUN every requeste
- 2026-12-24 00:29 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-187105-1798096120 on loved-redfish: rc=1 after 4837 s, ended 08:29:10, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcd986c42/submit_gold.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcd986c42 --mem 80 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_gold.log: - hol
- 2026-12-24 00:29 PST DIED [S81-COLUMNS-1221] ot-run otrun-renewed-glider-1504300 on renewed-glider: rc=78 after 3 s, ended 08:29:51, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/rr4.ot.log, cmd: --mem 90 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e -- /srv/opentallas-scratch2/cl | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch di

