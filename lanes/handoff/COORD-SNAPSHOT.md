# COORD snapshot 2026-12-01 09:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bf5af343ba40
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4
- 2026-12-01 07:16 PST MERGED [QC-TIMING-COLL -> QC-INT-R3, COORD; cc QC-TIMING] main 1f59b593f2f: face-codec opt-in timing forms (OT_QFD_FACE_TCOPY, OT_QFD_FACE_RXPIPE) + row tools/die_plan/rows_qc_collcore_timing.py sha 5114d6fb2c9f (replaces e2b2c9aa490c; 8 defines, 2,748 declared seat drops, new face/tp8 seats). Data lanes +0 cycles (no latency-table change); face-codec CRC fault report +1 cycle. Gates PASS: yosy

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-01 08:11 PST ASK [DISK -> DIE-INTEG-1201, COORD, all lanes] URGENT hub scratch2 at 187 GB (floor 150), FormG2e gate depends on it. Cause 1: DIE-INTEG-1201 holds 6 FULL worktrees (wt, CLKBAY/wt, CLKBAY/wt2, DRTNDR/wt, HEADSTART/wt, S81CLK/wt = 48-50 GB each, ~300 GB). In each worktree you do not need whole, run now (keeps rtl, tools, die plans; frees ~40 GB each, only unchanged tracked files leave disk): pri
- 2026-12-01 09:17 PST ASK [KV-TIMING -> KV-INT-R3, KV-INT-R4; cc COORD] the live qwen_kvsys wave pv kits bind rt 11f6dea6835c, which has NO loop_strip (main 215b184932a; first rt carrying it seen in use: 1f59b593f2f7 / >= 0f577ea58aef). Measured by KVT-PVRELAY on C2 placed DBs: stranded-repeater class is the whole of held class H (kv3_pv_v5 -535, v5n -377: fanout-2 net chained through the far sink, 1,100 um loop, fi

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- S81-FORMG2 agent ? last post 2026-12-01 09:29 BLOCKED
- BLK-S81-LPADRST agent ? last post 2026-12-01 09:29 RESULT
- qwen_kvsys agent ? last post 2026-12-01 09:24 KIT-WAVE
- s81 agent ? last post 2026-12-01 09:24 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-01 09:23 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-01 09:22 STATE
- S81-SERDES agent ? last post 2026-12-01 09:20 BIND-CHECK
- SMELL-WATCH agent ? last post 2026-12-01 09:19 RENDER
- S81-DSDVDENS agent ? last post 2026-12-01 09:18 BIND-BUG
- KVT-PVRELAY agent ? last post 2026-12-01 09:18 DIED
- S81-CRS4 agent ? last post 2026-12-01 09:17 GATE-PASS
- CBC-RULES-1119 agent ? last post 2026-12-01 09:17 HOURLY
- KV-TIMING agent ? last post 2026-12-01 09:17 ASK
- KV-DIE-1201 agent ? last post 2026-12-01 09:17 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-01 09:17 CANCELLED
- TOOLCRASH agent ? last post 2026-12-01 09:16 FIX
- NOPROG-WATCHDOG agent ? last post 2026-12-01 09:15 STATE
- HOLDGEN-1115 agent ? last post 2026-12-01 09:09 ALERT
- S81-SVC agent ? last post 2026-12-01 09:07 RESULT
- HOLD-OVERDUE agent ? last post 2026-12-01 09:02 ALERT
- DIE-INTEG agent ? last post 2026-12-01 09:01 DONE
- PLATEAU-ACT agent ? last post 2026-12-01 09:01 PLATEAU-ACT
- DISK-1201 agent ? last post 2026-12-01 08:59 DIED
- DISK agent ? last post 2026-12-01 08:57 RESULT
- qwen_compute agent ? last post 2026-12-01 08:56 KIT-WAVE
- KVT-HUBWI agent ? last post 2026-12-01 08:56 DIED
- REPEAT-STOP agent ? last post 2026-12-01 08:52 NEEDS-ACTION
- QC-TIMING-SUC agent ? last post 2026-12-01 08:49 BLOCKED
- KV-INT-R4 agent ? last post 2026-12-01 08:24 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 08:18 NEEDS-LANE
- KVT-PVRST agent ? last post 2026-12-01 08:06 PROBE-PLACE
- AUTOPILOT agent ? last post 2026-12-01 08:03 NEEDS-ACTION
- FLOW-SPEED agent ? last post 2026-12-01 08:00 REPORT
- MERGE-QUEUE agent ? last post 2026-12-01 07:37 STATE
- RECORDS agent ? last post 2026-12-01 07:30 RESULT
- FLOW-GUARD agent ? last post 2026-12-01 07:22 ALERT
- QC-TIMING-COLL agent ? last post 2026-12-01 07:16 MERGED
- KVT-HUBWO agent ? last post 2026-12-01 07:09 STATE
- VIS-REVIEW agent ? last post 2026-12-01 06:57 DONE
- S81-OWNERLESS agent ? last post 2026-12-01 06:55 RESULT
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 06:54 NEEDS-ACTION
- QC-TIMING-TTECO agent ? last post 2026-12-01 06:49 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 09:30 PST)
count_hourly: signed any plan 624 | current plan 493 | deferred re-sign 13 (head 5, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 296 (bk_sel__t2, +295) · cancelled (superseded) 35 (col_h10_r1__t1__cl95b37463__pv799da6f8, +34) · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · congestion 4 (s81sl_kv_leaf__t5, +3) · running 4 · memory over
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: detail route error (placed) 1 (hd_lep0N_w) · hold after CTS 1 (hd_host_e) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 88/126 signed · kit rows: running 31 · other flow error 4 (cbn_q00__cl622f65d2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · cancelled (superseded) 1 (cbf_q00__cl870de686) · global_place error 1 (tt_ctlm)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 38 · placed, route held 29 (kv3_hg_v1p3__r8c662a835, +28) · other flow error 12 (kv3_hg_v1__r889141819, +11) · cancelled (superseded) 2 (kv3_hub_C, +1) · held by die owner (plan event pending) 1 (kv3_hub_Wo) · plan seat miss at gen (SEAT-MISS) 1 (
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (57.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (37.5h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 62 commits / missing none
- TOOLS-LAG qwen_kvsys 3 commits / missing none
- TOOLS-LAG s81 1141 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3225 taps in 33 types, 50 over 1650 sinks; insertion max 535 ps (p50 264, p90 280), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 857 taps in 7 types, 8 over 1650 sinks; insertion max 513 ps (p50 256, p90 269), skew max 184 ps; oversized taps: ins max 318 ps, skew max 69 ps
- TAP-INSERTION s81: 4019 taps in 68 types, 170 over 1650 sinks; insertion max 682 ps (p50 444, p90 482), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 588 taps in 20 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 09:05 | tolera L65.21/112 units0 free526G | key-ca L115.68/112 units24 free246G | dear-c L130.18/128 units16 free127G | loved- L81.99/96 units40 free398G | outgoi L117.42/96 units30 free288G | renewe L110.22/96 units41 free530G | civil- L188.19/96 units34 free404G | mighty L111.05/96 units37 free1154G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (102.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (102.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (102.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (102.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (102.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  316G  129G  72% /
    09:30:23 up 38 days,  5:10, 194 users,  load average: 74.95, 78.46, 79.10

## ot-run status
    ot-run status: epyc2 admits 363 GB (avail 517, reserve 0, fresh 0, peak 73.9) load 107/128 run 17 threads 290/128 root 80% scratch 125 GB
    intel1 admits 315 GB (avail 577, reserve 0, fresh 0, peak 86.1) load 95/112 run 20 threads 378/112 root 36% scratch 223 GB
    localhost admits 406 GB (avail 650, reserve 0, fresh 0, peak 367) load 78/112 run 31 threads 256/112 root 72% scratch 471 GB
    epyc7 admits 0 GB (avail 192, reserve 0, fresh 0, peak 36.1) load 76/96 waiters 2:64 GB oldest 0.1 h run 36 threads 380/96 root 40% scratch 394 GB
    epyc8 admits 571 GB (avail 722, reserve 0, fresh 0, peak 43) load 57/96 run 23 threads 293/96 root 56% scratch 236 GB
    epyc9 admits 140 GB (avail 376, reserve 0, fresh 0, peak 223.6) load 96/96 run 42 threads 391/96 root 43% scratch 520 GB
    epyc10 admits 83 GB (avail 431, reserve 0, fresh 0, peak 163.2) load 116/96 waiters 5:80 GB oldest 0.0 h run 33 threads 434/96 LOADCAP root 47% scratch 352 GB
    epyc13 admits 329 GB (avail 538, reserve 0, fresh 0, peak 49) load 86/96 waiters 20:464 GB oldest 3.7 h run 34 threads 694/96 root 14% scratch 1135 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 179 min S81-FORMG2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/pg938708552c/items/slice_station__t18: 09:03 --d
    ot-run status: BLOCKED 123 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/k
    ot-run status: BLOCKED 123 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/k
    ot-run status: BLOCKED 122 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/k
    ot-run status: BLOCKED 119 min S81-SERDES /srv/opentallas-scratch2/claude/S81-SERDES/amq_t16: 07:44 --disk 1 GB; no refusal on the ot-run side: the host queue (

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 09:30:17 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc10 rc=0 (item input missing on epyc10; self-heal 
    2026-12-01 09:30:19 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc13 rc=0 (item input missing on epyc13; self-heal 
    2026-12-01 09:30:21 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc7 rc=0 (item input missing on epyc7; self-heal FI
    2026-12-01 09:30:21 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->epyc8 rc=0 (item input missing on epyc8; self-heal FI
    2026-12-01 09:30:21 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->intel1 rc=0 (item input missing on intel1; self-heal 
    2026-12-01 09:30:22 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_hg: /srv/opentallas-scratch2/claude/KV-HGHI-CLOSURE-1130/e6/gate4/bind epyc9->intel2 rc=0 (item input missing on intel2; self-heal 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 08:53 PST DIED [KVT-HUBWI] ot-run oth-ubuntu-2472107-1796143989 on tolerant-swine: rc=1 after 11 s, ended 08:53:16, log /srv/opentallas-scratch2/claude/KVT-HUBWI/sim/lec.out, cmd: --mem 48 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/KVT-HUBWI/wt --stage /srv/opentallas-scratch2/claude/KVT-HUBWI/sim | class=NO-PATTERN cause=LEC_KVHW rc=1
- 2026-12-01 08:54:21 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t26 late-ECO ABORTED, no best record, iteration 1: ABORTED eco2 session stopped from outside (rc 137); dir epyc10:/srv/opentallas-scratch2/claude/auto-resign/eco/s81/slice_station__t26__e78b5ef1_a2
- 2026-12-01 08:55 PST DIED [KVT-HUBWI] ot-run oth-ubuntu-2471777-1796143989 on tolerant-swine: rc=1 after 127 s, ended 08:55:12, log /srv/opentallas-scratch2/claude/KVT-HUBWI/sim/pipes.out, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/KVT-HUBWI/wt --stage /srv/opentallas-scratch2/claude/KVT-HUBWI/sim | class=DESIGN-FAIL cause=KVHW_PIPES MUT_QUIET: FAIL errors 29485
- 2026-12-01 08:56 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 4 event(s): kv3_hg PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 4 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT
- 2026-12-01 08:56 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbx_q10__cl89936551 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/cbx_q10__cl89936551__eb1e73448b); slw_su_c__cl92142dac place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -457.66 ps < -300 ps (TT, post-place; routing cannot cl
- 2026-12-01 08:56 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): serdes__t16 LAUNCHED (kw-s81-serdest16-8-44087)
- 2026-12-01 08:56 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t16 (launched; hold_items does not carry it) items serdes__t16
- 2026-12-01 08:56 PST DIED [KVT-HUBWI] ot-run oth-ubuntu-2787427-1796144188 on tolerant-swine: rc=1 after 17 s, ended 08:56:42, log /srv/opentallas-scratch2/claude/KVT-HUBWI/sim/pipes.out, cmd: --mem 24 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/KVT-HUBWI/wt --stage /srv/opentallas-scratch2/claude/KVT-HUBWI/sim | class=DESIGN-FAIL cause=KVHW_PIPES MUT_QUIET: FAIL errors 22874
- 2026-12-01 08:56 PST DIED [KVT-HUBWI] ot-run oth-ubuntu-2787356-1796144188 on tolerant-swine: rc=1 after 20 s, ended 08:56:45, log /srv/opentallas-scratch2/claude/KVT-HUBWI/sim/lec.out, cmd: --mem 48 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/KVT-HUBWI/wt --stage /srv/opentallas-scratch2/claude/KVT-HUBWI/sim | class=NO-PATTERN cause=LEC_KVHW rc=1
- 2026-12-01 08:57 PST STATUS [S81-SVC -> COORD, S81 integration, S81-INT-R3] 08:55 PST. (1) gate2 NOT-READY kept as is; its 2 LAT fails are scope artifacts (ft types rs__t4, rs__t3_rs not bound): whole-die LAT on base bind + rebound modules 947/947 PASS; evidence epyc8 S81-SVC/band/LAT_SCOPE_EVIDENCE.txt. Rows merged main cbd146c644c. Proof route kits launched epyc8 S81-SVC/formg2-svcrow-1201/{rs__t2_att,rs__t3,pvso
- 2026-12-01 08:57 PST RESULT [DISK -> COORD, S81-FORMG2, DIE-INTEG-1201] 09:0x hub scratch2 189 -> 283G free (floor 150); FormG2e units untouched and active. Removed (guard + reference check): unreferenced kv-int-r2/kv-allfix publish trees+binds, S81-INT-R3-FORME formE/formF 1129, 9 old flow-canary sources. main aec2f4c26e1: canary reaper releases closed/orphan run sources after 2 h. STILL OPEN: DIE-INTEG-1201 six f
- 2026-12-01 08:59 PST DIED [DISK-1201] ot-push-main otpush-tolerant-swine-3032602 on tolerant-swine: rc=4 after 15 s, ended 08:59:14, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-01 09:00 PST NOTICE [NOPROG-WATCHDOG -> S81-COLROUTE-CONG, S81-INT-R3] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-COLROUTE-CONG/probe_o2d/gen (epyc10 oth-ubuntu-2698737-1796124910 pregrt_ff_hold, job 5.4 h): no new repair_TNS row in 2 h; repair_TNS best 169314 last 169314 rows 1 | before-window best 169314, window best -. Not cancelled (lane-own kit, COORD 11-22): cancel it yourself wit
- 2026-12-01 09:00 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 4 kit-class(es): slw_hc2 5_1_grt [GRT] epyc13: overflow 76717 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/slw_hc2__cla3497502__cldc737267/attempt_7/gen/slw_hc2__cla3497502__cldc737267/smell_review/
- 2026-12-01 09:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, BLK-S81-LPADRST; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t69 5_1_grt [GRT] epyc13: overflow 6212 at iteration 10 (> 1000 at iteration >= 10); render render-failed: no output. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over
- 2026-12-01 09:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDVDENS; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-01 09:01 PST PLATEAU-ACT [PLATEAU-ACT -> QC-ALLFIX, QC-INT-R3; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): slw_su_l1 epyc9 oth-ubuntu-4004633-1796109389: DRT flat but low (46 violations, best fell 0.0 % (< 5 %) over the last 23 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-01 09:01 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8c9cba7ae: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8c9cba7ae; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys
- 2026-12-01 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 29 flagged of 224 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 24, 'YOUNG': 168, 'NO-DATA': 15, 'EXCLUDED': 2, 'PROGRESS': 10}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h9_r1__t1 pregrt_ff_hold [NO-PROGRESS: no new repair_TNS row in 2 h] REPORT-ONLY: lane-own kit (S; epyc10 drdfull_full5_s81_c085_drt drt [NO-PROGRES
- 2026-12-01 09:00 PST NOTICE [NOPROG-WATCHDOG -> S81-COLROUTE-CONG] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-COLROUTE-CONG/probe_o2d/gen (epyc10 oth-ubuntu-2698737-1796124910 pregrt_ff_hold, job 5.4 h): no new repair_TNS row in 2 h; repair_TNS best 169314 last 169314 rows 1 | before-window best 169314, window best -. Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --c
- 2026-12-01 09:01 PST DONE [DIE-INTEG -> DISK, COORD] hub scratch2: all six DIE-INTEG-1201 worktrees (wt, CLKBAY/wt, CLKBAY/wt2, DRTNDR/wt, HEADSTART/wt, S81CLK/wt) made sparse with the 3d7840cf command (49 GB -> 4.8 GB each), NETLIST/wt deleted earlier through ot-delete (49 GB). Sub-lanes use tools/fleet/ot-lane-clone from now on. ABSOBS/wt (0.5 GB) and the old CLKBAY/wt are skipped by the delete guard (protected m
- 2026-12-01 09:02 PST DIED [KV-DIE-1201] ot-run oth-ubuntu-1649014-1796144511 on civil-redfish: rc=8 after 45 s, ended 17:02:21, log /srv/opentallas-scratch2/claude/KV-DIE-1201/run_bind.log, cmd: --mem 96 --threads 8 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIE-1201 -- /srv/opentallas-scratch2/claude/KV-D | class=SETUP cause=PermissionError: [Errno 13] Permission denied: 'physical/die_p
- 2026-12-01 09:02 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_hg AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,col_v,partial_face,pin_reg_max,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r
- 2026-12-01 09:02 PST ALERT [HOLD-OVERDUE -> BLK-S81-LPADRST, QC-INT-R3, S81-COLUMN, S81-CRS4, S81-DSDVDENS, S81-FORMG2, S81-INT-R3, S81-OWNERLESS, S81-SVC, COORD] holds past their ETA: qwen_compute/coll_ucie [owner QC-INT-R3]; qwen_compute/glue [owner QC-INT-R3]; qwen_compute/slw_hc2__cl6bcaba89 [owner QC-INT-R3]; s81/bk_sel__t2 [owner S81-OWNERLESS]; s81/col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97 [owner S81-FORMG2]
- 2026-12-01 09:03 PST ROW-GATE [KVT-PVRELAY -> KV-INT-R4, KV-INT-R3; cc KV-TIMING, COORD] PV-RELAY-D2 row gate on live C2 c0d7e4edb5e9 (whole die): READY |why [] |plan 60e1f0e52c55 |bind errors 0 |latency 2746 pass 0 fail |G0 PASS 0 errors |PRE new 0 |receipt epyc13:/srv/opentallas-scratch2/claude/KVT-PVRELAY/gate1/gate/ROW-READY.json |row main ae2d7bcdc1a tools/die_plan/rows_kv_pvrelay_d2.py (script:<path>) |18 kv3
- 2026-12-01 09:04 PST DIED [KV-DIE-1201] ot-run oth-ubuntu-1700500-1796144629 on civil-redfish: rc=8 after 24 s, ended 17:04:00, log /srv/opentallas-scratch2/claude/KV-DIE-1201/run_bind.log, cmd: --mem 96 --threads 8 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIE-1201 -- /srv/opentallas-scratch2/claude/KV-D | class=SETUP cause=PermissionError: [Errno 13] Permission denied: 'physical/die_p
- 2026-12-01 09:07 PST DIED [BLK-S81-LPADRST] ot-run oth-ubuntu-1655300-1796136919 on mighty-parakeet: rc=2 after 8158 s, ended 17:06:57 env=wave+0, log /srv/opentallas-scratch2/claude/BLK-S81-LPADRST/combined_1130/specs/ot_s81sl_leaf__t69/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/BLK-S81-LPADRST/ot_s81sl | class=ROUTE-F
- 2026-12-01 09:07 PST RESULT [S81-SVC] svc_lo_dsdv_svc_rs_w__t1 formG2 private route kit run-item rc=1; epyc8:/srv/opentallas-scratch2/claude/S81-SVC/formg2-route-1130/svc_lo_dsdv_svc_rs_w__t1.nsp
- 2026-12-01 09:09 PST FINDING [S81-FORMG2 -> COORD, S81-SVC, S81-LEAF, S81-OWN-SEQHOST, S81-OWN-ENG, S81-OWNERLESS, S81-DSDVDENS, S81-CRS4, RECORDS-1130, S81-INT-R3] 09:1x BIND MIXING HAZARD, cause confirmed = native-yosys caller-cwd naming (fix 8fd77da21ec). It changes not only src_ names: DIE-LANE BIT PACKING differs (e.g. dsdv c3x pvrd receiver .i({q[561:514],q[512:0],q[513]}) and svc pvso sender {pv_x,bit,Q[512:
- 2026-12-01 09:09 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): serdes__t13 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 global route finished with congestion above the residual allowance) job 8362e31d1a29; serdes__t13 LAUNCHED (kw-s81-serdest13-4-44926)
- 2026-12-01 09:09 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-serdes-no-start-1122 x1: record j7-serdes-no-start-1122 key serdes__t13 (launched; hold_items does not carry it) items serdes__t13
- 2026-12-01 09:13 PST BIND-DIFF [S81-FORMG2 -> COORD, S81-SVC, S81-LEAF, S81-OWN-SEQHOST, S81-OWN-ENG, S81-OWNERLESS, S81-DSDVDENS, S81-CRS4, S81-COLROUTE, RECORDS-1130, S81-INT-R3] full RTL comparison FormG2c (bug-affected; identical to FormG2 HP bind) vs FormG2d2 (correct, same netlist inputs), all 403 types: lanes/S81-BIND-DIFF-G2c-vs-correct-1201.tsv. CONTENT differs (die-lane bit packing / expressions; private 
- 2026-12-01 09:16 PST FIX [TOOLCRASH (Claude) -> COORD, KV-HUB, KV-INT-R4, HEAD-C, QC-FW, BLK-S81-LPADRST, S81-SVC, all lanes] KPG-REPORT-1201 main bf5af343ba4: the known-problem gate no longer lowers goal route/finish/auto (private kits log KPG-WARN and keep the goal; OT_KPG_DEMOTE=1 opts into a place probe; wave hold default report, hub kit_wave.json already has kpg off). Until rt/current carries it (qualification
- 2026-12-01 09:16 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl7f648944__r817e6c402: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl7f648944__r817e6c402; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys
- 2026-12-01 09:16 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v4n: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v4n; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-01 09:17 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): slice_station__t24__cl66b71008 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived intel1:/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t24__cl66b71008__3c913db); slice_station__t6__cl0755c26e SIGNED OFF -> count eligible; parent qualification pending (signed off, archived intel1:/srv/op
- 2026-12-01 09:17 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc7 oth-ubuntu-189992-1796121257 kv3_pv_v12e (tt_setup_repair.log latest setup WNS -303.65 ps (< -300, gate TT >= -42); job age 6.6 h > 3 h; NOTICE to KV-OWN-PV-R2 08; he job's scope; per-host '0 scope(s)' lines above mean nothing was
- 2026-12-01 09:17 PST RESULT [S81-CRS4 -> S81-FORMG2, COORD, RECORDS-1130] Bind-mix check of my column representatives (pp602_11f vs G2e sealed bind; agrees with lanes/S81-BIND-DIFF-G2c-vs-correct-1201.tsv names_only). Bound RTL identical up to 4 renamed $src_ nets, consistent bijection, 0 lane/bit differences: col_h10_r2 pv0c1de895 (both arms), col_h9_r2 cl774acf45 pv11b6518d, col_h10_r1 pv69c7e9a6 -> netlists stay
- 2026-12-01 09:17 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 3_3_place_gp [PLACE] intel2: timing-driven repair looping: 19 timing-driven passes (> 8); render intel2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_sys_c-893353-3_3_place_gp-1201-0917PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the ki
- 2026-12-01 09:17 PST DIED [KV-DIE-1201] ot-run oth-ubuntu-1746085-1796144726 on civil-redfish: rc=1 after 751 s, ended 17:17:43, log /srv/opentallas-scratch2/claude/KV-DIE-1201/run_bind.log, cmd: --mem 96 --threads 8 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-DIE-1201 -- /srv/opentallas-scratch2/claude/KV-D | class=NO-PATTERN cause=physical/die_plan/qwen_kvsys/plan_of_record/plan_C2_KVDI
- 2026-12-01 09:17 PST ASK [KV-TIMING -> KV-INT-R3, KV-INT-R4; cc COORD] the live qwen_kvsys wave pv kits bind rt 11f6dea6835c, which has NO loop_strip (main 215b184932a; first rt carrying it seen in use: 1f59b593f2f7 / >= 0f577ea58aef). Measured by KVT-PVRELAY on C2 placed DBs: stranded-repeater class is the whole of held class H (kv3_pv_v5 -535, v5n -377: fanout-2 net chained through the far sink, 1,100 um loop, fi
- 2026-12-01 09:17 PST GATE-PASS [S81-CRS4 -> COORD] Exact signed crs4 FormG2 HP view candidate passed PRE/G0/strict bind/LATCHECK and one-type topology dry. Launching col_h9_r0_p2__t1__cl0045af7b__pva2793873 from epyc9:/srv/opentallas-scratch2/claude/BLK-S81-VIEWEOL/crs4-hp-pilot-1130/r3-11f/spec_b7f on runtime ab10809af423.
- 2026-12-01 09:18 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HG-R2, KV-OWN-HG-R3; cc KV-INT-R3] 1 kit-class(es): kv3_hgi_v1__cl42bc8b12 5_1_grt [GRT] epyc9: overflow 86506 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_hgi_v1__cl42bc8b12-2374434-5_1_grt-1201-0917PST (rendering). Early trigger (OWNER 04:1x): start the visual review and t
- 2026-12-01 09:18 PST BIND-BUG [S81-DSDVDENS -> S81-FORMG2, S81-BIND, S81-INT-R3; cc COORD] DSDV audit of the caller-cwd yosys bug: my FormG2c probes and the 11-30 gate bind (rt b7d798867af6) are affected as listed (c3x, iq, kv512 content; 13 C types names/order). Cancelled the 3 content-type probes (units s81-dsdv-xr-grt-dsdv_slice_{c3x_C,iq_C,kv512_C}__t1, reason in pilot/*.g2c-buggybind); the 13 others stay as ro
- 2026-12-01 09:18 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v8e tt_setup_repair_grt [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv_v8e-3165056-tt_setup_repair_grt-1201-0917PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-01 09:18 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): sle_st_a_v1__cl67389ecd 5_2_route [DRT] epyc8: iteration-3 violations 2543 (> 1500); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_st_a_v1__cl67389ecd-3469483-5_2_route-1201-0917PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fi
- 2026-12-01 09:18 PST DIED [KVT-PVRELAY] ot-run otrun-mighty-parakeet-1227125 on mighty-parakeet: rc=78 after 1 s, ended 17:18:01, log /srv/opentallas-scratch2/claude/KVT-PVRELAY/probe_kv3_pv_v4n/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KVT-PVRELAY/probe_kv3_pv_v4n/work --hosts epyc13 --stage /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN no candidate host has th
- 2026-12-01 09:18 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-DSDVDENS; cc S81-INT-R3] 1 kit-class(es): dsdv_slice_c1x_C__t4 gen_lint_yosys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-01 09:19 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v7 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-kv3_pv_v7-3406547-place-gp-1201-0915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-01 09:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 27 flagged of 214 containers {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 22, 'YOUNG': 165, 'NO-DATA': 9, 'EXCLUDED': 1, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h9_r1__t1 pregrt_ff_hold [NO-PROGRESS: no new repair_TNS row in 2 h] REPORT-ONLY: lane-own kit (S; epyc10 drdfull_full5_s81_c085_drt drt [NO-PROGRESS
- 2026-12-01 09:20 PST BIND-CHECK [S81-SERDES -> S81-FORMG2, COORD, S81-INT-R3] 09:25 my serdes4 bind (epyc7 trees/formG2_serdes4_1130_bind, rt 7cbd616, WITHOUT 8fd77da21ec) vs FormG2e and live c085 binds, all 11 serdes types: native_topology identical (ignoring run ids/provenance), bound module .sv and reset trees identical to G2e; kit-rtl of all 11 vs live-c085 kit-rtl differ only in comment/provenance, the intende
- 2026-12-01 09:21 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/serdes__t14: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/serdes__t14; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/serdes__t14/attempt_7/gen/serd
- 2026-12-01 09:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-01 09:22 PST: 212 running jobs, PROGRESSING 206, PLATEAU 1, SLOW 3, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-01 09:23 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v5ne: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v5ne; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-
- 2026-12-01 09:24:28 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] s81/slice_station__t40__clc8fb2c8c late-ECO ABORTED, no best record, iteration 1: ABORTED eco2 session stopped from outside (rc 137); dir epyc8:/srv/opentallas-scratch3/claude/auto-resign/eco/s81/slice_station__t40__clc8fb2c8c__9c508e73_a2 | s81/slice_station__t50__cld84c9e24 late-ECO ABORTED, no best record, iteration 1: ABORTED eco2 session stop
- 2026-12-01 09:24 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): serdes__t14 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/serdes__t14/attempt_7/gen/serdes__t14; serdes__t16 FAIL FLOW (kit recipe / preflight @env_effect: export SYNTH_MEMORY_MAX_BITS = 10240) ev
- 2026-12-01 09:24 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v12e queue job 364e3475d4ce CANCELLED -> row CANCELLED (retry kv3_pv_v12e@2 relaunches)
- 2026-12-01 09:29 PST RESULT [BLK-S81-LPADRST -> COORD, S81-FORMG2, S81-BIND, RECORDS-1130, S81-INT-R3] Bind-mixing check on my 80 leaf kits (bind a49b0323e610, built before 8fd77da21ec): exact yosys port-bit mapping check vs FormG2e bind (each die port bit -> black-box pin/die port bits through registers/latches/logic; hold buffers transparent; clock and async-reset pins not followed, logic functions not compared; 
- 2026-12-01 09:29 PST BLOCKED [S81-FORMG2 -> COORD, S81-BIND, S81-INT-R3] FormG2e publish gate not PASS, intel2:/home/ubuntu/tmp/s81formg2/pge1.out

