# COORD snapshot 2026-12-24 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8aeea590dd2a

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- SPREAD-TOOL agent ? last post 2026-12-24 05:14 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 05:14 DIED
- private agent ? last post 2026-12-24 05:13 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 05:12 STATUS
- QC-IDLE-5 agent ? last post 2026-12-24 05:12 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 05:09 DIED
- FLEET-FIX agent ? last post 2026-12-24 05:08 FLEET-FIX
- MERGE-QUEUE-1 agent ? last post 2026-12-24 05:07 STATE
- DIE-QC2 agent ? last post 2026-12-24 05:04 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 05:03 DIED
- SMELL-WATCH agent ? last post 2026-12-24 05:02 RENDER
- CLOSURE-SVC-LO agent ? last post 2026-12-24 05:01 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 05:00 NEEDS-LANE
- COLUMNS-STAGE2 agent ? last post 2026-12-24 05:00 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 04:57 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 04:56 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:56 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 04:55 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 04:53 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 04:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 04:52 STATE
- KV-WIDE agent ? last post 2026-12-24 04:48 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 04:47 ALERT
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 05:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 68 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (319.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.4h) · owner QC-FW
- [ ] STALE.KV 64 (cores 3, types 61) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 16, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-IOPC-R4 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (319.4h) · owner KIT-WAVE-1
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (289.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (250.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (179.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3467 commits / missing none
- TOOLS-LAG qwen_kvsys 4011 commits / missing none
- TOOLS-LAG s81 4011 commits / missing none
- TOOLS-LAG s81_head 19 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 05:05 | tolera L150.53/112 units0 free350G | loved- L167.71/96 units32 free256G | outgoi L120.73/96 units39 free160G | renewe L68.65/96 units22 free204G | civil- L81.62/96 units19 free110G | mighty L123.11/96 units28 free212G | exact- L91.18/96 units30 free515G | helped L80.33/112 units18 free163G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  400G   45G  91% /
    05:15:31 up 61 days, 55 min, 258 users,  load average: 168.62, 159.28, 144.31

## ot-run status
    ot-run status: localhost admits 84 GB (avail 327, reserve 0, fresh 0, peak 221.3) load 169/112 waiters 4:254 GB oldest 0.1 h run 30 threads 901/112 root 91% scr
    epyc7 admits 0 GB (avail 110, reserve 46.7, fresh 0, peak 22.1) load 163/96 waiters 4:202 GB oldest 0.3 h run 30 threads 398/96 root 64% scratch 254 GB
    epyc8 admits 159 GB (avail 319, reserve 0, fresh 0, peak 359.7) load 98/96 run 35 threads 381/96 root 72% scratch 152 GB
    epyc9 admits 51 GB (avail 153, reserve 0, fresh 0, peak 416.5) load 81/96 waiters 9:346 GB oldest 0.2 h run 27 threads 507/96 root 66% scratch 189 GB
    epyc10 admits 407 GB (avail 488, reserve 0, fresh 0, peak 333.3) load 74/96 run 15 threads 303/96 root 68% scratch 159 GB
    epyc13 admits 108 GB (avail 348, reserve 107, fresh 0, peak 84.2) load 144/96 run 30 threads 337/96 root 60% scratch 201 GB
    epyc14 admits 201 GB (avail 384, reserve 0, fresh 0, peak 119.5) load 96/96 run 29 threads 573/96 root 63% scratch 503 GB
    intel3 admits 188 GB (avail 340, reserve 0, fresh 0, peak 50.7) load 81/112 run 20 threads 619/112 root 69% scratch 260 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 05:12:33 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 05:13:22 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 05:13:22 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 05:13:23 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:8af361208a56 -> tools:ea7b9e955d58 (rt 8aeea590dd2a): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B
    2026-12-24 05:13:58 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 
    2026-12-24 05:14:04 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-24 05:00 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-265377-1798116860 on outgoing-giraffe: rc=3 after 957 s, ended 13:00:01 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h10_r0_p4__t1__pvc9270d09/s2close_r2/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h10_r0_p4__t1__pvc9270d09/s2close_r2 -- en | class=DESIGN-FAI
- 2026-12-24 05:00 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-4152489-1798116732 on civil-redfish: rc=1 after 525 s, ended 13:00:53, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_head_eighth_e0-77bf22569002/run.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_head_eighth_e0-77bf22569002 -- env OT_DRC_TRUTH | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.
- 2026-12-24 05:00 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_t1r2 5_1_grt [GRT] epyc9: overflow 11776 at iteration 12 (> 1000 at iteration >= 10); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t1r2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancell
- 2026-12-24 05:01 PST DIED [CLOSURE-SVC-LO] ot-run otrun-tolerant-swine-561802 on tolerant-swine: rc=78 after 5 s, ended 05:01:43 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_wide_slr/place_moved_intel2.out, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_wide_slr/kit/gen/svc_lo_dsdv_svc_rs__t5 --stage /s | class=NOT-RUN cause=NOT-RUN S
- 2026-12-24 05:01 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_hgi_v7 lb_1995_1995 [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 05:01 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3740429-1798116869 on renewed-glider: rc=3 after 423 s, ended 13:01:26, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t5w2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause="max_disp_um": 1002.24
- 2026-12-24 05:02 PST RENDER [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 checkpoint render(s) started: glue GRT on epyc13: epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptA/glue/vis_review/grt-1224-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QU
- 2026-12-24 05:03 PST DIED [SVC-LO-RTL] ot-run oth-ubuntu-1782194-1798114589 on renewed-glider: rc=1 after 2841 s, ended 13:03:40, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/bind9_t3r3/bind.log, cmd: --mem 80 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/bind9_t3r3 -- sg ubuntu -c env PYTHONDONTWRITEBYTECOD | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT svc_lo_dsdv_sv
- 2026-12-24 05:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 183 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 127, 'NO-DATA': 43, 'KEEP': 2, 'PROGRESS': 6}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 svc_hi_dsdv_svc_pvso_entry__t1_rs 3_3_place_gp [NO-PROGRESS: overflow best 0.3006 vs 0.2938 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (M; epyc8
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

