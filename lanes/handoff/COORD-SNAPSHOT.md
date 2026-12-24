# COORD snapshot 2026-12-24 07:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6a34f653119f

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- S81-DSDV-LIVE agent ? last post 2026-12-24 07:44 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 07:43 DIED
- SIGN-HEAD agent ? last post 2026-12-24 07:42 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 07:42 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 07:42 RESULT
- DRC-TRUTH-POOL agent ? last post 2026-12-24 07:41 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 07:40 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 07:39 ALERT
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- FLEET-FIX agent ? last post 2026-12-24 07:34 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-24 07:34 RENDER
- SIGN-QC-SLW agent ? last post 2026-12-24 07:31 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 07:30 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 07:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 07:26 WAIT-STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-24 07:24 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 07:24 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 07:22 DIED
- VIEW-CANARY agent ? last post 2026-12-24 07:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-24 07:17 HOURLY
- SIGN-KV2 agent ? last post 2026-12-24 07:16 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 07:15 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 07:14 STATUS
- hub-coord agent ? last post 2026-12-24 07:14 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 07:07 STATE
- M11-SVC-HI agent ? last post 2026-12-24 07:04 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 07:00 STATE
- HEAD-REBUILD agent ? last post 2026-12-24 06:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 06:52 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-24 06:45 DIED
- private agent ? last post 2026-12-24 06:40 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 06:38 DIED
- W5SIDE agent ? last post 2026-12-24 06:38 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 06:37 DIED
- HEAD-LEP0N agent ? last post 2026-12-24 06:21 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 06:04 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 06:04 DIED
- DIE-QC2 agent ? last post 2026-12-24 06:01 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 05:57 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 05:18 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 05:16 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 05:03 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 05:00 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:56 DIED
- KV-WIDE agent ? last post 2026-12-24 04:48 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 04:47 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 07:45 PST)
count_hourly (row 2026-12-24 07:05): signed any plan 648 | current plan 495 | deferred re-sign 28 (head 2, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c) · running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (321.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.9h) · owner QC-FW
- [ ] STALE.KV 66 (cores 3, types 63) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1087.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (321.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (320.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (292h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (252.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (181.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3543 commits / missing none
- TOOLS-LAG qwen_kvsys 4087 commits / missing none
- TOOLS-LAG s81 4087 commits / missing none
- TOOLS-LAG s81_head 15 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 07:05 | tolera L162.97/112 units0 free333G | loved- L126.18/96 units35 free944G | outgoi L87.48/96 units32 free583G | renewe L71.57/96 units25 free603G | civil- L119.68/96 units29 free459G | mighty L120.89/96 units35 free233G | exact- L167.87/96 units39 free520G | helped L99.12/112 units25 free235G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    07:45:26 up 61 days,  3:25, 263 users,  load average: 172.81, 167.00, 163.21

## ot-run status
    ot-run status: localhost admits 51 GB (avail 277, reserve 0, fresh 0, peak 71.9) load 173/112 waiters 3:174 GB oldest 0.1 h run 36 threads 919/112 root 91% scra
    epyc7 admits 0 GB (avail 196, reserve 169.7, fresh 0, peak 9.2) load 99/96 waiters 7:160 GB oldest 0.1 h run 29 threads 370/96 root 64% scratch 970 GB
    epyc8 admits 0 GB (avail 72, reserve 0, fresh 0, peak 271) load 83/96 waiters 14:523 GB oldest 0.2 h run 29 threads 462/96 root 72% scratch 548 GB
    epyc9 admits 42 GB (avail 140, reserve 0, fresh 0, peak 127.4) load 86/96 waiters 8:466 GB oldest 0.2 h run 26 threads 293/96 root 66% scratch 711 GB
    epyc10 admits 58 GB (avail 163, reserve 0, fresh 0, peak 147.2) load 133/96 waiters 12:682 GB oldest 0.6 h run 26 threads 425/96 root 65% scratch 457 GB
    epyc13 admits 20 GB (avail 202, reserve 96, fresh 0, peak 37) load 162/96 waiters 5:304 GB oldest 0.1 h run 38 threads 515/96 root 61% scratch 184 GB
    epyc14 admits 29 GB (avail 120, reserve 0, fresh 0, peak 34.5) load 179/96 waiters 11:604 GB oldest 0.2 h run 38 threads 629/96 root 64% scratch 468 GB
    intel3 admits 123 GB (avail 264, reserve 0, fresh 0, peak 197.9) load 139/112 waiters 3:204 GB oldest 0.1 h run 30 threads 701/112 root 69% scratch 189 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 16 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/qwen_compute__sle_st_a_v1__cl989804f6__cled3c1d7b__222fd24b: 07:40 -
    ot-run status: BLOCKED 12 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/s81__ot_s81sl_leaf__t37__2181cf1b: 07:44 --disk 8 GB; no refusal on 
    ot-run status: BLOCKED 11 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC/out/drc/s81__col_h9_r2__t1__clce45cab5__pva119e808__13b342ae: 07:44 --disk 8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 07:45:27 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-24 07:45:27 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-24 07:45:28 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc8 -> epyc10 (most free memory)
    2026-12-24 07:45:28 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 07:45:28 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 07:45:29 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 07:24 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1643605-1798123298 on loved-redfish: rc=143 after 2564 s, ended 15:24:14, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w/bindjob6.out, cmd: --mem 64 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/clau | class=CANCEL cause=Terminated python3 -I $TL/bind.py bind $P -
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-renewed-glider-1131537 on renewed-glider: rc=78 after 6 s, ended 15:24:21, log none, cmd: --mem 48 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_bksel_q-ac34039bf1b1/win -- bash -c python3 -I  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_bksel_q-ac3403
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-3827089 on civil-redfish: rc=78 after 8 s, ended 15:24:23, log none, cmd: --mem 48 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_head_eighth_e0-77bf22569002/win -- bash -c pyth | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_head_eighth_e0-77
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-outgoing-giraffe-1788350 on outgoing-giraffe: rc=78 after 9 s, ended 15:24:24, log none, cmd: --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsfd_node_LLd-932488f00d60/win -- bash -c python3 -I | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsfd_node_LLd-9
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-loved-redfish-3037403 on loved-redfish: rc=78 after 8 s, ended 15:24:27, log none, cmd: --mem 48 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_eng_rr_e-e2eb598de76e/win -- bash -c python3 -I | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_eng_rr_e-e2eb598
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-mighty-parakeet-3721782 on mighty-parakeet: rc=78 after 12 s, ended 15:24:30, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsfd_coll_lane_w_safe8_ntf-1dd595852586/win -- bash | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsfd_coll_lane_w
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-renewed-glider-1135611 on renewed-glider: rc=78 after 7 s, ended 15:24:31, log none, cmd: --mem 48 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_gunit_l5-a616430069c6/win -- bash -c python3 -I | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_gunit_l5-a6164
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-outgoing-giraffe-1794485 on outgoing-giraffe: rc=78 after 6 s, ended 15:24:32, log none, cmd: --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81hd_lep_pair-44c8f27e422f/win -- bash -c python | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81hd_lep_pa
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-3835137 on civil-redfish: rc=78 after 8 s, ended 15:24:34, log none, cmd: --mem 48 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__cl16607c7a-f67c843ceb34/win -- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__
- 2026-12-24 07:24 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3808675-1798116004 on tolerant-swine: rc=1 after 9870 s, ended 07:24:30, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2_trim_1224/C2/run/submit.out, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2_trim_1224/C2/run --mem 128 --threads 16 --max-wait 21600  | class=NO-PATTERN cause=ot-run: io pressure full avg60: loc
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-renewed-glider-1141086 on renewed-glider: rc=78 after 7 s, ended 15:24:40, log none, cmd: --mem 48 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81dv_norm_finish-647beff11680/win -- bash -c pyt | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81dv_norm_finis
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-loved-redfish-3047100 on loved-redfish: rc=78 after 8 s, ended 15:24:41, log none, cmd: --mem 48 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81sl_xrt3-8509377be625/win -- bash -c python3 -I | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81sl_xrt3-8509377
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-3841906 on civil-redfish: rc=78 after 7 s, ended 15:24:43, log none, cmd: --mem 48 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__cldc737267-a4b1f498c4c6/win -- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__
- 2026-12-24 07:24 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3598526-1798125597 on mighty-parakeet: rc=2 after 294 s, ended 15:24:41, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/regen/ot.log, cmd: --mem 24 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/regen -- /srv/opentallas-scra | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./ot.log: c
- 2026-12-24 07:24 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3294939-1798125727 on tolerant-swine: rc=1 after 159 s, ended 07:24:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_cfifo_crs4/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_cfifo_crs4 -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: 
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-mighty-parakeet-3728936 on mighty-parakeet: rc=78 after 8 s, ended 15:24:43, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_io_ft_v1-2d6ac1eb3365/win -- bash -c python3 -I | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_io_ft_v1-2d6a
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-renewed-glider-1144296 on renewed-glider: rc=78 after 8 s, ended 15:24:50, log none, cmd: --mem 48 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_v41_bf16_half-3f6755b8bc62/win -- bash -c python3 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_v41_bf16_half-3f
- 2026-12-24 07:24 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 15:24Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-3847430 on civil-redfish: rc=78 after 8 s, ended 15:24:53, log none, cmd: --mem 48 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc3__clccfc3e6b__pv39aac7a1-614daa26c46a/win -- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc3__clccfc3e6b__
- 2026-12-24 07:24 PST DIED [DRC-TRUTH-POOL] ot-run otrun-mighty-parakeet-3735075 on mighty-parakeet: rc=78 after 6 s, ended 15:24:54, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_sys_SD-19eca0f83f6f/win -- bash -c python3 -I / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_sys_SD-19eca0
- 2026-12-24 07:24 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-24 07:25 PST DIED [DRC-TRUTH-POOL] ot-run otrun-mighty-parakeet-3739720 on mighty-parakeet: rc=78 after 10 s, ended 15:25:09, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_sys_SD_v1-6cc7338aae97/win -- bash -c python3 - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_sys_SD_v1-6c
- 2026-12-24 07:25 PST DIED [DRC-TRUTH-POOL] ot-run otrun-mighty-parakeet-3745358 on mighty-parakeet: rc=78 after 11 s, ended 15:25:25, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81sl_xrt1-6a1fb6f8764a/win -- bash -c python3 - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/ot_s81sl_xrt1-6a
- 2026-12-24 07:25 PST DIED [DRC-TRUTH-POOL] ot-run otrun-mighty-parakeet-3755083 on mighty-parakeet: rc=78 after 12 s, ended 15:25:42, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_ingest_eng-97898d9e017f/win -- bash -c pytho | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_ingest_en
- 2026-12-24 07:26 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1352): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1
- 2026-12-24 07:26 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2472328-1798124742 on tolerant-swine: rc=1 after 1234 s, ended 07:26:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81hd_lep_pair/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81hd_lep_pair -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - dr
- 2026-12-24 07:26 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-24 07:27 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3682634-1798125509 on civil-redfish: rc=3 after 530 s, ended 15:27:09 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/g4_stm/rb2.log, cmd: --mem 49 --threads 8 --disk 12 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/g4_stm -- python3 -I /srv/open | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb2.log: ROUTE_BIND REFUS
- 2026-12-24 07:27 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3555644-1798120298 on outgoing-giraffe: rc=3 after 5761 s, ended 15:27:35, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/hd_serdes-7853e16df296/run.log, cmd: --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/hd_serdes-7853e16df296 -- env OT_DRC_TRUTH_LOAD_BOX= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-24 07:28 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2364570-1798124625 on tolerant-swine: rc=1 after 1500 s, ended 07:28:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_sc2_leaf/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_sc2_leaf -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - d
- 2026-12-24 07:29 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3010942-1798125412 on tolerant-swine: rc=1 after 745 s, ended 07:29:12, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0/r1/v/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0 --mem 32 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log
- 2026-12-24 07:29 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1119879-1798125827 on renewed-glider: rc=2 after 359 s, ended 15:29:39, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/m14_sle_st_a_v1__cl989804f6__cl18eece69_MEASUREMENT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/m14_sle_st_a_v1__cl989804f6__cl18eece69_MEASUREMENT/run --mem  | class=NO-PATTERN cause=o
- 2026-12-24 07:30 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3520152-1798125114 on civil-redfish: rc=1 after 1736 s, ended 15:30:21, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ks/ot_s81sl_vsw/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ks/ot_s81sl_vsw --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=S81- | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_sca
- 2026-12-24 07:30 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3789570-1798126010 on mighty-parakeet: rc=1 after 239 s, ended 15:30:29, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/bind_b5t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/bind_b5t9 -- sg ubuntu -c env P | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: NotAD
- 2026-12-24 07:30 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpdglapk72 lb_1995_1995 [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 07:31 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-3308984-1798114271 on mighty-parakeet: rc=1 after 12009 s, ended 15:31:08, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/go_eco1.log, cmd: --hosts epyc13 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1 --mem 60 --threads 8 -- env OT_LANE=QC- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./go_eco1.log: RESULT 1 NOT
- 2026-12-24 07:31 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2516892-1798124807 on tolerant-swine: rc=1 after 1483 s, ended 07:31:26, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_sc2_leaf_dn0/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_sc2_leaf_dn0 -- env OT_AUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log:
- 2026-12-24 07:31 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3283739-1798125716 on tolerant-swine: rc=1 after 587 s, ended 07:31:38, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_bf_front_roots/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_dsfd_bf_front_roots -- env OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - d
- 2026-12-24 07:31 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_hg run [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 07:32 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 07:33 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-4141677-1798121613 on outgoing-giraffe: rc=3 after 4821 s, ended 15:33:49, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_sc_v2-0770787d88ac/run.log, cmd: --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_sc_v2-0770787d88ac -- env OT_DRC_TRUTH_LOAD_BOX= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-24 07:33 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst1_spread_r24b_gen3/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1224-0730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your o
- 2026-12-24 07:34 PST FLEET-FIX [FLEET-FIX -> COORD] 15:34Z epyc9 scratch2 free 731.1 GB (+32.9 GB/h since watch start); epyc8 scratch2 free 560 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 07:34 PST RENDER [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 GRT on intel3: intel3:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW3/kit/cbf_q00_s2/vis_review/grt-1224-0730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-12-24 07:35 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1193869-1798126044 on renewed-glider: rc=1 after 464 s, ended 15:35:02, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_cfifo_crs4/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsfd_cfifo_crs4 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LAN | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sh
- 2026-12-24 07:35 PST DIED [DRC-TRUTH-POOL] ot-run otrun-outgoing-giraffe-2068298 on outgoing-giraffe: rc=78 after 6 s, ended 15:35:37, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/hd_serdes-7853e16df296/run.log, cmd: --mem 90 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/hd_serdes-7853e16df296 -- env OT_DRC_TRUTH_LOAD_BOX= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-24 07:35 PST DIED [DRC-TRUTH-POOL] ot-run otrun-outgoing-giraffe-2070616 on outgoing-giraffe: rc=78 after 7 s, ended 15:35:41, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_sc_v2-0770787d88ac/run.log, cmd: --mem 90 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_sc_v2-0770787d88ac -- env OT_DRC_TRUTH_LOAD_BOX= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-24 07:35 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3502388-1798125993 on tolerant-swine: rc=1 after 563 s, ended 07:35:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_gunit_l1c/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_gunit_l1c --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LAN | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sho
- 2026-12-24 07:38 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current c343b6843b42 != hub 2da4f8b8e25d
- 2026-12-24 07:38 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-22587 on civil-redfish: rc=78 after 6 s, ended 15:38:41, log none, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__cldc737267-a4b1f498c4c6/winctl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__cl
- 2026-12-24 07:39 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5961 min, rt/current 00258f01b78c: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 07:40 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-4141309-1798126821 on tolerant-swine: rc=2 after 9 s, ended 07:40:25, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0/dtb/drc_truth.log, cmd: --hosts intel2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/opentallas-scratch3/claude/rt-data/08130f8b9366/tools/die_pl | class=SETUP cause=python3: can't open file '/srv/opentallas-scr
- 2026-12-24 07:40 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-4144748-1798126824 on tolerant-swine: rc=2 after 9 s, ended 07:40:28, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order/dtb/drc_truth.log, cmd: --hosts intel2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/opentallas-scratch3/claude/rt-data/08130f8b9366/tools/die_pl | class=SETUP cause=python3: can't open file '/srv/openta
- 2026-12-24 07:41 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1225910-1798119713 on civil-redfish: rc=1 after 7156 s, ended 15:41:05, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/sle_st_b_v1__pvc5a85fd4__pv38472fb8-1bdf50fc52fc/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/sle_st_b_v1__pvc5a85fd4__pv38472fb8-1bdf50fc52fc -- | class=DESIGN-FAIL cause=OT-R
- 2026-12-24 07:41 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-89951 on civil-redfish: rc=78 after 10 s, ended 15:41:36, log none, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__cldc737267-a4b1f498c4c6/winctl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_hc2__cla3497502__c
- 2026-12-24 07:42 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-4166111-1798126912 on mighty-parakeet: rc=139 after 30 s, ended 15:42:15, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/eco2/gates/cls/cls.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/eco2/gates/cls --mem 30 --threads 4 -- docker run --rm --network none --us | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./cls.log: 15# _
- 2026-12-24 07:42 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_phy_bridge__8_12: FAILED: clock: RESTORE: no gain: margin -1512.56 -> -1512.59, failing ends 81 -> 82; register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k5eco/phy_bridge__8_12/s2close/i1_register.log); setup: RESTORE: no gain: margin -1851.23 -> -2726.52, failing ends 83 -> 56 (81 setup en
- 2026-12-24 07:42 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-3635918-1798125381 on civil-redfish: rc=1 after 1612 s, ended 15:42:57, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentall
- 2026-12-24 07:43 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3565359-1798126083 on tolerant-swine: rc=1 after 919 s, ended 07:43:17, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/ot_s81sl_vn_b/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/ot_s81sl_vn_b --mem 64 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/shor
- 2026-12-24 07:44 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-4180657-1798126861 on tolerant-swine: rc=12 after 188 s, ended 07:44:01 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/A2b_grt44_intel2.launch.log, cmd: --mem 44 --threads 16 --hosts intel2 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/armb_t3c/gen -- env | class=NO-PATTERN cause=RESYNTH-GUARD: ma

