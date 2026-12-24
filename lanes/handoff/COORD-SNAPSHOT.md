# COORD snapshot 2026-12-24 05:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 40c196d7a1e1

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- QC-IDLE-5 agent ? last post 2026-12-24 04:59 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 04:57 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 04:56 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:56 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 04:56 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 04:55 DIED
- FLEET-FIX agent ? last post 2026-12-24 04:53 KILL-RULE-1224
- HEAD-DRC-FIX agent ? last post 2026-12-24 04:53 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 04:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 04:52 STATE
- SPREAD-TOOL agent ? last post 2026-12-24 04:51 DIED
- SMELL-WATCH agent ? last post 2026-12-24 04:48 RENDER
- KV-WIDE agent ? last post 2026-12-24 04:48 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 04:47 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-24 04:45 NOTICE
- DRC-TRUTH-POOL agent ? last post 2026-12-24 04:45 DIED
- private agent ? last post 2026-12-24 04:39 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 04:38 DIED
- SIGN-HEAD agent ? last post 2026-12-24 04:38 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 04:38 DIED
- QC-REBUILD agent ? last post 2026-12-24 04:38 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 04:38 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 04:38 DIED
- SIGN-KV2 agent ? last post 2026-12-24 04:34 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 04:31 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 04:24 DIED
- M11-SVC-HI agent ? last post 2026-12-24 04:22 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 04:18 PLATEAU-ACT
- CBC-RULES-1119 agent ? last post 2026-12-24 04:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-24 04:15 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 04:10 STATUS
- MERGE-QUEUE-1 agent ? last post 2026-12-24 04:07 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 04:05 DIED
- QC-REBUILD-2 agent ? last post 2026-12-24 03:59 DIED
- PIN-GAP agent ? last post 2026-12-24 03:55 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 03:52 STATE
- KV-PV-REBUILD agent ? last post 2026-12-24 03:49 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 03:43 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 03:01 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 02:41 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 02:26 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 02:26 ALERT
- SVC-LO-RTL-QC agent ? last post 2026-12-24 02:21 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 02:15 DIED
- WS-DISK agent ? last post 2026-12-24 02:12 FLEET-FIX

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 05:00 PST)
count_hourly (row 2026-12-24 04:05): signed any plan 648 | current plan 496 | deferred re-sign 27 (head 2, kv 3, qc 16, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (319.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.1h) · owner QC-FW
- [ ] STALE.KV 63 (cores 3, types 60) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-IOPC-R4 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.1h) · owner KIT-WAVE-1
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (289.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (249.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3455 commits / missing none
- TOOLS-LAG qwen_kvsys 3999 commits / missing none
- TOOLS-LAG s81 3999 commits / missing none
- TOOLS-LAG s81_head 24 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 04:05 | tolera L104.64/112 units0 free189G | loved- L122.79/96 units29 free250G | outgoi L101.32/96 units38 free194G | renewe L62.73/96 units37 free359G | civil- L114.05/96 units28 free143G | mighty L98.96/96 units23 free245G | exact- L121.80/96 units42 free558G | helped L76.25/112 units15 free83G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  90% /
    05:00:28 up 61 days, 40 min, 245 users,  load average: 136.92, 136.32, 125.82

## ot-run status
    ot-run status: localhost admits 178 GB (avail 354, reserve 0, fresh 0, peak 81.6) load 137/112 run 24 threads 847/112 root 90% scratch 331 GB
    epyc7 admits 9 GB (avail 124, reserve 34.7, fresh 0, peak 31.2) load 177/96 waiters 1:64 GB oldest 0.0 h run 32 threads 400/96 root 64% scratch 249 GB
    epyc8 admits 118 GB (avail 256, reserve 0, fresh 0, peak 357.3) load 114/96 run 39 threads 408/96 root 72% scratch 160 GB
    epyc9 admits 88 GB (avail 210, reserve 0, fresh 0, peak 600.7) load 76/96 waiters 3:154 GB oldest 0.1 h run 25 threads 466/96 root 66% scratch 233 GB
    epyc10 admits 260 GB (avail 401, reserve 0, fresh 0, peak 347.9) load 84/96 run 18 threads 328/96 root 68% scratch 89 GB DRAINING (89 of 90 GB, new job dirs ref
    epyc13 admits 173 GB (avail 389, reserve 89.4, fresh 0, peak 78) load 108/96 run 26 threads 313/96 root 60% scratch 218 GB
    epyc14 admits 184 GB (avail 357, reserve 0, fresh 0, peak 161.5) load 94/96 run 32 threads 564/96 root 61% scratch 515 GB
    intel3 admits 172 GB (avail 340, reserve 0, fresh 0, peak 67) load 86/112 run 18 threads 607/112 root 69% scratch 123 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 04:57:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 24 commits / missing none
    2026-12-24 04:57:14 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3455 commits / missing none
    2026-12-24 04:58:59 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 04:58:59 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 102.9s (after 24 launch(es))
    2026-12-24 04:59:01 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 04:59:14 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 319.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 319.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 04:34 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1859239-1798114078 on tolerant-swine: rc=1 after 1572 s, ended 04:34:05, log /srv/opentallas-scratch2/claude/SIGN-KV2/signeddrc1224/w/qkd_hr_core_order/ot-run.log, cmd: --mem 47 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/signeddrc1224/w/qkd_hr_core_order --hosts epyc8 -- bash /srv/opentallas- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-24 04:36 PST DIED [private] ot-run oth-ubuntu-320051-1798080962 on tolerant-swine: rc=2 after 34821 s, ended 04:36:20, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_8a/out/run.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_8a/out --mem 48 --threads 8 -- env OT_AUT | class=TOOL-TRACEBACK cause=no cause line | ev
- 2026-12-24 04:38 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1575816-1798102859 on civil-redfish: rc=143 after 13048 s, ended 12:38:18 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_c3x_low2/route.launch.log, cmd: --mem 64 --threads 16 --hosts epyc10 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_tri | class=CANCEL cause=SIGTERM (rc 14
- 2026-12-24 04:38 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3726014-1798115846 on civil-redfish: rc=143 after 62 s, ended 12:38:18, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10sp4f/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10sp4f -- sg ubuntu -c env PY | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 04:38 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1366854-1798102496 on civil-redfish: rc=143 after 13408 s, ended 12:38:18 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t10G4s/route.launch.log, cmd: --mem 64 --threads 16 --hosts epyc10 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_tri | class=CANCEL cause=SIGTERM (rc 143)
- 2026-12-24 04:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3059414-1798114499 on civil-redfish: rc=137 after 1402 s, ended 12:38:17, log /srv/opentallas-scratch2/claude/SIGN-HEAD/gold/hd_ctl/rb.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/gold/hd_ctl/b0 --mem 48 --threads 4 -- python3 -I /srv/opentallas-scratch2/cl | class=OOM cause=OT-RUN-EVIDENCE ./route_binding.2504eecda99a5900.check/che
- 2026-12-24 04:38 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3674963-1798115764 on civil-redfish: rc=143 after 140 s, ended 12:38:18, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/native59_retime/otrun.out, cmd: --mem 80 --threads 4 --hosts epyc10 --max-wait 3000 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/native59_retime -- bash /srv/opentall | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 04:38 PST DIED [private] ot-run oth-ubuntu-3083284-1798114550 on civil-redfish: rc=143 after 1355 s, ended 12:38:18, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/otrun_gold8b.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2 --mem 70 --threads 8 -- python3 -I /srv/opentallas-scra | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit s
- 2026-12-24 04:38 PST DIED [private] ot-run oth-ubuntu-2486724-1798113323 on civil-redfish: rc=143 after 2581 s, ended 12:38:18, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/otrun_gold8.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2 --mem 97 --threads 8 -- python3 -I /srv/opentallas-scra | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit st
- 2026-12-24 04:38 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3560449-1798115480 on civil-redfish: rc=143 after 435 s, ended 12:38:25, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_kv512W5st/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_kv512W5st -- sg ubuntu -c env  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-24 04:38 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3651187-1798115714 on civil-redfish: rc=143 after 203 s, ended 12:38:22, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_iq3rl/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_iq3rl -- sg ubuntu -c  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-12-24 04:38 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3304682-1798114914 on civil-redfish: rc=143 after 1002 s, ended 12:38:24, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/bind3.out, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind -- sg ubuntu -c env PYTHOND | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 04:38 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2141663-1798112464 on civil-redfish: rc=143 after 3466 s, ended 12:38:30, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/trial10/arm_trial_t3_kt3s/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/trial10/arm_trial_t3_kt3s -- sg ubuntu -c  | class=BIND-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-24 04:38 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3752970-1798115889 on civil-redfish: rc=1 after 31 s, ended 12:38:32 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/place48_t3_wide_slr.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t3_wide_slr/kit/gen/svc_lo_dsdv_svc_rs__t3 --stage /s | class=DESIGN-FAIL cause=Failed to start tra
- 2026-12-24 04:38 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-3770301-1798115912 on civil-redfish: rc=1 after 5 s, ended 12:38:33, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=DESIGN-FAIL cause=Failed to start transient scope unit: Transaction f
- 2026-12-24 04:38 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3762856-1798115899 on civil-redfish: rc=1 after 32 s, ended 12:38:41 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/place48_t5_wide_slr.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_wide_slr/kit/gen/svc_lo_dsdv_svc_rs__t5 --stage /s | class=DESIGN-FAIL cause=Failed to start tra
- 2026-12-24 04:38 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3213506-1798114751 on civil-redfish: rc=143 after 1176 s, ended 12:38:43, log /srv/opentallas-scratch2/claude/QC-REBUILD/rip/cl086d85ba/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/rip/cl086d85ba --mem 64 --threads 8 -- docker run --rm --network none --memo | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped 
- 2026-12-24 04:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3775433-1798115921 on civil-redfish: rc=1 after 5 s, ended 12:38:43, log /srv/opentallas-scratch2/claude/SIGN-HEAD/gold/hd_ctl/so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/gold/hd_ctl --mem 50 --threads 8 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: Failed to start transient sco
- 2026-12-24 04:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3455332-1798115254 on tolerant-swine: rc=143 after 675 s, ended 04:38:44, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/shortgeo_1224/kv3_hub_C/drv.log, cmd: --hosts epyc10 --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/shortgeo_1224/kv3_hub_C --max-wait 7200 -- docker run  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit st
- 2026-12-24 04:38 PST DIED [private] ot-run oth-ubuntu-3342322-1798114989 on civil-redfish: rc=143 after 940 s, ended 12:38:44, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/c/dt/dt.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/c/dt --mem 56 --threads 8 -- python3 -I /srv/opentallas-sc | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-24 04:39 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2186147-1798114695 on outgoing-giraffe: rc=1 after 1254 s, ended 12:38:59, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/hc2/bind.log, cmd: --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_hc2.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./hc2/bind.log: ValueError: nativ
- 2026-12-24 04:39 PST DIED [private] ot-run oth-ubuntu-3740611-1798115915 on tolerant-swine: rc=2 after 53 s, ended 04:39:24, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/c9/bind/bind.log, cmd: --plan-job bind --mem 150 --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/c9/tree -- env OT_PLAN_GATE_PRE_REUSE=0  | class=DESIGN-FAIL cause=bind: REFUSED before the elab: FAIL PRE-INPUT-
- 2026-12-24 04:39 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-3794199-1798115963 on civil-redfish: rc=1 after 5 s, ended 12:39:24, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=DESIGN-FAIL cause=Failed to start transient scope unit: Transaction f
- 2026-12-24 04:39 PST DIED [private] ot-run oth-ubuntu-401258-1798081049 on tolerant-swine: rc=2 after 34937 s, ended 04:39:43, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out2/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out2 --mem 48 --threads 8 -- env OT_ | class=TOOL-TRACEBACK cause=no cause line | ev
- 2026-12-24 04:39 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3425614-1798115194 on civil-redfish: rc=143 after 804 s, ended 12:39:50, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_t9w5l/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc10/bind_t9w5l -- sg ubuntu -c  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-12-24 04:40 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-3821960-1798116038 on civil-redfish: rc=2 after 19 s, ended 12:40:54, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold
- 2026-12-24 04:42 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1185043-1798112849 on renewed-glider: rc=1 after 3332 s, ended 12:42:53, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/bind_t7fixl/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/bind_t7fixl -- sg ubuntu -c env PY | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_
- 2026-12-24 04:45 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3929267-1798116327 on civil-redfish: rc=3 after 6 s, ended 12:45:30, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_st_a_v2__cl9f076a5c-895e932fdef8/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_st_a_v2__cl9f076a5c-895e932fdef8 -- env OT_DRC_ | class=SETUP cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-24 04:45 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-4042951-1798116327 on tolerant-swine: rc=3 after 12 s, ended 04:45:34, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_fe_v1__clfe325744__cldb4efe33-fc92725ab1f8/run.log, cmd: --mem 48 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_fe_v1__clfe325744__cldb4efe33-fc92725ab1f8 -- e | class=SETUP cause=OT-RUN-EVIDEN
- 2026-12-24 04:45 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-2913389-1798113325 on mighty-parakeet: rc=1 after 3009 s, ended 12:45:29, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43/out --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-PR | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -59.37 ps < 0 | evidence=./s
- 2026-12-24 04:45 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-DEAD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t5B/work/gen/dsdv_slice_c1x_C__t5 (epyc8 oth-ubuntu-3955015-1798049634 3_5_place_dp, job 18.5 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (59/59 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <un
- 2026-12-24 04:46 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1299): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1798080683 oth-ubuntu-1031672-
- 2026-12-24 04:46 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): tmpb70zyviz drc_truth [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:46 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2587230-1798112178 on renewed-glider: rc=3 after 4241 s, ended 12:46:56, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t1g2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t10rs.log: -- schema.validate;
- 2026-12-24 04:47 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc13: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:47 PST ALERT [FLEET-OPS-R -> COORD] lane quota: HEAD-DRC-FIX on epyc9 wrote 39 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 04:48 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 12:47Z: nobody waits more than 15 min.
- 2026-12-24 04:48 PST FLEET-FIX [FLEET-FIX -> COORD] 12:48Z epyc9 scratch2 free 311.5 GB (+15.0 GB/h since watch start); epyc8 scratch2 free 168 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 04:48 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2587190-1798112178 on renewed-glider: rc=3 after 4307 s, ended 12:48:02, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t1g1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t10sp6.log: -- growth_tap_chec
- 2026-12-24 04:48 PST DIED [KV-WIDE] ot-run oth-ubuntu-2207582-1798116195 on renewed-glider: rc=1 after 300 s, ended 12:48:09, log /srv/opentallas-scratch2/claude/KV-WIDE/q8_trial9v13.ot-run.log, cmd: --strict-host --no-spill --hosts epyc9 --mem 16 --threads 4 --disk 30 --max-wait 1800 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=DESIGN-FAIL cause=ot-run: WARN P-FALSE-GREEN: script /srv/opentallas-
- 2026-12-24 04:48 PST RENDER [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/launch_sc4/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1224-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-24 04:49 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 12:49Z: MemAvailable 620 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 04:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 169 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'YOUNG': 120, 'NO-DATA': 37, 'KEEP': 1, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 svc_hi_dsdv_svc_pvso_entry__t1_rs 3_3_place_gp [NO-PROGRESS: overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (M; epyc8 dsdv_slice_c1x_
- 2026-12-24 04:45 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-DEAD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/kitb_t5B/work/gen/dsdv_slice_c1x_C__t5 (epyc8 oth-ubuntu-3955015-1798049634 3_5_place_dp, job 18.5 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (59/59 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <un
- 2026-12-24 04:51 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3666308-1798116597 on renewed-glider: rc=1 after 83 s, ended 12:51:16, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t1g3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t10rs.log: DONE; job log tail: .
- 2026-12-24 04:52 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-4108649-1798116485 on mighty-parakeet: rc=1 after 261 s, ended 12:52:16, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/bind_iq3rl/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/bind_iq3rl -- sg ubuntu -c | class=SETUP cause=bind: TREE-PRECHECK WARN TREE-FRESH 
- 2026-12-24 04:52 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-4125293-1798116519 on mighty-parakeet: rc=1 after 243 s, ended 12:52:33, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/bind_t9w5l/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/bind_t9w5l -- sg ubuntu -c | class=SETUP cause=bind: TREE-PRECHECK WARN TREE-FRESH 
- 2026-12-24 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 04:52 PST: 178 running jobs, PROGRESSING 162, PLATEAU 0, SLOW 9, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 04:53 PST KILL-RULE-1224 [FLEET-FIX -> ALL LANES, COORD; cc COORD] Before ending any pid run: ps -o pid,ppid,comm,args -p PID. Never end a pid whose comm is systemd (that is the user manager: epyc10 lost about 30 jobs at 12:38Z 12-24, cause unknown). Never use a ppid taken from an orphan: on every host the orphans of lane scripts have ppid = the systemd --user manager (epyc7 39, epyc8 39, epyc9 39, epyc1
- 2026-12-24 04:53 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1949422-1798115186 on renewed-glider: rc=1 after 1635 s, ended 12:53:35, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pv38/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pv38 --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: DR
- 2026-12-24 04:54 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3030805-1798113608 on mighty-parakeet: rc=1 after 3262 s, ended 12:54:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2_trim_1224/B_drc/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2_trim_1224/B_drc --mem 64 --threads 8 --max-wait 21600 --  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: E
- 2026-12-24 04:55 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2418217-1798112292 on mighty-parakeet: rc=1 after 4617 s, ended 12:55:00, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank9_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank9_CANDIDATE_DO_NOT_COUNT/run --mem 50 --threads  | class=NO-PATTERN cause=ot-run: io pr
- 2026-12-24 04:55 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-4103604-1798116147 on outgoing-giraffe: rc=1 after 1078 s, ended 12:55:10, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/hc2t2/bind.log, cmd: --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8,epyc7 -- bash /tmp/qi5_bind_t2.sh | class=TOOL-TRACEBACK cause=ValueError: native stations sl_W5_hc2__x_h
- 2026-12-24 04:55 PST DIED [QC-FIXSOLVE] ot-run oth-ubuntu-3854989-1798116137 on civil-redfish: rc=1 after 812 s, ended 12:55:45, log /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bindR/log.txt, cmd: --plan-job bind --mem 64 --priority die --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/QC-FIXSOLVE/work/bind_ | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/opentalla
- 2026-12-24 04:56 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-621859-1798111850 on tolerant-swine: rc=1 after 5128 s, ended 04:56:13, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/kvdt/iocor/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/kvdt/iocor --mem 64 --threads 8 -- env OT_LANE=QC-MARKS-SLE TMPDIR=/srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_TRU
- 2026-12-24 04:56 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-4177215-1798116781 on ubuntu: rc=1 after 202 s, ended 04:56:17, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_io_cor.log, cmd: --mem 55 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./units/kv3_io_cor/kitless_125615.log:
- 2026-12-24 04:56 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2428989-1798112311 on mighty-parakeet: rc=1 after 4700 s, ended 12:56:45, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank11_CANDIDATE_DO_NOT_COUNT/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cand_run_rank11_CANDIDATE_DO_NOT_COUNT/run --mem 50 --threads | class=NO-PATTERN cause=ot-run: io p
- 2026-12-24 04:56 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-81103-1798116518 on outgoing-giraffe: rc=2 after 514 s, ended 12:56:53, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb2/kit12/bind.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb2 --hosts epyc8 -- bash /srv/opentallas-scratch2/claude/QC-SLW- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit12/bind.log: bind: plan
- 2026-12-24 04:57 PST DIED [KV-TIME-SIGN] ot-run otrun-ubuntu-942959 on ubuntu: rc=78 after 119 s, ended 04:57:38, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_hgi.run2.log, cmd: --mem 55 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN/ | class=NOT-RUN cause=NOT-RUN on epyc9: ot-heavy exit 143 (ot-run status 143)
- 2026-12-24 04:59 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-64766-1798116482 on outgoing-giraffe: rc=1 after 667 s, ended 12:59:00, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/hc2t3/bind.log, cmd: --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_t3.sh | class=TOOL-TRACEBACK cause=ValueError: native stations sl_W4_hc2__x_hc2_ctl: f

