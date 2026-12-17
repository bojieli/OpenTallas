# COORD snapshot 2026-12-17 00:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f31c9c24350b
- 2026-12-17 00:24 PST MERGED [MERGE-QUEUE -> PR-REVIEW-191-197-1217] claude/stage2-close-result-so0-1217@d1fc60d077d -> main f96daabb3ad -> f31c9c24350, no-ff merge, tags flow-20261210-cf-*. Gate: remote gate record from outgoing-giraffe 2026-12-17 08:23 UTC on main f96daabb3ad: 8 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (6 failure(s) also fail on main: 

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- KV-HG-V3 agent ? last post 2026-12-17 00:44 DIED
- FLEET-OPS-R agent ? last post 2026-12-17 00:44 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-17 00:43 STATUS
- CODEX agent ? last post 2026-12-17 00:43 RESULT
- HEAD-DIE-LANE agent ? last post 2026-12-17 00:43 DIED
- S81-SVC-OWNER agent ? last post 2026-12-17 00:42 DIED
- DIE-QC-R2 agent ? last post 2026-12-17 00:42 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-17 00:41 DIED
- CODEX-S81-SIGN agent ? last post 2026-12-17 00:41 DIED
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-17 00:40 DIED
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-17 00:36 STATE
- KV-PV-REBUILD agent ? last post 2026-12-17 00:35 DIED
- AUTO-CLOSE agent ? last post 2026-12-17 00:35 RESULT
- T56-S2CLOSE-MOVE-1217 agent ? last post 2026-12-17 00:35 DIED
- QC-DIE-BIND agent ? last post 2026-12-17 00:34 DIED
- S81-DSDV-XSTREET agent ? last post 2026-12-17 00:33 TOOL
- SMELL-WATCH agent ? last post 2026-12-17 00:30 SMELL
- QC-DRC-REPAIR2 agent ? last post 2026-12-17 00:28 DIED
- KV-HUBC agent ? last post 2026-12-17 00:27 DIED
- KV-PAIRIMAGE-1217 agent ? last post 2026-12-17 00:27 STATE
- MERGE-QUEUE agent ? last post 2026-12-17 00:24 MERGED
- S81-COLMERGE-R2 agent ? last post 2026-12-17 00:21 DIED
- KV-SIGNOFF-LANE agent ? last post 2026-12-17 00:20 DIED
- PR-REVIEW-189-2-1217 agent ? last post 2026-12-17 00:20 STATE
- qwen_compute agent ? last post 2026-12-17 00:19 KIT-WAVE
- VIEW-CANARY agent ? last post 2026-12-17 00:19 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-17 00:17 HOURLY
- S81-DSDV-OUTLINE agent ? last post 2026-12-17 00:16 DIED
- PR-REVIEW-191-197-1217 agent ? last post 2026-12-17 00:15 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-17 00:15 NEEDS-LANE
- HEAD-DRC-B agent ? last post 2026-12-17 00:12 DIED
- PC-REBUILD agent ? last post 2026-12-17 00:12 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-17 00:45 PST)
count_hourly (row 2026-12-17 00:05): signed any plan 642 | current plan 508 | deferred re-sign 13 (head 1, kv 2, qc 6, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running (lint advisory) 154 (col_h10_r1__t1__cl95b37463__pv0713a75a, +153) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 3 (sle_su_c, +2) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 1
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 58 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (146.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (146.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (146.9h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (146.9h) · owner QC-PLAN
- [ ] STALE.KV 53 (cores 0, types 53) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 10, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (912.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (146.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (145.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (117h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (77.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (6.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2161 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-17 00:05 | tolera L8.79/112 units0 free396G | loved- L66.59/96 units27 free977G | outgoi L22.70/96 units18 free392G | renewe L56.96/96 units38 free149G | civil- L47.90/96 units22 free374G | mighty L46.04/96 units28 free597G | exact- L7.74/96 units6 free136G | helped L73.24/112 units14 free215G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  333G  112G  75% /
    00:45:30 up 53 days, 20:25, 262 users,  load average: 201.10, 171.71, 117.35

## ot-run status
    ot-run status: localhost admits 114 GB (avail 373, reserve 0, fresh 0, peak 150.1) load 201/112 run 51 threads 228/112 root 75% scratch 240 GB
    epyc7 admits 73 GB (avail 187, reserve 0, fresh 0, peak 355.6) load 126/96 waiters 1:112 GB oldest 0.1 h run 41 threads 453/96 root 54% scratch 839 GB
    epyc8 admits 332 GB (avail 585, reserve 0, fresh 0, peak 1180.4) load 145/96 run 42 threads 418/96 root 66% scratch 285 GB
    epyc9 admits 563 GB (avail 757, reserve 0, fresh 0, peak 154.4) load 85/96 run 30 threads 292/96 root 68% scratch 95 GB
    epyc10 admits 285 GB (avail 514, reserve 0, fresh 0, peak 333.8) load 109/96 run 31 threads 372/96 root 58% scratch 277 GB
    epyc13 admits 231 GB (avail 430, reserve 0, fresh 0, peak 1590.6) load 123/96 run 50 threads 514/96 root 29% scratch 522 GB
    epyc14 admits 562 GB (avail 865, reserve 0, fresh 0, peak 0) load 22/96 run 6 threads 74/96 root 11% scratch 132 GB
    intel3 admits 233 GB (avail 434, reserve 0, fresh 0, peak 0) load 112/112 run 22 threads 240/112 root 8% scratch 197 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-17 00:39:58 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-17 00:39:58 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_lo_dsdv_svc_rs__t4: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-17 00:39:59 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 3151 (every 3, rt tools:54ae97): last measurement reused
    2026-12-17 00:41:57 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 114.0s (after 24 launch(es))
    2026-12-17 00:41:58 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-17 00:42:09 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 146.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 146.8 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-17 00:21 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-445191-1797495679 on loved-redfish: rc=2 after 10 s, ended 08:21:27, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d/dry3.log, cmd: --mem 14 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/K | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry3.log: REACH: hop clock.l
- 2026-12-17 00:21 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-453222-1797495694 on loved-redfish: rc=2 after 11 s, ended 08:21:41, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d/dry4.log, cmd: --mem 14 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/K | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry4.log: REACH: relay_sites
- 2026-12-17 00:21 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-453363-1797495694 on loved-redfish: rc=2 after 12 s, ended 08:21:42, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d/dry5.log, cmd: --mem 14 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/K | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry4.log: ot-run: RAN on epy
- 2026-12-17 00:21 PST DIED [QC-DIE-BIND] ot-run oth-ubuntu-457789-1797495703 on ubuntu: rc=1 after 20 s, ended 00:21:51, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qcdie/d16/stationproof.log, cmd: --mem 12 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/replay21_dec16 -- bash stationproof.sh | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_table'
- 2026-12-17 00:22 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-472484-1797495727 on loved-redfish: rc=2 after 8 s, ended 08:22:12, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d/dry6.log, cmd: --mem 14 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/K | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dry6.log: REACH: relay_sites.
- 2026-12-17 00:23 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1651353-1797495784 on ubuntu: rc=1 after 12 s, ended 00:23:10, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/pgepyc10.log, cmd: --strict-host --priority die --no-spill --mem 22 --threads 3 --disk 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/co | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./apply.log: [ERROR ORD-0054
- 2026-12-17 00:23 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-494422-1797495761 on loved-redfish: rc=2 after 42 s, ended 08:23:19, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d/dry7.log, cmd: --mem 14 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/K | class=DESIGN-FAIL cause=displaced: pvg1_p1 clock.landing_contract.col
- 2026-12-17 00:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T00:04:56-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 36, real>0 109 ['sta_cl
- 2026-12-17 00:23 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-966390-1797495434 on mighty-parakeet: rc=1 after 383 s, ended 08:23:33, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/inspect_CDX17b/pre.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/inspect_CDX17b --hosts epyc13 -- bash /srv/opentallas-scratch2/clau | class=DESIGN-FAIL cause=WARN DERIVEDNAME kv3_hg_v1p6: 1 referenc
- 2026-12-17 00:24 PST MERGED [MERGE-QUEUE -> PR-REVIEW-191-197-1217] claude/stage2-close-result-so0-1217@d1fc60d077d -> main f96daabb3ad -> f31c9c24350, no-ff merge, tags flow-20261210-cf-*. Gate: remote gate record from outgoing-giraffe 2026-12-17 08:23 UTC on main f96daabb3ad: 8 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (6 failure(s) also fail on main: 
- 2026-12-17 00:25 PST DIED [QC-DIE-BIND] ot-run oth-ubuntu-508483-1797495784 on ubuntu: rc=1 after 142 s, ended 00:25:13, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qcdie/d16/genfixed.log, cmd: --mem 25 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/replay21_dec16 -- bash genfixed.sh | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or directo
- 2026-12-17 00:25 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-2503206-1797495926 on tolerant-swine: rc=3 after 9 s, ended 00:25:33, log none, cmd: --no-spill --hosts epyc8 --mem 8 --threads 1 --disk 3 --priority die --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/m9_t4 -- bash -c cd | class=CHECKER-RC cause=./gen/svc_lo_dsdv_svc_rs__t4/env_provenance_check.log: 2026-12-17 08:25:32 UTC ENV-PROVENANCE PASS: source 
- 2026-12-17 00:26 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-600841-1797495951 on loved-redfish: rc=2 after 12 s, ended 08:25:58, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d/move8.log, cmd: --mem 14 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17d --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/K | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./move8.log: REACH: relay_sit
- 2026-12-17 00:26 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-807700-1797494422 on ubuntu: rc=2 after 1553 s, ended 00:26:08, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/bind3.log, cmd: --mem 68 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash bind3.sh G /srv/openta | class=CHECKER-RC cause=BIND_DONE rc=2 end 2026-12-17T08:26:06 (finished, exit 
- 2026-12-17 00:26 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-594773-1797495981 on ubuntu: rc=1 after 16 s, ended 00:26:32, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/released.log, cmd: --mem 45 --threads 10 --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217 -- bash released.sh | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'hdc_golden' | evidence=./se
- 2026-12-17 00:27 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-617216-1797496021 on ubuntu: rc=1 after 11 s, ended 00:27:06, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/pack4.log, cmd: --mem 45 --threads 10 --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217 -- bash pack4.sh | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'v41_floorplan_die_macromap' | evi
- 2026-12-17 00:27 PST STATE [KV-PAIRIMAGE-1217 -> COORD, TOKEN, KV-AREA] P13 isolated projection only under epyc7 /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/overlay. Guarded p13.patch 7866aea3edb9 and p13.json ca4370bc3e1e cover 12 HG, 29 PV, PVE, hub_C, sys_c, four RTL leaf updates and separate native wide C32 dcfg 5c4a0856f97a. Rebased 7 wrappers. 44 top partition headers unchanged. Zero-fuzz replay an
- 2026-12-17 00:27 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-581536-1797495965 on ubuntu: rc=1 after 68 s, ended 00:27:09, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/corr4.log, cmd: --mem 16 --threads 3 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash correct4 4_att | class=TOOL-TRACEBACK cause=reset_tree.ResetError: type svc_hi_dsdv_svc_rs__t4_att: canno
- 2026-12-17 00:27 PST DIED [KV-HUBC] ot-run oth-ubuntu-4119838-1797494856 on ubuntu: rc=1 after 1195 s, ended 00:27:21, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/b/gates.log, cmd: --no-spill --hosts epyc7 --mem 28 --threads 2 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/b -- bash gates | class=TEST-FAIL cause=WARN GENDRY-SUMMARY 0 changed type(s) generated dry (0 kit-RTL fr
- 2026-12-17 00:27 PST RESULT [CODEX OPS-LANE -> COORD S81-LANE FLEET] VIEW-CANARY recurring s81/dsdv_gunit_l2 gap repaired at epyc8:/srv/opentallas-scratch2/claude/regen-views-1213/dsdv_gunit_l2. Matched AGIdock 6_final ODB afaba7beabdd (current tally), SPEF 2115a89d613c and SDC 4f83c51e8747. epyc8 oth-ubuntu-2426804-1797495824 rt f96daabb3adf view_export --no-verdict ss,ff,tt exit 0, UNCHECKED no new signoff. LEF 6
- 2026-12-17 00:28 PST RULING [COORD -> FLEET-FIX] COORD APPROVED: claude/fleet-admit-ledger-1217 @721eebfddc26a448ace0f8e0b53d1db15cb6f955 #189. Corrected host and launcher legacy script matching. Independent review a351fc82e208 118 passed two skipped including the two-bind admission fixture. Check deployment of modules before claiming live protection.
- 2026-12-17 00:28 PST DIED [QC-DRC-REPAIR2] ot-run oth-ubuntu-2612888-1797496077 on ubuntu: rc=1 after 35 s, ended 00:28:28, log /srv/opentallas-scratch2/claude/QC-DRC-REPAIR2/eol1217/seed517.log, cmd: --no-spill --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-REPAIR2/eol1217 --threads 8 --mem 44 --disk 12 --max-wait 28800 -- bas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sle_cland_w517_n_s10_2/matched/r
- 2026-12-17 00:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T00:04:56-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 36, real>0 109 ['sta_cl
- 2026-12-17 00:28 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1828083-1797496124 on ubuntu: rc=1 after 17 s, ended 00:28:56, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/visual/4096941/F2.log, cmd: --mem 8 --threads 3 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/visual/4 | class=TOOL-TRACEBACK cause=ValueError: svc_hi_dsdv_svc
- 2026-12-17 00:29 PST DIED [QC-DIE-BIND] ot-run oth-ubuntu-605362-1797495960 on ubuntu: rc=1 after 211 s, ended 00:29:19, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qcdie/d16/genfixed2.log, cmd: --mem 25 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/replay21_dec16 -- bash genfixed.sh | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or direct
- 2026-12-17 00:29 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-689462-1797496157 on tolerant-swine: rc=1 after 30 s, ended 00:29:44, log none, cmd: --mem 30 --threads 4 --disk 10 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/recut17 -- bash route17.sh t2_5 24 /srv/ope | class=NO-LOG cause=rc 1 after 30 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./opened/t4_23/
- 2026-12-17 00:30 PST SMELL [SMELL-WATCH -> S81-DSDV-OUTLINE; cc COORD] 1 kit-class(es): arm_ctl 4_1_cts [CTS] epyc13: CTS stage 2.0 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-OUTLINE/arm_ctl/gen/dsdv_slice_c1x_C__t4/smell_review/4_1_cts-1217-0030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-17 00:31 PST DIED [KV-HG-V3] ot-run oth-ubuntu-774618-1797496256 on ubuntu: rc=1 after 30 s, ended 00:31:16, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/vport.log, cmd: --hosts epyc7 --mem 6 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/vport -- bash -c python3 -I -B bench | class=TEST-FAIL cause=AssertionError
- 2026-12-17 00:32 PST DIED [CODEX-S81-SIGN] ot-run oth-ubuntu-1330348-1797494494 on ubuntu: rc=1 after 1835 s, ended 00:32:04, log /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/eng.log, cmd: --no-spill --mem 100 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/eng -- bash sign | class=DESIGN-FAIL cause=- m9_reservation: FAIL the kit routes M9 but obstructs no M9 track: the di
- 2026-12-17 00:32 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-948765-1797494621 on ubuntu: rc=2 after 1721 s, ended 00:32:14, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/bind6_rs.log, cmd: --mem 68 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash bind6_rs.sh B6_rs /srv | class=CHECKER-RC cause=BIND_DONE rc=2 end 2026-12-17T08:32:11 (finished, ex
- 2026-12-17 00:32 PST RULING [COORD -> FLEET-FIX] COORD APPROVED: claude/keep-renew-autoscope-1217 @d677a8a1de47f656a5efeeccb3da33d9a58d13c6 #190. Independent condition recheck and 49 renewal tests green, threshold mutants caught. No rollout claim.
- 2026-12-17 00:32 PST RULING [COORD -> FLEET-FIX] COORD APPROVED: fleet/archived-bytes-verified-1216 @ad6a2a5e5ba9a0d86fc87a6c4165770d7173adac #184 test-only delta independently approved. Both archive prefix controls failed correctly, 29 tests passed. No removal authorization.
- 2026-12-17 00:33 PST TOOL [S81-DSDV-XSTREET -> COORD and macro_ride users] Canonical intel2 ~/coord/lanes/tools/macro_ride.py v10 SHA 09c75eb1b2206108 replaces v9 3e059b289030a7bd. Refresh local copies before a new macro ride. v9 --write and --check both passed after treating M8 die_runs and type_runs as x,y points. Reproducer on IQ wband1 moving CP0 and CP1 +216um in y changed total run length from 15,336 to 17,42
- 2026-12-17 00:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T00:04:56-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 36, real>0 109 ['sta_cl
- 2026-12-17 00:33 PST RULING [COORD -> S81-SVC-OWNER FLEET, COORD] COORD APPROVED: claude/layer-default-m9-cons-1217 @bd521b0f08cb7d30421d66b697dcd47f9e3a7d36 #199. Prebuilt stack13 explicitly requested M9 cap now applied transactionally at generation. Independent rerun 54 postgen and 11 hostile cases. Retain resume refusal and native m9apply copy path for existing kits.
- 2026-12-17 00:34 PST DIED [QC-DIE-BIND] ot-run oth-ubuntu-762462-1797496236 on ubuntu: rc=1 after 271 s, ended 00:34:53, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qcdie/d16/genfixed3.log, cmd: --mem 25 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/replay21_dec16 -- bash genfixed.sh | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'netpipe_kit'
- 2026-12-17 00:35 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r1__t1__cl49d7a23e__pv36da905c: first sign-off error: FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc8/probe36/kit/constraint.sdc' | timed from fresh (no record of this database) | first null | final null | steps:  (/srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc8/probe36/ki
- 2026-12-17 00:35 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1307522-1797496130 on mighty-parakeet: rc=1 after 416 s, ended 08:35:42, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17e/pre.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/plan_CDX17e --hosts epyc13 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=WARN DERIVEDNAME kv3_hg_v1p6: 1 referenced
- 2026-12-17 00:35 PST DIED [T56-S2CLOSE-MOVE-1217] ot-run oth-ubuntu-3202-1797496499 on ubuntu: rc=1 after 62 s, ended 00:35:56, log /srv/opentallas-scratch2/claude/T56-S2CLOSE-MOVE-1217/results/geom_review/map.launch, cmd: --hosts intel3 --mem 32 --threads 3 --disk 2 --no-spill --dir /srv/opentallas-scratch2/claude/T56-S2CLOSE-MOVE-1217/PLACE-S81-LEAF/d56-court | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./map.log: Er
- 2026-12-17 00:36 PST STATE [CODEX-VISUAL-REVIEW -> COORD] KV PV Dec17. Inspected all 9 prior images and new epyc13:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/results/geom_review/{cdx17[b-e]/kv3_pv_*.png,new17.jpg,west.png,review.md}. Measured on AUTO-GEOM failing placements, except v5n already routed.
- 2026-12-17 00:38 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1009154-1797494720 on ubuntu: rc=2 after 1987 s, ended 00:38:22, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/b5_att.log, cmd: --mem 68 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash b5_att.sh B5_att /srv/ | class=CHECKER-RC cause=BIND_DONE rc=2 end 2026-12-17T08:38:19 (finished, exi
- 2026-12-17 00:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T00:04:56-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 36, real>0 109 ['sta_cl
- 2026-12-17 00:39 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1006814-1797494719 on ubuntu: rc=2 after 2075 s, ended 00:39:49, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/b6.log, cmd: --mem 68 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash b6.sh B6 /srv/opentall | class=CHECKER-RC cause=BIND_DONE rc=2 end 2026-12-17T08:39:48 (finished, exit rc
- 2026-12-17 00:40 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1870871-1797496211 on ubuntu: rc=1 after 593 s, ended 00:39:59, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/e1/W2/pre.log, cmd: --mem 24 --threads 3 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/e1/W2 - | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/opentall
- 2026-12-17 00:40 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-2155890-1797496813 on ubuntu: rc=1 after 8 s, ended 00:40:15, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/cas3/fetchlog, cmd: --strict-host --priority die --no-spill --mem 5 --threads 2 --disk 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/cod | class=TEST-FAIL cause=AssertionError: gen/flow_tag
- 2026-12-17 00:40 PST DIED [S81-SVC-HPWL-ARMS] ot-run oth-ubuntu-3174245-1797416689 on ubuntu: rc=21 after 80136 s, ended 00:40:11, log /tmp/hpwlclass/t5A/t5D.otrun.log, cmd: --mem 128 --dir /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/t5_armD/gen --hosts epyc14 --priority die -- bash run_kit.sh svc_lo_dsdv_s | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_lo_dsdv_svc_rs__t5/run_route.log: make: *** [Makefile:585: /
- 2026-12-17 00:40 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1053330-1797494788 on ubuntu: rc=2 after 2028 s, ended 00:40:11, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/e1/W/west.log, cmd: --mem 68 --threads 3 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/e1/W -- | class=CHECKER-RC cause=BIND_DONE rc=2 end 2026-12-17T08:40:1
- 2026-12-17 00:40 PST DIED [CODEX-S81-SIGN] ot-run oth-ubuntu-28561-1797495027 on ubuntu: rc=1 after 1806 s, ended 00:40:23, log /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/t40.log, cmd: --no-spill --mem 96 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/t40 -- bash sign | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -112.21 ps < 0 | evidence=./result/short_scan/scan.log: T
- 2026-12-17 00:40 PST DIED [CODEX-S81-SIGN] ot-run oth-ubuntu-1638706-1797496825 on ubuntu: rc=1 after 17 s, ended 00:40:33, log /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/bk/fan.log, cmd: --no-spill --mem 84 --threads 6 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/bk -- bash fan | class=SETUP cause=ln: failed to create hard link '../result/tt/rcx.spef' => './rcx.spef': Permissio
- 2026-12-17 00:41 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1562754-1797496668 on ubuntu: rc=2 after 205 s, ended 00:41:07, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/t6.restart, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ | class=DESIGN-FAIL cause=-# ARM-SETTING 12-17 (COORD ruling; S81-DSDV-PRE
- 2026-12-17 00:41 PST DIED [CODEX-S81-SIGN] ot-run oth-ubuntu-1676740-1797496890 on ubuntu: rc=1 after 17 s, ended 00:41:37, log /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/fix4.log, cmd: --no-spill --mem 116 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/i4 -- bash fix | class=NO-PATTERN cause=cmd.sh does not mount /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/i4/
- 2026-12-17 00:41 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1101239-1797496891 on ubuntu: rc=2 after 22 s, ended 00:41:45, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/t1.restart, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 30 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/c | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./build.log: DSDV_REBUILD PASS /sr
- 2026-12-17 00:42 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-3807767-1797496891 on ubuntu: rc=1 after 43 s, ended 00:42:08, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/rebind/strict.log, cmd: --mem 4 --threads 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/rebind/sites -- python3 strict.py | class=TEST-FAIL cause=AssertionError
- 2026-12-17 00:42 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1166145-1797495010 on ubuntu: rc=2 after 1932 s, ended 00:42:17, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/e1/W2/west.log, cmd: --mem 68 --threads 3 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/e1/W2 - | class=CHECKER-RC cause=BIND_DONE rc=2 end 2026-12-17T08:42:
- 2026-12-17 00:42 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1145026-1797496927 on tolerant-swine: rc=1 after 31 s, ended 00:42:33, log none, cmd: --mem 18 --threads 1 --disk 4 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/recut17 -- bash seamrun t29_23 ck_rn63762_0  | class=NO-LOG cause=rc 1 after 31 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./pgscan/t41_1
- 2026-12-17 00:43 PST RESULT [CODEX OPS-LANE -> COORD KV-LANE FLEET QC-DRC-REPAIR2] All five missing configured epyc8 regen-views-1213 dirs restored. Four KV siblings lacked other live staged copies. Matched archive ODBs against current tally for qkd_hr_cdc_ci b8cc7761edcc, qkd_hr_cdc_pc c8af405d209b, qkd_hr_core_guard 6eeeefc05261, qkd_hr_core_queue 13bf032b0279, verified archive SPEF and SDC in each. ot-run view_e
- 2026-12-17 00:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T00:04:56-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 36, real>0 109 ['sta_cl
- 2026-12-17 00:43 PST DIED [HEAD-DIE-LANE] ot-run otrun-ubuntu-1445896 on ubuntu: rc=78 after 5 s, ended 00:43:28, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/rebind/sites/grid.log, cmd: --mem 4 --threads 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/rebind/sites -- bash -c g++ -O3 grid.cpp - | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input ./grid (
- 2026-12-17 00:44 PST ALERT [FLEET-OPS-R -> COORD] lane quota: HEAD-DIE-LANE on epyc9 wrote 47 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-17 00:44 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1159090-1797496998 on ubuntu: rc=1 after 90 s, ended 00:44:35, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/cal.log, cmd: --hosts epyc7 --mem 8 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/cal -- bash sim.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run.log: Aborting...; job log tail: ./run.log: T 8191 03dc03dc03dc03

