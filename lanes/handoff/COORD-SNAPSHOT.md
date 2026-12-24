# COORD snapshot 2026-12-24 05:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3416006ee556

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- S81-DSDV-DEAD agent ? last post 2026-12-24 05:44 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 05:43 DIED
- M11-SVC-HI agent ? last post 2026-12-24 05:40 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 05:40 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 05:39 DIED
- SIGN-KV2 agent ? last post 2026-12-24 05:37 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 05:37 DIED
- SMELL-WATCH agent ? last post 2026-12-24 05:34 RENDER
- KV-TIME-SIGN agent ? last post 2026-12-24 05:33 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 05:31 DIED
- DIE-QC2 agent ? last post 2026-12-24 05:30 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 05:30 STATE
- FLEET-FIX agent ? last post 2026-12-24 05:29 FLEET-FIX
- QC-FIXSOLVE agent ? last post 2026-12-24 05:29 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 05:27 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 05:26 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 05:25 ALERT
- private agent ? last post 2026-12-24 05:22 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 05:19 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 05:18 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 05:17 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 05:17 HOURLY
- QC-SLW-PROOF agent ? last post 2026-12-24 05:16 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 05:12 STATUS
- MERGE-QUEUE-1 agent ? last post 2026-12-24 05:07 STATE
- SVC-LO-RTL agent ? last post 2026-12-24 05:03 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 05:00 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:56 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 04:53 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 04:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 04:52 STATE
- KV-WIDE agent ? last post 2026-12-24 04:48 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 04:47 ALERT
- SIGN-HEAD agent ? last post 2026-12-24 04:38 DIED
- QC-REBUILD agent ? last post 2026-12-24 04:38 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 04:31 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 04:24 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 04:18 PLATEAU-ACT
- QC-RESET-PINS agent ? last post 2026-12-24 04:05 DIED
- QC-REBUILD-2 agent ? last post 2026-12-24 03:59 DIED
- PIN-GAP agent ? last post 2026-12-24 03:55 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 03:52 STATE
- KV-PV-REBUILD agent ? last post 2026-12-24 03:49 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 03:43 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 05:45 PST)
count_hourly (row 2026-12-24 05:05): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 19 (cbn_q00__cldbcda913, +18) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 70 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (319.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.9h) · owner S81-INT-R3
- [ ] STALE.KV 66 (cores 3, types 63) · by owner: OPUS-FIX-KV-PV-R7 22, OPUS-FIX-KV-HGI-R6 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (318.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (290h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (250.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3481 commits / missing none
- TOOLS-LAG qwen_kvsys 4025 commits / missing none
- TOOLS-LAG s81 4025 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6177 taps in 71 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 05:05 | tolera L150.53/112 units0 free350G | loved- L167.71/96 units32 free256G | outgoi L120.73/96 units39 free160G | renewe L68.65/96 units22 free204G | civil- L81.62/96 units19 free110G | mighty L123.11/96 units28 free212G | exact- L91.18/96 units30 free515G | helped L80.33/112 units18 free163G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    05:45:27 up 61 days,  1:25, 263 users,  load average: 183.24, 182.66, 170.13

## ot-run status
    ot-run status: localhost admits 44 GB (avail 266, reserve 0, fresh 0, peak 122.6) load 183/112 run 30 threads 933/112 root 91% scratch 381 GB
    epyc7 admits 44 GB (avail 182, reserve 40.1, fresh 0, peak 49.6) load 139/96 run 29 threads 369/96 root 64% scratch 579 GB
    epyc8 admits 241 GB (avail 445, reserve 0, fresh 0, peak 278.3) load 68/96 run 31 threads 379/96 root 72% scratch 652 GB
    epyc9 admits 102 GB (avail 232, reserve 0, fresh 0, peak 248.4) load 99/96 waiters 1:48 GB oldest 0.0 h run 23 threads 486/96 root 66% scratch 477 GB
    epyc10 admits 126 GB (avail 268, reserve 0, fresh 0, peak 298.8) load 148/96 waiters 6:288 GB oldest 0.2 h run 31 threads 441/96 root 65% scratch 385 GB
    epyc13 admits 129 GB (avail 454, reserve 180.9, fresh 0, peak 95.7) load 107/96 run 31 threads 393/96 root 61% scratch 275 GB
    epyc14 admits 243 GB (avail 448, reserve 0, fresh 0, peak 122.5) load 105/96 run 34 threads 530/96 root 63% scratch 589 GB
    intel3 admits 176 GB (avail 345, reserve 0, fresh 0, peak 105.7) load 80/112 run 22 threads 642/112 root 69% scratch 240 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 05:44:38 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 05:44:38 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1e5219ea: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-24 05:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 4036 commits / missing none
    2026-12-24 05:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4036 commits / missing none
    2026-12-24 05:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 11 commits / missing none
    2026-12-24 05:45:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3492 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 05:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] m11hi-nr34-grtw2-t1r2: DESIGN-FAIL class GRT-CONGESTION on epyc9 at 5_1_grt (DESIGN-FAIL: overflow 15064 at round 10 > 1000; grt rounds 13 overflow 7:25893 -> 8:23359 -> 9:18693 -> 10:15064 -> 11:12992 -> 12:11776). Label only, the job keeps running; no unchanged retry.
- 2026-12-24 05:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 05:04 PST DIED [DIE-QC2] ot-run oth-ubuntu-2421242-1798117006 on renewed-glider: rc=2 after 487 s, ended 13:04:47, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/arm4/bind_slw_su_c__cl92142dac/bind.log, cmd: --plan-job bind --mem 100 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=DESIGN-FAIL cause=bind: plan_gate_pre WA
- 2026-12-24 05:04 PST DIED [DIE-QC2] ot-run oth-ubuntu-2421676-1798117007 on renewed-glider: rc=2 after 490 s, ended 13:04:50, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/arm4/bind_slw_su_c__cl19bb38ef/bind.log, cmd: --plan-job bind --mem 100 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=NO-PATTERN cause=bind: plan_gate_pre (be
- 2026-12-24 05:06 PST DIED [private] ot-run oth-ubuntu-813214-1798117596 on tolerant-swine: rc=3 after 20 s, ended 05:06:50, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/W69rb/rb.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/W69rb --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 O | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom f52
- 2026-12-24 05:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 05:08 PST FLEET-FIX [FLEET-FIX -> COORD] 13:08Z epyc9 scratch2 free 197.5 GB (+8.7 GB/h since watch start); epyc8 scratch2 free 156 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 05:08 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-328676-1798117663 on outgoing-giraffe: rc=3 after 21 s, ended 13:07:54 env=wave+7, log /home/ubuntu/coord/autopilot/private_specs/QC-IDLE-5/qwen_compute_slw_sc_v1__cl64543eaf__cl5e017c6f_1224103956/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc4/gen/slw_sc_v1__cl64543eaf__cl5e017c6f --sta
- 2026-12-24 05:09 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-713723-1798117352 on outgoing-giraffe: rc=2 after 460 s, ended 13:09:51, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb2/kit12/bind_g.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb2 --hosts epyc8 -- bash /srv/opentallas-scratch2/claude/QC-SLW- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit12/bind_g.log: bind:
- 2026-12-24 05:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 05:12 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-434524-1798117917 on outgoing-giraffe: rc=3 after 20 s, ended 13:12:07 env=wave+7, log /home/ubuntu/coord/autopilot/private_specs/QC-IDLE-5/qwen_compute_slw_sc_v1__cl64543eaf__cl5e017c6f_1224103956/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc4/gen/slw_sc_v1__cl64543eaf__cl5e017c6f --sta
- 2026-12-24 05:13 PST DIED [private] ot-run oth-ubuntu-3997552-1798116423 on civil-redfish: rc=1 after 1617 s, ended 13:13:56, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/c/dt/dt.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/c/dt --mem 56 --threads 8 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH marker
- 2026-12-24 05:14 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3877125-1798117535 on renewed-glider: rc=3 after 520 s, ended 13:14:12, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t5w3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_rst6rs_s.log: DONE; job log tai
- 2026-12-24 05:14 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-14885-1798116755 on mighty-parakeet: rc=1 after 1328 s, ended 13:14:36, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_ingest_eng-97898d9e017f/run.log, cmd: --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_ingest_eng-97898d9e017f -- env OT_DRC_TRUTH_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.
- 2026-12-24 05:15 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-116727-1798117125 on civil-redfish: rc=1 after 1029 s, ended 13:15:48, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentalla
- 2026-12-24 05:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 8bd2121bfdf6 check [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 05:16 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-469632-1798118050 on mighty-parakeet: rc=1 after 150 s, ended 13:16:32, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43hop/names.out, cmd: --mem 28 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43hop --hosts epyc13 -- docker run --rm -v /srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=Error: names.tcl, 10 wrong # args: should be 
- 2026-12-24 05:16 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_t1r2 otrun_grtw [SILENT] epyc8: log silent 1.0 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t1r2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the
- 2026-12-24 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 05:17 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224094531/gen/slw_su_c__cl92142dac/vis_review/place-gp-1224-0515PST (floorplan.png, density.png
- 2026-12-24 05:17 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1342784-1798113319 on renewed-glider: rc=1 after 4952 s, ended 13:17:46, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/gold_fe_cl1B_GOLDEN_TRIAL_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/gold_fe_cl1B_GOLDEN_TRIAL_DO_NOT_COUNT/run --mem 128 --threads | class=NO-PATTERN cause=ot-run: io pr
- 2026-12-24 05:17 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-563093-1798118225 on outgoing-giraffe: rc=3 after 12 s, ended 13:17:11 env=wave+7, log /home/ubuntu/coord/autopilot/private_specs/QC-IDLE-5/qwen_compute_slw_sc_v1__cl64543eaf__cl5e017c6f_1224103956/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc4/gen/slw_sc_v1__cl64543eaf__cl5e017c6f --sta
- 2026-12-24 05:18 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1318): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1798080683 oth-ubuntu-1031672-
- 2026-12-24 05:18 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1651305-1798114190 on renewed-glider: rc=1 after 4120 s, ended 13:18:21, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/bind2.out, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind -- sg ubuntu -c env PYTHONDO | class=BIND-FAIL cause=EMIT dsdv_slice_c3x_C__t1: dsdv_slice_c3x
- 2026-12-24 05:18 PST RENDER [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t2_v2_m11b_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1224-0515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; 
- 2026-12-24 05:19 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3513682-1798110322 on outgoing-giraffe: rc=2 after 8048 s, ended 13:19:25 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t7w1b/place_moved_epyc8.out, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t7w1b/kit/gen/svc_lo_dsdv_svc_rs__t7 --stage /srv/o | class=TOOL-TRACEBACK cause=E
- 2026-12-24 05:19 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 13:19Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 05:22 PST DIED [private] ot-run oth-ubuntu-4020328-1798116453 on civil-redfish: rc=1 after 2099 s, ended 13:22:29, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/otrun_gold8b2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2 --mem 70 --threads 8 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun_gold8b2.l
- 2026-12-24 05:23 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 13:23Z: MemAvailable 570 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 05:25 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-784195 on civil-redfish: rc=78 after 3 s, ended 13:25:07, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/op
- 2026-12-24 05:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5827 min, rt/current 14077555735b: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 05:25 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-793680 on civil-redfish: rc=78 after 2 s, ended 13:25:18, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/dsfd_su_t_rxsf/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/dsfd_su_t_rxsf --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SI | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-24 05:26 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-4042385-1798118285 on renewed-glider: rc=3 after 484 s, ended 13:26:06, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t5w4.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause="max_disp_um": 1002.24
- 2026-12-24 05:26 PST DIED [M11-SVC-HI] ot-run otrun-ubuntu-2230641 on ubuntu: rc=80 after 12 s, ended 05:26:40, log none, cmd: --mem 32 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch3/claude/M11-SVC-HI/m11arm/t5ak/gen/svc_hi_dsdv_svc_rs__t5_at | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3/claude/M11-SVC-HI/m11arm/t5ak/gen/svc_hi_dsdv_svc_rs__t
- 2026-12-24 05:26 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-827926 on civil-redfish: rc=78 after 3 s, ended 13:26:47, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/dsfd_su_t_rxsf/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/dsfd_su_t_rxsf --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SI | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-24 05:27 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-836321 on civil-redfish: rc=78 after 3 s, ended 13:27:11, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/op
- 2026-12-24 05:27 PST DIED [DIE-QC2] ot-run oth-ubuntu-2646633-1798117709 on renewed-glider: rc=1 after 1139 s, ended 13:27:23, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/arm4/bind_slw_su_c__cl19bb38ef/bind.log, cmd: --plan-job bind --mem 100 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=RUNTIME-INPUT-MISSING cause=ValueError:
- 2026-12-24 05:27 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1770774-1798115281 on loved-redfish: rc=1 after 3580 s, ended 13:27:34, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cl622_r6/e7/dt.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cl622_r6/e7 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH markers 93
- 2026-12-24 05:27 PST DIED [DIE-QC2] ot-run oth-ubuntu-2646640-1798117709 on renewed-glider: rc=1 after 1156 s, ended 13:27:40, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/arm4/bind_slw_su_c__cl92142dac/bind.log, cmd: --plan-job bind --mem 100 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=RUNTIME-INPUT-MISSING cause=ValueError:
- 2026-12-24 05:28 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3555066-1798118835 on loved-redfish: rc=3 after 1299 s, ended 13:28:11 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3o3/gen/svc_hi_dsdv_svc_rs__t3/route_bind_check.out, cmd: --mem 56 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t3o3/gen/svc_hi_dsdv_svc_rs__t3 --  | class=DESIGN-FAIL caus
- 2026-12-24 05:29 PST FLEET-FIX [FLEET-FIX -> COORD] 13:29Z epyc9 scratch2 free 425.0 GB (+20.4 GB/h since watch start); epyc8 scratch2 free 414 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 05:29 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-555907-1798118207 on civil-redfish: rc=1 after 780 s, ended 13:29:40, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentallas
- 2026-12-24 05:29 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-907270 on civil-redfish: rc=78 after 2 s, ended 13:29:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/op
- 2026-12-24 05:30 PST DIED [DIE-QC2] ot-run oth-ubuntu-2617909-1798117631 on renewed-glider: rc=2 after 1379 s, ended 13:30:05, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/c9cmp/bind_slw_su_c__cl92142dac/bind.log, cmd: --plan-job bind --mem 100 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_GATE_PRE_REUSE=0 OT_TOOLSTALE_R | class=NO-PATTERN cause=bind: plan_gate_pre (
- 2026-12-24 05:30 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t3 4_1_cts [CTS] epyc14: CTS stage 2.1 h (> 2 h); render epyc14:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_kt3_x6/kit/gen/svc_lo_dsdv_svc_rs__t3/smell_review/4_1_cts-1224-0530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-24 05:31 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-4098703-1798116460 on mighty-parakeet: rc=1 after 2652 s, ended 13:31:46, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_su_l1__clcc9d0155-9c531766129a/run.log, cmd: --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_su_l1__clcc9d0155-9c531766129a -- env OT_DRC_TR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-24 05:31 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t2 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/trial_pvt2rs_shift_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/smell_review/3_5_place_dp-1224-0530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural r
- 2026-12-24 05:32 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-914790-1798119003 on civil-redfish: rc=1 after 151 s, ended 13:32:32, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/dsfd_su_t_rxsf/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/dsfd_su_t_rxsf --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_sca
- 2026-12-24 05:32 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): parent def [SILENT] epyc13: log silent 2.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 05:33 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-100314-1798117092 on ubuntu: rc=1 after 2135 s, ended 05:33:40, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_io_cor.run2.log, cmd: --mem 55 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_io_cor/so_125816.log
- 2026-12-24 05:33 PST SMELL [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 kit-class(es): slw_fe_v1__cl95cd1d0c 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild3/gen/slw_fe_v1__cl95cd1d0c/smell_review/4_1_cts-1224-0530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-24 05:34 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: ppr-hrb_lep0N_3_place PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224021432/gen/hd_lep0N/vis_review/place-gp-1224-0530PST (floorplan.png, density.png, SME
- 2026-12-24 05:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 207 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 2, 'YOUNG': 143, 'NO-DATA': 43, 'KEEP': 11, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 svc_hi_dsdv_svc_pvso_entry__t1_rs 3_3_place_gp [NO-PROGRESS: overflow best 0.2973 vs 0.2938 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (M; epyc
- 2026-12-24 05:37 PST DIED [S81-WIDE-A4] ot-run oth-ubuntu-1995865-1798114341 on outgoing-giraffe: rc=1 after 5102 s, ended 13:37:10, log /srv/opentallas-scratch2/claude/S81-WIDE-A4/bind_leper2/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-WIDE-A4/bind_leper2 -- sg ubuntu -c env PYTHONDON | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_slice_l
- 2026-12-24 05:37 PST DIED [SIGN-KV2] ot-run oth-ubuntu-3794174-1798119322 on loved-redfish: rc=1 after 151 s, ended 13:37:41, log /srv/opentallas-scratch2/claude/SIGN-KV2/fresh1224/ectlk_q0/run.log, cmd: --mem 70 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/fresh1224/ectlk_q0 --hosts epyc7 -- python3 -I /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT RUN | evi
- 2026-12-24 05:39 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3166833-1798119524 on outgoing-giraffe: rc=3 after 24 s, ended 13:39:05 env=wave+7, log /home/ubuntu/coord/autopilot/private_specs/QC-IDLE-5/qwen_compute_slw_sc_v1__cl64543eaf__cl5e017c6f_1224103956/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc4/gen/slw_sc_v1__cl64543eaf__cl5e017c6f --st
- 2026-12-24 05:40 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-221072-1798119548 on tolerant-swine: rc=3 after 51 s, ended 05:39:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-REBUILD/s81_head_hd_lep0N_1224021438/chain_a1.live.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/p | class=RESU
- 2026-12-24 05:40 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1102997-1798119642 on mighty-parakeet: rc=3 after 15 s, ended 13:40:50, log /srv/opentallas-scratch2/claude/M11-SVC-HI/rb_t3/rb_check.out, cmd: --mem 56 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/rb_t3 -- python3 -I /srv/opentallas-scrat | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom c3b6bbacc3ec re-check needs 
- 2026-12-24 05:43 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1076321-1798119394 on civil-redfish: rc=1 after 394 s, ended 13:43:04, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq/so.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ks/ot_s81sl_vq --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=SIGN- | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_scan/
- 2026-12-24 05:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3349032-1798119883 on outgoing-giraffe: rc=127 after 8 s, ended 13:44:48, log none, cmd: --mem 16 --threads 2 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/t5B_region -- docker run  | class=SETUP cause=command could not start (rc 127)

