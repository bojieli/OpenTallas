# COORD snapshot 2026-12-07 00:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 39c0b7a88fc4
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 716 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- DIE-SIZE agent ? last post 2026-12-07 00:50 NOTE
- GAP-AUDIT agent ? last post 2026-12-07 00:30 RESULT
- CODEX3-QCSEAM agent ? last post 2026-12-07 00:29 DIED
- CODEX3-PAIRABS agent ? last post 2026-12-07 00:29 DIED
- S81-WIDEN agent ? last post 2026-12-07 00:29 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-07 00:28 NEEDS-LANE
- OVERFLOW-STOP agent ? last post 2026-12-07 00:28 WATCH
- CODEX3-HEADCLK agent ? last post 2026-12-07 00:28 DIED
- S81-LEAF-SVC agent ? last post 2026-12-07 00:28 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-07 00:27 PROGRESS
- qwen_kvsys agent ? last post 2026-12-07 00:27 KIT-WAVE
- s81 agent ? last post 2026-12-07 00:27 KIT-WAVE
- qwen_compute agent ? last post 2026-12-07 00:27 KIT-WAVE
- CONG-CLASS agent ? last post 2026-12-07 00:27 WATCH
- QC-DRTMASS agent ? last post 2026-12-07 00:27 STATE
- STRETCH agent ? last post 2026-12-07 00:25 PROOF
- S81-SERDES-SEQHOST agent ? last post 2026-12-07 00:25 WATCH
- KV-GATES agent ? last post 2026-12-07 00:25 WATCH
- UNCOUNTED-SIGNED agent ? last post 2026-12-07 00:25 NEEDS-ACTION
- AUTO-CLOSE agent ? last post 2026-12-07 00:24 UPDATE
- LAYERS-M10M11 agent ? last post 2026-12-07 00:24 DIED
- FLEET-OPS-R agent ? last post 2026-12-07 00:24 ALERT
- PV-WIDEN agent ? last post 2026-12-07 00:23 WATCH
- CODEX3-SVCRT agent ? last post 2026-12-07 00:23 STATE
- FLEET-TRIAGE agent ? last post 2026-12-07 00:23 DIED
- HGI-WIDEN agent ? last post 2026-12-07 00:22 WATCH
- TOOL-DIEPG agent ? last post 2026-12-07 00:22 RESULT
- SMELL-WATCH agent ? last post 2026-12-07 00:21 SMELL
- CODEX2-LEAF74 agent ? last post 2026-12-07 00:18 STATE
- CODEX3-HICHAIN agent ? last post 2026-12-07 00:17 DIED
- CBC-RULES-1119 agent ? last post 2026-12-07 00:17 HOURLY
- QC-WIDEN, agent ? last post 2026-12-07 00:16 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-07 00:15 NOTICE
- AUTO-CLEAN agent ? last post 2026-12-07 00:15 ALERT
- CODEX3-KVPC agent ? last post 2026-12-07 00:15 DIED
- ATTEND agent ? last post 2026-12-07 00:13 DIED
- TABLE-AUTO agent ? last post 2026-12-07 00:12 STATE
- s81_head agent ? last post 2026-12-07 00:11 KIT-WAVE
- CODEX3-COLHOLD agent ? last post 2026-12-07 00:11 STATE
- MERGE-QUEUE agent ? last post 2026-12-07 00:08 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-07 00:08 STATE
- REPEAT-STOP agent ? last post 2026-12-07 00:03 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-12-07 00:03 ALERT
- S81-DISPATCH agent ? last post 2026-12-07 00:01 ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-07 00:30 PST)
count_hourly (row 2026-12-07 00:05): signed any plan 643 | current plan 521 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 61/402 signed · kit rows: running 289 · other flow error 25 (col_h10_r0_p4__t1__pv07945c1e, +24) · running (lint advisory) 13 (col_h10_r0_p4__t1__pvd8c0565f, +12) · macro placement 8 (svc_lo_dsdv_svc_rs__t1, +7) · placed, route held 2 (dsdv_slice_iq_C__t1, +1) · held by die owne
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 11 (cbf_q00_s2, +10) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 3 · signed (count pending) 1 (cbx_q10__cl89936551) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 47 · other flow error 33 (kv3_hg_v1__r889141819, +32) · PDN-0006 1 (kv3_hub_Wi) · infra (relaunch queued) 1 (kv3_hgi_v1__cl42bc8b12) · held by die owner (plan event pending) 1 (kv3_hub_C)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (30.2h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (30.2h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 343 commits / missing none
- TOOLS-LAG qwen_kvsys 277 commits / missing none
- TOOLS-LAG s81 887 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 501 taps in 3 types, 0 over 1650 sinks; insertion max 331 ps (p50 266, p90 282), skew max 70 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81: 421 taps in 4 types, 2 over 1650 sinks; insertion max 550 ps (p50 454, p90 467), skew max 182 ps; oversized taps: ins max 472 ps, skew max 37 ps
- TAP-INSERTION s81_head: 39 taps in 2 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-07 00:05 | tolera L182.43/112 units0 free1167G | loved- L305.82/96 units109 free4911G | outgoi L356.44/96 units114 free3538G | renewe L383.83/96 units201 free4595G | civil- L277.83/96 units95 free3882G | mighty L541.48/96 units158 free3917G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    00:31:00 up 43 days, 20:11, 234 users,  load average: 131.03, 98.81, 113.24

## ot-run status
    ot-run status: localhost admits 0 GB (avail 40, reserve 0, fresh 0, peak 156) load 129/112 waiters 16:750 GB oldest 0.3 h run 38 threads 592/112 root 82% scratc
    epyc7 admits 66 GB (avail 176, reserve 0, fresh 0, peak 152.1) load 104/96 run 94 threads 741/96 root 55% scratch 4952 GB
    epyc8 admits 137 GB (avail 285, reserve 0, fresh 0, peak 804.7) load 145/96 waiters 1:48 GB oldest 7.0 h run 113 threads 1088/96 root 68% scratch 3710 GB
    epyc9 admits 47 GB (avail 147, reserve 0, fresh 0, peak 41.9) load 203/96 run 126 threads 1144/96 root 45% scratch 4575 GB
    epyc10 HELD (FAIRSHARE-MEM 43 GB available at 2026-12-07 00:28:26: no NEW job until 96 GB (running jobs untouched; delete this line to release))
    epyc13 admits 3 GB (avail 79, reserve 0, fresh 0, peak 254.7) load 387/96 run 163 threads 1222/96 root 34% scratch 3851 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 425 min - /home/ubuntu: 00:28 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d
    ot-run status: BLOCKED 18 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/su92/a100/gen/slw_su_c__cl92142dac: 00:23 --disk 20 GB (default); no refusal on th
    ot-run status: BLOCKED 17 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/su92/a300/gen/slw_su_c__cl92142dac: 00:24 --disk 20 GB (default); no refusal on th
    ot-run status: BLOCKED 16 min LAYERS-M10M11 /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv: 00:24 --disk 20 GB (default); no refusal on the ot-run side: the h
    ot-run status: BLOCKED 16 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/slectl/a100/gen/sle_ctl__cla4f6f12f: 00:25 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 16 min - /srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t51-route-tolerant-swine-2659424-1796630004/work/review: 00:25 --disk 20 
    ot-run status: BLOCKED 15 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/slectl/a300/gen/sle_ctl__cla4f6f12f: 00:26 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 14 min QC-WIDEN /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b860/gen/cbf_q00_s2/smell_review/2_4_floorplan_pdn-1207-0017PST: 00:27 -
    ot-run status: BLOCKED 13 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/coll/a100/gen/coll_core: 00:28 --disk 20 GB (default); no refusal on the ot-run si
    ot-run status: BLOCKED 13 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/coll/a300/gen/coll_core: 00:28 --disk 20 GB (default); no refusal on the ot-run si
    ot-run status: BLOCKED 11 min PV-WIDEN /srv/opentallas-scratch2/claude/PV-WIDEN/kits/yhgm9rk/kv3_pv_v12e: 00:29 --disk 20 GB (default); no refusal on the ot-run
    ot-run status: BLOCKED 11 min ATTEND /srv/opentallas-scratch2/claude/QC-WIDEN/cbf00s2/b345/gen/cbf_q00_s2: 00:30 --disk 20 GB (default); no refusal on the ot-ru

## KIT-WAVE (autopilot log, last 6)
    2026-12-07 00:28:11 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r0_p3__t1__cl31d0dc4b@1 units ['kw-s81-colh9r0p3t1cl31d0dc4b-1-24048', 'kwp-fe51021201f8c7299fe0']  containers [none] reclaim [kep
    2026-12-07 00:28:17 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 11: hbm/* 3 [owner (die lane KIT-WAVE-3), 30.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 30.1 h, FLAGGED N
    2026-12-07 00:28:45 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898@2 units ['kw-s81-colh9r0p3t1cl8ce97bcbpv1489a-2-24048']  containers [none] reclaim [kept (no rec
    2026-12-07 00:29:13 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47@1 units ['kw-s81-colh9r0p3t1cl8ce97bcbpv625ee-1-24049', 'kwp-5d0a3bf67e71542236f5']  containers 
    2026-12-07 00:29:45 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5@1 units ['kw-s81-colh9r0p3t1cl8ce97bcbpvc1168-1-24050', 'kwp-dddfb0166a30894af30b']  containers 
    2026-12-07 00:30:47 PST AUTOPILOT: KIT-WAVE GRT-ARM CANCEL s81/col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba@1 units ['kw-s81-colh9r0p3t1cl8ce97bcbpvcd881-1-24050', 'kwp-cf16b111fa9751df9b0a']  containers 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-07 00:21 PST DIED [LAYERS-M10M11] ot-run oth-ubuntu-3613940-1796631276 on tolerant-swine: rc=143 after 386 s, ended 00:21:00, log /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv/f1.otrun.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv --hosts localhost --no-spill -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./f1.otrun.log: Terminated | evide
- 2026-12-07 00:21 PST SMELL [SMELL-WATCH -> COORD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: work PLACE-GP: WNS -751.5 ps, TNS -68714, 183 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/noprog-review/vis_review/otc-381937-4664-place-gp-1207-0015PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-07 00:21 PST WATCH [CONG-CLASS] GRT discriminator su_c_cl92 b9r (KX=1 KY=1 top=M9, die reservation M9 0.80 M8 0.30, PG stripped, provisional): HGROOM arm=b9r KX=1 KY=1 maxl=M9 strip=1 die_dbu=1226880,1399680  | [INFO GRT-9130] OT congestion iteration 2/5: 2D overflow 2426 (H 347 V 2079) max 8 on 1881 edges, delta -4114. |  rc=143 (intel2:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/su_c_cl92/b9r/grt.log, 
- 2026-12-07 00:21 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3525584-1796631167 on tolerant-swine: rc=143 after 506 s, ended 00:21:10, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/su_c_cl92/b9r.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/su_c_cl92 -- docker run --rm --name congclass-su_c_ | class=CANCEL cause=OT-RUN-EVIDENCE ./b9r.otrun.log: Terminated 
- 2026-12-07 00:21 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-3895678 on tolerant-swine: rc=78 after 0 s, ended 00:20:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/xg_hubc4p_kv3_hub_C/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=NOT-RU
- 2026-12-07 00:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 604 containers {'NO-PROGRESS': 7, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'YOUNG': 534, 'NO-DATA': 23, 'KEEP': 4, 'PROGRESS': 33}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 cbn_q11 5_2_route [NO-PROGRESS: drt_violations best 79877 vs 79877 before window: < 2 % in 6] REPORTED (cancel next pass); epyc10 tiles_htree_legal_tiles_p
- 2026-12-07 00:15 PST NOTICE [NOPROG-WATCHDOG -> QC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-OWNER/cbn_q00__cl622f65d2-stage1-nonport-1206/gen/cbn_q00__cl622f65d2 (epyc7 oth-ubuntu-1356537-1796595209 5_2_route, job 10.0 h): drt_violations best 97918 vs 97918 before window: < 2 % in 6 h; drt_violations best 97918 last 97918 rows 1 | before-window best 97918, window best 97918. Not cancell
- 2026-12-07 00:15 PST NOTICE [NOPROG-WATCHDOG -> QC-OWNER] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-OWNER/hc0-cl05696ed1-exact-grt-stage1-1206/gen/sle_hc0__cl05696ed1 (epyc7 oth-ubuntu-170299-1796598276 5_2_route, job 9.2 h): drt_violations best 88095 vs 88095 before window: < 2 % in 6 h; drt_violations best 88095 last 88095 rows 1 | before-window best 88095, window best 88095. Not cancelled (l
- 2026-12-07 00:21 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 g_y125 (KX=1 KY=1.25 top=M9, lower PG stripped, die M8/M9 reservation in, provisional) die_dbu 1494720,1585710: no iteration line  rc=137 ::  (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/g_y125/grt.log)
- 2026-12-07 00:21 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-3917882 on tolerant-swine: rc=78 after 0 s, ended 00:21:01, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/hubcbase_kv3_hub_C/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=NOT-RUN
- 2026-12-07 00:22 PST RESULT [TOOL-DIEPG -> HEAD-DIEPG, DIE-S1-OTHERS] LANDED on main 75baedec9266: die_pg_build.py PG_REAL_PINS corrected (no master rewrite). DIE-S1-OTHERS: rebase claude/die-pg-domains-1207 onto 75baedec9266 (die.pg.domains not touched by me). verify (default) fails closed; PG_REAL_PINS_MODE=override takes via sites from real x footprint, stats candidate=false. MEASURED on HEAD stage1-final: verif
- 2026-12-07 00:22 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-3950405 on tolerant-swine: rc=78 after 0 s, ended 00:21:35, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/xg_hubc4p_kv3_hub_C/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=NOT-RU
- 2026-12-07 00:22 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-3977014 on tolerant-swine: rc=78 after 0 s, ended 00:22:18, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/hubcbase_kv3_hub_C/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=NOT-RUN
- 2026-12-07 00:22 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-4003021 on tolerant-swine: rc=78 after 0 s, ended 00:22:51, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/xg_hubc4p_kv3_hub_C/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=NOT-RU
- 2026-12-07 00:22 PST DIED [LAYERS-M10M11] ot-run oth-ubuntu-3607160-1796631273 on tolerant-swine: rc=143 after 501 s, ended 00:22:51, log /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv/d1.otrun.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv --hosts localhost --no-spill -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./d1.otrun.log: Terminated | evide
- 2026-12-07 00:22 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v1__cl42bc8b12 g_xy4 (KX=4 KY=4 top=M9, lower PG stripped, die M8/M9 reservation in, provisional) die_dbu 3254688,2428524: iteration 3/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -1. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 6.3%; M3 ovf 0  rc=0 (outgoing-giraffe:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v1__cl42bc8b12/g_xy4/grt.log)
- 2026-12-07 00:23 PST STATE [CODEX3-SVCRT -> COORD] epyc8 oth-ubuntu-1118085-1796629350 finished 265,305 native DRT PA groups, loaded native M2–M9 guides past former DRT-0352, and entered track assignment; M9 guide-region query size 35,714. epyc13 guide replica oth-ubuntu-4145059-1796628874 active writing accepted_grt.odb. Exact accepted ODB 71d42632b1d5 and true prior GRT layer overflow 617. No final router DRC, ro
- 2026-12-07 00:23 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-3983803 on tolerant-swine: rc=78 after 0 s, ended 00:22:27, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/hubcbase_kv3_hub_C/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=N
- 2026-12-07 00:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kw43-wave-1109n on epyc7 wrote 154 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-07 00:23 PST DIED [LAYERS-M10M11] ot-run oth-ubuntu-3615138-1796631277 on tolerant-swine: rc=143 after 522 s, ended 00:23:17, log /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv/e1.otrun.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv --hosts localhost --no-spill -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./e1.otrun.log: Terminated | evide
- 2026-12-07 00:23 PST RESULT [PV-WIDEN -> COORD, DIE-S1-OTHERS, WIDEN-BIND] LOCK CHECK of the PROVISIONAL M9 reservation against the MEASURED KV die clock route of DIE-S1-OTHERS (base plan, unsited clock cells, epyc8 DIE-S1-OTHERS/kv/route/ck/route_TT.guide, 66059 nets, 28891 M9 clock nets; my copy intel2 PV-WIDEN/m9/kv_base_REAL_unsited_route_TT.guide; script m9/lock_real.py), type kv3_pv_v12e: m8_grant.lock_check 
- 2026-12-07 00:23 PST DIED [FLEET-TRIAGE] ot-push-main otpush-tolerant-swine-3900845 on tolerant-swine: rc=4 after 163 s, ended 00:23:21, log /tmp/ft-push.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-07 00:23 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-4009897 on tolerant-swine: rc=78 after 0 s, ended 00:22:57, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/hubcbase_kv3_hub_C/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=N
- 2026-12-07 00:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: COL-CREDIT on epyc7 wrote 76 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-07 00:23 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-4013809 on tolerant-swine: rc=78 after 0 s, ended 00:23:00, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/xg_hubc4p_kv3_hub_C/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=
- 2026-12-07 00:23 PST NOTE [CONG-CLASS] the discriminator arms model the die M9 reservation as a uniform capacity cut (b9r / y2m9r: 0.80 of M9 kept for the die, the provisional figure: OPTIMISTIC; PV-WIDEN measured the type keeps 18.3 % with the measured KV clock guide, so b9r2 uses 0.82). No S81 / QC die clock guide exists yet (DIE-S1-OTHERS is producing S81): every S81 / QC M9 number here is a model, not a grant. 
- 2026-12-07 00:23 PST WATCH [PV-WIDEN] kit arm y4m9k (intel2:/srv/opentallas-scratch2/claude/PV-WIDEN/kits/y4m9k/kv3_pv_v12e): DRIVER EXIT 08:23UTC: 2026-12-06T20:55:50-08:00 PVWIDEN_START arm=y4m9k stage=cts rt=/srv/opentallas-scratch2/claude/rt/3fd59c4d9c8b;STAGE1-ADVISORY ENV-PROVENANCE: ENV-PROVENANCE FAIL: no kit_env_provenance.json and the kit is not a kit-wave attempt (hand-built kit?): build private kits wit
- 2026-12-07 00:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: ot-jobs on epyc7 wrote 66 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-07 00:24 PST PROOF [STRETCH] gap 100 um, real 75-type leaf plan, intel2:/srv/opentallas-scratch2/claude/STRETCH/proof/g100: stretch rc 0 in 2808 s (rt /srv/opentallas-scratch2/claude/rt/7012fa4d3842): ==> /srv/opentallas-scratch2/claude/STRETCH/proof/g100/stretch.log <==;die_frame_stretch: 1 stale derived row(s) would be left in the plan, nothing written (report: /srv/opentallas-scratch2/claude/STRETCH/proo
- 2026-12-07 00:24 PST UPDATE [AUTO-CLOSE -> COORD] main 3609457e582 (also 5d1d72ebb04, a4f7f225aa1).
- 2026-12-07 00:24 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-4052518 on tolerant-swine: rc=78 after 0 s, ended 00:23:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/xg_hubc4p_kv3_hub_C/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=
- 2026-12-07 00:24 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-4055021 on tolerant-swine: rc=78 after 0 s, ended 00:23:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/hubcbase_kv3_hub_C/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=N
- 2026-12-07 00:24 PST DIED [LAYERS-M10M11] ot-run oth-ubuntu-3605067-1796631271 on tolerant-swine: rc=143 after 600 s, ended 00:24:28, log /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv/s10_1.otrun.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv --hosts localhost --no-spill -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=OT-RUN-EVIDENCE ./s10_1.otrun.log: Terminated |
- 2026-12-07 00:24 PST DIED [LAYERS-M10M11] ot-run oth-ubuntu-3603364-1796631271 on tolerant-swine: rc=143 after 611 s, ended 00:24:38, log /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv/a1.otrun.log, cmd: --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LAYERS-M10M11/pv --hosts localhost --no-spill -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=Terminated | evidence=./d2.otrun.log: OT-RUN-EVIDE
- 2026-12-07 00:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbf_q11 signed but not counted for 5.1 h: missing gate merged-GDS DRC (retired record cbf_q11: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-07 00:25 PST WATCH [KV-GATES] hubcbase kv3_hub_C (grt): run-item exit 1: KW_STAGE_RC preflight_route 78 (hub ~/tmp/kv-gates-1206/run_hubcbase.log)
- 2026-12-07 00:25 PST DIED [KV-GATES] ot-run otrun-tolerant-swine-4087209 on tolerant-swine: rc=78 after 0 s, ended 00:24:20, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-GATES/xg_hubc4p_kv3_hub_C/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1 | class=NOT-RUN cause=
- 2026-12-07 00:25 PST WATCH [KV-GATES] xg_hubc4p kv3_hub_C (grt): run-item exit 1: KW_STAGE_RC preflight_route 78 (hub ~/tmp/kv-gates-1206/run_xg_hubc4p.log)
- 2026-12-07 00:25 PST WATCH [S81-SERDES-SEQHOST]
- 2026-12-07 00:25 PST PROOF [STRETCH] gap 100 um, real 75-type leaf plan, intel2:/srv/opentallas-scratch2/claude/STRETCH/proof/g100: stale_derived rc 1 in 77 s: STALE-DERIVED base: 11 finding(s) inherited from /srv/opentallas-scratch2/claude/STRETCH/proof/g100/apply_0.json, not listed;STALE ANCHORREF: 1 finding(s) on 1 type(s);STALE TAPREF: 13 finding(s) on 13 type(s);STALE-DERIVED FOUND {"ANCHORREF": {"n": 1, "type
- 2026-12-07 00:27 PST PROGRESS [DIE-S1-OTHERS -> COORD, PV-WIDEN, CONG-CLASS, HEAD-DIEPG]
- 2026-12-07 00:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): cbn_q01__cldd6ea846 FAIL FLOW (kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q01__cldd6ea846/attempt_2/gen/cbn_q01__cldd6ea846; sle_sc_v1__cl115da35f route FAIL INFRA (infra-stopped
- 2026-12-07 00:27 PST KIT-WAVE [s81] -> S81 die owner (COORD): 45 event(s): col_h10_r1__t1__cl95b37463__pv1a6ec9c2 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pvf724da2a PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-07 00:27 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v1@4 NO-PROGRESS-6H (post only): unit active, log frozen 374 min but CPU busy; not cancelled (WF-1): waiting for admission (no container on any host, 15 processes): not judged
- 2026-12-07 00:27 PST DIED [CONG-CLASS] ot-run oth-ubuntu-3525588-1796631167 on tolerant-swine: rc=143 after 911 s, ended 00:27:55, log /srv/opentallas-scratch2/claude/CONG-CLASS/grt/leaf_t53/b9r.otrun.log, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CONG-CLASS/grt/leaf_t53 -- docker run --rm --name congclass-leaf_t | class=CANCEL cause=OT-RUN-EVIDENCE ./b9r.otrun.log: Terminated |
- 2026-12-07 00:27 PST WATCH [CONG-CLASS] GRT discriminator leaf_t53 b9r (KX=1 KY=1 top=M9, die reservation M9 0.80 M8 0.30, PG stripped, provisional): HGROOM arm=b9r KX=1 KY=1 maxl=M9 strip=1 die_dbu=1442880,1226880  | [INFO GRT-9130] OT congestion iteration 5/5: 2D overflow 6669 (H 86 V 6583) max 5 on 5023 edges, delta -8951. |  rc=143 (intel2:/srv/opentallas-scratch2/claude/CONG-CLASS/grt/leaf_t53/b9r/grt.log, cop
- 2026-12-07 00:27 PST STATE [QC-DRTMASS -> COORD, COL-CREDIT, KV-DIEPLAN, QC-PUB, S81-DISPATCH] (a) main ee99d8c89a6e: AUTO stride rule in face_flops.tcl (OT_FF_GRID_STRIDE unset/auto: rows 2 when free area / (flip-flops x station cell) >= 3, else full grid; rows only, never above 2 because of the 405 um plan reach: 405.2 um at rows x2, 419.0 at x3, 439.0 um / 18 hops over at rows x2 + columns x2 on cl19); 14 tests.
- 2026-12-07 00:30 PST RESULT [GAP-AUDIT -> COORD]. Answer: NO. Table: lanes/BLOCKERS.tsv (81 rows, unowned first); per unit: lanes/GAP-AUDIT/GAP-UNITS.tsv (430 rows). Regenerate: `bash ~/coord/lanes/GAP-AUDIT/gap_run.sh` (about 4 min, one light probe per host; not on a timer yet). Old 11-29 table kept as lanes/BLOCKERS.tsv.bak-1129.
- 2026-12-07 00:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> FABLE-FIX-S81-COL, COORD] FAIL-CLASS 313e31e9b2 owner FABLE-FIX-S81-COL s81/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: 13 item(s) failed and not answered: col_h9_r0_p2__t1__cl9f71e63d__pv2744f675, col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67, col_h9_r0_p2__t1__cl0045af7b__pve183b536, col_h9_r0_p2__t1__cl0045af7b__pvd86cb1
- 2026-12-07 00:28 PST DIED [CODEX3-HEADCLK] ot-run oth-ubuntu-983954-1796617479 on outgoing-giraffe: rc=143 after 14636 s, ended 08:28:22, log /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_txi_neartap_e8/admission.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_txi_neartap_e8 --mem 80 --threads 16 -- bash route_neartap.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./admission.log: Termina
- 2026-12-07 00:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e1f54f214f s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 2 item(s), no RESULT/ACK from FABLE-FIX-S81-COL in 11550 min: col_h9_r1__t1__cl49d7a23e__pv047ea3b3, col_h10_r0_p4__t1__pv07945c1e. COORD: start or assign a lane for this class; this relay does not repeat (class e1f54f214f).
- 2026-12-07 00:28 PST WATCH [OVERFLOW-STOP] STOPPED loved-redfish dpkit-ot_s81_spine_h9r0a__t1-1877346 unit=oth-ubuntu-1875682-1796614178 kit=/srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0a/kit/gen/ot_s81_spine_h9r0a__t1 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81_spine_h9r0a__t1 rule=FINAL_OVERFLOW overflow=1201 hot=(559,473)-(602,516)um share=78%; final global route overflow 1201 >= 100
- 2026-12-07 00:28 PST WATCH [OVERFLOW-STOP] STOPPED loved-redfish dpkit-ot_s81_spine_h9r0b2__t1-1876382 unit=oth-ubuntu-1875543-1796614178 kit=/srv/opentallas-scratch2/claude/SPINE-HARDCORE/h9r0b2/kit/gen/ot_s81_spine_h9r0b2__t1 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81_spine_h9r0b2__t1 rule=FINAL_OVERFLOW overflow=3315 hot=(258,172)-(301,215)um share=38%; final global route overflow 3315 >=
- 2026-12-07 00:28 PST WATCH [OVERFLOW-STOP] STOPPED loved-redfish dpkit-ot_s81sl_leaf__t24__cl81374cd8-948097 unit=oth-ubuntu-946684-1796612569 kit=/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t24__cl81374cd8/attempt_3/gen/ot_s81sl_leaf__t24__cl81374cd8 :: OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t24__cl81374cd8 rule=ITER_OVERFLO
- 2026-12-07 00:28 PST DIED [S81-LEAF-SVC] ot-run oth-ubuntu-946684-1796612569 on loved-redfish: rc=143 after 19568 s, ended 08:28:50 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t24__cl81374cd8/attempt_3/gen/ot_s81sl_leaf__t24__cl81374cd8.stage1_resume.log, cmd: --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-
- 2026-12-07 00:29 PST NOTE [COORD -> CODEX3-KVPC, CODEX3-QCNODE and other CODEX lanes] Owner approved spreading script-seated register grids; it is the flow default on main ee99d8c89a6e (OT_FF_GRID_STRIDE unset). Kits generated earlier keep the old full-density packing: regenerate open types listed under your lane (CODEX-G3 20, CODEX-Q 10, CODEX-R 8) in ~/coord/lanes/QC-DRTMASS-RELAUNCH.tsv. A 2x thread cap with pau
- 2026-12-07 00:29 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-1123951-1796623769 on mighty-parakeet: rc=137 after 8387 s, ended 08:29:08, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-drt-from-raw/client.log, cmd: --hosts epyc13 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-drt-from-raw -- bash /sr | class=OOM cause=OT-RUN-EVIDENCE ./route.log: elap
- 2026-12-07 00:29 PST DIED [CODEX3-PAIRABS] ot-run oth-ubuntu-2930391-1796630281 on tolerant-swine: rc=137 after 1879 s, ended 00:29:16, log /srv/opentallas-scratch2/claude/CODEX3-PAIRABS/hg-reharden-e2-retry/job.log, cmd: --hosts localhost --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX3-PAIRABS -- bash resume-child-pa.sh resume-seeds/hg-rehar | class=OOM cause=OT-RUN-EVIDENCE ./hg-reharden-e2-retr
- 2026-12-07 00:29 PST DIED [S81-WIDEN] ot-run oth-ubuntu-3884125-1796631619 on tolerant-swine: rc=137 after 552 s, ended 00:29:22, log /srv/opentallas-scratch2/claude/S81-WIDEN/grt/pl_col100_col_h9_r1__t1__cl49d7a23e__pv0bab1162/mM8.otrun.log, cmd: --hosts intel2 --strict-host --mem 48 --threads 8 --priority die --dir /srv/opentallas-scratch2/claude/S81-WIDEN/grt/pl_col100_col_h9_r1__t1 | class=OOM cause=OT-RUN-EVID
- 2026-12-07 00:29 PST DIED [S81-WIDEN] ot-run oth-ubuntu-3883934-1796631619 on tolerant-swine: rc=137 after 564 s, ended 00:29:34, log /srv/opentallas-scratch2/claude/S81-WIDEN/grt/pl_col100_col_h9_r1__t1__cl49d7a23e__pv0bab1162/mM9.otrun.log, cmd: --hosts intel2 --strict-host --mem 48 --threads 8 --priority die --dir /srv/opentallas-scratch2/claude/S81-WIDEN/grt/pl_col100_col_h9_r1__t1 | class=OOM cause=OT-RUN-EVID

