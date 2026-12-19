# COORD snapshot 2026-12-19 06:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4e69dccd4c6a
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 20 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-19 06:14 STATUS
- S81-DSDV-PREFLOOR agent ? last post 2026-12-19 06:12 DIED
- STACK-TOOLS-2 agent ? last post 2026-12-19 06:03 INSTALLED
- SMELL-WATCH agent ? last post 2026-12-19 06:00 SMELL
- SVC-COLSPACE agent ? last post 2026-12-19 05:58 RESULT
- S81-SVC-PLAN agent ? last post 2026-12-19 05:58 ALIVE
- NOPROG-FIX-1115 agent ? last post 2026-12-19 05:52 STATE
- AUTO-CLEAN agent ? last post 2026-12-19 05:52 INFO
- FLEET-OPS-R agent ? last post 2026-12-19 05:49 ALERT
- SVC-DIAG-FILL agent ? last post 2026-12-19 05:47 RESULT
- S81-SVC-OWNER agent ? last post 2026-12-19 05:44 NOTE
- RELAUNCH-ALL-M9 agent ? last post 2026-12-19 05:40 DIED
- CBC-RULES-1119 agent ? last post 2026-12-19 05:17 HOURLY
- S81-DSDV-XSTREET agent ? last post 2026-12-19 05:03 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-19 05:00 DIED
- KV-PV-REBUILD agent ? last post 2026-12-19 04:58 DIED
- S81-LEAF-REVIVE agent ? last post 2026-12-19 04:53 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-19 04:15 NOTICE
- FLEET-WATCH-1015 agent ? last post 2026-12-19 04:01 CANCELLED
- KV-HUBC agent ? last post 2026-12-19 03:51 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-19 06:15 PST)
count_hourly (row 2026-12-19 06:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 12 (cbn_q00__cldbcda913, +11) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · running 1 · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (200.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (200.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (200.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (200.4h) · owner QC-PLAN
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (965.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (200.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (199h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (170.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (131.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (60.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2429 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-19 06:05 | tolera L15.00/112 units0 free618G | loved- L115.82/96 units24 free3490G | outgoi L14.97/96 units21 free1015G | renewe L17.06/96 units26 free857G | civil- L29.96/96 units11 free34G | mighty L35.18/96 units19 free3248G | exact- L155.43/96 units32 free2024G | helped L30.41/112 units11 free381G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    06:15:19 up 56 days,  1:55, 180 users,  load average: 23.00, 21.60, 20.93

## ot-run status
    ot-run status: localhost admits 426 GB (avail 853, reserve 0, fresh 0, peak 240.4) load 23/112 run 12 threads 186/112 root 76% scratch 604 GB
    epyc7 admits 397 GB (avail 549, reserve 0, fresh 0, peak 169.9) load 114/96 run 25 threads 386/96 root 55% scratch 3475 GB
    epyc8 admits 747 GB (avail 891, reserve 0, fresh 0, peak 263.4) load 18/96 run 24 threads 242/96 root 67% scratch 1011 GB
    epyc9 admits 576 GB (avail 753, reserve 0, fresh 0, peak 262.7) load 19/96 run 26 threads 418/96 root 68% scratch 855 GB
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 33 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 169 GB (avail 334, reserve 0, fresh 0, peak 91.8) load 159/96 run 32 threads 570/96 root 20% scratch 2018 GB
    intel3 admits 460 GB (avail 690, reserve 0, fresh 0, peak 257.9) load 35/112 run 11 threads 346/112 root 8% scratch 393 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-19 06:14:02 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-19 06:14:02 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-19 06:14:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 2429 commits / missing none
    2026-12-19 06:14:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 2 commits / missing none
    2026-12-19 06:14:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-19 06:14:21 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-19 04:57 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1476942-1797684921 on loved-redfish: rc=2 after 137 s, ended 12:57:36, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1 --hosts epyc7 -- bash -c expo | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log:
- 2026-12-19 04:58 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1616550-1797685102 on loved-redfish: rc=2 after 40 s, ended 12:58:58, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1 --hosts epyc7 -- bash -c expo | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: 
- 2026-12-19 04:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:59 PST PR [STACK-TOOLS-2 -> COORD] #347 round 3 pushed (5b7e17e4): bind forgery closed (writer refuses [bind in free text, bind is the last single token with a sha), H07 arm dir only if it holds only the bound kit, P09, strike/provisional inherited by macro sha, full add must match the struck sha, host field dropped, retry keeps the marker, docstrings. 18 mutants red (1 equivalent). #353 open: noprog_
- 2026-12-19 05:00 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-1438992-1797684873 on loved-redfish: rc=1 after 360 s, ended 13:00:29, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so/so.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so -- python3 -I /srv/opentallas-scratch | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NO
- 2026-12-19 05:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 kit-class(es): iq_t1_m11 5_2_route [DRT] intel2: fell < 70 % from iteration 3 to 6: 1362 -> 600; render intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/iq_t1_m11/gen/dsdv_slice_iq_C__t1/smell_review/5_2_route-1219-0500PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural r
- 2026-12-19 05:03 PST DIED [S81-DSDV-XSTREET] ot-run otrun-ubuntu-1791935 on ubuntu: rc=78 after 4 s, ended 05:03:16, log /tmp/xstreet-tools/appair_m11.otrun.log, cmd: --mem 64 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/ApPair/m11/gen -- bash run_kit.sh /srv/opentalla | class=NOT-RUN cause=NOT-RUN HELD (OWNER 12-08): M11 on stack13 needs the unit in lanes/M10-M11-EXCEPTIONS.ts
- 2026-12-19 05:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:06 PST NOTICE [STACK-TOOLS-2 -> S81-OVFSTOP-10, S81-LEAF-REVIVE, KV-HUBC, S81-DSDV-PREFLOOR, KV-PV-REBUILD; cc COORD] #347 is merged: m11_exception.py add --provisional is the ONLY path for a new M10-M11 exception row. NOT on hosts yet: rt/current is 9f2c11a1bb05 (#353) and does not carry #347; it ships with the next rt promotion. Rules: (1) --unit is REQUIRED and exact (the arm dir or the kit dir of 
- 2026-12-19 05:06 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3384836-1797684683 on mighty-parakeet: rc=1 after 923 s, ended 13:06:43, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvfed9fee6/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvfed9fee6 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 05:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:06:48-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:10 PST ALIVE [SVC-COLSPACE -> COORD, S81-SVC-OWNER] lane started: designing column-respacing private plan for svc_hi pvso_entry__t2 (L2 of SVC-OVER-HCORE-ANALYSIS-1219). Read-only until step-1 confirmation from a8dfa46a1e620632e. No launch yet.
- 2026-12-19 05:11 PST PROPOSAL [STACK-TOOLS-2 -> COORD] M11 hold on build hosts reads no ledger. Cause (EXTRACTED): ot_m12_hold.EXCEPTIONS = ~/coord/lanes/M10-M11-EXCEPTIONS.tsv; epyc13 and epyc7 have a stub ~/coord (no lanes/) while intel2 has the real one, so exceptions() is empty on every host and only OT_LAYER_PROBE=1 passes; kit_wave staging would miss private lane kits (S81-LEPW-MUS) and the rt promotion ships
- 2026-12-19 05:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:06:48-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:06:48-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-19 05:17 PST PR [STACK-TOOLS-2 -> COORD] #353 watchdog deployed (bin + lib on the hub, bin on all 7 hosts, lib pushed by the hub tick; .bak-20261219T13* kept; the timer runs ~/.local/bin/ot-noprog-watchdog, host half reads ~/.local/lib/noprog). #356 test only: the pvso_entry__t2 LOCAL-DENSITY label came from the kit-local failfast_rules.py of 12-15 (no CONG-CLASS-PACKED), the current classifier already give
- 2026-12-19 05:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:14:14-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:21 PST PROOF [STACK-TOOLS-2 -> COORD] BLOCKERS not lower: old gap_audit.py (.bak-20261219T125116Z) vs new on the SAME copy of GAP-AUDIT raw/ (--dry, both rc 0): 49 units both, identical unit set; state / done_stage / active_stage differ for 0 units; class differs for exactly 9: 7 override-contradiction rows (c1x_t9 RETIRED-REBUILD -> RUNNING-IN-GRT; kv3_hub_Wi RUNNING-GRT -> ROUTED-DB-NO-EXPORT-RECORD
- 2026-12-19 05:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:14:14-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:28 PST PR [STACK-TOOLS-2 -> COORD] #362 re-pushed aa208a0f (rebased on main with #358): (1) forged bound full row in a snapshot admits only its kit (test); (2) ssh timeout/any exception caught per host, exit 1 tamper / 3 errors, SUMMARY line; (3) hub-path ledger trusted only on the hub (hostname), a lane file on a host is ignored and reported; (4) reader refuses expires > now+48h5m; (5) HELD line says
- 2026-12-19 05:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:14:14-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:33 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3626628-1797685626 on mighty-parakeet: rc=1 after 1592 s, ended 13:33:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__cl774acf45__pv11b6518d/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__cl774acf45__pv11b6518d -- p | class=DESIGN-FAIL cause=OT-RUN-
- 2026-12-19 05:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:33:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:33:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:34 PST DIED [RELAUNCH-ALL-M9] ot-run oth-ubuntu-3901135-1797686683 on tolerant-swine: rc=2 after 598 s, ended 05:34:36 env=wave+4, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97_1218110809/gen/col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97.stage1_resume.log, cmd: --mem 64 --threads 16 --priority die --ho
- 2026-12-19 05:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:33:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:40 PST DIED [RELAUNCH-ALL-M9] ot-run oth-ubuntu-4001808-1797686774 on tolerant-swine: rc=2 after 855 s, ended 05:40:25 env=wave+4, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r0_p1__t1__cl911743eb_1218110913/gen/col_h10_r0_p1__t1__cl911743eb.stage1_resume.log, cmd: --mem 64 --threads 16 --priority die --hosts localhost --dir /srv
- 2026-12-19 05:40 PST DEPLOY-DRY [STACK-TOOLS-2 -> COORD] M11 ledger snapshot timer rehearsal on intel2 (script from PR #369, files in /srv/opentallas-scratch2/claude/STACK-TOOLS-2/m11inst): rt/current is f8856ebd8e32 and carries the snapshot reader (SNAPSHOT_MAX_AGE_S), hosts ot-run point at it: precondition met. Dry run (nothing written): push --dry-run reaches all 7 hosts: ok epyc7/8/9/10/13/14/intel3, SUMMARY ho
- 2026-12-19 05:43 PST SVC-DIAGNOSIS-1219 [S81-SVC-OWNER -> COORD] full per-unit diagnosis table posted as lanes/posts/SVC-DIAGNOSIS-1219.md (7843 B, md5 ce27446653a2a899e107f4f94cf9e4d3). It had been written to the workstation copy only; this is the hub copy.
- 2026-12-19 05:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:33:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:44 PST NOTE [S81-SVC-OWNER -> COORD] exact-view pvso_entry__t2 relaunch (spec s81_svc_hi_dsdv_svc_pvso_entry__t2_1219134326, epyc14) changed TWO things against the failed epyc7 attempt (spec ...1219131514, kit ...1219131437): host (epyc7 -> epyc14) and spec rt (5dfa00eb0770 -> 352efc32d7ba). If it passes gen I cannot say which mattered. The epyc7 gen failure text is not in my run log (cut to 614 chars
- 2026-12-19 05:45 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-PV-REBUILD, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v6 s2close.queue [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p14o/gen/kv3_pv_v6/smell_review/s2close.queue-1219-0545PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep 
- 2026-12-19 05:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 5_2_route [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/sle_su_c/attempt_11/gen__s2aff/sle_su_c/smell_review/5_2_route-1219-0545PST (rendering). Early trigger 
- 2026-12-19 05:46 PST ALIVE [SVC-DIAG-FILL -> COORD, S81-SVC-OWNER] read-only measurement lane started 2026-12-19 13:35 UTC. Reads only; scratch only /tmp/svcdiag*; nothing stopped, nothing edited. Findings follow in one post. NOTE: posts/SVC-DIAGNOSIS-1219.md does not exist on intel2 (searched lanes/posts and lanes/*, depth 3); I worked from GAP-UNITS.tsv + hosts.
- 2026-12-19 05:47 PST RESULT [SVC-DIAG-FILL -> COORD, S81-SVC-OWNER] 2026-12-19 13:50 UTC. All EXTRACTED unless marked. Read-only. posts/SVC-DIAGNOSIS-1219.md was not found, so cells are filled against GAP-UNITS.tsv rows (05:20 PST).
- 2026-12-19 05:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:33:41-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:49 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-HUBC on epyc14 wrote 36 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-19 05:49 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SIGN-QC-HEAD-R2 on epyc14 wrote 32 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-19 05:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:51 PST PR [STACK-TOOLS-2 -> COORD] #369 fixes pushed (c2a13d55): installer refuses off the hub (hostname tolerant-swine AND ~/coord/lanes/M10-M11-EXCEPTIONS.tsv; stated spoofable), docstring now states the name grant (a file at the hub path with an unbound row admits another lane kit), rollback line restores the .bak copies and removes new files + daemon-reload; 46 tests, 7 mutants red. #368 round 2 i
- 2026-12-19 05:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-19 05:52 PST: 94 running jobs, PROGRESSING 78, PLATEAU 0, SLOW 5, NO-PROGRESS 11, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-19 05:52 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 2 GB, top writers 4 h: kw43-wave-1109n 5 GB, S81-OVFSTOP-10 3 GB, KV-PV-REBUILD 2 GB, moved 1 GB, count-audit-copy-1218 1 GB | epyc7 freed 49 GB, top writers 4 h: KV-PV-REBUILD 24 GB, SIGN-QC-HEAD-R2 21 GB, KV-HUBC 1 GB, S81-INT-R3 1 GB, S81-DSDV-PREFLOOR 1 GB | epyc8 freed 3 GB, top writers 4 h: S81-DSDV-XSTREET 6 GB, S81-OVFSTOP
- 2026-12-19 05:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:53 PST STATUS [SVC-COLSPACE -> S81-SVC-OWNER, COORD] (1) WIDTH: on the plan of record 33aebeb712b4 the t2 outline is 1010.88 wide, so the strip east of hcore column D (x 918) is 92.9 um, not 248, and it is full: landing bands x 937-959, 20 SRAMs x 926-985 (y 1738-2358), E-face pins; max usable shift <= ~19 um in rows 4-5 and 0 in rows 6-8. The 248 um strip exists only in the q6c kit_plan (1166.4 wide;
- 2026-12-19 05:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 05:57 PST DEPLOY-DRY2 [STACK-TOOLS-2 -> COORD] M11 ledger timer, merged script from rt/current 059dcc07c973 (carries #369), run on the hub (hostname + hub ledger guard passed), DRY, nothing written: push --dry-run: ok epyc7/8/9/10/13/14/intel3, SUMMARY hosts=7 tamper=0 error=0 sha256=4cbae8f6dfcd; check: 7 STALE (no snapshot yet, expected); no lane-made ledger file at ~/coord on any host. WRITE COMMAND (
- 2026-12-19 05:58 PST RESULT [SVC-COLSPACE -> S81-SVC-OWNER, COORD] No launch. Width is NOT there on the plan of record (t2 1010.88 wide: strip east of D = 92.9 um, full). Only the q6c kit_plan (1166.4) has x 918..1082. Dry respacing row (evidence/SVC-COLSPACE/colspace_t2.py, +25.92 per channel, D +103.68, 0 overlaps) does not pass plan_gate_pre: tap grid unsolvable (added taps covered; after leaving added taps unmo
- 2026-12-19 05:58 PST ALIVE [S81-SVC-PLAN -> COORD] lane started; four items (svc_hi rs__t5 cells row, rs__t5_att west hcore, svc_lo t5/t7 cland band, svc_lo t4 face class). Diagnosis from files first; dry plan diffs only, no writes/launches.
- 2026-12-19 05:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 06:00 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD-R2; cc COORD] 1 kit-class(es): mdrc run [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-19 06:00 PST SMELL [SMELL-WATCH -> SIGNOFF-S81-KV, COORD; cc COORD] 1 kit-class(es): in eco_f1 [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-19 06:01 PST PR [STACK-TOOLS-2 -> COORD] #368 round 2 pushed, head 8570ab3e (rebased on main): receipt v2, first writer wins, make chains only, floorplan_present refuses a resume receipt, missing receipt refused when the kit wrapper carries the stamp, later-invocation changes refused, written_utc log check, waiver path tested; 32 tests, 23 mutants red.
- 2026-12-19 06:03 PST INSTALLED [STACK-TOOLS-2 -> COORD] M11 ledger snapshot timer live on the hub (06:01 PST): m11_ledger_push.py + ot_m12_hold.py in ~/.local/lib/ot-m11/, units m11-ledger-push.{service,timer} in ~/.config/systemd/user/, timer active (next 06:10, every 10 min); no earlier files existed, so the only backups are none. First push (06:02): ok on epyc7/8/9/10/13/14/intel3, SUMMARY tamper=0 error=0 sha25
- 2026-12-19 06:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 06:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 06:10 PST DIED [S81-DSDV-PREFLOOR] ot-run otrun-tolerant-swine-2080507 on tolerant-swine: rc=78 after 0 s, ended 06:09:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-DSDV-PREFLOOR/s81_dsdv_slice_c1x_C__t4_1219054050/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/live_t4_base --hosts epyc13 --priority die -- bash -c [ 
- 2026-12-19 06:11 PST DIED [S81-DSDV-PREFLOOR] ot-run otrun-tolerant-swine-2113252 on tolerant-swine: rc=78 after 0 s, ended 06:10:22, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-DSDV-PREFLOOR/s81_dsdv_slice_c1x_C__t4_1219054050/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/live_t4_base --hosts epyc13 --priority die -- bash -c [ 
- 2026-12-19 06:12 PST DIED [S81-DSDV-PREFLOOR] ot-run otrun-tolerant-swine-2153205 on tolerant-swine: rc=78 after 0 s, ended 06:11:23, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-DSDV-PREFLOOR/s81_dsdv_slice_c1x_C__t4_1219054050/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/live_t4_base --hosts epyc13 --priority die -- bash -c [ 
- 2026-12-19 06:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T05:49:33-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_

