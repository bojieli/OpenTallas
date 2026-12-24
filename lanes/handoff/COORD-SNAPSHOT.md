# COORD snapshot 2026-12-24 09:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0422a2358fba

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- SIGN-KV2 agent ? last post 2026-12-24 09:14 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 09:14 DIED
- private agent ? last post 2026-12-24 09:13 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 09:10 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 09:09 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 09:09 STATUS
- MERGE-QUEUE-1 agent ? last post 2026-12-24 09:07 STATE
- QC-FIXSOLVE agent ? last post 2026-12-24 09:07 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 09:07 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 09:06 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 09:06 DIED
- SMELL-WATCH agent ? last post 2026-12-24 09:04 RENDER
- FLEET-FIX agent ? last post 2026-12-24 09:03 KEEP-SWEEP
- HEAD-DRC-FIX agent ? last post 2026-12-24 09:03 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 08:59 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 08:56 DIED
- TOOLFIX agent ? last post 2026-12-24 08:55 DIED
- M11-SVC-HI agent ? last post 2026-12-24 08:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 08:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-24 08:45 STATE
- RS-T6-ROWS agent ? last post 2026-12-24 08:45 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 08:44 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-24 08:37 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 08:37 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:37 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 08:37 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 08:36 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- SIGN-HEAD agent ? last post 2026-12-24 08:30 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 08:22 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 08:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT
- hub-git-sync agent ? last post 2026-12-24 07:59 FLEET
- S81-COL-STAGE2 agent ? last post 2026-12-24 07:58 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 07:42 RESULT
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
- KIT-WAVE agent ? last post 2026-12-24 07:26 WAIT-STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-24 07:24 DIED
- hub-coord agent ? last post 2026-12-24 07:14 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 06:57 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 06:38 DIED
- W5SIDE agent ? last post 2026-12-24 06:38 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 06:37 DIED
- HEAD-LEP0N agent ? last post 2026-12-24 06:21 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 09:15 PST)
count_hourly (row 2026-12-24 08:05): signed any plan 648 | current plan 495 | deferred re-sign 28 (head 2, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (323.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.4h) · owner QC-FW
- [ ] STALE.KV 64 (cores 2, types 62) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1088.8h) · owner FAM-KV-HROOT-R1
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (323.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (322h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (293.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (254.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3575 commits / missing none
- TOOLS-LAG qwen_kvsys 4119 commits / missing none
- TOOLS-LAG s81 4119 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 09:05 | tolera L171.25/112 units0 free210G | loved- L112.56/96 units29 free918G | outgoi L94.12/96 units26 free484G | renewe L101.46/96 units23 free615G | civil- L111.57/96 units28 free465G | mighty L149.96/96 units29 free511G | exact- L94.05/96 units30 free422G | helped L131.91/112 units36 free135G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    09:15:30 up 61 days,  4:55, 250 users,  load average: 184.68, 185.64, 172.00

## ot-run status
    ot-run status: localhost admits 22 GB (avail 231, reserve 0, fresh 0, peak 299.4) load 202/112 waiters 2:72 GB oldest 0.1 h run 32 threads 923/112 root 91% scra
    epyc7 admits 1 GB (avail 177, reserve 100, fresh 0, peak 26.8) load 116/96 waiters 2:64 GB oldest 0.1 h run 28 threads 341/96 root 64% scratch 893 GB
    epyc8 admits 31 GB (avail 123, reserve 0, fresh 0, peak 185) load 71/96 waiters 7:336 GB oldest 0.1 h run 26 threads 314/96 root 72% scratch 481 GB
    epyc9 admits 98 GB (avail 225, reserve 0, fresh 0, peak 146.1) load 107/96 waiters 1:110 GB oldest 0.0 h run 23 threads 324/96 root 66% scratch 599 GB
    epyc10 admits 114 GB (avail 250, reserve 0, fresh 0, peak 218.1) load 123/96 waiters 7:368 GB oldest 0.6 h run 29 threads 436/96 root 64% scratch 470 GB
    epyc13 admits 67 GB (avail 228, reserve 50.6, fresh 0, peak 62.2) load 156/96 run 30 threads 387/96 root 61% scratch 508 GB
    epyc14 admits 68 GB (avail 179, reserve 0, fresh 0, peak 2.6) load 103/96 waiters 5:313 GB oldest 0.2 h run 28 threads 567/96 root 66% scratch 412 GB
    intel3 admits 101 GB (avail 292, reserve 0, fresh 0, peak 285.2) load 160/112 waiters 2:26 GB oldest 0.0 h run 44 threads 880/112 root 69% scratch 91 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 09:12:40 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 5 commits / missing none
    2026-12-24 09:12:40 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3575 commits / missing none
    2026-12-24 09:13:32 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 09:13:32 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 50.2s (after 24 launch(es))
    2026-12-24 09:13:34 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 09:13:45 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 323.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 323.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 08:47 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc14: log silent 6.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:48 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2419602-1798129909 on tolerant-swine: rc=1 after 978 s, ended 08:48:02, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_bksel_c/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_bksel_c --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short
- 2026-12-24 08:48 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t4 5_2_route [DRT] epyc14: iteration-3 violations 7032 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4/gen/dsdv_slice_c1x_C__t4/smell_review/5_2_route-1224-0846PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-24 08:48 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): tmphf_ds2t4 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:49 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2697827-1798130922 on renewed-glider: rc=1 after 32 s, ended 16:49:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_qbank_S/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_qbank_S --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sh
- 2026-12-24 08:49 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2698125-1798130922 on renewed-glider: rc=1 after 41 s, ended 16:49:19, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_rstg/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp2/dsfd_rstg --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short
- 2026-12-24 08:49 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_hg check [SILENT] intel2: log silent 2.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 08:49 PST DIED [private] ot-run oth-ubuntu-3641975-1798120484 on outgoing-giraffe: rc=1 after 10482 s, ended 16:49:21 env=wave+0, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_ctl_recordSDC_DO_NOT_COUNT/so.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/STRAP-CENSUS/sle_ctl_recordSDC_DO_NOT_COUNT --mem  | class=DESIGN-FAIL
- 2026-12-24 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 222 containers {'GRT-LABEL': 1, 'YOUNG': 161, 'NO-DATA': 46, 'KEEP': 7, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pv_v1n 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000] 
- 2026-12-24 08:50 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3749072-1798130498 on outgoing-giraffe: rc=1 after 1160 s, ended 16:50:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_gunit_l3/so.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/dsdv_gunit_l3 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/s
- 2026-12-24 08:52 PST DIED [M11-SVC-HI] ot-run otrun-loved-redfish-1400469 on loved-redfish: rc=78 after 4 s, ended 16:51:58, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst1_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst1_t5 -- sg ubunt | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-
- 2026-12-24 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 08:52 PST: 228 running jobs, PROGRESSING 213, PLATEAU 0, SLOW 10, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 08:52 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-1937955-1798130895 on civil-redfish: rc=1 after 277 s, ended 16:52:46, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/dsdv_gunit_l4/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/dsdv_gunit_l4 --mem 24 --threads 8 -- env OT_LANE=S81-LEAF-SIGN python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-24 08:53 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1632240 on mighty-parakeet: rc=78 after 7 s, ended 16:53:34, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_B.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I spread_type_b.py /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/clau
- 2026-12-24 08:53 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1632238 on mighty-parakeet: rc=78 after 7 s, ended 16:53:34, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I spread_type_b.py /srv/opental | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/clau
- 2026-12-24 08:54 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1647897 on mighty-parakeet: rc=78 after 5 s, ended 16:54:21, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_B.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-24 08:54 PST DIED [PHY-BRIDGE] ot-run otrun-mighty-parakeet-1647896 on mighty-parakeet: rc=78 after 5 s, ended 16:54:21, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-24 08:54 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3569249-1798131267 on tolerant-swine: rc=2 after 136 s, ended 08:54:31, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- bash /srv/opentallas-scratch2/claude/rt/94f87d1a | class=DESIGN-FAIL cause=TILECHECK_ERROR t4_10 standalone 
- 2026-12-24 08:54 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 16:54Z: MemAvailable 490 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 08:55 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2506888-1798130009 on tolerant-swine: rc=1 after 1297 s, ended 08:55:01, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsdv_bksel_c/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/dsdv_bksel_c --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/s
- 2026-12-24 08:55 PST DIED [TOOLFIX] ot-run oth-ubuntu-2743800-1798131037 on renewed-glider: rc=1 after 287 s, ended 16:55:19 env=wave+5, log none, cmd: --mem 12 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/gate -- python3 -I /srv/opentallas-scratch2/claude/T | class=NO-LOG cause=rc 1 after 287 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 08:55 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1670713-1798131313 on mighty-parakeet: rc=1 after 50 s, ended 16:55:56, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run_B.log: TypeError: band
- 2026-12-24 08:55 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1670704-1798131313 on mighty-parakeet: rc=1 after 52 s, ended 16:55:58, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_B.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run_A.log: OT-RUN-EVIDENCE
- 2026-12-24 08:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2860768-1798131373 on renewed-glider: rc=1 after 39 s, ended 16:56:45, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp3/dsfd_qbank_S/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp3/dsfd_qbank_S --mem 24 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/sh
- 2026-12-24 08:57 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2146083-1798131326 on civil-redfish: rc=1 after 106 s, ended 16:57:04, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX pyth | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-24 08:57 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-1603714-1798130304 on civil-redfish: rc=1 after 1133 s, ended 16:57:13, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK/log4.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindK | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opental
- 2026-12-24 08:57 PST FLEET-FIX [FLEET-FIX -> COORD] 16:57Z epyc9 scratch2 free 633.2 GB (+26.5 GB/h since watch start); epyc8 scratch2 free 499 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 08:59 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-2151159-1798131333 on civil-redfish: rc=1 after 216 s, ended 16:59:02, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/ot_s81sl_vsw/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/rr/ot_s81sl_vsw --mem 24 --threads 8 -- env OT_LANE=S81-LEAF-SIGN python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tr
- 2026-12-24 08:59 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3733142-1798131463 on tolerant-swine: rc=2 after 224 s, ended 08:59:09, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- env TILE_CHECK_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=TILECHECK_ERROR t4_10 standalone 
- 2026-12-24 09:00 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3608153-1798131314 on tolerant-swine: rc=1 after 328 s, ended 09:00:38, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_t1h16/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_t1h16 -- env OT_AUTO_EXPORT=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | 
- 2026-12-24 09:00 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1747046-1798131529 on mighty-parakeet: rc=1 after 127 s, ended 17:00:50, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out/run_A.log, cmd: --mem 14 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bandfix/out -- python3 -I /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_A.log: verify failed: ord
- 2026-12-24 09:00 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p3 regrid2 [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | tmp5kfalke0 check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over
- 2026-12-24 09:01 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3631380-1798131343 on tolerant-swine: rc=1 after 329 s, ended 09:01:07, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_t1h17n7/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_t1h17n7 -- env OT_AUTO_EXPORT=0 pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN 
- 2026-12-24 09:01 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3670489-1798131387 on tolerant-swine: rc=1 after 300 s, ended 09:01:22, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_rgh15/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_rgh15 -- env OT_AUTO_EXPORT=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | 
- 2026-12-24 09:01 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3655210-1798131372 on tolerant-swine: rc=1 after 334 s, ended 09:01:42, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_t1h17n9/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_t1h17n9 -- env OT_AUTO_EXPORT=0 pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN 
- 2026-12-24 09:02 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3908463-1798131689 on tolerant-swine: rc=2 after 194 s, ended 09:02:23, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3/tilecheck.out, cmd: --mem 16 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit2h_mrg3 -- env TILE_CHECK_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=TILECHECK_ERROR t3_27 standalone 
- 2026-12-24 09:02 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 17:02Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 09:02 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3695200-1798131417 on tolerant-swine: rc=1 after 322 s, ended 09:02:14, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_rgh17/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_rgh17 -- env OT_AUTO_EXPORT=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | 
- 2026-12-24 09:02 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 kit-class(es): ptE 4_1_cts [CTS] intel2: CTS stage 2.2 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptE/glue/smell_review/4_1_cts-1224-0900PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one 
- 2026-12-24 09:03 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1394): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-24 09:03 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2301872-1798131643 on civil-redfish: rc=3 after 151 s, ended 17:03:08, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2 --mem 63 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.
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

