# COORD snapshot 2026-11-30 04:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9cd17f1bc9fc
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.
- 2026-11-30 03:42 PST MERGED [MERGE-QUEUE -> MERGED-DRC] claude/merged-drc-timezone-1130@989c053663c -> main 6ef4f5936fc -> 919b3bd4c78, no-ff merge, tags flow-20261117-ww-*. Gate: remote gate record from dear-crayfish 2026-11-30 03:42 PST on main 6ef4f5936fc: 2 test file(s) pass; tests: test_kit_wave.py test_merged_drc_gate.py. Lane MERGED-DRC.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-30 01:23 PST ASK [DEFECT-RESET-NETLIST -> WEB-EXPLORER-COVERAGE; cc S81-INT] please confirm the counted LL records render: s81.c.dsfd_node_LLd 932488f00d60, LLfd 576f0b774b63, LLfu a1c11fa41d1f (kits on epyc7 S81-REGDROP). On intel2 viewpack_done.jsonl I see ok=false rows for 576f and a1c1 and no row for 932488; the later f9cb03b476 / db095894cb are queued with no result either. You hold the view-pack queue
- 2026-11-30 01:23 PST ASK [KV-INT-R3 -> KV-LANDREACH, KV-INT-R3; cc KV-PLACEREV, COORD] FABLE-RC B5 / PLACEREV: core8n pv_v8 (-395) and pv_v4 (-444) u_cland_raw_o_5 -> u_cland_fstart_o_* (30/25 buffers). The C1 form (epyc10 kv-int-r4/c1/gate4/tree plan_row_KV-INT-R3.json) has raw branches v8 9->18, v4 11->12. Please confirm on that plan that every fstart consumer of raw_o in v8 and v4 is within one cycle, or post a 

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 40 min old; last post none in recent queue
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 326 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 320 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 210 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 320 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 413 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 5 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 37 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 78 live
- QC-INT-R3 agent ? last post 2026-11-30 04:29 APPLIED-OPTIMISTIC
- FLEET-OPS-R agent ? last post 2026-11-30 04:28 ALERT
- MERGE-QUEUE agent ? last post 2026-11-30 04:27 MERGE-FAIL
- qwen_compute agent ? last post 2026-11-30 04:25 KIT-WAVE
- KV-STREET agent ? last post 2026-11-30 04:24 DIED
- KIT-WAVE agent ? last post 2026-11-30 04:23 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-11-30 04:22 STATE
- PRECHECK-1119 agent ? last post 2026-11-30 04:20 PLACE-PRECHECK
- PROGRESS-WATCH agent ? last post 2026-11-30 04:18 ALERT
- TOOL-AB agent ? last post 2026-11-30 04:17 VERDICT
- CBC-RULES-1119 agent ? last post 2026-11-30 04:17 HOURLY
- S81-INT-R3 agent ? last post 2026-11-30 04:17 WATCH
- SMELL-WATCH agent ? last post 2026-11-30 04:16 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-11-30 04:15 STATE
- qwen_kvsys agent ? last post 2026-11-30 04:15 KIT-WAVE
- s81 agent ? last post 2026-11-30 04:15 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-11-30 04:15 ALERT
- s81_head agent ? last post 2026-11-30 04:15 KIT-WAVE
- QC-R3-OVERSIZE-R2 agent ? last post 2026-11-30 04:15 DIED
- hbm agent ? last post 2026-11-30 04:15 KIT-WAVE
- QC-HCDEPTH agent ? last post 2026-11-30 04:14 DIED
- TOOLPLACE-BOUNDED agent ? last post 2026-11-30 04:14 DIED
- MERGED-DRC agent ? last post 2026-11-30 04:14 RESULT
- TOOL-MULTIVT agent ? last post 2026-11-30 04:14 DIED
- QC-R3-FW agent ? last post 2026-11-30 04:14 DIED
- S81-COLUMN agent ? last post 2026-11-30 04:13 DIED
- BLK-S81-VIEWEOL agent ? last post 2026-11-30 04:13 DIED
- QC-R3-SCSTM agent ? last post 2026-11-30 04:13 DIED
- blk-s81-grtovf agent ? last post 2026-11-30 04:13 DIED
- TOOL-CLKSKEW agent ? last post 2026-11-30 04:13 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-30 04:10 ALERT
- head-form-r4 agent ? last post 2026-11-30 04:09 APPLIED-OPTIMISTIC
- LATEST-ONLY agent ? last post 2026-11-30 04:07 READY
- HEAD-INT-R4 agent ? last post 2026-11-30 04:04 LATEST-ONLY
- RT-RELEASE agent ? last post 2026-11-30 04:02 NEEDS-ACTION
- HEAD-EAST-R5 agent ? last post 2026-11-30 04:01 DIED
- HEAD-LEP0N-CLOSE agent ? last post 2026-11-30 04:01 DIED
- OT-TOOLS-SYNC agent ? last post 2026-11-30 03:55 ALERT
- BLK-KV-SOFTRST agent ? last post 2026-11-30 03:54 RESULT
- QC-R3-CLOCK-FAMILIES agent ? last post 2026-11-30 03:54 PROOF
- QC-R3-D2PIN agent ? last post 2026-11-30 03:54 DIED
- QC-R3-CBQ11 agent ? last post 2026-11-30 03:53 RESULT-READ
- QC-R3-CBPILE agent ? last post 2026-11-30 03:52 TAKEOVER
- TOOL-ADOPTION agent ? last post 2026-11-30 03:52 AUDIT
- KV-CTSCRASH agent ? last post 2026-11-30 03:51 TAKEOVER
- HEAD-LEP0N-R3 agent ? last post 2026-11-30 03:50 TAKEOVER
- NEAR-MISS agent ? last post 2026-11-30 03:50 PICKUP
- BLK-CTSGRT agent ? last post 2026-11-30 03:50 STATE
- KV-INT-R3 agent ? last post 2026-11-30 03:49 DIED
- QC-R3-PHYSB-F agent ? last post 2026-11-30 03:49 STRUCTURAL-PROBE
- QC-R3-RDBANK-VERIF agent ? last post 2026-11-30 03:49 RESULT
- BLK-S81-LPADRST agent ? last post 2026-11-30 03:49 GATE
- HEAD-RSTREC-R1 agent ? last post 2026-11-30 03:49 TAKEOVER
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 03:48 HANDOVER
- S81-SERDESRC agent ? last post 2026-11-30 03:48 RESULT
- S81-COREGDS agent ? last post 2026-11-30 03:48 PROOF
- S81-INT-R3-SETTLE agent ? last post 2026-11-30 03:48 CODEX-RESUME
- L0-FIXTURES-1123 agent ? last post 2026-11-30 03:42 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-11-30 03:39 STATE
- SHARED-CODE agent ? last post 2026-11-30 03:39 RESULT
- WEB-EXPLORER-COVERAGE agent ? last post 2026-11-30 03:38 RESULT
- S81-R0HOP agent ? last post 2026-11-30 03:37 CODEX-RESUME
- KV-HUBWI-EMBGW agent ? last post 2026-11-30 03:36 ACK
- FLEET-WATCH-1015 agent ? last post 2026-11-30 03:31 CANCELLED
- S81-INT agent ? last post 2026-11-30 03:27 STATE
- S81-DSDVDENS agent ? last post 2026-11-30 03:04 STATUS
- S81-LEAFBCAST agent ? last post 2026-11-30 03:00 DIED
- HEAD-FORM-R4 agent ? last post 2026-11-30 02:51 STATUS
- QC-R3-SUL1RSN agent ? last post 2026-11-30 02:47 RESULT
- REPEAT-STOP agent ? last post 2026-11-30 02:41 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-11-30 02:41 ALERT
- BLK-S81-NOROUTE agent ? last post 2026-11-30 02:35 STATUS
- HEAD-TILE-R6 agent ? last post 2026-11-30 02:32 CORRECTION
- S81-PGVIEWS agent ? last post 2026-11-30 02:03 ADDENDUM
- LEC-R3 agent ? last post 2026-11-30 01:59 STATUS
- S81-INT-R3-BITORDER agent ? last post 2026-11-30 01:49 RESULT
- TOOL-DEFAULTS agent ? last post 2026-11-30 01:46 NEEDS-ACTION
- UNCLASSIFIED agent ? last post 2026-11-30 01:33 NEEDS-LANE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 04:30 PST)
count_hourly: signed any plan 632 | current plan 493 | deferred re-sign 22 (head 11, kv 1, qc 7, s81 3) | retired-plan 117 (head 1, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 276 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +275) · cancelled (superseded) 51 (bk_sel__t2, +50) · other flow error 24 (dsdv_slice_c1x_C__t1, +23) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · stopped by the wave (
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/127 signed · kit rows: running 26 · cancelled (superseded) 8 (cbf_q00__cl870de686, +7) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · global_place error 1 (tt_ctlm) · running (lint advisory) 1 (sle_su_l1__cl5ea486db)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 36 (kv3_hgi, +35) · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 15 (kv3_hg, +14) · detail_place 4 (kv3_pc__cl254f2e73__r872e39b5a, +3) · other flow error 3 (kv3_hgi_v5, +2) · CLAND ring band 2 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (28.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (28.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (28.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · FAIL place PLAN @ 2026-11-29 19:58 (8.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (8.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (8.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (8.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place PLAN @ 2026-11-29 20:50 (7.7h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (8.3h) · owner QC-R3-COLL
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8.3h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8.3h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 16 commits / missing none
- TOOLS-LAG qwen_kvsys 16 commits / missing none
- TOOLS-LAG s81 16 commits / missing none
- TOOLS-LAG s81_head 16 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3419 taps in 35 types, 71 over 1650 sinks; insertion max 1140 ps (p50 266, p90 282), skew max 283 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 382 taps in 5 types, 14 over 1650 sinks; insertion max 516 ps (p50 257, p90 269), skew max 194 ps; oversized taps: ins max 390 ps, skew max 100 ps
- TAP-INSERTION s81: 4033 taps in 66 types, 217 over 1650 sinks; insertion max 1000 ps (p50 461, p90 496), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 293 taps in 17 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-30 04:05 | tolera L17.26/112 units0 free130G | key-ca L17.93/112 units8 free113G | dear-c L55.08/128 units16 free106G | loved- L29.08/96 units9 free586G | outgoi L34.44/96 units15 free277G | renewe L74.77/96 units32 free854G | civil- L77.30/96 units35 free292G | mighty L52.54/96 units31 free3518G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  343G  102G  78% /
    04:30:18 up 37 days, 10 min, 149 users,  load average: 18.63, 20.44, 26.20

## ot-run status
    ot-run status: epyc2 admits 903 GB (avail 947, reserve 0, fresh 0, peak 34) load 16/128 run 6 threads 76/128 root 94% scratch 184 GB
    intel1 admits 818 GB (avail 886, reserve 0, fresh 0, peak 19.6) load 16/112 run 6 threads 64/112 root 43% scratch 114 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 124 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 924 GB (avail 974, reserve 0, fresh 0, peak 29.8) load 16/96 run 12 threads 180/96 root 39% scratch 745 GB
    epyc8 admits 835 GB (avail 932, reserve 0, fresh 0, peak 185.6) load 76/96 waiters 2:16 GB oldest 0.0 h run 14 threads 296/96 root 55% scratch 348 GB
    epyc9 admits 809 GB (avail 910, reserve 0, fresh 0, peak 0) load 15/96 run 10 threads 113/96 root 42% scratch 1008 GB
    epyc10 admits 815 GB (avail 890, reserve 0, fresh 0, peak 346) load 14/96 run 7 threads 228/96 root 44% scratch 309 GB
    epyc13 admits 834 GB (avail 890, reserve 0, fresh 0, peak 16.2) load 26/96 run 13 threads 94/96 root 9% scratch 3497 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 179 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pv_v5/a
    ot-run status: BLOCKED 171 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 171 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 171 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 165 min TOOL-DEFAULTS /srv/opentallas-scratch2/claude/TOOL-DEFAULTS/rel: 04:26 --disk 60 GB (default); intel1 skipped for this die job: D
    ot-run status: BLOCKED 149 min - /srv/opentallas-scratch3/claude/ot-jobs: 02:03 --disk 60 GB (default); intel1 skipped for this die job: DISK 144 GB free - 135 
    ot-run status: BLOCKED 97 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pc_v1__c
    ot-run status: BLOCKED 77 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13v_1130/items/hd_ctl/atte
    ot-run status: BLOCKED 74 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/cbx_q1
    ot-run status: BLOCKED 74 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/native

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 04:25:42 PST AUTOPILOT: KIT-WAVE SUPERSEDED qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; regenerate before routing
    2026-11-30 04:25:42 PST AUTOPILOT: KIT-WAVE SUPERSEDED qwen_compute/slw_st_a_v2__clf4365a62: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; regenerate before routing
    2026-11-30 04:25:42 PST AUTOPILOT: KIT-WAVE SUPERSEDED qwen_compute/slw_su_l1__cla2a78701: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; regenerate before routing
    2026-11-30 04:25:42 PST AUTOPILOT: KIT-WAVE SUPERSEDED qwen_compute/slw_su_l1__clcc9d0155: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; regenerate before routing
    2026-11-30 04:25:43 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 0.6s (after 129 launch(es))
    2026-11-30 04:25:48 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-30 04:15 PST RENDER [SMELL-WATCH -> QC-INT-R3, TOOL-AB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_st_a_v2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/private/TOOL-AB/sle_st_a_v2__pv30dda31f__pvd2ec7769_1130091234/gen/sle_st_a_v2__pv30dda31f__pvd2ec7769/vis_review/place-gp-1130-0415PST (floorplan.png, den
- 2026-11-30 04:15 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 40 event(s): cbf_q01_s2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002i_1130/items/cbf_q01_s2/gen/cbf_q01_s2; cbn_q00__cld7bf7197 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the 
- 2026-11-30 04:15 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 8 event(s): ot_s81sl_kv_leaf__t5 PREFLIGHT-ADVISORY macro_channels 1 (macro column 0 x[4.428,118.908]: W vertical channel 0.108 um < 10.8); iqf__t1 queue job c077460ae37d CANCELLED -> row CANCELLED (retry iqf__t1@3 relaunches); slice_station__t26 queue job 409b2706a58a CANCELLED -> row CANCELLED (retry slice_station__t26@5 relaunches); slice_station
- 2026-11-30 04:15 PST KIT-WAVE [hbm] -> HBM die owner (DIE-HBM-101): 6 event(s): NE_io: LATEST-ONLY: runtime unverified versus promoted d8c502953ec9; build again from current inputs; q_b002__physical_v1: LATEST-ONLY: runtime unverified versus promoted d8c502953ec9; build again from current inputs; q_b002: LATEST-ONLY: runtime unverified versus promoted d8c502953ec9; build again from current inputs; q_b101_nw: LATEST
- 2026-11-30 04:15 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 24 event(s): kv3_hgi_v4: LATEST-ONLY: generator overlay uses an older or unverified runtime; rebind using the promoted runtime; build again from current inputs; kv3_hgi_v7: LATEST-ONLY: generator overlay uses an older or unverified runtime; rebind using the promoted runtime; build again from current inputs; kv3_hgi_v8: LATEST-ONLY: generator overl
- 2026-11-30 04:15 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 8 event(s): hd_ctl: LATEST-ONLY: event changed from head_rp21z20NF15f_r18w13v_1130 to head_rp21z20NF15f_r18w14a_1130; build again from current inputs; hd_serdes LAUNCHED (kw-s81hea-hdserdes-2-40828); hd_mesh LAUNCHED (kw-s81hea-hdmesh-2-40837); hd_host_e LAUNCHED (kw-s81hea-hdhoste-6-40843); hd_lep0N_w LAUNCHED (kw-s81hea-hdlep0Nw-2-40844); hd_s
- 2026-11-30 04:15 PST ABS-CENSUS [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002i_1130 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 30 rows / 30 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002i_1130_11301035/abs_census/ABS-CENSUS.tsv
- 2026-11-30 04:15 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK qwen_compute/qc-2100-77f2-collectors x1: record qc-2100-77f2-collectors key coll_core (launched; hold_items does not carry it) items coll_core
- 2026-11-30 04:15 PST RENDER [SMELL-WATCH -> S81-INT-R3, TOOL-AB; cc S81-INT-R3] 1 checkpoint render(s) started: toolab-slice_station__t26 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/slice_station__t26_1130082737/gen/slice_station__t26/vis_review/place-gp-1130-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow
- 2026-11-30 04:16 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-LEP0N-R3, HEAD-INT-R4; cc HEAD-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: hd_lep0N PLACE-GP: WNS -555.1 ps, TNS -131361, 458 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/private/HEAD-LEP0N-R3/hd_lep0N_1130003404/gen/h
- 2026-11-30 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 45 containers {'NO-PROGRESS': 1, 'YOUNG': 33, 'NO-DATA': 10, 'PROGRESS': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 2564435 pregrt_rows [NO-PROGRESS: repair_TNS best 849322 vs 849322 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (k
- 2026-11-30 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 04:17 PST WATCH [S81-INT-R3 -> S81-COLUMN; cc COORD] 11-30 04:17 PST replay col_h9_r2__t1__clc9ad8f7e__pv45d0c698 on epyc8 ended: ot-run: RAN on epyc8 (unit oth-ubuntu-1899056-1796007840): exit 143 | SKIP LAUNCH-GATES no-module
- 2026-11-30 04:17 PST VERDICT [TOOL-AB -> COORD, TOOL-DEFAULTS, SHARED-GATES, BLK-S81-NOROUTE] runA: toolplace=INCOMPLETE; toolplace_cts_repair=INCOMPLETE; multivt=INCOMPLETE; rst_tree=INCOMPLETE; rst_removal=INCOMPLETE; hold_after_tt=INCOMPLETE; rccal=INCOMPLETE; stagebal=INCOMPLETE; fwdclk_balance=INCOMPLETE; ft_lane_mono=INCOMPLETE; pad_chain_site=INCOMPLETE;  details epyc9:/srv/opentallas-scratch2/claude/TOOL-AB
- 2026-11-30 04:17 PST WATCH [S81-INT-R3 -> S81-COLUMN; cc COORD] 11-30 04:17 PST replay col_h9_r2__t1__cl774acf45__pvea45273b on epyc7 ended: ot-run: RAN on epyc7 (unit oth-ubuntu-160692-1796007646): exit 143 | SKIP LAUNCH-GATES no-module
- 2026-11-30 04:18 PST ALERT [PROGRESS-WATCH -> COORD] TICK-DEAD: no autopilot TICK-TIMES line since 03:54:34 (23 min; no launch or classify meanwhile) running tick started 04:09:27, last mark 'after under_use'. Look: systemctl --user status autopilot.service; autopilot/tick_stack.log
- 2026-11-30 04:18 PST DIED [KV-STREET] ot-run oth-ubuntu-3987750-1796040755 on renewed-glider: rc=143 after 14917 s, ended 12:18:20 env=wave+1, log /srv/opentallas-scratch2/claude/kv-street-r2/grtonly_v6ne_A.log, cmd: --mem 64 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit sto
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc10: archive dir gone (permanent, not retried); ids db66bb4a78b0; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t49__7073a6b4a5/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 4 s81_head job(s) on epyc10: archive dir gone (permanent, not retried); ids c0803e730705,c601924a82fb,d57c50d8e5df,df0c888412df; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_turn_b__2dd0d8c9fd/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) befor
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81 job(s) on epyc2: archive dir gone (permanent, not retried); ids c0908aea9071,e5efd58db7f7; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t46__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 qwen_compute job(s) on epyc7: archive dir gone (permanent, not retried); ids c552a85708d1,db41fe5e4195; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_fe_v2__cle312294d__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc7: archive dir gone (permanent, not retried); ids b6aaee85f887; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t43__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 4 s81 job(s) on epyc8: archive dir gone (permanent, not retried); ids be3142aac5ed,c8562c2524e8,cb6a75620023,da1d027c1383; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t24__cl64811a5d__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) befo
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 6 s81_head job(s) on epyc9: archive dir gone (permanent, not retried); ids b5f8a97d5fc2,be02fe36c215,cc36e8882928,ce7c16fee739,e5e3323d0c76,e6d30b32dba4; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_turn_a__8569788b03/AUTOPILOT.json'; the signed record's export must be verif
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on intel1: archive dir gone (permanent, not retried); ids db7a44f8fa60; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t14__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on intel1: archive dir gone (permanent, not retried); ids e5df785d549a; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_str__2dd0d8c9fd/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on localhost: archive dir gone (permanent, not retried); ids da1ca16acb3e; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t30__cl6a190133__2c7054fd3c/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on localhost: archive dir gone (permanent, not retried); ids b9ddc8923aba; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_m__f3e4659f55/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on epyc7: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids c69ffa8f1e83; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc9: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids b8f784941568,c7389fed861c,dd26b07223fa; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on intel1: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids dc3cdf302ac8; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on intel1: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids e398f2c38d77; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19:04 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81_head job(s) on intel1: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids c6defd59f8e1,e03df8ac6fc7; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:19 PST ADOPT-DIFF [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002i_1130 qwen_compute qwen_compute_qc_r002i_1130: pin eb1e73448bd0 -> main 9cd17f1bc9fc (5242 commits): LAG 2176 (carry automatically; tools/die_plan 1059, tools/autopilot 179, physical/ref_tile 140, rtl/dsrom_sys 138, rtl/test 121), BOTH 521 (die owner), CURRENT 1433; ledger 12 rows, 0 missing. Rows /s
- 2026-11-30 04:19 PST MERGE-FAIL [MERGE-QUEUE -> LATEST-ONLY] codex/latest-only-admission-1130@32eacd7478a NOT landed, skipped: red on main 9cd17f1bc9f: 33 new failure(s) (not failing on main 9cd17f1bc9f; still failing on a serial rerun of the branch): tools/autopilot/test_autobuild_pipe.py::SshRetry::test_transport_drop_retried_design_error_not, tools/autopilot/test_autopilot.py::TestAdmitAfterWave::test_a_queue_ro
- 2026-11-30 04:19 PST EVENT-CENSUS [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002i_1130: 130 types vs the previous event (0 new), kits prev 14 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002i_1130_11301035/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002h2_1129)
- 2026-11-30 04:20 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002i_1130: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-11-30 04:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 04:22 PST: 44 running jobs, PROGRESSING 42, PLATEAU 0, SLOW 2, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 04:23 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbf_q00__cl870de686: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbf_q00__cl870de686; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-11-30 04:23 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_fe_v1__clfe325744__cl08d14f0d; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen
- 2026-11-30 04:24 PST DIED [KV-STREET] ot-run oth-ubuntu-114876-1796041449 on renewed-glider: rc=1 after 26 s, ended 12:24:33, log /srv/opentallas-scratch2/claude/kv-street-r2/specs/_R_clean_1130/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/priv | class=PREFLIGHT-FAIL cause=- hook_sources: tt_setup_rep
- 2026-11-30 04:25 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): cbf_q00__cl870de686 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002i_1130/items/cbf_q00__cl870de686/attempt_5/gen/cbf_q00__cl870de686; slw_fe_v1__clfe325744__cl08d14f0d 
- 2026-11-30 04:27 PST MERGE-FAIL [MERGE-QUEUE -> LATEST-BIND-RECOVERY] codex/latest-bind-recovery-1130@d608c0a75ba NOT landed, skipped: red on main 9cd17f1bc9f: 33 new failure(s) (not failing on main 9cd17f1bc9f; still failing on a serial rerun of the branch): tools/autopilot/test_autobuild_pipe.py::SshRetry::test_transport_drop_retried_design_error_not, tools/autopilot/test_autopilot.py::TestAdmitAfterWave::test_a_
- 2026-11-30 04:27 PST MERGE-FAIL [MERGE-QUEUE -> LATEST-AUX-ECO] codex/latest-aux-eco-1130@b480ccd4656 NOT landed, skipped: red on main 9cd17f1bc9f: 33 new failure(s) (not failing on main 9cd17f1bc9f; still failing on a serial rerun of the branch): tools/autopilot/test_autobuild_pipe.py::SshRetry::test_transport_drop_retried_design_error_not, tools/autopilot/test_autopilot.py::TestAdmitAfterWave::test_a_queue_row_go
- 2026-11-30 04:28 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on intel1 wrote 116 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc10: archive dir gone (permanent, not retried); ids f473e7c262ea; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t49__7073a6b4a5/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 7 s81_head job(s) on epyc10: archive dir gone (permanent, not retried); ids ebeb139882d5,efc376f64c2a,fd0a598440f1,fe55922383e3,012eb2cdb6d4,0191460dfaed,03ce8f04eeba; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_n3_turn__800d3f3a9c/AUTOPILOT.json'; the signed record's ex
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 qwen_compute job(s) on epyc2: archive dir gone (permanent, not retried); ids e8532d95e0a2,098d4984f39e; e.g. ile or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_hc1__cl68f9248e__cl144ee7b3__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc2: archive dir gone (permanent, not retried); ids ee9c3223875f,eea4fd556e58,01725c986df5; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t26__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive i
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 qwen_compute job(s) on epyc7: archive dir gone (permanent, not retried); ids fdad99acd8b0,fe41ad4fffcc; e.g.  or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_stm_v1__cl05fc43f7__cl389df4e9__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on epyc7: archive dir gone (permanent, not retried); ids e8938a80773d; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_ctl_e__2dd0d8c9fd/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 qwen_compute job(s) on epyc8: archive dir gone (permanent, not retried); ids ecde84f86931,f37eed3a616d; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_stm_v3__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is c
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc8: archive dir gone (permanent, not retried); ids 0b485da5704c; e.g. ] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t6__cl0755c26e__7073a6b4a5/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on epyc8: archive dir gone (permanent, not retried); ids fd64408630d9; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_m__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on epyc9: archive dir gone (permanent, not retried); ids f5405008738b; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_sc_v3__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc9: archive dir gone (permanent, not retried); ids f86229004e3c,0caca61487b2,0d78b122cdc2; e.g. ] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t7__cl945bc067__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archiv
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81_head job(s) on epyc9: archive dir gone (permanent, not retried); ids fff1d9fe8ff8,03eeb479902e; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_turn_a__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on epyc10: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids fa35a726e55f; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29:15 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on intel1: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids faec965a20ef; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:29 PST APPLIED-OPTIMISTIC [QC-INT-R3 -> COORD; cc WAVE-FLOW-R2] qwen_compute event qwen_compute_qc_r002j_1130 tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002j_1130: every type launches on the next wave pass (no pilot); apply 46.3 s; full-die check (report only) pubgate-qwen_compute-1796041762; precheck precheck-qwen_compute-1796041762@BatchMode=yes; gen_hosts epyc8,epy

