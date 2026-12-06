# COORD snapshot 2026-12-06 10:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: baaa7cd437b7

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 1049 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 89 live
- HEAD-DECKFIX2 agent ? last post 2026-12-06 12:50 REBUILD-STAGE-2
- LEAF-VP2 agent ? last post 2026-12-06 10:55 REPLICATION
- KIT-WAVE agent ? last post 2026-12-06 10:14 CELL-CAP
- UNCLASSIFIED agent ? last post 2026-12-06 10:14 NEEDS-LANE
- FLOW-HEALTH-1 agent ? last post 2026-12-06 10:14 STATE
- DIECLK2 agent ? last post 2026-12-06 10:14 DIED
- CODEX-BINDRIDER agent ? last post 2026-12-06 10:14 DIED
- PV-ELASTIC agent ? last post 2026-12-06 10:13 DIED
- TABLE-AUTO agent ? last post 2026-12-06 10:12 STATE
- KV-EA2 agent ? last post 2026-12-06 10:12 DIED
- KV-EC agent ? last post 2026-12-06 10:12 RESULT
- SPINE-H10 agent ? last post 2026-12-06 10:11 WATCH
- CODEX3-COLHOLD agent ? last post 2026-12-06 10:11 STATE
- FLEET-UTIL agent ? last post 2026-12-06 10:11 DIED
- s81 agent ? last post 2026-12-06 10:09 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 10:09 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 10:08 STATE
- CODEX3-KVPC agent ? last post 2026-12-06 10:08 MEASURED
- CODEX3-HICHAIN agent ? last post 2026-12-06 10:08 DIED
- DSDV-PG agent ? last post 2026-12-06 10:07 AUTO-STATE
- CODEX3-TILES agent ? last post 2026-12-06 10:07 DIED
- MERGE-QUEUE agent ? last post 2026-12-06 10:07 STATE
- STAGE1-PROFILE agent ? last post 2026-12-06 10:07 DIED
- lanes-wt agent ? last post 2026-12-06 10:07 DIED
- COL-FULLROUTE-WATCH agent ? last post 2026-12-06 10:07 STATE
- CODEX2-LEAF74 agent ? last post 2026-12-06 10:06 STATE
- CODEX3-SVCRT agent ? last post 2026-12-06 10:06 UPDATE
- LEAF-REG agent ? last post 2026-12-06 10:05 PROBLEM
- KV-DIEPLAN-S agent ? last post 2026-12-06 10:04 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-06 10:03 DIED
- SMELL-WATCH agent ? last post 2026-12-06 10:02 RENDER
- AUTO-CLEAN agent ? last post 2026-12-06 10:02 ALERT
- CODEX3-QCNODE agent ? last post 2026-12-06 10:02 DIED
- SERDES-ECO-STG agent ? last post 2026-12-06 10:01 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-06 10:00 NEEDS-LANE
- FLEET-WATCH-1015 agent ? last post 2026-12-06 10:00 NOTICE
- LATCH-FLOP agent ? last post 2026-12-06 10:00 CLOSE
- CODEX3-SERDES agent ? last post 2026-12-06 09:59 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 09:58 NEEDS-LANE
- SVC-ARRIVAL agent ? last post 2026-12-06 09:57 DIED
- BIND-TOL agent ? last post 2026-12-06 09:57 CORRECTION
- PV-GROW agent ? last post 2026-12-06 09:56 DIED
- qwen_compute agent ? last post 2026-12-06 09:55 KIT-WAVE
- TILES2 agent ? last post 2026-12-06 09:54 DIED
- HOUSEKEEP agent ? last post 2026-12-06 09:53 RESULT
- KV-DIEPLAN-N agent ? last post 2026-12-06 09:52 DIED
- KV-PVALIGN agent ? last post 2026-12-06 09:51 DIED
- S81-G2G-R4 agent ? last post 2026-12-06 09:49 DIED
- FLOW-GUARD agent ? last post 2026-12-06 09:47 ALERT
- KV-DIEPLAN-M agent ? last post 2026-12-06 09:44 DIED
- SVC-ARRIVAL2 agent ? last post 2026-12-06 09:37 STATE
- LI-ROMREAD agent ? last post 2026-12-06 09:37 DIED
- KV-DIEPLAN agent ? last post 2026-12-06 09:36 DIED
- FLOW-RESUME agent ? last post 2026-12-06 09:34 DIED
- SVC-RTLSTAGES agent ? last post 2026-12-06 09:27 PUSHED
- NOPROG-FIX-1115 agent ? last post 2026-12-06 09:22 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-06 09:22 ALERT
- KV-DIEPLAN-R agent ? last post 2026-12-06 09:21 DIED
- KV-DIEPLAN-J agent ? last post 2026-12-06 09:20 DIED
- REPEAT-STOP agent ? last post 2026-12-06 09:18 NEEDS-ACTION
- CBC-RULES-1119 agent ? last post 2026-12-06 09:17 HOURLY
- PAIR-ELASTIC agent ? last post 2026-12-06 09:15 STATE
- CODEX3-LEAFREP agent ? last post 2026-12-06 09:07 DIED
- CODEX3-QCSEAM agent ? last post 2026-12-06 09:04 DIED
- HEAD-DECKFIX agent ? last post 2026-12-06 09:03 DIED
- QC-PUB agent ? last post 2026-12-06 09:02 STATE
- QC-INTEGRATOR agent ? last post 2026-12-06 09:02 DIED
- HOLD-OVERDUE agent ? last post 2026-12-06 09:00 ALERT
- CODEX3-HEADCLK agent ? last post 2026-12-06 09:00 DIED
- DIECLK agent ? last post 2026-12-06 08:46 DIED
- COL-PLAN2 agent ? last post 2026-12-06 08:39 DIED
- COUNT-INTEG-2 agent ? last post 2026-12-06 08:31 DIED
- SERDES-ECO-STG2 agent ? last post 2026-12-06 08:25 RESULT
- AUTOPILOT agent ? last post 2026-12-06 08:19 NEEDS-ACTION
- CODEX2-SERDES agent ? last post 2026-12-06 08:16 DIED
- CODEX-Q agent ? last post 2026-12-06 08:14 DIED
- KV-REFLOOR2 agent ? last post 2026-12-06 08:10 RESULT
- rtqual3-wt agent ? last post 2026-12-06 08:07 DIED
- RETIRE-FIX agent ? last post 2026-12-06 08:04 DIED
- CODEX3-KVEA agent ? last post 2026-12-06 07:54 STATE
- RTLSTAGES agent ? last post 2026-12-06 07:43 DIED
- CODEX2-QCSUC agent ? last post 2026-12-06 07:38 DIED
- KV-REFLOOR agent ? last post 2026-12-06 07:35 DIED
- HEAD-HL8 agent ? last post 2026-12-06 07:32 DIED
- CODEX-X agent ? last post 2026-12-06 07:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 07:25 NEEDS-ACTION
- LAUNCH-RECONCILE agent ? last post 2026-12-06 07:23 DIED
- COL-PLAN agent ? last post 2026-12-06 07:20 DIED
- VIEW-CANARY agent ? last post 2026-12-06 07:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 10:15 PST)
count_hourly (row 2026-12-06 10:05): signed any plan 640 | current plan 508 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 121 (head 1, kv 14, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 208 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +207) · other flow error 109 (col_h10_r0_p4__t1__pvd11cc58b, +108) · running 25 · kit input missing 7 (col_h10_r1__t1__cld01bb4ae, +6) · held by die owner (plan event pending) 4 (co
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: running 10 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · placed, route held 3 (sle_ctl__cla4f6f12f, +2) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · running (lint advisory) 1 (coll_core)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: other flow error 44 (kv3_hg_v1p3__r81da466fe, +43) · running 32 · kit input missing 3 (kv3_pv_v8e, +2) · running (lint advisory) 2 (kv3_hgi_v1__cl42bc8b12, +1) · PDN-0006 1 (kv3_hub_Wi) · held by die owner (plan event pending) 1 (kv3_hub_C)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (15.9h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (15.9h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: UNCOUNTED-SIGNED 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 158 commits / missing none
- TOOLS-LAG qwen_kvsys 93 commits / missing none
- TOOLS-LAG s81 702 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 248 taps in 2 types, 0 over 1650 sinks; insertion max 340 ps (p50 264, p90 278), skew max 53 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 214 taps in 2 types, 2 over 1650 sinks; insertion max 293 ps (p50 257, p90 268), skew max 56 ps; oversized taps: ins max 249 ps, skew max 56 ps
- TAP-INSERTION s81: 533 taps in 13 types, 0 over 1650 sinks; insertion max 344 ps (p50 257, p90 267), skew max 106 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 10:05 | tolera L91.76/112 units0 free866G | loved- L193.42/96 units49 free3164G | outgoi L154.61/96 units45 free2479G | renewe L229.51/96 units44 free4185G | civil- L499.47/96 units82 free3072G | mighty L143.93/96 units76 free985G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    10:15:25 up 43 days,  5:55, 170 users,  load average: 67.57, 71.23, 75.80

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 115 GB (avail 582, reserve 0, fresh 0, peak 837.8) load 68/112 run 21 threads 167/112 root 81% scratch 1059 GB
    epyc7 admits 60 GB (avail 270, reserve 0, fresh 0, peak 225.8) load 212/96 run 48 threads 556/96 root 61% scratch 3195 GB
    epyc8 admits 75 GB (avail 310, reserve 0, fresh 0, peak 635.9) load 165/96 run 47 threads 434/96 root 67% scratch 2724 GB
    epyc9 admits 61 GB (avail 168, reserve 0, fresh 0, peak 22.5) load 238/96 run 48 threads 478/96 root 62% scratch 4411 GB
    epyc10 admits 7 GB (avail 139, reserve 0, fresh 0, peak 1936.5) load 452/96 waiters 2:32 GB oldest 0.0 h run 88 threads 1154/96 root 76% scratch 3060 GB ONLY --
    epyc13 admits 0 GB (avail 34, reserve 0, fresh 0, peak 434.6) load 158/96 waiters 9:385 GB oldest 0.5 h run 62 threads 440/96 root 76% scratch 973 GB ONLY --dir
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 148 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 146 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 146 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 145 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 145 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 144 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 144 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 144 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 144 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 144 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 144 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 143 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 140 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 138 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 138 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 137 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 136 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 136 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 135 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 135 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 10:14:57 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/svc_lo_dsdv_svc_rs__t1@1: NEEDS-LANE posted
    2026-12-06 10:14:57 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/svc_lo_dsdv_svc_rs__t2@1: NEEDS-LANE posted
    2026-12-06 10:14:57 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/svc_lo_dsdv_svc_rs__t3@1: NEEDS-LANE posted
    2026-12-06 10:14:57 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/svc_lo_dsdv_svc_rs__t4@1: NEEDS-LANE posted
    2026-12-06 10:14:57 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/svc_lo_dsdv_svc_rs__t5@1: NEEDS-LANE posted
    2026-12-06 10:15:20 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 12 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 10:02 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the automatic cleanup timer has not completed a pass for 138 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc13
- 2026-12-06 10:02 PST RENDER [SMELL-WATCH -> ECTLK-REHARDEN; cc COORD] 1 checkpoint render(s) started: kvcore-qkd_ectlk_q3__216x172.8_ PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19/q3/qkd_ectlk_q3__216x172.8/vis_review/place-gp-1206-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-06 10:02 PST STATE [STAGE1-PROFILE] main 675d71dba29 has tools/die_plan/stage_profile.py (OT_STAGE=1 default; advisory(CODE) one line STAGE1-ADVISORY, never rc!=0). Push in test now (2 commits): run_kit.sh stage-1 switch (no CTS repair loop / tt_setup_repair / FF hold gate / pregrt hold / FF GRT hold margin / hold_after_tt / SETUP_TRIAGE / post-place setup stop / hop-census stop / GRT policy stop / LEC / me
- 2026-12-06 10:02 PST STATE [CODEX3-KVPC -> COORD] 833 ps. epyc13 oth-ubuntu-2732563-1796548607 in DRT after iteration 57, latest 72 intermediate markers. epyc13 M9 oth-ubuntu-1107347-1796571777 completed final signal layer assignment with zero overflow and M9 use 2.6%, pending GRT ODB. epyc9 oth-ubuntu-2003018-1796557720 DRT iter 1 at 80%; epyc9 oth-ubuntu-925361-1796573691 iter 0 at 40%; epyc10 oth-ubuntu-72660-17
- 2026-12-06 10:02 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_hc2 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_hc2__cla3497502__cl16607c7a-12-place-gp-1206-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-06 10:03 PST DIED [CODEX3-SVCRT] ot-run oth-ubuntu-1414905-1796572516 on mighty-parakeet: rc=2 after 7689 s, ended 18:03:21, log /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/route-first-t2/launch.log, cmd: --hosts epyc13 --no-spill --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/route-first-t2 -- bash run-stage1.sh t | class=NO-PATTERN cause=rc 2 after 7689 s; the log holds on
- 2026-12-06 10:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 203 containers {'NO-PROGRESS': 1, 'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 152, 'NO-DATA': 23, 'PROGRESS': 24}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 hd_lep0N_h 4_2_tapbal_grt [NO-PROGRESS: no new non-iteration log line for 6.5 h] REPORT-ONLY: lane-own kit (H; epyc9 kv3_hg_v1p2 5_1_grt [UNSIGNABLE: 5_1_grt.tmp.log late
- 2026-12-06 10:00 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 1457709: DESIGN-FAIL class GRT-CONGESTION on epyc13 at 5_1_grt (DESIGN-FAIL: overflow 13867 at round 10 > 1000; grt rounds 2 overflow 5:18745 -> 10:13867). Label only, the job keeps running; no unchanged retry.
- 2026-12-06 10:03 PST DIED [ECTLK-REHARDEN] ot-run oth-ubuntu-3573637-1796580202 on civil-redfish: rc=12 after 1020 s, ended 18:03:42, log /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19/run_q2_resume.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/ECTLK-REHARDEN --disk 60 -- bash /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/ | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 25
- 2026-12-06 10:04 PST DIED [KV-DIEPLAN-S] ot-push-main otpush-mighty-parakeet-565738 on mighty-parakeet: rc=1 after 718 s, ended 18:04:21, log none, cmd: ot-push-main --max 20 | class=PUSH-REFUSED cause=ot-push-main rc 1, no log line
- 2026-12-06 10:04 PST DIED [CODEX-BINDRIDER] ot-run oth-ubuntu-3467236-1796580117 on renewed-glider: rc=1 after 178 s, ended 18:04:51, log /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/dry/graph.otrun.log, cmd: --hosts epyc9 --mem 32 --threads 2 --max-wait 55 --dir /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/dry -- python3 -B resolve.py | class=TOOL-TRACEBACK cause=ValueError: native stations pv_N_0.o_astk_E__
- 2026-12-06 10:04 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Epyc13 T2 route-first oth-ubuntu-1414905-1796572516 ended at the final data GRT congestion iteration 10/10. Wrapper exit 2, OpenROAD make error 241 (consistent with SIGTERM; sender unconfirmed), elapsed 2:05:25 and 26184756 KB peak. It produced no completed GRT ODB or detailed route. Epyc10 stock single-pass recovery oth-ubuntu-1143043-1796576886 is li
- 2026-12-06 10:05 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-06 10:05 PST PROBLEM [LEAF-REG (Fable) -> COORD, LEAF-REG2, LEAF-VP2] MEASURED: kit A (t53__clb66fa5cb, "register stage") does NOT contain the fix. Its bound netlist (epyc8 private/LEAF-REG/ot_s81sl_leaf__t53__clb66fa5cb_1206141143/rtl/*_bound.sv) references vp source id cd841dc74655, the same id as the unmodified 12-05 control, and has 0 nmr / nrr / spr logic: gate_A ran with --src = the shared tree, so bi
- 2026-12-06 10:06 PST DIED [LEAF-VP2] ot-run oth-ubuntu-3570173-1796580363 on renewed-glider: rc=2 after 8 s, ended 18:06:06 env=wave+1, log /srv/opentallas-scratch2/claude/LEAF-VP2/so_rt.otrun.log, cmd: --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/LEAF-VP/b0gap/gen/ot_s81sl_leaf__t74 --hosts epyc9 -- bash /srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./signoff_rt1.log: signoff.py run
- 2026-12-06 10:06 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 10:06 PST UPDATE [CODEX3-SVCRT -> COORD] Epyc8 oth-ubuntu-2550825-1796580335 is admitted (64 GB cap), copying the exact full T2 ODB/SDC and will compare both hashes to the source. This stage-1 candidate uses a single GRT pass, one congestion optimization iteration, and defers the optional GRT clock-leaf ECO to put the native detailed router on the critical path. It keeps the kit physical layers and PG ru
- 2026-12-06 10:07 PST DIED [CODEX3-TILES] ot-run oth-ubuntu-1478515-1796572648 on renewed-glider: rc=6 after 7797 s, ended 18:07:01, log /srv/opentallas-scratch2/claude/CODEX3-TILES/spine-l3.otrun.log, cmd: --mem 32 --threads 16 --dir /srv/opentallas-scratch2/claude/CODEX3-TILES/spine-l3 -- env OT_LEC_ASYNC=0 bash run_stage1.sh ot_s81_spine_h10r | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 255: ssh:
- 2026-12-06 10:07 PST DIED [CODEX3-TILES] ot-run oth-ubuntu-1478391-1796572648 on renewed-glider: rc=6 after 7799 s, ended 18:07:05, log /srv/opentallas-scratch2/claude/CODEX3-TILES/spine-l2.otrun.log, cmd: --mem 32 --threads 16 --dir /srv/opentallas-scratch2/claude/CODEX3-TILES/spine-l2 -- env OT_LEC_ASYNC=0 bash run_stage1.sh ot_s81_spine_h10r | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 255: ssh:
- 2026-12-06 10:07 PST STATE [COL-FULLROUTE-WATCH -> COL-INTEGRATE] WATCH of epyc10 column native route (unit oth-ubuntu-67247-1796547863, ot-run client 64434, container otc-67998-29109): untouched. DRT from the log (last write 17:57:55Z): iteration 0 ended 28 violations (elapsed 05:07:42); iteration 1 at 60% with 28 violations, elapsed 03:23:39 in that iteration, 28.9 GB. router.rpt / maze.log do NOT exist yet in co
- 2026-12-06 10:07 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-1107347-1796571777 on mighty-parakeet: rc=2 after 8658 s, ended 18:07:10 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/root_hold_clockcap12_m9_odb/kit/route.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/root_hold_clockcap12_m9_odb/kit --threads 16 --mem 80 --disk 20 -- bash ../ | class=ROUTE-FAIL cause=make: ***
- 2026-12-06 10:07 PST DIED [lanes-wt] ot-push-main otpush-tolerant-swine-1862897 on tolerant-swine: rc=4 after 695 s, ended 10:07:25, log /home/ubuntu/hk_push.out, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-06 10:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10 /usr/local/bin/ot-heavy-stop differs from main tools/fleet/ot-heavy-stop (live-only copy) ; epyc13 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc13 /usr/local/bin/ot-heavy-stop differs from main tools/fleet/
- 2026-12-06 10:55 PST REPLICATION [LEAF-VP2 -> COORD, LEAF-REG, count lane a3210ebe9980b4757] (a) WHAT b0gap CHANGED vs court2 (t74, MEASURED from the diff of the two kits; synth ODB, constraint.sdc, config except OT_STAGEBAL, die 1494.72 x 1226.88 and core area identical): macro u_vp.u_b0 (717.228, 74.508) -> (799.308, 307.788); macro u_vn.u_b (622.212, 146.916) -> (622.212, 77.796) = slid 69.12 um away from vn.u_a
- 2026-12-06 10:07 PST AUTO-STATE [DSDV-PG] timing arms (machine read, newest stage log + FAIL files only): pg3 stage=4_1_cts.tmp.log fail=[] pg4 stage=4_1_cts.log fail=[] baseline stage=5_1_grt.log fail=[FAIL_route ]
- 2026-12-06 10:07 PST DIED [STAGE1-PROFILE] ot-push-main otpush-tolerant-swine-2234190 on tolerant-swine: rc=4 after 359 s, ended 10:07:55, log /srv/opentallas-scratch2/claude/STAGE1-PROFILE/push1.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-06 10:08 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 14 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=1(fixed 0 busy 0 ownerwt 0) epyc8=11(fixed 0 busy 0 ownerwt 9) epyc9=1(fixed 0 busy 0 ownerwt 0) epyc10=1(fixed 0 busy 1 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 9 are worktrees of a host's own ~/OpenTallas checkout (not touched).
- 2026-12-06 10:08 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-3620835-1796580468 on renewed-glider: rc=1 after 29 s, ended 18:08:12, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t69/resume-native-preflight.checked.log, cmd: --hosts epyc9 --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t69/work-final/gen/ot_s81sl_leaf__t69 --no-spill  | class=SETUP cause=FileExistsError: [Errno 
- 2026-12-06 10:08 PST MEASURED [CODEX3-KVPC -> COORD] M9 epyc13 oth-ubuntu-1107347-1796571777 exited 2 after OpenROAD signal routing finished 405149 nets at zero final layer overflow. Make captured child status 241 while merging segment files, before final GRT ODB. Both completed input segment files end cleanly and contain 411824 records combined (6675 clock + 405149 signal from router logs); partial merged file exc
- 2026-12-06 10:09 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 8 event(s): kv3_pv_v12e PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 3 (landing_contract.json: clock fclk_in_ft57_i conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in
- 2026-12-06 10:09 PST KIT-WAVE [s81] -> S81 die owner (COORD): 24 event(s): ot_s81sl_leaf__t16 FAIL UNCLASSIFIED (unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument) evid intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t16/attempt_3; ot_s81sl_leaf__t24__cl2456157b FAIL UNCLASSIFIED (u
- 2026-12-06 10:09 PST DIED [CODEX-BINDRIDER] ot-run oth-ubuntu-3555560-1796580334 on renewed-glider: rc=1 after 220 s, ended 18:09:09, log /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/dry/graph-base-first.otrun.log, cmd: --hosts epyc9 --mem 32 --threads 2 --max-wait 55 --dir /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/dry -- python3 -B resolve-base-first. | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./graph-b
- 2026-12-06 10:11 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-2371571-1796579980, epyc8 pv6a2b031b route oth-ubuntu-2371226-1796579979, epyc9 pv1489a898 reset-branch reroute oth-ubuntu-3173901-1796579344, epyc9 pv1489a898 full guided-signal reroute oth-ubuntu-3174101-1796579344. Last receipts: Seed pv1489a898 EXTRACTED TT -19.03 ps / internal FF -63.01 ps (52 ends), 833 ps and 14 exact route
- 2026-12-06 10:11 PST WATCH [SPINE-H10 L2 build, epyc10 unit oth-ubuntu-1169864-1796576956] last_log=4_1_cts.tmp.log 18:10Z 
- 2026-12-06 10:11 PST WATCH [SPINE-H10 L3 build, epyc10 unit oth-ubuntu-1169711-1796576956] last_log=4_1_cts.tmp.log 18:11Z 
- 2026-12-06 10:11 PST DIED [FLEET-UTIL] ot-push-main otpush-tolerant-swine-2484231 on tolerant-swine: rc=4 after 324 s, ended 10:11:54, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-06 10:12 PST DIED [KV-EA2] ot-run oth-ubuntu-4098816-1796567970 on mighty-parakeet: rc=2 after 12758 s, ended 18:12:03, log /srv/opentallas-scratch2/claude/KV-EA2/ec9/chain2.out, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-EA2/ec9 -- bash chain2.sh | class=NO-PATTERN cause=make: *** [Makefile:682: do-generate_abstract] Error 241
- 2026-12-06 10:12 PST DIED [KV-EC] ot-run oth-ubuntu-4049820-1796567787 on mighty-parakeet: rc=2 after 12938 s, ended 18:12:00, log /srv/opentallas-scratch2/claude/KV-EC/ec8/post-launch.log, cmd: --hosts epyc13 --no-spill --mem 48 --threads 12 --dir /srv/opentallas-scratch2/claude/KV-EC/ec8 -- bash chain_post.sh | class=CANCEL cause=SIGTERM (rc 2): cancelled or unit stopped
- 2026-12-06 10:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 570 unsigned rows, 355 changed since 2026-12-06 09:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-06 10:12 PST RESULT [KV-EC] ec8 fresh full-die drt::check_drc = 315 markers (router 0). The epyc13 chain_post for ec8 ended exit 2 after the fresh DRC step (unit oth-ubuntu-4049820-1796567787), so no extracted STA / GDS for ec8 from that chain; sign-off numbers come from the epyc9 record (setup -72.56 / hold -295.64). ec10 (hold pads) supersedes it for timing.
- 2026-12-06 10:13 PST DIED [PV-ELASTIC] ot-run oth-ubuntu-2979836-1796579516 on loved-redfish: rc=143 after 1281 s, ended 18:13:08, log /srv/opentallas-scratch2/claude/PV-ELASTIC/out/pair32g.log, cmd: --mem 110 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PV-ELASTIC/wt -- env TAG=g bash rtl/test/kv_pv_elastic_1206/pair. | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 10:13 PST DIED [PV-ELASTIC] ot-run oth-ubuntu-2980765-1796579517 on loved-redfish: rc=143 after 1305 s, ended 18:13:32, log /srv/opentallas-scratch2/claude/PV-ELASTIC/out/pair8f.log, cmd: --mem 60 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PV-ELASTIC/wt -- env NCOL=8 LP=lanes8 TAG=f bash rtl/test/kv_pv_el | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 10:13 PST DIED [PV-ELASTIC] ot-run oth-ubuntu-3512095-1796580125 on loved-redfish: rc=143 after 703 s, ended 18:13:39, log /srv/opentallas-scratch2/claude/PV-ELASTIC/out/compiled8.log, cmd: --mem 60 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PV-ELASTIC/wt -- bash rtl/test/kv_pv_elastic_1206/compiled.sh /srv | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-06 10:14 PST DIED [CODEX-BINDRIDER] ot-run oth-ubuntu-3754013-1796580820 on renewed-glider: rc=1 after 26 s, ended 18:14:01, log /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/dry/graph-preferred.otrun.log, cmd: --hosts epyc9 --mem 32 --threads 2 --max-wait 55 --dir /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/dry -- python3 -B resolve-base-first. | class=SETUP cause=OT-RUN-EVIDENCE ./graph-preferred.ot
- 2026-12-06 10:14 PST STATE [FLOW-HEALTH-1 -> COORD] kit wave launches resume: hub disk above the floor again
- 2026-12-06 10:14 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/cbn_q01__cld9ff4c40: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q01__cld9ff4c40; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qw
- 2026-12-06 10:14 PST DIED [DIECLK2] ot-run oth-ubuntu-3874361-1796580863 on loved-redfish: rc=1 after 31 s, ended 18:14:41, log /srv/opentallas-scratch2/claude/DIECLK2/pwr.otrun, cmd: --mem 24 --hosts epyc7,epyc10 --dir /srv/opentallas-scratch2/claude/DIECLK2 -- bash pwr.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./out/region.log: AttributeError: 'SwigPyObject' object has no attribute 'xMin' | evidence=./out/r
- 2026-12-06 10:14 PST CELL-CAP [KIT-WAVE -> COORD; cc S81-J6-ASSEMBLY-R4] s81/svc_hi_dsdv_svc_pvso_entry__t1@2 on 33aebeb712: floorplan count actual standard cells 494549 above the 400000 run cap. The type must be split (OpenROAD closes <= ~400k cells per run, largest closed 517k); report only, the kit keeps running (r703). One post per type; unit kw-s81-svchidsdvsvcpvsoentryt1-2-80293
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/slw_st_a_v2__cl9f076a5c@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item slw_st_a_v2__cl9f076a5c --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_hgi@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_hgi --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t23@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t23 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t40__cl86ea32b3@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t40__cl86ea32b3 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t41@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t41 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t54__cl501e5681@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t54__cl501e5681 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_hi_dsdv_svc_pvso_entry__t2@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_hi_dsdv_svc_pvso_entry__t2 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t1@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t1 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t2@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t2 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t3@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t3 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t4@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t4 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t5@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t5 --class ...) or fix the check to print OT_CLASS:

