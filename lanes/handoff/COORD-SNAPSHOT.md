# COORD snapshot 2026-12-23 19:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 392eba430074

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 36 live
- FLEET-FIX agent ? last post 2026-12-23 19:14 KEEP-SWEEP
- KV-WIDE agent ? last post 2026-12-23 19:13 DIED
- KIT-WAVE agent ? last post 2026-12-23 19:12 WAIT-STATE
- private agent ? last post 2026-12-23 19:09 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 19:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 19:07 STATE
- RESULT-WATCH-1 agent ? last post 2026-12-23 19:07 RESULT-WATCH
- DIE-QC2 agent ? last post 2026-12-23 19:06 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 19:05 DIED
- QC-REBUILD agent ? last post 2026-12-23 19:04 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 19:01 DIED
- S81-SERDES2 agent ? last post 2026-12-23 19:00 WATCH
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 18:59 STATUS
- PHY-BRIDGE agent ? last post 2026-12-23 18:57 DIED
- WS-DISK agent ? last post 2026-12-23 18:55 FLEET-FIX
- NOPROG-FIX-1115 agent ? last post 2026-12-23 18:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-23 18:50 ALERT
- SMELL-WATCH agent ? last post 2026-12-23 18:47 RENDER
- S81-COL-STAGE2 agent ? last post 2026-12-23 18:46 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 18:44 DIED
- DIE-HEAD agent ? last post 2026-12-23 18:37 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 18:27 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 18:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 18:16 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-23 18:15 STATE
- QC-PIPE-RTL agent ? last post 2026-12-23 18:15 DIED
- SIGN-QC-SLE agent ? last post 2026-12-23 18:11 DIED
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- kw43-wave-1109n agent ? last post 2026-12-23 18:06 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 17:25 NEEDS-ACTION
- M11-SVC-HI agent ? last post 2026-12-23 16:55 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 16:48 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 16:47 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 19:15 PST)
count_hourly (row 2026-12-23 19:05): signed any plan 647 | current plan 494 | deferred re-sign 29 (head 2, kv 3, qc 17, s81 7) | retired-plan 124 (head 1, kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: other flow error 21 (cbn_q00__cldbcda913, +20) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 71 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (309.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.4h) · owner QC-FW
- [ ] STALE.KV 68 (cores 3, types 65) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 17, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1074.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.4h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (309.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (308h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (279.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (240.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (169.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3246 commits / missing none
- TOOLS-LAG qwen_kvsys 3790 commits / missing none
- TOOLS-LAG s81 3790 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 19:05 | tolera L68.95/112 units0 free127G | loved- L125.46/96 units20 free134G | outgoi L182.17/96 units37 free109G | renewe L102.03/96 units45 free295G | civil- L75.77/96 units20 free525G | mighty L5.95/96 units5 free76G | exact- L103.01/96 units34 free315G | helped L170.60/112 units31 free145G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  430G   15G  97% /
    19:15:25 up 60 days, 14:55, 273 users,  load average: 114.04, 95.46, 73.13

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 109 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 123 GB (avail 264, reserve 0, fresh 0, peak 195.2) load 110/96 run 22 threads 335/96 root 59% scratch 112 GB
    epyc8 admits 65 GB (avail 174, reserve 0, fresh 0, peak 182.2) load 159/96 run 32 threads 821/96 root 72% scratch 108 GB
    epyc9 admits 56 GB (avail 161, reserve 0, fresh 0, peak 115.1) load 98/96 waiters 10:495 GB oldest 0.2 h run 46 threads 886/96 root 63% scratch 270 GB
    epyc10 admits 96 GB (avail 302, reserve 0, fresh 0, peak 338.9) load 88/96 waiters 13:783 GB oldest 10.4 h run 25 threads 504/96 root 66% scratch 505 GB
    epyc13 admits 794 GB (avail 863, reserve 0, fresh 0, peak 0) load 13/96 run 6 threads 149/96 root 60% scratch 74 GB DRAINING (74 of 90 GB, new job dirs refused)
    epyc14 admits 71 GB (avail 183, reserve 0, fresh 0, peak 128.3) load 130/96 waiters 10:523 GB oldest 0.3 h run 40 threads 489/96 root 62% scratch 303 GB
    intel3 admits 156 GB (avail 315, reserve 0, fresh 0, peak 226.6) load 187/112 run 34 threads 689/112 root 65% scratch 135 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 16 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/so/slw_hc2__cl6bcaba89_E_f: 19:09 --disk 10 GB; no refusal on the ot-run
    ot-run status: BLOCKED 13 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/cl98_so_i2: 19:12 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 13 min HEAD-REBUILD /srv/opentallas-scratch2/claude/HEAD-REBUILD/dt330: 19:13 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 12 min QC-REBUILD-3 /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a: 19:13 --disk 20 GB (default); no refusal on the ot-run sid

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 19:11:47 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-23 19:11:47 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3246 commits / missing none
    2026-12-23 19:13:11 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 19:13:12 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 82.9s (after 25 launch(es))
    2026-12-23 19:13:13 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 19:13:31 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 309.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 309.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 18:44 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2251122-1798074462 on loved-redfish: rc=2 after 5839 s, ended 02:44:54 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/route.out, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/kit/gen/svc_lo_dsdv_svc_rs__t4 --hosts epyc7 - | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_
- 2026-12-23 18:45 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 0 GB free (step 2 GB: at 0 every lane stops) at 2026-12-24T02:45:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=208647MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-10
- 2026-12-23 18:45 PST RENDER [SMELL-WATCH -> KV-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_io_ft PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-WIDE/kits/ioft/gen/kv3_io_ft/vis_review/place-gp-1223-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-791685-1798080154 on loved-redfish: rc=143 after 237 s, ended 02:46:08, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_t9 -- sg ubuntu -c env PYT | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-789755-1798080152 on loved-redfish: rc=143 after 242 s, ended 02:46:13, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_lepe/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_lepe -- sg ubuntu -c env P | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopp
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-793049-1798080155 on loved-redfish: rc=143 after 245 s, ended 02:46:16, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_c3x/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_c3x -- sg ubuntu -c env PY | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-23 18:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-791220-1798080153 on loved-redfish: rc=143 after 249 s, ended 02:46:20, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_hi4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of26_hi4 -- sg ubuntu -c env PY | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-23 18:46 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t5 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t5/gen/dsdv_slice_c1x_C__t5/vis_review/place-gp-1223-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-23 18:46 PST DIED [private] ot-run oth-ubuntu-3584697-1798079622 on renewed-glider: rc=2 after 784 s, ended 02:46:43, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q00__cld7bf7197/out/verdict_rerun.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q00__cld7bf7197/out --mem 24 --threads 8 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=no cause lin
- 2026-12-23 18:46 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-775602-1798063260 on civil-redfish: rc=1 after 17155 s, ended 02:46:48, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pvc9270d09/run.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/mdrc/pvc9270d09 -- python3 -I /srv/opentallas-scrat | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./run.log: MDRC_RECO
- 2026-12-23 18:46 PST RENDER [SMELL-WATCH -> private; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/private/QC-REBUILD-3/armW2/W0D/kit/cbf_q00_s2/vis_review/place-gp-1223-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-23 18:47 PST RENDER [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: m11hi-nr34-t5atta3 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_t5atta/vis_review/place-gp-1223-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-23 18:50 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 7224 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 18:50 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 8 GB free (step 10 GB: at 0 every lane stops) at 2026-12-24T02:50:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +280MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=200111MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dc
- 2026-12-23 18:51 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-64626 on tolerant-swine: rc=78 after 6 s, ended 18:50:47, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/spec/stack13_postgen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/work --hosts epyc10 --stage /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-23 18:52 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-102182 on tolerant-swine: rc=78 after 6 s, ended 18:51:32, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/spec/stack13_postgen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_swdp/work --hosts epyc10 --stage /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP miss
- 2026-12-23 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 18:52 PST: 164 running jobs, PROGRESSING 152, PLATEAU 0, SLOW 7, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 18:53 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:52Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 18:54 PST DIED [QC-IDLE-5] ot-run otrun-tolerant-swine-250059 on tolerant-swine: rc=78 after 2 s, ended 18:54:33, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_ft_regen/gen.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_ft_regen --mem 8 --threads 1 -- env OT_CLOCK_BAY_MAX_MOVE_UM=600 OT_CLOC | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentall
- 2026-12-23 18:55 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (45 GB) at 2026-12-24T02:55:01Z.
- 2026-12-23 18:56 PST DIED [private] ot-run otrun-tolerant-swine-352159 on tolerant-swine: rc=78 after 2 s, ended 18:56:37, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/verdict_rerun2.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 24 --threads 8 -- env OT_A | class=NOT-RUN cause=NOT-RUN SETUP: NOT-
- 2026-12-23 18:57 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-3055737-1798078133 on ubuntu: rc=1 after 2892 s, ended 18:57:00, log /tmp/claude-1000/phyb/k9post.log, cmd: --mem 48 --threads 8 --disk 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/work/drc9 -- python3 -I /srv/opentallas-scratc | class=RUNTIME-INPUT-MISSING cause=tail: cannot open '../trial_route.log' for reading: No such file or director
- 2026-12-23 18:57 PST DIED [private] ot-run oth-ubuntu-373007-1798081022 on tolerant-swine: rc=2 after 5 s, ended 18:57:04, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/verdict_rerun2.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 24 --threads 8 -- env OT_A | class=NO-PATTERN cause=OT-RUN-EVIDENCE 
- 2026-12-23 18:58 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 02:58Z: MemAvailable 251 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 18:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T18:05:25-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 19:00 PST DIED [private] ot-run oth-ubuntu-459660-1798079649 on loved-redfish: rc=2 after 1573 s, ended 03:00:10, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/verdict_rerun.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 24 --threads 8 -- env OT_AUTO_ | class=TOOL-TRACEBACK cause=no cause li
- 2026-12-23 19:00 PST WATCH [S81-SERDES2 timer] padeco2-t2 unit=inactive |padeco2-t12 unit=inactive |t3-route |t14-pmagap 0 |t14-stg 0 |t15a212-record 0 0 |t3-redo unit=inactive stage= fail=0 ||
- 2026-12-23 19:00 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-S81PHY] kw43-wave-1109n/runs/s81/kit-wave/s81/7073a6b4a59/items/phy__t1/attempt_8 on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:01 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-646384-1798053811 on civil-redfish: rc=2 after 27468 s, ended 03:01:07 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10B/route.launch.log, cmd: --mem 48 --threads 12 --hosts civil-redfish --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/a | class=TOOL-TRACEBACK cause=Error: resize.tcl, 
- 2026-12-23 19:01 PST DIED [private] ot-run oth-ubuntu-456203-1798079644 on loved-redfish: rc=2 after 1636 s, ended 03:01:05, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/verdict_rerun.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 24 --threads 8 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-23 19:01 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-S81PHY] tl-s81phy-a2 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:01 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-S81PHY] tl-s81phy-x2b-r on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:02 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-SLC3XT1] kw43-wave-1109n/runs/s81/kit-wave/s81/7073a6b4a59/items/dsdv_slice_c3x_C__t1/attempt_29 on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:02 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-COLH9R1] type-colh9r1/h1 on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:02 PST DIED [private] ot-run oth-ubuntu-657586-1798081327 on tolerant-swine: rc=1 after 28 s, ended 19:02:32, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a/dt.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/o | class=SETUP cause=OT-RUN-EVIDENCE ./dt.log: FileNotFoundError: [Errno 2] No 
- 2026-12-23 19:02 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-COLH9R1] type-colh9r1/g2 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:03 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81-MISC] type-s81-t29/r16 on epyc7: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:03 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/formB10 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:04 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1170142-1798080835 on loved-redfish: rc=2 after 624 s, ended 03:04:12, log /srv/opentallas-scratch2/claude/QC-REBUILD/fe2k/bind3.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2; the 
- 2026-12-23 19:04 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/t44f10 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:04 PST FLEET-FIX [FLEET-FIX -> COORD] 03:04Z epyc9 scratch2 free 294.9 GB (+30.0 GB/h since watch start); epyc8 scratch2 free 108 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 19:04 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/t25af10 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:05 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/t25bf on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:05 PST DIED [HEAD-REBUILD] ot-run otrun-tolerant-swine-882270 on tolerant-swine: rc=78 after 2 s, ended 19:05:39, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/dt330/rb/rb.log, cmd: --mem 64 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/dt330/rb -- python3 -I ../so327/rt_eco/tools/die_p | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/HE
- 2026-12-23 19:05 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P5] type-s81-col-h9-r0-p5/fa_ee6f8140 on epyc9: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:06 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P5] type-s81-col-h9-r0-p5/fm_8995e794 on epyc9: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:06 PST DIED [private] ot-run otrun-tolerant-swine-911019 on tolerant-swine: rc=78 after 9 s, ended 19:06:16, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14/dt.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-23 19:06 PST DIED [private] ot-run otrun-tolerant-swine-911021 on tolerant-swine: rc=78 after 13 s, ended 19:06:21, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14/check.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cla
- 2026-12-23 19:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-700965-1798080065 on outgoing-giraffe: rc=2 after 1525 s, ended 03:06:24, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_att6_gspr250.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_att6_gspr250.log: bin
- 2026-12-23 19:06 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P5] type-s81-col-h9-r0-p5/fm_ee6f8140 on epyc9: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:06 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P6] tl-colh9r0p6/fc on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 19:07 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-530131-1798081180 on tolerant-swine: rc=3 after 492 s, ended 19:07:48, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl_hy/rb.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl__cla4f6f12f --mem 64 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom e27a4a4b9636 re-check needs 
- 2026-12-23 19:07 PST RESULT-WATCH [RESULT-WATCH-1 -> S81-CORES-2] s81-cores-2/bksel_nsesc/bksel_vC9nsesc on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:08 PST DIED [private] ot-run oth-ubuntu-496490-1798081147 on tolerant-swine: rc=3 after 570 s, ended 19:08:34, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a/check.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/o | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check.log: ROUTE_BIND REFUSED o
- 2026-12-23 19:09 PST DIED [private] ot-run oth-ubuntu-1009826-1798080547 on loved-redfish: rc=1 after 1210 s, ended 03:09:02, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/verdict_rerun2.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 24 --threads 8 -- env OT_AUTO_EX | class=RUNTIME-INPUT-MISSING cause=OT-R
- 2026-12-23 19:11 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-23 19:12 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-23 19:13 PST DIED [KV-WIDE] ot-run oth-ubuntu-1740741-1798081984 on loved-redfish: rc=127 after 13 s, ended 03:13:08, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5 -- ./bind_q5.sh | class=SETUP cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: ./bind_q5.sh: No such f
- 2026-12-23 19:14 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1083): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-104714

