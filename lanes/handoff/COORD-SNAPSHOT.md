# COORD snapshot 2026-12-18 16:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 44b1643c9c44
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 16 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-18 15:58 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-18 15:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-18 15:52 STATE
- S81-LEAF-REVIVE agent ? last post 2026-12-18 15:49 DIED
- SMELL-WATCH agent ? last post 2026-12-18 15:46 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-18 15:45 STATE
- S81-SVC-HI-STACK agent ? last post 2026-12-18 15:38 DIED
- S81-DSDV-XSTREET agent ? last post 2026-12-18 15:26 DIED
- qwen_compute agent ? last post 2026-12-18 15:23 KIT-WAVE
- S81-OVFSTOP-10 agent ? last post 2026-12-18 15:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-18 15:17 HOURLY
- S81-DSDV-PREFLOOR agent ? last post 2026-12-18 15:07 DIED
- KV-PV-REBUILD agent ? last post 2026-12-18 14:57 DIED
- S81-LEPW-MUS agent ? last post 2026-12-18 14:44 CORRECTION
- KV-HUBC agent ? last post 2026-12-18 13:34 DIED
- S81-SVC-OWNER agent ? last post 2026-12-18 13:29 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-18 16:00 PST)
count_hourly (row 2026-12-18 15:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (186.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.1h) · owner QC-PLAN
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (951.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (186.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (184.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (156.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (116.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (45.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2382 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 151 taps in 1 types, 0 over 1650 sinks; insertion max 306 ps (p50 272, p90 283), skew max 56 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-18 15:05 | tolera L36.87/112 units0 free714G | loved- L54.71/96 units15 free2569G | outgoi L20.68/96 units20 free37G | renewe L108.26/96 units41 free992G | civil- L44.42/96 units14 free140G | mighty L48.36/96 units18 free468G | exact- L54.15/96 units17 free2388G | helped L49.74/112 units15 free154G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (1 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,67 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  338G  107G  76% /
    16:00:18 up 55 days, 11:40, 212 users,  load average: 40.80, 38.71, 38.60

## ot-run status
    ot-run status: localhost admits 386 GB (avail 729, reserve 0, fresh 0, peak 119.2) load 41/112 run 14 threads 156/112 root 76% scratch 699 GB
    epyc7 admits 381 GB (avail 514, reserve 0, fresh 0, peak 59) load 28/96 run 15 threads 268/96 root 55% scratch 2553 GB
    epyc8 admits 577 GB (avail 722, reserve 0, fresh 0, peak 371.4) load 25/96 run 22 threads 238/96 root 67% scratch 423 GB
    epyc9 admits 249 GB (avail 458, reserve 0, fresh 0, peak 107.9) load 103/96 run 41 threads 468/96 root 68% scratch 984 GB
    epyc10 admits 352 GB (avail 616, reserve 0, fresh 0, peak 364.7) load 40/96 run 17 threads 212/96 root 54% scratch 155 GB
    epyc13 admits 576 GB (avail 694, reserve 0, fresh 0, peak 343.6) load 49/96 run 16 threads 342/96 root 38% scratch 467 GB
    epyc14 admits 259 GB (avail 474, reserve 0, fresh 0, peak 297.4) load 70/96 run 18 threads 392/96 root 20% scratch 2371 GB
    intel3 admits 419 GB (avail 614, reserve 0, fresh 0, peak 465.6) load 46/112 run 14 threads 394/112 root 8% scratch 144 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-18 16:00:15 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 10 famil(ies), 10 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off
    2026-12-18 16:00:15 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-18 16:00:15 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 3 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 4 would-b
    2026-12-18 16:00:15 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-18 16:00:15 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-18 16:00:18 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_hi_dsdv_svc_rs__t3: the last attempt was killed on intel3; gen host epyc8 -> epyc10 (most free memory)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-18 14:38 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-359402-1797602597 on tolerant-swine: rc=21 after 30903 s, ended 14:38:16, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-OVFSTOP-10/pvso_t2_m9_epyc9.otrun.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/pvso_t2_m9  | class=CANCEL cause=OT-RUN-EVIDE
- 2026-12-18 14:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:39 PST DIED [S81-LEAF-REVIVE] ot-run oth-ubuntu-3832482-1797623937 on civil-redfish: rc=21 after 9654 s, ended 22:39:48 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/m11_armI/revive_grt.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/m11_armI/io/ot_s81sl_leaf__t7/kit/gen/ot_s81sl_leaf__t7 --stage / | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_gr
- 2026-12-18 14:40 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3454293-1797626067 on mighty-parakeet: rc=1 after 7548 s, ended 22:40:04, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p4/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p4 -- python3 -I /srv/opentallas- | class=TOOL-TRACEBACK cause=no cause line | evidence=./run
- 2026-12-18 14:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:44 PST CORRECTION [S81-LEPW-MUS / S81-DSDV-XSTREET] the A' / Ca / Cp iteration-10 overflows were CAPPED LOWER BOUNDS: each congestion-10.rpt holds exactly 10,000 H and 10,000 V markers (the report cap), and the logs carry no uncapped GRT-9130 lines. So A' 55,803, Ca 33,828, Cp 105,950 are floors (the OVERFLOW-STOP 'overflow' value is read from the same capped report).
- 2026-12-18 14:45 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 2 kit-class(es): dsdv_slice_kv512_C__t1 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/kv512_t1_m11/gen/dsdv_slice_kv512_C__t1/smell_review/4_1_cts-1218-1445PST (rendering) | dsdv_slice_lepw_mu_C__t1 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratc
- 2026-12-18 14:46 PST SMELL [SMELL-WATCH -> SIGNOFF-S81-KV; cc COORD] 1 kit-class(es): in launch [SILENT] epyc9: log silent 8.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 14:48 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_sc_v1__cl64543eaf__cl5e017c6f STAGE-1 ROUTED (not signed off; timing is stage 2) job 3a3bea0b5782
- 2026-12-18 14:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 14:52 PST: 110 running jobs, PROGRESSING 93, PLATEAU 1, SLOW 8, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 14:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 8f516f6d4f08 != hub ab7918f8cc48. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-18 14:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:55 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-785859-1797626539 on tolerant-swine: rc=21 after 7944 s, ended 14:54:30, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v4ne_1218092051/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4ne_p14/gen/kv3_pv_v4ne --stage /srv/opentallas-scratch2/claud | 
- 2026-12-18 14:57 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-702988-1797633428 on loved-redfish: rc=1 after 1245 s, ended 22:57:49, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft6/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft6 --hosts epyc7 -- bash -c expo | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: 
- 2026-12-18 14:58 PST DIED [S81-DSDV-PREFLOOR] ot-run oth-ubuntu-1467150-1797613737 on tolerant-swine: rc=21 after 21004 s, ended 14:58:48, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-DSDV-PREFLOOR/c1x_t3.m11ex.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc14 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3. | class=CANCEL cause=OT-RUN-EV
- 2026-12-18 14:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 2 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 135 GB free (< 150 GB scratch floor: draining) | svc_hi_dsdv_svc_rs__t6 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 135 GB
- 2026-12-18 15:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-LEAF-REVIVE, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t72 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/m11_armN/io/ot_s81sl_leaf__t72/kit/gen/ot_s81sl_leaf__t72/vis_review/place-gp-1218-1500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render
- 2026-12-18 15:01 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:01 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v3ne PLACE-GP: WNS -391.5 ps, TNS -724, 1 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v3ne/work/gen/kv3_pv_v3ne/vis_review/place-gp-1218-1430PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-18 15:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:07 PST DIED [S81-DSDV-PREFLOOR] ot-run otrun-tolerant-swine-3700124 on tolerant-swine: rc=78 after 0 s, ended 15:07:29, log none, cmd: --mem 24 --threads 2 --hosts epyc13 --strict-host --no-spill --dir /tmp -- bash /tmp/southface.sh /srv/opentallas-scratch2/claude/S81-DSDV-P | class=NOT-RUN cause=NOT-RUN --dir /tmp is under /tmp, a RAM filesystem (its records spend memory and its disk hold reads the t
- 2026-12-18 15:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc8: rt/current 8f516f6d4f08 != hub 44b1643c9c44. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-18 15:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current 8f516f6d4f08 != hub ab7918f8cc48
- 2026-12-18 15:07 PST DIED [S81-DSDV-PREFLOOR] ot-run otrun-tolerant-swine-3713394 on tolerant-swine: rc=78 after 5 s, ended 15:07:52, log none, cmd: --mem 24 --threads 2 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3.m11/southface_12 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3.m11/so
- 2026-12-18 15:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:15 PST SMELL [SMELL-WATCH -> KV-HUBC; cc COORD] 1 kit-class(es): kv3_hub_C 5_1_grt [GRT] epyc14: overflow 1270 at iteration 10 (> 1000 at iteration >= 10); render epyc14:/srv/opentallas-scratch2/claude/KV-HUBC/hubC_m9_grt15/kv3_hub_C_1216182640/gen/kv3_hub_C/smell_review/5_1_grt-1218-1515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the ki
- 2026-12-18 15:16 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): c1x_t3.m11exoff 5_1_grt [GRT] epyc14: overflow 34258 at iteration 10 (> 1000 at iteration >= 10); render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3.m11exoff/gen/dsdv_slice_c1x_C__t3/smell_review/5_1_grt-1218-1515PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-18 15:16 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3ne GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v3ne/work/gen/kv3_pv_v3ne/vis_review/grt-1218-1515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-18 15:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 118 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 56, 'NO-DATA': 24, 'KEEP': 15, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-18 15:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:19 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-2519139-1797607257 on tolerant-swine: rc=2 after 28716 s, ended 15:19:27, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-OVFSTOP-10/iq_t1_m11.otrun.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/iq | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-18 15:23 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q00__cldbcda913 STAGE-1 ROUTED (not signed off; timing is stage 2) job 8304db906da0
- 2026-12-18 15:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:26 PST DIED [S81-DSDV-XSTREET] ot-run oth-ubuntu-4069536-1797618232 on ubuntu: rc=137 after 18170 s, ended 15:26:31, log /tmp/xstreet-tools/t87_resume13.otrun.log, cmd: --mem 160 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/t87fix -- bash t87_resume.sh | class=OOM cause=OT-RUN-EVIDENCE ./route_resume.log: elapsed time = 00:19:35, memory = 70892.34 (MB). | evidence=
- 2026-12-18 15:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:30 PST DIED [S81-LEAF-REVIVE] ot-run oth-ubuntu-3705098-1797623989 on tolerant-swine: rc=21 after 12659 s, ended 15:30:44 env=wave+7, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m11_armC/revive_grt.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m11_armC/io/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8 --stage / | class=CANCEL cause=make: *** [Makefile:585: /
- 2026-12-18 15:30 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): ae_t1_arm 4_1_cts [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t1_arm/gen/dsdv_slice_c1x_C__t1/smell_review/4_1_cts-1218-1530PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-18 15:31 PST SMELL [SMELL-WATCH -> SIGNED-DRC-SWEEP2; cc COORD] 1 kit-class(es): kv3_hg_v1p3 run [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 15:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-LEAF-REVIVE, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t8 5_1_grt [GRT] intel2: overflow 10993 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t8/m11_armC/io/ot_s81sl_leaf__t8/kit/gen/ot_s81sl_leaf__t8/smell_review/5_1_grt-1218-1530PST (rendering). Early trigger (OWNER 04:1x): start the vis
- 2026-12-18 15:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 114 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 55, 'NO-DATA': 20, 'KEEP': 16, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 15:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:38 PST DIED [S81-SVC-HI-STACK] ot-run oth-ubuntu-1274764-1797604600 on tolerant-swine: rc=21 after 32483 s, ended 15:37:56, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-HI-STACK/s81_svc_hi_dsdv_svc_pvso_entry__t1_1216180101/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SV
- 2026-12-18 15:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:45 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wi 5_1_grt [GRT] epyc7: overflow 1010 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1218055538/gen/kv3_hub_Wi/smell_review/5_1_grt-1218-1545PST (r
- 2026-12-18 15:46 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3n GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v3n/work/gen/kv3_pv_v3n/vis_review/grt-1218-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-18 15:46 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v6 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p14o/gen/kv3_pv_v6/vis_review/place-gp-1218-1545PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-18 15:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 112 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 4, 'YOUNG': 56, 'NO-DATA': 17, 'KEEP': 16, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 15:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T14:37:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:49 PST DIED [S81-LEAF-REVIVE] ot-run oth-ubuntu-3705133-1797623989 on tolerant-swine: rc=21 after 13761 s, ended 15:49:06 env=wave+6, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/m11_armN/revive_grt.log, cmd: --mem 96 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/m11_armN/io/ot_s81sl_leaf__t72/kit/gen/ot_s81sl_leaf__t72 --stag | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt
- 2026-12-18 15:49 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2493957-1797632284 on mighty-parakeet: rc=1 after 5499 s, ended 23:49:38, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r81da466fe/run.log, cmd: --die --mem 320 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r81da466fe -- python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run
- 2026-12-18 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 15:52 PST: 103 running jobs, PROGRESSING 85, PLATEAU 0, SLOW 10, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 15:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8: rt/current 8f516f6d4f08 != hub 44b1643c9c44
- 2026-12-18 15:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 15:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T15:49:43-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla

