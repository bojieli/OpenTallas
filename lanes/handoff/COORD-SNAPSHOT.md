# COORD snapshot 2026-12-23 14:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 672b6c105aea

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- QC-DRC-CLASS agent ? last post 2026-12-23 14:12 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 14:11 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-23 14:11 DIED
- FLEET-FIX agent ? last post 2026-12-23 14:10 FLEET-FIX
- SIGN-QC-REST agent ? last post 2026-12-23 14:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 14:07 STATE
- SMELL-WATCH agent ? last post 2026-12-23 14:02 RENDER
- M11-SVC-HI agent ? last post 2026-12-23 13:58 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 13:58 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 13:54 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-23 13:52 STATE
- HEAD-LEP0N agent ? last post 2026-12-23 13:51 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 13:50 DIED
- hub-git-sync agent ? last post 2026-12-23 13:49 FLEET
- QC-REBUILD agent ? last post 2026-12-23 13:48 DIED
- DIE-QC2 agent ? last post 2026-12-23 13:47 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 13:46 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 13:40 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 13:40 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 13:37 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-23 13:31 ALERT
- PHY-BRIDGE agent ? last post 2026-12-23 13:29 DIED
- QC-REBUILD-3 agent ? last post 2026-12-23 13:26 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 13:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 13:17 HOURLY
- AUTO-CLOSE agent ? last post 2026-12-23 13:17 RESULT
- DIE-HEAD agent ? last post 2026-12-23 13:13 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 13:13 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 13:11 DIED
- KIT-WAVE agent ? last post 2026-12-23 13:09 WAIT-STATE
- SIGN-QC-QFD agent ? last post 2026-12-23 12:37 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 12:28 DIED
- hub-coord agent ? last post 2026-12-23 12:18 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 12:07 DIED
- KV-HGI-WIDE agent ? last post 2026-12-23 11:25 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 11:25 NEEDS-ACTION
- QC-TRIM-4 agent ? last post 2026-12-23 11:23 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 11:21 DIED
- VIEW-CANARY agent ? last post 2026-12-23 11:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 14:15 PST)
count_hourly (row 2026-12-23 14:06): signed any plan 646 | current plan 495 | deferred re-sign 27 (head 2, kv 3, qc 15, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 73 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (304.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (304.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (304.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (304.4h) · owner QC-FW
- [ ] STALE.KV 70 (cores 3, types 67) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1069.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (304.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (304.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (304.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (303h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (164.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3185 commits / missing none
- TOOLS-LAG qwen_kvsys 3729 commits / missing none
- TOOLS-LAG s81 3729 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 14:05 | tolera L41.26/112 units0 free142G | loved- L147.67/96 units30 free143G | outgoi L121.96/96 units30 free81G | renewe L111.13/96 units42 free72G | civil- L85.08/96 units30 free138G | mighty L134.69/96 units35 free76G | exact- L97.43/96 units33 free321G | helped L169.34/112 units24 free76G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    14:15:23 up 60 days,  9:55, 280 users,  load average: 88.66, 63.54, 51.64

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 122 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 0 GB (avail 71, reserve 0, fresh 0, peak 67.7) load 137/96 waiters 18:784 GB oldest 5.2 h run 27 threads 368/96 root 69% scratch 137 GB
    epyc8 admits 97 GB (avail 224, reserve 0, fresh 0, peak 317.7) load 95/96 run 29 threads 708/96 root 72% scratch 92 GB
    epyc9 admits 202 GB (avail 385, reserve 0, fresh 0, peak 316.2) load 86/96 run 43 threads 726/96 root 54% scratch 70 GB DRAINING (70 of 90 GB, new job dirs refu
    epyc10 admits 31 GB (avail 202, reserve 0, fresh 0, peak 315.8) load 103/96 waiters 6:408 GB oldest 5.4 h run 32 threads 508/96 root 75% scratch 125 GB
    epyc13 admits 110 GB (avail 244, reserve 0, fresh 0, peak 284) load 118/96 waiters 8:353 GB oldest 0.2 h run 40 threads 1100/96 root 55% scratch 87 GB DRAINING 
    epyc14 admits 107 GB (avail 240, reserve 0, fresh 0, peak 347.1) load 113/96 waiters 18:1242 GB oldest 0.3 h run 35 threads 369/96 root 69% scratch 677 GB
    intel3 admits 181 GB (avail 353, reserve 0, fresh 0, peak 146.6) load 111/112 run 19 threads 471/112 root 83% scratch 83 GB DRAINING (83 of 90 GB, new job dirs 
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 348 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 14:15 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 271 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 12:01 --disk 20 GB (default); epyc14: scratch disk /srv/openta
    ot-run status: BLOCKED 268 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 12:04 --disk 3 GB; epyc14: scrat
    ot-run status: BLOCKED 260 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 11:57 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 226 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fw_v2__cl8f84514c: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 226 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/p/slw_fe_v2__clf110fab2: 10:39 --disk 3 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 200 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/vd_stm_v2_cl7b3062fa: 11:54 --disk 20 GB (default); no refusal on the o
    ot-run status: BLOCKED 146 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/timing/slw_hc3__clccfc3e6b__pv39aac7a1/diff: 12:00 --disk 2 GB; no refu
    ot-run status: BLOCKED 127 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 14:09 --disk 20 GB (default); localhost: scratch disk /srv/o
    ot-run status: BLOCKED 121 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/coll_ftc: 14:09 --disk 20 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 115 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v2__cl69f5e854: 14:09 --disk 6 GB; no refusal on the ot-run side: th
    ot-run status: BLOCKED 61 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe2: 14:11 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-h
    ot-run status: BLOCKED 53 min QC-SLW-PROOF /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cla2: 13:43 --disk 20 GB (default); no refusal on the ot-run side: the h
    ot-run status: BLOCKED 30 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/hhK: 14:05 --disk 20 GB (default); no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 30 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/h/sle_fw_v3: 13:55 --disk 1 GB; no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 28 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_clc6d66f5b: 14:07 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 26 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB7_1223/gen/kv3_pv_v1n: 14:09 --disk 25 GB; no refusal on th
    ot-run status: BLOCKED 16 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/so/fe1: 14:10 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-h
    ot-run status: BLOCKED 15 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/ps: 14:11 --disk 2 GB; intel3: scratch disk /srv/opentallas-scratch has 
    ot-run status: BLOCKED 12 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cbn_so14: 14:13 --disk 20 GB (default); no refusal on the ot-run side: the

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 14:15:21 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/svc_hi_dsdv_svc_rs__t4_att: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-23 14:15:21 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-23 14:15:22 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 14:15:22 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/phy_ucie_kv: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for phy_ucie_kv: not held
    2026-12-23 14:15:22 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/phy_ucie_kv (type, 1 replicas) event-key qwen_compute_qc_r002t_cland23_1209 plan plan_roll_qwen_compute_r002t.json@7180415f8a94 src qwen
    2026-12-23 14:15:22 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 13:19 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 51 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:20 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-958186-1798060648 on outgoing-giraffe: rc=1 after 172 s, ended 21:20:13, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp/logQ.txt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_host_n_pg/cmp --mem 24 --threads 4 -- docker run --rm --name cmp_Q --net | class=TOOL-TRACEBACK cause=Error: cmp.tcl, 189 STA-2204
- 2026-12-23 13:21 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 57 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:22 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 53 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:23 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-2952425-1798059013 on mighty-parakeet: rc=2 after 1971 s, ended 21:23:00 env=wave+0, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/run_armL1d.log, cmd: --mem 18 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/armL/kit -- bash /srv/opentallas-scratc | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_s2/run_gr
- 2026-12-23 13:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1751904-1798056189 on mighty-parakeet: rc=1 after 4797 s, ended 21:23:03, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctl/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctl --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - hold_ff: FAIL
- 2026-12-23 13:23 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-3114056-1798059357 on mighty-parakeet: rc=2 after 1655 s, ended 21:23:26 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L3/run_L3.log, cmd: --mem 18 --threads 16 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L3/kit -- bash  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_
- 2026-12-23 13:23 PST DIED [DIE-QC2] ot-run oth-ubuntu-3895617-1798061008 on civil-redfish: rc=127 after 12 s, ended 21:23:33, log none, cmd: --mem 16 --threads 2 --hosts civil-redfish,epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/ctlm_pincheck --disk 1 -- docker run --rm -i | class=SETUP cause=command could not start (rc 127)
- 2026-12-23 13:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1751940-1798056189 on mighty-parakeet: rc=1 after 4852 s, ended 21:23:58, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctlns/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks10_ctlns --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.log: - hold_ff: FA
- 2026-12-23 13:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 55 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:24 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-3033861-1798061038 on tolerant-swine: rc=139 after 40 s, ended 13:24:25, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/cl1_trim/w/rep2.json.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/cl1_trim --mem 40 --threads 2 -- docker run --rm --network none --memory 40 | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-23 13:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 716f8e39f69a: RuntimeError: /srv/opentallas-scratch2/claude/rt: 94 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-23 13:26 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 21:26Z [intel2: NO NEW FOLDERS until it is back at 100 GB (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 13:26 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-3113900-1798059357 on mighty-parakeet: rc=2 after 1847 s, ended 21:26:38 env=wave+0, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L2/run_L2.log, cmd: --mem 18 --threads 16 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armL/L2/kit -- bash  | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./cbf_q00_
- 2026-12-23 13:29 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (954): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 13:29 PST FLEET-FIX [FLEET-FIX -> COORD] ALERT 21:29Z epyc8 scratch2 free 46 GB < 50 GB (QC kit 10 about to start)
- 2026-12-23 13:29 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-829024-1798061348 on ubuntu: rc=1 after 26 s, ended 13:29:29, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/work/eco -- bash /srv/opentallas-scratch2/clau | class=NO-LOG cause=rc 1 after 26 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 13:30 PST SMELL [SMELL-WATCH -> DIE-HEAD-PIPE; cc COORD] 1 kit-class(es): die_pg_connect_check.py check [SILENT] intel2: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 13:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays fb3366737a6d: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 13:31 PST SMELL [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 kit-class(es): pws run [SILENT] epyc8: log silent 1.9 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 13:31 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-3447683-1798052386 on renewed-glider: rc=1 after 9114 s, ended 21:31:36, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/so327/ot_eco.log, cmd: --hosts epyc9 --no-spill --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/so327 --mem 50 --threads 8 -- bash /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco_hold.log: rc=1 | evidence=./e
- 2026-12-23 13:31 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2236285-1798048389 on tolerant-swine: rc=1 after 13738 s, ended 13:31:52 env=wave+0, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl__cla4f6f12f/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl__cla4f6f12f --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: -
- 2026-12-23 13:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 13:34 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-864271-1798060447 on outgoing-giraffe: rc=1 after 1212 s, ended 21:34:14, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest8/r1/route.log, cmd: --hosts epyc8 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtest8 -- docker run --rm --network none --memory 48g  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.log: [ERROR DRT
- 2026-12-23 13:34 PST FLEET-FIX [FLEET-FIX -> COORD] 21:34Z epyc9 scratch2 free 88.2 GB (+16.7 GB/h since watch start); epyc8 scratch2 free 63 GB; epyc9 root 121 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 13:37 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 21:37Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 13:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ff5b98021f43 != hub 716f8e39f69a
- 2026-12-23 13:40 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1513071-1798061808 on outgoing-giraffe: rc=1 after 206 s, ended 21:40:05, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_kv512V/bind.log, cmd: --mem 64 --threads 4 --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_kv512V -- sg ubuntu  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: Module
- 2026-12-23 13:40 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3231558-1798061381 on loved-redfish: rc=1 after 661 s, ended 21:40:36, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relay_work/glue_on2.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/relay_work/glue_on -- env OT_PLAN_GATE_BASELINE=/sr | class=TOOL-TRACEBACK cause=ValueError: native clock table must resol
- 2026-12-23 13:43 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 21:43Z: MemAvailable 302 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 13:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 21:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:322GB/oomkill+0/earlyoom+0 epyc10:246GB/oomkill+2/earlyoom+0 epyc13:429GB/oomkill+0/earlyoom+0 epyc14:360GB/oomkill+0/earlyoom+0 intel3:111GB/oomkill+0/earlyoom+0 epyc7:173GB/oomkill+2/earlyoom+0
- 2026-12-23 13:45 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 6 kit-class(es): p2 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] intel3: log silent 
- 2026-12-23 13:45 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2601922-1798062355 on renewed-glider: rc=1 after 7 s, ended 21:45:58, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/so327/band2/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/so327/band2 --mem 45 --threads 8 -- bash /srv/opentallas-scratch2/claude/HEAD | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: [ERROR STA-0340] cann
- 2026-12-23 13:46 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-GEOM-STUCK, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v3 3_5_place_dp [SILENT] intel2: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 120 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one al
- 2026-12-23 13:46 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-165123-1798062056 on civil-redfish: rc=10 after 347 s, ended 21:46:38 env=wave+6, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/resynth_t3.out, cmd: --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t3b_m9_resynth/gen/ot_s81sl_leaf__t3 --stage /srv/opentallas- | class=SETUP cause=FAIL_PREFLOOR stage resume: goal synth u
- 2026-12-23 13:47 PST DIED [DIE-QC2] ot-run oth-ubuntu-1798491-1798062362 on outgoing-giraffe: rc=1 after 106 s, ended 21:47:42, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_att6_m11r.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind_att6_m11r.log
- 2026-12-23 13:48 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1611830-1798062014 on outgoing-giraffe: rc=1 after 500 s, ended 21:48:29, log /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/ep3/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/hk/cl5ea/ep3 --mem 64 --threads 8 -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=Error: session3.tcl, 95 error renaming "/ou
- 2026-12-23 13:49 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 7658 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DISK.txt lanes/posts/COUNT-AUDIT-HGIV6-DIEFIT-DR
- 2026-12-23 13:49 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2825563-1798060727 on loved-redfish: rc=1 after 1843 s, ended 21:49:24, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtestA/r1/route.log, cmd: --hosts epyc7 --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtestA -- docker run --rm --network none --memory 24g  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.log: [ERROR DRT-0
- 2026-12-23 13:50 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-4190700-1798061641 on mighty-parakeet: rc=1 after 987 s, ended 21:50:23 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/ctl_stn3/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/ctl_stn3 --mem 54 --disk 4 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPORT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT 
- 2026-12-23 13:51 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1459597-1798061683 on outgoing-giraffe: rc=1 after 1490 s, ended 21:51:22, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtestB/run/r1/route.log, cmd: --hosts epyc8 --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/armtestB/run -- docker run --rm --network none --memory  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.log: [ERRO
- 2026-12-23 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 13:52 PST: 196 running jobs, PROGRESSING 179, PLATEAU 2, SLOW 9, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 13:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 13:55 PST FLEET-FIX [FLEET-FIX -> COORD] 21:55Z epyc9 scratch2 free 77.5 GB (+12.1 GB/h since watch start); epyc8 scratch2 free 59 GB; epyc9 root 140 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 13:58 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1890898-1798060281 on renewed-glider: rc=1 after 4043 s, ended 21:58:18, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fw_trim/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/fw_trim --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.log: DRC_T
- 2026-12-23 13:58 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-651240-1798062919 on mighty-parakeet: rc=2 after 216 s, ended 21:58:50 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a2/otrun_rr.log, cmd: --mem 64 --threads 12 --disk 5 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_a2 -- bash -c doc | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./
- 2026-12-23 14:00 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2871031-1798063202 on renewed-glider: rc=3 after 11 s, ended 22:00:08, log /srv/opentallas-scratch2/claude/QC-IDLE-5/cbn_q00__cldbcda913/rb9.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/cbn_q00__cldbcda913 --mem 54 --threads 8 -- python3 -I /srv/opentallas-scratch | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb9.log: ROUTE_BIND REFUSED
- 2026-12-23 14:00 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (975): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221
- 2026-12-23 14:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 17c9dd12fb22 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 14:01 PST SMELL [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 kit-class(es): ot_s81sl_kv_leaf__t2 1_2_yosys [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 14:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet | p1 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule
- 2026-12-23 14:02 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-800614-1798063307 on civil-redfish: rc=1 after 40 s, ended 22:02:24, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/h10/m/mk.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/h10/m --mem 30 --threads 8 -- docker run --rm | class=TOOL-TRACEBACK cause=AttributeError: 'dbTech
- 2026-12-23 14:02 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512d2c/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1223-1400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-23 14:04 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2004913-1798062799 on outgoing-giraffe: rc=1 after 688 s, ended 22:04:39, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep2/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep2 --mem 48 --threads 8 -- env OT_LANE=QC-DRC-CLASS python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/d
- 2026-12-23 14:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 14:10 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2998939-1798063799 on tolerant-swine: rc=3 after 12 s, ended 14:10:07, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2/rb.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix_i2 --mem 40 --threads 8 -- python3 -I /srv/op | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: RO
- 2026-12-23 14:10 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 22:10Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 14:11 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2958479-1798063458 on renewed-glider: rc=1 after 410 s, ended 22:11:02, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_eco9/w/launch_TT_mv.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_eco9/w --mem 24 --threads 4 -- docker run --rm --network none --memo | class=TOOL-TRACEBACK cause=Error: session.tcl, 338 wrong # ar
- 2026-12-23 14:11 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-2516797-1798055760 on outgoing-giraffe: rc=1 after 8143 s, ended 22:11:39 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e/col_h9_r1__t1__cl49d7a23e__pva2370bfd/s2close/k3_clk2.log, cmd: --mem 60 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/p4e/col_h9_r1__t1__cl49d7a23e__pva2370bfd -- bash / | class=DES
- 2026-12-23 14:12 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2508542-1798063953 on outgoing-giraffe: rc=1 after 26 s, ended 22:12:50, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep3/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_nl_a0c_rep3 --mem 48 --threads 8 -- docker run --rm --network none  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r1/route.l

