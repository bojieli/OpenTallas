# COORD snapshot 2026-12-24 09:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 648375205a45

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- FLEET-FIX agent ? last post 2026-12-24 09:29 FLEET-FIX
- DIE-QC2 agent ? last post 2026-12-24 09:29 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 09:29 DIED
- TOOLFIX agent ? last post 2026-12-24 09:29 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 09:28 DIED
- SPREAD-TOOL-V agent ? last post 2026-12-24 09:28 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 09:26 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 09:25 DIED
- SIGN-KV2 agent ? last post 2026-12-24 09:25 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 09:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 09:25 NEEDS-ACTION
- DIE-HEAD-PIPE agent ? last post 2026-12-24 09:23 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 09:21 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 09:21 RESULT
- SIGN-QC-SLE agent ? last post 2026-12-24 09:20 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 09:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 09:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-24 09:16 RENDER
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 09:16 STATUS
- private agent ? last post 2026-12-24 09:13 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 09:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 09:07 STATE
- QC-FIXSOLVE agent ? last post 2026-12-24 09:07 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 09:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 09:06 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 08:59 DIED
- M11-SVC-HI agent ? last post 2026-12-24 08:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 08:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-24 08:45 STATE
- RS-T6-ROWS agent ? last post 2026-12-24 08:45 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 08:44 ALERT
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 08:37 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:37 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- SIGN-HEAD agent ? last post 2026-12-24 08:30 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 08:22 DIED
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT
- hub-git-sync agent ? last post 2026-12-24 07:59 FLEET
- S81-COL-STAGE2 agent ? last post 2026-12-24 07:58 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
- KIT-WAVE agent ? last post 2026-12-24 07:26 WAIT-STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-24 07:24 DIED
- hub-coord agent ? last post 2026-12-24 07:14 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 06:57 DIED
- W5SIDE agent ? last post 2026-12-24 06:38 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 06:37 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 09:30 PST)
count_hourly (row 2026-12-24 09:05): signed any plan 648 | current plan 495 | deferred re-sign 28 (head 2, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 68 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (323.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.6h) · owner QC-FW
- [ ] STALE.KV 64 (cores 2, types 62) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1089.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (322.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (293.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (254.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3582 commits / missing none
- TOOLS-LAG qwen_kvsys 4126 commits / missing none
- TOOLS-LAG s81 4126 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 09:05 | tolera L171.25/112 units0 free210G | loved- L112.56/96 units29 free918G | outgoi L94.12/96 units26 free484G | renewe L101.46/96 units23 free615G | civil- L111.57/96 units28 free465G | mighty L149.96/96 units29 free511G | exact- L94.05/96 units30 free422G | helped L131.91/112 units36 free135G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  401G   44G  91% /
    09:30:32 up 61 days,  5:10, 265 users,  load average: 185.56, 190.80, 187.26

## ot-run status
    ot-run status: localhost admits 1 GB (avail 199, reserve 0, fresh 0, peak 195.4) load 186/112 run 34 threads 957/112 root 91% scratch 188 GB
    epyc7 admits 35 GB (avail 385, reserve 257.5, fresh 0, peak 44.4) load 86/96 run 24 threads 299/96 root 65% scratch 865 GB
    epyc8 admits 86 GB (avail 208, reserve 0, fresh 0, peak 49.7) load 92/96 waiters 4:192 GB oldest 0.2 h run 24 threads 316/96 root 72% scratch 476 GB
    epyc9 admits 114 GB (avail 250, reserve 0, fresh 0, peak 216.8) load 86/96 waiters 1:110 GB oldest 0.1 h run 20 threads 299/96 root 66% scratch 576 GB
    epyc10 admits 108 GB (avail 241, reserve 0, fresh 0, peak 180.4) load 128/96 waiters 4:96 GB oldest 0.1 h run 28 threads 470/96 root 64% scratch 454 GB
    epyc13 admits 97 GB (avail 377, reserve 137.8, fresh 24, peak 69.8) load 126/96 run 25 threads 356/96 root 61% scratch 501 GB
    epyc14 admits 81 GB (avail 199, reserve 0, fresh 0, peak 98) load 105/96 waiters 5:416 GB oldest 0.2 h run 28 threads 563/96 root 66% scratch 414 GB
    intel3 admits 162 GB (avail 385, reserve 0, fresh 0, peak 365.2) load 142/112 run 36 threads 810/112 root 69% scratch 176 GB
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 09:29:30 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4126 commits / missing none
    2026-12-24 09:29:30 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-24 09:29:30 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3582 commits / missing none
    2026-12-24 09:30:24 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 09:30:25 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 52.6s (after 25 launch(es))
    2026-12-24 09:30:27 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 09:03 PST RENDER [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 checkpoint render(s) started: so_3051024_ff_51596 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/QC-REBUILD/rbc/cl5ea_GOLDEN_TRIAL2_recipe-libs_DO_NOT_COUNT/kit/vis_review/place-gp-1224-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-24 09:04 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild_cl08d_tap/gen/slw_fe_v1__clfe325744__cl08d14f0d/vis_review/place-gp-1224-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-24 09:06 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-4076716-1798131881 on tolerant-swine: rc=2 after 228 s, ended 09:06:11, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- env TILE_CHECK_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=TILECHECK_ERROR t2_27 standalone 
- 2026-12-24 09:06 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-4092843-1798131901 on tolerant-swine: rc=1 after 79 s, ended 09:06:14, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_qwen_tile_romleaf_B/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_qwen_tile_romleaf_B -- env OT_AUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 09:06 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-4164845-1798131595 on outgoing-giraffe: rc=2 after 406 s, ended 17:06:35, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit13/bind13.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_inner13.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit13/bind13.log: bind: plan
- 2026-12-24 09:07 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-569590-1798121330 on loved-redfish: rc=3 after 11317 s, ended 17:07:11 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__cl49d7a23e__pv0a45e191/s2close_r60/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r1__t1__cl49d7a23e__pv0a4 | class=DE
- 2026-12-24 09:07 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-2307831-1798131655 on civil-redfish: rc=1 after 413 s, ended 17:07:36, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK/log5.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK | class=TOOL-TRACEBACK cause=ValueError: native clock table must resolve i
- 2026-12-24 09:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 09:09 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3039870-1798131890 on renewed-glider: rc=1 after 284 s, ended 17:09:30, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/armb_t7fp/gen/launch.log, cmd: --mem 65 --threads 12 --hosts epyc9 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/armb_t7fp/ge | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./launch.log: STA
- 2026-12-24 09:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 09:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-4130277-1798131935 on tolerant-swine: rc=1 after 298 s, ended 09:10:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_qwen_tile_lsl_rawfault_m3_B/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_qwen_tile_lsl_rawfault_m3_B -- en | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r
- 2026-12-24 09:12 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1997935-1798132251 on tolerant-swine: rc=1 after 108 s, ended 09:12:24, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=NO-LOG cause=rc 1 after 108 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:13 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1192272-1798132234 on tolerant-swine: rc=1 after 159 s, ended 09:13:04, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_tx --hosts intel3 -- python3 -I /srv/openta | class=NO-LOG cause=rc 1 after 159 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:13 PST DIED [private] ot-run oth-ubuntu-364451-1798132393 on tolerant-swine: rc=1 after 23 s, ended 09:13:32, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_bridge/bridge.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_bridge --mem 30 --threads 2 -- docker run --rm | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bridge.log: Attribu
- 2026-12-24 09:13 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1191848-1798132234 on tolerant-swine: rc=1 after 200 s, ended 09:13:45, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/ot_qwen_tp8_pv_join_t_172.8x172.8_85aaf398c3a917d9 --ho | class=NO-LOG cause=rc 1 after 200 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:14 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2055745-1798132425 on mighty-parakeet: rc=1 after 58 s, ended 17:14:35, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_tC0.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_tC0.log: verify failed: 
- 2026-12-24 09:14 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1973922-1798132262 on tolerant-swine: rc=1 after 229 s, ended 09:14:34, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_cdc_pc --hosts epyc7 -- python3 -I /srv/opentall | class=NO-LOG cause=rc 1 after 229 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:14 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2056188-1798132426 on mighty-parakeet: rc=1 after 63 s, ended 17:14:40, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_tC1.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_tC1.log: verify failed: 
- 2026-12-24 09:14 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2046034-1798132403 on mighty-parakeet: rc=3 after 96 s, ended 17:14:53, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_wB.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_wB.log: SPREAD-TOOL: NO R
- 2026-12-24 09:15 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1193043-1798132235 on tolerant-swine: rc=1 after 292 s, ended 09:15:18, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv3_astk --hosts intel3 -- python3 -I /srv/opentallas-s | class=NO-LOG cause=rc 1 after 292 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:15 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2046399-1798132403 on mighty-parakeet: rc=3 after 127 s, ended 17:15:24, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_wC.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_wC.log: }; job log tail:
- 2026-12-24 09:15 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1193000-1798132235 on tolerant-swine: rc=1 after 306 s, ended 09:15:34, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv3_head_eighth_e5 --hosts intel3 -- python3 -I /srv/op | class=NO-LOG cause=rc 1 after 306 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:15 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1192828-1798132235 on tolerant-swine: rc=1 after 319 s, ended 09:15:47, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv3_head_eighth_e1 --hosts intel3 -- python3 -I /srv/op | class=NO-LOG cause=rc 1 after 319 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:15 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1192975-1798132235 on tolerant-swine: rc=1 after 329 s, ended 09:15:57, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv3_head_eighth_e2_216x216_abf6eff1c590d902 --hosts int | class=NO-LOG cause=rc 1 after 329 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:16 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1978613-1798132271 on tolerant-swine: rc=1 after 302 s, ended 09:16:00, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_peer --hosts epyc7 -- python3 -I /srv/opent | class=NO-LOG cause=rc 1 after 302 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:16 PST RENDER [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 checkpoint render(s) started: sle_fe_v2 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-REBUILD/fe2r/sle_fe_v2/vis_review/place-gp-1224-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central 
- 2026-12-24 09:16 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1192140-1798132234 on tolerant-swine: rc=1 after 375 s, ended 09:16:43, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv3_pv_pair --hosts intel3 -- python3 -I /srv/opentalla | class=NO-LOG cause=rc 1 after 375 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sc
- 2026-12-24 09:16 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 09:18 PST FLEET-FIX [FLEET-FIX -> COORD] 17:18Z epyc9 scratch2 free 596.1 GB (+24.5 GB/h since watch start); epyc8 scratch2 free 480 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 09:18 PST DIED [SIGN-KV2] ot-run oth-ubuntu-4033016-1798131825 on tolerant-swine: rc=1 after 908 s, ended 09:18:47, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_R2/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_R2 --hosts intel2 -- bash /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-24 09:19 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2089916-1798132535 on mighty-parakeet: rc=1 after 261 s, ended 17:19:47, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run2.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2.log: - drc
- 2026-12-24 09:20 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-2786078 on civil-redfish: rc=78 after 11 s, ended 17:20:12, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/phase-nl/job.log, cmd: --mem 56 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/phase-nl -- bash /tmp/phase_job.sh nl /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-24 09:20 PST DIED [DRC-TRUTH-POOL] ot-run otrun-civil-redfish-2786529 on civil-redfish: rc=78 after 9 s, ended 17:20:12, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/phase-vsw/job.log, cmd: --mem 56 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/phase-vsw -- bash /tmp/phase_job.sh vsw /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-24 09:20 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2160585-1798132760 on mighty-parakeet: rc=3 after 63 s, ended 17:20:15, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_h4.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_h4.log: }; job log tail: 
- 2026-12-24 09:20 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-617030-1798128625 on mighty-parakeet: rc=1 after 4206 s, ended 17:20:26, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/eco26_watch_DO_NOT_COUNT/drc_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/eco26_watch_DO_NOT_COUNT/drc_CANDIDATE_DO_NOT_COUNT/run --mem | class=NO-PATTERN cause=
- 2026-12-24 09:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2419516-1798129909 on tolerant-swine: rc=1 after 2956 s, ended 09:21:00, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/su1n/so.log, cmd: --mem 50 --threads 8 --disk 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/su1n -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence=./
- 2026-12-24 09:21 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_io_ft: FAILED: clock: RESTORE: internal hold passed before and fails now (-247.97); setup: RESTORE: no gain: margin -568.63 -> -574.24, failing ends 40 -> 40 (29 setup ends, 0 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -615.18, "setup_ends_below_gate": 30, "internal_hold_wns_ps": -12
- 2026-12-24 09:22 PST DIED [TOOLFIX] ot-run oth-ubuntu-1513709-1798130838 on mighty-parakeet: rc=1 after 2108 s, ended 17:22:19, log /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/run_hdhost.log, cmd: --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111 -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run_hdhost.log: DRC_TRUTH markers
- 2026-12-24 09:22 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1974350-1798132263 on tolerant-swine: rc=1 after 708 s, ended 09:22:34, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_prompt --hosts epyc7 -- python3 -I /srv/ope | class=NO-LOG cause=rc 1 after 708 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 09:23 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-665833-1798132733 on tolerant-swine: rc=2 after 384 s, ended 09:23:07, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- env TILE_CHECK_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=TILECHECK_ERROR t3_27 standalone D
- 2026-12-24 09:23 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2180783-1798132693 on loved-redfish: rc=1 after 315 s, ended 17:23:21, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_cdc_pc/run2.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_cdc_pc --hosts epyc7 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2.log: - drc:
- 2026-12-24 09:23 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2195294-1798132713 on loved-redfish: rc=1 after 321 s, ended 17:23:48, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_prompt/run2.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_prompt --hosts epyc7 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2.log: -
- 2026-12-24 09:24 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2579930-1798130535 on renewed-glider: rc=1 after 2526 s, ended 17:24:16, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t30__clcedefe91/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t30__clcedefe91 --mem 110 --threads 8 -- env OT_A | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/slw_su_l0__cl1e5219ea signed but not counted for 2.8 h: missing gate merged-GDS DRC (retired record slw_su_l0__cl1e5219ea: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/nl_a0c_2fa6fa0a_realchildlibs_DO_NOT_COUNT signed but not counted for 2.8 h: missing gate export (set aside: not exported after one retry (spool age 2.2 h): /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_real_b/so/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 09:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/nl_a0c_2fa6fa0a_realchildlibs_DO_NOT_COUNT signed but not counted for 2.4 h: missing gate export (set aside: not exported after one retry (spool age 2.2 h): /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_real_b/so/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 09:25 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2281548-1798133027 on mighty-parakeet: rc=3 after 79 s, ended 17:24:58, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_h4g600.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_h4g600.log: }; job lo
- 2026-12-24 09:25 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-2282132-1798133028 on mighty-parakeet: rc=3 after 87 s, ended 17:25:06, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_h4g1000.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_h4g1000.log: }; job 
- 2026-12-24 09:25 PST DIED [SIGN-KV2] ot-run oth-ubuntu-230820-1798132239 on tolerant-swine: rc=1 after 898 s, ended 09:25:29, log none, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_h_head_p --hosts intel2 -- python3 -I /srv/ | class=NO-LOG cause=rc 1 after 898 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./so/short_sca
- 2026-12-24 09:25 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2183760-1798132697 on loved-redfish: rc=1 after 438 s, ended 17:25:29, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_peer/run2.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_peer --hosts epyc7 -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run2.log: - d
- 2026-12-24 09:25 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-473367-1798127481 on tolerant-swine: rc=2 after 5683 s, ended 09:25:57 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t1/place_moved_intel2.out, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t1/kit/gen/svc_lo_dsdv_svc_rs__t1 --stage /srv/open | class=ROUTE-FAIL cause=OT-RUN-EVI
- 2026-12-24 09:26 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2477176-1798132057 on civil-redfish: rc=1 after 1167 s, ended 17:26:57, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2 --mem 48 --threads 8 -- env OT_LANE=HEAD-DRC-FIX pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/dr
- 2026-12-24 09:28 PST DIED [SPREAD-TOOL-V] ot-run oth-ubuntu-2355643-1798133237 on mighty-parakeet: rc=1 after 56 s, ended 17:28:05, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_v1.log, cmd: --mem 24 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_v1.log: verify failed:
- 2026-12-24 09:28 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1098423-1798129891 on mighty-parakeet: rc=1 after 3416 s, ended 17:28:19, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q11__cl49ae4555/so62/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q11__cl49ae4555/so62 --mem 50 --threads 8 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log
- 2026-12-24 09:28 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-1816810 on civil-redfish: rc=78 after 2681 s, ended 17:28:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl945bc067/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl945bc067 --mem 110 --threads 8 -- env OT_A | class=NOT-RUN cause=NOT-RUN on epyc10: ot
- 2026-12-24 09:29 PST DIED [TOOLFIX] ot-run otrun-civil-redfish-1741012 on civil-redfish: rc=78 after 2828 s, ended 17:29:06, log /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/run2.log, cmd: --mem 52 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111 -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I /srv/open | class=NOT-RUN cause=NOT-RUN on epyc10: ot-heavy exit 143 (ot-run status 143) | evide
- 2026-12-24 09:29 PST DIED [SIGN-QC-REST] ot-run otrun-loved-redfish-2560763 on loved-redfish: rc=78 after 4 s, ended 17:29:26, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q11__cl5cc92dfe/so62/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q11__cl5cc92dfe/so62 --mem 38 --threads 8 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-24 09:29 PST DIED [DIE-QC2] ot-run oth-ubuntu-169838-1798132061 on outgoing-giraffe: rc=2 after 1315 s, ended 17:29:31, log /srv/opentallas-scratch2/claude/DIE-QC2/rs0fix/bind4/logs/bind_a.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/rs0fix/bind4/repo -- env OT_TOOLSTALE_RT=/srv/opentall | class=DESIGN-FAIL cause={"partitions": 377, "types": 130, "crossings
- 2026-12-24 09:29 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 17:29Z: MemAvailable 246 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).

