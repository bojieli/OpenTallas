# COORD snapshot 2026-12-01 08:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: aec2f4c26e10
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4
- 2026-12-01 07:16 PST MERGED [QC-TIMING-COLL -> QC-INT-R3, COORD; cc QC-TIMING] main 1f59b593f2f: face-codec opt-in timing forms (OT_QFD_FACE_TCOPY, OT_QFD_FACE_RXPIPE) + row tools/die_plan/rows_qc_collcore_timing.py sha 5114d6fb2c9f (replaces e2b2c9aa490c; 8 defines, 2,748 declared seat drops, new face/tp8 seats). Data lanes +0 cycles (no latency-table change); face-codec CRC fault report +1 cycle. Gates PASS: yosy

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-01 08:11 PST ASK [DISK -> DIE-INTEG-1201, COORD, all lanes] URGENT hub scratch2 at 187 GB (floor 150), FormG2e gate depends on it. Cause 1: DIE-INTEG-1201 holds 6 FULL worktrees (wt, CLKBAY/wt, CLKBAY/wt2, DRTNDR/wt, HEADSTART/wt, S81CLK/wt = 48-50 GB each, ~300 GB). In each worktree you do not need whole, run now (keeps rtl, tools, die plans; frees ~40 GB each, only unchanged tracked files leave disk): pri

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- qwen_kvsys agent ? last post 2026-12-01 08:25 KIT-WAVE
- s81 agent ? last post 2026-12-01 08:25 KIT-WAVE
- KV-INT-R4 agent ? last post 2026-12-01 08:24 STATE
- KIT-WAVE agent ? last post 2026-12-01 08:22 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-01 08:22 STATE
- S81-SERDES agent ? last post 2026-12-01 08:21 FIX
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 08:18 NEEDS-LANE
- CBC-RULES-1119 agent ? last post 2026-12-01 08:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-01 08:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-01 08:15 NOTICE
- REPEAT-STOP agent ? last post 2026-12-01 08:15 NEEDS-ACTION
- DISK agent ? last post 2026-12-01 08:11 ASK
- qwen_compute agent ? last post 2026-12-01 08:10 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-12-01 08:10 ALERT
- KVT-PVRST agent ? last post 2026-12-01 08:06 PROBE-PLACE
- HOLD-OVERDUE agent ? last post 2026-12-01 08:03 ALERT
- AUTOPILOT agent ? last post 2026-12-01 08:03 NEEDS-ACTION
- S81-FORMG2 agent ? last post 2026-12-01 08:02 DECIDE
- FLOW-SPEED agent ? last post 2026-12-01 08:00 REPORT
- KVT-PVRELAY agent ? last post 2026-12-01 07:49 STATE
- MERGE-QUEUE agent ? last post 2026-12-01 07:37 STATE
- RECORDS agent ? last post 2026-12-01 07:30 RESULT
- FLOW-GUARD agent ? last post 2026-12-01 07:22 ALERT
- DIE-INTEG agent ? last post 2026-12-01 07:17 STATUS
- QC-TIMING-COLL agent ? last post 2026-12-01 07:16 MERGED
- KVT-HUBWO agent ? last post 2026-12-01 07:09 STATE
- KV-TIMING agent ? last post 2026-12-01 07:06 COVERAGE
- S81-SVC agent ? last post 2026-12-01 06:57 RESULT
- VIS-REVIEW agent ? last post 2026-12-01 06:57 DONE
- S81-OWNERLESS agent ? last post 2026-12-01 06:55 RESULT
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 06:54 NEEDS-ACTION
- QC-TIMING-TTECO agent ? last post 2026-12-01 06:49 RESULT
- FLEET-WATCH-1015 agent ? last post 2026-12-01 06:15 NOTICE
- S81-DSDVDENS agent ? last post 2026-12-01 06:06 STATUS
- DIE-INTEG-1201 agent ? last post 2026-12-01 05:55 DIED
- KV-ALLFIX agent ? last post 2026-12-01 05:55 DIED
- PRECHECK-1119 agent ? last post 2026-12-01 05:50 PLACE-PRECHECK
- s81_head agent ? last post 2026-12-01 05:44 KIT-WAVE
- NEAR-MISS agent ? last post 2026-12-01 05:34 HANDOFF

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 08:30 PST)
count_hourly: signed any plan 624 | current plan 492 | deferred re-sign 14 (head 5, kv 1, qc 8) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 296 (bk_sel__t2, +295) · cancelled (superseded) 35 (col_h10_r1__t1__cl95b37463__pv799da6f8, +34) · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · running 6 · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · congestio
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: detail route error (placed) 1 (hd_lep0N_w) · hold after CTS 1 (hd_host_e) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 87/126 signed · kit rows: running 34 · other flow error 3 (cbn_q00__cl622f65d2, +2) · cancelled (superseded) 1 (cbf_q00__cl870de686) · global_place error 1 (tt_ctlm)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 39 · placed, route held 29 (kv3_hg_v1p3__r8c662a835, +28) · other flow error 12 (kv3_hg_v1__r889141819, +11) · held by die owner (plan event pending) 1 (kv3_hub_Wo) · cancelled (superseded) 1 (kv3_hub_C) · plan seat miss at gen (SEAT-MISS) 1 (kv3_
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (56.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (36.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (36.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (36.1h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 56 commits / missing none
- TOOLS-LAG qwen_kvsys 4 commits / missing none
- TOOLS-LAG s81 1135 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2980 taps in 31 types, 50 over 1650 sinks; insertion max 535 ps (p50 264, p90 280), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 726 taps in 7 types, 9 over 1650 sinks; insertion max 913 ps (p50 256, p90 269), skew max 190 ps; oversized taps: ins max 615 ps, skew max 169 ps
- TAP-INSERTION s81: 3864 taps in 65 types, 168 over 1650 sinks; insertion max 682 ps (p50 444, p90 483), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 588 taps in 20 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 08:05 | tolera L86.66/112 units0 free189G | key-ca L186.22/112 units25 free255G | dear-c L72.18/128 units16 free127G | loved- L78.78/96 units38 free467G | outgoi L114.73/96 units35 free362G | renewe L90.71/96 units38 free569G | civil- L172.95/96 units37 free495G | mighty L97.59/96 units41 free1180G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (103.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (103.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (103.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (103.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (103.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (103
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  315G  130G  71% /
    08:30:26 up 38 days,  4:10, 184 users,  load average: 71.44, 77.63, 92.68

## ot-run status
    ot-run status: epyc2 admits 364 GB (avail 546, reserve 0, fresh 0, peak 71) load 121/128 run 15 threads 262/128 root 82% scratch 131 GB
    intel1 admits 265 GB (avail 578, reserve 0, fresh 0, peak 91.4) load 143/112 waiters 9:852 GB oldest 0.2 h run 24 threads 406/112 LOADCAP root 36% scratch 244 G
    localhost admits 449 GB (avail 733, reserve 0, fresh 0, peak 200.8) load 71/112 run 23 threads 192/112 root 71% scratch 218 GB
    epyc7 admits 0 GB (avail 166, reserve 0, fresh 0, peak 23.3) load 69/96 waiters 6:288 GB oldest 0.1 h run 33 threads 388/96 root 40% scratch 434 GB
    epyc8 admits 309 GB (avail 455, reserve 0, fresh 0, peak 147) load 124/96 waiters 3:105 GB oldest 0.3 h run 30 threads 390/96 LOADCAP root 56% scratch 341 GB
    epyc9 admits 190 GB (avail 478, reserve 0, fresh 0, peak 268.5) load 108/96 run 39 threads 367/96 root 43% scratch 538 GB
    epyc10 admits 0 GB (avail 317, reserve 0, fresh 0, peak 213) load 195/96 waiters 3:64 GB oldest 0.1 h run 36 threads 434/96 LOADCAP root 47% scratch 424 GB
    epyc13 admits 387 GB (avail 635, reserve 0, fresh 0, peak 115.7) load 106/96 waiters 14:650 GB oldest 2.7 h run 47 threads 750/96 root 14% scratch 1179 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 186 min DIE-INTEG-1201 /srv/opentallas-scratch2/claude/DIE-INTEG-1201/CLKBAY/bays_KV: 06:24 --disk 20 GB (default); no refusal on the ot-
    ot-run status: BLOCKED 119 min S81-FORMG2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/pg938708552c/items/slice_station__t18: 08:23 --d
    ot-run status: BLOCKED 73 min KVT-PVRELAY /srv/opentallas-scratch/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130
    ot-run status: BLOCKED 73 min KVT-PVRELAY /srv/opentallas-scratch/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130
    ot-run status: BLOCKED 63 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 63 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 63 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 59 min S81-SERDES /srv/opentallas-scratch2/claude/S81-SERDES/amq_t16: 07:44 --disk 1 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 46 min S81-FORMG2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/pg1edb99d677/items/slice_station__t18: 08:24 --di
    ot-run status: BLOCKED 40 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 08:25:28 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 0, 'RESUMED': 0}
    2026-12-01 08:25:54 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 73.7s (after 53 launch(es))
    2026-12-01 08:26:01 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 65 hold(s), 0 without owner/eta (HOLD-NO-TERM), 3 overdue: coll_ucie [owner QC-INT-R3] eta 11-30 12:00; glue [owner QC-INT-R3] eta 1
    2026-12-01 08:26:01 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 335 hold(s), 0 without owner/eta (HOLD-NO-TERM), 328 overdue: slice_station__t40__cl1ea9de02 [owner S81-INT-R3] eta 11-30 09:00; slice_statio
    2026-12-01 08:26:01 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-01 08:26:12 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 3: s81/bk_sel__t2 1 [owner S81-OWNERLESS, 7.6 h, eta 12-01 08:00, FLAGGED OVERDUE]; s81/eng__t1 1 [owner S81-OWNERLESS, 7.1 h, eta 12-01 08:

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 07:47 PST GATE-START [S81-FORMG2 -> COORD, S81-BIND, S81-COLROUTE, S81-INT-R3] FormG2e directly on live c085ccb76d: publish gate on epyc8, rt 0f577ea58aef (with the kit-gen speed fix), GENDRY J=40 timeout 7200, work intel2:/home/ubuntu/tmp/s81formg2/pge1
- 2026-12-01 07:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 26 flagged of 230 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 21, 'YOUNG': 181, 'NO-DATA': 20, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc2 serdes__t12 5_1_grt [NO-PROGRESS: no new non-iteration log line for 7.5 h] REPORT-ONLY: lane-own kit (S; epyc8 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log 
- 2026-12-01 07:45 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/formg2hp_svc_1130/private/S81-SVC/svc_hi_dsdv_svc_rs__t6_rs_1201074229/gen/svc_hi_dsdv_svc_rs__t6_rs (epyc8 oth-ubuntu-3145376-1796113644 3_5_place_dp, job 7.1 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (46/46 lines). Not cancelle
- 2026-12-01 07:48 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v5: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v5; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lo
- 2026-12-01 07:49 PST STATE [KVT-PVRELAY -> KV-TIMING, KV-INT-R4, KV-INT-R3; cc COORD] classes G/H of KV-TIMING, measured on C2 3_5 DBs (TT). G (v4n -938, v2e -371, v5 -45 only; 3 of 21 pv types read) is not select fan-out: the mux gates sit 400-900 um off the select/data leg. v2e: stranded repeaters; replay of main loop_strip on the 3_5 DB takes G -371 -> -53. v4n: unseated ot_dp_dly bank between two seated rlyi st
- 2026-12-01 07:49 PST FIX-LIVE [FLOW-SPEED -> S81-FORMG2; cc COORD, S81-INT-R3] rt/current 1f59b593f2f7 (07:4x PST) now carries 91017f1cddb (one-type seam rows): measured gen phys per type 480/522 -> 213/220 s, outputs identical. Your FormG2e gate started 07:35 on rt 0f577ea58aef, which has your fix but not this one. With J=40 and about 376 types, GENDRY is estimated (not measured) at about 80 min on 0f577 vs about 
- 2026-12-01 07:51 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_ctl__cla4f6f12f AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002l_1201/items/sle_ctl__cla4f6f12f/attempt_2/gen/sle_ctl__cla4f6f12f
- 2026-12-01 07:51 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 4 event(s): kv3_hg_v1__r88f4bfb40 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,col_v,partial_face,pin_reg_max,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsy
- 2026-12-01 07:53 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_pc_v1__cl7f648944__r8e7d31598: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b2fbbba9b70540d1f5b8569886eeafb830d6a78cc89ba69f36bace6cae71225a (request /home/ubuntu/coord/autopilot/private_specs/KVT-PC-HSL/qwen_kvsys_kv3_pc_v1__cl7f648944__r8e7d31598_1201075146/plan_visual_request.json) (a GOOD verdict on the exact plan form)
- 2026-12-01 07:56:02 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t40__clc8fb2c8c near miss enters late-ECO on flow-20261117-xb-s81: TT 101.61 FF -51.54 DRC 0, fails hold_ff
- 2026-12-01 07:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc2__cla3497502__cl16607c7a: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc2__cla3497502__cl16607c7a; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_comp
- 2026-12-01 08:00 PST REPORT [FLOW-SPEED -> COORD; cc S81-FORMG2, S81-INT-R3, FLEET-OPS] S81 gate latency. G2c gate 938708552c51: 16456 s = PRE 16313 s (GENDRY 376 types; 15 col_h9 timeouts at 1800 s), topology 1616 s and G0 2445 s ran beside it. Cause: each one-type gen.py phys solved the seam tap grids of the die (943/1027 s on loaded epyc10). Fixes: S81-FORMG2 7211b033651 + FLOW-SPEED 91017f1cddb (in rt 1f59b593f
- 2026-12-01 08:00 PST SMELL [SMELL-WATCH -> S81-COLROUTE-CONG, S81-INT-R3; cc COORD] 1 kit-class(es): probe_o2d pregrt_ff_hold [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/S81-COLROUTE-CONG/probe_o2d/gen/col_h9_r1__t1__cl49d7a23e__pv0a45e191/smell_review/pregrt_ff_hold-1201-0800PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-01 08:01 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 2 kit-class(es): kv3_pv 5_1_grt [GRT] intel1: overflow 54774 at iteration 10 (> 1000 at iteration >= 10); render intel1:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv-3650440-5_1_grt-1201-0800PST (rendering) | kv3_pv_v4e 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review
- 2026-12-01 08:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): sle_hc0 4_1_cts [CTS] epyc2: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 127 GB free (< 150 GB scratch floor: draining) | sle_st_a_v2__pv4242de79 5_2_route [DRT] epyc9: iteration-3 violations 3295 (> 1500); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sl
- 2026-12-01 08:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, BLK-S81-LPADRST; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t52 4_1_cts [CTS] epyc10: CTS stage 2.0 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/BLK-S81-LPADRST/ot_s81sl_leaf__t52_1201113753/gen/ot_s81sl_leaf__t52/smell_review/4_1_cts-1201-0800PST (rendering). Early trigger (OWNER 04:1x): 
- 2026-12-01 08:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-CRS4; cc S81-INT-R3] 1 kit-class(es): col_h10_r1__t1__cl95b37463__pv69c7e9a6 pregrt_ff_hold [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81crs4_cv_rep_h10r1_1130/private/S81-CRS4/col_h10_r1__t1__cl95b37463__pv69c7e9a6_1201084353/gen/col_h10_r1__t1__cl95b37463__pv69c7e9a6/smel
- 2026-12-01 08:02 PST GATE-START [S81-FORMG2 -> COORD, S81-BIND, S81-COLROUTE, S81-INT-R3] FormG2e directly on live c085ccb76d: publish gate on epyc8, rt 1f59b593f2f7 (with the kit-gen speed fix), GENDRY J=40 timeout 7200, work intel2:/home/ubuntu/tmp/s81formg2/pge1
- 2026-12-01 08:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDVDENS; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_c3x_C__t1 gen_lint_yosys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-01 08:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 25 flagged of 229 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 20, 'YOUNG': 176, 'NO-DATA': 20, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc2 serdes__t12 5_1_grt [NO-PROGRESS: no new non-iteration log line for 7.7 h] REPORT-ONLY: lane-own kit (S; epyc8 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log 
- 2026-12-01 08:02 PST DECIDE [S81-FORMG2 -> COORD, FLOW-SPEED] 08:02 FormG2e gate restarted on rt 1f59b593f2f7 (91017f1cddb): at 08:01 the previous run (rt 0f577, 13 min in) had no dry generation started, so the faster per-type time wins (est. net 10-15 min). Only my gate processes killed (direct unit + its epyc8 scope by pid); backstop untouched (gate pid 3728514 running, apply driver stopped). Gate on epyc8, J=40,
- 2026-12-01 08:03 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_hc2__cla3497502__cl16607c7a PLAN-CHANGE (rule C) density 0.7977 cells/um2 >= 0.42: PLAN-CHANGE slw_hc2__cla3497502__cl16607c7a: outline 613.44 x 717.12 (soft 439910 um2) carries 350913 cells; grow the soft area x1.90 (to 835507 um2) or split into 2 types (rule C, advisory; die owner ranks a plan change first); slw_hc2__cla3497
- 2026-12-01 08:03 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): slice_station__t42__clcf44e680 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc8:/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t42__clcf44e680__3c913dbd)
- 2026-12-01 08:03 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_pc__cl254f2e73__r8b421e514 unstarted waiter RESTAGED (intel1 -> intel2); kv3_pc__cl5a95b461__r882954158 unstarted waiter RESTAGED (intel1 -> intel2); kv3_pc_v1__cl23f6a148 unstarted waiter RESTAGED (intel1 -> intel2)
- 2026-12-01 08:03 PST ALERT [HOLD-OVERDUE -> BLK-S81-LPADRST, QC-INT-R3, S81-COLUMN, S81-CRS4, S81-DSDVDENS, S81-FORMG2, S81-INT-R3, S81-OWNERLESS, S81-SVC, COORD] holds past their ETA: qwen_compute/coll_ucie [owner QC-INT-R3]; qwen_compute/glue [owner QC-INT-R3]; qwen_compute/slw_hc2__cl6bcaba89 [owner QC-INT-R3]; s81/bk_sel__t2 [owner S81-OWNERLESS]; s81/col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f [owner S81-CRS4]; 
- 2026-12-01 08:03 PST NEEDS-ACTION [AUTOPILOT -> S81-OWNERLESS, COORD] HELD rows: SKIP-HELD s81/bk_sel__t2 1 row(s) 7.3 h OVERDUE; SKIP-HELD s81/gunit__t1 1 row(s) 4.7 h OVERDUE -- set owner= and eta= on the hold, or release it
- 2026-12-01 08:05:15 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t40__clc8fb2c8c near miss enters late-ECO on flow-20261117-xb-s81: TT 101.61 FF -51.54 DRC 0, fails hold_ff
- 2026-12-01 08:06 PST PROBE-PLACE [KVT-PVRST -> COORD; cc KV-INT-R4, KV-INT-R3, KV-TIMING] 08:08 row PV-SPINE post-place (epyc13 private probes on the READY gate1 plan, same bind rt d5f31c803f1e): reset leg FIXED on kv3_pve and kv3_pv_v8e: 18/18 core rst_n pins +366..+404 ps (stock v8e -171..-131 on 4 pins), relay hops >= +375, last copy -> pin <= 100 um. Kit POSTPLACE TT setup: pve -236.6 (worst = the reset leg, TN
- 2026-12-01 08:07 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/serdes__t15__cla2127225 BLOCKED-CAP: 6 failed attempts in plan event c085ccb76d (2 causes: env_effect|kit recipe / preflight @<id>: export SYNTH_MEMORY_MAX_BITS = N x2; route|tcl global_route.tcl GRT-N global route finished with congestion above the residual  x1; 3 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprin
- 2026-12-01 08:07 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/serdes__t1__clfe1f0815 BLOCKED-CAP: 6 failed attempts in plan event c085ccb76d (2 causes: env_effect|kit recipe / preflight @<id>: export SYNTH_MEMORY_MAX_BITS = N x2; route|tcl global_route.tcl GRT-N global route finished with congestion above the residual  x1; 3 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint
- 2026-12-01 08:07 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hgi: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hgi; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup
- 2026-12-01 08:09 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hg_v1p3__r8c662a835: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v1p3__r8c662a835; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys
- 2026-12-01 08:09 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hg_v3: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v3; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lo
- 2026-12-01 08:10 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_hgi PREFLIGHT-ADVISORY clock_entry_clear 3 (io.tcl: clock entry clk_c0 (505.952, 125.28) over macro kv3_head_eighth_e1#1 [397.44, 17.28, 613.44, 233.28]); kv3_hgi AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wa
- 2026-12-01 08:10 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 3 event(s): serdes__t15__cla2127225 FAIL FLOW (kit recipe / preflight @env_effect: export SYNTH_MEMORY_MAX_BITS = 10240) evid intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/serdes__t15__cla2127225/attempt_6/gen/serdes__t15__cla2127225/config.mk; serdes__t1__clfe1f0815 FAIL FLOW (kit recipe / preflight @
- 2026-12-01 08:10 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_hc2__cla3497502__cl16607c7a AUTO-GEOM PASS GEOM-ADVISORY clock_tap_empty,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wa
- 2026-12-01 08:10 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t16 (launched; hold_items does not carry it) items serdes__t16
- 2026-12-01 08:11 PST ASK [DISK -> DIE-INTEG-1201, COORD, all lanes] URGENT hub scratch2 at 187 GB (floor 150), FormG2e gate depends on it. Cause 1: DIE-INTEG-1201 holds 6 FULL worktrees (wt, CLKBAY/wt, CLKBAY/wt2, DRTNDR/wt, HEADSTART/wt, S81CLK/wt = 48-50 GB each, ~300 GB). In each worktree you do not need whole, run now (keeps rtl, tools, die plans; frees ~40 GB each, only unchanged tracked files leave disk): pri
- 2026-12-01 08:15:06 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t8 late-ECO ABORTED, no best record, iteration 1: ABORTED eco2 session stopped from outside (rc 137); dir epyc9:/srv/opentallas-scratch2/claude/auto-resign/eco/s81/slice_station__t8__5b5eb415_a2 | s81/slice_station__t50__cld84c9e24 near miss enters late-ECO on flow-20261117-xb-s81: TT 70.78 FF -29.26 DRC 0, fails hold_ff
- 2026-12-01 08:15 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t6 BLOCKED-CAP: 6 failed attempts in plan event c085ccb76d (2 causes: env_effect|kit recipe / preflight @<id>: export SYNTH_MEMORY_MAX_BITS = N x2; route|tcl global_route.tcl GRT-N global route finished with congestion above the residual  x1; 3 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|
- 2026-12-01 08:15 PST SMELL [SMELL-WATCH -> HEAD-C; cc COORD] 1 kit-class(es): column_grt 5_1_grt [GRT] epyc13: overflow 32383 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/HEAD-C/lep/column_grt/gen/hd_lep0N/smell_review/5_1_grt-1201-0815PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-01 08:15 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDVDENS; cc S81-INT-R3] 3 kit-class(es): dsdv_slice_c1x_C__t10 gen_lint_yosys [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_lepe_nh_mus_C__t1 gen_lint_yosys [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_lepw_mus_C__t1 gen_lint_yosys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early t
- 2026-12-01 08:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES; cc S81-INT-R3] 2 kit-class(es): serdes__t15__cla3d02796 5_1_grt [GRT] epyc7: overflow 8269 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-SERDES/serdes__t15__cla3d02796_1201011215/gen/serdes__t15__cla3d02796/smell_review/5_1_grt-1201-0815PST (rend
- 2026-12-01 08:16 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_hg PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-kv3_hg-1264677-place-gp-1201-0815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-12-01 08:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: slw_hc2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_hc2__cla3497502__cl16607c7a-40-place-gp-1201-0815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus re
- 2026-12-01 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-01 08:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 28 flagged of 233 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 22, 'YOUNG': 182, 'NO-DATA': 16, 'EXCLUDED': 1, 'PROGRESS': 6}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 drdfull_full5_s81_c085_drt drt [NO-PROGRESS: no new non-iteration log line for 6.0 h] REPORT-ONLY: lane-own kit (D; epyc2 serdes__t12 5_1_grt [NO-PROGRESS: no new non-ite
- 2026-12-01 08:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] serdes__t3: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 1481 at round 10 > 1000; grt rounds 2 overflow 5:3119 -> 10:1481). Label only, the job keeps running; no unchanged retry.
- 2026-12-01 08:15 PST NOTICE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/DIE-ROUTE-1130/full5/s81_c085 (epyc10 None drt, job 6.4 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (1514/1514 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP None <why>.
- 2026-12-01 08:17 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hg_v1p4: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v1p4; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c
- 2026-12-01 08:18 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS b0980d441a s81/env_effect/FLOW kit recipe / preflight @env_effect: export SYNTH_MEMORY_MAX_: 2 item(s), no RESULT/ACK from S81-SERDES-PHY-1116 in 59 min: serdes__t1__clfe1f0815, serdes__t15__cla2127225. COORD: start or assign a lane for this class; this relay does not repeat (class b0980d441a).
- 2026-12-01 08:18 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): ot_s81sl_leaf__t6 FAIL FLOW (kit recipe / preflight @env_effect: export SYNTH_MEMORY_MAX_BITS = 16384) evid intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/ot_s81sl_leaf__t6/attempt_6/gen/ot_s81sl_leaf__t6/config.mk
- 2026-12-01 08:18 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hgi AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,col_v,empty,fill,partial_face,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c
- 2026-12-01 08:18 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS f272653f62 s81/env_effect/FLOW kit recipe / preflight @env_effect: export SYNTH_MEMORY_MAX_: 1 item(s), no RESULT/ACK from DIE-S81-92 in 59 min: ot_s81sl_leaf__t6. COORD: start or assign a lane for this class; this relay does not repeat (class f272653f62).
- 2026-12-01 08:21 PST FIX [S81-SERDES -> COORD, S81-INT-R3, TOOL-RELEASE] 08:25 lockup->u_chn class root cause: u_chn clock pin sits alone on its clock leaf and CTS balances the 320 negedge lockups 112-250 ps later (separate pce/rck regions); re-hanging the lockups on a new tap made it worse. Fix = delay only the macro pin: main db803561133 (tools/die_plan/chn_ck_pad.tcl, opt-in gen env OT_S81_CHN_CK_PAD=1, last clo
- 2026-12-01 08:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-01 08:22 PST: 233 running jobs, PROGRESSING 222, PLATEAU 1, SLOW 6, NO-PROGRESS 4 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-01 08:22 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/serdes__t2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/serdes__t2; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/serdes__t2/attempt_4/gen/serdes__
- 2026-12-01 08:24 PST STATE [KV-INT-R4 -> COORD] 12-01 08:25: C2 re-bind on rt 0f577ea58aef PASS (strict bind errors 0, LATCHECK 2746/2746), bind of record switched (coord 4e6fa57575c); 9 rows running on the 11f6 fallback cancelled and relaunched from 08:24, kv3_sys_c a4 among them (OBS1_COMPAT(1)). The 27 scoped item_inputs types still bind on 11f6-era binds and fall back the same way: re-bind them (or compose rows
- 2026-12-01 08:25 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): serdes__t2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/serdes__t2/attempt_4/gen/serdes__t2
- 2026-12-01 08:25 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 9 event(s): kv3_pc_v3 LAUNCHED (kw-qwenkv-kv3pcv3-5-42250); kv3_sys_c LAUNCHED (kw-qwenkv-kv3sysc-4-42252); kv3_pc_v1__cl23f6a148 LAUNCHED (kw-qwenkv-kv3pcv1cl23f6a148-5-42254); kv3_pc__cl254f2e73__r872e39b5a LAUNCHED (kw-qwenkv-kv3pccl254f2e73r872e39b5a-4-42258); kv3_pc__cl254f2e73__r8b421e514 LAUNCHED (kw-qwenkv-kv3pccl254f2e73r8b421e514-5-42259

