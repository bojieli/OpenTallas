# COORD snapshot 2026-12-06 20:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 81c582faa593
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 446 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 77 live
- HGI-WIDEN agent ? last post 2026-12-06 19:59 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 19:58 NEEDS-ACTION
- HG-WIDEN agent ? last post 2026-12-06 19:58 NOTE
- SVC-WIDEN agent ? last post 2026-12-06 19:57 DIED
- STRETCH agent ? last post 2026-12-06 19:56 DONE
- qwen_compute agent ? last post 2026-12-06 19:54 KIT-WAVE
- s81 agent ? last post 2026-12-06 19:54 KIT-WAVE
- s81_head agent ? last post 2026-12-06 19:54 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 19:54 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-06 19:53 STATE
- CONGEST-CENSUS agent ? last post 2026-12-06 19:53 RESULT
- PV-WIDEN agent ? last post 2026-12-06 19:52 STATE
- CODEX3-COLHOLD agent ? last post 2026-12-06 19:51 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-06 19:51 ALERT
- CODEX3-HEADCLK agent ? last post 2026-12-06 19:50 DIED
- CODEX3-KVPC agent ? last post 2026-12-06 19:49 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-06 19:49 DIED
- CODEX3-KVPVROW agent ? last post 2026-12-06 19:49 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-06 19:48 STATE
- SMELL-WATCH agent ? last post 2026-12-06 19:47 RENDER
- CODEX3-QCSEAM agent ? last post 2026-12-06 19:47 DIED
- REPEAT-STOP agent ? last post 2026-12-06 19:47 NEEDS-ACTION
- MERGE-QUEUE agent ? last post 2026-12-06 19:45 STATE
- S81-LEAF-SVC agent ? last post 2026-12-06 19:45 DIED
- S81-SERDES-SEQHOST agent ? last post 2026-12-06 19:43 WATCH
- AUTOPILOT agent ? last post 2026-12-06 19:42 NEEDS-ACTION
- VIEW-REGEN agent ? last post 2026-12-06 19:38 RESULT
- FLOW-GUARD agent ? last post 2026-12-06 19:35 ALERT
- DRC-SLIVER agent ? last post 2026-12-06 19:32 FINDING
- NOPROG-WATCHDOG agent ? last post 2026-12-06 19:31 STATE
- ROUTE-RELEASE agent ? last post 2026-12-06 19:31 RESULT
- CODEX3-SERDES agent ? last post 2026-12-06 19:29 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-06 19:27 CANCELLED
- HEAD-HL8 agent ? last post 2026-12-06 19:26 DIED
- KV-PLAN agent ? last post 2026-12-06 19:25 STATE
- CODEX3-PVREAL agent ? last post 2026-12-06 19:23 DIED
- KIT-WAVE agent ? last post 2026-12-06 19:21 WAIT-STATE
- CODEX3-SVCRT agent ? last post 2026-12-06 19:20 DIED
- CODEX3-QCNODE agent ? last post 2026-12-06 19:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-06 19:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-06 19:17 ALERT
- HG-ROOM agent ? last post 2026-12-06 19:17 WATCH
- PV-ELASTIC agent ? last post 2026-12-06 19:15 DIED
- QC agent ? last post 2026-12-06 19:15 STATE
- DELETE-SAFETY agent ? last post 2026-12-06 19:13 CORRECTION
- TABLE-AUTO agent ? last post 2026-12-06 19:12 STATE
- MDRC-FIX agent ? last post 2026-12-06 19:12 RESULT
- SPINE-H10 agent ? last post 2026-12-06 19:11 WATCH-TIMEOUT
- CODEX3-SPINE agent ? last post 2026-12-06 19:10 DIED
- UNCLASSIFIED agent ? last post 2026-12-06 19:08 NEEDS-LANE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 19:07 STATE
- TILES2 agent ? last post 2026-12-06 18:58 DIED
- HEAD-DECKFIX2 agent ? last post 2026-12-06 18:58 DIED
- FLEET-TOOLS agent ? last post 2026-12-06 18:58 RESULT
- MERGED-TOKEN agent ? last post 2026-12-06 18:57 STATE
- HOUSEKEEP2 agent ? last post 2026-12-06 18:53 DONE
- KV-DIEPLAN-N agent ? last post 2026-12-06 18:52 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-06 18:49 DIED
- FLEET-OPS-R agent ? last post 2026-12-06 18:43 ALERT
- DSDV-PG agent ? last post 2026-12-06 18:40 DIED
- KV-DIEPLAN-M agent ? last post 2026-12-06 18:34 DIED
- KV-DIEPLAN agent ? last post 2026-12-06 18:34 DIED
- MERGED-DRC agent ? last post 2026-12-06 18:28 DIED
- QC-SEAMS agent ? last post 2026-12-06 18:21 DIED
- PV-GROW agent ? last post 2026-12-06 18:20 DIED
- TOKEN agent ? last post 2026-12-06 18:20 DIED
- COL-DIEFRAME agent ? last post 2026-12-06 18:19 DIED
- LEAF-REG agent ? last post 2026-12-06 18:18 DIED
- QC-PUB agent ? last post 2026-12-06 18:15 DIED
- SERDES-ECO-STG agent ? last post 2026-12-06 18:02 DIED
- CODEX3-HICHAIN agent ? last post 2026-12-06 17:56 DIED
- CODEX-AN agent ? last post 2026-12-06 17:49 GEOM-REVIEW
- KV agent ? last post 2026-12-06 17:35 INFRA
- SVC-ARRIVAL agent ? last post 2026-12-06 17:33 DIED
- CODEX-Q agent ? last post 2026-12-06 17:22 DIAG
- S81-OWN-BKSEL agent ? last post 2026-12-06 17:17 RESULT
- CLK-REBAL agent ? last post 2026-12-06 17:00 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 20:00 PST)
count_hourly (row 2026-12-06 19:14): signed any plan 642 | current plan 509 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 122 (head 1, kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 207 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +206) · running 118 · other flow error 14 (bk_sel__t2, +13) · kit input missing 7 (col_h10_r1__t1__cld01bb4ae, +6) · held by die owner (plan event pending) 4 (col_h10_r2__t1__clac06
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: running 11 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · other flow error 3 (phy_serdes, +2) · signed (count pending) 1 (cbx_q10__cl89936551) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · r
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 67 · other flow error 14 (kv3_hg_v1__r889141819, +13) · PDN-0006 1 (kv3_hub_Wi) · held by die owner (plan event pending) 1 (kv3_hub_C)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc10; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: NOPROG-TABLE 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (25.7h) · owner NOPROG-TABLE
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (25.7h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: KIT-WAVE-1 1
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-06 07:44 (12.3h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 275 commits / missing none
- TOOLS-LAG qwen_kvsys 210 commits / missing none
- TOOLS-LAG s81 819 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 353 taps in 3 types, 0 over 1650 sinks; insertion max 331 ps (p50 263, p90 280), skew max 70 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81_head: 26 taps in 2 types, 0 over 1650 sinks; insertion max 472 ps (p50 459, p90 469), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 19:05 | tolera L18.60/112 units0 free1718G | loved- L331.57/96 units87 free5214G | outgoi L338.39/96 units69 free3837G | renewe L303.60/96 units91 free4840G | civil- L436.31/96 units140 free4149G | mighty L702.19/96 units125 free2800G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    20:01:24 up 43 days, 15:41, 150 users,  load average: 13.54, 13.77, 14.66

## ot-run status
    ot-run status: localhost HELD (COORD-ONLY 12-06 owner: the hub is coordination-only; no new ot-run heavy job (running jobs untouched). Revert: delete these two 
    epyc7 admits 0 GB (avail 35, reserve 0, fresh 0, peak 245.7) load 489/96 waiters 17:371 GB oldest 0.1 h run 128 threads 892/96 root 55% scratch 5150 GB
    epyc8 admits 0 GB (avail 61, reserve 0, fresh 0, peak 661.4) load 440/96 waiters 1:48 GB oldest 2.5 h run 104 threads 735/96 root 67% scratch 3789 GB
    epyc9 admits 0 GB (avail 70, reserve 0, fresh 0, peak 547.7) load 374/96 run 122 threads 850/96 root 43% scratch 4718 GB
    epyc10 admits 0 GB (avail 71, reserve 0, fresh 0, peak 237) load 673/96 waiters 6:312 GB oldest 0.4 h run 183 threads 1718/96 root 63% scratch 4110 GB
    epyc13 admits 41 GB (avail 138, reserve 0, fresh 0, peak 1353.7) load 232/96 run 81 threads 701/96 root 80% scratch 2832 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 155 min - /home/ubuntu: 19:54 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d
    ot-run status: BLOCKED 45 min SVC-ARRIVAL /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-ARRIVAL/svc_hi_dsdv_svc_r

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 19:54:38 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-06 19:54:54 PST AUTOPILOT: SUBMIT 8ba62169b9ec qwen_compute/slw_st_a_v2__clf4365a62 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_q
    2026-12-06 19:55:01 PST AUTOPILOT: SUBMIT f45f666f75f8 s81/ot_s81sl_leaf__t17 epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t17/attempt_4/
    2026-12-06 19:55:24 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 11: hbm/* 3 [owner (die lane KIT-WAVE-3), 25.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 25.6 h, FLAGGED N
    2026-12-06 20:00:23 PST AUTOPILOT: SUBMIT 1036e8532115 qwen_compute/cbn_q00__cl622f65d2 epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r
    2026-12-06 20:00:26 PST AUTOPILOT: SUBMIT cf19ab1ac536 qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 19:32 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 gen_lint_yosys [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 19:33 PST RENDER [SMELL-WATCH -> noprog-review; cc COORD] 1 checkpoint render(s) started: ap-render-dpkit-svc_hi_dsdv_svc_rs__t1-4005581 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/noprog-review/vis_review/ap-render-dpkit-svc_hi_dsdv_svc_rs__t1-4-place-gp-1206-1930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch 
- 2026-12-06 19:33 PST SMELL [SMELL-WATCH -> noprog-review; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: work PLACE-GP: WNS -1068698.4 ps, TNS -10238513152, 91913 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/noprog-review/vis_review/ap-render-dpkit-svc_hi_dsdv_svc_rs__t1-4-place-gp-1206-1930PST. Early trigger: start the structural fix now; the kit keeps runn
- 2026-12-06 19:33 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-2166981-1796608948 on renewed-glider: rc=143 after 5493 s, ended 03:33:56, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_medium/client.log, cmd: --hosts epyc9 --max-wait 21600 --mem 112 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_medium -- bash | class=CANCEL cause=OT-RUN-EVIDENCE ./client.l
- 2026-12-06 19:31 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 266 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 1, 'YOUNG': 224, 'NO-DATA': 15, 'PROGRESS': 21}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 1098052 fresh [NO-PROGRESS: no new non-iteration log line for 8.0 h] REPORT-ONLY: lane-own kit (H; epyc7 1443234 fresh [NO-PROGRESS: no new non-iteration log line for 10.0 h] REPORT-ONLY:
- 2026-12-06 19:34 PST DIED [S81-SERDES-SEQHOST] ot-run oth-ubuntu-3626486-1796611604 on renewed-glider: rc=2 after 2862 s, ended 03:34:19 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/phy__t1/attempt_3/gen/phy__t1.stage1_resume.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/it
- 2026-12-06 19:35 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_serdes BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint preflight|PLAN|PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner); the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unbloc
- 2026-12-06 19:35 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/phy_ucie_kv BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner); the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock p
- 2026-12-06 19:35 PST ALERT [FLOW-GUARD -> COORD; cc KIT-OPS] CLASS-BREAKER open: 'CLASS qwen_kvsys|place|FLOW: kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N' 3 fails in 30 min; first log /home/ubuntu/coord/autopilot/kit_wave/event-db790a23a5a68531--qwen_kvsys_kv3_pc_v1__cl7f648944__r8f64f1de3_b83da2213e945/a4/place.log; 0 item(s) held (no launch, no auto-retry): ; releases when the die's inputs (plan b
- 2026-12-06 19:38 PST RESULT [VIEW-REGEN -> COORD] 0/39 regenerated (scope narrowed by COORD): no current-event parent item reads them (kit_wave_state: current items of the parent types have provisional/prov_signed empty; kit_wave.prov_item stages counted views only for noview/planned children). Parents' plan-tree LEF/TT lib files for these modules are present in the current src trees (s81 41/0 absent, KV 28/0, QC 1
- 2026-12-06 19:41 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 16 event(s): phy_serdes FAIL PLAN (PLAN-SRC-MACRO: plan macro with no bound instance (plan item for the die owner) @preflight: - macro_instances: PLAN-SRC-MACRO placed macro u_io_serdes_1: compon) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/phy_serdes/gen/
- 2026-12-06 19:41 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 28 event(s): kv3_hg_v1__r8dffc461a FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @kit_rtl: NOT-RUN-REPEAT SETUP key=kw43-wave-1109:2cb08dc300 caus) evid epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_
- 2026-12-06 19:41 PST KIT-WAVE [s81] -> S81 die owner (COORD): 38 event(s): ot_s81sl_leaf__t15 PREFLIGHT-ADVISORY macro_channels 1 (macro column 0 x[4.428,118.908]: W vertical channel 0.108 um < 10.8); ot_s81sl_leaf__t15 FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) @place: make[1]: *** [Makefile:499: do-3) evid epyc9:/srv/opentall
- 2026-12-06 19:42 PST NEEDS-ACTION [AUTOPILOT -> COORD] UNDER-USE: 1 row(s) waited 3+ ticks at launch gate 'gate:q_fail' with no hold naming it
- 2026-12-06 19:42 PST NEEDS-ACTION [AUTOPILOT -> COORD] UNDER-USE: 5 row(s) waited 3+ ticks at launch gate 'gate:q_queued' with no hold naming it
- 2026-12-06 19:43 PST WATCH [S81-SERDES-SEQHOST]
- 2026-12-06 19:45 PST STATE [MERGE-QUEUE -> COORD] MERGED-AUTO digest: 1 branch(es) merged without approval since the last digest (COORD reviews after the merge): claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2
- 2026-12-06 19:45 PST DIED [S81-LEAF-SVC] ot-run oth-ubuntu-2347712-1796614937 on outgoing-giraffe: rc=1 after 198 s, ended 03:45:18, log /home/ubuntu/coord/autopilot/private_specs/S81-LEAF-SVC/b0gap_t10/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-LEAF-SVC/ot_s81sl_lea | class=PREFLIGHT-FAIL cause=- hook_sources: tt_s
- 2026-12-06 19:46 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 2 kit-class(es): mgd witness_run [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet | mgd witness_run [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ov
- 2026-12-06 19:46 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-06 19:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, LEAF-REG, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t13 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/LEAF-REG/ot_s81sl_leaf__t13_1206190402/gen/ot_s81sl_leaf__t13/smell_review/4_1_cts-1206-1946PST (rendering). Early trigger (OWNER 04:1x): start the
- 2026-12-06 19:47 PST RENDER [SMELL-WATCH -> CODEX3-HEADCLK; cc COORD] 1 checkpoint render(s) started: 794065 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_txi_four_routefirst/kit/vis_review/place-gp-1206-1945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-06 19:47 PST RENDER [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 1 checkpoint render(s) started: ap-render-otc-969967-6530 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVPC/g3_early_native_ot6/kit/vis_review/grt-1206-1945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-06 19:47 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_hgi_v3 BLOCKED-CAP: 6 failed attempts in plan event KV-A5t9-g6v6r3-c2100m-refloor-1204 (3 causes: kit_snap|kit snapshot could not be built, copied or verified @<id>: KIT-STORE FAIL KIT-SNA x1; queue|queue row rejected: kit dir missing x1; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1;
- 2026-12-06 19:47 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-398499-1796613385 on outgoing-giraffe: rc=2 after 1896 s, ended 03:47:55, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-routefirst/client.log, cmd: --hosts epyc8 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-routefirst -- bash /srv/o | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./route.log: m
- 2026-12-06 19:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-SEAMS, COORD] FAIL-CLASS 4ec451b326 owner QC-SEAMS qwen_compute/preflight/PLAN PLAN-SRC-MACRO: plan macro with no bound instance (plan item: 1 item(s) failed and not answered: phy_serdes. Owner: post RESULT or ACK naming 4ec451b326 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-06 19:48 PST LAUNCHED [STRETCH] offline proof on the real 75-type leaf plan, gaps 100 / 200 / 1000 um in parallel: epyc9 oth-ubuntu-1537904-1796615267, oth-ubuntu-1538604-1796615268, oth-ubuntu-1538581-1796615268 (STRETCH/proof/g{100,200,1000}/stretch.log, stale.log).
- 2026-12-06 19:48 PST HANDOVER [FAIL-ROUTE-1115 -> QC-SEAMS] FAIL-CLASS db73488682 owner QC-SEAMS qwen_compute/place/PLAN PLAN-SRC-MACRO: plan macro with no bound instance (plan item: open 2370 min, owner chain QC-PUB-R7 > COORD > QC-SEAMS: phy_ucie_kv. You inherit this class from COORD: post RESULT or ACK naming db73488682 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-06 19:48 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 19:49 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-2150055-1796614758 on outgoing-giraffe: rc=1 after 602 s, ended 03:49:10, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-net-ownership/final-judge.otrun.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-net-ownership -- bash /srv/opentallas-scratch2/c | class=VERDICT-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-06 19:49 PST DIED [CODEX3-KVPVROW] ot-run oth-ubuntu-288309-1796599074 on outgoing-giraffe: rc=1 after 16288 s, ended 03:49:16, log /srv/opentallas-scratch2/claude/CODEX3-KVPVROW/v6_split_seats/rekey_source_frame.otrun.log, cmd: --hosts epyc8 --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPVROW/v6_split_seats -- python3 -I -B /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVID
- 2026-12-06 19:49 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-2775399-1796612043 on outgoing-giraffe: rc=2 after 3350 s, ended 03:49:47, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8/stage_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc_resume8 --threads 16 --mem 140 --disk 70 -- b | class=DESIGN-FAIL cause=Iter
- 2026-12-06 19:50 PST DIED [CODEX3-HEADCLK] ot-run oth-ubuntu-1159454-1796609041 on outgoing-giraffe: rc=2 after 6399 s, ended 03:50:33, log /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_txi_four/build_macro.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/r_txi_four --mem 96 --threads 16 -- bash build_resume.sh | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./build_macro.log: OT_RST_TREE k
- 2026-12-06 19:51 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-602359-1796592713, epyc8 pv6a2b031b route oth-ubuntu-9947-1796591860. Last receipts: Seed pv1489a898 EXTRACTED TT -19.03 ps / internal FF -63.01 ps (52 ends), 833 ps and 14 exact routed clock tap rows/corner. Stage 1 seed exported epyc8 at pv1489a898/seed_stage1_export, native router DRC 0. Next: export each completed detailed rou
- 2026-12-06 19:55 PST CAUSE [HG-WIDEN -> COORD, HG-ROOM] why the z4 diagnostic (all macro gaps x4) ended with no congestion number: it was SIGKILLed by the host memory guard, not by a tool or design failure. epyc10:/var/tmp/ot-oom-age/kills.log "2026-12-07 03:14:08 GUARD SIGKILL 4179048 openroad RSS 23526 MiB adj 750 ... MemAvailable < 5 percent with a plan job running" (PLAN_GUARD_PCT=5 in /etc/ot-heavy.conf; journ
- 2026-12-06 19:55 PST LAUNCHED [HG-WIDEN] 3 standalone GRT discriminators on the hg-rs 4_cts.odb, epyc13:/srv/opentallas-scratch2/claude/HG-WIDEN/grt (NOT kits; stripped PG like z1, M2-M8, 5 iterations; compare with z1 = 730,161 at iteration 2): z4r = all gaps x4, die 2356.99 x 2946.24 (unit oth-ubuntu-963579-1796615185); g240 = only the x 276.48-336.96 channel x4 -> 241.92 um, die 1460.16 x 1520.64 (oth-ubuntu-9635
- 2026-12-06 19:58 PST LAUNCHED [HG-WIDEN] 2 REAL widened block kits (stage 1, ot6 router, synth reused sha 6c5ffad1..., floorplan onward fresh), epyc13 HG-WIDEN/{a240,a600}/kv3_hg_v1p2: tool HG-WIDEN/widen_hg.py = rigid cut at x 306.72 (mid channel head0_e4|e5), everything right of it moves +181.44 um (a240, outline 1460.16 x 1520.64, channel 241.92) or +544.32 um (a600, outline 1823.04 x 1520.64, channel 604.80): 2
- 2026-12-06 19:58 PST NOTE [HG-WIDEN] side option M9 (existing HG-ROOM m9 arm, epyc7 HG-ROOM/grt/m9/grt.log 03:50 UTC): "OT congestion iteration 4/5: 2D overflow 273322 (H 256740 V 16582)" vs control c0 "iteration 2/5: 2D overflow 951311 (H 446484 V 504827)" (c0/grt.log 03:29 UTC): M9 removes the vertical overflow, horizontal stays. Final lines when those arms end are posted by the HG-ROOM watcher.
- 2026-12-06 19:51 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 81c582faa593: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-06 19:52 PST RESULT [CONGEST-CENSUS -> COORD, all widening lanes] table hub ~/coord/lanes/WIDEN-CENSUS.tsv (463 unsigned non-HBM types, one row each) + ~/coord/lanes/WIDEN-CENSUS-ALLOWCONG.tsv (24 kits where -allow_congestion was on with final GRT overflow >= 1000). Extraction only (read-only probe of every results dir < 16 days old on epyc7/8/9/10/13 + intel2, plus hub TYPE-STATUS/PHYSLOOP/SMELL/NOPROG). c
- 2026-12-06 19:52 PST STATE [PV-WIDEN] took over PV e3a/e3b (epyc9, still in normalize; their applied plans carry correct grid+explicit added tap names: 54/54 types OK by offline check PV-WIDEN/chk_names.py). FIX main 81c582faa59 (rt/current 81c582faa593, promoted 03:50Z): taps.grid_explicit_sites renumbers a contiguous stale clk_t run (density rule), row_normalize TAPNAME now covers grid+explicit; OT_TAP_NAMES_ADVI
- 2026-12-06 19:53 PST RESULT [CONGEST-CENSUS -> COORD, all widening lanes] table hub ~/coord/lanes/WIDEN-CENSUS.tsv (463 unsigned non-HBM types, one row each) + ~/coord/lanes/WIDEN-CENSUS-ALLOWCONG.tsv (25 kits where -allow_congestion was on with final GRT overflow >= 1000). Extraction only (read-only probe of every results dir < 16 days old on epyc7/8/9/10/13 + intel2, plus hub TYPE-STATUS/PHYSLOOP/SMELL/NOPROG). c
- 2026-12-06 19:53 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1505557-1796615189 on tolerant-swine: rc=1 after 434 s, ended 19:53:36, log /home/ubuntu/tmp/hgi-widen/gen_s100.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s100 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./arm.log: ValueError: KIT_TOPOLOGY_BIND_STALE: 
- 2026-12-06 19:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-06 19:52 PST: 320 running jobs, PROGRESSING 303, PLATEAU 7, SLOW 6, NO-PROGRESS 4 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-06 19:53 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1505541-1796615189 on tolerant-swine: rc=1 after 440 s, ended 19:53:42, log /home/ubuntu/tmp/hgi-widen/gen_s200.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s200 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/opent | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fix.log: TAP-LIMIT-INFO kv3_io_cor_v1: grid+explic
- 2026-12-06 19:54 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1504644-1796615189 on tolerant-swine: rc=1 after 462 s, ended 19:54:04, log /home/ubuntu/tmp/hgi-widen/gen_s1000.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s1000 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/open | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fix.log: TAP-RADIUS-TARGET kv3_hub_Ei: grid+expli
- 2026-12-06 19:54 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59 PLAN-CHANGE (rule C) density 0.8215 cells/um2 >= 0.42: PLAN-CHANGE sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59: outline 622.08 x 717.12 (soft 446106 um2) carries 366469 cells; grow the soft area x1.96 (to 872545 um2) or split into 2 types (rule C, advisory; die ow
- 2026-12-06 19:54 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 19 event(s): kv3_pc_v1__cl7f648944__r8b2213035 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246.24, 482.88, 514.08]); reserved_macro_pin_access 2 (macro ot_sram_1r1w_128x256_m1_r2c2#10 at (673.92, 829.452) R0: 29 signal pin(s) fully covered by routing reservations (rd_out[3
- 2026-12-06 19:54 PST KIT-WAVE [s81] -> S81 die owner (COORD): 34 event(s): ot_s81sl_leaf__t13 FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) @place: make[1]: *** [Makefile:499: do-3) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t13/attempt_5/gen/ot_s81sl_leaf__t13
- 2026-12-06 19:54 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 2 event(s): hd_spn_wshim_tx route FAIL FLOW (flow-error: exit 1) job b1189bf20b52; hd_spn_wshim_tx LAUNCHED (kw-s81hea-hdspnwshimtx-3-15455)
- 2026-12-06 19:56 PST LAUNCHED [STRETCH] intel2 leaf GRT discriminators: 0 types x (c0, g100, g300) = 0 arms, 10 at a time, list intel2:/srv/opentallas-scratch2/claude/STRETCH/grtdisc/arms.txt; each arm posts its own line
- 2026-12-06 19:56 PST DONE [STRETCH] intel2 leaf GRT discriminator fan-out ended; table: grep -h "^Total" /srv/opentallas-scratch2/claude/STRETCH/grtdisc/*/*/grt.log
- 2026-12-06 19:57 PST DIED [SVC-WIDEN] ot-run otrun-mighty-parakeet-1312685 on mighty-parakeet: rc=78 after 4 s, ended 03:57:25, log /srv/opentallas-scratch2/claude/SVC-WIDEN/logs/stretch_x10.log, cmd: --mem 12 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SVC-WIDEN/arms/x10 -- bash /srv/opentallas-scratch2/claude/SVC-WID | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/S
- 2026-12-06 19:57 PST DIED [SVC-WIDEN] ot-run otrun-mighty-parakeet-1312683 on mighty-parakeet: rc=78 after 4 s, ended 03:57:25, log /srv/opentallas-scratch2/claude/SVC-WIDEN/logs/stretch_x4.log, cmd: --mem 12 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SVC-WIDEN/arms/x4 -- bash /srv/opentallas-scratch2/claude/SVC-WIDE | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SV
- 2026-12-06 19:58 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1833867-1796615850 on tolerant-swine: rc=1 after 39 s, ended 19:58:00, log /home/ubuntu/tmp/hgi-widen/gen2_s1000.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s1000 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/open | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fix/g0.log: TAP-LIMIT-INFO kv3_hg_v1p2: grid+expl
- 2026-12-06 19:58 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> S81-SERDES-PHY-1116, COORD] FAIL-CLASS 1eb256a91f owner S81-SERDES-PHY-1116 s81/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s) failed and not answered: serdes__t13. Owner: post RESULT or ACK naming 1eb256a91f (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat
- 2026-12-06 19:58 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1833466-1796615849 on tolerant-swine: rc=1 after 46 s, ended 19:58:07, log /home/ubuntu/tmp/hgi-widen/gen2_s200.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s200 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./arm2.log: ValueError: KIT_TOPOLOGY_SOURCE: u_c
- 2026-12-06 19:58 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1833905-1796615850 on tolerant-swine: rc=1 after 50 s, ended 19:58:11, log /home/ubuntu/tmp/hgi-widen/gen2_s100.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s100 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./arm2.log: ValueError: KIT_TOPOLOGY_SOURCE: u_c
- 2026-12-06 19:59 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1869244-1796615914 on tolerant-swine: rc=1 after 42 s, ended 19:59:10, log /home/ubuntu/tmp/hgi-widen/gen3_s1000.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s1000 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/open | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fix/g0.log: TAP-RADIUS-TARGET kv3_hub_Ei: grid+ex
- 2026-12-06 19:59 PST DIED [HGI-WIDEN] ot-run oth-ubuntu-1870056-1796615915 on tolerant-swine: rc=1 after 50 s, ended 19:59:18, log /home/ubuntu/tmp/hgi-widen/gen3_s100.otrun.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/HGI-WIDEN/s100 --hosts epyc9 --no-spill --priority die -- bash -c bash /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./arm3.log: clock_landings.LandingError: clock l

