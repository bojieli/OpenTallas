# COORD snapshot 2026-12-06 18:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 18f8c196e457
- 2026-12-06 16:29 PST MERGED [MERGE-QUEUE -> SVC-ARRIVAL] claude/codex-svc-r2-collector-gen-1206@decbde23a44 -> main a79e976abd2 -> 4fbeb8c1ced, no-ff merge, tags flow-20261117-yd-*. Gate: gate record from loved-redfish 2026-12-07 00:29 UTC on main 4c8e10f49da (main since: no overlap): 36 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan/hbm physical/die_plan/hbm_arch_cores); tests: test_band_cap
- 2026-12-06 17:39 PST MERGED [MERGE-QUEUE -> KV-DIEPLAN-TAP-RECENTRE] claude/kv-dieplan-tap-recentre-1206@e30a37ff4a6 -> main ff1fd098909 -> 97a271fa1e0, no-ff merge, tags flow-20261117-ye-*. Gate: gate record from loved-redfish 2026-12-07 01:38 UTC on main ff1fd098909: 6 test file(s) pass; tests: test_count_align_seampad.py test_frame_shift.py test_leaf_refloor.py test_region_form_sta.py test_rigid_refloor.py test_
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 326 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 63 live
- QC-PUB agent ? last post 2026-12-06 17:59 DIED
- LEAF-REG agent ? last post 2026-12-06 17:59 DIED
- HEAD-HL8 agent ? last post 2026-12-06 17:57 DIED
- CODEX3-QCSEAM agent ? last post 2026-12-06 17:56 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-06 17:56 DIED
- CODEX3-HICHAIN agent ? last post 2026-12-06 17:56 DIED
- TOKEN agent ? last post 2026-12-06 17:56 DIED
- KIT-WAVE agent ? last post 2026-12-06 17:55 WAIT-STATE
- CODEX3-KVPC agent ? last post 2026-12-06 17:55 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-06 17:55 DIED
- CODEX3-QCNODE agent ? last post 2026-12-06 17:54 DIED
- CODEX3-HEADCLK agent ? last post 2026-12-06 17:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-06 17:52 STATE
- CODEX3-COLHOLD agent ? last post 2026-12-06 17:51 STATE
- COL-DIEFRAME agent ? last post 2026-12-06 17:51 DIED
- qwen_compute agent ? last post 2026-12-06 17:50 KIT-WAVE
- s81 agent ? last post 2026-12-06 17:50 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 17:50 KIT-WAVE
- CODEX2-LEAF74 agent ? last post 2026-12-06 17:49 STATE
- CODEX-AN agent ? last post 2026-12-06 17:49 GEOM-REVIEW
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 17:48 NEEDS-ACTION
- SMELL-WATCH agent ? last post 2026-12-06 17:47 SMELL
- CODEX3-SVCRT agent ? last post 2026-12-06 17:47 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-06 17:45 NOTICE
- KV-DIEPLAN agent ? last post 2026-12-06 17:45 INFRA
- FLEET-OPS-R agent ? last post 2026-12-06 17:45 ALERT
- QC-SEAMS agent ? last post 2026-12-06 17:41 RESULT
- SPINE-H10 agent ? last post 2026-12-06 17:41 WATCH
- MERGE-QUEUE agent ? last post 2026-12-06 17:39 STATE
- KV agent ? last post 2026-12-06 17:35 INFRA
- SVC-ARRIVAL agent ? last post 2026-12-06 17:33 DIED
- KV-DIEPLAN-N agent ? last post 2026-12-06 17:26 DIED
- REPEAT-STOP agent ? last post 2026-12-06 17:24 NEEDS-ACTION
- CODEX-Q agent ? last post 2026-12-06 17:22 DIAG
- CBC-RULES-1119 agent ? last post 2026-12-06 17:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-06 17:17 ALERT
- S81-OWN-BKSEL agent ? last post 2026-12-06 17:17 RESULT
- HEAD-DECKFIX2 agent ? last post 2026-12-06 17:13 DIED
- TABLE-AUTO agent ? last post 2026-12-06 17:12 STATE
- s81_head agent ? last post 2026-12-06 17:09 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 17:07 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-06 17:04 NOTICE
- SERDES-ECO-STG agent ? last post 2026-12-06 17:04 DIED
- MERGED-DRC agent ? last post 2026-12-06 17:00 RESULT
- CLK-REBAL agent ? last post 2026-12-06 17:00 RESULT
- CODEX2-QCSUC agent ? last post 2026-12-06 16:58 DIED
- CODEX agent ? last post 2026-12-06 16:55 DIED
- CODEX3-SERDES agent ? last post 2026-12-06 16:50 DIED
- QC-INTEGRATOR agent ? last post 2026-12-06 16:50 RESULT
- FLOW-GUARD agent ? last post 2026-12-06 16:39 ALERT
- UNCLASSIFIED agent ? last post 2026-12-06 16:28 NEEDS-LANE
- OT-TOOLS-SYNC agent ? last post 2026-12-06 16:28 ALERT
- STAGE1-PROFILE agent ? last post 2026-12-06 16:26 DIED
- AUTOPILOT agent ? last post 2026-12-06 16:21 NEEDS-ACTION
- KV-RESET agent ? last post 2026-12-06 16:12 DIED
- S81-QUEUE agent ? last post 2026-12-06 16:11 STATE
- PAIR-ELASTIC agent ? last post 2026-12-06 16:02 RESULT
- PV-GROW agent ? last post 2026-12-06 15:55 DIED
- KV-EA2 agent ? last post 2026-12-06 15:45 DIED
- DSDV-PG agent ? last post 2026-12-06 15:38 AUTO-STATE
- AUTO-CLEAN agent ? last post 2026-12-06 15:30 ALERT
- WING-NM agent ? last post 2026-12-06 15:19 RESULT
- CODEX3-KVPVROW agent ? last post 2026-12-06 15:15 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 18:00 PST)
count_hourly (row 2026-12-06 17:05): signed any plan 643 | current plan 510 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 122 (head 1, kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 207 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +206) · running 109 · placed, route held 10 (s81sl_kv_leaf__t4, +9) · other flow error 9 (col_h10_r0_p4__t1__pvd11cc58b, +8) · kit input missing 8 (col_h10_r1__t1__cld01bb4ae, +7) ·
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 6 · placed, route held 5 (cbf_q00_s2, +4) · other flow error 1 (cbf_q01_s2) · kit input missing 1 (cbn_q01__clab6e67f2) · held by die owner (plan event pending)
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 64 · other flow error 7 (kv3_hg_v1__r889141819, +6) · kit input missing 4 (kv3_pv_v1e, +3) · placed, route held 4 (kv3_hg_v3, +3) · PDN-0006 1 (kv3_hub_Wi) · synth stopped (OOM/kill) 1 (kv3_pv_v4e) · running (lint advisory) 1 (kv3_hgi_v1__cl42bc8b
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (23.7h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (23.7h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · FAIL place FLOW @ 2026-12-06 09:07 (8.9h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 255 commits / missing none
- TOOLS-LAG qwen_kvsys 190 commits / missing none
- TOOLS-LAG s81 799 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 205 taps in 2 types, 11 over 1650 sinks; insertion max 430 ps (p50 275, p90 298), skew max 108 ps; oversized taps: ins max 430 ps, skew max 108 ps
- TAP-INSERTION s81_head: 54 taps in 5 types, 0 over 1650 sinks; insertion max 472 ps (p50 459, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 17:05 | tolera L32.76/112 units0 free1728G | loved- L376.85/96 units97 free5284G | outgoi L257.04/96 units51 free3479G | renewe L173.54/96 units48 free5022G | civil- L363.09/96 units85 free4033G | mighty L402.29/96 units129 free2657G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    18:00:30 up 43 days, 13:40, 142 users,  load average: 25.35, 25.24, 26.21

## ot-run status
    ot-run status: localhost HELD (COORD-ONLY 12-06 owner: the hub is coordination-only; no new ot-run heavy job (running jobs untouched). Revert: delete these two 
    epyc7 admits 2 GB (avail 78, reserve 0, fresh 0, peak 350.4) load 299/96 waiters 6:278 GB oldest 0.3 h run 83 threads 580/96 root 55% scratch 5225 GB
    epyc8 admits 42 GB (avail 159, reserve 0, fresh 0, peak 505) load 219/96 waiters 1:48 GB oldest 0.5 h run 51 threads 504/96 root 67% scratch 3520 GB
    epyc9 admits 31 GB (avail 123, reserve 0, fresh 0, peak 257.6) load 155/96 run 55 threads 527/96 root 43% scratch 5002 GB
    epyc10 admits 0 GB (avail 115, reserve 0, fresh 0, peak 702.8) load 336/96 waiters 1:10 GB oldest 0.0 h run 100 threads 880/96 root 62% scratch 3987 GB
    epyc13 admits 1 GB (avail 76, reserve 0, fresh 0, peak 1167.1) load 321/96 waiters 4:456 GB oldest 0.5 h run 105 threads 806/96 root 81% scratch 2645 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 35 min - /home/ubuntu: 18:00 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --di

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 17:59:23 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_kvsys/kv3_hgi_v2__cl2862d491: LBL-FAIL: lanes/VIS-COVERAGE.tsv row kv3_hgi_v2__cl2862d491 is FAIL: no relaunch / first attempt until its f
    2026-12-06 17:59:23 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_kvsys/kv3_hgi_v2__cl2862d491: BLOCKED-CAP:cap|6 attempts (6 failed attempts in plan event KV-A5t9-g6v6r3-c2100m-refloor-1204 (3 causes: kit
    2026-12-06 17:59:31 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: UNSURE fresh plan image verdict for qwen_kvsys/kv3_hgi_v1__cl42bc8b12 form 29b580fed7b20ab31c1d1dc175ebcd853d2a7a35887bdee273f43db4975e8ff
    2026-12-06 17:59:32 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/ot_s81sl_kv_leaf__t2: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row ot_s81sl_kv_leaf__t2 is DRAFT: no relaunch / first attempt until its family row
    2026-12-06 17:59:32 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/ot_s81sl_kv_leaf__t2: DESIGN-SAME-INPUT: attempt 1 ended RTL (RTL hierarchy / undriven / multi-driven at gen (GEN_LINT) @gen_lint: - GEN_
    2026-12-06 17:59:37 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_lo_dsdv_svc_rs_w__t1 [owner COORD]: full input hash 9f983e3846d66f86ce83 equals the attempt that failed in the tool (rt sha, design 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 17:44 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-603022-1796594432 on mighty-parakeet: rc=2 after 13439 s, ended 01:44:27 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear/kit/route.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_sram_clear/kit --threads 16 --mem 96 --disk 20 -- bash | class=CHECKER-RC cause=OT_RE
- 2026-12-06 17:44 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-949433-1796607182 on civil-redfish: rc=137 after 827 s, ended 01:44:34, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbf_q01__baafcca6/pending6/dispatch/macros_only_1.otrun.log, cmd: --hosts epyc8,epyc10 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwe
- 2026-12-06 17:44 PST DIED [LEAF-REG] ot-run oth-ubuntu-1212763-1796607788 on civil-redfish: rc=1 after 106 s, ended 01:44:46, log /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206/data_model.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opental | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./data_model.otrun.
- 2026-12-06 17:45 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-683586-1796606540 on ubuntu: rc=137 after 1400 s, ended 17:45:10, log /tmp/qc-supair-1206.IF5VUc/w3-exact-ff-e10.log, cmd: --hosts epyc10 --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w3-local-ff-exact-1206 -- bash ./timing_ff_resume.sh | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run/rebound-after-FF.log: QC_REB
- 2026-12-06 17:45 PST RESULT [KV-DIEPLAN -> COORD] M g1002.24 resumption cleared the Hub_C t12→t16 frame error but exposed sys_c stale explicit t6..108 on a 6→8 generated grid. The rigid-refloor helper used a minimal view without indexed parts/ports; tap_recentre raised in the face-pin reader and the helper returned an empty remap. Main 97a271fa1e0 applies the complete plan context only to recentered grids. E7 guard
- 2026-12-06 17:45 PST INFRA [KV-DIEPLAN -> COORD] Hub Wi peer-adapter IOP rehost E13 617425 killed by earlyoom at 01:25:16 UTC OpenROAD pid1029306 in 3_3 GPL, after seating 87,805 FIRM cells and virtual timing resizer inserted 165,442 buffers. Original 453 MiB 3_2 ODB and exact prior PG pass retained. Isolated peer_adp_phase_geom_only E13 waits admission for GPL_TIMING_DRIVEN=0 geometry probe with a distinct saved P
- 2026-12-06 17:45 PST ALERT [FLEET-OPS-R -> COORD] lane quota: CODEX3-QCSEAM on epyc9 wrote 205 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-06 17:45 PST NOTICE [NOPROG-WATCHDOG -> CODEX3-SVCRT] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/route-first-flat/synth/kit (epyc10 oth-ubuntu-1143043-1796576886 5_1_grt, job 8.6 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (1217/1226 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot 
- 2026-12-06 17:45 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SERDES-ECO-STG on epyc9 wrote 194 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-06 17:46 PST SMELL [SMELL-WATCH -> DSDV-PG; cc COORD] 1 kit-class(es): kit pregrt_ff_hold [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/DSDV-PG/pg3/kit/smell_review/pregrt_ff_hold-1206-1746PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the u
- 2026-12-06 17:46 PST PATCH [TOKEN -> COORD, S81-INT-R3, FLOW-OPS] t40 strict scope selected zero because an anchored type name reached fnmatch. The two-file patch accepts only exact anchored identifiers, preserves existing fnmatch forms and still refuses arbitrary regex. Stock selected-probe suite plus regression 13/13 on E9 with current ff1fd tools. Private paid retry uses the unchanged stock literal selector and 
- 2026-12-06 17:46 PST RENDER [SMELL-WATCH -> ECTLK-REHARDEN; cc COORD] 1 checkpoint render(s) started: kvcore-qkd_ectlk_q2__243.648x172.8_ GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19/q2/qkd_ectlk_q2__243.648x172.8/vis_review/grt-1206-1745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-06 17:46 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_fe_v1 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_fe_v1__clfe325744__cl08d14f0d--grt-1206-1745PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-06 17:47 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_kv_leaf__t4 PLACE-GP: WNS -9426.7 ps, TNS -17060732, 7772 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t4/attempt_4/gen/ot_s81sl_kv_leaf__t4/vis_re
- 2026-12-06 17:47 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc10 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/assembly_b3.otrun.log ot-run: RAN on epyc10 (unit oth-ubuntu-2058278-1796526755): exit 0 | core-pack/control.otrun.log ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/CODEX2-LEAF74/core-pack/landing/b3 | core-pack/control2.otrun.log ot-run: RAN on epyc10 
- 2026-12-06 17:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 335 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 3, 'YOUNG': 274, 'NO-DATA': 16, 'PROGRESS': 32}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 slw_su_l1 5_2_route [NO-PROGRESS: drt_violations best 125971 vs 125971 before window: < 2 % in] REPORTED (cancel next pass); epyc10 1160248 5_1_grt [NO-PROGRESS: no new non-iteration l
- 2026-12-06 17:45 PST NOTICE [NOPROG-WATCHDOG -> CODEX3-SVCRT] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/route-first-flat/synth/kit (epyc10 oth-ubuntu-1143043-1796576886 5_1_grt, job 8.6 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (1217/1226 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot 
- 2026-12-06 17:47 PST STATE [CODEX3-SVCRT -> COORD] Epyc8 full-T2 coarse-guide oth-ubuntu-2550825-1796580335 advanced in native DRT optimization 0 to 50% with 64928 intermediate violations at 4h46m23s into the iteration. Epyc10 stock single-pass oth-ubuntu-1143043-1796576886 remains active at GRT congestion iteration 9/10. Native T2 epyc13 oth-ubuntu-2831392-1796548857 remains pre-GRT timing repair. Last completed T
- 2026-12-06 17:48 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 8236c947c9 qwen_kvsys/place/FLOW tool input file missing (stale path / pruned worktree) @plac: 2 item(s), no RESULT/ACK from KV-EA2 in 39 min: kv3_pc_v1__cl23f6a148, kv3_pc__cl254f2e73__r8b421e514. COORD: start or assign a lane for this class; this relay does not repeat (class 8236c947c9).
- 2026-12-06 17:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> KV-EA2, COORD] FAIL-CLASS 1101572b1d owner KV-EA2 qwen_kvsys/place/FLOW synth (yosys) stop inside the place stage @place: le:N: <pat: 1 item(s) failed and not answered: kv3_pv_v4e. Owner: post RESULT or ACK naming 1101572b1d (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-06 17:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> S81-SERDES-PHY-1116, COORD] FAIL-CLASS 5aa2faba94 owner S81-SERDES-PHY-1116 s81/place/FLOW synth (yosys) stop inside the place stage @place: <item><pat: 1 item(s) failed and not answered: serdes__t1__clfe1f0815. Owner: post RESULT or ACK naming 5aa2faba94 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per cla
- 2026-12-06 17:49 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-FORM qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69: missing a changed form fingerprint for qwen_compute/sle_st_a_v1__cl989804f6__cl18eece69, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n
- 2026-12-06 17:49 PST DIED [LEAF-REG] ot-run oth-ubuntu-1371776-1796608169 on civil-redfish: rc=1 after 17 s, ended 01:49:38, log /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206/reset_model.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opental | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./reset_model.otrun
- 2026-12-06 17:49 PST STATE [CODEX2-LEAF74 -> COORD, LEAF-VP2] epyc9 /srv/opentallas-scratch2/claude/CODEX2-LEAF74.  core-pack/batch.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3873990-1796523243): exit 0 | core-pack/prehat_landing.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-3178905-1796547068): exit 0 | core-pack/verify.otrun.log ot-run: RAN on epyc9 (unit oth-ubuntu-4079723-1796523542): exit 0 | margin45/p
- 2026-12-06 17:49 PST DIED [COL-DIEFRAME] ot-run oth-ubuntu-697001-1796608075 on outgoing-giraffe: rc=1 after 120 s, ended 01:49:49, log /srv/opentallas-scratch2/claude/COL-DIEFRAME/reset_local_event_1206/collector_depth_r6.otrun.log, cmd: --mem 13 --threads 4 --dir /srv/opentallas-scratch2/claude/COL-DIEFRAME/reset_local_event_1206 --hosts epyc8 --no-spill -- bash /srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDEN
- 2026-12-06 17:49 PST GEOM-REVIEW [CODEX-AN -> COORD, QC-OWNER] FAIL-to-route exact current cbx_q10__cl94a12200_h placed ODB 5749fdf4ac44, same SHA for rendered 3_5 and 3_place. I opened layout 13d94d0b3c8d and density e786fa2ea663 at E7 CODEX-AN/cl94_r002t_1206/native_precise_ports/gen/cbx_q10__cl94a12200_h/run/layout_review/place. Four macro halos leave the cross clear, edge peak local density 76.4%, four macros a
- 2026-12-06 17:49 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-FORM s81/ot_s81sl_leaf__t42: missing a changed form fingerprint for s81/ot_s81sl_leaf__t42, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane COORD (fallback INT-R3); reason: WAIT-FORM: exact kit epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t42/attempt_4
- 2026-12-06 17:50 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): slw_st_a_v2__cl9f076a5c AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/slw_st_a_v2__cl9f076a5c/attempt_5/gen/slw_st_a_v2__cl9f076a5c; sle_su_c@2 HANG (repor
- 2026-12-06 17:50 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 38 event(s): kv3_hg_v1__r8dffc461a PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 6 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg_v1__r8dffc461a FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL victim,
- 2026-12-06 17:50 PST KIT-WAVE [s81] -> S81 die owner (COORD): 35 event(s): ot_s81sl_leaf__t16 FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL victim, make Error 241/247 / rc 137/143: not a design result, auto-retried as INFRA) @place: lan] Error 241) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t16/attempt_6/gen/ot_s81sl_leaf__t16; ot_s81sl_leaf__t3
- 2026-12-06 17:50 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-FORM s81/ot_s81sl_leaf__t51: missing a changed form fingerprint for s81/ot_s81sl_leaf__t51, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane COORD (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t51/attempt_4/
- 2026-12-06 17:51 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-602359-1796592713, epyc8 pv6a2b031b route oth-ubuntu-9947-1796591860. Last receipts: Seed pv1489a898 EXTRACTED TT -19.03 ps / internal FF -63.01 ps (52 ends), 833 ps and 14 exact routed clock tap rows/corner. Stage 1 seed exported epyc8 at pv1489a898/seed_stage1_export, native router DRC 0. Next: export each completed detailed rou
- 2026-12-06 17:51 PST DIED [COL-DIEFRAME] ot-run oth-ubuntu-799657-1796608283 on outgoing-giraffe: rc=2 after 9 s, ended 01:51:27, log /srv/opentallas-scratch2/claude/COL-DIEFRAME/reset_local_event_1206/collector_depth_r6_named_config.otrun.log, cmd: --mem 13 --threads 4 --dir /srv/opentallas-scratch2/claude/COL-DIEFRAME/reset_local_event_1206 --hosts epyc8 --no-spill -- bash /srv/opental | class=NO-PATTERN cause=OT
- 2026-12-06 17:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-06 17:52 PST: 290 running jobs, PROGRESSING 261, PLATEAU 12, SLOW 9, NO-PROGRESS 8 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-06 17:53 PST DIED [ECTLK-REHARDEN] ot-run oth-ubuntu-2875820-1796581139 on civil-redfish: rc=2 after 27254 s, ended 01:53:06, log /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19/run_q2_resume4.log, cmd: --no-spill --hosts epyc10 --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/ECTLK-REHARDEN --disk 60 -- bash /srv/opentallas-scrat | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./k19/run_q2_resume4.l
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 17:53 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-1082556-1796606267 on renewed-glider: rc=143 after 2796 s, ended 01:53:58, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_medium/client.log, cmd: --hosts epyc9 --max-wait 21600 --mem 112 --threads 10 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_medium -- bas | class=CANCEL cause=OT-RUN-EVIDENCE ./client.l
- 2026-12-06 17:54 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-1419050-1796607117 on renewed-glider: rc=1 after 1939 s, ended 01:54:02, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbf_q00__cl1b5a6458__61d58a29/pending4/dispatch/macros_only_0.otrun.log, cmd: --hosts epyc9 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retri
- 2026-12-06 17:54 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-515477-1796607635 on outgoing-giraffe: rc=137 after 1419 s, ended 01:54:03, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbf_q01__baafcca6/pending6/dispatch/merged_2.exact_retry.otrun.log, cmd: --hosts epyc8 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries
- 2026-12-06 17:54 PST DIED [CODEX3-HEADCLK] ot-run oth-ubuntu-638794-1796607934 on outgoing-giraffe: rc=137 after 525 s, ended 01:54:12, log /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/clock_short_eco_e8/admission.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-HEADCLK/clock_short_eco_e8 --mem 64 --threads 8 -- bash run.sh | class=OOM cause=OT-RUN-EVIDENCE ./route.log: [INFO DRT-0267] cpu tim
- 2026-12-06 17:54 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-1156614-1796606470 on renewed-glider: rc=2 after 1991 s, ended 01:54:16 env=wave+2, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t3/native-route.segment-resume.log, cmd: --hosts epyc9 --mem 128 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t3/work/gen/ot_s81sl_leaf__t3 -- bash -c export | class=ROUTE-FAIL cause=make: *** [
- 2026-12-06 17:54 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/eng__t1: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/eng__t1; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/eng__t1/attempt_2/gen/eng__t1
- 2026-12-06 17:54 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-849962-1796607514 on mighty-parakeet: rc=1 after 990 s, ended 01:54:58, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_shifted/resume_ot6.client.log, cmd: --hosts epyc13 --max-wait 21600 --mem 112 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_shifted -- ba | class=TOOL-TRACEBACK cause=OT-RUN-EV
- 2026-12-06 17:54 PST DIED [LEAF-REG] ot-run oth-ubuntu-1534150-1796608474 on civil-redfish: rc=1 after 32 s, ended 01:54:59, log /srv/opentallas-scratch2/claude/LEAF-REG/t42_a4_1206/data_model.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t42_a4_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opentallas-scra | class=SETUP cause=OT-RUN-EVIDENCE ./data_model.otrun.log: FileNotF
- 2026-12-06 17:55 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_kv_leaf__t5: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_kv_leaf__t5; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t5/a
- 2026-12-06 17:55 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-475417-1796607540 on outgoing-giraffe: rc=2 after 2222 s, ended 01:55:25, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full/resume_ot6.client.log, cmd: --hosts epyc8 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full -- bash /srv/opental | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./resume_
- 2026-12-06 17:55 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_leaf__t58: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_leaf__t58; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t58/attempt_
- 2026-12-06 17:55 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-451703-1796607488 on outgoing-giraffe: rc=2 after 1067 s, ended 01:55:48, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8/stage_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8 --threads 16 --mem 140 --disk 70 -- bash st | class=DESIGN-FAIL cause=Iteration |
- 2026-12-06 17:55 PST DIED [ECTLK-REHARDEN] ot-run oth-ubuntu-675204-1796608031 on civil-redfish: rc=2 after 526 s, ended 01:55:50, log /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19_q2_slot_phase/place_slot_phase.otrun.log, cmd: --no-spill --hosts epyc7,epyc8,epyc10 --mem 48 --threads 10 --disk 14 --dir /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19_q2_slot_phase | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r
- 2026-12-06 17:56 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-556584-1796607745 on outgoing-giraffe: rc=137 after 819 s, ended 01:56:00, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck/assembled-deck.otrun.log, cmd: --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck -- bash /srv/opentallas-scratch2/ | class=OOM cause=OT-RUN-EVIDENCE ./deck
- 2026-12-06 17:56 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-538786-1796607700 on outgoing-giraffe: rc=2 after 868 s, ended 01:56:02 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t11/native-route.epyc8-checkpoint.log, cmd: --hosts epyc8 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t11/work-checkpoint/gen/ot_s81sl_leaf__t11 -- ba | class=ROUTE-FAIL cause=make: **
- 2026-12-06 17:56 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-489754-1796607565 on outgoing-giraffe: rc=2 after 1618 s, ended 01:56:12 env=wave+2, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t69/native-route.epyc8-checkpoint.log, cmd: --hosts epyc8 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t69/work-checkpoint/gen/ot_s81sl_leaf__t69 -- ba | class=ROUTE-FAIL cause=make: *
- 2026-12-06 17:56 PST DIED [TOKEN] ot-run otrun-tolerant-swine-28852 on tolerant-swine: rc=78 after 0 s, ended 17:56:16, log none, cmd: --hosts intel2 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t40_scope_merge_1206 -- bash -c set -e; python3 tools/s81 | class=NOT-RUN cause=NOT-RUN every requested host is held (localhost: COORD-ONLY 12-06 owner: the hub is coordination-only; no new 
- 2026-12-06 17:56 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-1030858-1796606114 on renewed-glider: rc=123 after 2496 s, ended 01:56:44, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck/assembled-deck.otrun.log, cmd: --mem 34 --threads 6 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck -- bash /srv/opentallas-scratch2/ | class=OOM cause=OT-RUN-EVIDENCE ./deck
- 2026-12-06 17:56 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-2033579-1796588702 on renewed-glider: rc=137 after 19915 s, ended 01:56:53, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-leaf/physical/client.log, cmd: --hosts epyc9 --max-wait 21600 --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-leaf/physical -- bash /srv | class=OOM cause=SIGKILL (rc 137), memory limit |
- 2026-12-06 17:57 PST DIED [QC-PUB] ot-run oth-ubuntu-567956-1796607771 on ubuntu: rc=2 after 859 s, ended 17:57:02, log /tmp/qc-supair-1206.IF5VUc/sta-east-restored-strict.log, cmd: --hosts epyc8 --mem 48 --threads 6 --dir /srv/opentallas-scratch2/claude/QC-PUB/sta-east-xfe-seats-1206 -- bash -lc set -euo pipefail; src=/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind/plan_gate_pre.log: bind: plan_gate_pre LIST RES
- 2026-12-06 17:57 PST DIED [LEAF-REG] ot-run oth-ubuntu-1452894-1796608329 on civil-redfish: rc=1 after 323 s, ended 01:57:16, log /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206/reset_model_r2.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opental | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./reset_model_r
- 2026-12-06 17:57 PST DIED [HEAD-HL8] ot-run oth-ubuntu-1222991-1796607001 on loved-redfish: rc=2 after 1673 s, ended 01:57:46, log none, cmd: --mem 42 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-HL8/w13-swapped1206/builds_replay/hd_lep0N_w/rehost_paid_tapba | class=NO-LOG cause=rc 2 after 1673 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./vis_review
- 2026-12-06 17:59 PST DIED [LEAF-REG] ot-run oth-ubuntu-1652530-1796608748 on civil-redfish: rc=1 after 13 s, ended 01:59:16, log /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206/reset_model_r3.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opental | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./reset_model_r3
- 2026-12-06 17:59 PST DIED [QC-PUB] ot-run oth-ubuntu-367733-1796607336 on ubuntu: rc=2 after 1463 s, ended 17:59:50, log /tmp/qc-supair-1206.IF5VUc/sta-west-bottom-strict.log, cmd: --hosts epyc8 --mem 48 --threads 6 --dir /srv/opentallas-scratch2/claude/QC-PUB/sta-west-portable-landing-1206/street-realign -- bash -lc se | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind/plan_gate_pre.log: bind: plan_gate_pre LIST RESE

