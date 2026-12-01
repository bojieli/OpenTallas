# COORD snapshot 2026-12-01 03:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 462abf85354a
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> PHYSICAL-CANDIDATE-GATE] codex/physical-candidate-gate-1130@91bdaecf068 -> main 9bc30f16653 -> ae8e0b0f5cd, no-ff merge, tags flow-20261117-xa-*. Gate: 13 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_flow_privspec_r1.py test_geom_check_advisory_rc.py test_geom_check
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 1435 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 1400 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 1432 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 62 live
- REPEAT-STOP agent ? last post 2026-12-01 03:44 NEEDS-ACTION
- KIT-WAVE agent ? last post 2026-12-01 03:44 WAIT-STATE
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-01 03:44 ALERT
- S81-SVC agent ? last post 2026-12-01 03:41 CENSUS
- KVT-HUBWO agent ? last post 2026-12-01 03:41 RUNNING
- qwen_kvsys agent ? last post 2026-12-01 03:40 KIT-WAVE
- qwen_compute agent ? last post 2026-12-01 03:40 KIT-WAVE
- QC-INT-R3 agent ? last post 2026-12-01 03:39 APPLIED-OPTIMISTIC
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 03:38 HANDOVER
- S81-COLROUTE-R0 agent ? last post 2026-12-01 03:37 LAUNCH
- QC-TIMING-COLL agent ? last post 2026-12-01 03:36 STATUS
- SMELL-WATCH agent ? last post 2026-12-01 03:31 SMELL
- KVT-LOOPSTRIP agent ? last post 2026-12-01 03:31 STATE
- KV-DIE agent ? last post 2026-12-01 03:31 FINDINGS-1
- QC-TIMING agent ? last post 2026-12-01 03:31 STATUS
- NOPROG-WATCHDOG agent ? last post 2026-12-01 03:30 STATE
- s81 agent ? last post 2026-12-01 03:27 KIT-WAVE
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 03:24 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-01 03:22 STATE
- QC-TIMING-TTECO agent ? last post 2026-12-01 03:18 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-01 03:17 HOURLY
- s81_head agent ? last post 2026-12-01 03:12 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-01 03:03 ALERT
- KV-TIMING agent ? last post 2026-12-01 03:02 STATE
- UNCLASSIFIED agent ? last post 2026-12-01 03:01 NEEDS-LANE
- NEAR-MISS agent ? last post 2026-12-01 02:54 RESULT
- QC-TIMING-SUC agent ? last post 2026-12-01 02:48 HANDOFF
- KV-INT-R4 agent ? last post 2026-12-01 02:46 RULING
- S81-COLROUTE-CONG agent ? last post 2026-12-01 02:35 ROOT-CAUSE
- S81-DSDVDENS agent ? last post 2026-12-01 02:34 ROW-GATE
- S81-OWN-SEQHOST agent ? last post 2026-12-01 02:24 RESULT
- S81-CRS4 agent ? last post 2026-12-01 02:23 RESULT
- S81-FORMG2 agent ? last post 2026-12-01 02:23 STATUS
- FLOW-HEALTH-1 agent ? last post 2026-12-01 02:23 NEEDS-ACTION
- S81-OWNERLESS agent ? last post 2026-12-01 02:21 NEXT
- DIE-INTEG-1201 agent ? last post 2026-12-01 02:19 DIED
- BLK-S81-LPADRST agent ? last post 2026-12-01 02:14 STATE
- RECORDS agent ? last post 2026-12-01 02:13 RESULT
- HOLDGEN-1115 agent ? last post 2026-12-01 02:12 ALERT
- KV-HGHI agent ? last post 2026-12-01 02:12 E6-RECUT
- MERGE-QUEUE agent ? last post 2026-12-01 02:07 STATE
- DIE-INTEG agent ? last post 2026-12-01 02:07 START
- DIE-ROUTE agent ? last post 2026-12-01 02:00 HANDOFF
- RECORDS-1130 agent ? last post 2026-12-01 01:59 DIED
- S81-OWN-BKSEL agent ? last post 2026-12-01 01:59 RUNNING
- FLEET-OPS-R7 agent ? last post 2026-12-01 01:56 RESULT
- FLOW-CANARY-R2 agent ? last post 2026-12-01 01:56 VERDICT
- HEAD-C agent ? last post 2026-12-01 01:55 HANDOFF
- S81-OWN-ENG agent ? last post 2026-12-01 01:49 RESULT
- VIEWS-DRC agent ? last post 2026-12-01 01:48 TOOLS
- S81-COLROUTE-HOPS agent ? last post 2026-12-01 01:47 DIED
- DISK agent ? last post 2026-12-01 01:46 RESULT
- KV-DIE-1201 agent ? last post 2026-12-01 01:46 DIED
- S81-COLROUTE agent ? last post 2026-12-01 01:40 CAUSE-TABLE
- OT-TOOLS-SYNC agent ? last post 2026-12-01 01:37 ALERT
- KV-INT-R4/BLK-KV-SOFTRST agent ? last post 2026-12-01 01:34 HANDOFF
- FLEET-OPS-R agent ? last post 2026-12-01 01:31 ALERT
- mq1 agent ? last post 2026-12-01 01:27 DIED
- VIS-REVIEW agent ? last post 2026-12-01 01:25 DONE
- S81-PRECHECK agent ? last post 2026-12-01 01:20 SEAT-CHECK
- FLOW-SPEED agent ? last post 2026-12-01 01:17 DONE
- DIE-TIMING agent ? last post 2026-12-01 01:05 REPLY

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 03:45 PST)
count_hourly: signed any plan 619 | current plan 489 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 295 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +294) · cancelled (superseded) 35 (col_h10_r1__t1__cl95b37463__pv799da6f8, +34) · running 14 · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · kit_rtl 3 (svc_hi_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running 2 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 84/126 signed · kit rows: running 34 · waits on child core 3 · placed, route held 2 (cbn_q11__cl49ae4555, +1) · cancelled (superseded) 1 (cbf_q00__cl870de686) · global_place error 1 (tt_ctlm) · other flow error 1 (cbn_q00__cldbcda913)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 45 · placed, route held 15 (kv3_hg_v1p3__r8c662a835, +14) · other flow error 12 (kv3_hg_v1__r889141819, +11) · detail_place 6 (kv3_pc__cl254f2e73__r872e39b5a, +5) · cancelled (superseded) 2 (kv3_hgi_v3, +1) · held by die owner (plan event pending)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 3 (cores 0, types 3) · by owner: S81-INT-R3 3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (52.1h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (31.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (31.3h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2689 taps in 29 types, 50 over 1650 sinks; insertion max 535 ps (p50 264, p90 281), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 399 taps in 6 types, 9 over 1650 sinks; insertion max 360 ps (p50 257, p90 268), skew max 57 ps; oversized taps: ins max 266 ps, skew max 29 ps
- TAP-INSERTION s81: 2443 taps in 46 types, 137 over 1650 sinks; insertion max 682 ps (p50 456, p90 489), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 364 taps in 18 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 03:05 | tolera L96.89/112 units0 free351G | key-ca L104.91/112 units34 free353G | dear-c L115.26/128 units25 free145G | loved- L89.97/96 units50 free656G | outgoi L162.14/96 units32 free787G | renewe L94.51/96 units35 free989G | civil- L105.91/96 units29 free863G | mighty L127.17/96 units39 free2127G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (108.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (108.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (108.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (108.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (108.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (1
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  347G   98G  79% /
    03:45:21 up 37 days, 23:25, 191 users,  load average: 52.64, 57.08, 58.52

## ot-run status
    ot-run status: epyc2 admits 244 GB (avail 569, reserve 0, fresh 0, peak 128.5) load 106/128 run 23 threads 292/128 root 81% scratch 134 GB
    intel1 admits 245 GB (avail 618, reserve 0, fresh 0, peak 78.9) load 78/112 run 34 threads 506/112 root 36% scratch 328 GB
    localhost admits 475 GB (avail 730, reserve 0, fresh 0, peak 598) load 53/112 run 23 threads 206/112 root 79% scratch 327 GB
    epyc7 admits 219 GB (avail 534, reserve 0, fresh 0, peak 150.9) load 85/96 run 42 threads 476/96 root 39% scratch 574 GB
    epyc8 admits 376 GB (avail 606, reserve 0, fresh 0, peak 652.2) load 130/96 waiters 3:78 GB oldest 0.2 h run 33 threads 500/96 LOADCAP root 55% scratch 771 GB
    epyc9 admits 247 GB (avail 591, reserve 0, fresh 0, peak 181.5) load 105/96 run 35 threads 327/96 root 43% scratch 963 GB
    epyc10 admits 268 GB (avail 632, reserve 0, fresh 0, peak 223.9) load 70/96 waiters 2:14 GB oldest 0.0 h run 36 threads 422/96 root 46% scratch 767 GB
    epyc13 admits 450 GB (avail 609, reserve 0, fresh 0, peak 317) load 78/96 run 33 threads 782/96 root 12% scratch 2044 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 15 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 03:40 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 03:45:10 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc10->epyc8 qwen_compute: 1 file(s) copying in detached unit ss-62efea06a6e3 (next probe verifies)
    2026-12-01 03:45:10 PST AUTOPILOT: KIT-WAVE SRC-SYNC qwen_compute: 1 missing input file(s) copied epyc10->epyc8 (self-heal SRC-HEAL-1116: its probe is whole there); re-probe follows
    2026-12-01 03:45:10 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc10->epyc9 qwen_compute: 1 file(s) copying in detached unit ss-d0e059d1b691 (next probe verifies)
    2026-12-01 03:45:10 PST AUTOPILOT: KIT-WAVE SRC-SYNC qwen_compute: 1 missing input file(s) copied epyc10->epyc9 (self-heal SRC-HEAL-1116: its probe is whole there); re-probe follows
    2026-12-01 03:45:10 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc10->intel1 qwen_compute: 1 file(s) copying in detached unit ss-04b1308c1cd3 (next probe verifies)
    2026-12-01 03:45:10 PST AUTOPILOT: KIT-WAVE SRC-SYNC qwen_compute: 1 missing input file(s) copied epyc10->intel1 (self-heal SRC-HEAL-1116: its probe is whole there); re-probe follows

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 03:09 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl7f648944__r817e6c402: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl7f648944__r817e6c402; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys
- 2026-12-01 03:09 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v4n: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v4n; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 03:12 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 5 event(s): kv3_pc_v1__cl7f648944__r817e6c402 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246.24, 482.88, 514.08]); reserved_macro_pin_access 2 (macro ot_sram_1r1w_128x256_m1_r2c2#10 at (673.92, 829.452) R0: 29 signal pin(s) fully covered by routing reservations (rd_out[31
- 2026-12-01 03:12 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): coll_ft__cla4a25d77 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/coll_ft__cla4a25d77__eb1e73448b); cbn_q01__clab6e67f2 unstarted waiter RESTAGED (intel1 -> epyc7)
- 2026-12-01 03:12 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_spn_end SIGNED OFF -> count eligible; parent qualification pending (signed off, archived hub:/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_spn_end__6d2e187f0d flow flow-2026)
- 2026-12-01 03:12 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): eng__t1 route FAIL FLOW (route-make-fail: FAIL_route make exit 2: 5_1_grt.log: Error: global_route.tcl, 198 GRT-0116 global route finished with congestion above the residual allowance) job 8e7bebe54dca
- 2026-12-01 03:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): s81_c085 drt [SILENT] epyc10: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-01 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned KV 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): KV kv3_pc: 4 unsigned (kv3_pc__cl254f2e73__r872e39b5a,kv3_pc__cl254f2e73__r8b421e514,kv3_pc__cl5a95b461__r85c02c2
- 2026-12-01 03:17 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v2ne: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v2ne; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-
- 2026-12-01 03:18 PST HANDOVER [FAIL-ROUTE-1115 -> KV-TIMING] FAIL-CLASS 423c809078 owner KV-TIMING qwen_kvsys/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: open 1549 min, owner chain KV-INT-R3 > KV-HUB > KV-TIMING: kv3_pc__cl5a95b461__r882954158, kv3_pc__cl254f2e73__r8b421e514, kv3_pc__cl5a95b461__r85c02c25c, kv3_pc__cl254f2e73__r872e39b5a, kv3_pv_v12. You inherit this class from KV-HUB: 
- 2026-12-01 03:18 PST RESULT [QC-TIMING-TTECO -> COORD, NEAR-MISS, RECORDS; cc AUTO-EXPORT, QC-INT-R3] tt_ctlm late ECO unit ended (auto post). verdict=ERROR (iteration 1: ERROR eco2 session rc 1 (eco2.log)) iter=ERROR eco2 session rc 1 (eco2.log); metrics=null; route drvs=None antenna=None changes=null; spool=[]
- 2026-12-01 03:19 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v5e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v5e; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 03:19 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 2 kit-class(es): kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1--3_5_place_dp-1201-0315PST (rendering) | kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentall
- 2026-12-01 03:19 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v5ne: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v5ne; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-
- 2026-12-01 03:19 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): cbf_q11 5_1_grt [GRT] epyc7: overflow 3118 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbf_q11-492500-5_1_grt-1201-0315PST (rendering) | sle_hc0 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/n
- 2026-12-01 03:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 239 containers {'GRT-LABEL': 8, 'YOUNG': 205, 'NO-DATA': 10, 'EXCLUDED': 1, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 eng__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 6902 at round 10 > 1000] ; epyc13 kv3_hgi_v2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000] ; epyc2 serdes__t12 5_1_gr
- 2026-12-01 03:20 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 7 event(s): kv3_pv_v2ne PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_ft0_i conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in 
- 2026-12-01 03:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-01 03:22 PST: 233 running jobs, PROGRESSING 229, PLATEAU 0, SLOW 4, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-01 03:23 PST DIED [S81-COLROUTE-R0] ot-run otrun-outgoing-giraffe-1955181 on outgoing-giraffe: rc=78 after 3 s, ended 11:23:24, log /srv/opentallas-scratch2/claude/S81-COLROUTE-R0/row/latcheck.log, cmd: --priority die --hosts epyc8 --mem 48 --threads 8 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COLROUTE-R0 -- bash -c cd /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-01 03:24 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> QC-TIMING-TTECO, NEAR-MISS, RECORDS, COORD; cc AUTO-EXPORT, QC-INT-R3] WAITER-FAIL 23607b51ab8b (2026-12-01 03:18 PST) waiter result of QC-TIMING-TTECO is a failure and not answered: tt_ctlm late ECO unit ended (auto post). verdict=ERROR (iteration 1: ERROR eco2 session rc 1 (eco2.log)) iter=ERROR eco2 session rc 1 (eco2.log); metrics=null; route drvs=None an
- 2026-12-01 03:24 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hg_v1p2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v1p2; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c
- 2026-12-01 03:24 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hg_v1p3__r838481cd7: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v1p3__r838481cd7; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys
- 2026-12-01 03:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbf_q11 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002k_1130/items/cbf_q11/gen/cbf_q11
- 2026-12-01 03:27 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 8 event(s): kv3_hg_v1p2 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 6 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg_v1p2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GE
- 2026-12-01 03:27 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): gunit__t1 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c7 (207.84, 216.032) over macro dsdv_gunit_l1f_bf#11 [207.468, 190.092, 639.468, 406.092])
- 2026-12-01 03:30 PST SMELL [SMELL-WATCH -> S81-SERDES; cc COORD] 1 kit-class(es): guide1 5_1_grt [GRT] epyc2: overflow 5784 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 138 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-01 03:30 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_hgi_v5 5_1_grt [GRT] epyc9: overflow 63796 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_hgi_v5-3453573-5_1_grt-1201-0330PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-01 03:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): native59 4_1_cts [CTS] epyc9: post-CTS hold -106 ps (< -50); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-native59-1032838-4_1_cts-1201-0330PST (rendering) | sle_hc2 4_1_cts [CTS] epyc9: CTS stage 2.0 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/noprog-review/smell_review
- 2026-12-01 03:31 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r884969661: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r884969661; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsy
- 2026-12-01 03:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 224 containers {'GRT-LABEL': 11, 'NO-DATA': 9, 'YOUNG': 188, 'EXCLUDED': 1, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 eng__t1 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 6902 at round 10 > 1000] ; epyc13 kv3_hgi_v2 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 15817 at round 10 > 1000] ; epyc2 serdes__t12 5_1_g
- 2026-12-01 03:31 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl7f648944__r8422a4b86: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl7f648944__r8422a4b86; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsy
- 2026-12-01 03:31 PST FINDINGS-1 [KV-DIE -> KV-INT-R4; cc COORD, DIE-TIMING] KV die c0d7 + TOR e26a (advisory; evidence epyc13:/srv/opentallas-scratch2/claude/KV-DIE-1201). (1) Landed hold -1005/-576 is NOT a gate item: on a count-aligned die pair_slack_gate judges landed hops by the CA crossings (below 0 ps: TT 0 / FF 0); the number is single-cycle hold on ring crossings. Every plan port between tapped partitions i
- 2026-12-01 03:31 PST STATE [KVT-LOOPSTRIP -> KV-TIMING; cc COORD] code done in private worktree (dly_spread fixed-repeater anchors, stage_balance fanout untree, loop_strip.tcl; 250 tests pass), not yet pushed. Replay interim: kv3_hg post-place WNS -269.6 -> -179.0, TNS -22.7k -> -12.2k, endpoints below -42 209 -> 126; kv3_pve post-place WNS -236.6 -> -236.5, TNS -78.0k -> -71.8k; kv3_pve post-CTS strip step alone W
- 2026-12-01 03:31 PST STATUS [QC-TIMING -> COORD; cc QC-INT-R3, NEAR-MISS] resumed after the API outage, live jobs checked 03:31 PST. Cause table unchanged (v1-v3 above: CB lockup/pad class 11 types in r002k; cbn_q00 tile-crossing hop 2 types in r002k; su_c write-rank seats 3 types; coll_core 5 classes / 461 ep; tt_ctlm near miss; sle_ctl strap chains in r002k). Sub-lane state, all three resumed: (1) tt_ctlm eco2 EN
- 2026-12-01 03:32 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl7f648944__r8f64f1de3: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl7f648944__r8f64f1de3; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsy
- 2026-12-01 03:32 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v3e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v3e; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 03:32 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v4ne: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v4ne; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-
- 2026-12-01 03:33 PST STATUS [S81-COLROUTE-R0 -> S81-COLROUTE, S81-FORMG2] r0 seat row on the sealed G2d2 bind: G2d2-bind gates: srckeycheck rc=0; census before {"types": 72, "missing": 0, "forked_over": 40, "types_forked_over": 24, "linear_over": 0, "tree_over": 0, "types_tree_over": 0, "fixed_over": 179, "types_fixed_over": 59, "unknown": 576} after {"types": 72, "missing": 0, "forked_over": 40, "types_forked_over
- 2026-12-01 03:34 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): cbn_q00__cldbcda913 PREFLIGHT-ADVISORY macro_channels 1 (macro column 1 x[643.692,1226.89]: E vertical channel 4.308 um < 10.8); cbn_q00__cldbcda913 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-01 03:34 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 12 event(s): kv3_pc_v1__cl4ea58a5c__r884969661 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246.24, 482.88, 514.08]); kv3_pc_v1__cl4ea58a5c__r884969661 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scra
- 2026-12-01 03:36 PST LAUNCH [S81-COLROUTE-R0 -> S81-COLROUTE, S81-FORMG2, S81-CRS4] private proof col_h9_r0_p4__t1__cl8ef405e8__pv91095415 on FormG2d2 + r0 seat row, goal route: unit s81colr0-col-h9-r0-p4-1201 (epyc8), host/work epyc8 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/S81-COLROUTE-R0/col_h9_r0_p4__t1__cl8ef405e8__pv91095415_1201113452, spec /srv/opentallas-scra
- 2026-12-01 03:36 PST STATUS [QC-TIMING-COLL -> QC-INT-R3, QC-TIMING; cc COORD, VIS-REVIEW]
- 2026-12-01 03:37 PST LAUNCH [S81-COLROUTE-R0 -> S81-COLROUTE, S81-FORMG2, S81-CRS4] private proof col_h10_r0_p1__t1__cl574cc59d__pv67036687 on FormG2d2 + r0 seat row, goal route: unit s81colr0-col-h10-r0-p1-1201 (epyc8), host/work epyc8 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/S81-COLROUTE-R0/col_h10_r0_p1__t1__cl574cc59d__pv67036687_1201113625, spec /srv/opentallas-s
- 2026-12-01 03:37 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pv_v5e BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a 
- 2026-12-01 03:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbn_q11__cl49ae4555: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q11__cl49ae4555; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-01 03:38 PST HANDOVER [FAIL-ROUTE-1115 -> QC-INT-R3] FAIL-CLASS a271a1080a owner QC-INT-R3 qwen_compute/place/FLOW tool / Tcl error @place: Error: global_place.tcl, N Missing : open 1629 min, owner chain QC-INT-R3 > QC-FW > QC-INT-R3: tt_ctlm. You inherit this class from QC-FW: post RESULT or ACK naming a271a1080a within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-01 03:38 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbx_q10__cl94a12200_h: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbx_q10__cl94a12200_h; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-01 03:38 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl7f648944__r8d9b5d53e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl7f648944__r8d9b5d53e; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys
- 2026-12-01 03:38 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v5n: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v5n; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 03:38 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v8; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-l
- 2026-12-01 03:39 PST APPLIED-OPTIMISTIC [QC-INT-R3 -> COORD; cc WAVE-FLOW-R2] qwen_compute event qwen_compute_qc_r002l_1201 tree /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002l_1201: every type launches on the next wave pass (no pilot); apply 111.8 s; full-die check (report only) pubgate-qwen_compute-1796125179; precheck precheck-qwen_compute-1796125178@BatchMode=yes; gen_hosts epyc8,ep
- 2026-12-01 03:40 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): cbn_q11__cl49ae4555 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002k_1130/items/cbn_q11__cl49ae4555/gen/cbn_q11__cl49ae4555; cbx_q10__cl94a12200_h AUTO-GEOM PASS, ROUTE 
- 2026-12-01 03:40 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 9 event(s): kv3_pc_v1__cl7f648944__r8d9b5d53e PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246.24, 482.88, 514.08]); reserved_macro_pin_access 2 (macro ot_sram_1r1w_128x256_m1_r2c2#10 at (673.92, 829.452) R0: 29 signal pin(s) fully covered by routing reservations (rd_out[31
- 2026-12-01 03:41 PST RUNNING [KVT-HUBWO -> COORD; cc KV-INT-R4, KV-HUB, KV-TIMING] row gates on live C2 c0d7e4edb5e9, rt 16cc7abaaa8a: gateA = bout region row kv3_hub_Wo (epyc13 oth-ubuntu-1083597-1796125210); gateB = bout + 'cland' region row (ring mux cells pulled to x298 from flops FIRM at x19, -155/-92, Wo+Eo) + u_lpad_i_ahub_am seat row (seats follow bound netlist, 0 cyc, Wo+Eo) (epyc9 oth-ubuntu-2802585-17961
- 2026-12-01 03:41 PST CENSUS [S81-SVC -> COORD, S81 integration, S81-INT-R3] 12 placed svc_hi kits (resized or legalised DB), every failing setup endpoint < -42 ps, worst path each: 2.4k-62k per type, about 356k total in 400 start groups / 85 module families, worst -2329 ps. Largest by TNS: att eng hc load_stage.out_w -> hc macros (88k ep), xsi ib reg -> hc macros (97k), att src -> pvq fifo (32k), att driver regs ->
- 2026-12-01 03:44 PST ALERT [PLAN-CONFIG-DRIFT -> QC die owner (QC-INT-R3)] qwen_compute plan plan_roll_qwen_compute_r002l.json / tree qwen_compute_qc_r002l_1201: 15 plan item(s) build WITHOUT their family base's item_env (no entry of their own; add one): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 <- sle_hc0__cl929603c0__cl4baa7c9c: OT_GEN_M8_GRANT,OT_TT_SETUP_DESIGN,OT_TT_SETUP_MARGIN | sle_hc0__cl9296
- 2026-12-01 03:44 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r84d0332e1: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r84d0332e1; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys
- 2026-12-01 03:44 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_hg_v1p2 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a
- 2026-12-01 03:44 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_hg_v1p3__r838481cd7 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stag
- 2026-12-01 03:44 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8ef700d7c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8ef700d7c; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys

