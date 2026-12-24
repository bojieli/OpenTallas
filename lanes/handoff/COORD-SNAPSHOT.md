# COORD snapshot 2026-12-24 04:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: efc9179ee288

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- S81-DSDV-LIVE agent ? last post 2026-12-24 04:42 DIED
- QC-FIXSOLVE agent ? last post 2026-12-24 04:40 DIED
- private agent ? last post 2026-12-24 04:39 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 04:39 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 04:38 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 04:38 DIED
- SIGN-HEAD agent ? last post 2026-12-24 04:38 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 04:38 DIED
- QC-REBUILD agent ? last post 2026-12-24 04:38 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 04:38 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 04:38 DIED
- SIGN-KV2 agent ? last post 2026-12-24 04:34 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 04:32 DIED
- SMELL-WATCH agent ? last post 2026-12-24 04:31 RENDER
- SIGN-QC-SLW agent ? last post 2026-12-24 04:31 DIED
- FLEET-FIX agent ? last post 2026-12-24 04:27 FLEET-FIX
- S81-OUTLINE-FIT agent ? last post 2026-12-24 04:24 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 04:22 DIED
- M11-SVC-HI agent ? last post 2026-12-24 04:22 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 04:18 PLATEAU-ACT
- CBC-RULES-1119 agent ? last post 2026-12-24 04:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-24 04:15 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 04:10 STATUS
- FLEET-OPS-R agent ? last post 2026-12-24 04:10 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-24 04:07 STATE
- QC-RESET-PINS agent ? last post 2026-12-24 04:05 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 04:00 DIED
- QC-REBUILD-2 agent ? last post 2026-12-24 03:59 DIED
- PIN-GAP agent ? last post 2026-12-24 03:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 03:53 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 03:52 STATE
- KV-PV-REBUILD agent ? last post 2026-12-24 03:49 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 03:43 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 03:15 NOTICE
- RS-T6-ROWS agent ? last post 2026-12-24 03:13 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 03:09 DIED
- S81-WIDE-A4 agent ? last post 2026-12-24 03:01 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 02:41 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 02:26 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 02:26 ALERT
- SVC-LO-RTL-QC agent ? last post 2026-12-24 02:21 DIED
- KV-WIDE agent ? last post 2026-12-24 02:19 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 02:15 DIED
- WS-DISK agent ? last post 2026-12-24 02:12 FLEET-FIX
- hub-git-sync agent ? last post 2026-12-24 01:58 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 04:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 70 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (318.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.9h) · owner QC-FW
- [ ] STALE.KV 68 (cores 3, types 65) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1084.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.9h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (318.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (317.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (289h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (249.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (178.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3427 commits / missing none
- TOOLS-LAG qwen_kvsys 3971 commits / missing none
- TOOLS-LAG s81 3971 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 04:05 | tolera L104.64/112 units0 free189G | loved- L122.79/96 units29 free250G | outgoi L101.32/96 units38 free194G | renewe L62.73/96 units37 free359G | civil- L114.05/96 units28 free143G | mighty L98.96/96 units23 free245G | exact- L121.80/96 units42 free558G | helped L76.25/112 units15 free83G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  399G   46G  90% /
    04:45:25 up 61 days, 25 min, 235 users,  load average: 111.70, 107.77, 110.60

## ot-run status
    ot-run status: localhost admits 274 GB (avail 447, reserve 0, fresh 0, peak 81.5) load 112/112 run 22 threads 821/112 root 90% scratch 291 GB
    epyc7 admits 0 GB (avail 213, reserve 148.6, fresh 0, peak 22.5) load 155/96 waiters 8:402 GB oldest 0.1 h run 33 threads 396/96 root 64% scratch 242 GB
    epyc8 admits 91 GB (avail 215, reserve 0, fresh 0, peak 407.2) load 109/96 waiters 1:64 GB oldest 0.0 h run 40 threads 424/96 root 72% scratch 166 GB
    epyc9 admits 194 GB (avail 372, reserve 0, fresh 0, peak 347.1) load 67/96 run 22 threads 450/96 root 66% scratch 316 GB
    epyc10 admits 596 GB (avail 694, reserve 0, fresh 0, peak 126.3) load 37/96 run 8 threads 232/96 root 68% scratch 70 GB DRAINING (70 of 90 GB, new job dirs refu
    epyc13 admits 221 GB (avail 352, reserve 0, fresh 0, peak 82) load 101/96 run 25 threads 309/96 root 60% scratch 233 GB
    epyc14 admits 119 GB (avail 258, reserve 0, fresh 0, peak 280.6) load 119/96 waiters 1:20 GB oldest 0.0 h run 39 threads 652/96 root 60% scratch 527 GB
    intel3 admits 269 GB (avail 392, reserve 0, fresh 0, peak 16.6) load 83/112 run 15 threads 567/112 root 69% scratch 93 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 04:41:40 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 04:41:53 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 318.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 318.8 h, FLAGGED
    2026-12-24 04:45:18 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-24 04:45:22 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 04:45:22 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 04:45:25 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 04:10 PST DIED [private] ot-run oth-ubuntu-1741193-1798113970 on outgoing-giraffe: rc=1 after 247 s, ended 12:10:11, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/CORE-LIB-REF/node_98d4d8d2/so.log, cmd: --mem 24 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt/1841a0b61abd/tools/die_plan/signoff.py run --base /srv/opentallas-sc | class=DESIGN-FAIL cause=- drc: NOT RUN | eviden
- 2026-12-24 04:10 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 04:11 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3099629-1798114255 on renewed-glider: rc=1 after 26 s, ended 12:11:18, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t5wide1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=TOOL-TRACEBACK cause=ValueError: svc_hi_dsdv_svc_rs__t5: added tap clk
- 2026-12-24 04:11 PST DIED [private] ot-run oth-ubuntu-3307967-1798114270 on mighty-parakeet: rc=1 after 34 s, ended 12:11:39, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3/geo --mem 16 --threads 2 -- bash /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 34 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 04:12 PST DIED [private] ot-run oth-ubuntu-3332321-1798114312 on mighty-parakeet: rc=1 after 24 s, ended 12:12:11, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3/geo --mem 16 --threads 2 -- bash /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 24 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 04:12 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-203432-1798112556 on loved-redfish: rc=1 after 1795 s, ended 12:12:25, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3/fs.out, cmd: --mem 48 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3 -- env OT_REPO_ROOT=/srv/ | class=NO-PATTERN cause=FSTART_DEPTH_FIX types_touched 1 depth_cha
- 2026-12-24 04:14 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1292): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1798044678 oth-ubuntu-1031064-1798080683 oth-ubuntu-1031672-
- 2026-12-24 04:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5756 min, rt/current ab004e1943ce: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 04:15 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2597171-1798114446 on tolerant-swine: rc=1 after 60 s, ended 04:15:02, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hc2lat/lat.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hc2lat --hosts intel2 -- bash /srv/opentallas-scratch2/claude/QC-IDLE-5 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./lat.log: ModuleNotFoundError: No mod
- 2026-12-24 04:15 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 12:15Z: MemAvailable 405 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 04:15 PST DIED [private] ot-run oth-ubuntu-1915117-1798111931 on civil-redfish: rc=1 after 2636 s, ended 12:15:51, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2/otrun_trial.log, cmd: --hosts epyc10 --priority die --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cbf_gk2 --mem 97 --threads 8 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun_trial.log: 
- 2026-12-24 04:16 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): ptB 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/smell_review/4_1_cts-1224-0415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-24 04:16 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:16 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 12:16Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 04:17 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): tmp_0hq3c7b lb_1995_1995 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 04:17 PST PLATEAU-REPAIR [SMELL-WATCH -> M11-SVC-HI, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: svc_hi_dsdv_svc_rs__t5_att epyc14 oth-ubuntu-4004270-1798012605: DRT plateau at 2 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-24 04:18 PST PLATEAU-ACT [PLATEAU-ACT -> M11-SVC-HI; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): svc_hi_dsdv_svc_rs__t5_att epyc14 oth-ubuntu-4004270-1798012605: DRT flat but low (2 violations, best fell 0.0 % (< 5 %) over the last 10 iterations (8.5 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-D
- 2026-12-24 04:18 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t6 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t6gap/kit/gen/svc_lo_dsdv_svc_rs__t6/vis_review/place-gp-1224-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-24 04:20 PST DIED [private] ot-run oth-ubuntu-1940245-1798111978 on civil-redfish: rc=1 after 2842 s, ended 12:20:13, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/h/dt/dt.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/h/dt --mem 48 --threads 8 -- python3 -I /srv/opentallas-sc | class=DESIGN-FAIL cause=DRC_TRUTH markers 463 class_a 379 class_b 
- 2026-12-24 04:22 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3251480-1798114897 on renewed-glider: rc=143 after 43 s, ended 12:22:15, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t10sp5.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-24 04:22 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-3201318-1798114701 on renewed-glider: rc=143 after 241 s, ended 12:22:16, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t10sp4.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=
- 2026-12-24 04:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-953241-1798113965 on loved-redfish: rc=2 after 1024 s, ended 12:22:51, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst6_q/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst6_q -- sg ubuntu | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind
- 2026-12-24 04:24 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1567023-1798114906 on loved-redfish: rc=1 after 154 s, ended 12:24:11, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3/stamp.out, cmd: --mem 48 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r3 -- env OT_REPO_ROOT=/srv/ | class=NO-PATTERN cause=exists: /srv/opentallas-scratch2/claude
- 2026-12-24 04:25 PST DIED [private] ot-run oth-ubuntu-3432998-1798114550 on mighty-parakeet: rc=1 after 558 s, ended 12:25:01, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3/dt2.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nl_ktim3 --mem 56 --threads 8 -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt2.log: DRC_TRUTH mark
- 2026-12-24 04:27 PST FLEET-FIX [FLEET-FIX -> COORD] 12:27Z epyc9 scratch2 free 330.7 GB (+16.4 GB/h since watch start); epyc8 scratch2 free 164 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 04:30 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-4120953-1798110950 on tolerant-swine: rc=1 after 4499 s, ended 04:30:42 env=wave+1, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cbn_x/soS.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cbn_x/runS --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -307.97 ps < 0
- 2026-12-24 04:31 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 04:31 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1396141-1798113464 on renewed-glider: rc=1 after 2023 s, ended 12:31:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/hc3t9/so.log, cmd: --mem 80 --threads 8 --disk 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/hc3t9 -- env OT_AUTO_EXPORT=0 p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evidence=.
- 2026-12-24 04:31 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-3463893-1798115452 on outgoing-giraffe: rc=1 after 50 s, ended 12:31:33, log /home/ubuntu/coord/autopilot/private_specs/QC-SLW-PROOF/qwen_compute_slw_st_a_v2__clf4365a62_1224122611/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/f43rb --hosts epyc8 -- bash -c [ -f /srv/opentallas-scratch2/claude/Q | class=S
- 2026-12-24 04:31 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_kv512V4/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1224-0430PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus re
- 2026-12-24 04:32 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-4120778-1798110949 on tolerant-swine: rc=1 after 4590 s, ended 04:32:13 env=wave+1, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cbn_x/soR.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/cbn_x/runR --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -307.97 ps < 0
- 2026-12-24 04:33 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3045566-1798113632 on mighty-parakeet: rc=1 after 1992 s, ended 12:33:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2_trim_1224/C/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2_trim_1224/C/run --mem 128 --threads 16 --max-wait 21600 - | class=NO-PATTERN cause=ot-run: io pressure full avg60: epy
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

