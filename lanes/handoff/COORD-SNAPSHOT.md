# COORD snapshot 2026-12-17 17:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 436f8c48328e
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 13 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-17 16:58 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-17 16:52 STATE
- SMELL-WATCH agent ? last post 2026-12-17 16:45 SMELL
- KV-SIGNOFF-LANE agent ? last post 2026-12-17 16:44 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-17 16:43 DIED
- CBC-RULES-1119 agent ? last post 2026-12-17 16:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-17 16:17 ALERT
- S81-SVC-OWNER agent ? last post 2026-12-17 16:00 DIED
- AUTO-CLEAN agent ? last post 2026-12-17 15:54 INFO
- NOPROG-WATCHDOG agent ? last post 2026-12-17 15:15 STATE
- KV-PV-REBUILD agent ? last post 2026-12-17 15:14 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-17 15:07 DIED
- PC-REBUILD agent ? last post 2026-12-17 14:37 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-17 17:00 PST)
count_hourly (row 2026-12-17 16:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: held by die owner (plan event pending) 10 (cbf_q00_s2, +9) · other flow error 3 (slw_su_c__cl19bb38ef, +2) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 2
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (163.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (163.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (163.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (163.1h) · owner QC-PLAN
- [ ] STALE.KV 56 (cores 0, types 56) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 10, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (928.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (163.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (161.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (133.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (93.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (22.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2312 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-17 16:05 | tolera L12.17/112 units0 free311G | loved- L136.27/96 units32 free429G | outgoi L78.99/96 units26 free21G | renewe L5.61/96 units24 free112G | civil- L53.86/96 units15 free24G | mighty L43.92/96 units17 free535G | exact- L2.77/96 units4 free74G | helped L103.14/112 units16 free29G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  335G  110G  76% /
    17:00:19 up 54 days, 12:40, 151 users,  load average: 9.06, 8.15, 9.96

## ot-run status
    ot-run status: localhost admits 580 GB (avail 797, reserve 0, fresh 0, peak 37.8) load 9/112 run 5 threads 78/112 root 76% scratch 302 GB
    epyc7 admits 8 GB (avail 87, reserve 0, fresh 0, peak 72.9) load 108/96 waiters 2:256 GB oldest 8.2 h run 29 threads 452/96 root 54% scratch 418 GB
    epyc8 HELD (DISK-SPACE COORD 1217 10:34 PST no new admission until tree transfer and scratch recovery; live jobs untouched.) DRAINING (2 of 90 GB, new job dirs 
    epyc9 admits 786 GB (avail 963, reserve 0, fresh 0, peak 89.2) load 5/96 run 24 threads 222/96 root 68% scratch 106 GB
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 13 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 676 GB (avail 978, reserve 0, fresh 0, peak 0) load 4/96 run 4 threads 48/96 root 20% scratch 73 GB DRAINING (73 of 90 GB, new job dirs refused)
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 1 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 769 min S81-SVC-HI-STACK /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-HI-STACK/svc_hi
    ot-run status: BLOCKED 553 min S81-SVC-OWNER /srv/opentallas-scratch2/claude/S81-SVC-OWNER/taps3c: 15:50 --disk 1 GB; intel3: scratch disk /srv/opentallas-scrat
    ot-run status: BLOCKED 532 min S81-SVC-OWNER /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_
    ot-run status: BLOCKED 390 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/explorer-store-r1: 16:54 --disk 20 GB (default); epyc8: scratch disk /srv/opental
    ot-run status: BLOCKED 200 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-17 17:00:16 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc7: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S
    2026-12-17 17:00:18 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t3: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-17 17:00:18 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_lo_dsdv_svc_rs__t4: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-17 17:00:19 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc10 31 type(s): unit kw-bprobe-670e96a450-55619 started
    2026-12-17 17:00:20 PST AUTOPILOT: KIT-WAVE WORK-ROOT qwen_kvsys: src/plan inputs incomplete on every gen host (KW-FIX-24 SRC-INCOMPLETE): epyc10: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_loc
    2026-12-17 17:00:20 PST AUTOPILOT: KIT-WAVE WARN s81: event 33aebeb712 is not in the repo mirror: ancestry from 1dfae74037a unresolvable, treated as current

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-17 14:49 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-2241225-1797496990 on ubuntu: rc=21 after 50786 s, ended 14:49:32, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/t3.restart, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 30 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile
- 2026-12-17 14:50 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-2446598-1797497414 on ubuntu: rc=21 after 50399 s, ended 14:50:09, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/send9.log, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 30 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile:
- 2026-12-17 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-17 14:52 PST: 90 running jobs, PROGRESSING 70, PLATEAU 3, SLOW 7, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-17 14:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 14:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:00 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1886936-1797497323 on ubuntu: rc=21 after 51092 s, ended 15:00:08, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/swap6.log, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile:
- 2026-12-17 15:00 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t1_1217000143/gen/svc_hi_dsdv_svc_rs__t1 (epyc10 oth-ubuntu-1559659-1797495617 3_5_place_dp, job 14.7 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (86/86 lines). Not cance
- 2026-12-17 15:01 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): t6bpg 5_1_grt [GRT] epyc13: overflow 57011 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/t6bpg/gen/dsdv_slice_c1x_C__t6/smell_review/5_1_grt-1217-1501PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the
- 2026-12-17 15:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 97 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 4, 'YOUNG': 38, 'NO-DATA': 12, 'KEEP': 14, 'PROGRESS': 23}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 12.0 h] REPORT-ONLY: lane-own kit (S; epyc14 3468503 stats_before [NO-PROGRESS: no new non-
- 2026-12-17 15:00 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t1_1217000143/gen/svc_hi_dsdv_svc_rs__t1 (epyc10 oth-ubuntu-1559659-1797495617 3_5_place_dp, job 14.7 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (86/86 lines). Not cance
- 2026-12-17 15:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:07 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-683329-1797496102 on ubuntu: rc=21 after 52755 s, ended 15:07:29, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/t8.restart, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 30 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/c | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile:
- 2026-12-17 15:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:14 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2561111-1797548633 on loved-redfish: rc=1 after 17691 s, ended 23:14:03, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_CDX17rt5/exp3.log, cmd: --hosts epyc7 --mem 64 --threads 6 --disk 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_CDX17rt5 -- bash /srv/opentallas-scratc | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ref3/export.log: V
- 2026-12-17 15:15 PST SMELL [SMELL-WATCH -> CODEX-S81-SIGN-1216; cc COORD] 2 kit-class(es): ot_s81sl_leaf__t16 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 17 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/family/t16/diagonal/io/ot_s81sl_leaf__t16/kit/gen/ot_s81sl_leaf__t16/smell_review/3_3_place_gp-1217-1515PST (rendering) | ot_s81sl_leaf__t65 3_3_place_gp 
- 2026-12-17 15:16 PST RENDER [SMELL-WATCH -> S81-LEAF-OVF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t8 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/armD_ft1gap/io/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8/vis_review/place-gp-1217-1515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-17 15:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 98 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 41, 'NO-DATA': 13, 'KEEP': 15, 'PROGRESS': 21}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 12.3 h] REPORT-ONLY: lane-own kit (S; epyc14 3468503 stats_before [NO-PROGRESS: no new non-i
- 2026-12-17 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-17 15:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:25 PST DIED [KV-SIGNOFF-LANE] ot-run oth-ubuntu-485256-1797494517 on ubuntu: rc=3 after 55446 s, ended 15:25:55, log /tmp/kv-signoff-c1217/hub_Ei.log, cmd: --no-spill --mem 80 --disk 32 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-SIGNOFF-LANE/s2/hub_Ei/c1217 -- bash resum | class=RUNTIME-INPUT-MISSING cause=df: /srv/opentallas-scratch2/claude/KV-SIGNOFF-LANE/s2/hub_Ei/c1217/..:
- 2026-12-17 15:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:30 PST SMELL [SMELL-WATCH -> CODEX-S81-SIGN-1216; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t16 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 17 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/family/t16/beside/io/ot_s81sl_leaf__t16/kit/gen/ot_s81sl_leaf__t16/smell_review/3_3_place_gp-1217-1530PST (rendering). Early trigger (OWNER 04:1x): start 
- 2026-12-17 15:31 PST SMELL [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mus_C__t1 5_2_route [DRT] epyc8: iteration-3 violations 4530 (> 1500); render host-unfit: /srv/opentallas-scratch2 has 36 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-17 15:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:45 PST SMELL [SMELL-WATCH -> S81-SVC-OWNER; cc COORD] 1 kit-class(es): row_t7 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-SVC-OWNER/row_t7/gen/svc_lo_dsdv_svc_rs__t7/smell_review/4_1_cts-1217-1545PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unle
- 2026-12-17 15:46 PST RENDER [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 checkpoint render(s) started: 1404434 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/hotcts8/vis_review/place-gp-1217-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-17 15:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-17 15:52 PST: 92 running jobs, PROGRESSING 72, PLATEAU 3, SLOW 7, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-17 15:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 15:54 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 33 GB, top writers 4 h: AUTO-CLOSE 15 GB, QC-DRC-REPAIR2 12 GB, flow-canary 5 GB, S81-OVFSTOP-10 4 GB, S81-DSDV-PREFLOOR 3 GB | epyc7 freed 50 GB, top writers 4 h: CODEX-S81-SIGN-1216 21 GB, kw43-wave-1109 10 GB, KV-DISPATCH 10 GB, PC-REBUILD 7 GB, kw43-wave-1109n 6 GB | epyc8 freed 0 GB, top writers 4 h: KV-SIGNOFF-LANE 18 GB, KV
- 2026-12-17 15:55 PST DIED [KV-SIGNOFF-LANE] ot-run oth-ubuntu-555540-1797494629 on ubuntu: rc=3 after 57115 s, ended 15:55:36, log /tmp/kv-signoff-c1217/sys_c.log, cmd: --no-spill --mem 80 --disk 32 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-SIGNOFF-LANE/s2/sys_c/c1217 -- bash resume | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./kit/resume/so0.log: - hold_ff: FAIL WNS -72.41 ps < 0 | evidence
- 2026-12-17 15:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:00 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-2419884 on tolerant-swine: rc=1 after 29584 s, ended 16:00:40, log none, cmd: --no-spill --hosts intel3 --mem 2 --threads 1 --disk 1 --priority die --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/taps3c -- bash /sr | class=NO-LOG cause=rc 1 after 29584 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-17 16:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:15 PST RENDER [SMELL-WATCH -> KV-DISPATCH; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v6 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-DISPATCH/hgim9_1217/k20p/gen/kv3_hgi_v6/vis_review/place-gp-1217-1615PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-17 16:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-17 16:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 2 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_kvs_ctl
- 2026-12-17 16:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:30 PST SMELL [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mus_C__t1 5_2_route [DRT] epyc8: iteration-3 violations 5977 (> 1500); render host-unfit: /srv/opentallas-scratch2 has 15 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-17 16:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:43 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-657125-1797517924 on tolerant-swine: rc=1 after 36673 s, ended 16:43:15, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/slectl_armA_setup_remeasure/analysis/hw_m9/launch.log, cmd: --no-spill --hosts localhost --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/slectl_armA_setup_remeasure/analysis/hw_m9 --threads 8 -- | class=NO-PATTERN cause=OT-RU
- 2026-12-17 16:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:44 PST DIED [KV-SIGNOFF-LANE] ot-run oth-ubuntu-133117-1797498602 on ubuntu: rc=3 after 56099 s, ended 16:44:54, log /tmp/kv-signoff-c1217/stack/b421.log, cmd: --no-spill --mem 88 --disk 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-SIGNOFF-LANE/kv3_pc__cl254f2e73__r8b421e514 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./kit/resume/so0.log: - hold_ff: FAIL WNS -82.96 ps < 0 | evi
- 2026-12-17 16:45 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): hotcts8 4_1_cts [CTS] epyc7: CTS stage 2.0 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/hotcts8/smell_review/4_1_cts-1217-1645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-17 16:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, AUTO-CLOSE, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl19bb38ef s2close.queue [SILENT] intel2: log silent 1.1 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/AUTO-CLOSE/slw19_4c9665db6c_1217/m9fork/gen/slw_su_c__cl19bb38ef/smell_review/s2close.queue-1217-1645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural
- 2026-12-17 16:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:50 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-17 16:52 PST: 77 running jobs, PROGRESSING 63, PLATEAU 0, SLOW 4, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-17 16:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 16:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T07:42:00-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl

