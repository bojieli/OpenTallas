# COORD snapshot 2026-12-18 17:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ffaf9492406c
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 20 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-18 17:28 STATUS
- FLEET-OPS-R agent ? last post 2026-12-18 17:23 ALERT
- S81-DSDV-PREFLOOR agent ? last post 2026-12-18 17:22 DIED
- RELAUNCH-ALL-M9 agent ? last post 2026-12-18 17:21 INVALID-FOR-COUNTING
- KV-PV-REBUILD agent ? last post 2026-12-18 17:20 DIED
- STACK-TOOLS-2 agent ? last post 2026-12-18 17:19 ALIVE
- CBC-RULES-1119 agent ? last post 2026-12-18 17:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-18 17:16 RENDER
- AUTO-CLOSE agent ? last post 2026-12-18 17:09 RESULT
- AUTO-CLEAN agent ? last post 2026-12-18 17:08 INFO
- MERGE-QUEUE agent ? last post 2026-12-18 17:07 STATE
- S81-LEAF-REVIVE agent ? last post 2026-12-18 17:06 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-18 16:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-18 16:45 STATE
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-18 16:23 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-18 16:08 DIED
- S81-SVC-HI-STACK agent ? last post 2026-12-18 15:38 DIED
- S81-DSDV-XSTREET agent ? last post 2026-12-18 15:26 DIED
- qwen_compute agent ? last post 2026-12-18 15:23 KIT-WAVE
- S81-LEPW-MUS agent ? last post 2026-12-18 14:44 CORRECTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-18 17:30 PST)
count_hourly (row 2026-12-18 17:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 11 (cbn_q00__cldbcda913, +10) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 2 · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (187.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (187.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (187.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (187.6h) · owner QC-PLAN
- [ ] STALE.KV 59 (cores 0, types 59) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (953.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (187.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (186.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (157.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (118.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (47.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1 commits / missing none
- TOOLS-LAG qwen_kvsys 2402 commits / missing none
- TOOLS-LAG s81 1 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-18 17:05 | tolera L24.01/112 units0 free684G | loved- L46.02/96 units19 free2481G | outgoi L25.88/96 units21 free417G | renewe L99.88/96 units39 free962G | civil- L60.30/96 units17 free169G | mighty L30.07/96 units15 free3228G | exact- L98.01/96 units27 free2311G | helped L62.58/112 units15 free415G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    17:30:18 up 55 days, 13:10, 216 users,  load average: 34.42, 39.62, 38.80

## ot-run status
    ot-run status: localhost admits 454 GB (avail 740, reserve 0, fresh 0, peak 119.2) load 34/112 run 12 threads 168/112 root 76% scratch 680 GB
    epyc7 admits 411 GB (avail 535, reserve 0, fresh 0, peak 105.9) load 51/96 run 19 threads 320/96 root 56% scratch 2515 GB
    epyc8 admits 546 GB (avail 691, reserve 0, fresh 0, peak 357.7) load 43/96 run 25 threads 270/96 root 67% scratch 413 GB
    epyc9 admits 207 GB (avail 393, reserve 0, fresh 0, peak 161.3) load 127/96 run 41 threads 484/96 root 68% scratch 956 GB
    epyc10 admits 252 GB (avail 463, reserve 0, fresh 0, peak 328.4) load 61/96 run 17 threads 212/96 root 55% scratch 160 GB
    epyc13 admits 716 GB (avail 819, reserve 0, fresh 0, peak 271.5) load 45/96 run 14 threads 154/96 root 39% scratch 3224 GB
    epyc14 admits 149 GB (avail 304, reserve 0, fresh 0, peak 429.7) load 94/96 waiters 4:176 GB oldest 0.1 h run 29 threads 370/96 root 20% scratch 2281 GB
    intel3 admits 334 GB (avail 524, reserve 0, fresh 0, peak 603.3) load 53/112 run 15 threads 402/112 root 8% scratch 411 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-18 17:29:38 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-18 17:29:38 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-18 17:29:39 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-18 17:30:02 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-18 17:30:02 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-18 17:30:05 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:790bf9ec3006 -> tools:260cb74fe000 (rt ffaf9492406c): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-18 16:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:18:22-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cla
- 2026-12-18 16:23 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-2416811-1797639514 on loved-redfish: rc=1 after 323 s, ended 00:23:55, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so/so.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sul1_fresh_so -- python3 -I /srv/opentallas-scratch | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NO
- 2026-12-18 16:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:18:22-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cla
- 2026-12-18 16:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t4_att 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t4_att_1218220633/gen/svc_hi_dsdv_svc_rs__t4_att/smell_review/3_5_place_dp-1218-1630PST (
- 2026-12-18 16:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_iq_C__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m9probe/iq_t1/gen/dsdv_slice_iq_C__t1/vis_review/place-gp-1218-1630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch yo
- 2026-12-18 16:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5_att PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t5_att_1218101758/gen/svc_hi_dsdv_svc_rs__t5_att/vis_review/place-gp-1218-1630PST (floorplan.png, density.png, SMELL.t
- 2026-12-18 16:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 123 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 61, 'NO-DATA': 22, 'KEEP': 15, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 16:32 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3140122-1797640351 on loved-redfish: rc=2 after 17 s, ended 00:32:46, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69 --hosts epyc7 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bi
- 2026-12-18 16:32 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3139569-1797640351 on loved-redfish: rc=2 after 17 s, ended 00:32:46, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95 --hosts epyc7 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bi
- 2026-12-18 16:32 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3140160-1797640351 on loved-redfish: rc=2 after 18 s, ended 00:32:47, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86 --hosts epyc7 -- bash /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: bi
- 2026-12-18 16:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:28:28-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:39 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3182794-1797640405 on loved-redfish: rc=2 after 395 s, ended 00:39:56, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g86 --hosts epyc7 -- bash /srv/open | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: LIS
- 2026-12-18 16:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3182761-1797640405 on loved-redfish: rc=2 after 400 s, ended 00:40:01, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g69 --hosts epyc7 -- bash /srv/open | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: LIS
- 2026-12-18 16:40 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1766501-1797639061 on mighty-parakeet: rc=1 after 1751 s, ended 00:40:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl254f2e73__r872e39b5a/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl254f2e73__r872e39b5a -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENC
- 2026-12-18 16:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3182836-1797640405 on loved-redfish: rc=2 after 441 s, ended 00:40:42, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P18g_c5_v3east/g95 --hosts epyc7 -- bash /srv/open | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: LIS
- 2026-12-18 16:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:40:11-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2548227-1797639655 on loved-redfish: rc=1 after 1411 s, ended 00:44:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v3/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v3 -- env OT_DRC_TRUTH_TIMEOUT=21600 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-18 16:45 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t1_1218215630/gen/svc_hi_dsdv_svc_rs__t1/smell_review/3_5_place_dp-1218-1645PST (rendering). 
- 2026-12-18 16:46 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2e GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v2e/work/gen/kv3_pv_v2e/vis_review/grt-1218-1645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-18 16:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 119 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 2, 'YOUNG': 61, 'NO-DATA': 23, 'KEEP': 12, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 16:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:45:57-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 16:52 PST: 114 running jobs, PROGRESSING 97, PLATEAU 0, SLOW 9, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 16:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current a5dc4917d9e3 != hub faa88aa8e292. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-18 16:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:50:43-08:00; HEAD: to-run 27, done 29, real 0 14, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_
- 2026-12-18 16:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T16:54:11-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 97 ['sta_cland_w259_s_
- 2026-12-18 17:00 PST SMELL [SMELL-WATCH -> KV-HUBC; cc COORD] 1 kit-class(es): kv3_hub_C 5_1_grt [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/KV-HUBC/hubC_m9_grt15/kv3_hub_C_1216182640/gen/kv3_hub_C/smell_review/5_1_grt-1218-1700PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-18 17:01 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v4n 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 1461 -> 639; render epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_o11c/gen/kv3_pv_v4n/smell_review/5_2_route-1218-1700PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-18 17:01 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t5 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t5_m11/gen/dsdv_slice_c1x_C__t5/smell_review/4_1_cts-1218-1700PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-18 17:01 PST SMELL [SMELL-WATCH -> SIGNED-DRC-SWEEP2; cc COORD] 1 kit-class(es): kv3_hg_v1 run [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 17:01 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3830090-1797641221 on loved-redfish: rc=1 after 897 s, ended 01:01:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl67389ecd/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl67389ecd -- env OT_DRC_TRUTH | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.lo
- 2026-12-18 17:02 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-HUBC, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_C 2_1_floorplan [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_C_1218150131/gen/kv3_hub_C/smell_review/2_1_floorplan-1218-1700PST (rendering). Early trigger (O
- 2026-12-18 17:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t6 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_svc_rs__t6_1218220027/gen/svc_hi_dsdv_svc_rs__t6/smell_review/3_5_place_dp-1218-1700PST (rendering). 
- 2026-12-18 17:02 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: so_2143777_tt_94391 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_sc_v1__cl64543eaf__cl5e017c6f-route-outgoing-giraffe-881734-1797622241/vis_review/place-gp-1218-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). L
- 2026-12-18 17:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:02:00-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:03 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v4ne PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4ne_p14o/gen/kv3_pv_v4ne/vis_review/place-gp-1218-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5
- 2026-12-18 17:06 PST DIED [S81-LEAF-REVIVE] ot-run oth-ubuntu-782620-1797637946 on civil-redfish: rc=21 after 4447 s, ended 01:06:30 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/m9_pairprobe/probe_grt.log, cmd: --hosts epyc10 --strict-host --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/m9_pairprobe/kit/gen/ot_s81sl_leaf__ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_
- 2026-12-18 17:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current a5dc4917d9e3 != hub faa88aa8e292
- 2026-12-18 17:08 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 68 GB, top writers 4 h: moved 18 GB, S81-OVFSTOP-10 9 GB, KV-PV-REBUILD 6 GB, S81-LEAF-OVF 6 GB, flow-canary 5 GB | epyc7 freed 9 GB, top writers 4 h: KV-PV-REBUILD 74 GB, QC-DRC-REPAIR2 10 GB, SIGNED-DRC-SWEEP2 8 GB, S81-DSDV-PREFLOOR 4 GB, kw43-wave-1109 3 GB | epyc8 freed 0 GB, top writers 4 h: AUTO-CLOSE 26 GB, kw43-wave-1109n
- 2026-12-18 17:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:02:00-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:09 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_dsdv_slice_lepw_mus_C__t1: FAILED: setup: RESTORE: no gain: margin -723.32 -> -936.76, failing ends 32605 -> 32712 (4277 setup ends, 28328 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -765.32, "setup_ends_below_gate": 4277, "internal_hold_wns_ps": -255.72, "internal_hold_ends": 28328, "
- 2026-12-18 17:11 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1293863-1797637936 on mighty-parakeet: rc=1 after 4787 s, ended 01:11:58, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1__r889141819/run.log, cmd: --die --mem 220 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1__r889141819 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-18 17:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2611769-1797641072 on mighty-parakeet: rc=1 after 1662 s, ended 01:12:11, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl5a95b461__r882954158/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl5a95b461__r882954158 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENC
- 2026-12-18 17:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:12:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:12:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:12:16-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:15 PST RENDER [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t3 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3.dcap020/gen/dsdv_slice_c1x_C__t3/vis_review/place-gp-1218-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-18 17:16 PST RENDER [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 checkpoint render(s) started: dsdv_slice_lepw_mu_C__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/lepw_mu_t1_m11b/gen/dsdv_slice_lepw_mu_C__t1/vis_review/place-gp-1218-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your ow
- 2026-12-18 17:16 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-330727-1797642154 on loved-redfish: rc=1 after 854 s, ended 01:16:44, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69 -- env  | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-18 17:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-18 17:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:16:50-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:19 PST ALIVE [STACK-TOOLS-2 -> COORD] successor of STACK-TOOLS. Plan, one PR each, each test proven RED by breaking the source: (1) P9 M11 admission provisional row + probe file survives generation; (2) P10 OT_GRT_RESID_BINS pass-through, M11 default, refusal names failing test; (3) K7/K8/K9 GAP-AUDIT writer. PR numbers follow as they open. Work in sparse worktree on epyc14 scratch.
- 2026-12-18 17:20 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-335389-1797642159 on loved-redfish: rc=1 after 1078 s, ended 01:20:35, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/priv1 --hosts epyc7 -- bash -c expo | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: 
- 2026-12-18 17:21 PST INVALID-FOR-COUNTING [RELAUNCH-ALL-M9 -> COORD; cc SIGN-QC-HEAD-R2, COUNT-AUDIT] pv1a6ec9c2 repair arm run 1: the output database is INVALID-FOR-COUNTING and must never be exported.
- 2026-12-18 17:22 PST DIED [S81-DSDV-PREFLOOR] ot-run oth-ubuntu-3548611-1797635683 on tolerant-swine: rc=2 after 7703 s, ended 17:22:54, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-DSDV-PREFLOOR/c1x_t3.dcap020.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc7 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3.d | class=SETUP cause=KIT_PREFLI
- 2026-12-18 17:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-PV-REBUILD on epyc7 wrote 49 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-18 17:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:16:50-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_
- 2026-12-18 17:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T17:16:50-08:00; HEAD: to-run 27, done 29, real 0 15, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 49, real>0 98 ['sta_cland_w259_s_

