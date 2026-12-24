# COORD snapshot 2026-12-24 02:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0623f1350e62

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- SPREAD-TOOL agent ? last post 2026-12-24 01:59 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 01:58 STATUS
- WS-DISK agent ? last post 2026-12-24 01:58 FLEET-FIX
- hub-git-sync agent ? last post 2026-12-24 01:58 FLEET
- private agent ? last post 2026-12-24 01:56 DIED
- FLEET-FIX agent ? last post 2026-12-24 01:55 FLEET-FIX
- SIGN-QC-SLE agent ? last post 2026-12-24 01:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 01:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 01:52 STATE
- SMELL-WATCH agent ? last post 2026-12-24 01:51 RENDER
- SVC-LO-RTL-QC agent ? last post 2026-12-24 01:49 DIED
- KV-WIDE agent ? last post 2026-12-24 01:48 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 01:48 DIED
- M11-SVC-HI agent ? last post 2026-12-24 01:46 DIED
- SIGN-KV2 agent ? last post 2026-12-24 01:46 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 01:45 ALERT
- S81-OUTLINE-FIT agent ? last post 2026-12-24 01:45 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 01:45 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 01:42 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 01:40 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-24 01:39 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 01:34 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 01:26 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 01:21 DIED
- KIT-WAVE agent ? last post 2026-12-24 01:18 WAIT-STATE
- CBC-RULES-1119 agent ? last post 2026-12-24 01:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-24 01:17 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-12-24 01:14 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 01:11 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 01:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 01:07 STATE
- DIE-QC2 agent ? last post 2026-12-24 01:06 DIED
- SIGN-HEAD agent ? last post 2026-12-24 01:04 DIED
- PIN-GAP agent ? last post 2026-12-24 00:54 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 00:45 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 00:45 STATE
- SIGN-S81 agent ? last post 2026-12-24 00:35 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 00:29 DIED
- TRUTH-RECHECK agent ? last post 2026-12-24 00:21 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 00:20 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 00:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 02:00 PST)
count_hourly (row 2026-12-24 01:38): signed any plan 648 | current plan 495 | deferred re-sign 28 (head 2, kv 3, qc 17, s81 6) | retired-plan 125 (head 1, kv 18, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: other flow error 20 (cbn_q00__cldbcda913, +19) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGIC
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (316.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (316.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (316.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-FW 1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (316.1h) · owner QC-FW
- [ ] STALE.KV 64 (cores 1, types 63) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 3, KV-CORES 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1081.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (314.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (246.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (175.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3372 commits / missing none
- TOOLS-LAG qwen_kvsys 3916 commits / missing none
- TOOLS-LAG s81 3916 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 01:05 | tolera L77.69/112 units0 free115G | loved- L135.55/96 units33 free291G | outgoi L111.63/96 units32 free443G | renewe L33.29/96 units30 free92G | civil- L64.66/96 units37 free302G | mighty L51.99/96 units20 free177G | exact- L127.37/96 units37 free488G | helped L116.24/112 units29 free97G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  434G   11G  98% /
    02:00:24 up 60 days, 21:40, 253 users,  load average: 132.21, 142.39, 141.55

## ot-run status
    ot-run status: localhost admits 48 GB (avail 272, reserve 0, fresh 0, peak 138.9) load 132/112 run 29 threads 878/112 root 98% scratch 234 GB ONLY --dir on scra
    epyc7 admits 97 GB (avail 406, reserve 182, fresh 0, peak 78.3) load 99/96 run 28 threads 342/96 root 64% scratch 175 GB
    epyc8 admits 282 GB (avail 508, reserve 0, fresh 0, peak 545.6) load 104/96 run 33 threads 348/96 root 72% scratch 375 GB
    epyc9 admits 193 GB (avail 371, reserve 0, fresh 0, peak 67.7) load 70/96 run 37 threads 549/96 root 66% scratch 127 GB
    epyc10 admits 317 GB (avail 547, reserve 0, fresh 0, peak 445.1) load 59/96 run 26 threads 354/96 root 69% scratch 211 GB
    epyc13 admits 243 GB (avail 459, reserve 49.9, fresh 0, peak 118.2) load 94/96 run 24 threads 264/96 root 60% scratch 171 GB
    epyc14 admits 202 GB (avail 385, reserve 0, fresh 0, peak 234.6) load 109/96 run 30 threads 401/96 root 60% scratch 580 GB
    intel3 admits 0 GB (avail 57, reserve 0, fresh 0, peak 303.9) load 130/112 waiters 1:31 GB oldest 0.1 h run 27 threads 683/112 root 69% scratch 55 GB DRAINING (
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 01:59:40 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 01:59:40 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 01:59:44 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 02:00:10 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 02:00:10 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 02:00:12 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:947b6b083e58 -> tools:3f91cb6253bf (rt 89b415f7900c): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 01:32 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3838323-1798104421 on mighty-parakeet: rc=143 after 332 s, ended 09:32:30, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-JB1/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-JB1/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv | class=CANCEL cause=KW_STAGE_CANCELLED p
- 2026-12-24 01:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2677386-1798102085 on mighty-parakeet: rc=1 after 2808 s, ended 09:34:49, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/cl9f_ktim/soK.log, cmd: --mem 45 --threads 8 --disk 10 --priority die --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/cl9f_ktim -- en | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./soK.log: - hold_ff: FAIL WNS 
- 2026-12-24 01:35 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-4035860-1798104879 on mighty-parakeet: rc=2 after 24 s, ended 09:34:59, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --stage /srv/opentallas-scratch2/claude/QC-IDLE- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind.log: bind: TREE-
- 2026-12-24 01:35 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1262): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-103406
- 2026-12-24 01:35 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1006678-1798104921 on outgoing-giraffe: rc=2 after 38 s, ended 09:35:55, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind8.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --hosts epyc8 --strict-host --no-spill -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./bind8.log: bind: TR
- 2026-12-24 01:36 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-793095-1798104265 on renewed-glider: rc=3 after 706 s, ended 09:36:05, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t7sp.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t4sp.log: DONE; job log tail: ./
- 2026-12-24 01:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc9: rt/current 9f514288e3c5 != hub 26178486b6c0. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 01:38 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-964453-1798105044 on renewed-glider: rc=3 after 56 s, ended 09:38:16, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_iq1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./check_t7sp.log: json.decoder.JSONDec
- 2026-12-24 01:38 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2521219-1798100556 on loved-redfish: rc=1 after 6386 s, ended 09:38:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9/submit_varY.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_pvcf529cc9 --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_varY.log: - ho
- 2026-12-24 01:38 PST DIED [KV-WIDE] ot-run oth-ubuntu-2721590-1798104908 on civil-redfish: rc=143 after 230 s, ended 09:38:55, log /srv/opentallas-scratch2/claude/KV-WIDE/q8_trial10v2.ot-run.log, cmd: --strict-host --no-spill --hosts epyc10 --mem 90 --threads 4 --disk 30 --max-wait 600 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=
- 2026-12-24 01:39 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2870633-1798105183 on civil-redfish: rc=143 after 13 s, ended 09:39:52, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-KAW3/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-KAW3/kit --hosts epyc10 --disk 2 -- bash -c [ -f /sr | class=CANCEL cause=KW_STAGE_CANCELLED pre
- 2026-12-24 01:39 PST FLEET-FIX [FLEET-FIX -> COORD] 09:39Z epyc9 scratch2 free 22.3 GB (-0.8 GB/h since watch start); epyc8 scratch2 free 417 GB; epyc9 root 152 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 01:40 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-4144216-1798090848 on civil-redfish: rc=1 after 14370 s, ended 09:40:16, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco/chain3.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pv38_eco10/eco --mem 120 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=1; job log
- 2026-12-24 01:40 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5602 min, rt/current 752ea6ee8a89: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 01:40 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2251838-1798099356 on outgoing-giraffe: rc=1 after 6510 s, ended 09:40:49, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl1bc59e1c/submit_varX.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_cl1bc59e1c --mem 39 --threads 8 --max-wait 21600 -- env OT_AUTO_EXPORT=0 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./out_varX.log: -
- 2026-12-24 01:40 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-978410-1798105091 on renewed-glider: rc=3 after 158 s, ended 09:40:46, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_t4sp2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_rsat1.log: -- schema.validate; 
- 2026-12-24 01:41 PST DIED [KV-WIDE] ot-run oth-ubuntu-2855691-1798105146 on civil-redfish: rc=1 after 157 s, ended 09:41:40, log /srv/opentallas-scratch2/claude/KV-WIDE/q8_trial10v3.ot-run.log, cmd: --strict-host --no-spill --hosts epyc10 --mem 90 --threads 4 --disk 30 --max-wait 600 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./r8_G2d.log: LIST ELAB-PORT-WIDTH che
- 2026-12-24 01:42 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-8920-1798105315 on mighty-parakeet: rc=1 after 10 s, ended 09:41:59, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/cl1_B/r1/v/drc_truth.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/cl1_B --mem 61 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=SETUP cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: FileNot
- 2026-12-24 01:42 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1048795-1798104994 on outgoing-giraffe: rc=2 after 350 s, ended 09:42:21, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind9.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --hosts epyc8 --strict-host --no-spill -- bash / | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind9.log: bind: pl
- 2026-12-24 01:42 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 09:42Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 01:43 PST DIED [S81-OUTLINE-FIT] ot-run otrun-loved-redfish-1003680 on loved-redfish: rc=78 after 6 s, ended 09:43:48, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2 -- bash -c python3 -I /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2/buses_w
- 2026-12-24 01:44 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1011465-1798105439 on loved-redfish: rc=1 after 29 s, ended 09:44:23, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2 -- bash -c python3 -I /sr | class=NO-LOG cause=rc 1 after 29 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 01:44 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2752986-1798102239 on mighty-parakeet: rc=1 after 3232 s, ended 09:44:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank9_asbuilt_DO_NOT_COUNT/run_plan/submit.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank9_asbuilt_DO_NOT_COUNT/run_plan --mem 39 --threads 8 --max-wa | class=NO-PATTERN cause=ot-run: i
- 2026-12-24 01:45 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1058507-1798105519 on loved-redfish: rc=1 after 13 s, ended 09:45:28, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/gc2/kvt2/r2 -- python3 -I /srv/openta | class=NO-LOG cause=rc 1 after 13 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-24 01:45 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SIGN-HEAD on epyc9 wrote 88 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 01:45 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1329079-1798105551 on outgoing-giraffe: rc=1 after 10 s, ended 09:45:54, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2/bind.log, cmd: --mem 96 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_trial_t10R2 -- sg ubuntu -c env | class=SETUP cause=OT-RUN-EVIDENCE ./bind.log: FileNotFoun
- 2026-12-24 01:46 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 2 kit-class(es): deck deck_pin [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet | deck deck_pin [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h
- 2026-12-24 01:46 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1084478-1798105567 on loved-redfish: rc=1 after 16 s, ended 09:46:11, log /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst1_spread_r24/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11bind/bindG_trial_rst1_spread_r24 --  | class=SETUP cause=OT-RUN-EVIDENCE ./bind.log: F
- 2026-12-24 01:46 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-3056043 on renewed-glider: rc=78 after 6 s, ended 09:46:34, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kv512W.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-24 01:46 PST DIED [SIGN-KV2] ot-run oth-ubuntu-67839-1798105479 on tolerant-swine: rc=1 after 139 s, ended 01:46:54, log /srv/opentallas-scratch2/claude/SIGN-KV2/retime_phypad1224/otrun_ctl.log, cmd: --mem 30 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/retime_phypad1224 --hosts intel2 -- bash /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ctl/so_out.log: - drc: NO
- 2026-12-24 01:47 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 2 kit-class(es): ptA 4_1_cts [CTS] epyc13: post-CTS hold -114 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptA/glue/smell_review/4_1_cts-1224-0145PST (rendering) | ptB 3_5_place_dp [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptB/glue/smell_review/3_5_place_dp-1224-0145P
- 2026-12-24 01:47 PST DIED [SVC-LO-RTL-QC] ot-run otrun-civil-redfish-3145857 on civil-redfish: rc=78 after 3 s, ended 09:47:55, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide/spread_t5.log, cmd: --mem 24 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide --hosts epyc10 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/rt/c2c4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-24 01:47 PST DIED [SVC-LO-RTL-QC] ot-run otrun-civil-redfish-3145854 on civil-redfish: rc=78 after 3 s, ended 09:47:55, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide/spread_t3.log, cmd: --mem 24 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide --hosts epyc10 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/rt/c2c4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/open
- 2026-12-24 01:48 PST DIED [KV-WIDE] ot-run oth-ubuntu-3151072-1798105680 on civil-redfish: rc=1 after 23 s, ended 09:48:21, log /srv/opentallas-scratch2/claude/KV-WIDE/way2_G2d.ot-run.log, cmd: --strict-host --no-spill --hosts epyc10 --mem 64 --threads 4 --disk 30 --max-wait 600 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q8_ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./out_way2G2d/lat.log: port L2432_0: port 
- 2026-12-24 01:48 PST DIED [private] ot-run oth-ubuntu-3608016-1798102664 on loved-redfish: rc=1 after 6106 s, ended 09:48:18 env=wave+2, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/stm_so/res/drc_truth_full7.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/stm_so/kit -- python3 -I /srv/opentallas-scrat | class=DESIGN-FAIL cause=DRC_TRUTH markers 72
- 2026-12-24 01:48 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1237008-1798105365 on outgoing-giraffe: rc=2 after 355 s, ended 09:48:35, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b/bind10.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kit11b --hosts epyc8 --strict-host --no-spill -- bash / | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind10.log: bind: 
- 2026-12-24 01:48 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v2ne run [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 01:48 PST DIED [private] ot-run oth-ubuntu-813208-1798104554 on outgoing-giraffe: rc=2 after 1172 s, ended 09:48:42, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_clandA2/bind.log, cmd: --plan-job bind --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb_clandA2 -- env OT_REPO_ROOT=/srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_ga
- 2026-12-24 01:48 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 7 GB free (step 10 GB: at 0 every lane stops) at 2026-12-24T09:45:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +68MB; /tmp/svclortl2 +901MB; /tmp/release-tree-plan.588560.iepfa_n3 +4027MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=112732MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /t
- 2026-12-24 01:48 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-3107474 on renewed-glider: rc=78 after 4 s, ended 09:48:55, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kvt2s1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-24 01:49 PST DIED [SVC-LO-RTL-QC] ot-run oth-ubuntu-3178917-1798105740 on civil-redfish: rc=2 after 5 s, ended 09:49:02, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide/spread_t3.log, cmd: --mem 24 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide --hosts epyc10 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/rt/c2c4 | class=SETUP cause=usage: spread_type.py [-h] [--floor FLOOR] [--min-gap
- 2026-12-24 01:49 PST DIED [SVC-LO-RTL-QC] ot-run oth-ubuntu-3178919-1798105740 on civil-redfish: rc=2 after 5 s, ended 09:49:02, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide/spread_t5.log, cmd: --mem 24 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/wide --hosts epyc10 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/rt/c2c4 | class=SETUP cause=usage: spread_type.py [-h] [--floor FLOOR] [--min-gap
- 2026-12-24 01:49 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: rp-svc_lo_rs_w_t1-phyb_gp PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_w1/kit/gen/svc_lo_dsdv_svc_rs_w__t1/vis_review/place-gp-1224-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-24 01:50 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 09:50Z epyc9 scratch2 free 19.5 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-24 01:51 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v1n PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch/claude/KV-PV-REBUILD/c5_v1n_armB10_1223/gen/kv3_pv_v1n/vis_review/place-gp-1224-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-24 01:52 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-1169480-1798105736 on renewed-glider: rc=3 after 201 s, ended 09:52:13, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kv512W.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_t8W2.log: -- schema.validate;
- 2026-12-24 01:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc9: rt/current 9f514288e3c5 != hub 2a1b51b93b52. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 01:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc9: rt/current 9f514288e3c5 != hub 26178486b6c0
- 2026-12-24 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 01:52 PST: 188 running jobs, PROGRESSING 174, PLATEAU 0, SLOW 8, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 01:53 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 7 GB free (step 10 GB: at 0 every lane stops) at 2026-12-24T09:50:01Z. Grew most since the last run: /tmp/svclortl2 +107MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=112732MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f423-4eaf-829b-3bad2a9c2331=785
- 2026-12-24 01:55 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2839159-1798102422 on mighty-parakeet: rc=1 after 3696 s, ended 09:55:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank11_asbuilt_DO_NOT_COUNT/run_plan/submit.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_trial_rank11_asbuilt_DO_NOT_COUNT/run_plan --mem 39 --threads 8 --max-w | class=NO-PATTERN cause=ot-run: 
- 2026-12-24 01:55 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 09:55Z: MemAvailable 534 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 01:56 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-1200246-1798105866 on renewed-glider: rc=3 after 307 s, ended 09:56:10, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kvt2s1.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_iq3.log: -- growth_tap_check 
- 2026-12-24 01:56 PST DIED [private] ot-run oth-ubuntu-2502361-1798104490 on civil-redfish: rc=1 after 1707 s, ended 09:56:35, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/c/otrun.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/cl89/c --mem 90 --threads 8 -- python3 -I /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./otrun.log: - drc: NOT RU
- 2026-12-24 01:56 PST DIED [SPREAD-TOOL] ot-run otrun-renewed-glider-3271305 on renewed-glider: rc=78 after 7 s, ended 09:56:47, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_c3xw.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-24 01:58 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 8387 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md PLACE-MEM.tsv autopilot/kit_wave.json autopilot/kit_wave_blocked.tsv bin/near_close.py bin/stand-down.sh lanes/.tal
- 2026-12-24 01:58 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 7 GB free (step 10 GB: at 0 every lane stops) at 2026-12-24T09:55:01Z. Grew most since the last run: /home/ubuntu/OpenTallas +60MB; /tmp/svclortl2 +51MB; . Largest session dirs: /tmp/claude-1000/s/283140731038=112732MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f
- 2026-12-24 01:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T00:29:00-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 60, real>0 93 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 01:59 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-1268289-1798106171 on renewed-glider: rc=3 after 203 s, ended 09:59:30, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kv512W2.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_iq3.log: DONE; job log tail:
- 2026-12-24 01:59 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-1268218-1798106171 on renewed-glider: rc=3 after 217 s, ended 09:59:44, log /srv/opentallas-scratch2/claude/SPREAD-TOOL/gen_kv512W3.out, cmd: --mem 20 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL --hosts epyc14 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/claude/SPREAD-TOOL/g1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check_kv512W2.log: -- diff vs base

