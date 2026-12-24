# COORD snapshot 2026-12-24 04:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 17ad284a251e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- QC-REBUILD-2 agent ? last post 2026-12-24 03:59 DIED
- private agent ? last post 2026-12-24 03:56 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 03:56 DIED
- PIN-GAP agent ? last post 2026-12-24 03:55 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 03:53 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 03:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 03:53 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 03:52 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-24 03:52 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 03:51 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 03:49 DIED
- SMELL-WATCH agent ? last post 2026-12-24 03:48 RENDER
- FLEET-FIX agent ? last post 2026-12-24 03:45 FLEET-FIX
- DIE-HEAD-PIPE agent ? last post 2026-12-24 03:43 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 03:42 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 03:40 ALERT
- S81-DSDV-DEAD agent ? last post 2026-12-24 03:40 DIED
- M11-SVC-HI agent ? last post 2026-12-24 03:33 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 03:28 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 03:24 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 03:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 03:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-24 03:15 NOTICE
- QC-REBUILD agent ? last post 2026-12-24 03:13 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 03:09 STATUS
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 03:07 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-24 03:03 ALERT
- S81-WIDE-A4 agent ? last post 2026-12-24 03:01 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 02:41 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 02:26 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 02:26 ALERT
- SIGN-HEAD agent ? last post 2026-12-24 02:22 DIED
- SVC-LO-RTL-QC agent ? last post 2026-12-24 02:21 DIED
- KV-WIDE agent ? last post 2026-12-24 02:19 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 02:15 DIED
- WS-DISK agent ? last post 2026-12-24 02:12 FLEET-FIX
- hub-git-sync agent ? last post 2026-12-24 01:58 FLEET
- QC-IDLE-5 agent ? last post 2026-12-24 01:48 DIED
- SIGN-KV2 agent ? last post 2026-12-24 01:46 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 01:21 DIED
- KIT-WAVE agent ? last post 2026-12-24 01:18 WAIT-STATE
- VIEW-CANARY agent ? last post 2026-12-24 01:17 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 01:11 DIED
- DIE-QC2 agent ? last post 2026-12-24 01:06 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 04:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 70 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (318.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.1h) · owner QC-FW
- [ ] STALE.KV 67 (cores 2, types 65) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1083.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (316.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (248.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (177.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3397 commits / missing none
- TOOLS-LAG qwen_kvsys 3941 commits / missing none
- TOOLS-LAG s81 3941 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 03:05 | tolera L110.07/112 units0 free201G | loved- L94.08/96 units25 free56G | outgoi L68.39/96 units27 free283G | renewe L82.85/96 units39 free354G | civil- L110.42/96 units26 free163G | mighty L108.26/96 units24 free223G | exact- L94.92/96 units33 free629G | helped L108.87/112 units20 free50G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  435G  9.4G  98% /
    04:00:26 up 60 days, 23:40, 244 users,  load average: 111.61, 117.77, 119.53

## ot-run status
    ot-run status: localhost admits 186 GB (avail 404, reserve 0, fresh 0, peak 99.4) load 112/112 run 24 threads 859/112 root 98% scratch 188 GB ONLY --dir on scra
    epyc7 admits 181 GB (avail 455, reserve 101.7, fresh 0, peak 123.8) load 117/96 run 27 threads 333/96 root 64% scratch 235 GB
    epyc8 admits 191 GB (avail 369, reserve 0, fresh 0, peak 589.1) load 111/96 waiters 3:72 GB oldest 0.1 h run 42 threads 404/96 root 72% scratch 196 GB
    epyc9 admits 315 GB (avail 506, reserve 0, fresh 0, peak 197) load 45/96 run 38 threads 616/96 root 66% scratch 378 GB
    epyc10 admits 182 GB (avail 355, reserve 0, fresh 0, peak 54.8) load 112/96 run 24 threads 350/96 root 68% scratch 143 GB
    epyc13 admits 129 GB (avail 425, reserve 155, fresh 0, peak 92.2) load 94/96 run 22 threads 295/96 root 60% scratch 237 GB
    epyc14 admits 128 GB (avail 271, reserve 0, fresh 0, peak 142.3) load 121/96 waiters 16:665 GB oldest 0.2 h run 40 threads 563/96 root 60% scratch 554 GB
    intel3 admits 227 GB (avail 423, reserve 0, fresh 0, peak 3.2) load 78/112 run 15 threads 559/112 root 69% scratch 83 GB DRAINING (83 of 90 GB, new job dirs ref
    next 16-thread 32 GB job -> epyc9

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 03:59:58 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-24 03:59:59 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 03:59:59 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-24 03:59:59 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 03:59:59 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-24 04:00:00 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-24 03:45 PST FLEET-FIX [FLEET-FIX -> COORD] 11:45Z epyc9 scratch2 free 410.0 GB (+21.6 GB/h since watch start); epyc8 scratch2 free 219 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 03:45 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 11:45Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 03:45 PST DIED [private] ot-run oth-ubuntu-2456438-1798112371 on mighty-parakeet: rc=143 after 380 s, ended 11:45:45, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/otrunN0.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13 --mem 84 --threads 8 -- python3 -I /srv/opentallas-scra | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopp
- 2026-12-24 03:45 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 2 kit-class(es): core_nl shorts [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet | die_plan shorts [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-24 03:46 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t8g 5_2_route [DRT] epyc14: iteration-3 violations 7724 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8g/gen/dsdv_slice_c1x_C__t8/smell_review/5_2_route-1224-0345PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-24 03:46 PST DIED [private] ot-run oth-ubuntu-4118908-1798111624 on outgoing-giraffe: rc=1 after 1177 s, ended 11:46:36, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/l1/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./.loca
- 2026-12-24 03:47 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 03:47 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-734137-1798111623 on renewed-glider: rc=1 after 1226 s, ended 11:47:23, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7k_cbf_q11_CAND7_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7k_cbf_q11_CAND7_DO_NOT_COUNT/run --mem 93 --threads 8 --m | class=NO-PATTERN cause=ot-run: io pressure
- 2026-12-24 03:47 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t2_v6tap_ovl_t3/kit/gen/svc_lo_dsdv_svc_rs__t2/vis_review/place-gp-1224-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch y
- 2026-12-24 03:48 PST RENDER [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 checkpoint render(s) started: sle_st_b_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-REBUILD/kit11_pv38b/gen/sle_st_b_v1__pvc5a85fd4__pv38472fb8/vis_review/place-gp-1224-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-24 03:48 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl19bb38ef_1224094535/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1224-0345PST (floorplan.png, density.p
- 2026-12-24 03:49 PST DIED [private] ot-run oth-ubuntu-2720352-1798112927 on mighty-parakeet: rc=1 after 31 s, ended 11:49:14, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/nlcmp/ot_new.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/nlcmp --mem 30 --threads 2 -- docker run --rm --user 10 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_new.log: ot-he
- 2026-12-24 03:49 PST DIED [private] ot-run oth-ubuntu-4151367-1798111710 on outgoing-giraffe: rc=1 after 1262 s, ended 11:49:26, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/l2/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./.loca
- 2026-12-24 03:49 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-885913-1798112956 on loved-redfish: rc=97 after 34 s, ended 11:49:41 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/r2e_v8_kit_1224/place.live.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/r2e_v8_kit_1224/c5_v3_r2e_v8/gen/kv3_pv_v3 --hosts epyc14,epyc8 --s | class=DESIGN-FAIL cause=KW_RT_TOOLS FAIL: die t
- 2026-12-24 03:50 PST DIED [private] ot-run oth-ubuntu-4181200-1798111790 on outgoing-giraffe: rc=1 after 1214 s, ended 11:49:59, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/l3/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 03:50 PST DIED [private] ot-run oth-ubuntu-2747150-1798112990 on mighty-parakeet: rc=1 after 41 s, ended 11:50:26, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/nlcmp/ot_old.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89c13/nlcmp --mem 30 --threads 2 -- docker run --rm --user 10 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_old.log: ot-he
- 2026-12-24 03:51 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2728353-1798112761 on renewed-glider: rc=3 after 314 s, ended 11:51:11, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kvrs2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t3wr1.log: DONE; job log tail:
- 2026-12-24 03:51 PST DIED [PIN-GAP] ot-run oth-ubuntu-2395820-1798113073 on civil-redfish: rc=1 after 50 s, ended 11:51:55, log /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst/job.log, cmd: --threads 1 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst --mem 24 -- docker run --rm --network no | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job.log: AttributeError: 'list
- 2026-12-24 03:51 PST DIED [private] ot-run oth-ubuntu-957013-1798113083 on outgoing-giraffe: rc=1 after 39 s, ended 11:51:54, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/rawf_ce135345/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=TOOL-TRACEBACK cause=ValueError: signoff: c
- 2026-12-24 03:52 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-4133151-1798109458 on renewed-glider: rc=1 after 3674 s, ended 11:52:07, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/bind.out, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind -- sg ubuntu -c env PYTHONDO | class=BIND-FAIL cause=BIND_ALL_ERRORS 60 error(s) on 1 type(s); 
- 2026-12-24 03:52 PST DIED [private] ot-run oth-ubuntu-307266-1798112443 on outgoing-giraffe: rc=1 after 690 s, ended 11:52:06, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/nl/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./.local/
- 2026-12-24 03:52 PST DIED [private] ot-run oth-ubuntu-934608-1798113037 on outgoing-giraffe: rc=1 after 128 s, ended 11:52:40, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/romleaf_c4398ce6/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evid
- 2026-12-24 03:52 PST DIED [private] ot-run oth-ubuntu-940955-1798113046 on outgoing-giraffe: rc=1 after 129 s, ended 11:52:49, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/romleaf_1a624166/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evid
- 2026-12-24 03:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 1e172938da62 != hub 5abe1e8ea838
- 2026-12-24 03:53 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-6164-1798109641 on renewed-glider: rc=1 after 3566 s, ended 11:53:21, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7_sle_hc1__cl7d360508_CAND7_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand7_sle_hc1__cl7d360508_CAND7_DO_NOT_COUNT/run --mem 50 --th | class=NO-PATTERN cause=ot-run: io
- 2026-12-24 03:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 03:52 PST: 179 running jobs, PROGRESSING 163, PLATEAU 0, SLOW 10, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-24 03:53 PST DIED [private] ot-run oth-ubuntu-134680-1798112111 on outgoing-giraffe: rc=1 after 1109 s, ended 11:53:33, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/dchn_3afdd80f/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 03:53 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1871001-1798027316 on civil-redfish: rc=21 after 85901 s, ended 11:53:34 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T5p/handoff_grt.log, cmd: --mem 128 --threads 16 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T5p/kit/g | class=CANCEL cause=OT-RUN-EVIDENCE ./
- 2026-12-24 03:55 PST DIED [PIN-GAP] ot-run oth-ubuntu-2482111-1798113308 on civil-redfish: rc=1 after 35 s, ended 11:55:37, log /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst/job.log, cmd: --threads 1 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PIN-GAP/dumps2/cl89h_inst --mem 24 -- docker run --rm --network no | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job.log: AttributeError: 'list
- 2026-12-24 03:56 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-943300-1798105314 on loved-redfish: rc=1 after 8078 s, ended 11:56:25, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0/go_eco.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw0 --mem 84 --threads 16 -- env OT_LANE=QC-RESET-PINS OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./go_eco.log: RESULT 1 NOT SIGNE
- 2026-12-24 03:56 PST DIED [private] ot-run oth-ubuntu-292629-1798112424 on outgoing-giraffe: rc=1 after 964 s, ended 11:56:24, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/dchn_55118930/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | evidenc
- 2026-12-24 03:57 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2523989 on civil-redfish: rc=78 after 2 s, ended 11:56:50, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 03:58 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2542736 on civil-redfish: rc=78 after 3 s, ended 11:57:22, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 03:59 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2566518 on civil-redfish: rc=78 after 4 s, ended 11:58:14, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT
- 2026-12-24 03:59 PST DIED [QC-REBUILD-2] ot-run otrun-civil-redfish-2593888 on civil-redfish: rc=78 after 0 s, ended 11:59:19, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-2/qwen_compute_slw_su_c__cl19bb38ef_1224094648/geom.live.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cla | class=NOT-RUN cause=NOT

