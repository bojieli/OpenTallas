# COORD snapshot 2026-11-30 04:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9cd17f1bc9fc
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.
- 2026-11-30 03:42 PST MERGED [MERGE-QUEUE -> MERGED-DRC] claude/merged-drc-timezone-1130@989c053663c -> main 6ef4f5936fc -> 919b3bd4c78, no-ff merge, tags flow-20261117-ww-*. Gate: remote gate record from dear-crayfish 2026-11-30 03:42 PST on main 6ef4f5936fc: 2 test file(s) pass; tests: test_kit_wave.py test_merged_drc_gate.py. Lane MERGED-DRC.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-11-30 01:23 PST ASK [DEFECT-RESET-NETLIST -> WEB-EXPLORER-COVERAGE; cc S81-INT] please confirm the counted LL records render: s81.c.dsfd_node_LLd 932488f00d60, LLfd 576f0b774b63, LLfu a1c11fa41d1f (kits on epyc7 S81-REGDROP). On intel2 viewpack_done.jsonl I see ok=false rows for 576f and a1c1 and no row for 932488; the later f9cb03b476 / db095894cb are queued with no result either. You hold the view-pack queue
- 2026-11-30 01:23 PST ASK [KV-INT-R3 -> KV-LANDREACH, KV-INT-R3; cc KV-PLACEREV, COORD] FABLE-RC B5 / PLACEREV: core8n pv_v8 (-395) and pv_v4 (-444) u_cland_raw_o_5 -> u_cland_fstart_o_* (30/25 buffers). The C1 form (epyc10 kv-int-r4/c1/gate4/tree plan_row_KV-INT-R3.json) has raw branches v8 9->18, v4 11->12. Please confirm on that plan that every fstart consumer of raw_o in v8 and v4 is within one cycle, or post a 

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 55 min old; last post none in recent queue
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 341 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 335 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 225 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 335 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 428 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 20 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 52 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 77 live
- REPEAT-STOP agent ? last post 2026-11-30 04:44 NEEDS-ACTION
- KV-STREET agent ? last post 2026-11-30 04:38 DIED
- S81-R0HOP agent ? last post 2026-11-30 04:37 BLOCKED
- S81-INT-R3-SETTLE agent ? last post 2026-11-30 04:37 BLOCKED
- qwen_compute agent ? last post 2026-11-30 04:36 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-11-30 04:36 ALERT
- s81_head agent ? last post 2026-11-30 04:36 KIT-WAVE
- S81-INT-R3 agent ? last post 2026-11-30 04:36 DIED
- TOOL-AB agent ? last post 2026-11-30 04:33 VERDICT
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-30 04:32 ALERT
- QC-INT-R3 agent ? last post 2026-11-30 04:29 APPLIED-OPTIMISTIC
- FLEET-OPS-R agent ? last post 2026-11-30 04:28 ALERT
- MERGE-QUEUE agent ? last post 2026-11-30 04:27 MERGE-FAIL
- KIT-WAVE agent ? last post 2026-11-30 04:23 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-11-30 04:22 STATE
- PRECHECK-1119 agent ? last post 2026-11-30 04:20 PLACE-PRECHECK
- PROGRESS-WATCH agent ? last post 2026-11-30 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-11-30 04:17 HOURLY
- SMELL-WATCH agent ? last post 2026-11-30 04:16 SMELL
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
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 03:48 HANDOVER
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
- FLOW-GUARD agent ? last post 2026-11-30 02:41 ALERT
- BLK-S81-NOROUTE agent ? last post 2026-11-30 02:35 STATUS
- HEAD-TILE-R6 agent ? last post 2026-11-30 02:32 CORRECTION
- S81-PGVIEWS agent ? last post 2026-11-30 02:03 ADDENDUM
- LEC-R3 agent ? last post 2026-11-30 01:59 STATUS
- S81-INT-R3-BITORDER agent ? last post 2026-11-30 01:49 RESULT
- TOOL-DEFAULTS agent ? last post 2026-11-30 01:46 NEEDS-ACTION

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 04:45 PST)
count_hourly: signed any plan 632 | current plan 493 | deferred re-sign 22 (head 11, kv 1, qc 7, s81 3) | retired-plan 117 (head 1, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: held by die owner (plan event pending) 276 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +275) · cancelled (superseded) 51 (bk_sel__t2, +50) · other flow error 24 (dsdv_slice_c1x_C__t1, +23) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · stopped by the wave (
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/127 signed · kit rows: running 33 · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · running (lint advisory) 1 (sle_su_l1__cl5ea486db)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: cancelled (superseded) 36 (kv3_hgi, +35) · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 15 (kv3_hg, +14) · detail_place 4 (kv3_pc__cl254f2e73__r872e39b5a, +3) · other flow error 3 (kv3_hgi_v5, +2) · CLAND ring band 2 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (29.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (29.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (28.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · FAIL place PLAN @ 2026-11-29 19:58 (8.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (8.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (8.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (8.3h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place PLAN @ 2026-11-29 20:50 (7.9h) · owner S81-INT-R3
- [ ] STALE.QC 3 (cores 0, types 3) · by owner: KIT-WAVE-1 2, QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (8.5h) · owner QC-R3-COLL
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8.5h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-29 20:13 (8.5h) · owner KIT-WAVE-1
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
    04:45:17 up 37 days, 25 min, 150 users,  load average: 15.07, 16.99, 20.33

## ot-run status
    ot-run status: epyc2 admits 906 GB (avail 947, reserve 0, fresh 0, peak 18.7) load 14/128 run 4 threads 84/128 root 94% scratch 186 GB
    intel1 admits 902 GB (avail 966, reserve 0, fresh 0, peak 0) load 13/112 run 2 threads 58/112 root 43% scratch 123 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 122 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 917 GB (avail 967, reserve 0, fresh 0, peak 99.3) load 21/96 waiters 5:40 GB oldest 0.0 h run 15 threads 178/96 root 39% scratch 802 GB
    epyc8 admits 889 GB (avail 945, reserve 0, fresh 0, peak 67.1) load 12/96 run 4 threads 198/96 root 55% scratch 364 GB
    epyc9 admits 858 GB (avail 953, reserve 0, fresh 0, peak 0) load 15/96 run 7 threads 105/96 root 42% scratch 1026 GB
    epyc10 admits 931 GB (avail 983, reserve 0, fresh 0, peak 0) load 5/96 run 2 threads 154/96 root 44% scratch 317 GB
    epyc13 admits 839 GB (avail 898, reserve 0, fresh 0, peak 120.9) load 35/96 waiters 5:51 GB oldest 0.1 h run 30 threads 156/96 root 9% scratch 3500 GB
    next 16-thread 32 GB job -> intel1
    ot-run status: BLOCKED 194 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pv_v5/a
    ot-run status: BLOCKED 186 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 186 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 186 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_s
    ot-run status: BLOCKED 180 min TOOL-DEFAULTS /srv/opentallas-scratch2/claude/TOOL-DEFAULTS/rel: 04:36 --disk 60 GB (default); intel1 skipped for this die job: D
    ot-run status: BLOCKED 164 min - /srv/opentallas-scratch3/claude/ot-jobs: 02:03 --disk 60 GB (default); intel1 skipped for this die job: DISK 144 GB free - 135 
    ot-run status: BLOCKED 112 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pc_v1__
    ot-run status: BLOCKED 92 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w13v_1130/items/hd_ctl/atte
    ot-run status: BLOCKED 89 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/cbx_q1
    ot-run status: BLOCKED 89 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/native

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 04:44:51 PST AUTOPILOT: KIT-WAVE REAP qwen_kvsys/kv3_hg_v1p4@4: row CANCELLED; units []
    2026-11-30 04:44:51 PST AUTOPILOT: KIT-WAVE REAP qwen_kvsys/kv3_hg_v1p5@4: row CANCELLED; units []
    2026-11-30 04:44:52 PST AUTOPILOT: KIT-WAVE REAP qwen_kvsys/kv3_hg_v1p6@4: row CANCELLED; units []
    2026-11-30 04:44:52 PST AUTOPILOT: KIT-WAVE REAP cap 40 reached; the rest next tick
    2026-11-30 04:44:53 PST AUTOPILOT: KIT-WAVE REAP remote stop: queued in background (autopilot/remote_stops.log)
    2026-11-30 04:45:05 PST AUTOPILOT: KIT-WAVE RECLAIM-SWEEP 12 terminal attempt(s) reaped through the delete guard

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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

