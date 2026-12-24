# COORD snapshot 2026-12-24 10:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b569f89cd020

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- FLEET-FIX agent ? last post 2026-12-24 09:59 FLEET-FIX
- SIGN-QC-SLE agent ? last post 2026-12-24 09:59 DIED
- private agent ? last post 2026-12-24 09:56 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 09:56 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 09:56 DIED
- DIE-QC2 agent ? last post 2026-12-24 09:54 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 09:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 09:52 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-24 09:51 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 09:50 DIED
- SIGN-HEAD agent ? last post 2026-12-24 09:49 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 09:49 DIED
- SMELL-WATCH agent ? last post 2026-12-24 09:48 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-24 09:45 STATE
- SIGN-KV2 agent ? last post 2026-12-24 09:39 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 09:39 RESULT
- HEAD-REBUILD agent ? last post 2026-12-24 09:38 DIED
- TOOLFIX agent ? last post 2026-12-24 09:38 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 09:29 DIED
- SPREAD-TOOL-V agent ? last post 2026-12-24 09:28 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 09:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 09:25 NEEDS-ACTION
- DIE-HEAD-PIPE agent ? last post 2026-12-24 09:23 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 09:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 09:17 HOURLY
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 09:16 STATUS
- S81-DSDV-LIVE agent ? last post 2026-12-24 09:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 09:07 STATE
- QC-FIXSOLVE agent ? last post 2026-12-24 09:07 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 09:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 09:06 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 08:59 DIED
- M11-SVC-HI agent ? last post 2026-12-24 08:52 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 08:45 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 08:44 ALERT
- S81-OUTLINE-FIT agent ? last post 2026-12-24 08:37 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 08:37 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 08:35 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 08:22 DIED
- VIEW-CANARY agent ? last post 2026-12-24 08:17 ALERT
- hub-git-sync agent ? last post 2026-12-24 07:59 FLEET
- S81-COL-STAGE2 agent ? last post 2026-12-24 07:58 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 07:38 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 07:31 DIED
- KIT-WAVE agent ? last post 2026-12-24 07:26 WAIT-STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-24 07:24 DIED
- hub-coord agent ? last post 2026-12-24 07:14 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 10:00 PST)
count_hourly (row 2026-12-24 09:19): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 1, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (324.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.1h) · owner S81-INT-R3
- [ ] STALE.KV 65 (cores 3, types 62) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1089.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (324.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (322.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (294.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (254.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (183.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3582 commits / missing none
- TOOLS-LAG qwen_kvsys 4126 commits / missing none
- TOOLS-LAG s81 4126 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 09:05 | tolera L171.25/112 units0 free210G | loved- L112.56/96 units29 free918G | outgoi L94.12/96 units26 free484G | renewe L101.46/96 units23 free615G | civil- L111.57/96 units28 free465G | mighty L149.96/96 units29 free511G | exact- L94.05/96 units30 free422G | helped L131.91/112 units36 free135G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    10:00:33 up 61 days,  5:40, 249 users,  load average: 199.72, 186.08, 187.06

## ot-run status
    ot-run status: localhost admits 74 GB (avail 312, reserve 0, fresh 0, peak 298.6) load 200/112 run 32 threads 961/112 root 91% scratch 175 GB
    epyc7 admits 21 GB (avail 153, reserve 9.7, fresh 24, peak 50.2) load 129/96 waiters 1:150 GB oldest 0.0 h run 24 threads 303/96 root 65% scratch 816 GB
    epyc8 admits 129 GB (avail 272, reserve 0, fresh 0, peak 84.8) load 71/96 waiters 1:24 GB oldest 0.1 h run 25 threads 358/96 root 73% scratch 455 GB
    epyc9 admits 171 GB (avail 320, reserve 0, fresh 0, peak 139.7) load 77/96 run 16 threads 257/96 root 66% scratch 561 GB
    epyc10 admits 178 GB (avail 315, reserve 0, fresh 0, peak 116.2) load 81/96 waiters 1:16 GB oldest 0.0 h run 20 threads 406/96 root 64% scratch 456 GB
    epyc13 admits 171 GB (avail 286, reserve 0, fresh 0, peak 67.4) load 123/96 run 27 threads 368/96 root 61% scratch 488 GB
    epyc14 admits 157 GB (avail 317, reserve 0, fresh 0, peak 135.7) load 109/96 waiters 2:148 GB oldest 0.0 h run 26 threads 617/96 root 66% scratch 375 GB
    intel3 admits 132 GB (avail 278, reserve 0, fresh 0, peak 255.3) load 181/112 run 46 threads 922/112 root 69% scratch 121 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 09:59:29 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 10:00:23 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 102.1s (after 25 launch(es))
    2026-12-24 10:00:24 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-24 10:00:24 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-24 10:00:24 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-24 10:00:24 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-24 09:30 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-526466-1798132583 on tolerant-swine: rc=1 after 865 s, ended 09:30:44, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_nl/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_nl -- env OT_AUTO_EXPORT=0 python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | evid
- 2026-12-24 09:30 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 4_1_cts [CTS] epyc9: post-CTS hold -125 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224063532/gen/hd_lep0N/smell_review/4_1_cts-1224-0930PST (rendering). Early trigge
- 2026-12-24 09:31 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild_cl08d_tap/gen/slw_fe_v1__clfe325744__cl08d14f0d/vis_review/place-gp-1224-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-24 09:32 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-42931-1798132044 on tolerant-swine: rc=1 after 1526 s, ended 09:32:45, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_sc2_leaf_up0/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_qfd_dv_s5_sc2_leaf_up0 -- env OT_AUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: -
- 2026-12-24 09:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_rst1_spread_r24b_gen3/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1224-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render
- 2026-12-24 09:32 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-451528-1798129196 on loved-redfish: rc=1 after 4382 s, ended 17:32:50, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/m14_sle_sc_v1__cl7479a5ec_MEASUREMENT/run/submit.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/m14_sle_sc_v1__cl7479a5ec_MEASUREMENT/run --mem 38 --threads 8 | class=NO-PATTERN cause=ot-run: io press
- 2026-12-24 09:32 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2725527-1798131002 on renewed-glider: rc=1 after 2575 s, ended 17:32:53, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl503f4913/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl503f4913 --mem 110 --threads 8 -- env OT_AU | class=DESIGN-FAIL cause=- drc: NOT RUN 
- 2026-12-24 09:33 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 17:33Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 09:34 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3071827-1798133450 on civil-redfish: rc=3 after 213 s, ended 17:34:16, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_hr_core_order_R2 --mem 63 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.
- 2026-12-24 09:35 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1408): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-24 09:35 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-874726-1798132939 on tolerant-swine: rc=1 after 822 s, ended 09:35:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_nl_0e59/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_nl_0e59 -- env OT_AUTO_EXPORT=0 pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - hold_ff: FAIL 
- 2026-12-24 09:37 PST DIED [DIE-QC2] ot-run oth-ubuntu-804463-1798133523 on outgoing-giraffe: rc=1 after 319 s, ended 17:37:18, log /srv/opentallas-scratch2/claude/DIE-QC2/rs0fix/bind5/logs/bind_a.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/rs0fix/bind5/repo -- env OT_TOOLSTALE_RT=/srv/opentall | class=TOOL-TRACEBACK cause=ValueError: native clock table must resolv
- 2026-12-24 09:37 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1663050-1798133837 on tolerant-swine: rc=4 after 9 s, ended 09:37:20, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/ot_s81_sstn_payload536/rebind.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/ot_s81_sstn_payload536 --mem 8 --threads 4 -- env OT_AUTO_EXPOR | class=NO-PATTERN cause=REBIND REFUSED: librar
- 2026-12-24 09:38 PST DIED [TOOLFIX] ot-run oth-ubuntu-3616645-1798133836 on renewed-glider: rc=1 after 73 s, ended 17:38:23 env=wave+5, log none, cmd: --mem 12 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOLFIX/dt1111/gate -- python3 -I /srv/opentallas-scratch2/claude/T | class=NO-LOG cause=rc 1 after 73 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 09:38 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-3640087 on renewed-glider: rc=78 after 3 s, ended 17:38:37 env=wave+13, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_review/run.log, cmd: --mem 48 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_review -- python3 -I post_place_review.py --kit | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scr
- 2026-12-24 09:38 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1695124-1798133879 on tolerant-swine: rc=1 after 45 s, ended 09:38:39, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/ot_s81_sstn_payload536/so2.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/ot_s81_sstn_payload536 --mem 4 --threads 8 -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 09:39 PST FLEET-FIX [FLEET-FIX -> COORD] 17:38Z epyc9 scratch2 free 562.4 GB (+22.7 GB/h since watch start); epyc8 scratch2 free 473 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 09:39 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_svc_hi_dsdv_svc_rs__t3: NEEDS RTL STAGE: 141 half-cycle input ends into landing rings (worst -276.5 ps); nothing run, so no padding is redone | timed from fresh (no record of this database) | first {"tt_wns_ps": -419428.41, "setup_ends_below_gate": 91500, "internal_hold_wns_ps": -533.41, "internal_hold_ends": 10290, "port_hold_ends_parent": 751
- 2026-12-24 09:39 PST DIED [SIGN-KV2] ot-run oth-ubuntu-775751-1798132840 on tolerant-swine: rc=1 after 1123 s, ended 09:39:16, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_base/run.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_ingest_eng_base --hosts intel2 -- python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-24 09:42 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1507792-1798133664 on tolerant-swine: rc=1 after 500 s, ended 09:42:38, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81hd_elemB_cv/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81hd_elemB_cv -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - hol
- 2026-12-24 09:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1451460-1798133614 on tolerant-swine: rc=1 after 601 s, ended 09:43:29, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81hd_elemA_cv/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_s81hd_elemA_cv -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - hol
- 2026-12-24 09:45 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3252933-1798133960 on civil-redfish: rc=1 after 387 s, ended 17:45:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tr
- 2026-12-24 09:46 PST SMELL [SMELL-WATCH -> KV-TIME-SIGN; cc COORD] 1 kit-class(es): kv3_hub_Ei scan [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 09:46 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit s2close.queue [SILENT] intel3: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k12d/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also
- 2026-12-24 09:46 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 2 kit-class(es): armb_t3 5_1_grt [GRT] intel3: overflow 2844 at iteration 10 (> 1000 at iteration >= 10); render intel3:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/armb_t3/gen/dsdv_slice_c1x_C__t3/smell_review/5_1_grt-1224-0945PST (rendering) | dsdv_slice_c1x_C__t9 gen_lint_yosys [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet
- 2026-12-24 09:47 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v4n check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 09:48 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDV-LIVE, COORD; cc S81-INT-R3] 1 kit-class(es): armb_t3c 5_1_grt [GRT] intel3: overflow 2844 at iteration 10 (> 1000 at iteration >= 10); render intel3:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b5live/armb_t3c/gen/dsdv_slice_c1x_C__t3/smell_review/5_1_grt-1224-0945PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural
- 2026-12-24 09:48 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_kv512W4/work/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1224-0945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-24 09:49 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3496243-1798134538 on civil-redfish: rc=3 after 13 s, ended 17:49:01, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2 --mem 63 --threads 8 -- python3 -I /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log:
- 2026-12-24 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 223 containers {'GRT-LABEL': 3, 'YOUNG': 158, 'NO-DATA': 47, 'KEEP': 5, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 kv3_pv_v1n 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3624 at round 10 > 1000] ; intel3 dsdv_slice_c1x_C__t3 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2844 at round 10 > 1000] ; intel3 dsdv_slice
- 2026-12-24 09:49 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2663065-1798134132 on mighty-parakeet: rc=1 after 456 s, ended 17:49:41, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/reN/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/reN --mem 38 --threads 8 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NOT RUN | evidence=
- 2026-12-24 09:49 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1974414-1798134260 on tolerant-swine: rc=1 after 338 s, ended 09:49:52, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_qwen_tile_node/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_ot_qwen_tile_node -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc
- 2026-12-24 09:50 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3501879-1798134555 on civil-redfish: rc=1 after 58 s, ended 17:50:08, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_R2/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_R2 --mem 20 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I / | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/v/drc_truth
- 2026-12-24 09:50 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3528061-1798134622 on civil-redfish: rc=3 after 10 s, ended 17:50:27, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_FZ_R2/r1/rb/check2.log, cmd: --hosts epyc10 --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch3/claude/rt-data/08130f8b9366/tools/die_plan/route_bind.py check -- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot
- 2026-12-24 09:50 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-3082723-1798116943 on ubuntu: rc=1 after 17692 s, ended 09:50:31, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_hub_Ei.run2.log, cmd: --mem 55 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hub_Ei/so_125552.l
- 2026-12-24 09:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1251910-1798134665 on outgoing-giraffe: rc=137 after 39 s, ended 17:51:41, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6gap/run.log, cmd: --mem 12 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6gap -- timeout 3500 docker run --rm | class=OOM cause=SIGKILL (rc 137), memory limit | evid
- 2026-12-24 09:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1254075-1798134668 on outgoing-giraffe: rc=137 after 37 s, ended 17:51:42, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6ff/run.log, cmd: --mem 12 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/legal_t6ff -- timeout 3500 docker run --rm  | class=OOM cause=SIGKILL (rc 137), memory limit | evide
- 2026-12-24 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 09:52 PST: 240 running jobs, PROGRESSING 229, PLATEAU 0, SLOW 6, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 09:53 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3603176-1798134795 on civil-redfish: rc=3 after 9 s, ended 17:53:19, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_R2/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/eighth_e0_R2 --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch3/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: ROUTE
- 2026-12-24 09:54 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2433694-1798134856 on tolerant-swine: rc=3 after 18 s, ended 09:54:28, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t26/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t26/rb --mem 64 --threads 8 -- python3 -I /srv/o | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 302c49
- 2026-12-24 09:54 PST DIED [DIE-QC2] ot-run oth-ubuntu-965189-1798133965 on outgoing-giraffe: rc=1 after 934 s, ended 17:54:56, log /srv/opentallas-scratch2/claude/DIE-QC2/rs0fix/bind5/logs/bind_a.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/rs0fix/bind5/repo -- env OT_TOOLSTALE_RT=/srv/opentall | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opent
- 2026-12-24 09:56 PST DIED [private] ot-run oth-ubuntu-3551061-1798133628 on renewed-glider: rc=1 after 1365 s, ended 17:56:27, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/su0so/run/otrun.log, cmd: --hosts epyc9 --strict-host --max-wait 21600 --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/su0so -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_gold.log: - hold_ff:
- 2026-12-24 09:56 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2537026-1798134993 on tolerant-swine: rc=3 after 23 s, ended 09:56:51, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/t8g_rb/check_i2.log, cmd: --mem 64 --threads 8 --hosts intel2 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/t8g_rb -- python3 -I /srv/o | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_i2.log: ROUTE_BIND RE
- 2026-12-24 09:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3112300-1798130731 on tolerant-swine: rc=1 after 4284 s, ended 09:56:50, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl362204c4/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t7__cl362204c4 --mem 110 --threads 8 -- env OT_A | class=DESIGN-FAIL cause=- drc: NOT RUN 
- 2026-12-24 09:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3635458-1798134869 on civil-redfish: rc=3 after 149 s, ended 17:56:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t29__cl2e5c855a/rb.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t29__cl2e5c855a/rb --mem 64 --threads 8 -- pytho | class=NO-PATTERN cause=ROUTE_BIND REFUSE
- 2026-12-24 09:59 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-408409-1798128044 on mighty-parakeet: rc=1 after 7110 s, ended 17:59:06, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_hc1_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_hc1_GOLDEN_SIGNOFF_PENDING/run --mem 38 --threads 8 -- | class=NO-PATTERN cause=ot-run: io pressur
- 2026-12-24 09:59 PST FLEET-FIX [FLEET-FIX -> COORD] 17:59Z epyc9 scratch2 free 562.1 GB (+22.3 GB/h since watch start); epyc8 scratch2 free 457 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1

