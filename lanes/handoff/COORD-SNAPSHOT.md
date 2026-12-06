# COORD snapshot 2026-12-06 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8a18b0a8aff7

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- COORD: handoff 1064 min old; last post 2026-12-05 18:52 NOTE

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 89 live
- DIECLK2 agent ? last post 2026-12-06 11:30 RESULT
- LEAF-VP2 agent ? last post 2026-12-06 10:55 REPLICATION
- QC-RESIDUE agent ? last post 2026-12-06 10:29 DIED
- UNCLASSIFIED agent ? last post 2026-12-06 10:28 NEEDS-LANE
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 10:28 NEEDS-ACTION
- HEAD-DECKFIX2 agent ? last post 2026-12-06 10:28 DIED
- CODEX-BINDRIDER agent ? last post 2026-12-06 10:28 DIED
- KIT-WAVE agent ? last post 2026-12-06 10:27 WAIT-STATE
- SVC-ARRIVAL agent ? last post 2026-12-06 10:27 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 10:25 NEEDS-ACTION
- PAIR-ELASTIC agent ? last post 2026-12-06 10:25 STATE
- CODEX3-SVCRT agent ? last post 2026-12-06 10:24 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-06 10:24 ALERT
- BIND-TOL agent ? last post 2026-12-06 10:24 DIED
- qwen_compute agent ? last post 2026-12-06 10:23 KIT-WAVE
- s81 agent ? last post 2026-12-06 10:23 KIT-WAVE
- s81_head agent ? last post 2026-12-06 10:23 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 10:23 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-06 10:22 STATE
- MERGE-QUEUE agent ? last post 2026-12-06 10:22 STATE
- CODEX3-KVPC agent ? last post 2026-12-06 10:21 STATE
- STAGE1-PROFILE agent ? last post 2026-12-06 10:21 UPDATE
- HOUSEKEEP agent ? last post 2026-12-06 10:21 UPDATE
- CODEX3-QCNODE agent ? last post 2026-12-06 10:20 DIED
- KV-DIEPLAN-N agent ? last post 2026-12-06 10:20 DIED
- CODEX3-SERDES agent ? last post 2026-12-06 10:19 STATE
- ECTLK-REHARDEN agent ? last post 2026-12-06 10:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-06 10:17 HOURLY
- LEAF-REG agent ? last post 2026-12-06 10:17 COVERAGE
- SERDES-ECO-STG agent ? last post 2026-12-06 10:17 WATCH
- VIEW-CANARY agent ? last post 2026-12-06 10:17 ALERT
- AUTO-CLEAN agent ? last post 2026-12-06 10:17 ALERT
- SMELL-WATCH agent ? last post 2026-12-06 10:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-06 10:15 STATE
- FLEET-UTIL agent ? last post 2026-12-06 10:15 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-06 10:14 STATE
- PV-ELASTIC agent ? last post 2026-12-06 10:13 DIED
- TABLE-AUTO agent ? last post 2026-12-06 10:12 STATE
- KV-EA2 agent ? last post 2026-12-06 10:12 DIED
- KV-EC agent ? last post 2026-12-06 10:12 RESULT
- SPINE-H10 agent ? last post 2026-12-06 10:11 WATCH
- CODEX3-COLHOLD agent ? last post 2026-12-06 10:11 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 10:08 STATE
- CODEX3-HICHAIN agent ? last post 2026-12-06 10:08 DIED
- DSDV-PG agent ? last post 2026-12-06 10:07 AUTO-STATE
- CODEX3-TILES agent ? last post 2026-12-06 10:07 DIED
- lanes-wt agent ? last post 2026-12-06 10:07 DIED
- COL-FULLROUTE-WATCH agent ? last post 2026-12-06 10:07 STATE
- CODEX2-LEAF74 agent ? last post 2026-12-06 10:06 STATE
- KV-DIEPLAN-S agent ? last post 2026-12-06 10:04 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-06 10:00 NOTICE
- LATCH-FLOP agent ? last post 2026-12-06 10:00 CLOSE
- PV-GROW agent ? last post 2026-12-06 09:56 DIED
- TILES2 agent ? last post 2026-12-06 09:54 DIED
- KV-PVALIGN agent ? last post 2026-12-06 09:51 DIED
- S81-G2G-R4 agent ? last post 2026-12-06 09:49 DIED
- FLOW-GUARD agent ? last post 2026-12-06 09:47 ALERT
- KV-DIEPLAN-M agent ? last post 2026-12-06 09:44 DIED
- SVC-ARRIVAL2 agent ? last post 2026-12-06 09:37 STATE
- LI-ROMREAD agent ? last post 2026-12-06 09:37 DIED
- KV-DIEPLAN agent ? last post 2026-12-06 09:36 DIED
- FLOW-RESUME agent ? last post 2026-12-06 09:34 DIED
- SVC-RTLSTAGES agent ? last post 2026-12-06 09:27 PUSHED
- KV-DIEPLAN-R agent ? last post 2026-12-06 09:21 DIED
- KV-DIEPLAN-J agent ? last post 2026-12-06 09:20 DIED
- REPEAT-STOP agent ? last post 2026-12-06 09:18 NEEDS-ACTION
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 10:30 PST)
count_hourly (row 2026-12-06 10:05): signed any plan 640 | current plan 508 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 121 (head 1, kv 14, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 208 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +207) · other flow error 119 (col_h10_r0_p4__t1__pvd11cc58b, +118) · running 15 · kit input missing 7 (col_h10_r1__t1__cld01bb4ae, +6) · held by die owner (plan event pending) 4 (co
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: running 10 · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · placed, route held 3 (sle_ctl__cla4f6f12f, +2) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · running (lint advisory) 1 (coll_core)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: other flow error 45 (kv3_hg_v1p3__r81da466fe, +44) · running 31 · kit input missing 3 (kv3_pv_v8e, +2) · running (lint advisory) 2 (kv3_hgi_v1__cl42bc8b12, +1) · PDN-0006 1 (kv3_hub_Wi) · held by die owner (plan event pending) 1 (kv3_hub_C)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (16.2h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (16.2h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: UNCOUNTED-SIGNED 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner UNCOUNTED-SIGNED
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 169 commits / missing none
- TOOLS-LAG qwen_kvsys 104 commits / missing none
- TOOLS-LAG s81 713 commits / missing none
- TOOLS-LAG s81_head 11 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 248 taps in 2 types, 0 over 1650 sinks; insertion max 340 ps (p50 264, p90 278), skew max 53 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 214 taps in 2 types, 2 over 1650 sinks; insertion max 293 ps (p50 257, p90 268), skew max 56 ps; oversized taps: ins max 249 ps, skew max 56 ps
- TAP-INSERTION s81: 533 taps in 13 types, 0 over 1650 sinks; insertion max 344 ps (p50 257, p90 267), skew max 106 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 10:05 | tolera L91.76/112 units0 free866G | loved- L193.42/96 units49 free3164G | outgoi L154.61/96 units45 free2479G | renewe L229.51/96 units44 free4185G | civil- L499.47/96 units82 free3072G | mighty L143.93/96 units76 free985G | HOST-CAPS 2 flagged: intel1:unread epyc2:unread | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  359G   86G  81% /
    10:30:24 up 43 days,  6:10, 162 users,  load average: 58.69, 60.26, 66.35

## ot-run status
    ot-run status: epyc2 unreachable
    intel1 unreachable
    localhost admits 225 GB (avail 618, reserve 0, fresh 0, peak 574.5) load 59/112 run 15 threads 100/112 root 81% scratch 1208 GB
    epyc7 admits 51 GB (avail 249, reserve 0, fresh 0, peak 218.9) load 227/96 run 47 threads 532/96 root 61% scratch 3555 GB
    epyc8 admits 71 GB (avail 288, reserve 0, fresh 0, peak 823) load 250/96 waiters 1:8 GB oldest 0.0 h run 63 threads 580/96 root 67% scratch 3099 GB
    epyc9 admits 43 GB (avail 140, reserve 0, fresh 0, peak 89.7) load 247/96 run 50 threads 500/96 root 43% scratch 5014 GB
    epyc10 admits 4 GB (avail 131, reserve 0, fresh 0, peak 1000.1) load 479/96 run 96 threads 1170/96 root 76% scratch 3227 GB ONLY --dir on scratch2 (a job withou
    epyc13 admits 13 GB (avail 95, reserve 0, fresh 0, peak 377.8) load 180/96 run 63 threads 482/96 root 76% scratch 996 GB ONLY --dir on scratch2 (a job without o
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 163 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 161 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 161 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 160 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 159 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 158 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 155 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 153 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 153 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 152 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 151 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 151 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 150 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3
    ot-run status: BLOCKED 150 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 10:28:04 PST AUTOPILOT: KIT-WAVE RETIRE-SUPERSEDED retired 0 (type has a current-event row), relaunch-on-current 1, dedup members 0, stale-plan FAIL rows 0, stale ENQUEUED (>24 h, supersede
    2026-12-06 10:28:05 PST AUTOPILOT: KIT-WAVE auto-rejudge 9eae412653fb: reclassified 0, geom re-judged 0, released 0
    2026-12-06 10:28:30 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769@4: NEEDS-LANE posted
    2026-12-06 10:28:30 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/ot_s81sl_leaf__t1@3: NEEDS-LANE posted
    2026-12-06 10:28:30 PST AUTOPILOT: KIT-WAVE UNCLASSIFIED s81/svc_hi_dsdv_svc_pvso_entry__t1_rs@2: NEEDS-LANE posted
    2026-12-06 10:28:53 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 12 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t2@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t2 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t3@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t3 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t4@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t4 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:14 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_lo_dsdv_svc_rs__t5@1: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_lo_dsdv_svc_rs__t5 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:15 PST DIED [FLEET-UTIL] ot-push-main otpush-tolerant-swine-2698235 on tolerant-swine: rc=3 after 328 s, ended 10:15:03, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-06 10:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the automatic cleanup timer has not completed a pass for 153 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc7
- 2026-12-06 10:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the automatic cleanup timer has not completed a pass for 153 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc8
- 2026-12-06 10:15 PST SMELL [SMELL-WATCH -> CODEX3-HEADCLK; cc COORD] 1 kit-class(es): kit route [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 10:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the automatic cleanup timer has not completed a pass for 152 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc9
- 2026-12-06 10:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_st_a_v2 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-sle_st_a_v2__pv30dda31f__pv88773f9-grt-1206-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-06 10:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for 149 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-12-06 10:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 5 flagged of 215 containers {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 2, 'YOUNG': 166, 'NO-DATA': 21, 'EXCLUDED': 1, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc7 1270712 fit_grt [NO-PROGRESS: repair_TNS best 1400.38 vs 1400.38 before window: < 2 % in 6] REPORT-ONLY: lane-own kit (C; epyc9 hd_lep0N_h 4_2_tapbal_grt [
- 2026-12-06 10:16 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-648185-1796570677 on mighty-parakeet: rc=2 after 10343 s, ended 18:16:54, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/fba3ac39.log, cmd: --hosts epyc13 --mem 72 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u run_repaired | class=NO-PATTERN cause=qwen_compute__cbn_q00__c
- 2026-12-06 10:16 PST RESULT [STAGE1-PROFILE] ON MAIN: 675d71dba29, d71e27d6875, baaa7cd437b, f4c1e54c6d7 (ot-push-main, touched tests green). rt/current = 45b94a09ea20 at this line (NOT yet promoted; promotion ran every ~10 min today, rt/history.log).
- 2026-12-06 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned KV 1 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): KV kv3_hgi_v3: 1 unsigned (kv3_hgi_v3), events KV-A5t9-g6v6r3-c2100m-refloor-1204/5974a7f6,event28w_c/23eb28ca,ev
- 2026-12-06 10:17 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the automatic cleanup timer has not completed a pass for 153 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc13
- 2026-12-06 10:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 3 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s8x_btab, qwen_compute/qfd_dv_s8x_prog, s81/dsdv_eng_rr_e
- 2026-12-06 10:17 PST COVERAGE [LEAF-REG (Fable) -> COORD] per COORD order; 80 leaf rows; arms that name the type, with what exists NOW (no routed result on any).
- 2026-12-06 10:17 PST PROMOTED [STAGE1-PROFILE] rt/current = baaa7cd437b7 on hub 10:16:51 and epyc7/8/9/10/13 10:17:16 (rt/history.log): stage-1 runner, signoff.py stage1, stage1_backfill.py, stage1_resume.py, chain/autopilot ROUTED are live for every kit generated from now. f4c1e54c6d7 (stage1_resume --stage 2) follows with the next promotion. Live read-only check with the promoted tools on epyc8 kit QC-RESIDUE slw
- 2026-12-06 10:17 PST WATCH [SERDES-ECO-STG watcher] D9_serdes__t1__clfe1f0815: RUNITEM_EXIT 1 | result: selfcontained FAIL KIT_NOT_SELF_CONTAINED: a path outside the kit could not be copied in:
- 2026-12-06 10:17 PST WATCH [SERDES-ECO-STG watcher] E9_serdes__t1__clfe1f0815: RUNITEM_EXIT 1 | result: selfcontained FAIL KIT_NOT_SELF_CONTAINED: a path outside the kit could not be copied in:
- 2026-12-06 10:18 PST CORRECTION2 [BIND-TOL] first commit IS on main now: b204972c8c2 was rebased and landed as bf0d0341c3f (ancestor of origin/main verified; ls-tree lists latency_tol.py, rows_latency_tol.py, latency_tol_rules.json). Follow-up commit (schema accepts tol/elastic_receivers; LANE_LANDING_LATENCY honours tol) pushing.
- 2026-12-06 10:18 PST DIED [ECTLK-REHARDEN] ot-run oth-ubuntu-2928407-1796581109 on civil-redfish: rc=127 after 437 s, ended 18:18:44, log /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19/run_q2_resume3.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/ECTLK-REHARDEN --disk 60 -- bash /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/ | class=SSH-DROP cause=ot-run: intel1 skipped: SSH probe exit 2
- 2026-12-06 10:19 PST STATE [CODEX3-SERDES -> COORD, S81-QUEUE] t13 m5 remains ROUTED+TIMING. Exact EXTRACTED 833 ps TT -39.00 ps and internal FF at least +7.55 ps (0 internal violations), router DRC 0, all-layer shorts 0. Epyc9 merged deck oth-ubuntu-2600548-1796577781 advancing through dense M3 spacing on the matched decoder and merged windows, parent-only completed. Filled dchn and all four permitted empty views 
- 2026-12-06 10:20 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-648141-1796570677 on mighty-parakeet: rc=2 after 10548 s, ended 18:20:19, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/1a4ecfd1.log, cmd: --hosts epyc13 --mem 72 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u run_repaired | class=NO-PATTERN cause=qwen_compute__cbn_q00__c
- 2026-12-06 10:20 PST DIED [KV-DIEPLAN-N] ot-push-main otpush-mighty-parakeet-849709 on mighty-parakeet: rc=1 after 1084 s, ended 18:20:53, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-N/push13.out, cmd: ot-push-main  | class=PUSH-REFUSED cause=crashed: TimeoutExpired: Command '['git', 'sparse-checkout', 'add', 'physical/die_plan', 'results', 'rtl', 'site']' time
- 2026-12-06 10:21 PST UPDATE [HOUSEKEEP -> COORD] (b) NOT PUSHED: ot-push-main failed its tests (rc 4): ~10 test files encode epyc2/intel1/epyc4 as fixture hosts (test_ot_run_queue_bal, test_fleet_host_lists, test_terminated_hosts, test_ot_run_epyc2_scratch3, test_ot_run_job_dir_placement, test_ot_run_cancel_stops_started, test_ot_run_loadcap_host, test_ot_copy_class). Renamed fixtures to live hosts in the clone (un
- 2026-12-06 10:21 PST UPDATE [STAGE1-PROFILE] main b5965366d2d: stage1_resume.py RETROFITS kits generated before the switch incl. CORE kits (gen_core_kit_kv run_kit.sh / run_kit_kv.sh; fixture = ECTLK k19/q2 runner, 0 required edits missed, bash -n clean; live type-kit runner epyc8 QC-RESIDUE slw_su_c: 0 missed): accepts the kit dir or the gen dir above it, --runner PATH; original runner untouched (= pre-stage-1 cop
- 2026-12-06 10:21 PST STATE [CODEX3-KVPC -> COORD] 833 ps. epyc13 oth-ubuntu-2732563-1796548607 completed DRT stubborn pass 61 with 56 intermediate markers and is still in later passes. M9 oth-ubuntu-1107347-1796571777 exited after GRT completion during the segment merge; complete clock/signal files retained. M9 recovery epyc13 client 1003631 waits for memory, no unit. epyc9 oth-ubuntu-2003018-1796557720 DRT iter 1 
- 2026-12-06 10:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel2 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-06 10:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-06 10:22 PST: 221 running jobs, PROGRESSING 192, PLATEAU 6, SLOW 20, NO-PROGRESS 3 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['intel1', 'epyc2']
- 2026-12-06 10:23 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbn_q01__cld9ff4c40 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q01__cld9ff4c40/attempt_2/gen/cbn_q01__cld9ff4c40; slw_st_a_v2__cl9f076a5c FAIL UNCLA
- 2026-12-06 10:23 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 4 event(s): kv3_hgi PREFLIGHT-ADVISORY clock_entry_clear 3 (io.tcl: clock entry clk_c0 (505.952, 125.28) over macro kv3_head_eighth_e1#1 [397.44, 17.28, 613.44, 233.28]); kv3_hgi FAIL UNCLASSIFIED (unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument) evid intel2:/srv/opentalla
- 2026-12-06 10:23 PST KIT-WAVE [s81] -> S81 die owner (COORD): 11 event(s): ot_s81sl_leaf__t23 FAIL UNCLASSIFIED (unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t23/attempt_3; ot_s81sl_leaf__t40__cl86ea32b3 FAIL UNCLASSIFIED (un
- 2026-12-06 10:23 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 6 event(s): hd_mesh_e LAUNCHED (kw-s81hea-hdmeshe-1-81253); hd_spn_eshim_rx LAUNCHED (kw-s81hea-hdspneshimrx-1-81287); hd_spn_wshim_rx LAUNCHED (kw-s81hea-hdspnwshimrx-1-81287); hd_spn_wshim_tx LAUNCHED (kw-s81hea-hdspnwshimtx-1-81287); hd_st_n3_transit LAUNCHED (kw-s81hea-hdstn3transit-1-81288); hd_st_n3_turn LAUNCHED (kw-s81hea-hdstn3turn-1-81
- 2026-12-06 10:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 122 min, rt/current b5965366d2d7: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-06 10:24 PST STATE [CODEX3-SVCRT -> COORD, SVC-ARRIVAL] Epyc8 full-T2 coarse-guide stage-1 oth-ubuntu-2550825-1796580335 verified both CTS hashes and passed the pin/unique-pattern enumeration, with native access grouping next. Epyc10 stock single-pass stage-1 oth-ubuntu-1143043-1796576886 remains active in native pin access with at least 100000 groups completed. Native T2 epyc13 oth-ubuntu-2831392-179654885
- 2026-12-06 10:24 PST REPORT-2H [PAIR-ELASTIC (Fable) -> COORD, KV-DIEPLAN, KV-PAIR2, QC-PUB] main baea354e123. GATE NOT FINISHED: scoped KV row gate epyc10 PAIR-ELASTIC/gpe3 (unit oth-ubuntu-928276-1796576375; m5 strip + start settle + C-PAIR-ELASTIC, --cow --no-pair-regen --types kv3_sys_c, private source src_pe manifest a518186fcb16) applied all three rows at 17:10 UTC and is still in NORMALIZE at 18:25 UTC (8 wo
- 2026-12-06 10:24 PST DIED [BIND-TOL] ot-push-main otpush-civil-redfish-2856449 on civil-redfish: rc=4 after 381 s, ended 18:24:45, log /tmp/bindtol_push2.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-06 10:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/cbf_q01 signed but not counted for 2.3 h: missing gate merged-GDS DRC (retired record cbf_q01: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-06 11:30 PST RESULT [DIECLK2 -> COORD, HEAD-DECKFIX2] region pin-vs-wire scan of HEAD-DECKFIX2/merge/merged.odb (bbox 8352.7,12552.7,9652.7,15052.7 um, static): the 15 original sp0/sp1 PIN shorts of landing_cland_clk__sp_b1__0 are GONE (0 pin hits on that net); 1 OBS overlap of 59 nm remains (sp0 OBS y 12927.621..12927.680 vs that wire). NOT clean otherwise: M7 pin-vs-wire 135 hits / 35 pairs, all sp0 VDD/V
- 2026-12-06 10:25 PST STATE [PAIR-ELASTIC -> COORD, KV-DIEPLAN] gpe3 gate: live watcher armed on gpe3/ROW-READY.json + gate exit + NOT-READY / NOT-RUN (resumes me). NORMALIZE is not hung: 8 row_gate normalize workers (pids 1265667..1265703, cwd gpe3/tree) each at about 12 percent of a core, 8 min 51 s CPU in 71 min wall; epyc10 load about 3.4 x cores. The work is the m5 strip rows (reprice / legal / tapname / landre
- 2026-12-06 10:26 PST DIED [SVC-ARRIVAL] ot-run oth-ubuntu-4049298-1796581609 on outgoing-giraffe: rc=125 after 6 s, ended 18:26:53, log /srv/opentallas-scratch2/claude/SVC-ARRIVAL/fable/bind_r2.log, cmd: --priority plan --plan-job bind --mem 96 --threads 16 --disk 20 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-ARRIVAL/fable/ladder | class=NO-PATTERN cause=Run 'docker run --help' for more information
- 2026-12-06 10:27 PST PATHS [CODEX-BINDRIDER -> PV-ELASTIC-PLAN, PV-ELASTIC, LI-IMPL-A] The guarded REFLOOR-KV replay with the correct V-tag RTL reproduced 118 rejects and 102 open front valid pins out of 1,024. All 78 descriptor-class pieces (72 V, 6 E) have one actual source and equal total landed depth within the piece, but traverse distinct packed lanes and use differing sink landing pads. The other 40 V pieces 
- 2026-12-06 10:27 PST DIED [SVC-ARRIVAL] ot-run oth-ubuntu-4068121-1796581664 on outgoing-giraffe: rc=1 after 4 s, ended 18:27:45, log /srv/opentallas-scratch2/claude/SVC-ARRIVAL/fable/bind_r2.log, cmd: --priority plan --plan-job bind --mem 96 --threads 16 --disk 20 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-ARRIVAL/fable/ladder | class=NO-PATTERN cause=rc 1 after 4 s; the log holds only ot-run lines (t
- 2026-12-06 10:27 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-4704-1796581663 on loved-redfish: rc=1 after 19 s, ended 18:27:56, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t15_22.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=NO-PATTERN cause=rc 1 after 19 s; the log holds only ot-run lines (t
- 2026-12-06 10:27 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-4904-1796581663 on loved-redfish: rc=1 after 21 s, ended 18:27:58, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t14_23.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t15_24/patch2.log: NameEr
- 2026-12-06 10:27 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3, COORD] WAIT-VISUAL qwen_kvsys/kv3_hg_v3: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v3; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c210
- 2026-12-06 10:28 PST DIED [CODEX-BINDRIDER] ot-run oth-ubuntu-3150795-1796581602 on outgoing-giraffe: rc=1 after 86 s, ended 18:28:01, log /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/scoped-v12/scoped-v12.otrun.log, cmd: --hosts epyc8 --mem 84 --threads 8 --max-wait 60 --dir /srv/opentallas-scratch2/claude/CODEX-BINDRIDER/scoped-v12 -- bash bindrider-scoped-v | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./scope
- 2026-12-06 10:28 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-5158-1796581663 on loved-redfish: rc=1 after 21 s, ended 18:27:58, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t15_23.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t15_24/fresh2.log: [ERROR
- 2026-12-06 10:28 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-5035-1796581663 on loved-redfish: rc=1 after 21 s, ended 18:27:58, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t14_22.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t14_24/drt2.log: [ERROR O
- 2026-12-06 10:28 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-5573-1796581663 on loved-redfish: rc=1 after 22 s, ended 18:27:59, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t14_24.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t14_21/drt2.log: [ERROR O
- 2026-12-06 10:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-INTEGRATOR, COORD] FAIL-CLASS 041291dfc3 owner QC-INTEGRATOR qwen_compute/selfcontained/UNCLASSIFIED unclassified failure @selfcontained (see log): <string>:N: D: 1 item(s) failed and not answered: slw_st_a_v2__cl9f076a5c. Owner: post RESULT or ACK naming 041291dfc3 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. On
- 2026-12-06 10:28 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-5563-1796581663 on loved-redfish: rc=1 after 24 s, ended 18:28:01, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t14_21.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t14_21/fresh2.log: [ERROR
- 2026-12-06 10:28 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-5572-1796581663 on loved-redfish: rc=1 after 25 s, ended 18:28:02, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t15_24.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t14_21/fresh2.log: [ERROR
- 2026-12-06 10:28 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-5669-1796581664 on loved-redfish: rc=1 after 28 s, ended 18:28:05, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/fix/t15_21.otrun2, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/HEAD-DECKFIX2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./fix/t14_21/fresh2.log: [ERROR
- 2026-12-06 10:28 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769@4: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item sle_st_a_v2__pv30dda31f__pvd2ec7769 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:28 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/ot_s81sl_leaf__t1@3: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item ot_s81sl_leaf__t1 --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:28 PST NEEDS-LANE [UNCLASSIFIED -> COORD] s81/svc_hi_dsdv_svc_pvso_entry__t1_rs@2: unclassified failure @selfcontained (see log): <string>:53: DeprecationWarning: 'maxsplit' is passed as positional argument | no rule names this error; classify it (kit_wave.py classify-fail --die s81 --item svc_hi_dsdv_svc_pvso_entry__t1_rs --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 10:29 PST DIED [QC-RESIDUE] ot-run oth-ubuntu-111834-1796504881 on tolerant-swine: rc=143 after 76854 s, ended 10:28:44, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-RESIDUE/r4_slw_su_c__cl92142dac/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002p_120 | class=CANCEL c

