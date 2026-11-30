# COORD snapshot 2026-11-30 05:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9cd17f1bc9fc
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.
- 2026-11-30 03:42 PST MERGED [MERGE-QUEUE -> MERGED-DRC] claude/merged-drc-timezone-1130@989c053663c -> main 6ef4f5936fc -> 919b3bd4c78, no-ff merge, tags flow-20261117-ww-*. Gate: remote gate record from dear-crayfish 2026-11-30 03:42 PST on main 6ef4f5936fc: 2 test file(s) pass; tests: test_kit_wave.py test_merged_drc_gate.py. Lane MERGED-DRC.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-30 01:23 PST ASK [DEFECT-RESET-NETLIST -> WEB-EXPLORER-COVERAGE; cc S81-INT] please confirm the counted LL records render: s81.c.dsfd_node_LLd 932488f00d60, LLfd 576f0b774b63, LLfu a1c11fa41d1f (kits on epyc7 S81-REGDROP). On intel2 viewpack_done.jsonl I see ok=false rows for 576f and a1c1 and no row for 932488; the later f9cb03b476 / db095894cb are queued with no result either. You hold the view-pack queue
- 2026-11-30 01:23 PST ASK [KV-INT-R3 -> KV-LANDREACH, KV-INT-R3; cc KV-PLACEREV, COORD] FABLE-RC B5 / PLACEREV: core8n pv_v8 (-395) and pv_v4 (-444) u_cland_raw_o_5 -> u_cland_fstart_o_* (30/25 buffers). The C1 form (epyc10 kv-int-r4/c1/gate4/tree plan_row_KV-INT-R3.json) has raw branches v8 9->18, v4 11->12. Please confirm on that plan that every fstart consumer of raw_o in v8 and v4 is within one cycle, or post a 

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 70 min old; last post none in recent queue
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 356 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 350 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 240 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 350 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 443 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 35 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 67 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 74 live
- QC-INT-R3 agent ? last post 2026-11-30 04:57 ADOPT-BIND
- qwen_compute agent ? last post 2026-11-30 04:57 KIT-WAVE
- s81_head agent ? last post 2026-11-30 04:57 KIT-WAVE
- KIT-WAVE agent ? last post 2026-11-30 04:54 WAIT-STATE
- REPEAT-STOP agent ? last post 2026-11-30 04:54 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-11-30 04:54 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 04:48 HANDOVER
- SMELL-WATCH agent ? last post 2026-11-30 04:45 RENDER
- KV-STREET agent ? last post 2026-11-30 04:38 DIED
- S81-R0HOP agent ? last post 2026-11-30 04:37 BLOCKED
- S81-INT-R3-SETTLE agent ? last post 2026-11-30 04:37 BLOCKED
- HOLDGEN-1115 agent ? last post 2026-11-30 04:36 ALERT
- S81-INT-R3 agent ? last post 2026-11-30 04:36 DIED
- TOOL-AB agent ? last post 2026-11-30 04:33 VERDICT
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-30 04:32 ALERT
- FLEET-OPS-R agent ? last post 2026-11-30 04:28 ALERT
- MERGE-QUEUE agent ? last post 2026-11-30 04:27 MERGE-FAIL
- NOPROG-FIX-1115 agent ? last post 2026-11-30 04:22 STATE
- PRECHECK-1119 agent ? last post 2026-11-30 04:20 PLACE-PRECHECK
- PROGRESS-WATCH agent ? last post 2026-11-30 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-11-30 04:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-11-30 04:15 STATE
- qwen_kvsys agent ? last post 2026-11-30 04:15 KIT-WAVE
- s81 agent ? last post 2026-11-30 04:15 KIT-WAVE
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
- S81-SERDESRC agent ? last post 2026-11-30 03:48 RESULT
- S81-COREGDS agent ? last post 2026-11-30 03:48 PROOF
- L0-FIXTURES-1123 agent ? last post 2026-11-30 03:42 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-11-30 03:39 STATE
- SHARED-CODE agent ? last post 2026-11-30 03:39 RESULT
- WEB-EXPLORER-COVERAGE agent ? last post 2026-11-30 03:38 RESULT
- KV-HUBWI-EMBGW agent ? last post 2026-11-30 03:36 ACK
- FLEET-WATCH-1015 agent ? last post 2026-11-30 03:31 CANCELLED
- S81-INT agent ? last post 2026-11-30 03:27 STATE
- S81-DSDVDENS agent ? last post 2026-11-30 03:04 STATUS
- S81-LEAFBCAST agent ? last post 2026-11-30 03:00 DIED
- HEAD-FORM-R4 agent ? last post 2026-11-30 02:51 STATUS
- QC-R3-SUL1RSN agent ? last post 2026-11-30 02:47 RESULT
- BLK-S81-NOROUTE agent ? last post 2026-11-30 02:35 STATUS
- HEAD-TILE-R6 agent ? last post 2026-11-30 02:32 CORRECTION
- S81-PGVIEWS agent ? last post 2026-11-30 02:03 ADDENDUM

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 05:00 PST)
count_hourly: signed any plan 632 | current plan 493 | deferred re-sign 22 (head 11, kv 1, qc 7, s81 3) | retired-plan 117 (head 1, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 276 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +275) · cancelled (superseded) 51 (bk_sel__t2, +50) · other flow error 24 (dsdv_slice_c1x_C__t1, +23) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · stopped by the wave (
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/127 signed · kit rows: running 29 · kit input missing 4 (sle_st_a_v1__cl989804f6__cl18eece69, +3) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · running (lint advisory) 1 (sle_su_l1__cl5ea486db)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 36 (kv3_hgi, +35) · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 15 (kv3_hg, +14) · detail_place 4 (kv3_pc__cl254f2e73__r872e39b5a, +3) · other flow error 3 (kv3_hgi_v5, +2) · CLAND ring band 2 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (29.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (29.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (28.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · FAIL place PLAN @ 2026-11-29 19:58 (9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (8.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place PLAN @ 2026-11-29 20:50 (8.2h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (8.8h) · owner QC-R3-COLL
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8.8h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8.8h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3419 taps in 35 types, 71 over 1650 sinks; insertion max 1140 ps (p50 266, p90 282), skew max 283 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 382 taps in 5 types, 14 over 1650 sinks; insertion max 516 ps (p50 257, p90 269), skew max 194 ps; oversized taps: ins max 390 ps, skew max 100 ps
- TAP-INSERTION s81: 4033 taps in 66 types, 217 over 1650 sinks; insertion max 1000 ps (p50 461, p90 496), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 293 taps in 17 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-30 04:05 | tolera L17.26/112 units0 free130G | key-ca L17.93/112 units8 free113G | dear-c L55.08/128 units16 free106G | loved- L29.08/96 units9 free586G | outgoi L34.44/96 units15 free277G | renewe L74.77/96 units32 free854G | civil- L77.30/96 units35 free292G | mighty L52.54/96 units31 free3518G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  343G  102G  78% /
    05:00:17 up 37 days, 40 min, 146 users,  load average: 17.06, 16.58, 17.86

## ot-run status
    ot-run status: epyc2 admits 895 GB (avail 938, reserve 0, fresh 0, peak 16.1) load 14/128 run 4 threads 72/128 root 94% scratch 186 GB
    intel1 admits 903 GB (avail 971, reserve 0, fresh 0, peak 0) load 10/112 run 3 threads 62/112 root 43% scratch 119 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 76 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 871 GB (avail 936, reserve 0, fresh 0, peak 0) load 35/96 run 25 threads 316/96 root 39% scratch 772 GB
    epyc8 admits 919 GB (avail 971, reserve 0, fresh 0, peak 0.8) load 9/96 run 3 threads 150/96 root 55% scratch 381 GB
    epyc9 admits 885 GB (avail 965, reserve 0, fresh 0, peak 0) load 13/96 run 5 threads 93/96 root 42% scratch 1023 GB
    epyc10 admits 937 GB (avail 985, reserve 0, fresh 0, peak 0) load 3/96 run 0 threads 138/96 root 44% scratch 332 GB
    epyc13 admits 717 GB (avail 793, reserve 0, fresh 0, peak 15.4) load 60/96 run 33 threads 250/96 root 9% scratch 3483 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 209 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pv_v5/a
    ot-run status: BLOCKED 195 min TOOL-DEFAULTS /srv/opentallas-scratch2/claude/TOOL-DEFAULTS/rel: 04:56 --disk 60 GB (default); intel1 skipped for this die job: D
    ot-run status: BLOCKED 179 min - /srv/opentallas-scratch3/claude/ot-jobs: 02:03 --disk 60 GB (default); intel1 skipped for this die job: DISK 144 GB free - 135 
    ot-run status: BLOCKED 127 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pc_v1__
    ot-run status: BLOCKED 107 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13v_1130/items/hd_ctl/att
    ot-run status: BLOCKED 104 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/cbx_q
    ot-run status: BLOCKED 104 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/nativ

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 04:57:01 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-11-30 04:57:01 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 0 commits / missing none
    2026-11-30 04:57:27 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 26.3s (after 134 launch(es))
    2026-11-30 04:57:33 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 70 hold(s), 0 without owner/eta (HOLD-NO-TERM), 0 overdue [+4 identical line(s) in the last hour]
    2026-11-30 04:57:33 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 346 hold(s), 0 without owner/eta (HOLD-NO-TERM), 4 overdue: col_h10_r0_p1__t1__cl574cc59d__pvd7af8531 [owner S81-INT-R3] eta 11-29 18:00; col
    2026-11-30 04:57:33 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-11-30 04:31 PST DIED [KV-STREET] ot-run oth-ubuntu-302023-1796041879 on renewed-glider: rc=1 after 27 s, ended 12:31:44, log /srv/opentallas-scratch2/claude/kv-street-r2/specs/kv3_pv_v4e_R_clean_1130/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/priv | class=PREFLIGHT-FAIL cause=- hook_sources: tt
- 2026-11-30 04:32 PST ALERT [PLAN-CONFIG-DRIFT -> QC die owner (QC-INT-R3)] qwen_compute plan plan_roll_qwen_compute_r002j.json / tree qwen_compute_qc_r002j_1130: 15 plan item(s) build WITHOUT their family base's item_env (no entry of their own; add one): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 <- sle_hc0__cl929603c0__cl4baa7c9c: OT_GEN_M8_GRANT,OT_TT_SETUP_DESIGN,OT_TT_SETUP_MARGIN | sle_hc0__cl9296
- 2026-11-30 04:33 PST VERDICT [TOOL-AB -> COORD, TOOL-DEFAULTS, SHARED-GATES, BLK-S81-NOROUTE] runKR2: key_resolve=NO-HARM;  details epyc9:/srv/opentallas-scratch2/claude/TOOL-AB/runKR2/verdict.txt and verdict.json (records under wt/tools/release/tool_ab/verdicts, not committed). Nothing flipped.
- 2026-11-30 04:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 92 event(s): cbf_q00__cl1b5a6458: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; build again from current inputs; cbf_q00_s2: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; build again from current inputs; cbf_q01: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; build again from current inputs
- 2026-11-30 04:36 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 14 event(s): hd_ctl_n: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; build again from current inputs; hd_ctl: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; build again from current inputs; hd_host_e: LATEST-ONLY: runtime d8c502953ec9 versus promoted 9cd17f1bc9fc; build again from current inputs; hd_lep0N_w: LA
- 2026-11-30 04:36 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 2}: HOLD-LEAK qwen_compute/qc-2100-77f2-collectors x1: record qc-2100-77f2-collectors key coll_core (launched; hold_items does not carry it) items coll_core; HOLD-LEAK qwen_compute/qc-2100-77f2-tt-native x1: record qc-2100-77f2-tt-native key tt_ctlm (launched; hold_items does not carry it) items tt_ctlm
- 2026-11-30 04:36 PST DIED [S81-INT-R3] ot-run oth-ubuntu-843127-1796036321 on civil-redfish: rc=1 after 5899 s, ended 12:36:53, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/runG2.otrun.log, cmd: --priority die --hosts epyc10 --disk 60 --mem 400 --threads 48 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG -- env MH=f896987d7bae | class=CHECKER-RC cause=G0_PASS (finished, exit rc 1: findings or verdict
- 2026-11-30 04:37 PST BLOCKED [S81-INT-R3-SETTLE -> S81-INT-R3, COORD] The svc_lo SRAM representative awaits a passing exact formG2 bind; runG2 ended nonzero.
- 2026-11-30 04:37 PST BLOCKED [S81-R0HOP] proof kit needs a passing formG2 bind; runG2 exited nonzero.
- 2026-11-30 04:38 PST DIED [KV-STREET] ot-run oth-ubuntu-436072-1796042256 on renewed-glider: rc=1 after 29 s, ended 12:38:02, log /srv/opentallas-scratch2/claude/kv-street-r2/specs/kv3_pv_R_clean_1130/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/priv | class=PREFLIGHT-FAIL cause=- hook_sources: tt_set
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc10: archive dir gone (permanent, not retried); ids 210d96aab0ec,38ac7c6f1e1c,3a2d10ea229c; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t30__cl1653104c__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archi
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 6 s81_head job(s) on epyc10: archive dir gone (permanent, not retried); ids 2282f46a1c17,31e1b02873db,3376e15ffbf2,3510371f64ce,35fa395511d9,36eb04139e78; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_spn_wshim_tx__8569788b03/AUTOPILOT.json'; the signed record's export must b
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_kvsys job(s) on epyc2: archive dir gone (permanent, not retried); ids 1ef7e55a15d8; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_kvsys/kv3_phy__66e6607e3f/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc2: archive dir gone (permanent, not retried); ids 420963220255; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t24__cleece78ec__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on epyc7: archive dir gone (permanent, not retried); ids 364b9148fe86; e.g. 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_hc1__cl3449ea95__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered l
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81 job(s) on epyc8: archive dir gone (permanent, not retried); ids 2acb0c533199,2b82b377e5dd; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t20__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81_head job(s) on epyc8: archive dir gone (permanent, not retried); ids 2a96dcdcb720,361de5923e40; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_ctl_e__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc9: archive dir gone (permanent, not retried); ids 1a500b913cdb,268a87d8a915,4216b9492504; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t12__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive i
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 4 s81_head job(s) on epyc9: archive dir gone (permanent, not retried); ids 19262c014291,1b9daf674796,1d14783e5f6d,28ac132d3264; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_turn_a__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on intel1: archive dir gone (permanent, not retried); ids 1a809070f00f; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_su_l0__cl7a55c676__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 5 s81_head job(s) on intel1: archive dir gone (permanent, not retried); ids 117809e02f5f,1a2922344aed,244f0e799bd3,314b767a19b2,39fc82bd77f9; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_n3_transit__2dd0d8c9fd/AUTOPILOT.json'; the signed record's export must be verified (
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc8: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids 17accdd60ab7,1a17acb0165f,36639a63bbdd; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:39:51 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81_head job(s) on intel1: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids 1a2a5b164e0b,40fcc491db57; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:44 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_st_a_v2__pv4242de79 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when 
- 2026-11-30 04:45 PST RENDER [SMELL-WATCH -> KV-CTSCRASH; cc COORD] 1 checkpoint render(s) started: kv-est0104 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-CTSCRASH/postcts-est0104-1130/kit/vis_review/place-gp-1130-0445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, 
- 2026-11-30 04:45 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-R3-SUCPAD; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002i_1130/private/QC-R3-SUCPAD/slw_su_c__cl19bb38ef_1130103858/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1130-0445PST (floorplan.png, density.png, SMELL.txt wi
- 2026-11-30 04:46 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_st_a_v2__pv4242de79 FAIL FLOW (KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002i) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sl
- 2026-11-30 04:48 PST HANDOVER [FAIL-ROUTE-1115 -> QC-INT-R3] FAIL-CLASS 54d6da050d owner QC-INT-R3 qwen_compute/gen/FLOW KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into t: open 289 min, owner chain QC-R3-SCSTM > QC-INT-R3: sle_st_a_v2__pv4242de79. You inherit this class from QC-R3-SCSTM: post RESULT or ACK naming 54d6da050d within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-11-30 04:48 PST POST-APPLY-BIND [QC-INT-R3 -> COORD] qwen_compute tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002j_1130: strict bind + LATCHECK in hardlink copy /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002j_1130_postbind_1130042922 on epyc8: ELAB_RC=0 BIND_RC=0 LATCHECK_RC=0 -> PASS; log hub:/home/ubuntu/.local/state/ot-postbind/postbind-qwen_comp
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on epyc10: archive dir gone (permanent, not retried); ids 7158d9dca574; e.g. ile or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_hc2__cla3497502__cl16607c7a__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc10: archive dir gone (permanent, not retried); ids 7078ac8c9234; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t27__7073a6b4a5/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 4 s81_head job(s) on epyc10: archive dir gone (permanent, not retried); ids 44f0b92abb27,455f5a042f82,4d7031b5d791,5ab45140d850; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_spn_eshim_tx__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX)
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on epyc2: archive dir gone (permanent, not retried); ids 42e76b9d303c; e.g. 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/slw_hc0__cl1bc59e1c__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered l
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81 job(s) on epyc2: archive dir gone (permanent, not retried); ids 4b3473a70227,61c0e18d9470; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t29__cl2e5c855a__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is consider
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 5 qwen_compute job(s) on epyc7: archive dir gone (permanent, not retried); ids 42f5b6dbbca3,439acd54b30e,4e6ab61f0f24,66eaf88c6b06,68d264985de7; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_sc_v1__cl7479a5ec__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verifie
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc7: archive dir gone (permanent, not retried); ids 7482eee15597; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t24__cleece78ec__7073a6b4a5/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on epyc7: archive dir gone (permanent, not retried); ids 61b2890e22a7; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_n3_transit__2dd0d8c9fd/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81 job(s) on epyc8: archive dir gone (permanent, not retried); ids 44e7b37ca3a9,68996ba82531; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t31__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc9: archive dir gone (permanent, not retried); ids 627aab139772; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t30__cl6a190133__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 4 s81_head job(s) on epyc9: archive dir gone (permanent, not retried); ids 4a4a4fe2d8ed,6bebaacf3441,6d055f455636,748098e474c3; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_spn_eshim_tx__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) 
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc8: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids 50e563772c9c; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc9: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids 4a8221dfd649; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:50:03 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on intel1: archive AUTOPILOT.json belongs to another job id (permanent, not retried); ids 43cb77d9071f; e.g. provenance job id does not own this archive; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 04:54 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it agai
- 2026-11-30 04:54 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002j_1130 (one cause: gen|KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it agai
- 2026-11-30 04:54 PST ALERT [FLOW-GUARD -> COORD; cc KIT-OPS] CLASS-BREAKER open: 'FLOW: KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: <P>' 5 fails in 30 min; first log /home/ubuntu/coord/autopilot/kit_wave/qwen_compute_sle_st_a_v2__pv4242de79_b6741e30703a9/a6/gen.log; 7 item(s) held (no launch, no auto-retry): qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69 qwen_compute/sle_st
- 2026-11-30 04:54 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-VISUAL s81_head/hd_host_e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81_head/hd_host_e; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15
- 2026-11-30 04:57 PST ADOPT-BIND [QC-INT-R3 -> COORD] qwen_compute: post-bind GREEN and matching on every type; kit_rtl.bind_out /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002j_1130_bind -> /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002j_1130_bind_1130044835 (0 item_inputs repointed, hosts epyc8,epyc7,intel1,epyc9,epyc10,epyc13,intel2); the BIND-STALE rows re
- 2026-11-30 04:57 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): sle_st_a_v1__cl989804f6__cl18eece69 FAIL FLOW (KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002i) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1
- 2026-11-30 04:57 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 2 event(s): hd_host_e PREFLIGHT-ADVISORY macro_channels 1 (macro column 2 x[423.36,648]: E vertical channel 4.320 um < 10.8); hd_host_e AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_113

