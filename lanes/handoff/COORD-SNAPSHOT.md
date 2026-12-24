# COORD snapshot 2026-12-24 03:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e7524dcf7975

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- DIE-HEAD-PIPE agent ? last post 2026-12-24 03:43 DIED
- PIN-GAP agent ? last post 2026-12-24 03:43 DIED
- FLEET-FIX agent ? last post 2026-12-24 03:42 KEEP-SWEEP
- SIGN-QC-SLE agent ? last post 2026-12-24 03:42 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 03:42 DIED
- private agent ? last post 2026-12-24 03:41 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 03:40 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-24 03:40 DIED
- M11-SVC-HI agent ? last post 2026-12-24 03:33 DIED
- SMELL-WATCH agent ? last post 2026-12-24 03:32 RENDER
- SPREAD-TOOL agent ? last post 2026-12-24 03:32 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 03:28 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 03:24 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 03:23 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 03:22 DRIFT
- CBC-RULES-1119 agent ? last post 2026-12-24 03:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-24 03:15 NOTICE
- QC-REBUILD agent ? last post 2026-12-24 03:13 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 03:09 STATUS
- CLOSURE-SVC-LO agent ? last post 2026-12-24 03:09 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 03:07 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-24 03:03 ALERT
- S81-WIDE-A4 agent ? last post 2026-12-24 03:01 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 02:52 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-24 02:48 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 02:41 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 02:26 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 02:26 ALERT
- QC-RESET-PINS agent ? last post 2026-12-24 02:26 DIED
- SIGN-HEAD agent ? last post 2026-12-24 02:22 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-24 02:21 DIED
- KV-WIDE agent ? last post 2026-12-24 02:19 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 02:15 DIED
- WS-DISK agent ? last post 2026-12-24 02:12 FLEET-FIX
- hub-git-sync agent ? last post 2026-12-24 01:58 FLEET
- QC-IDLE-5 agent ? last post 2026-12-24 01:48 DIED
- SIGN-KV2 agent ? last post 2026-12-24 01:46 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 01:26 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 01:21 DIED
- KIT-WAVE agent ? last post 2026-12-24 01:18 WAIT-STATE
- VIEW-CANARY agent ? last post 2026-12-24 01:17 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 01:11 DIED
- DIE-QC2 agent ? last post 2026-12-24 01:06 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 03:45 PST)
count_hourly (row 2026-12-24 03:05): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 19 (cbn_q00__cldbcda913, +18) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 72 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (317.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.9h) · owner S81-INT-R3
- [ ] STALE.KV 69 (cores 2, types 67) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 19, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1083.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.9h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (317.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (316.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (288h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (248.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3391 commits / missing none
- TOOLS-LAG qwen_kvsys 3935 commits / missing none
- TOOLS-LAG s81 3935 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 03:05 | tolera L110.07/112 units0 free201G | loved- L94.08/96 units25 free56G | outgoi L68.39/96 units27 free283G | renewe L82.85/96 units39 free354G | civil- L110.42/96 units26 free163G | mighty L108.26/96 units24 free223G | exact- L94.92/96 units33 free629G | helped L108.87/112 units20 free50G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    03:45:30 up 60 days, 23:25, 246 users,  load average: 131.32, 120.23, 117.95

## ot-run status
    ot-run status: localhost admits 236 GB (avail 414, reserve 0, fresh 0, peak 123.3) load 131/112 run 24 threads 855/112 root 98% scratch 189 GB ONLY --dir on scr
    epyc7 admits 169 GB (avail 472, reserve 137, fresh 0, peak 117.1) load 120/96 run 25 threads 324/96 root 64% scratch 110 GB
    epyc8 admits 210 GB (avail 398, reserve 0, fresh 0, peak 416.2) load 183/96 waiters 2:94 GB oldest 0.0 h run 44 threads 503/96 root 72% scratch 219 GB
    epyc9 admits 235 GB (avail 437, reserve 0, fresh 0, peak 158.2) load 40/96 run 35 threads 562/96 root 66% scratch 408 GB
    epyc10 admits 65 GB (avail 175, reserve 0, fresh 0, peak 195.8) load 117/96 waiters 3:193 GB oldest 0.9 h run 27 threads 367/96 root 68% scratch 152 GB
    epyc13 admits 275 GB (avail 427, reserve 0, fresh 0, peak 103.4) load 86/96 run 20 threads 258/96 root 60% scratch 231 GB
    epyc14 admits 206 GB (avail 392, reserve 0, fresh 0, peak 211.2) load 132/96 waiters 1:80 GB oldest 0.0 h run 38 threads 564/96 root 60% scratch 583 GB
    intel3 admits 174 GB (avail 342, reserve 0, fresh 0, peak 41.8) load 86/112 run 17 threads 567/112 root 69% scratch 84 GB DRAINING (84 of 90 GB, new job dirs re
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 03:43:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3935 commits / missing none
    2026-12-24 03:43:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-24 03:43:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3391 commits / missing none
    2026-12-24 03:44:51 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 102.9s (after 24 launch(es))
    2026-12-24 03:44:52 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 03:45:05 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 317.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 317.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 03:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 03:09 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3169504-1798109511 on outgoing-giraffe: rc=4 after 1076 s, ended 11:09:39, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2rs/bind.log, cmd: --mem 96 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2rs -- sg ubuntu -c e | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bi
- 2026-12-24 03:09 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3595532-1798110515 on outgoing-giraffe: rc=2 after 78 s, ended 11:09:47, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_out/bind.log, cmd: --mem 60 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_out -- sg ubuntu -c env PYTHONDONT | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: p
- 2026-12-24 03:09 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-627724-1798106919 on mighty-parakeet: rc=1 after 3667 s, ended 11:09:40, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/dt13/ctl/drc_truth.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/dt13/ctl --mem 47 --threads 8 -- env OT_LANE=QC-DRC-CLASS py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_TRUT
- 2026-12-24 03:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1283): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-
- 2026-12-24 03:11 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-3409661 on loved-redfish: rc=78 after 13 s, ended 11:11:20, log none, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r4 -- true | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-scratch has 46 GB free < floor 50 GB (the root 
- 2026-12-24 03:12 PST DIED [private] ot-run oth-ubuntu-1096001-1798110140 on civil-redfish: rc=1 after 614 s, ended 11:12:17, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/trial/otrun.log, cmd: --hosts epyc10 --priority die --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/trial --mem 50 --threads 4 -- bash /srv/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./otrun.log: [ERR
- 2026-12-24 03:13 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-3477288 on loved-redfish: rc=78 after 6 s, ended 11:13:34, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft/ot_o.log, cmd: --mem 30 --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft --hosts epyc7 --strict-host -- bash /srv/opentallas-scratch2/claude/RS-T6-ROWS/ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-
- 2026-12-24 03:13 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-3477290 on loved-redfish: rc=78 after 7 s, ended 11:13:35, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft/ot_p.log, cmd: --mem 30 --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft --hosts epyc7 --strict-host -- bash /srv/opentallas-scratch2/claude/RS-T6-ROWS/ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-
- 2026-12-24 03:13 PST DIED [RS-T6-ROWS] ot-run otrun-loved-redfish-3477285 on loved-redfish: rc=78 after 7 s, ended 11:13:35, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft/ot_n.log, cmd: --mem 30 --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/ft --hosts epyc7 --strict-host -- bash /srv/opentallas-scratch2/claude/RS-T6-ROWS/ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch disk /srv/opentallas-
- 2026-12-24 03:13 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4159916-1798109527 on renewed-glider: rc=1 after 1299 s, ended 11:13:40, log /srv/opentallas-scratch2/claude/QC-REBUILD/cnt/cl086d85ba/so_golden.log, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cnt/cl086d85ba --mem 60 --threads 8 -- env OT_LANE=QC-REBUILD  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_golden.log: - drc:
- 2026-12-24 03:15 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 11:15Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 03:15 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-LIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread/gen/dsdv_slice_c1x_C__t6 (epyc9 oth-ubuntu-1674988-1798034364 s2close.queue, job 21.3 h): no new non-iteration log line for 12.1 h; last meaningful line 12.1 h ago (11/11 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if
- 2026-12-24 03:16 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t2 3_5_place_dp [SILENT] epyc9: log silent 1.0 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t2_v6tap_ovl_t3/kit/gen/svc_lo_dsdv_svc_rs__t2/smell_review/3_5_place_dp-1224-0316PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cau
- 2026-12-24 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 03:17 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t4_att s2close.queue [SILENT] epyc7: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 44 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-24 03:17 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): iocorv1 drc_truth [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 03:18 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): kit 4_1_cts [CTS] intel3: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 87 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-24 03:18 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 03:19 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/b5stft_rst1_gen3/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp-1224-0315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-24 03:19 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_fe_v2 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/sle_fe_v2_1224065057/gen/sle_fe_v2/vis_review/place-gp-1224-0315PST (floorplan.png, density.png, SMELL.txt with the GRT 
- 2026-12-24 03:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 166 containers {'NO-PROGRESS': 2, 'YOUNG': 115, 'NO-DATA': 37, 'KEEP': 2, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 svc_hi_dsdv_svc_pvso_entry__t1_rs 3_3_place_gp [NO-PROGRESS: overflow best 0.3065 vs 0.2938 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (M; epyc9 1675373 s2close.queue [NO-PROGRESS
- 2026-12-24 03:15 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-LIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t6_spread/gen/dsdv_slice_c1x_C__t6 (epyc9 oth-ubuntu-1674988-1798034364 s2close.queue, job 21.3 h): no new non-iteration log line for 12.1 h; last meaningful line 12.1 h ago (11/11 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if
- 2026-12-24 03:21 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-3721706 on loved-redfish: rc=78 after 9 s, ended 11:21:49, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r5/run.out, cmd: --mem 40 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r5 -- python3 -I /srv/openta | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc7: scratch dis
- 2026-12-24 03:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 1e172938da62 != hub 5abe1e8ea838. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 03:23 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-937272-1798109758 on civil-redfish: rc=1 after 1640 s, ended 11:23:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/fw1g/so.log, cmd: --mem 80 --threads 8 --disk 10 --priority die --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/fw1g -- env OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NOT RUN | evidence=
- 2026-12-24 03:24 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-813007-1798106486 on tolerant-swine: rc=1 after 4975 s, ended 03:24:17, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/kvdt/iocorv1/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/kvdt/iocorv1 --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE TMPDIR=/srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_T
- 2026-12-24 03:24 PST FLEET-FIX [FLEET-FIX -> COORD] 11:24Z epyc9 scratch2 free 402.0 GB (+21.6 GB/h since watch start); epyc8 scratch2 free 258 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 03:24 PST DIED [private] ot-run oth-ubuntu-4050212-1798111449 on outgoing-giraffe: rc=1 after 37 s, ended 11:24:43, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl1b/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl1b --mem 40 --threads 4 -- bash -c docker run --rm -v /srv/ope | class=TOOL-TRACEBACK cause=Error: q.tcl, 14 invalid command name "ck/
- 2026-12-24 03:28 PST DIED [private] ot-run oth-ubuntu-4128082-1798111651 on outgoing-giraffe: rc=1 after 42 s, ended 11:28:09, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl1b/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl1b --mem 40 --threads 4 -- bash -c docker run --rm -v /srv/ope | class=TOOL-TRACEBACK cause=Error: q.tcl, 25 invalid command name "NUL
- 2026-12-24 03:28 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-1631918-1798111282 on civil-redfish: rc=2 after 426 s, ended 11:28:14, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/logs_fix13.log, cmd: --plan-job bind --mem 100 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentall
- 2026-12-24 03:29 PST DIED [private] ot-run oth-ubuntu-4150229-1798111708 on outgoing-giraffe: rc=1 after 40 s, ended 11:29:02, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl1b/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl1b --mem 40 --threads 4 -- bash -c docker run --rm -v /srv/ope | class=TOOL-TRACEBACK cause=Error: q.tcl, 25 Invalid method. Must be o
- 2026-12-24 03:29 PST ALERT [FLEET-OPS-R -> COORD] lane quota: M11-SVC-HI on epyc7 wrote 168 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 03:30 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_trial_t5Y sdc_lint [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 03:31 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_hgi_v7 run [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 03:32 PST DIED [private] ot-run oth-ubuntu-49101-1798111914 on outgoing-giraffe: rc=1 after 20 s, ended 11:32:08, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_char/absl/run3.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_char --mem 30 --threads 4 -- bash -c docker run --rm -v /srv/ | class=TOOL-TRACEBACK cause=Error: shapes.tcl, 21 invalid comma
- 2026-12-24 03:32 PST RENDER [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 checkpoint render(s) started: so_2373568_ff_30889 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/QC-REBUILD/rbc/cl5ea_GOLDEN_TRIAL_archive-views-libs_not-regenerated_DO_NOT_COUNT/kit/vis_review/place-gp-1224-0330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Laun
- 2026-12-24 03:32 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2522572-1798111932 on renewed-glider: rc=3 after 43 s, ended 11:32:52, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t1rs1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=restack: ['restack inside the 2021.76 um outline needs 
- 2026-12-24 03:33 PST DIED [private] ot-run otrun-outgoing-giraffe-84919 on outgoing-giraffe: rc=78 after 6 s, ended 11:33:19, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/dchn_55118930/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP 
- 2026-12-24 03:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2535499-1798111986 on ubuntu: rc=2 after 61 s, ended 03:33:43, log none, cmd: --mem 32 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2_rs -- bash -c docker run | class=NO-LOG cause=rc 2 after 61 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 03:34 PST DIED [private] ot-run oth-ubuntu-1483043-1798109558 on mighty-parakeet: rc=1 after 2542 s, ended 11:34:49, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/otrunG2.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13 --mem 84 --threads 8 --priority die -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrunG2.log: - drc:
- 2026-12-24 03:35 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1073009-1798081752 on tolerant-swine: rc=1 after 30960 s, ended 03:35:05, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2h_eco/eco/chain.out, cmd: --hosts tolerant-swine --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sc2h_eco/eco --mem 64 --threads 8 --max-wait 21600 -- env OT_AUTO_E | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (defa
- 2026-12-24 03:35 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-754276-1798107350 on mighty-parakeet: rc=1 after 4799 s, ended 11:35:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank11_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank11_CANDIDATE_DO_NOT_COUNT/run --mem 50 --threads | class=NO-PATTERN cause=ot-run: io pr
- 2026-12-24 03:35 PST DIED [private] ot-run oth-ubuntu-31936-1798111866 on outgoing-giraffe: rc=1 after 283 s, ended 11:35:44, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/nl/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- hold_ff: NOT RUN | evidence=./.loc
- 2026-12-24 03:36 PST DIED [private] ot-run oth-ubuntu-2382817-1798112186 on mighty-parakeet: rc=3 after 11 s, ended 11:36:31, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/rbchk/rb.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/rbchk --mem 51 --threads 8 -- python3 -I /srv/opentalla | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 8a349096ef9d re-
- 2026-12-24 03:37 PST DIED [PIN-GAP] ot-run oth-ubuntu-1971980-1798112051 on civil-redfish: rc=1 after 222 s, ended 11:37:45, log /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst/job.log, cmd: --threads 1 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst --mem 24 -- docker run --rm --network no | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments fo
- 2026-12-24 03:37 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-3120984-1798110029 on loved-redfish: rc=1 after 2242 s, ended 11:37:44, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w/bindjob.out, cmd: --mem 64 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT -- bash /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kvt2w/bind/bind.log: LAN
- 2026-12-24 03:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3806733-1798107037 on civil-redfish: rc=1 after 5255 s, ended 11:38:00, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank25_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank25_CANDIDATE_DO_NOT_COUNT/run --mem 50 --threads | class=DESIGN-FAIL cause=ot-run: ADMIT
- 2026-12-24 03:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-743266-1798107321 on mighty-parakeet: rc=1 after 4988 s, ended 11:38:18, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank9_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank9_CANDIDATE_DO_NOT_COUNT/run --mem 50 --threads  | class=NO-PATTERN cause=ot-run: io pre
- 2026-12-24 03:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1023639-1798108130 on mighty-parakeet: rc=1 after 4199 s, ended 11:38:37, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank14_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank14_CANDIDATE_DO_NOT_COUNT/run --mem 50 --threads | class=NO-PATTERN cause=ot-run: io p
- 2026-12-24 03:40 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 10323 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-24 03:40 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-4090478-1798111541 on outgoing-giraffe: rc=2 after 873 s, ended 11:40:07, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8R2r/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8R2r -- sg ubuntu -c env PYTHO | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR
- 2026-12-24 03:40 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 11:40Z: MemAvailable 177 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 03:41 PST DIED [private] ot-run oth-ubuntu-2493228-1798112449 on mighty-parakeet: rc=127 after 23 s, ended 11:41:07, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/lefchk/ot.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/lefchk --mem 30 --threads 2 -- docker run --rm --user 1 | class=SETUP cause=OT-RUN-EVIDENCE ./ot.log: ot-run: PREFLIG
- 2026-12-24 03:41 PST DIED [private] ot-run oth-ubuntu-4056536-1798111460 on outgoing-giraffe: rc=1 after 1028 s, ended 11:41:24, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/l0/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./.loca
- 2026-12-24 03:42 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4011441-1798109075 on renewed-glider: rc=1 after 3462 s, ended 11:42:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank3_CAND7_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank3_CAND7_DO_NOT_COUNT/run --mem 50 --threads 8 --p | class=NO-PATTERN cause=ot-run: io pressur
- 2026-12-24 03:42 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-186264 on loved-redfish: rc=78 after 7 s, ended 11:42:23, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3/fs.out, cmd: --mem 48 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3 -- env OT_REPO_ROOT=/srv/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/o
- 2026-12-24 03:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1274): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-
- 2026-12-24 03:43 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-1195561-1798112587 on tolerant-swine: rc=137 after 46 s, ended 03:43:48, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/m8free/run5.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/m8free --hosts intel2 -- docker run --rm --name dhp_m8free5 -- | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./out/q
- 2026-12-24 03:43 PST DIED [PIN-GAP] ot-run oth-ubuntu-2200196-1798112601 on civil-redfish: rc=1 after 45 s, ended 11:43:55, log /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst/job.log, cmd: --threads 1 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst --mem 24 -- docker run --rm --network no | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job.log: AttributeError: 'str'

