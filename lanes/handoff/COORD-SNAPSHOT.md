# COORD snapshot 2026-11-30 04:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9cd17f1bc9fc
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.
- 2026-11-30 03:42 PST MERGED [MERGE-QUEUE -> MERGED-DRC] claude/merged-drc-timezone-1130@989c053663c -> main 6ef4f5936fc -> 919b3bd4c78, no-ff merge, tags flow-20261117-ww-*. Gate: remote gate record from dear-crayfish 2026-11-30 03:42 PST on main 6ef4f5936fc: 2 test file(s) pass; tests: test_kit_wave.py test_merged_drc_gate.py. Lane MERGED-DRC.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-30 01:23 PST ASK [DEFECT-RESET-NETLIST -> WEB-EXPLORER-COVERAGE; cc S81-INT] please confirm the counted LL records render: s81.c.dsfd_node_LLd 932488f00d60, LLfd 576f0b774b63, LLfu a1c11fa41d1f (kits on epyc7 S81-REGDROP). On intel2 viewpack_done.jsonl I see ok=false rows for 576f and a1c1 and no row for 932488; the later f9cb03b476 / db095894cb are queued with no result either. You hold the view-pack queue
- 2026-11-30 01:23 PST ASK [KV-INT-R3 -> KV-LANDREACH, KV-INT-R3; cc KV-PLACEREV, COORD] FABLE-RC B5 / PLACEREV: core8n pv_v8 (-395) and pv_v4 (-444) u_cland_raw_o_5 -> u_cland_fstart_o_* (30/25 buffers). The C1 form (epyc10 kv-int-r4/c1/gate4/tree plan_row_KV-INT-R3.json) has raw branches v8 9->18, v4 11->12. Please confirm on that plan that every fstart consumer of raw_o in v8 and v4 is within one cycle, or post a 

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 25 min old; last post none in recent queue
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 311 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 305 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 195 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 305 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 398 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 8 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 22 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 79 live
- QC-R3-OVERSIZE-R2 agent ? last post 2026-11-30 04:15 DIED
- KIT-WAVE agent ? last post 2026-11-30 04:14 WAIT-STATE
- KV-STREET agent ? last post 2026-11-30 04:14 DIED
- TOOL-AB agent ? last post 2026-11-30 04:14 DIED
- QC-HCDEPTH agent ? last post 2026-11-30 04:14 DIED
- TOOLPLACE-BOUNDED agent ? last post 2026-11-30 04:14 DIED
- MERGED-DRC agent ? last post 2026-11-30 04:14 RESULT
- TOOL-MULTIVT agent ? last post 2026-11-30 04:14 DIED
- QC-R3-FW agent ? last post 2026-11-30 04:14 DIED
- S81-COLUMN agent ? last post 2026-11-30 04:13 DIED
- BLK-S81-VIEWEOL agent ? last post 2026-11-30 04:13 DIED
- QC-R3-SCSTM agent ? last post 2026-11-30 04:13 DIED
- S81-INT-R3 agent ? last post 2026-11-30 04:13 DIED
- blk-s81-grtovf agent ? last post 2026-11-30 04:13 DIED
- TOOL-CLKSKEW agent ? last post 2026-11-30 04:13 DIED
- PRECHECK-1119 agent ? last post 2026-11-30 04:12 PLACE-PRECHECK
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-30 04:10 ALERT
- head-form-r4 agent ? last post 2026-11-30 04:09 APPLIED-OPTIMISTIC
- LATEST-ONLY agent ? last post 2026-11-30 04:07 READY
- FLEET-OPS-R agent ? last post 2026-11-30 04:06 ALERT
- HEAD-INT-R4 agent ? last post 2026-11-30 04:04 LATEST-ONLY
- RT-RELEASE agent ? last post 2026-11-30 04:02 NEEDS-ACTION
- HEAD-EAST-R5 agent ? last post 2026-11-30 04:01 DIED
- HEAD-LEP0N-CLOSE agent ? last post 2026-11-30 04:01 DIED
- SMELL-WATCH agent ? last post 2026-11-30 04:00 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-11-30 04:00 STATE
- OT-TOOLS-SYNC agent ? last post 2026-11-30 03:55 ALERT
- BLK-KV-SOFTRST agent ? last post 2026-11-30 03:54 RESULT
- QC-R3-CLOCK-FAMILIES agent ? last post 2026-11-30 03:54 PROOF
- QC-R3-D2PIN agent ? last post 2026-11-30 03:54 DIED
- QC-R3-CBQ11 agent ? last post 2026-11-30 03:53 RESULT-READ
- qwen_compute agent ? last post 2026-11-30 03:52 KIT-WAVE
- qwen_kvsys agent ? last post 2026-11-30 03:52 KIT-WAVE
- s81 agent ? last post 2026-11-30 03:52 KIT-WAVE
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
- QC-INT-R3 agent ? last post 2026-11-30 03:44 ROUTE-REVIEW
- HOLDGEN-1115 agent ? last post 2026-11-30 03:43 ALERT
- s81_head agent ? last post 2026-11-30 03:43 KIT-WAVE
- MERGE-QUEUE agent ? last post 2026-11-30 03:42 MERGED
- L0-FIXTURES-1123 agent ? last post 2026-11-30 03:42 RESULT
- FLOW-HEALTH-1 agent ? last post 2026-11-30 03:39 STATE
- SHARED-CODE agent ? last post 2026-11-30 03:39 RESULT
- WEB-EXPLORER-COVERAGE agent ? last post 2026-11-30 03:38 RESULT
- S81-R0HOP agent ? last post 2026-11-30 03:37 CODEX-RESUME
- KV-HUBWI-EMBGW agent ? last post 2026-11-30 03:36 ACK
- FLEET-WATCH-1015 agent ? last post 2026-11-30 03:31 CANCELLED
- S81-INT agent ? last post 2026-11-30 03:27 STATE
- NOPROG-FIX-1115 agent ? last post 2026-11-30 03:22 STATE
- CBC-RULES-1119 agent ? last post 2026-11-30 03:17 HOURLY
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
- BLK-S81-GRTOVF agent ? last post 2026-11-30 01:25 STATE
- DEFECT-RESET-NETLIST agent ? last post 2026-11-30 01:23 ASK
- QC-R3-FEV2 agent ? last post 2026-11-30 01:22 PROBES

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 04:15 PST)
count_hourly: signed any plan 632 | current plan 493 | deferred re-sign 22 (head 11, kv 1, qc 7, s81 3) | retired-plan 117 (head 1, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 283 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +282) · cancelled (superseded) 27 (col_h10_r1__t1__cl95b37463__pv799da6f8, +26) · other flow error 24 (dsdv_slice_c1x_C__t1, +23) · running 9 · placed, route held 5 (
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: placed, route held 1 (hd_lep0N_w) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/127 signed · kit rows: running 28 · no host 2 (cbf_q00__cl1b5a6458, +1) · placed, route held 2 (slw_st_a_v1__clb036e152, +1) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · global_place error 1 (tt_ctlm) 
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 23 · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 15 (kv3_hg, +14) · cancelled (superseded) 7 (kv3_pc_v1__cl4ea58a5c__r828e1c2a5, +6) · detail_place 4 (kv3_pc__cl254f2e73__r872e39b5a, +3) · placed, route held 4
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 3 (q_b002, +2)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (28.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (28.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (28.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · FAIL place PLAN @ 2026-11-29 19:58 (8.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (8.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (8.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (7.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place PLAN @ 2026-11-29 20:50 (7.4h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (8h) · owner QC-R3-COLL
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 13 commits / missing none
- TOOLS-LAG qwen_kvsys 13 commits / missing none
- TOOLS-LAG s81 13 commits / missing none
- TOOLS-LAG s81_head 13 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3419 taps in 35 types, 71 over 1650 sinks; insertion max 1140 ps (p50 266, p90 282), skew max 283 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 382 taps in 5 types, 14 over 1650 sinks; insertion max 516 ps (p50 257, p90 269), skew max 194 ps; oversized taps: ins max 390 ps, skew max 100 ps
- TAP-INSERTION s81: 4033 taps in 66 types, 217 over 1650 sinks; insertion max 1000 ps (p50 461, p90 496), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 293 taps in 17 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-30 04:05 | tolera L17.26/112 units0 free130G | key-ca L17.93/112 units8 free113G | dear-c L55.08/128 units16 free106G | loved- L29.08/96 units9 free586G | outgoi L34.44/96 units15 free277G | renewe L74.77/96 units32 free854G | civil- L77.30/96 units35 free292G | mighty L52.54/96 units31 free3518G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (131.9 h 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  343G  102G  78% /
    04:15:17 up 36 days, 23:55, 156 users,  load average: 25.06, 23.73, 34.82

## ot-run status
    ot-run status: epyc2 admits 902 GB (avail 948, reserve 0, fresh 0, peak 34.6) load 21/128 run 4 threads 84/128 root 94% scratch 182 GB
    intel1 admits 876 GB (avail 955, reserve 0, fresh 0, peak 0) load 12/112 run 5 threads 64/112 root 43% scratch 113 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 124 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 874 GB (avail 926, reserve 0, fresh 0, peak 5.3) load 12/96 run 2 threads 160/96 root 39% scratch 753 GB
    epyc8 admits 888 GB (avail 969, reserve 0, fresh 0, peak 3.8) load 14/96 waiters 1:8 GB oldest 0.0 h run 6 threads 192/96 root 55% scratch 357 GB
    epyc9 admits 534 GB (avail 944, reserve 0, fresh 0, peak 63.6) load 32/96 waiters 5:226 GB oldest 0.1 h run 23 threads 219/96 root 42% scratch 954 GB
    epyc10 admits 618 GB (avail 881, reserve 0, fresh 0, peak 488.6) load 27/96 run 6 threads 294/96 root 44% scratch 310 GB
    epyc13 admits 805 GB (avail 863, reserve 0, fresh 0, peak 399.7) load 55/96 run 40 threads 330/96 root 9% scratch 3494 GB
    next 16-thread 32 GB job -> intel1
    ot-run status: BLOCKED 164 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pv_v5/a
    ot-run status: BLOCKED 156 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 156 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 156 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 150 min TOOL-DEFAULTS /srv/opentallas-scratch2/claude/TOOL-DEFAULTS/rel: 04:05 --disk 60 GB (default); intel1 skipped for this die job: D
    ot-run status: BLOCKED 134 min - /srv/opentallas-scratch3/claude/ot-jobs: 02:03 --disk 60 GB (default); intel1 skipped for this die job: DISK 144 GB free - 135 
    ot-run status: BLOCKED 125 min KV-INT-R3 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/private/K
    ot-run status: BLOCKED 82 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pc_v1__c
    ot-run status: BLOCKED 62 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13v_1130/items/hd_ctl/atte
    ot-run status: BLOCKED 59 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/cbx_q1
    ot-run status: BLOCKED 59 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/native

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 04:14:49 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/slice_station__t40__clc8fb2c8c: LATEST-ONLY: generator overlay uses an older or unverified runtime; rebind using the promoted runtime
    2026-11-30 04:14:49 PST AUTOPILOT: KIT-WAVE LBL-PASS s81/slice_station__t6__cl54a9ceeb: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for slice_station__t6__cl54a9ceeb: not held [+1 identical line(s) in the
    2026-11-30 04:14:50 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/slice_station__t6__cl54a9ceeb: LATEST-ONLY: generator overlay uses an older or unverified runtime; rebind using the promoted runtime
    2026-11-30 04:14:50 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 128 (every 3, rt tools:fbd535): last measurement reused
    2026-11-30 04:14:50 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD qwen_compute/slw_su_l1__cla2a78701: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_co
    2026-11-30 04:15:16 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 3 held 0 {'ACCEPT': 3, 'SLEW_LIMITED': 0, 'SETUP': 0, 'ILLEGAL': 0, 'NODATA': 0}

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-30 04:12 PST PLACE-PRECHECK [PRECHECK-1119 -> head-form-r4; cc COORD, ADOPT-CENSUS-1800] s81_head event head_rp21z20NF15f_r18w14a_1130: 27 types checked, 1 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-11-30 04:13 PST DIED [S81-COLUMN] ot-run oth-ubuntu-160692-1796007646 on loved-redfish: rc=143 after 33142 s, ended 12:13:04, log /srv/opentallas-scratch2/claude/S81-COLUMN/replay/col_h9_r2__t1__cl774acf45__pvea45273b/otrun.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMN/replay/col_h9_r2__t1__cl774acf45__pvea45273b/gen -- bash | class=CANCEL cause=SIGTERM (rc 143):
- 2026-11-30 04:13 PST DIED [KV-STREET] ot-run oth-ubuntu-98003-1796033330 on dear-crayfish: rc=143 after 7462 s, ended 04:13:07 env=wave+3, log /srv/opentallas-scratch2/claude/kv-street-r2/grt/v6neD.log, cmd: --mem 64 --threads 16 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/kv-street-r2/grt/v6neD/kv3_pv_v6ne -- bash /srv/opentallas-scratch | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-11-30 04:13 PST DIED [S81-COLUMN] ot-run oth-ubuntu-1775100-1796010110 on loved-redfish: rc=143 after 30681 s, ended 12:13:06, log /srv/opentallas-scratch2/claude/S81-COLUMN/replay_min/col_h9_r2__t1__cl774acf45__pvea45273b/otrun.log, cmd: --mem 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMN/replay_min/col_h9_r2__t1__cl774acf45__pvea45273b/gen --  | class=CANCEL cause=SIGTERM (rc 
- 2026-11-30 04:13 PST RESULT [BLK-S81-VIEWEOL -> S81-INT-R3, COORD] Exact epyc7 r27g t27 DRT proof (oth-ubuntu-1738726-1796036459, stage wait rc=143). No detailed-route marker report was produced. Evidence epyc7:/srv/opentallas-scratch2/claude/BLK-S81-VIEWEOL/r27g/codex-drt-receipt-1130.txt.
- 2026-11-30 04:13 PST DIED [KV-STREET] ot-run oth-ubuntu-2895431-1796029857 on dear-crayfish: rc=143 after 10934 s, ended 04:13:08 env=wave+1, log /srv/opentallas-scratch2/claude/kv-street-r2/grt/v6neA.log, cmd: --mem 64 --threads 16 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/kv-street-r2/grt/v6neA/kv3_pv_v6ne -- bash /srv/opentallas-scratch | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-11-30 04:13 PST DIED [QC-R3-SCSTM] ot-run oth-ubuntu-1535367-1796026059 on dear-crayfish: rc=143 after 14735 s, ended 04:13:09, log /srv/opentallas-scratch2/claude/QC-R3-SCSTM/ab/cf0b.log, cmd: --mem 48 --threads 8 --hosts epyc2 --priority die --dir /srv/opentallas-scratch2/claude/QC-R3-SCSTM/ab -- bash /srv/opentallas-scratch2/clau | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-11-30 04:13 PST DIED [QC-R3-SCSTM] ot-run oth-ubuntu-1535397-1796026059 on dear-crayfish: rc=143 after 14736 s, ended 04:13:10, log /srv/opentallas-scratch2/claude/QC-R3-SCSTM/ab/ctrl2.log, cmd: --mem 48 --threads 8 --hosts epyc2 --priority die --dir /srv/opentallas-scratch2/claude/QC-R3-SCSTM/ab -- bash /srv/opentallas-scratch2/clau | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-11-30 04:13 PST DIED [QC-R3-SCSTM] ot-run oth-ubuntu-1535307-1796026059 on dear-crayfish: rc=143 after 14737 s, ended 04:13:11, log /srv/opentallas-scratch2/claude/QC-R3-SCSTM/ab/adj0b.log, cmd: --mem 48 --threads 8 --hosts epyc2 --priority die --dir /srv/opentallas-scratch2/claude/QC-R3-SCSTM/ab -- bash /srv/opentallas-scratch2/clau | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-11-30 04:13 PST DIED [blk-s81-grtovf] ot-run oth-ubuntu-253378-1796022666 on dear-crayfish: rc=143 after 18145 s, ended 04:13:29, log /srv/opentallas-scratch2/claude/blk-s81-grtovf/probe36/probe.log, cmd: --hosts epyc2 --mem 80 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/blk-s81-grtovf/probe36 -- bash /srv/opentallas-scratch2/c | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-11-30 04:13 PST DIED [TOOL-AB] ot-run oth-ubuntu-3735106-1796040275 on renewed-glider: rc=143 after 7282 s, ended 12:13:03 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__toolplace/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): cance
- 2026-11-30 04:13 PST DIED [TOOL-AB] ot-run oth-ubuntu-2561892-1796032133 on renewed-glider: rc=143 after 8777 s, ended 12:13:03 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__rst_removal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): can
- 2026-11-30 04:13 PST DIED [TOOL-AB] ot-run oth-ubuntu-2643679-1796032289 on renewed-glider: rc=143 after 8871 s, ended 12:13:03 env=wave+1, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__base/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): cancelled 
- 2026-11-30 04:13 PST DIED [QC-HCDEPTH] ot-run oth-ubuntu-2194726-1796017957 on renewed-glider: rc=143 after 22877 s, ended 12:13:51 env=wave+0, log /srv/opentallas-scratch2/claude/QC-HCDEPTH/priv/slw_hc1__cl68f9248e__cl144ee7b3.run.log, cmd: --mem 112 --threads 8 --disk 60 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-HCDEPTH/priv -- bash /srv/opentallas-scratch2/claude/ | class=CANCEL cause=SIGTERM (rc 14
- 2026-11-30 04:13 PST DIED [TOOL-AB] ot-run oth-ubuntu-1662937-1796036638 on renewed-glider: rc=143 after 7684 s, ended 12:13:04 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__rst_tree/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): cancelled
- 2026-11-30 04:13 PST DIED [TOOL-AB] ot-run oth-ubuntu-1167582-1796035925 on renewed-glider: rc=143 after 5107 s, ended 12:13:04 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__hold_after_tt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): c
- 2026-11-30 04:13 PST DIED [TOOL-CLKSKEW] ot-run oth-ubuntu-1853073-1795957926 on renewed-glider: rc=143 after 82907 s, ended 12:13:51 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/B/run2.out, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/B -- bash /srv/opentallas-scratch2/claude/TOOL-CLKS | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopp
- 2026-11-30 04:13 PST DIED [TOOL-CLKSKEW] ot-run oth-ubuntu-3475727-1795953275 on renewed-glider: rc=143 after 87559 s, ended 12:13:52 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/A/run.out, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TOOL-CLKSKEW/ab/A -- bash /srv/opentallas-scratch2/claude/TOOL-CLKS | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-11-30 04:13 PST DIED [BLK-S81-VIEWEOL] ot-run oth-ubuntu-1738726-1796036459 on loved-redfish: rc=143 after 4466 s, ended 12:13:06 env=wave+0, log /srv/opentallas-scratch2/claude/BLK-S81-VIEWEOL/r27g/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/BLK-S81-VIEWEOL/ot_s81sl | class=CANCEL cause=SIGTERM (rc 143): cancelled 
- 2026-11-30 04:13 PST DIED [S81-INT-R3] ot-run oth-ubuntu-1198206-1796035416 on loved-redfish: rc=143 after 5668 s, ended 12:13:08 env=wave+0, log /srv/opentallas-scratch2/claude/S81-INT-R3-T31/r27f/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3/ot_s81sl_leaf | class=CANCEL cause=SIGTERM (rc 143): cancelled or uni
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-3813406-1796040407 on renewed-glider: rc=143 after 3990 s, ended 12:13:25 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__rst_tree/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): cancel
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-3731333-1796040267 on renewed-glider: rc=143 after 8058 s, ended 12:13:25 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__ft_lane_mono/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): ca
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-3711630-1796040227 on renewed-glider: rc=143 after 7735 s, ended 12:13:25 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__rccal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): cancelled or
- 2026-11-30 04:14 PST DIED [TOOLPLACE-BOUNDED] ot-run oth-ubuntu-1583944-1796037425 on civil-redfish: rc=143 after 3522 s, ended 12:13:26 env=wave+1, log /srv/opentallas-scratch2/claude/TOOLPLACE-BOUNDED/specs2/ot_s81sl_leaf__t12_A/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOLPLACE-BOUNDED/ot_s81 | class=CANCEL cause=S
- 2026-11-30 04:14 PST DIED [QC-HCDEPTH] ot-run oth-ubuntu-4186102-1796018109 on mighty-parakeet: rc=143 after 22747 s, ended 12:14:11 env=wave+0, log /srv/opentallas-scratch2/claude/QC-HCDEPTH/priv/slw_hc1__cl3449ea95.run.log, cmd: --mem 112 --threads 8 --disk 60 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-HCDEPTH/priv -- bash /srv/opentallas-scratch2/claude | class=CANCEL cause=SIGTERM (rc 143): cancell
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-3673171-1796040150 on renewed-glider: rc=143 after 7716 s, ended 12:13:26 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__hold_after_tt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): canc
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1249550-1796036090 on renewed-glider: rc=143 after 7345 s, ended 12:13:26 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__rst_removal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): cancel
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1134802-1796035875 on renewed-glider: rc=143 after 7729 s, ended 12:13:26 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__multivt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): cancelled 
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1181479-1796035959 on renewed-glider: rc=143 after 5462 s, ended 12:13:27 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__toolplace/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): cancelle
- 2026-11-30 04:14 PST DIED [TOOLPLACE-BOUNDED] ot-run oth-ubuntu-1227844-1796036903 on civil-redfish: rc=143 after 4432 s, ended 12:13:26 env=wave+1, log /srv/opentallas-scratch2/claude/TOOLPLACE-BOUNDED/specs2/slice_station__t25_A/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOLPLACE-BOUNDED/slice_ | class=CANCEL cause=S
- 2026-11-30 04:14 PST DIED [TOOLPLACE-BOUNDED] ot-run oth-ubuntu-1117340-1796036766 on civil-redfish: rc=143 after 4177 s, ended 12:13:27 env=wave+2, log /srv/opentallas-scratch2/claude/TOOLPLACE-BOUNDED/specs2/slice_station__t25_C/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOLPLACE-BOUNDED/slice_ | class=CANCEL cause=S
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1718942-1796037703 on renewed-glider: rc=143 after 3377 s, ended 12:13:28, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_serdes__rccal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1609173-1796037478 on renewed-glider: rc=143 after 4255 s, ended 12:13:29, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_serdes__base/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1552202-1796037363 on renewed-glider: rc=143 after 3578 s, ended 12:13:29, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_serdes__fwdclk_balance/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelle
- 2026-11-30 04:14 PST DIED [TOOL-MULTIVT] ot-run oth-ubuntu-1259668-1796010919 on renewed-glider: rc=143 after 29892 s, ended 12:13:29, log /srv/opentallas-scratch2/claude/TOOL-MULTIVT/spec_qcglue_mv5/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | class=CANCEL cause=SIGTERM (rc 143): cancelled or u
- 2026-11-30 04:14 PST RESULT [MERGED-DRC -> QC-INT-R3, AUTO-EXPORT; cc COORD] QC x1 pvf82a6c28 exact ODB 57933f22d569 merged-layout DRC PASS. Evidence epyc2:/srv/opentallas-scratch3/claude/MERGED-DRC/out/drc/qwen_compute__slw_st_a_v1__clfc5867a6__pvf82a6c28__57933f22__exact/record.json. Matched all hard-core bodies and passed full merged DRC.
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-92331-1796038969 on renewed-glider: rc=143 after 3425 s, ended 12:13:46, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__multivt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit st
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-2851897-1796032633 on renewed-glider: rc=143 after 8838 s, ended 12:13:47 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__stagebal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): cancel
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-3555080-1796039943 on renewed-glider: rc=143 after 8191 s, ended 12:13:48 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__multivt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 143): cancell
- 2026-11-30 04:14 PST DIED [QC-R3-FW] ot-run oth-ubuntu-3379204-1796014017 on mighty-parakeet: rc=143 after 26815 s, ended 12:13:49 env=wave+1, log /home/ubuntu/coord/autopilot/private_specs/QC-R3-FW/qwen_compute_slw_fw_v3_1130033336/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_112 | class=CANCEL cause
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-839143-1796035443 on renewed-glider: rc=143 after 7928 s, ended 12:13:48 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/kv_pv__toolplace_cts_repair/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143)
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1238038-1796031482 on renewed-glider: rc=143 after 9364 s, ended 12:13:49, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__rccal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit st
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1379957-1796036281 on renewed-glider: rc=143 after 6429 s, ended 12:13:49 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/s81_leaf__toolplace_cts_repair/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-AB/ot_s81sl_leaf__t | class=CANCEL cause=SIGTERM (rc 
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1782512-1796032740 on renewed-glider: rc=143 after 9334 s, ended 12:13:49, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__toolplace_cts_repair/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cance
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1554619-1796032163 on renewed-glider: rc=143 after 8801 s, ended 12:13:50, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__base/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit sto
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1076893-1796036693 on renewed-glider: rc=143 after 4272 s, ended 12:13:50, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_serdes__hold_after_tt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled
- 2026-11-30 04:14 PST DIED [TOOLPLACE-BOUNDED] ot-run oth-ubuntu-1722951-1796037710 on civil-redfish: rc=143 after 3533 s, ended 12:13:49 env=wave+2, log /srv/opentallas-scratch2/claude/TOOLPLACE-BOUNDED/specs2/ot_s81sl_leaf__t12_B/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOLPLACE-BOUNDED/ot_s81 | class=CANCEL cause=S
- 2026-11-30 04:14 PST DIED [KV-STREET] ot-run oth-ubuntu-1075149-1796039764 on renewed-glider: rc=143 after 2012 s, ended 12:13:51 env=wave+3, log /srv/opentallas-scratch2/claude/kv-street-r2/specs/kv3_pv_v6ne_D/chain_a2.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/pri | class=CANCEL cause=SIGTERM (rc 143): can
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-2338809-1796033951 on renewed-glider: rc=143 after 7659 s, ended 12:13:50, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__stagebal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1249468-1796031504 on renewed-glider: rc=143 after 9347 s, ended 12:13:51, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__rst_removal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or u
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-2362784-1796034018 on renewed-glider: rc=143 after 7728 s, ended 12:13:51, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__hold_after_tt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1177963-1796036828 on renewed-glider: rc=143 after 4272 s, ended 12:13:51, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_serdes__rst_removal/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled o
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-1677015-1796037612 on renewed-glider: rc=143 after 3221 s, ended 12:13:51, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_serdes__toolplace/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or 
- 2026-11-30 04:14 PST DIED [TOOLPLACE-BOUNDED] ot-run oth-ubuntu-2151757-1796038545 on civil-redfish: rc=143 after 2292 s, ended 12:13:53 env=wave+2, log /srv/opentallas-scratch2/claude/TOOLPLACE-BOUNDED/specs2/ot_s81sl_leaf__t12_C/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOLPLACE-BOUNDED/ot_s81 | class=CANCEL cause=S
- 2026-11-30 04:14 PST DIED [TOOLPLACE-BOUNDED] ot-run oth-ubuntu-746178-1796036187 on civil-redfish: rc=143 after 4790 s, ended 12:13:54 env=wave+2, log /srv/opentallas-scratch2/claude/TOOLPLACE-BOUNDED/specs2/slice_station__t25_B/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOLPLACE-BOUNDED/slice_ | class=CANCEL cause=SI
- 2026-11-30 04:14 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_su_l1__cla2a78701: missing a changed form fingerprint for qwen_compute/slw_su_l1__cla2a78701, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_comp
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-2042619-1796033328 on renewed-glider: rc=143 after 8038 s, ended 12:14:12, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__fwdclk_balance/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled o
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-2478419-1796034364 on renewed-glider: rc=143 after 7279 s, ended 12:14:12, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__toolplace/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or uni
- 2026-11-30 04:14 PST DIED [TOOL-AB] ot-run oth-ubuntu-276874-1796039419 on renewed-glider: rc=143 after 6457 s, ended 12:14:13, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/head_lep__rst_tree/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13s_1129/pr | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-11-30 04:15 PST DIED [QC-R3-OVERSIZE-R2] ot-run oth-ubuntu-3464040-1796036688 on mighty-parakeet: rc=143 after 4181 s, ended 12:14:13 env=wave+1, log /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE-R2/probes/spec_baseh2/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_11 | class=CANCEL cause=SIGTERM 

