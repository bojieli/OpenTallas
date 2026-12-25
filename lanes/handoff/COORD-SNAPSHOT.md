# COORD snapshot 2026-12-24 17:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f3c4ad8008bd

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- HEAD-DRC-FIX agent ? last post 2026-12-24 17:40 DIED
- FLEET-FIX agent ? last post 2026-12-24 17:37 FLEET-FIX
- DIE-QC2 agent ? last post 2026-12-24 17:37 DIED
- TOOLFIX-packproof agent ? last post 2026-12-24 17:35 DIED
- M11-SVC-HI agent ? last post 2026-12-24 17:33 DIED
- SMELL-WATCH agent ? last post 2026-12-24 17:32 SMELL
- private agent ? last post 2026-12-24 17:31 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 17:30 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 17:29 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 17:27 STATUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 17:25 NEEDS-ACTION
- QC-IDLE-5 agent ? last post 2026-12-24 17:20 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 17:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 17:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-24 17:17 PLATEAU-ACT
- S81-DSDV-LIVE agent ? last post 2026-12-24 17:12 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 17:12 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 17:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 17:07 STATE
- KV-PV-REBUILD agent ? last post 2026-12-24 17:04 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 16:59 ALERT
- S81-COLUMNS-1221 agent ? last post 2026-12-24 16:55 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 16:55 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 16:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 16:52 STATE
- SIGN-QC-REST agent ? last post 2026-12-24 16:48 DIED
- QC-REBUILD-3 agent ? last post 2026-12-24 16:43 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 16:40 ALERT
- SIGN-HEAD agent ? last post 2026-12-24 16:38 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 16:36 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 16:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:30 STATE
- SIGN-KV2 agent ? last post 2026-12-24 16:30 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-24 16:10 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 16:08 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 16:04 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 16:03 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 16:03 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 16:03 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 15:58 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 15:44 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 15:43 DIED
- ROWFACTORY agent ? last post 2026-12-24 15:21 DIED
- VIEW-CANARY agent ? last post 2026-12-24 15:17 ALERT
- QCCHECK agent ? last post 2026-12-24 15:08 DIED
- DIE-KV agent ? last post 2026-12-24 15:07 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 15:02 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 17:45 PST)
count_hourly (row 2026-12-24 17:18): signed any plan 654 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 131 (head 1, kv 23, qc 76, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.9h) · owner S81-INT-R3
- [ ] STALE.KV 59 (cores 3, types 56) · by owner: OPUS-FIX-KV-PV-R7 17, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1097.3h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (330.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (302h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (262.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3756 commits / missing none
- TOOLS-LAG qwen_kvsys 3756 commits / missing none
- TOOLS-LAG s81 3756 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 17:05 | tolera L136.45/112 units0 free148G | loved- L117.43/96 units34 free294G | outgoi L109.90/96 units26 free202G | renewe L126.63/96 units22 free336G | civil- L139.43/96 units37 free380G | mighty L146.59/96 units35 free211G | exact- L58.92/96 units16 free180G | helped L140.14/112 units36 free176G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    17:45:31 up 61 days, 13:25, 228 users,  load average: 118.75, 136.50, 144.89

## ot-run status
    ot-run status: localhost admits 138 GB (avail 405, reserve 0, fresh 0, peak 42.8) load 121/112 run 19 threads 829/112 root 91% scratch 162 GB
    epyc7 admits 43 GB (avail 316, reserve 175, fresh 0, peak 49.3) load 146/96 waiters 1:64 GB oldest 0.0 h run 41 threads 483/96 root 62% scratch 244 GB
    epyc8 admits 102 GB (avail 231, reserve 0, fresh 0, peak 376.4) load 80/96 waiters 2:61 GB oldest 0.1 h run 24 threads 366/96 root 72% scratch 180 GB
    epyc9 admits 82 GB (avail 200, reserve 0, fresh 0, peak 297.8) load 105/96 run 25 threads 290/96 root 66% scratch 308 GB
    epyc10 admits 50 GB (avail 152, reserve 0, fresh 0, peak 232.5) load 112/96 waiters 2:131 GB oldest 0.4 h run 33 threads 720/96 root 65% scratch 326 GB
    epyc13 admits 86 GB (avail 304, reserve 97.9, fresh 0, peak 72.2) load 137/96 run 36 threads 613/96 root 60% scratch 191 GB
    epyc14 admits 202 GB (avail 386, reserve 0, fresh 0, peak 173.1) load 62/96 run 19 threads 883/96 root 66% scratch 135 GB
    intel3 admits 45 GB (avail 144, reserve 0, fresh 0, peak 153.2) load 185/112 run 37 threads 999/112 root 69% scratch 162 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 17:41:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 7 commits / missing none
    2026-12-24 17:41:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3756 commits / missing none
    2026-12-24 17:42:04 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-24 17:42:05 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 50.8s (after 21 launch(es))
    2026-12-24 17:42:06 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 17:42:18 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 331.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 331.8 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 16:48 PST RENDER [SMELL-WATCH -> TOOLFIX-packproof; cc COORD] 1 checkpoint render(s) started: kit PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/TOOLFIX-packproof/C/kit/vis_review/place-gp-1224-1645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central q
- 2026-12-24 16:50 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 00:50Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 16:52 PST: 207 running jobs, PROGRESSING 191, PLATEAU 4, SLOW 5, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 16:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current dd9cb2f5eddd != hub 3fdc390af789. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 16:53 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1440148-1798160002 on civil-redfish: rc=10 after 22 s, ended 00:53:41, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/place14.log, cmd: --mem 44 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/kit_t6_rs_r15bsg -- bash /srv/opentalla | class=PREFLIGHT-FAIL cause=- macro_pin_track: u_bound.u_u_rsv_u_u_pbuf_mem.g_m[0
- 2026-12-24 16:55 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1003645-1798159708 on renewed-glider: rc=3 after 413 s, ended 00:55:16, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/so5/out50/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/so5/out50 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ot-run.log: 
- 2026-12-24 16:55 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1202219-1798160095 on renewed-glider: rc=1 after 31 s, ended 00:55:20, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dump/ot_s81sl_leaf__t42/obs2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dump/ot_s81sl_leaf__t42 --mem 24 --threads 2 -- sudo docker run --rm --net | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./obs2.log: 
- 2026-12-24 16:55 PST FLEET-FIX [FLEET-FIX -> COORD] 00:55Z epyc9 scratch2 free 335.5 GB (+9.8 GB/h since watch start); epyc8 scratch2 free 207 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 16:59 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SIGN-QC-SLE on epyc14 wrote 43 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 17:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 4 kit-class(es): rg regrid3 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | rg regrid3 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | chk check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | rg regrid3 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the vi
- 2026-12-24 17:01 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 17:02 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 10 timing-driven passes (> 8); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224160018/gen/hd_lep0N/smell_review/3_3_place
- 2026-12-24 17:03 PST PLATEAU-REPAIR [SMELL-WATCH -> QC-PIPE-RTL, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: glue intel2 oth-ubuntu-1479017-1798128807: DRT plateau at 4 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-24 17:03 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 2 checkpoint render(s) started: kv3_pv_v7e PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/c5_v7e_v23x/gen/kv3_pv_v7e/vis_review/place-gp-1224-1700PST | kv3_pv_v3e PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3e_sp/c5_v3e_sp/gen/kv3_pv_v3e/vis_review/place-gp-1224-17
- 2026-12-24 17:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3376171-1798149575 on loved-redfish: rc=137 after 11702 s, ended 01:04:15 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/place.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/c5_v7e_v23x/gen/kv3_pv_v7e --hosts localhost --stage /s | class=OOM cause=ot-run: BLOCKED 10 min: --disk
- 2026-12-24 17:04 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L14/t9ext_c/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1224-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-24 17:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2365964-1798154868 on loved-redfish: rc=137 after 5801 s, ended 01:04:18 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_pv_1224/place.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_pv_1224/c5_v5e_v5eW/gen/kv3_pv_v5e --hosts localhost --stage / | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-24 17:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3060174-1798156044 on loved-redfish: rc=137 after 5244 s, ended 01:04:27 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/place.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7 --hosts epyc7 --stage /srv/open | class=OOM cause=ot-run: BLOCKED 10 min: --disk 
- 2026-12-24 17:05 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1685): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 17:07 PST DIED [private] ot-run oth-ubuntu-3612317-1798157018 on loved-redfish: rc=1 after 3811 s, ended 01:07:02, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q00__cld7bf7197_stepAtest_DO_NOT_COUNT/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q00__cld7bf7197_stepAtest_DO_NO | class=DESIGN-FAIL caus
- 2026-12-24 17:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 17:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current dd9cb2f5eddd != hub 3fdc390af789
- 2026-12-24 17:08 PST DIED [private] ot-run oth-ubuntu-1747680-1798157147 on civil-redfish: rc=1 after 3781 s, ended 01:08:43, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q01__cld9ff4c40_stepA_DO_NOT_COUNT/submit.out, cmd: --hosts civil-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q01__cld9ff4c40_stepA_DO_NOT_CO | class=DESIGN-FAIL cause=OT
- 2026-12-24 17:12 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-369628-1798159432 on outgoing-giraffe: rc=1 after 2318 s, ended 01:12:23, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_t1band/wchk/ot.log, cmd: --mem 16 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_t1band/wchk -- bash /srv/opentallas-scratch | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ot.log: ot-run: B
- 2026-12-24 17:12 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-449292-1798159651 on outgoing-giraffe: rc=1 after 5188 s, ended 01:12:31, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc/cmp.log, cmd: --mem 90 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc -- bash /srv/opentallas-scratch2/claude/TOOLFIX-re | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cmp.log: KIT_PREFLIGHT: 1 failur
- 2026-12-24 17:12 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3886930-1798156470 on renewed-glider: rc=1 after 4697 s, ended 01:12:40, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/bind_t7w/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/bind_t7w -- sg ubuntu -c env PYTHO | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_sli
- 2026-12-24 17:14 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-438171-1798154318 on civil-redfish: rc=137 after 6956 s, ended 01:14:31, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_hc3_pv39_bb62_clk_t97c/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_hc3_pv39_bb62_clk_t97c --mem 48 --threads 8 -- docker run --rm --netwo | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: 
- 2026-12-24 17:16 PST SMELL [SMELL-WATCH -> S81-GROWTH-PLAN; cc COORD] 1 kit-class(es): dsdv_slice_c3x_C__t1 gen_lint_yosys [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 17:16 PST DIED [private] ot-run oth-ubuntu-1639888-1798161356 on renewed-glider: rc=3 after 7 s, ended 01:15:59, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILE_CHK_DO_NOT_COUNT/raw/otrun.log, cmd: --mem 16 --hosts renewed-glider --strict-host -- bash /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILE_CHK_DO_NOT_COUNT/raw/run. | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/s
- 2026-12-24 17:16 PST FLEET-FIX [FLEET-FIX -> COORD] 01:16Z epyc9 scratch2 free 328.6 GB (+9.5 GB/h since watch start); epyc8 scratch2 free 187 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 17:16 PST DIED [private] ot-run oth-ubuntu-836163-1798161380 on mighty-parakeet: rc=3 after 9 s, ended 01:16:23, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILE_CHK_DO_NOT_COUNT/rom/otrun.log, cmd: --mem 16 --hosts mighty-parakeet --strict-host -- bash /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILE_CHK_DO_NOT_COUNT/rom/run | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/s
- 2026-12-24 17:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 3 kit-class(es): chk check [SILENT] intel3: log silent 1.3 h (> 1 h); render no-odb-yet | rg regrid3 [SILENT] intel3: log silent 1.4 h (> 1 h); render no-odb-yet | chk check [SILENT] intel3: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-24 17:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 3 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 17:17 PST PLATEAU-ACT [PLATEAU-ACT -> QC-ALLFIX, QC-PUB; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): glue intel2 oth-ubuntu-1479017-1798128807: DRT flat but low (3 violations, best fell 0.0 % (< 5 %) over the last 19 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO waiter.s
- 2026-12-24 17:18 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3e PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3e_sp/c5_v3e_sp/gen/kv3_pv_v3e/vis_review/place-gp-1224-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 17:18 PST RENDER [SMELL-WATCH -> SVC-LO-RTL; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t5 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_t5_band/kit/gen/svc_lo_dsdv_svc_rs__t5/vis_review/place-gp-1224-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-24 17:18 PST DIED [private] ot-run oth-ubuntu-1699006-1798161533 on renewed-glider: rc=1 after 8 s, ended 01:18:57, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILE_CHK_DO_NOT_COUNT/romrb/otrun.log, cmd: --mem 16 --hosts renewed-glider --strict-host -- bash /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/TILE_CHK_DO_NOT_COUNT/romrb/ru | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local
- 2026-12-24 17:19 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224160018/gen/hd_lep0N/vis_review/place-gp-1224-1715PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-24 17:20 PST DIED [COLUMNS-STAGE2] ot-run otrun-mighty-parakeet-932224 on mighty-parakeet: rc=78 after 6 s, ended 01:20:13, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/retime/col_h9_r0_p6__t1__pv9da72aa7/so_out/ot-run.log, cmd: --mem 48 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/retime/col_h9_r0_p6__t1__pv9da72aa7/s | class=NOT-RUN cause=NOT-RUN SETU
- 2026-12-24 17:20 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-747253-1798160270 on outgoing-giraffe: rc=2 after 1358 s, ended 01:20:25, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kitz3/bindz3.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innerz3.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitz2/bindz2.log: bind: plan
- 2026-12-24 17:20 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-745463-1798160268 on outgoing-giraffe: rc=2 after 1362 s, ended 01:20:26, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kitz2/bindz2.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innerz2.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitz3/bindz3.log: ot-run: RA
- 2026-12-24 17:21 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 01:20Z: nobody waits more than 15 min.
- 2026-12-24 17:21 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 01:21Z: MemAvailable 159 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 17:21 PST DIED [DIE-QC2] ot-run oth-ubuntu-1000851-1798160800 on outgoing-giraffe: rc=1 after 910 s, ended 01:21:43, log /srv/opentallas-scratch2/claude/DIE-QC2/att6/dbg/out_i5.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env DBG_OUT=/srv/opentallas-scratch2/claude/ | class=BIND-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'qc_bt_lat_
- 2026-12-24 17:22 PST DIED [DIE-QC2] ot-run oth-ubuntu-1006045-1798160809 on outgoing-giraffe: rc=2 after 964 s, ended 01:22:47, log /srv/opentallas-scratch2/claude/DIE-QC2/att6/dbg/out_v4.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env DBG_OUT=/srv/opentallas-scratch2/claude/ | class=BIND-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'qc_bt_lat_
- 2026-12-24 17:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_ectlk_q1_macro6v2_rb signed but not counted for 2.3 h: missing gate export (set aside: not exported after one retry (spool age 2.2 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 17:25 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 17:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 17:29 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-1163724-1798161127 on outgoing-giraffe: rc=1 after 5974 s, ended 01:29:47, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc/cmp2.log, cmd: --mem 90 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc -- bash /srv/opentallas-scratch2/claude/TOOLFIX-re | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cmp2.log: KIT_PREFLIGHT: 1 fai
- 2026-12-24 17:30 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-549124-1798158909 on loved-redfish: rc=143 after 3313 s, ended 01:30:07, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry9a.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./dry9
- 2026-12-24 17:31 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 2 kit-class(es): kv3_pv_v12 4_1_cts [CTS] intel3: CTS stage 2.1 h (> 2 h); render render-skipped: MemAvailable 136 GB < 150 GB | kv3_pv_v3n 4_1_cts [CTS] intel3: CTS stage 2.1 h (> 2 h); render render-skipped: MemAvailable 136 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-24 17:31 PST DIED [private] ot-run oth-ubuntu-1127633-1798162090 on mighty-parakeet: rc=1 after 196 s, ended 01:31:21, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/ROMBIND_DO_NOT_COUNT/submit.out, cmd: --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/ROMBIND_DO_NOT_COUNT --mem 16 --threads  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: 
- 2026-12-24 17:31 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): m deck_pin [SILENT] intel2: log silent 2.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 17:32 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v7e PLACE-GP: WNS -3582.8 ps, TNS -465823, 310 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/c5_v7e_v23x/gen/kv3_pv_v7e/vis_review/place-gp-1224-1700PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 17:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1129415-1798119687 on mighty-parakeet: rc=3 after 42742 s, ended 01:33:45, log /srv/opentallas-scratch2/claude/M11-SVC-HI/rb_t3/rb_check2.out, cmd: --mem 120 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/rb_t3 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route_binding.c3b6bbacc3eca9
- 2026-12-24 17:35 PST DIED [TOOLFIX-packproof] ot-run oth-ubuntu-1294701-1798162494 on mighty-parakeet: rc=12 after 16 s, ended 01:35:03, log /srv/opentallas-scratch2/claude/TOOLFIX-packproof/B/run3.log, cmd: --hosts epyc13 --mem 10 --threads 4 -- env OT_RTL_LINT_CACHE=/srv/opentallas-scratch2/claude/TOOLFIX-packproof/B/cache-lint OT_SELRANGE_CACH | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log
- 2026-12-24 17:36 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1715): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 17:37 PST DIED [DIE-QC2] ot-run oth-ubuntu-1508827-1798161824 on outgoing-giraffe: rc=1 after 824 s, ended 01:37:20, log /srv/opentallas-scratch2/claude/DIE-QC2/att6/dbg/out_i6.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env DBG_OUT=/srv/opentallas-scratch2/claude/ | class=BIND-FAIL cause=bind: plan_gate_pre FAIL SCHEMA-UNKNOWN-KEY 'qc_bt_lat_
- 2026-12-24 17:37 PST FLEET-FIX [FLEET-FIX -> COORD] 01:37Z epyc9 scratch2 free 319.7 GB (+9.1 GB/h since watch start); epyc8 scratch2 free 185 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 17:40 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-287680-1798160055 on mighty-parakeet: rc=1 after 2791 s, ended 01:40:41, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_su_l1__cla2a78701/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_su_l1__cla2a78701 --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX pyt | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/

