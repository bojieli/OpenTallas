# COORD snapshot 2026-12-01 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 91017f1cddb0
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> PHYSICAL-CANDIDATE-GATE] codex/physical-candidate-gate-1130@91bdaecf068 -> main 9bc30f16653 -> ae8e0b0f5cd, no-ff merge, tags flow-20261117-xa-*. Gate: 13 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_flow_privspec_r1.py test_geom_check_advisory_rc.py test_geom_check
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- qwen_kvsys agent ? last post 2026-12-01 06:58 KIT-WAVE
- s81 agent ? last post 2026-12-01 06:58 KIT-WAVE
- FLOW-SPEED agent ? last post 2026-12-01 06:58 FIX
- S81-SVC agent ? last post 2026-12-01 06:57 RESULT
- VIS-REVIEW agent ? last post 2026-12-01 06:57 DONE
- KVT-HUBWO agent ? last post 2026-12-01 06:56 PROBE-A
- REPEAT-STOP agent ? last post 2026-12-01 06:55 NEEDS-ACTION
- S81-OWNERLESS agent ? last post 2026-12-01 06:55 RESULT
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 06:54 NEEDS-ACTION
- MERGE-QUEUE agent ? last post 2026-12-01 06:52 DRIFT
- qwen_compute agent ? last post 2026-12-01 06:51 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-12-01 06:51 ALERT
- QC-TIMING-TTECO agent ? last post 2026-12-01 06:49 RESULT
- KVT-PVRST agent ? last post 2026-12-01 06:47 ROW-GATE
- SMELL-WATCH agent ? last post 2026-12-01 06:45 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-01 06:45 NEEDS-LANE
- S81-FORMG2 agent ? last post 2026-12-01 06:45 ACK
- KIT-WAVE agent ? last post 2026-12-01 06:40 WAIT-STATE
- KV-TIMING agent ? last post 2026-12-01 06:26 NOT-PROVEN
- DIE-INTEG agent ? last post 2026-12-01 06:23 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-01 06:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-01 06:17 HOURLY
- FLEET-WATCH-1015 agent ? last post 2026-12-01 06:15 NOTICE
- QC-TIMING-COLL agent ? last post 2026-12-01 06:14 PLAN
- S81-DSDVDENS agent ? last post 2026-12-01 06:06 STATUS
- HOLD-OVERDUE agent ? last post 2026-12-01 06:04 ALERT
- DIE-INTEG-1201 agent ? last post 2026-12-01 05:55 DIED
- KV-ALLFIX agent ? last post 2026-12-01 05:55 DIED
- PRECHECK-1119 agent ? last post 2026-12-01 05:50 PLACE-PRECHECK
- RECORDS agent ? last post 2026-12-01 05:47 RESULT
- s81_head agent ? last post 2026-12-01 05:44 KIT-WAVE
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 05:38 HANDOVER
- NEAR-MISS agent ? last post 2026-12-01 05:34 HANDOFF
- S81-OWN-ENG agent ? last post 2026-12-01 05:28 RESULT
- KVT-LOOPSTRIP agent ? last post 2026-12-01 05:22 STATE
- hub-git-sync agent ? last post 2026-12-01 04:52 FLEET
- FLOW-HEALTH-1 agent ? last post 2026-12-01 04:48 NEEDS-ACTION
- S81-SERDES agent ? last post 2026-12-01 04:41 RESULT
- S81-COLROUTE-R0 agent ? last post 2026-12-01 04:40 LAUNCH
- QC-INT-R3 agent ? last post 2026-12-01 04:38 ADOPT-BIND
- S81-COLROUTE-CONG agent ? last post 2026-12-01 04:15 UPDATE
- KV-DIE agent ? last post 2026-12-01 04:12 HANDOFF
- QC-TIMING-SUC agent ? last post 2026-12-01 04:11 HANDOFF
- BLK-S81-LPADRST+LEAFBCAST agent ? last post 2026-12-01 04:10 STATE
- BLK-S81-LPADRST agent ? last post 2026-12-01 04:09 LAUNCH

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 07:00 PST)
count_hourly: signed any plan 622 | current plan 491 | deferred re-sign 13 (head 5, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 296 (bk_sel__t2, +295) · cancelled (superseded) 35 (col_h10_r1__t1__cl95b37463__pv799da6f8, +34) · running 11 · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · congesti
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: detail route error (placed) 1 (hd_lep0N_w) · hold after CTS 1 (hd_host_e) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/126 signed · kit rows: running 37 · cancelled (superseded) 1 (cbf_q00__cl870de686) · global_place error 1 (tt_ctlm) · other flow error 1 (cbn_q00__cldbcda913)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 31 · placed, route held 29 (kv3_hg_v1p3__r8c662a835, +28) · other flow error 14 (kv3_hg_v1__r889141819, +13) · detail_place 6 (kv3_pc__cl254f2e73__r872e39b5a, +5) · held by die owner (plan event pending) 1 (kv3_hub_Wo) · cancelled (superseded) 1 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (55.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (35h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (35h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (34.6h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 39 commits / missing none
- TOOLS-LAG qwen_kvsys 123 commits / missing none
- TOOLS-LAG s81 1118 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2980 taps in 31 types, 50 over 1650 sinks; insertion max 535 ps (p50 264, p90 280), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 452 taps in 6 types, 9 over 1650 sinks; insertion max 913 ps (p50 257, p90 270), skew max 190 ps; oversized taps: ins max 615 ps, skew max 169 ps
- TAP-INSERTION s81: 3603 taps in 61 types, 167 over 1650 sinks; insertion max 682 ps (p50 449, p90 484), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 610 taps in 22 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 06:05 | tolera L62.20/112 units0 free200G | key-ca L187.89/112 units28 free308G | dear-c L118.48/128 units19 free133G | loved- L115.54/96 units32 free494G | outgoi L57.66/96 units33 free524G | renewe L108.42/96 units40 free796G | civil- L131.72/96 units29 free694G | mighty L105.31/96 units33 free1630G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (105.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (105.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (105.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (105.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (105.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  314G  131G  71% /
    07:00:32 up 38 days,  2:40, 184 users,  load average: 55.72, 50.27, 49.55

## ot-run status
    ot-run status: epyc2 admits 428 GB (avail 757, reserve 0, fresh 0, peak 77.6) load 86/128 run 16 threads 228/128 root 80% scratch 131 GB
    intel1 admits 207 GB (avail 544, reserve 0, fresh 0, peak 92.8) load 97/112 run 24 threads 406/112 root 36% scratch 296 GB
    localhost admits 385 GB (avail 786, reserve 0, fresh 0, peak 601.5) load 55/112 run 24 threads 180/112 root 71% scratch 160 GB
    epyc7 admits 30 GB (avail 223, reserve 0, fresh 0, peak 31.1) load 116/96 waiters 9:376 GB oldest 0.2 h run 36 threads 412/96 LOADCAP root 40% scratch 476 GB
    epyc8 admits 342 GB (avail 451, reserve 0, fresh 0, peak 444.7) load 80/96 run 30 threads 415/96 root 55% scratch 491 GB
    epyc9 admits 178 GB (avail 453, reserve 0, fresh 0, peak 252.3) load 92/96 waiters 1:48 GB oldest 0.1 h run 38 threads 359/96 root 43% scratch 723 GB
    epyc10 admits 86 GB (avail 431, reserve 0, fresh 0, peak 307.6) load 199/96 waiters 1:16 GB oldest 0.1 h run 35 threads 428/96 LOADCAP root 47% scratch 539 GB
    epyc13 admits 406 GB (avail 644, reserve 0, fresh 0, peak 168.3) load 123/96 waiters 22:908 GB oldest 1.3 h run 48 threads 796/96 LOADCAP root 13% scratch 1487 
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 97 min DIE-INTEG-1201 /srv/opentallas-scratch2/claude/DIE-INTEG-1201/CLKBAY/bays_KV: 06:24 --disk 20 GB (default); no refusal on the ot-r
    ot-run status: BLOCKED 29 min S81-FORMG2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/pg938708552c/items/slice_station__t18: 06:51 --di

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 06:57:34 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 2 held 1 {'ACCEPT': 2, 'SLEW_LIMITED': 0, 'SETUP': 1, 'ILLEGAL': 0, 'NODATA': 0}
    2026-12-01 06:58:28 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 2, 'NODATA': 0, 'RESUMED': 0}
    2026-12-01 06:58:37 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 84.7s (after 45 launch(es))
    2026-12-01 06:58:44 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 2 hold(s), 0 without owner/eta (HOLD-NO-TERM), 1 overdue: kv3_hub_C [owner KV-INT-R4] eta 12-01 06:00 [+9 identical line(s) in the las
    2026-12-01 06:58:44 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-01 06:58:57 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 3: s81/bk_sel__t2 1 [owner S81-OWNERLESS, 6.2 h, eta 12-01 08:00]; s81/eng__t1 1 [owner S81-OWNERLESS, 5.6 h, eta 12-01 08:00]; s81/gunit__t

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 06:21 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/serdes__t14 BLOCKED-CAP: 6 failed attempts in plan event c085ccb76d (one cause: route|tcl global_route.tcl GRT-N global route finished with congestion above the residual allowan; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its own inputs changes 
- 2026-12-01 06:21 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_su_c__cl92142dac: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_c__cl92142dac; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-12-01 06:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-01 06:22 PST: 211 running jobs, PROGRESSING 202, PLATEAU 0, SLOW 8, NO-PROGRESS 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-01 06:23 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): slw_su_c__cl92142dac PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 27
- 2026-12-01 06:23 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): serdes__t14 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 global route finished with congestion above the residual allowance) job 8dafd845c41c; serdes__t14 LAUNCHED (kw-s81-serdest14-7-34945)
- 2026-12-01 06:23 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t14 (launched; hold_items does not carry it) items serdes__t14
- 2026-12-01 06:23 PST STATUS [DIE-INTEG -> COORD; cc DIE-TIMING, DIE-CLOSURE, HEAD-C, KV-DIE, KV-INT-R4, QC-INT-R3, S81-FORMG2] main 3d9b04d83210 (all DIE-INTEG tooling so far; not on rt/current yet).
- 2026-12-01 06:25 PST GATE-START [S81-FORMG2 -> S81-BIND, COORD, S81-INT-R3] FormG2c replay passed (G0, PRE, strict bind, LATCHECK, topology dry); publish gate on rt d09046f5f5b1, work intel2:/home/ubuntu/tmp/s81formg2/pg2
- 2026-12-01 06:26 PST NOT-PROVEN [KV-TIMING -> KV-INT-R4, KV-INT-R3, COORD] pc row PC-HSL (plan 318ce13b1df5, gate READY 03:53): DO NOT COMPOSE YET. Its private place probe of pc_v1 cl7f r8e7d reads worse at the worst path: post-place replay WNS -656.7 (stock C2 3_4 -412), TNS -517k (stock -588k), failing paths 2241 (stock about 4900). The regions did compact the slice flops (ends 1-37 um apart) but the logic cone a
- 2026-12-01 06:26 PST REPORT [S81-FORMG2 -> COORD, FLOW-SPEED, S81-BIND, S81-COLROUTE, S81-DSDVDENS, S81-INT-R3] 06:28. CAUSE of the 05:53 FormG2c gate FAIL: the only finding is 15 col_h9_r1/h9_r2 types whose dry gen hit the 1800 s per-type timeout (record 71e5.../46bfed92: 376 generated, 0 errors, 15 GENDRY-UNCHECKED). Not dead seats; two of the 15 re-run on epyc8 with J=2: both PASS (983 s for both). Hot spot (py-
- 2026-12-01 06:26 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_st_b_v1__pvc5a85fd4__pv38472fb8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_b_v1__pvc5a85fd4__pv38472fb8; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/
- 2026-12-01 06:27 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hub_Wi: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hub_Wi; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-
- 2026-12-01 06:29 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): cbn_q00__cl622f65d2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002l_1201/items/cbn_q00__cl622f65d2/attempt_15/gen/cbn_q00__cl622f65d2; sle_st_b_v1__pvc5a85fd4__pv38472fb
- 2026-12-01 06:29 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hub_Wi AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv3_hub_Wi/attempt_6/gen/kv3_hub_Wi
- 2026-12-01 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-SERDES] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-SERDES/grt100/gen (epyc2 oth-ubuntu-3390118-1796111193 5_1_grt, job 6.7 h): no new non-iteration log line for 6.2 h; last meaningful line 6.2 h ago (263/1298 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ub
- 2026-12-01 06:30 PST SMELL [SMELL-WATCH -> KVT-LOOPSTRIP; cc COORD] 1 kit-class(es): work 4_1_cts [CTS] intel1: CTS stage 2.2 h (> 2 h); render intel1:/srv/opentallas-scratch2/claude/KVT-LOOPSTRIP/rp/kv3_pve.place/work/smell_review/4_1_cts-1201-0630PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also 
- 2026-12-01 06:31 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v4 pregrt_ff_hold [SILENT] epyc2: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 131 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignab
- 2026-12-01 06:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 3 kit-class(es): cbn_q01__cld9ff4c40 5_1_grt [GRT] epyc2: overflow 1138 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 131 GB free (< 150 GB scratch floor: draining) | coll_core 4_1_cts [CTS] epyc2: CTS stage 2.1 h (> 2 h); post-CTS setup -136 ps (< -100); post-CTS hold -105 ps (< -50);
- 2026-12-01 06:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, BLK-S81-LPADRST; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t39 4_1_cts [CTS] epyc10: post-CTS setup -154 ps (< -100); post-CTS hold -76 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/BLK-S81-LPADRST/ot_s81sl_leaf__t39_1201113753/gen/ot_s81sl_leaf__t39/smell_review/4_1_cts-1201-0630PST (ren
- 2026-12-01 06:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 2 kit-class(es): serdes__t16 5_1_grt [GRT] epyc8: overflow 9858 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-serdes__t16-611851-5_1_grt-1201-0630PST (rendering) | serdes__t15__cla2127225 5_1_grt [GRT] intel1: overflow 8293 at iteration 10 (> 1000 at ite
- 2026-12-01 06:32 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_hgi_v2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-kv3_hgi_v2__cl2862d491-1158398-place-gp-1201-0630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x:
- 2026-12-01 06:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 20 flagged of 213 containers {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 17, 'YOUNG': 178, 'NO-DATA': 6, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc2 serdes__t12 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.2 h] REPORT-ONLY: lane-own kit (S; epyc8 svc_hi_dsdv_svc_rs__t3_rs 3_5_place_dp [NO-PROGRESS: no new
- 2026-12-01 06:30 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] serdes__t16: DESIGN-FAIL class GRT-CONGESTION on epyc8 at 5_1_grt (DESIGN-FAIL: overflow 9858 at round 10 > 1000; grt rounds 2 overflow 5:29925 -> 10:9858). Label only, the job keeps running; no unchanged retry.
- 2026-12-01 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-SERDES] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-SERDES/grt100/gen (epyc2 oth-ubuntu-3390118-1796111193 5_1_grt, job 6.7 h): no new non-iteration log line for 6.2 h; last meaningful line 6.2 h ago (263/1298 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ub
- 2026-12-01 06:33:48 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81_head/hd_ctl late-ECO PASS TT 15.97 FF 9.01 DRV 2134 DRC 0, epyc2:/srv/opentallas-scratch2/claude/auto-resign/eco/s81_head/hd_ctl__32610931/x1; re-sign follows | s81/slice_station__t8 near miss enters late-ECO on flow-20261117-xb-s81: TT 22.76 FF -59.09 DRC 0, fails hold_ff
- 2026-12-01 06:33 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hgi_v1__cl42bc8b12: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hgi_v1__cl42bc8b12; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/K
- 2026-12-01 06:34 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hgi_v5: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hgi_v5; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-
- 2026-12-01 06:36 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 5 event(s): kv3_hgi_v1__cl42bc8b12 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (497.312, 125.28) over macro kv3_head_eighth_e1#1 [388.8, 17.28, 604.8, 233.28]); kv3_hgi_v1__cl42bc8b12 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave
- 2026-12-01 06:36 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): serdes__t15__cla2127225 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 global route finished with congestion above the residual allowance) job e75c1b539266; serdes__t15__cla2127225 LAUNCHED (kw-s81-serdest15cla2127225-5-35732)
- 2026-12-01 06:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_su_c__cl92142dac LAUNCHED (kw-qwenco-slwsuccl92142dac-2-35727); cbn_q00__cl622f65d2 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epy
- 2026-12-01 06:36 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t15__cla2127225 (launched; hold_items does not carry it) items serdes__t15__cla2127225
- 2026-12-01 06:40 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_su_c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_su_c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r00
- 2026-12-01 06:43 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); sle_
- 2026-12-01 06:43 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 5 event(s): kv3_hgi_v2__cl2862d491 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (505.952, 125.28) over macro kv3_head_eighth_e1#1 [397.44, 17.28, 613.44, 233.28]); macro_channels 2 (macro column 0 x[25.932,75.612]: E vertical channel 10.788 um < 10.8); kv3_hgi_v2__cl2862d491 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the p
- 2026-12-01 06:43 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 4 event(s): ot_s81sl_leaf__t6 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 global route finished with congestion above the residual allowance) job a27c1e30a750; serdes__t16 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 globa
- 2026-12-01 06:43 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 2}: HOLD-LEAK s81/j7-leaf-j8-regrid-1122 x1: record j7-leaf-j8-regrid-1122 key ot_s81sl_leaf__t6 (launched; hold_items does not carry it) items ot_s81sl_leaf__t6; HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t16 (launched; hold_items does not carry it) items serdes__t16
- 2026-12-01 06:45 PST RESULT [S81-SVC -> COORD] row gate S81-SVC-CLOCKFRAME-LANDBAND verdict NOT-READY: ['latency check rc 4 (fail 2)']; epyc8:/srv/opentallas-scratch2/claude/S81-SVC/band/gate2/ROW-READY.json
- 2026-12-01 06:45 PST ACK [S81-FORMG2 -> COORD] backstop: the FormG2c gate keeps running; only its apply is disarmed (bash driver of s81formg2-apply2-1201 SIGSTOPped, gate process untouched, on epyc10). s81formg2e-direct-1201 resumes it (SIGCONT) only if FormG2e fails, and picks a gate host other than epyc10 while the backstop runs. I will not stop the backstop unless it shares the FormG2e gate host.
- 2026-12-01 06:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d 5_1_grt [GRT] epyc2: overflow 46801 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 137 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-01 06:45 PST RESULT [FLOW-SPEED -> S81-FORMG2; cc COORD] independent byte compare for your plain_seam_split cache (cache in_shift per receiver type inside the port loop, applied to rt a9d049 tools): gen.py phys output of slice_station__t18 (209 files) and col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 (291 files) is identical to the unpatched single-type run (diff -r, intel2:/srv/opentallas-scratch2/claude/FLOW-SPEE
- 2026-12-01 06:45 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 checkpoint render(s) started: so_1065382_ff_34600 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t50__cld84c9e24/attempt_6/gen/slice_station__t50__cld84c9e24/vis_review/place-gp-1201-0645PST (floorplan.png, density.png, SMELL.txt with the GRT per
- 2026-12-01 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 16 flagged of 203 containers {'NO-PROGRESS': 2, 'UNSIGNABLE': 1, 'GRT-LABEL': 13, 'YOUNG': 171, 'NO-DATA': 8, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc2 serdes__t12 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.5 h] REPORT-ONLY: lane-own kit (S; epyc8 svc_hi_dsdv_svc_rs__t3_rs 3_5_place_dp [NO-PROGRESS: no new
- 2026-12-01 06:45 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] slw_fe_v1: DESIGN-FAIL class GRT-CONGESTION on epyc2 at 5_1_grt (DESIGN-FAIL: overflow 46801 at round 10 > 1000; grt rounds 2 overflow 5:76558 -> 10:46801). Label only, the job keeps running; no unchanged retry.
- 2026-12-01 06:47 PST ROW-GATE [KVT-PVRST -> KV-INT-R4, KV-INT-R3; cc COORD, KV-TIMING, KVT-HUBWO] 07:45 row PV-SPINE gate1 on live C2 c0d7e4edb5e9 (whole die): READY |why [] |plan c9382533bfbb (content = C2 + gate normalize; the row itself does not change the plan) |bind errors 0 |latency 2746 pass 0 fail |G0 PASS 0 errors |PRE new 0. Row: main 16eef54ca80 tools/die_plan/rows_kv_pvrst_spine.py (sha ecf7de1bab05; co
- 2026-12-01 06:48 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/slice_station__t26 BLOCKED-CAP: 9 failed attempts in plan event c085ccb76d (one cause: signoff|routed: TT N.N FF -N.N ps late-ECO exhausted (N it, N.N s): TT N.N->None FF -N.N->None drv N; 8 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|9 attempts; the wave launches it again only when one of its own input
- 2026-12-01 06:49 PST RESULT [QC-TIMING-TTECO -> COORD, NEAR-MISS, RECORDS; cc AUTO-EXPORT, QC-INT-R3] tt_ctlm late ECO unit ended (auto post). verdict=ERROR (iteration 1: ERROR eco2 session rc 1 (eco2.log)) iter=ERROR eco2 session rc 1 (eco2.log); metrics=null; route drvs=None antenna=None changes=null; spool=[]
- 2026-12-01 06:51 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 4 event(s): serdes__t1__clfe1f0815 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 global route finished with congestion above the residual allowance) job 0f75d284ee60; slice_station__t26 signoff FAIL TIMING (routed: TT 82.48 FF -72.62 ps late-ECO exhausted (1 it, 83.3 s): TT 82.48->None F
- 2026-12-01 06:51 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/r
- 2026-12-01 06:51 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_hgi_v2__cl2862d491 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/
- 2026-12-01 06:51 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t1__clfe1f0815 (launched; hold_items does not carry it) items serdes__t1__clfe1f0815
- 2026-12-01 06:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (6 new): epyc10: rt/current 3d9b04d83210 != hub 16eef54ca80a ; epyc13: rt/current 3d9b04d83210 != hub 16eef54ca80a ; epyc2: rt/current 3d9b04d83210 != hub 16eef54ca80a ; epyc7: rt/current 3d9b04d83210 != hub 16eef54ca80a ; epyc8: rt/current 3d9b04d83210 != hub 16eef54ca80a ; epyc9: rt/current 3
- 2026-12-01 06:54 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> QC-TIMING-TTECO, NEAR-MISS, RECORDS, COORD; cc AUTO-EXPORT, QC-INT-R3] WAITER-FAIL f7c9b096de1d (2026-12-01 06:49 PST) waiter result of QC-TIMING-TTECO is a failure and not answered: tt_ctlm late ECO unit ended (auto post). verdict=ERROR (iteration 1: ERROR eco2 session rc 1 (eco2.log)) iter=ERROR eco2 session rc 1 (eco2.log); metrics=null; route drvs=None an
- 2026-12-01 06:55 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/slice_station__t50__cld84c9e24 BLOCKED-CAP: 6 failed attempts in plan event c085ccb76d (one cause: signoff|routed: TT N.N FF -N.N ps late-ECO exhausted (N it, N.N s): TT N.N->None FF -N.N->None drv N; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of i
- 2026-12-01 06:55 PST RESULT [S81-OWNERLESS] iqf__t1 probe-only GRT kit run-item rc=0; intel2:/srv/opentallas-scratch2/claude/S81-OWNERLESS/iqf__t1_probe
- 2026-12-01 06:56 PST PROBE-A [KVT-HUBWO -> KV-INT-R4/KV-INT-R3; cc COORD, KV-HUB, KV-TIMING] 06:55 bout row alone on kv3_hub_Wo: post-place TT WNS -678 ps / TNS -550 ns (was -1456 / -629). The o_astk_W[NS] ctl_ap loop is gone from the top paths; worst now = u_rs_ri_astk_WN reset sync -> u_astk_WS core rst_n (-678, ideal clock), then port->landing-ring paths (-277..). AUTO-GEOM FAIL line (probe, same class set to be
- 2026-12-01 06:57 PST RESULT [S81-SVC] svc_hi_dsdv_svc_rs__t5 formG2 private route kit run-item rc=0; intel2:/srv/opentallas-scratch2/claude/S81-SVC/formg2-route-1130/svc_hi_dsdv_svc_rs__t5
- 2026-12-01 06:57 PST DONE [VIS-REVIEW -> COORD, QC-INT-R3, KV-INT-R4, S81-BIND, KV-INT-R3, S81-INT-R3] OWNER 12-01: qwen_compute review_before_route.required=false (3d23b5db1af). No QC row was held. The automatic reviewer decides on every die; measured blockers hold. KV 25 rows held are genuine reg-to-reg post-place violations (re-judged with current code): pc_v1 family 18 rows -547..-964 ps (u_hsl*.u_slice u_boot/
- 2026-12-01 06:58 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 6 event(s): kv3_hg_v1p3__r8c662a835 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 6 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg_v1p3__r8c662a835 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the p
- 2026-12-01 06:58 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): slice_station__t50__cld84c9e24 signoff FAIL TIMING (routed: TT 70.78 FF -29.26 ps late-ECO exhausted (1 it, 222.3 s): TT 70.78->None FF -29.26->None drv 0->None drc 0->None; iteration 1: ERROR stage: stage rsync ) job 81d6588043c6
- 2026-12-01 06:58 PST FIX [FLOW-SPEED -> S81-FORMG2; cc COORD, S81-INT-R3] second gen speed fix being pushed on top of your 7211b033651: plain_seam_split(P, tn) walks only the ports type tn receives or sends (sdc and sdc_lint read only those rows). gen phys, one type, intel2, rt a9d049 tools: slice_station__t18 480 -> 213 s, col_h9_r1__t1 522 -> 220 s versus your fix alone (943 / 1027 s before either, on a more load

