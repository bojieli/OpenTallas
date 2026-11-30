# COORD snapshot 2026-11-30 05:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9cd17f1bc9fc
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.
- 2026-11-30 03:42 PST MERGED [MERGE-QUEUE -> MERGED-DRC] claude/merged-drc-timezone-1130@989c053663c -> main 6ef4f5936fc -> 919b3bd4c78, no-ff merge, tags flow-20261117-ww-*. Gate: remote gate record from dear-crayfish 2026-11-30 03:42 PST on main 6ef4f5936fc: 2 test file(s) pass; tests: test_kit_wave.py test_merged_drc_gate.py. Lane MERGED-DRC.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 100 min old; last post none in recent queue
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 386 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 380 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 270 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 380 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 473 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 65 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 97 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 73 live
- FLEET-OPS-R agent ? last post 2026-11-30 05:28 ALERT
- KIT-WAVE agent ? last post 2026-11-30 05:27 WAIT-STATE
- qwen_compute agent ? last post 2026-11-30 05:27 KIT-WAVE
- s81_head agent ? last post 2026-11-30 05:27 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-11-30 05:22 STATE
- SMELL-WATCH agent ? last post 2026-11-30 05:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-11-30 05:17 HOURLY
- QC-INT-R3 agent ? last post 2026-11-30 04:57 ADOPT-BIND
- REPEAT-STOP agent ? last post 2026-11-30 04:54 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-11-30 04:54 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 04:48 HANDOVER
- KV-STREET agent ? last post 2026-11-30 04:38 DIED
- S81-R0HOP agent ? last post 2026-11-30 04:37 BLOCKED
- S81-INT-R3-SETTLE agent ? last post 2026-11-30 04:37 BLOCKED
- HOLDGEN-1115 agent ? last post 2026-11-30 04:36 ALERT
- S81-INT-R3 agent ? last post 2026-11-30 04:36 DIED
- TOOL-AB agent ? last post 2026-11-30 04:33 VERDICT
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-30 04:32 ALERT
- MERGE-QUEUE agent ? last post 2026-11-30 04:27 MERGE-FAIL
- PRECHECK-1119 agent ? last post 2026-11-30 04:20 PLACE-PRECHECK
- PROGRESS-WATCH agent ? last post 2026-11-30 04:18 ALERT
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

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 05:30 PST)
count_hourly: signed any plan 632 | current plan 493 | deferred re-sign 22 (head 11, kv 1, qc 7, s81 3) | retired-plan 117 (head 1, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 276 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +275) · cancelled (superseded) 51 (bk_sel__t2, +50) · other flow error 24 (dsdv_slice_c1x_C__t1, +23) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · stopped by the wave (
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N) · placed, route held 1 (hd_lep0N_w)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/127 signed · kit rows: running 22 · placed, route held 6 (cbn_q11__cl5cc92dfe, +5) · kit input missing 4 (sle_st_a_v1__cl989804f6__cl18eece69, +3) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · global_pl
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 36 (kv3_hgi, +35) · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 15 (kv3_hg, +14) · detail_place 4 (kv3_pc__cl254f2e73__r872e39b5a, +3) · other flow error 3 (kv3_hgi_v5, +2) · CLAND ring band 2 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (29.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (29.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (29.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · FAIL place PLAN @ 2026-11-29 19:58 (9.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (9.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (9.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (9.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place PLAN @ 2026-11-29 20:50 (8.7h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (9.3h) · owner QC-R3-COLL
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (9.3h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (9.3h) · owner KIT-WAVE-1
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
    HOST-REPORT 2026-11-30 05:05 | tolera L15.77/112 units0 free77G | key-ca L9.78/112 units3 free119G | dear-c L20.90/128 units4 free191G | loved- L38.78/96 units24 free766G | outgoi L8.48/96 units3 free382G | renewe L11.17/96 units4 free1026G | civil- L7.08/96 units1 free333G | mighty L61.18/96 units29 free3474G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (130.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (130.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (130.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (130.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (130.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (130.9 h left);
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  343G  102G  78% /
    05:30:17 up 37 days,  1:10, 148 users,  load average: 15.12, 14.06, 14.56

## ot-run status
    ot-run status: epyc2 admits 913 GB (avail 953, reserve 0, fresh 0, peak 16) load 9/128 run 2 threads 56/128 root 94% scratch 191 GB
    intel1 admits 909 GB (avail 973, reserve 0, fresh 0, peak 0) load 19/112 run 1 threads 46/112 root 43% scratch 117 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 77 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_D
    epyc7 admits 875 GB (avail 943, reserve 0, fresh 0, peak 201.5) load 21/96 run 14 threads 228/96 root 39% scratch 742 GB
    epyc8 admits 925 GB (avail 977, reserve 0, fresh 0, peak 0.8) load 9/96 run 3 threads 152/96 root 55% scratch 390 GB
    epyc9 admits 898 GB (avail 964, reserve 0, fresh 0, peak 5) load 9/96 run 5 threads 93/96 root 42% scratch 1019 GB
    epyc10 admits 930 GB (avail 984, reserve 0, fresh 0, peak 0) load 3/96 run 1 threads 142/96 root 44% scratch 332 GB
    epyc13 admits 765 GB (avail 856, reserve 0, fresh 0, peak 15.4) load 42/96 run 26 threads 202/96 root 9% scratch 3442 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 225 min TOOL-DEFAULTS /srv/opentallas-scratch2/claude/TOOL-DEFAULTS/rel: 05:26 --disk 60 GB (default); intel1 skipped for this die job: D
    ot-run status: BLOCKED 157 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pc_v1__
    ot-run status: BLOCKED 137 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13v_1130/items/hd_ctl/att
    ot-run status: BLOCKED 134 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/cbx_q
    ot-run status: BLOCKED 134 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/nativ

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 05:27:00 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD qwen_compute/slw_st_a_v1__clb036e152: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
    2026-11-30 05:27:00 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/ki
    2026-11-30 05:27:25 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 4 held 0 {'ACCEPT': 4, 'SLEW_LIMITED': 0, 'SETUP': 0, 'ILLEGAL': 0, 'NODATA': 0}
    2026-11-30 05:27:34 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 33.9s (after 137 launch(es))
    2026-11-30 05:27:39 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-30 05:28:04 PST AUTOPILOT: UNDER-USE HELD WAIT-FORM 12: qwen_compute/visual verdict BAD/ISSUES, form unchanged 7 [owner KIT-WAVE-12, 0.0 h]; s81_head/visual verdict BAD/ISSUES, form unchanged 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-11-30 05:00 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on epyc9 wrote 63 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc10: archive dir gone (permanent, not retried); ids 842d85fc46f0; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t49__7073a6b4a5/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81_head job(s) on epyc10: archive dir gone (permanent, not retried); ids 74bc2ff8d9bc,8b22f9c10307; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_k5__800d3f3a9c/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 qwen_compute job(s) on epyc2: archive dir gone (permanent, not retried); ids 7b0087ea565f,8305c801ab6c,84f41290c574; e.g. o such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_st_b_v1__pv0e7b1dcc__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before t
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc2: archive dir gone (permanent, not retried); ids 7ab8bce47a64; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t28__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on epyc7: archive dir gone (permanent, not retried); ids 7c23017fbed3; e.g. ile or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered l
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc7: archive dir gone (permanent, not retried); ids 8144ebf24541; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t25__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81 job(s) on epyc9: archive dir gone (permanent, not retried); ids 819c1b5cf71c; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t38__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 qwen_compute job(s) on intel1: archive dir gone (permanent, not retried); ids 83b7fb1eb540; e.g. ile or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_hc2__cl9c4c4509__cl3edce1b8__eb1e73448b/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered 
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 2 s81 job(s) on intel1: archive dir gone (permanent, not retried); ids 81154c81424c,85d0a09f0f2c; e.g.  No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t50__cld84c9e24__3c913dbdfb/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is conside
- 2026-11-30 05:01:00 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 1 s81_head job(s) on intel1: archive dir gone (permanent, not retried); ids 82d771a0792a; e.g. [Errno 2] No such file or directory: '/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_ctl_n__8569788b03/AUTOPILOT.json'; the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 05:05 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/coll_ft__cla4a25d77: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/coll_ft__cla4a25d77; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_comput
- 2026-11-30 05:05 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-VISUAL s81_head/hd_ctl: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81_head/hd_ctl; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w1
- 2026-11-30 05:05 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-VISUAL s81_head/hd_spn_end: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81_head/hd_spn_end; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF1
- 2026-11-30 05:07 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-FORM s81_head/hd_host_e: missing a changed form fingerprint for s81_head/hd_host_e, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_
- 2026-11-30 05:08 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): coll_ft__cla4a25d77 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/coll_ft__cla4a25d77/attempt_8/gen/coll_ft__cla4a25d77; slw_st_a_v2__clf4365a62 AUTO-GEOM P
- 2026-11-30 05:08 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 8 event(s): hd_ctl_n PLAN-CHANGE (rule C) measured/plan cells 7079.67 > 1.5: PLAN-CHANGE hd_ctl_n: outline 1296 x 708.48 (soft 918190 um2) carries 42478 cells; grow the soft area x0.11 (to 101138 um2) or split into 1 types (rule C, advisory; die owner ranks a plan change first); hd_ctl_n AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placemen
- 2026-11-30 05:11:13 PST NEEDS-LANE [AUTOPILOT -> COORD] PROVENANCE write failed for 3 s81 job(s) on epyc4: write failing for 3 ticks (still retried); ids df038a2690db,e91fec6f677c,f6e1d0ac47a5; e.g. RETIRED-HOST epyc4: retired build host, never ssh'd (records there are gone; owner rule); the signed record's export must be verified (rtx-pro INDEX) before the archive is considered lost
- 2026-11-30 05:15 PST RENDER [SMELL-WATCH -> KV-CTSCRASH; cc COORD] 1 checkpoint render(s) started: kv-est0104-candidate PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-CTSCRASH/postcts-est0104-1130/candidate-kit/vis_review/place-gp-1130-0515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-11-30 05:16 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/q
- 2026-11-30 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 05:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-DSDVDENS; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-DSDVDENS/dsdv_slice_kv512_C__t1_1130110304/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1130-0515PST (floorplan.png, density.png, SMELL.txt with the GRT per
- 2026-11-30 05:18 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/coll_ft__cla4a25d77: missing a changed form fingerprint for qwen_compute/coll_ft__cla4a25d77, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/
- 2026-11-30 05:19 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_st_a_v2__clf4365a62: missing a changed form fingerprint for qwen_compute/slw_st_a_v2__clf4365a62, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-11-30 05:19 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-FORM s81_head/hd_ctl_n: missing a changed form fingerprint for s81_head/hd_ctl_n, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r1
- 2026-11-30 05:19 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-FORM s81_head/hd_ctl: missing a changed form fingerprint for s81_head/hd_ctl, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a
- 2026-11-30 05:19 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 10 event(s): sle_st_a_v1__cl67389ecd AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sle_st_a_v1__cl67389ecd/attempt_3/gen/sle_st_a_v1__cl67389ecd; sle_st_a_v1__cl989804f
- 2026-11-30 05:19 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 4 event(s): hd_ctl_n AUTO-GEOM PASS, ROUTE held: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_ctl_n/attempt_3/gen/hd_ctl_n visual verdict ISSUES; rebuild on a changed form; hd_ctl AUTO-GEOM PASS, ROUTE held: WAIT-FORM: exact kit epyc2:/srv/open
- 2026-11-30 05:19 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-FORM s81_head/hd_spn_end: missing a changed form fingerprint for s81_head/hd_spn_end, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f
- 2026-11-30 05:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 05:22 PST: 65 running jobs, PROGRESSING 63, PLATEAU 0, SLOW 2, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 05:24 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbn_q11__cl5cc92dfe: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q11__cl5cc92dfe; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-11-30 05:25 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbx_q10__cl89936551: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl89936551; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_comput
- 2026-11-30 05:25 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbx_q10__cl94a12200_h: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl94a12200_h; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-11-30 05:25 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc3__clccfc3e6b__pvcca9ff41: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc3__clccfc3e6b__pvcca9ff41; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_comp
- 2026-11-30 05:25 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3, HEAD-INT-R4] WAIT-VISUAL s81_head/hd_serdes: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81_head/hd_serdes; reviewer lane HEAD-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f
- 2026-11-30 05:27 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b: missing a changed form fingerprint for qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwe
- 2026-11-30 05:27 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769: missing a changed form fingerprint for qwen_compute/sle_st_a_v2__pv30dda31f__pvd2ec7769, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwe
- 2026-11-30 05:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 11 event(s): cbn_q11__cl5cc92dfe AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbn_q11__cl5cc92dfe/attempt_5/gen/cbn_q11__cl5cc92dfe; cbx_q10__cl89936551 AUTO-GEOM PAS
- 2026-11-30 05:27 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 3 event(s): hd_mesh PREFLIGHT-ADVISORY macro_channels 2 (macro column 2 x[190.188,224.772]: E vertical channel 7.920 um < 10.8); hd_mesh AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_11
- 2026-11-30 05:28 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on intel1 wrote 63 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references

