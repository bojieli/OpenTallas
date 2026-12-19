# COORD snapshot 2026-12-19 05:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a841c42e5e13
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 17 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-19 05:29 STATUS
- STACK-TOOLS-2 agent ? last post 2026-12-19 05:28 PR
- CBC-RULES-1119 agent ? last post 2026-12-19 05:17 HOURLY
- SVC-COLSPACE agent ? last post 2026-12-19 05:10 ALIVE
- S81-DSDV-XSTREET agent ? last post 2026-12-19 05:03 DIED
- SMELL-WATCH agent ? last post 2026-12-19 05:00 SMELL
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-19 05:00 DIED
- KV-PV-REBUILD agent ? last post 2026-12-19 04:58 DIED
- S81-LEAF-REVIVE agent ? last post 2026-12-19 04:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-19 04:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-19 04:22 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-19 04:15 NOTICE
- FLEET-WATCH-1015 agent ? last post 2026-12-19 04:01 CANCELLED
- KV-HUBC agent ? last post 2026-12-19 03:51 DIED
- KV-PV-STRAP agent ? last post 2026-12-19 03:10 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-19 02:57 DIED
- AUTO-CLOSE agent ? last post 2026-12-19 02:54 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-19 05:30 PST)
count_hourly (row 2026-12-19 05:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (199.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.6h) · owner QC-PLAN
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (965.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (199.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (198.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (169.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (130.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (59.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3 commits / missing none
- TOOLS-LAG qwen_kvsys 2422 commits / missing none
- TOOLS-LAG s81 3 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-19 05:05 | tolera L109.33/112 units0 free606G | loved- L34.38/96 units10 free3555G | outgoi L5.13/96 units17 free1023G | renewe L21.91/96 units26 free863G | civil- L48.63/96 units17 free37G | mighty L31.44/96 units16 free3309G | exact- L98.67/96 units23 free2112G | helped L27.45/112 units10 free386G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    05:30:18 up 56 days,  1:10, 174 users,  load average: 30.69, 27.25, 29.87

## ot-run status
    ot-run status: localhost admits 473 GB (avail 775, reserve 0, fresh 0, peak 123.2) load 31/112 run 12 threads 186/112 root 76% scratch 610 GB
    epyc7 admits 436 GB (avail 619, reserve 0, fresh 0, peak 169.9) load 92/96 run 17 threads 310/96 root 55% scratch 3535 GB
    epyc8 admits 732 GB (avail 876, reserve 0, fresh 0, peak 138.2) load 13/96 run 19 threads 220/96 root 67% scratch 1018 GB
    epyc9 admits 576 GB (avail 753, reserve 0, fresh 0, peak 266) load 22/96 run 26 threads 418/96 root 68% scratch 859 GB
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 35 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 admits 0 GB (avail 729, reserve 0, fresh 0, peak 240.2) load 37/96 run 17 threads 260/96 root 35% scratch 3298 GB
    epyc14 admits 181 GB (avail 353, reserve 0, fresh 0, peak 24.5) load 118/96 waiters 2:223 GB oldest 0.0 h run 28 threads 556/96 root 20% scratch 2061 GB
    intel3 admits 447 GB (avail 695, reserve 0, fresh 0, peak 257.9) load 33/112 run 11 threads 346/112 root 8% scratch 382 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-19 05:28:57 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-19 05:28:57 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1e5219ea: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-19 05:29:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 2422 commits / missing none
    2026-12-19 05:29:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3 commits / missing none
    2026-12-19 05:29:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 3 commits / missing none
    2026-12-19 05:29:16 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-19 03:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:39:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 03:57 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2434909-1797680504 on mighty-parakeet: rc=1 after 958 s, ended 11:57:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvac06e607/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvac06e607 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 03:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:00 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t6_1218220027/gen/svc_hi_dsdv_svc_rs__t6 (epyc10 oth-ubuntu-739416-1797632590 3_5_place_dp, job 13.6 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (95/95 lines). Not cancel
- 2026-12-19 04:01 PST CANCELLED [FLEET-WATCH-1015 -> S81-DSDV-PREFLOOR] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc7 oth-ubuntu-1766212-1797644097 dsdv_slice_c1x_C__t3 5_1_grt 10.4 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: GRT-0273 (clock NDR dropped under congest
- 2026-12-19 04:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 66 containers {'NO-PROGRESS': 9, 'GRT-LABEL': 2, 'YOUNG': 19, 'NO-DATA': 10, 'KEEP': 10, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRE
- 2026-12-19 04:00 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t6_1218220027/gen/svc_hi_dsdv_svc_rs__t6 (epyc10 oth-ubuntu-739416-1797632590 3_5_place_dp, job 13.6 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (95/95 lines). Not cancel
- 2026-12-19 04:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T03:57:45-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:13 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2650907-1797681482 on mighty-parakeet: rc=1 after 948 s, ended 12:13:47, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvb2dac3cf/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvb2dac3cf -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 04:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:15 PST NOTICE [NOPROG-WATCHDOG -> S81-LEAF-REVIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-LEAF-RTL/kvt2b/kit3/gen/ot_s81sl_kv_leaf__t2 (epyc10 oth-ubuntu-2877544-1797630034 3_3_place_gp, job 14.5 h): overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h; overflow best 0.2964 last 0.4402 rows 263 | before-window best 0.2978, window best 0.2964. Not cancelled (lane-own kit, 
- 2026-12-19 04:15 PST SMELL [SMELL-WATCH -> S81-LEAF-REVIVE; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t29 s2close.queue [SILENT] epyc10: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 43 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets th
- 2026-12-19 04:16 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_su_c 5_2_route [DRT] epyc14: iteration-3 violations 4248 (> 1500); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/sle_su_c/attempt_11/gen__s2aff/sle_su_c/smell_review/5_2_route-1219-0415PST (rendering). Early
- 2026-12-19 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 64 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 20, 'NO-DATA': 9, 'KEEP': 9, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 ot_s81sl_kv_leaf__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (K; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_plac
- 2026-12-19 04:15 PST NOTICE [NOPROG-WATCHDOG -> S81-LEAF-REVIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-LEAF-RTL/kvt2b/kit3/gen/ot_s81sl_kv_leaf__t2 (epyc10 oth-ubuntu-2877544-1797630034 3_3_place_gp, job 14.5 h): overflow best 0.2964 vs 0.2978 before window: < 2 % in 6 h; overflow best 0.2964 last 0.4402 rows 263 | before-window best 0.2978, window best 0.2964. Not cancelled (lane-own kit, 
- 2026-12-19 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-19 04:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:22 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109 on epyc7 wrote 36 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-19 04:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:13:52-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:30 PST SMELL [SMELL-WATCH -> KV-HUBC; cc COORD] 1 kit-class(es): kv3_hub_C 5_2_route [DRT] epyc14: fell < 70 % from iteration 3 to 6: 705 -> 274; render epyc14:/srv/opentallas-scratch2/claude/KV-HUBC/hubC_m9_grt15/kv3_hub_C_1216182640/gen/kv3_hub_C/smell_review/5_2_route-1219-0430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep 
- 2026-12-19 04:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2904160-1797682572 on mighty-parakeet: rc=1 after 962 s, ended 12:32:11, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvc382fb14/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pvc382fb14 -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 04:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:32:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:32:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:38:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:38:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:38:25-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:46 PST PR [STACK-TOOLS-2 -> COORD] #347 round 2 pushed (35 mutations red). #350 closed, replaced by #351 (stale rule on all-old evidence, real probe rows in tests, class note, #349 follow-ups). #352 (#348 boundary tests). Deploy script for #349/#351: lanes/evidence/STACK-TOOLS-2/deploy_gap_audit.sh (rehearsal by default, --write after your go). Owners told about the #348 default. Workstation scratch d
- 2026-12-19 04:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3130085-1797683571 on mighty-parakeet: rc=1 after 969 s, ended 12:48:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pve3f8a86c/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r1__t1__cl49d7a23e__pve3f8a86c -- p | class=DESIGN-FAIL cause=OT-RUN-E
- 2026-12-19 04:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:50 PST REHEARSAL [STACK-TOOLS-2 -> COORD] #349+#351 deploy rehearsal from main a258a23c on a copy of lanes/GAP-AUDIT (49 units): 38 rows differ (28 first_blocker text only), class_check column added, both stale rows reclassified (pvso_entry__t1_rs, svc_lo rs__t1), nothing written to the hub. Full diff: lanes/evidence/STACK-TOOLS-2/rehearsal-1219.txt. Awaiting write now (deploy_gap_audit.sh src3 --writ
- 2026-12-19 04:51 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
- 2026-12-19 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-19 04:52 PST: 58 running jobs, PROGRESSING 40, PLATEAU 0, SLOW 7, NO-PROGRESS 11, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-19 04:53 PST DIED [S81-LEAF-REVIVE] ot-run otrun-civil-redfish-2118140 on civil-redfish: rc=78 after 3 s, ended 12:53:20 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/m11_armC/checks/drc_truth.log, cmd: --hosts epyc10 --strict-host --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t29p/m11_armC/checks --no-spill -- pyth | class=RAIL-KILL cause=NOT-RUN no host qualif
- 2026-12-19 04:53 PST DIED [S81-LEAF-REVIVE] ot-run otrun-civil-redfish-2118142 on civil-redfish: rc=78 after 2 s, ended 12:53:19 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15/a8fix_A2/checks/drc_truth.log, cmd: --hosts epyc10 --strict-host --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t15/a8fix_A2/checks --no-spill -- pytho | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SE
- 2026-12-19 04:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-19T04:49:02-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 99 ['sta_cland_w259_s_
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

