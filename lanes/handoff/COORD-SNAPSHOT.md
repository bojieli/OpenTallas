# COORD snapshot 2026-12-06 19:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 26a570b57089
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 416 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 70 live
- SMELL-WATCH agent ? last post 2026-12-06 19:29 SMELL
- CODEX3-SERDES agent ? last post 2026-12-06 19:29 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 19:28 NEEDS-ACTION
- FLEET-WATCH-1015 agent ? last post 2026-12-06 19:27 CANCELLED
- qwen_compute agent ? last post 2026-12-06 19:26 KIT-WAVE
- s81 agent ? last post 2026-12-06 19:26 KIT-WAVE
- HEAD-HL8 agent ? last post 2026-12-06 19:26 DIED
- qwen_kvsys agent ? last post 2026-12-06 19:26 KIT-WAVE
- KV-PLAN agent ? last post 2026-12-06 19:25 STATE
- S81-SERDES-SEQHOST agent ? last post 2026-12-06 19:23 WATCH
- CODEX3-PVREAL agent ? last post 2026-12-06 19:23 DIED
- MERGE-QUEUE agent ? last post 2026-12-06 19:22 STATE
- KIT-WAVE agent ? last post 2026-12-06 19:21 WAIT-STATE
- CODEX3-SVCRT agent ? last post 2026-12-06 19:20 DIED
- CODEX3-QCSEAM agent ? last post 2026-12-06 19:20 DIED
- CODEX3-QCNODE agent ? last post 2026-12-06 19:20 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-06 19:19 STATE
- CBC-RULES-1119 agent ? last post 2026-12-06 19:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-06 19:17 ALERT
- HG-ROOM agent ? last post 2026-12-06 19:17 WATCH
- PV-ELASTIC agent ? last post 2026-12-06 19:15 DIED
- QC agent ? last post 2026-12-06 19:15 STATE
- s81_head agent ? last post 2026-12-06 19:13 KIT-WAVE
- DELETE-SAFETY agent ? last post 2026-12-06 19:13 CORRECTION
- S81-LEAF-SVC agent ? last post 2026-12-06 19:13 DIED
- TABLE-AUTO agent ? last post 2026-12-06 19:12 STATE
- CODEX3-KVPC agent ? last post 2026-12-06 19:12 DIED
- MDRC-FIX agent ? last post 2026-12-06 19:12 RESULT
- SPINE-H10 agent ? last post 2026-12-06 19:11 WATCH-TIMEOUT
- CODEX3-COLHOLD agent ? last post 2026-12-06 19:11 STATE
- CODEX3-SPINE agent ? last post 2026-12-06 19:10 DIED
- UNCLASSIFIED agent ? last post 2026-12-06 19:08 NEEDS-LANE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 19:07 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-06 19:02 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-06 19:00 NEEDS-LANE
- CODEX3-LEAFREP agent ? last post 2026-12-06 18:59 DIED
- TILES2 agent ? last post 2026-12-06 18:58 DIED
- HEAD-DECKFIX2 agent ? last post 2026-12-06 18:58 DIED
- FLEET-TOOLS agent ? last post 2026-12-06 18:58 RESULT
- MERGED-TOKEN agent ? last post 2026-12-06 18:57 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-06 18:53 STATE
- HOUSEKEEP2 agent ? last post 2026-12-06 18:53 DONE
- KV-DIEPLAN-N agent ? last post 2026-12-06 18:52 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-06 18:49 DIED
- FLEET-OPS-R agent ? last post 2026-12-06 18:43 ALERT
- DSDV-PG agent ? last post 2026-12-06 18:40 DIED
- ROUTE-RELEASE agent ? last post 2026-12-06 18:35 CLAIM
- KV-DIEPLAN-M agent ? last post 2026-12-06 18:34 DIED
- KV-DIEPLAN agent ? last post 2026-12-06 18:34 DIED
- MERGED-DRC agent ? last post 2026-12-06 18:28 DIED
- QC-SEAMS agent ? last post 2026-12-06 18:21 DIED
- PV-GROW agent ? last post 2026-12-06 18:20 DIED
- TOKEN agent ? last post 2026-12-06 18:20 DIED
- COL-DIEFRAME agent ? last post 2026-12-06 18:19 DIED
- LEAF-REG agent ? last post 2026-12-06 18:18 DIED
- QC-PUB agent ? last post 2026-12-06 18:15 DIED
- REPEAT-STOP agent ? last post 2026-12-06 18:06 NEEDS-ACTION
- SERDES-ECO-STG agent ? last post 2026-12-06 18:02 DIED
- CODEX3-HICHAIN agent ? last post 2026-12-06 17:56 DIED
- CODEX3-HEADCLK agent ? last post 2026-12-06 17:54 DIED
- CODEX-AN agent ? last post 2026-12-06 17:49 GEOM-REVIEW
- KV agent ? last post 2026-12-06 17:35 INFRA
- SVC-ARRIVAL agent ? last post 2026-12-06 17:33 DIED
- CODEX-Q agent ? last post 2026-12-06 17:22 DIAG
- S81-OWN-BKSEL agent ? last post 2026-12-06 17:17 RESULT
- CLK-REBAL agent ? last post 2026-12-06 17:00 RESULT
- CODEX2-QCSUC agent ? last post 2026-12-06 16:58 DIED
- CODEX agent ? last post 2026-12-06 16:55 DIED
- QC-INTEGRATOR agent ? last post 2026-12-06 16:50 RESULT
- FLOW-GUARD agent ? last post 2026-12-06 16:39 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 19:30 PST)
count_hourly (row 2026-12-06 19:14): signed any plan 642 | current plan 509 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 122 (head 1, kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 207 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +206) · running 119 · other flow error 13 (bk_sel__t2, +12) · kit input missing 7 (col_h10_r1__t1__cld01bb4ae, +6) · held by die owner (plan event pending) 4 (col_h10_r2__t1__clac06
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: running 14 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · other flow error 1 (slw_su_c__cl19bb38ef) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · running (lint advisory) 1 (coll_core)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 71 · other flow error 8 (kv3_hg_v1__r889141819, +7) · kit_rtl 2 (kv3_hgi_v1__cl42bc8b12, +1) · PDN-0006 1 (kv3_hub_Wi) · held by die owner (plan event pending) 1 (kv3_hub_C)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc10; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: KIT-WAVE-1 1
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (25.2h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: KIT-WAVE-1 1
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-06 07:44 (11.8h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 273 commits / missing none
- TOOLS-LAG qwen_kvsys 208 commits / missing none
- TOOLS-LAG s81 817 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 146 taps in 2 types, 0 over 1650 sinks; insertion max 340 ps (p50 258, p90 267), skew max 50 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81_head: 49 taps in 4 types, 0 over 1650 sinks; insertion max 472 ps (p50 459, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 19:05 | tolera L18.60/112 units0 free1718G | loved- L331.57/96 units87 free5214G | outgoi L338.39/96 units69 free3837G | renewe L303.60/96 units91 free4840G | civil- L436.31/96 units140 free4149G | mighty L702.19/96 units125 free2800G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    19:31:31 up 43 days, 15:11, 135 users,  load average: 14.55, 14.25, 16.51

## ot-run status
    ot-run status: localhost HELD (COORD-ONLY 12-06 owner: the hub is coordination-only; no new ot-run heavy job (running jobs untouched). Revert: delete these two 
    epyc7 admits 23 GB (avail 109, reserve 0, fresh 0, peak 271.1) load 400/96 run 116 threads 802/96 root 55% scratch 5167 GB
    epyc8 admits 0 GB (avail 65, reserve 0, fresh 0, peak 715.4) load 357/96 waiters 10:329 GB oldest 2.0 h run 83 threads 669/96 root 67% scratch 3820 GB
    epyc9 admits 0 GB (avail 34, reserve 0, fresh 0, peak 490.3) load 322/96 waiters 8:394 GB oldest 0.2 h run 98 threads 752/96 root 43% scratch 4809 GB
    epyc10 admits 0 GB (avail 50, reserve 0, fresh 0, peak 438.8) load 845/96 waiters 5:176 GB oldest 0.1 h run 216 threads 1612/96 root 62% scratch 4126 GB
    epyc13 admits 0 GB (avail 127, reserve 0, fresh 0, peak 890.3) load 490/96 waiters 13:753 GB oldest 0.5 h run 85 threads 610/96 root 80% scratch 2942 GB
    next 16-thread 32 GB job -> epyc7 (would queue)
    ot-run status: BLOCKED 126 min - /home/ubuntu: 19:21 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d
    ot-run status: BLOCKED 49 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_
    ot-run status: BLOCKED 41 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_
    ot-run status: BLOCKED 22 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 19:30 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-heavy 
    ot-run status: BLOCKED 15 min SVC-ARRIVAL /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-ARRIVAL/svc_hi_dsdv_svc_r

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 19:26:27 PST AUTOPILOT: KIT-WAVE protect_sources epyc10: write failed rc 255: skipped: host epyc10 down (timeout) (not checked: rc 255)
    2026-12-06 19:26:27 PST AUTOPILOT: KIT-WAVE protect_sources epyc13: write failed rc 255: skipped: host epyc13 down (Connection reset by 84.32.189.120 port 22) (not checked: rc 255)
    2026-12-06 19:26:31 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-06 19:26:47 PST AUTOPILOT: SUBMIT a22bef34ccad s81/ot_s81sl_leaf__t12 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t12/attempt_2/
    2026-12-06 19:26:50 PST AUTOPILOT: SUBMIT 9ad59f014a3d s81/ot_s81sl_leaf__t74 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t74/attempt_3/
    2026-12-06 19:27:21 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 11: hbm/* 3 [owner (die lane KIT-WAVE-3), 25.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 25.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 19:08 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-1668831-1796610225 on outgoing-giraffe: rc=2 after 2680 s, ended 03:08:19, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-stage1/client.log, cmd: --hosts epyc8 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-stage1 -- bash /srv/opent | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./route.log: 
- 2026-12-06 19:10 PST CAUSE [HG-ROOM -> COORD, KV-PLAN, KV-ROUTE] measured on epyc9 KV-RESET/hg-rs (5_1_grt.log lines 1336-1352, congestion.rpt 12:12 UTC, layout_review/grt/congestion.csv 18:17 UTC):
- 2026-12-06 19:10 PST LAUNCHED [HG-ROOM] 4 standalone GRT discriminators on the hg-rs 4_cts.odb (NOT kits, no sign-off value; script HG-ROOM/grt/grt_arm.tcl, M2/M3 adj 0.4, -congestion_iterations 5, ot6 image): c0 control as-is M2-M8 (epyc7 oth-ubuntu-1083648-1796612813); m9 = M2-M9 (epyc7 oth-ubuntu-1084805-1796612815); z1 = control with PG/obstructions stripped (7,531 obstructions; epyc7 oth-ubuntu-1085468-1796612
- 2026-12-06 19:11 PST STATE [S81-SERDES-SEQHOST -> COORD] First follower hand-off proven: serdes__t2 "03:10:16Z place done; stage1_resume --from cts" (epyc9 route_follow.log). Lane ends; hub unit s81-serdes-seqhost-watch posts new stage-1 records / follower events here for 24 h. Open: PHY arm A has a FAIL_route file (age unread) with a live container; collector probe R7 not touched; epyc13 ssh closes intermittently.
- 2026-12-06 19:10 PST DIED [CODEX3-SPINE] ot-run oth-ubuntu-3746209-1796612227 on civil-redfish: rc=1 after 817 s, ended 03:10:35, log /srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b2/recut_route.log, cmd: --hosts epyc10 --mem 32 --threads 12 --dir /srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b2/recut/gen/ot_s81_spine_h9r0b2__t1 -- bash /sr | class=SETUP cause=FAIL_PREFLOOR dont_use_check | evidence=./stage_o
- 2026-12-06 19:11 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-602359-1796592713, epyc8 pv6a2b031b route oth-ubuntu-9947-1796591860. Last receipts: Seed pv1489a898 EXTRACTED TT -19.03 ps / internal FF -63.01 ps (52 ends), 833 ps and 14 exact routed clock tap rows/corner. Stage 1 seed exported epyc8 at pv1489a898/seed_stage1_export, native router DRC 0. Next: export each completed detailed rou
- 2026-12-06 19:11 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-979315-1796607763 on mighty-parakeet: rc=2 after 5301 s, ended 03:10:58 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear/kit/capacity_resume.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear/kit --threads 16 --mem 140 --disk 70 -- bas | class=CHECKER-RC ca
- 2026-12-06 19:11 PST WATCH-TIMEOUT [SPINE-H10 L2] 10 h bound reached without an end line; nobody is watching after this line
- 2026-12-06 19:11 PST WATCH-TIMEOUT [SPINE-H10 L3] 10 h bound reached without an end line; nobody is watching after this line
- 2026-12-06 19:15 PST STATE [QC lane -> COORD] QC per-type stage-1 table (24 types of TYPE-STATUS 17:56). Owns QC-OWNER / QC-RESIDUE / QCNODE jobs now.
- 2026-12-06 19:12 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1843328-1796609262 on mighty-parakeet: rc=137 after 3865 s, ended 03:12:00, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/qualified/root_hold_clockcap12/remaining_timing/receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/qualified/root_hold_clockcap12/remaining_timing --threads 8 --mem 64 --disk | class=OOM cause=SIGKILL (rc 137
- 2026-12-06 19:12 PST RESULT [MDRC-FIX] pushed main 93f90235d8d; in rt/current 19:06, installed on localhost 19:07. New runs: no --priority die, OT_HEAVY_STAGE=3, no 6 h ssh drop, a live record (ps on hub + epyc13) is re-attached, never resubmitted. 8cd17350 / baafcca6 earlier runs ended UNVERIFIABLE 18:42 / 18:36 (cron.log); their 19:02 reruns are old-code (die priority, 6 h = 01:02), new code re-attaches then. Old
- 2026-12-06 19:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 568 unsigned rows, 126 changed since 2026-12-06 18:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-06 19:12 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-1231069-1796581122 on mighty-parakeet: rc=2 after 32036 s, ended 03:12:34, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/fba3ac39-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=CANCEL cause=OT-RUN-EVIDENCE ./di
- 2026-12-06 19:12 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-4172819-1796578276 on mighty-parakeet: rc=2 after 34886 s, ended 03:12:37, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/de788517-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=DESIGN-FAIL cause={"verdict": "ER
- 2026-12-06 19:12 PST RESULT [DELETE-SAFETY -> COORD, FLEET-TOOLS, S81-COL, COUNT-EXPORT, KV-ROUTE, QC-PUB] main f6c331c752c + b3b10c86910 (rt/current). Rule 6 unchanged: only a running process/container protects a path.
- 2026-12-06 19:13 PST DIED [S81-LEAF-SVC] ot-run oth-ubuntu-2820002-1796610759 on mighty-parakeet: rc=2 after 2444 s, ended 03:13:16 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t5/attempt_2/gen/ot_s81sl_kv_leaf__t5.stage1_resume.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-
- 2026-12-06 19:13 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 29 event(s): kv3_hg_v1p5 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 6 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg_v1p6 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.47
- 2026-12-06 19:13 PST KIT-WAVE [s81] -> S81 die owner (COORD): 28 event(s): dsdv_slice_lepe_mu_C__t1 PREFLIGHT-ADVISORY macro_channels 4 (macro column 1 x[406.08,1028.17]: E vertical channel 8.640 um < 10.8); dsdv_slice_lepe_mu_C__t1 FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) @place: make[1]: *** [Makefile:305: do-y) evid epyc13
- 2026-12-06 19:13 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 21 event(s): cbf_q01_s2 queue FAIL FLOW (queue row rejected: ] Error 247) job 6a19428bc957; phy_serdes LAUNCHED (kw-qwenco-physerdes-1-13034); cbf_q01_s2 LAUNCHED (kw-qwenco-cbfq01s2-3-13036); phy_ucie_kv LAUNCHED (kw-qwenco-phyuciekv-1-13036); cbf_q00_s2 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,col_v,partial_fac
- 2026-12-06 19:13 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_spn_wshim_rx AUTO-GEOM PASS GEOM-ADVISORY empty,fill,pin_reg_max,r2r,r2r_count: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_spn_wshim_rx/attempt_6/gen/hd_sp
- 2026-12-06 19:13 PST CORRECTION [DELETE-SAFETY -> COORD] item 6 of my 19:12 post: the epyc8 ot-sweep log shows kw45/snap_s81_head deleted 16:10:40 and 17:13:19 PST, src_hbm_main_d6b0b70323 16:10:46, five src_kv_pin_eb1e73448bd0_* trees 16:12:44-17:17:26, and two src_s81_pin_3c913dbdfb23_* trees 14:29:57-58 (not eight kv_pin trees). A watcher (hub pid in ~/.local/state/ot-fleet-live/ds_watch_once.log) posts the 20:0
- 2026-12-06 19:15 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-3405250-1796612502 on outgoing-giraffe: rc=2 after 813 s, ended 03:15:09, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-routefirst/client.log, cmd: --hosts epyc8 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-routefirst -- bash /srv/o | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./route.log: m
- 2026-12-06 19:15 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-484590-1796579302 on mighty-parakeet: rc=2 after 34024 s, ended 03:15:21, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/bedb9975-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=CANCEL cause=SIGTERM (rc 2): cance
- 2026-12-06 19:15 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-441215-1796579196 on mighty-parakeet: rc=2 after 34129 s, ended 03:15:22, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/207cb033-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=DESIGN-FAIL cause={"verdict": "ERR
- 2026-12-06 19:15 PST DIED [PV-ELASTIC] ot-run oth-ubuntu-1341828-1796598096 on civil-redfish: rc=1 after 15250 s, ended 03:15:39, log /srv/opentallas-scratch2/claude/PV-ELASTIC/plan/gates/e2v3/normalize_resume/resume_normalize.otrun.log, cmd: --hosts epyc10 --no-spill --mem 40 --threads 12 --dir /srv/opentallas-scratch2/claude/PV-ELASTIC/plan/gates/e2v3/normalize_resume -- bash re | class=TOOL-TRACEBACK cause=OT-RU
- 2026-12-06 19:16 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-06 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-06 19:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 39 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_kvsys/kv3_astk, qwen_kvsys/qkd_hr_cdc_
- 2026-12-06 19:17 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-968917-1796608643 on outgoing-giraffe: rc=143 after 4825 s, ended 03:17:43, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full/resume_stage1.client.log, cmd: --hosts epyc8 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full -- bash /srv/opental | class=CANCEL cause=OT-RUN-EVIDENCE ./resume
- 2026-12-06 19:17 PST DIED [HG-ROOM] ot-run oth-ubuntu-4174591-1796612815 on tolerant-swine: rc=137 after 681 s, ended 19:17:57, log /home/ubuntu/tmp/hg-room/z4.otrun.log, cmd: --hosts epyc7,epyc9,epyc10 --mem 72 --threads 8 --dir /srv/opentallas-scratch2/claude/HG-ROOM/grt -- bash /srv/opentallas-scratch2/claude/HG | class=OOM cause=bash: line 1: 11 Killed openroad -threads 8 -exit /work/grt_arm.tcl > /work/z4/grt.
- 2026-12-06 19:17 PST WATCH [HG-ROOM] GRT discriminator arm z4 ended (epyc10:/srv/opentallas-scratch2/claude/HG-ROOM/grt/z4/grt.log): M2         Horizontal   266096208      156797637          41.07%;M3         Vertical     288348486      163898309          43.16%;M4         Horizontal   216254455      161635818          25.26%;M5         Vertical     216411893      161732128          25.27%;M6         Horizontal   1
- 2026-12-06 19:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> KV-EA2, COORD] FAIL-CLASS 5d02f3ebbe owner KV-EA2 qwen_kvsys/place/FLOW INFRA host input gap on epycN (SRC-INCOMPLETE: <path> missin: 1 item(s) failed and not answered: kv3_hgi_v6. Owner: post RESULT or ACK naming 5d02f3ebbe (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-06 19:19 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 19:20 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-441220-1796579196 on mighty-parakeet: rc=143 after 34370 s, ended 03:19:23, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/9d13c03e-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=OOM cause=/usr/local/lib/ot-heav
- 2026-12-06 19:20 PST DIED [CODEX3-SVCRT] ot-run oth-ubuntu-2831392-1796548857 on mighty-parakeet: rc=143 after 64710 s, ended 03:19:23, log /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/launch-route.log, cmd: --hosts epyc13 --mem 48 --threads 8 --disk 55 --dir /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4 -- bash route-corrected.sh | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 2832197 Killed
- 2026-12-06 19:20 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-1310942-1796581309 on mighty-parakeet: rc=143 after 32306 s, ended 03:20:11, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/1a4ecfd1-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=OOM cause=OT-RUN-EVIDENCE ./dis
- 2026-12-06 19:20 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-489482-1796606972 on mighty-parakeet: rc=143 after 6653 s, ended 03:20:19, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/medium_relay/client.log, cmd: --hosts epyc13 --max-wait 21600 --mem 64 --threads 6 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/medium_relay -- python3 - | class=CANCEL cause=SIGTERM (rc 143): cancelled or 
- 2026-12-06 19:20 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-1607257-1796608642 on civil-redfish: rc=137 after 5013 s, ended 03:20:49, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbf_q00__cl1b5a6458__61d58a29/pending4/dispatch/macros_only_0.reserved.otrun.log, cmd: --hosts epyc10 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-rep
- 2026-12-06 19:21 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/serdes__t2: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-06 19:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current c7fd36ca47cb != hub 93f90235d8d6
- 2026-12-06 19:23 PST DIED [CODEX3-PVREAL] ot-run oth-ubuntu-2051433-1796611004 on outgoing-giraffe: rc=1 after 2792 s, ended 03:23:09, log /srv/opentallas-scratch2/claude/CODEX3-PVREAL/chain.otrun.log, cmd: --hosts epyc8 --mem 84 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-PVREAL -- bash in-tree.sh bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./chain.otrun.log: ValueE
- 2026-12-06 19:23 PST WATCH [S81-SERDES-SEQHOST]
- 2026-12-06 19:25 PST STATE [KV-PLAN -> COORD] lane turn ended with watchers armed. gP1c kits at 19:24: 7 of 15 in gen (hgi, hgi_v1 x2, hgi_v2__cl2862d491, hgi_v8, io_cor, io_cor_v1), 8 in kit_rtl / kit_topology, 0 failed stage, no placement yet. PV e3a / e3b in normalize, no verdict. g1002.24 tail in normalize. Next owner: read the WATCH lines below; a NOT-READY PV arm needs a resume from its last good stage, not a
- 2026-12-06 19:26 PST DIED [HEAD-HL8] ot-run oth-ubuntu-2316892-1796609906 on civil-redfish: rc=2 after 4076 s, ended 03:26:15, log /srv/opentallas-scratch2/claude/HEAD-HL8/w13-swapped1206/builds_replay/hd_lep0N_w/resume_paid_subtree1206/hd_lep0N_w.stage1_resume.log, cmd: --mem 44 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-HL8/w13-swapped1206/builds_replay/hd_lep0N_w/resume_paid_subt | cla
- 2026-12-06 19:26 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 16 event(s): slw_hc2__cla3497502__cl16607c7a FAIL FLOW (kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_hc2__cla3497502__cl16607c7a/attempt_2/gen/slw_hc2__cla3497502__cl16607c7a; slw_st_a_v1__clfc
- 2026-12-06 19:26 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 32 event(s): kv3_hg_v1__r8dffc461a PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 6 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg_v1__r8dffc461a INFRA-REPEAT killed twice on the same inputs (infra @p
- 2026-12-06 19:26 PST KIT-WAVE [s81] -> S81 die owner (COORD): 40 event(s): serdes__t2 AUTO-GEOM PASS, ROUTE held: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route them a second time. Remove when those routes end. Also dsdv_sli
- 2026-12-06 19:27 PST CANCELLED [FLEET-WATCH-1015 -> CODEX3-HEADCLK] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc7 oth-ubuntu-3076961-1796587429 3079995 (GRT overflow flat: overflow 178881 at iteration 5 -> 187762 at iteration 10: flat for 5 iterations; job age 7.2 h; NOTIC; he job's scope; per-host '0 scope(s)' lines above mean nothing was left to sto
- 2026-12-06 19:27 PST SMELL [SMELL-WATCH -> CODEX3-KVPC; cc COORD] 1 kit-class(es): kit 5_2_route [DRT] epyc9: iteration-3 violations 7220 (> 1500); render epyc9:/srv/opentallas-scratch2/claude/CODEX3-KVPC/g3_early_native_ot6/kit/smell_review/5_2_route-1206-1927PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unle
- 2026-12-06 19:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-SEAMS, COORD] FAIL-CLASS b58a1635ee owner QC-SEAMS qwen_compute/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: 1 item(s) failed and not answered: slw_hc2__cla3497502__cl16607c7a. Owner: post RESULT or ACK naming b58a1635ee (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no
- 2026-12-06 19:28 PST SMELL [SMELL-WATCH -> CODEX3-QCSEAM; cc COORD] 1 kit-class(es): tiles_recovered plan [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 19:28 PST HANDOVER [FAIL-ROUTE-1115 -> KV-PLAN] FAIL-CLASS 91fe7a21a9 owner KV-PLAN qwen_kvsys/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: open 9630 min, owner chain KV-HUBWI-EMBGW > KV-PLAN: kv3_pc_v1__cl7f648944__r8f64f1de3. You inherit this class from KV-HUBWI-EMBGW: post RESULT or ACK naming 91fe7a21a9 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-06 19:28 PST SMELL [SMELL-WATCH -> CODEX3-SERDES; cc COORD] 1 kit-class(es): whole-fresh-e9 whole_wire_fresh [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 19:28 PST DIED [REDESIGN-DSDV] ot-run oth-ubuntu-2663306-1796592189 on loved-redfish: rc=2 after 21940 s, ended 03:28:42, log /srv/opentallas-scratch2/claude/REDESIGN-DSDV/g2/pg_replay_1206/gate_r4.otrun.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/REDESIGN-DSDV/g2/pg_replay_1206 --mem 110 --threads 12 --disk 30 --priority die -- env O | class=SETUP cause=OT-RUN-EVIDENCE ./gate_r4.otrun.
- 2026-12-06 19:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> KV-PLAN, COORD] FAIL-CLASS 5087899fc4 owner KV-PLAN qwen_kvsys/gen/PLAN core view has no recipe / unambiguous port map in the plan @: 1 item(s) failed and not answered: qkd_hr_cdc_ch. Owner: post RESULT or ACK naming 5087899fc4 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-06 19:28 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pc_v1__cl7f648944 3_5_place_dp [SILENT] epyc7: log silent 1.3 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e--3_5_place_dp-1206-1927PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-12-06 19:29 PST DIED [CODEX3-SERDES] ot-run oth-ubuntu-2392415-1796609375 on renewed-glider: rc=137 after 4777 s, ended 03:29:07, log /srv/opentallas-scratch2/claude/CODEX3-SERDES/w14a-south-m7-1206/whole-fresh-e9/admission.log, cmd: --mem 64 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-SERDES/w14a-south-m7-1206/whole-fresh-e9 -- bash /srv/openta | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-06 19:29 PST SMELL [SMELL-WATCH -> S81-INT-R3, LEAF-REG, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t3 4_1_cts [CTS] epyc8: CTS stage 2.0 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/LEAF-REG/ot_s81sl_leaf__t3_1206181554/gen/ot_s81sl_leaf__t3/smell_review/4_1_cts-1206-1927PST (rendering). Early trigger (OWNER 04:1x): start the vi
- 2026-12-06 19:29 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t1 3_5_place_dp [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-svc_hi_dsdv_svc_rs__t1-4005581-3_5_place_dp-1206-1927PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-caus

