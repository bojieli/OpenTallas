# COORD snapshot 2026-12-24 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6605b25e6fd7

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- S81-DSDV-LIVE agent ? last post 2026-12-24 10:29 DIED
- private agent ? last post 2026-12-24 10:29 DIED
- SIGN-KV2 agent ? last post 2026-12-24 10:29 DIED
- hub-coord agent ? last post 2026-12-24 10:26 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 10:25 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 10:23 DIED
- M11-SVC-HI agent ? last post 2026-12-24 10:22 DIED
- FLEET-FIX agent ? last post 2026-12-24 10:21 FLEET-FIX
- CLOSURE-SVC-LO agent ? last post 2026-12-24 10:20 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 10:20 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 10:18 STATUS
- SMELL-WATCH agent ? last post 2026-12-24 10:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-24 10:17 HOURLY
- S81-LEAF-SIGN agent ? last post 2026-12-24 10:11 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 10:07 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-24 10:07 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-24 10:03 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 09:59 DIED
- DIE-QC2 agent ? last post 2026-12-24 09:54 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 09:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 09:52 STATE
- KV-TIME-SIGN agent ? last post 2026-12-24 09:50 DIED
- SIGN-HEAD agent ? last post 2026-12-24 09:49 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 09:45 STATE
- AUTO-CLOSE agent ? last post 2026-12-24 09:39 RESULT
- HEAD-REBUILD agent ? last post 2026-12-24 09:38 DIED
- TOOLFIX agent ? last post 2026-12-24 09:38 DIED
- SPREAD-TOOL-V agent ? last post 2026-12-24 09:28 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 09:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 09:25 NEEDS-ACTION
- DIE-HEAD-PIPE agent ? last post 2026-12-24 09:23 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 09:20 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 09:07 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 09:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 09:06 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 08:45 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:37 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 08:22 DIED
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT
- hub-git-sync agent ? last post 2026-12-24 07:59 FLEET
- S81-COL-STAGE2 agent ? last post 2026-12-24 07:58 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 10:30 PST)
count_hourly (row 2026-12-24 10:01): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 1, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 67/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c) · running, no result 1 (qfd_tile_nl_a0c)
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (324.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.6h) · owner QC-FW
- [ ] STALE.KV 65 (cores 3, types 62) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1090.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (323.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (294.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (255.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (184.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3610 commits / missing none
- TOOLS-LAG qwen_kvsys 4154 commits / missing none
- TOOLS-LAG s81 4154 commits / missing none
- TOOLS-LAG s81_head 17 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 10:05 | tolera L161.66/112 units0 free176G | loved- L130.26/96 units23 free817G | outgoi L62.39/96 units24 free455G | renewe L69.48/96 units14 free559G | civil- L79.16/96 units21 free452G | mighty L137.27/96 units30 free481G | exact- L111.78/96 units25 free372G | helped L167.08/112 units42 free120G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    10:30:35 up 61 days,  6:10, 235 users,  load average: 185.77, 190.42, 183.54

## ot-run status
    ot-run status: localhost admits 64 GB (avail 296, reserve 0, fresh 0, peak 124) load 186/112 run 29 threads 941/112 root 91% scratch 169 GB
    epyc7 admits 0 GB (avail 200, reserve 117.7, fresh 24, peak 29) load 120/96 waiters 1:48 GB oldest 0.0 h run 20 threads 265/96 root 65% scratch 796 GB
    epyc8 admits 184 GB (avail 358, reserve 0, fresh 0, peak 77.3) load 76/96 run 25 threads 370/96 root 72% scratch 430 GB
    epyc9 admits 211 GB (avail 399, reserve 0, fresh 0, peak 238.2) load 69/96 waiters 1:100 GB oldest 0.0 h run 21 threads 325/96 root 66% scratch 515 GB
    epyc10 admits 173 GB (avail 341, reserve 0, fresh 0, peak 103.2) load 72/96 run 26 threads 450/96 root 64% scratch 696 GB
    epyc13 admits 73 GB (avail 261, reserve 73.9, fresh 0, peak 65.4) load 103/96 run 34 threads 416/96 root 61% scratch 462 GB
    epyc14 admits 188 GB (avail 364, reserve 0, fresh 0, peak 209.5) load 105/96 run 29 threads 665/96 root 66% scratch 340 GB
    intel3 admits 109 GB (avail 242, reserve 0, fresh 0, peak 229.7) load 188/112 run 42 threads 878/112 root 69% scratch 105 GB
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 10:28:48 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 17 commits / missing none
    2026-12-24 10:28:48 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3610 commits / missing none
    2026-12-24 10:29:42 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 10:29:43 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 52.1s (after 25 launch(es))
    2026-12-24 10:29:44 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 10:29:58 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 324.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 324.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 09:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3112300-1798130731 on tolerant-swine: rc=1 after 4284 s, ended 09:56:50, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl362204c4/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl362204c4 --mem 110 --threads 8 -- env OT_A | class=DESIGN-FAIL cause=- drc: NOT RUN 
- 2026-12-24 09:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3635458-1798134869 on civil-redfish: rc=3 after 149 s, ended 17:56:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t29__cl2e5c855a/rb.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t29__cl2e5c855a/rb --mem 64 --threads 8 -- pytho | class=NO-PATTERN cause=ROUTE_BIND REFUSE
- 2026-12-24 09:59 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-408409-1798128044 on mighty-parakeet: rc=1 after 7110 s, ended 17:59:06, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_hc1_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_hc1_GOLDEN_SIGNOFF_PENDING/run --mem 38 --threads 8 -- | class=NO-PATTERN cause=ot-run: io pressur
- 2026-12-24 09:59 PST FLEET-FIX [FLEET-FIX -> COORD] 17:59Z epyc9 scratch2 free 562.1 GB (+22.3 GB/h since watch start); epyc8 scratch2 free 457 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 10:01 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): core_nk shorts [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:01 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:02 PST SMELL [SMELL-WATCH -> S81-GROWTH-PLAN; cc COORD] 1 kit-class(es): dsdv_slice_c3x_C__t1 gen_lint_yosys [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-4109749-1798135244 on renewed-glider: rc=1 after 150 s, ended 18:03:09, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512W4/pic/render.log, cmd: --mem 24 --threads 4 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512W4/pic -- bash  | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./rend
- 2026-12-24 10:03 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2184349-1798134495 on tolerant-swine: rc=1 after 899 s, ended 10:03:06, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_base/run3.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_base --hosts intel2 -- python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run3.l
- 2026-12-24 10:03 PST DIED [SIGN-KV2] ot-run oth-ubuntu-2185086-1798134495 on tolerant-swine: rc=1 after 913 s, ended 10:03:20, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_R2/run3.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_R2 --hosts intel2 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run3.log
- 2026-12-24 10:03 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): tmpu9j9x_xw lb_1995_1995 [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | ebe92d811b18 lb_1995_1995 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-24 10:03 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v6n check [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:04 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst5_ftfix_dpl2/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1224-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-24 10:04 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v1n PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/s2q5_pv_v1n_1224/c5_v1n_s2q5_1224/gen/kv3_pv_v1n/vis_review/place-gp-1224-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-24 10:06 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 18:06Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 10:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 10:07 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2101655-1798134412 on tolerant-swine: rc=1 after 1264 s, ended 10:07:51, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81_kp4_dchn/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81_kp4_dchn -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:
- 2026-12-24 10:07 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6109 min, rt/current b569f89cd020: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 10:10 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 10:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1414): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-24 10:11 PST DIED [S81-LEAF-SIGN] ot-run otrun-civil-redfish-4049586 on civil-redfish: rc=78 after 5 s, ended 18:11:17 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/grt_hand.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t30 --stage /srv/opentallas-scratch2/claude/S81- | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /srv/opentallas
- 2026-12-24 10:11 PST DIED [hub-coord] ot-run otrun-tolerant-swine-3110538 on tolerant-swine: rc=78 after 4 s, ended 10:11:46, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-TRIM-4/fw3_dry.log, cmd: --threads 1 --disk 1 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw3/dry --mem 40 -- docker run --rm --network none --me | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-24 10:13 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4004588-1798135980 on ubuntu: rc=10 after 28 s, ended 10:13:04, log none, cmd: --mem 16 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6_dpl2/gen/svc_hi_dsdv_svc_rs_ | class=SETUP cause=command could not start (rc 10) | evidence=./env_provenance_check.log: 2026-12-22 07:54:40 UTC ENV-PROVENANCE PASS: sourc
- 2026-12-24 10:15 PST DIED [hub-coord] ot-run oth-ubuntu-164776-1798135954 on tolerant-swine: rc=3 after 160 s, ended 10:15:10, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-TRIM-4/fw2_build.log, cmd: --threads 1 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw2/build --mem 40 -- docker run --rm --network none -- | class=NO-PATTERN cause=REFUSE: the edited BPins carry 8 acces
- 2026-12-24 10:15 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_trial_c3x_low2 sdc_lint [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 114 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the uns
- 2026-12-24 10:16 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): ce1dfe82fe46 lb_1995_1995 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 10:17 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v8e run [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 10:17 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3455598-1798136256 on tolerant-swine: rc=125 after 8 s, ended 10:17:39, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l0/ref/ref.log, cmd: --mem 20 --threads 2 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l0/ref -- docker ru | class=NO-PATTERN cause=XOR2xp5_ASAP7_75t_SL; job l
- 2026-12-24 10:17 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: ap-render-dpkit-kv512W4-place PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512W4/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1224-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-24 10:17 PST DIED [hub-coord] ot-run oth-ubuntu-225049-1798136118 on tolerant-swine: rc=3 after 138 s, ended 10:17:31, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-TRIM-4/fw3b_build.log, cmd: --threads 1 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fw3b/build --mem 40 -- docker run --rm --network none - | class=NO-PATTERN cause=REFUSE: the edited BPins carry 28 acc
- 2026-12-24 10:17 PST DIED [hub-coord] ot-run oth-ubuntu-224742-1798136117 on tolerant-swine: rc=3 after 164 s, ended 10:17:57, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-TRIM-4/fe1b_build.log, cmd: --threads 1 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/p/fe1b/build --mem 40 -- docker run --rm --network none - | class=NO-PATTERN cause=REFUSE: the edited BPins carry 20 acc
- 2026-12-24 10:18 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-253933-1798132263 on tolerant-swine: rc=1 after 4078 s, ended 10:18:56, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t17/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t17 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=.
- 2026-12-24 10:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 10:20 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1863727-1798136380 on outgoing-giraffe: rc=1 after 23 s, ended 18:19:59, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6gapA/run.log, cmd: --mem 36 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6gapA -- timeout 3000 docker run --r | class=TOOL-TRACEBACK cause=Error: legalA.tcl, 26 Inval
- 2026-12-24 10:20 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3424412-1798136227 on tolerant-swine: rc=1 after 202 s, ended 10:20:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l0/ref/ref.log, cmd: --mem 20 --threads 2 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_qc_su_lane_w_l0/ref -- docker ru | class=TOOL-TRACEBACK cause=Error: session.tcl, 115
- 2026-12-24 10:21 PST FLEET-FIX [FLEET-FIX -> COORD] 18:20Z epyc9 scratch2 free 547.4 GB (+21.4 GB/h since watch start); epyc8 scratch2 free 441 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 10:21 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2684314-1798133577 on loved-redfish: rc=1 after 2902 s, ended 18:21:14, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q11__cl5cc92dfe/so62/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q11__cl5cc92dfe/so62 --mem 40 --threads 8 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: 
- 2026-12-24 10:21 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-235138-1798132243 on tolerant-swine: rc=1 after 4248 s, ended 10:21:26, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t12/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t12 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=- hold_ff: NOT RUN (FF uncl
- 2026-12-24 10:22 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2956080-1798134062 on loved-redfish: rc=1 after 2488 s, ended 18:22:21, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t30__cl6a190133/so.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t30__cl6a190133 --mem 32 --threads 8 -- env OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN 
- 2026-12-24 10:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3443319-1798134945 on loved-redfish: rc=137 after 1613 s, ended 18:22:32 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst5_ftfix_dpl2/dpl2.out, cmd: --mem 16 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst5_ftfix_dpl2/gen/svc_hi | class=OOM cause=SIGKILL (rc 137), memor
- 2026-12-24 10:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-4022546-1798136045 on ubuntu: rc=137 after 535 s, ended 10:22:35, log none, cmd: --mem 16 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6_dpl2/gen/svc_hi_dsdv_svc_rs_ | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run_do-3_5_place_dp.log: OT_FACE_FLOPS released 47285 pin registers for DPL (
- 2026-12-24 10:23 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2962169-1798134069 on loved-redfish: rc=1 after 2550 s, ended 18:23:33, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t20/so.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t20 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=.
- 2026-12-24 10:23 PST DIED [SIGN-KV2] ot-run otrun-tolerant-swine-3804648 on tolerant-swine: rc=78 after 4 s, ended 10:23:42, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1/run5.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1 --hosts intel2 -- python3 -I /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-sc
- 2026-12-24 10:23 PST DIED [SIGN-KV2] ot-run otrun-tolerant-swine-3806122 on tolerant-swine: rc=78 after 5 s, ended 10:23:45, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q3/run5.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q3 --hosts intel2 -- python3 -I /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-sc
- 2026-12-24 10:24 PST DIED [SIGN-KV2] ot-run otrun-mighty-parakeet-3621739 on mighty-parakeet: rc=78 after 8 s, ended 18:24:04, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run5.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-
- 2026-12-24 10:25 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1413464-1798130556 on mighty-parakeet: rc=1 after 6158 s, ended 18:25:05, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q01__clab6e67f2/so62/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbn_q01__clab6e67f2/so62 --mem 50 --threads 8 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log
- 2026-12-24 10:26 PST DIED [hub-coord] ot-run otrun-tolerant-swine-3952701 on tolerant-swine: rc=78 after 6 s, ended 10:26:23, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/QC-TRIM-4/scan_fw2n.log, cmd: --threads 1 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/scan/fw2n --mem 30 -- docker run --rm --network none --me | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input
- 2026-12-24 10:26 PST DIED [private] ot-run oth-ubuntu-3891684-1798136721 on tolerant-swine: rc=1 after 102 s, ended 10:26:58, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w517_s_d4_bci00_codex_DO_NOT_COUNT/run.log, cmd: --mem 38 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w517_s_d | class=DESIGN-FA
- 2026-12-24 10:27 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3850426-1798136670 on tolerant-swine: rc=1 after 166 s, ended 10:27:10, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q3/run5.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q3 --hosts intel2 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run5.log: - drc:
- 2026-12-24 10:27 PST DIED [private] ot-run oth-ubuntu-3865890-1798136691 on tolerant-swine: rc=1 after 152 s, ended 10:27:17, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w515_n_d8_nb_codex_DO_NOT_COUNT/run.log, cmd: --mem 38 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w515_n_d | class=DESIGN-FAIL 
- 2026-12-24 10:27 PST DIED [private] ot-run oth-ubuntu-3857945-1798136681 on tolerant-swine: rc=1 after 169 s, ended 10:27:22, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w515_n_d8_local32_codex_DO_NOT_COUNT/run.log, cmd: --mem 38 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w515_n_d | class=DESIGN-
- 2026-12-24 10:27 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3850037-1798136670 on tolerant-swine: rc=1 after 188 s, ended 10:27:32, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1/run5.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1 --hosts intel2 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run5.log: - drc:
- 2026-12-24 10:28 PST DIED [S81-DSDV-LIVE] ot-run otrun-civil-redfish-434004 on civil-redfish: rc=78 after 4 s, ended 18:28:32, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/armb_t7z/gen/launch.log, cmd: --mem 65 --threads 12 --hosts epyc10 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/armb_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 10:28 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3230220-1798136035 on tolerant-swine: rc=1 after 897 s, ended 10:28:45, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_base/run4.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_base --hosts intel2 -- python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run4.l
- 2026-12-24 10:29 PST DIED [S81-DSDV-LIVE] ot-run otrun-civil-redfish-446669 on civil-redfish: rc=78 after 2 s, ended 18:29:00, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/armb_lepz/gen/launch.log, cmd: --mem 65 --threads 12 --hosts epyc10 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/armb_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-24 10:29 PST DIED [private] ot-run oth-ubuntu-3916317-1798136740 on tolerant-swine: rc=1 after 207 s, ended 10:29:02, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w517_s_d4_bci10_codex_DO_NOT_COUNT/run.log, cmd: --mem 38 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w517_s_d | class=DESIGN-FA
- 2026-12-24 10:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3230235-1798136035 on tolerant-swine: rc=1 after 930 s, ended 10:29:18, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_R2/run4.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_R2 --hosts intel2 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run4.log
- 2026-12-24 10:29 PST DIED [private] ot-run oth-ubuntu-3877350-1798136705 on tolerant-swine: rc=1 after 274 s, ended 10:29:34, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w515_n_d8_rsf_codex_DO_NOT_COUNT/run.log, cmd: --mem 38 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cland/so_qc_cland_w515_n_d | class=DESIGN-FAIL
- 2026-12-24 10:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3636772-1798136687 on mighty-parakeet: rc=1 after 298 s, ended 18:29:40, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run5.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run5.log: - drc

