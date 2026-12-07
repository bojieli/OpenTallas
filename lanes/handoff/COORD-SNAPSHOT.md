# COORD snapshot 2026-12-06 22:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7012fa4d3842
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 611 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 68 live
- HGI-WIDEN agent ? last post 2026-12-06 22:44 RESULT
- KV-GATES agent ? last post 2026-12-06 22:44 WATCH
- HEAD-DIEPG agent ? last post 2026-12-06 22:44 RESULT
- CODEX3-COLHOLD agent ? last post 2026-12-06 22:43 DIED
- CODEX3-SVCRT agent ? last post 2026-12-06 22:42 MEASURED
- CODEX3-PAIRABS agent ? last post 2026-12-06 22:42 DIED
- UNCLASSIFIED agent ? last post 2026-12-06 22:41 NEEDS-LANE
- STRETCH agent ? last post 2026-12-06 22:41 DONE
- REPEAT-STOP agent ? last post 2026-12-06 22:40 NEEDS-ACTION
- ATTEND agent ? last post 2026-12-06 22:40 DIED
- S1-TALLY agent ? last post 2026-12-06 22:38 HANDOFF
- S81-DISPATCH agent ? last post 2026-12-06 22:37 FIX
- QC-DRTMASS agent ? last post 2026-12-06 22:36 STATE
- s81 agent ? last post 2026-12-06 22:34 KIT-WAVE
- qwen_compute agent ? last post 2026-12-06 22:34 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 22:34 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-06 22:34 ALERT
- HOLDGEN-1115 agent ? last post 2026-12-06 22:34 ALERT
- SMELL-WATCH agent ? last post 2026-12-06 22:33 SMELL
- HG-WIDEN agent ? last post 2026-12-06 22:32 WATCH
- NOPROG-WATCHDOG agent ? last post 2026-12-06 22:30 STATE
- QC-DRTMASS, agent ? last post 2026-12-06 22:30 WATCH
- QC-WIDEN, agent ? last post 2026-12-06 22:29 WATCH
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 22:28 HANDOVER
- QC-OWNER agent ? last post 2026-12-06 22:28 DIED
- OVERFLOW-STOP agent ? last post 2026-12-06 22:27 WATCH
- AUTO-CLOSE agent ? last post 2026-12-06 22:27 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-06 22:25 NEEDS-ACTION
- S81-SERDES-SEQHOST agent ? last post 2026-12-06 22:24 WATCH
- CODEX3-LEAFREP agent ? last post 2026-12-06 22:21 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-06 22:18 STATE
- CBC-RULES-1119 agent ? last post 2026-12-06 22:17 HOURLY
- S81-LEAF-SVC agent ? last post 2026-12-06 22:17 DIED
- S81-WIDEN agent ? last post 2026-12-06 22:14 STATE
- CODEX3-QCSEAM agent ? last post 2026-12-06 22:12 DIED
- TABLE-AUTO agent ? last post 2026-12-06 22:12 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-06 22:07 STATE
- SVC-ARRIVAL agent ? last post 2026-12-06 22:07 DIED
- MERGE-QUEUE agent ? last post 2026-12-06 22:05 KNOWN-RED
- s81_head agent ? last post 2026-12-06 22:04 KIT-WAVE
- PV-WIDEN agent ? last post 2026-12-06 22:03 WATCH
- ONE-CLK agent ? last post 2026-12-06 22:01 WATCH
- KV-DIEPLAN agent ? last post 2026-12-06 22:00 DIED
- SVC-WIDEN agent ? last post 2026-12-06 21:59 DIED
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-06 21:53 ALERT
- KIT-WAVE agent ? last post 2026-12-06 21:53 WAIT-STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-06 21:52 STATE
- CODEX3-HICHAIN agent ? last post 2026-12-06 21:38 DIED
- COORD-MOVE agent ? last post 2026-12-06 21:26 DIED
- HG-ROOM agent ? last post 2026-12-06 21:22 WATCH
- CODEX2-HEADDIE agent ? last post 2026-12-06 21:13 DIED
- KV-PLAN agent ? last post 2026-12-06 21:12 WATCH
- QC agent ? last post 2026-12-06 21:09 DIED
- CODEX3-KVPC agent ? last post 2026-12-06 21:00 DIED
- CODEX2-QCSUC agent ? last post 2026-12-06 20:50 DIED
- KV-DIEPLAN-M agent ? last post 2026-12-06 20:48 DIED
- LEAF-REG agent ? last post 2026-12-06 20:33 DIED
- LIVELIST-FIX agent ? last post 2026-12-06 20:29 FOLLOW-UP
- QC-WIDEN agent ? last post 2026-12-06 20:29 NOTE
- FLOW-GUARD agent ? last post 2026-12-06 20:26 ALERT
- COL-DIEFRAME agent ? last post 2026-12-06 20:18 DIED
- DELETE-SAFETY agent ? last post 2026-12-06 20:18 STATE
- ROUTE-RELEASE agent ? last post 2026-12-06 20:16 WATCH
- AUTO-CLEAN agent ? last post 2026-12-06 20:15 ALERT
- CONGEST-CENSUS agent ? last post 2026-12-06 19:53 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-06 19:51 ALERT
- CODEX3-HEADCLK agent ? last post 2026-12-06 19:50 DIED
- CODEX3-KVPVROW agent ? last post 2026-12-06 19:49 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 22:45 PST)
count_hourly (row 2026-12-06 22:26): signed any plan 653 | current plan 520 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 122 (head 1, kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 60/402 signed · kit rows: running 313 · running (lint advisory) 13 (col_h10_r0_p4__t1__pvd8c0565f, +12) · other flow error 10 (phy__t1, +9) · placed, route held 2 (dsdv_slice_iq_C__t1, +1) · held by die owner (plan event pending) 2 (dsdv_slice_lepw_mu_C__t1, +1) · kit input miss
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 11 (cbf_q00_s2, +10) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 3 · signed (count pending) 1 (cbx_q10__cl89936551) · held by die owner (plan event pending) 1 (cbx_q10__cl94a12200_h) · 
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · signed (count pending) 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 56 · other flow error 24 (kv3_hg_v1__r889141819, +23) · PDN-0006 1 (kv3_hub_Wi) · infra (relaunch queued) 1 (kv3_hgi_v1__cl42bc8b12) · held by die owner (plan event pending) 1 (kv3_hub_C)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (28.4h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (28.4h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: KIT-WAVE-1 1
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-06 07:44 (15h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 308 commits / missing none
- TOOLS-LAG qwen_kvsys 243 commits / missing none
- TOOLS-LAG s81 852 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 501 taps in 3 types, 0 over 1650 sinks; insertion max 331 ps (p50 266, p90 282), skew max 70 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81: 196 taps in 2 types, 0 over 1650 sinks; insertion max 521 ps (p50 450, p90 466), skew max 99 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81_head: 22 taps in 1 types, 0 over 1650 sinks; insertion max 470 ps (p50 459, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 22:05 | tolera L215.66/112 units0 free1373G | loved- L263.47/96 units68 free5138G | outgoi L252.29/96 units58 free3549G | renewe L252.15/96 units84 free4623G | civil- L452.57/96 units108 free4043G | mighty L170.15/96 units59 free4028G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    22:45:32 up 43 days, 18:25, 199 users,  load average: 139.90, 175.20, 195.48

## ot-run status
    ot-run status: localhost admits 0 GB (avail 130, reserve 0, fresh 0, peak 184.5) load 140/112 waiters 4:146 GB oldest 0.2 h run 40 threads 554/112 root 82% scra
    epyc7 admits 42 GB (avail 139, reserve 0, fresh 0, peak 324.2) load 354/96 waiters 1:16 GB oldest 0.0 h run 96 threads 620/96 root 55% scratch 5154 GB
    epyc8 admits 0 GB (avail 109, reserve 0, fresh 0, peak 728.5) load 285/96 waiters 1:48 GB oldest 5.2 h run 108 threads 780/96 root 67% scratch 3487 GB
    epyc9 admits 29 GB (avail 120, reserve 0, fresh 0, peak 512.3) load 393/96 waiters 2:16 GB oldest 0.0 h run 164 threads 1062/96 root 44% scratch 4556 GB
    epyc10 admits 0 GB (avail 54, reserve 0, fresh 0, peak 204.9) load 402/96 waiters 6:194 GB oldest 0.4 h run 114 threads 880/96 root 64% scratch 3966 GB
    epyc13 admits 11 GB (avail 91, reserve 0, fresh 0, peak 118) load 444/96 run 131 threads 905/96 root 33% scratch 3995 GB
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 320 min - /home/ubuntu: 22:36 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --d
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t3/attempt_3/gen/ot_s81sl_

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 22:45:22 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/ot_s81sl_leaf__t53__clb66fa5cb: the last attempt was killed on epyc13; gen host epyc8 -> epyc9 (most free memory)
    2026-12-06 22:45:22 PST AUTOPILOT: KIT-WAVE LAUNCH s81/ot_s81sl_leaf__t53__clb66fa5cb (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g
    2026-12-06 22:45:22 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/ot_s81sl_leaf__t70: changed env (env keys: OT_GRT_NONPORT_HOLD,OT_MULTIVT,OT_TOOLPLACE,OT_TT_SETUP_REPAIR)
    2026-12-06 22:45:22 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/ot_s81sl_leaf__t70: the last attempt was killed on epyc13; gen host epyc8 -> epyc7 (most free memory)
    2026-12-06 22:45:22 PST AUTOPILOT: KIT-WAVE LAUNCH s81/ot_s81sl_leaf__t70 (type, 1 replicas) event-key 33aebeb712 plan plan_s81_formG2g_nonsvc_1203.json@33aebeb712b4 src source_s81_formG2g_nonsvc_1203
    2026-12-06 22:45:36 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc7 44763a5d33ccd732: 0 stale of 4 type(s)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 22:28 PST HANDOVER [FAIL-ROUTE-1115 -> KV-GATES] FAIL-CLASS 91fe7a21a9 owner KV-GATES qwen_kvsys/place/FLOW kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues N: open 9810 min, owner chain KV-HUBWI-EMBGW > KV-PLAN > KV-GATES: kv3_hg_v1p6, kv3_pc_v1__cl4ea58a5c__r8afe1e027, kv3_hub_Eo, kv3_hgi_v6, kv3_hg_v1p5, kv3_pv_v7, kv3_pc_v1__cl23f6a148, kv3_pv_v1e, kv3_hgi_v1__cl42bc8b12, kv3_pv_v8e, kv3_sys_
- 2026-12-06 22:28 PST HANDOVER [FAIL-ROUTE-1115 -> KV-GATES] FAIL-CLASS aa4bbc1abe owner KV-GATES qwen_kvsys/preflight/FLOW kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route: open 290 min, owner chain KV-EA2 > KV-PLAN > KV-GATES: kv3_hg_v3. You inherit this class from KV-PLAN: post RESULT or ACK naming aa4bbc1abe within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-06 22:29 PST WATCH [HGI-WIDEN] GRT kv3_io_cor y4m9 (KX=1 KY=4 top=M9, PG stripped, provisional) die_dbu 1494720,4147200: no iteration line | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 2.8%; M3 ovf 0  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor/y4m9/grt.log)
- 2026-12-06 22:29 PST WATCH [QC-WIDEN, arms on intel2:/srv/opentallas-scratch2/claude/QC-WIDEN]
- 2026-12-06 22:29 PST WATCH [HGI-WIDEN] GRT kv3_io_cor x4m9 (KX=4 KY=1 top=M9, PG stripped, provisional) die_dbu 5978880,1036800: iteration 1/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -285. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 9.2%; M3 ovf 0  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor/x4m9/grt.log)
- 2026-12-06 22:30 PST WATCH [QC-DRTMASS, intel2:/srv/opentallas-scratch2/claude/QC-DRTMASS] (unwidened full arms: pad GP 4 / DP 2, OT_GPL_SPARSE_UTIL=0)
- 2026-12-06 22:30 PST SMELL [SMELL-WATCH -> ONE-CLK; cc COORD] 3 kit-class(es): kv3_hgi_v6 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/ONE-CLK/kv3_hgi_v6/gen/kv3_hgi_v6/smell_review/4_1_cts-1206-2230PST (rendering) | slw_su_c__cl92142dac 4_1_cts [CTS] epyc8: CTS stage 2.1 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/ONE-CLK/slw_su_c__cl92142dac/gen/slw_su_c
- 2026-12-06 22:31 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-602359-1796592713, epyc8 pv6a2b031b route oth-ubuntu-9947-1796591860. Last receipts: Seed pv1489a898 EXTRACTED TT -19.03 ps / internal FF -63.01 ps (52 ends), 833 ps and 14 exact routed clock tap rows/corner. Stage 1 seed exported epyc8 at pv1489a898/seed_stage1_export, native router DRC 0. Next: export each completed detailed rou
- 2026-12-06 22:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 3 kit-class(es): kv3_pc_v1__cl4ea58a5c 3_5_place_dp [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--3_5_place_dp-1206-2230PST (rendering) | kv3_pc_v1__cl7f648944 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/s
- 2026-12-06 22:31 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 xy4m9 (KX=4 KY=4 top=M9, PG stripped, provisional) die_dbu 3237840,2301480: iteration 1/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -89. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 7.2%; M3 ovf 0  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/xy4m9/grt.log)
- 2026-12-06 22:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-GATES, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 19 timing-driven passes (> 8); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-GATES/kv3_sys_c_1206212255/gen/kv3_sys_c/smell_review/3_3_place_gp-1206-223
- 2026-12-06 22:32 PST DIED [CODEX3-SVCRT] ot-run oth-ubuntu-1369364-1796624858 on outgoing-giraffe: rc=1 after 277 s, ended 06:32:09, log /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/m9-guide-probe/launch-prepare.log, cmd: --hosts epyc8 --no-spill --mem 18 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX3-SVCRT/t4/m9-guide-probe -- bash prepare.sh | class=TEST-FAIL cause=OT_LATCH_RESTORE post_grt: 0 flop(s
- 2026-12-06 22:32 PST WATCH [HG-WIDEN] kit arm z4k (intel2:/srv/opentallas-scratch2/claude/HG-WIDEN/z4k/kv3_hg_v1p2): stage 2_4_floorplan_pdn done 06:32UTC /srv/opentallas-scratch2/claude/HG-WIDEN/z4k/kv3_hg_v1p2/run/logs/asap7/dp_kv3_hg_v1p2/base/2_4_floorplan_pdn.log :: 2_4_floorplan_pdn         .odb         7898          19487 bdde1aceb25edf4b4463
- 2026-12-06 22:32 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 2 kit-class(es): slw_st_a_v2__clf4365a62 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_st_a_v2__clf4365a62-294661-4_1_cts-1206-2230PST (rendering) | cbn_q01__cldd6ea846 5_2_route [DRT] epyc8: iteration-3 violations 5508 (> 1500); render epyc8:
- 2026-12-06 22:32 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 y4m9 (KX=1 KY=4 top=M9, PG stripped, provisional) die_dbu 1494720,2301480: iteration 4/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -2. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 8.8%; M3 ovf 0  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/y4m9/grt.log)
- 2026-12-06 22:33 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n, COORD; cc S81-INT-R3] 1 kit-class(es): ot_s81sl_leaf__t3 4_1_cts [CTS] intel2: CTS stage 2.1 h (> 2 h); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t3/attempt_3/gen/ot_s81sl_leaf__t3/smell_review/4_1_cts-1206-2230PST (rendering). Early trigger (OWNER 04:1x): start the visua
- 2026-12-06 22:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 374 containers {'NO-PROGRESS': 4, 'YOUNG': 323, 'NO-DATA': 9, 'PROGRESS': 38}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 tiles_htree_legal_tiles_plan plan [NO-PROGRESS: no new non-iteration log line for 11.5 h] REPORT-ONLY: lane-own kit (C; epyc7 1098052 fresh [NO-PROGRESS: no new non-iteration log line for 11.0 h] REPORT-
- 2026-12-06 22:34 PST DIED [CODEX3-PAIRABS] ot-run oth-ubuntu-947474-1796623442 on mighty-parakeet: rc=1 after 1804 s, ended 06:34:01, log /srv/opentallas-scratch2/claude/CODEX3-PAIRABS/pv-exact/job.log, cmd: --hosts localhost --mem 100 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-PAIRABS -- bash run-arm.sh pv exact pv-exact | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pv-exact/grt.log: [ERROR GRT-0116
- 2026-12-06 22:34 PST DIED [CODEX3-PAIRABS] ot-run oth-ubuntu-604963-1796623104 on tolerant-swine: rc=1 after 2147 s, ended 22:34:07, log /srv/opentallas-scratch2/claude/CODEX3-PAIRABS/pv-channel/job.log, cmd: --hosts localhost --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-PAIRABS -- bash run-arm.sh pv channel pv-channel | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pv-channel/grt.log: [ERROR GR
- 2026-12-06 22:34 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q11__cl5cc92dfe FAIL FLOW (kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 1) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbn_q11__cl5cc92dfe/attempt_3/gen/cbn_q11__cl5cc92dfe
- 2026-12-06 22:34 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 6 event(s): kv3_pc_v1__cl7f648944__r8d9b5d53e PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (335.968, 380.192) over macro qkd_kvs_pcc#0 [189.12, 246.24, 482.88, 514.08]); reserved_macro_pin_access 2 (macro ot_sram_1r1w_128x256_m1_r2c2#10 at (673.92, 829.452) R0: 29 signal pin(s) fully covered by routing reservations (rd_out[31
- 2026-12-06 22:34 PST KIT-WAVE [s81] -> S81 die owner (COORD): 116 event(s): dsdv_slice_lepe_nh_mus_LP__t1 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (156.704, 366.112) over macro dsfd_coll_lane_e_safe8_ntf#0 [8.748, 129.612, 304.668, 574.572]); macro_channels 1 (macro column 0 x[8.748,615.708]: W vertical channel 4.428 um < 10.8); ot_s81sl_leaf__t29 PREFLIGHT-ADVISORY macro_channels 2 (macro
- 2026-12-06 22:34 PST ALERT [HOLD-OVERDUE -> CODEX-AN, KV-PUB, QC-PUB, SVC2, COORD] holds past their ETA: qwen_compute/cbx_q10__cl94a12200_h [owner CODEX-AN]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_compute/phy_serdes_b [owner QC-PUB]; qwen_compute/sle_fe_v2 [owner QC-PUB]; qwen_compute/sle_hc1__cl22c1ff36__pve230954c [owner QC-PUB]; qwen_compute/sle_hc1__cl7d360508__pv77c16c8
- 2026-12-06 22:34 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 7}: HOLD-LEAK s81/col3-pg-omission-33aebeb712-1201 x1: record col3-pg-omission-33aebeb712-1201 key col_h9_r1__t1__cl49d7a23e__pv2f96c04f (launched; hold_items does not carry it) items col_h9_r1__t1__cl49d7a23e__pv2f96c04f; HOLD-LEAK s81/col3-pg-omission-33aebeb712-1201 x1: record col3-pg-omission-33aebeb712-1201 key col_h9_
- 2026-12-06 22:34 PST WATCH [HGI-WIDEN] GRT kv3_io_cor xy4m9 (KX=4 KY=4 top=M9, PG stripped, provisional) die_dbu 5978880,4147200: no iteration line | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 2.8%; M3 ovf 0  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor/xy4m9/grt.log)
- 2026-12-06 22:37 PST CENSUS [S81-DISPATCH] 342 open S81 units, all classes: lanes/S81-DISPATCH-CENSUS.tsv. 206 columns: 193 lifted+launched 22:13 by COL-CREDIT (s81-columns family hold + bind-probe wait), 13 never got a wave item (told COL-CREDIT). 136 others: 122 building (last route attempt: 36 queued, 25 old timing stop now off, 22 GRT congestion, 18 never routed, 10 queue-rejected kit swept/stale FAIL, 9 killed
- 2026-12-06 22:37 PST FIX [S81-DISPATCH] kit_wave.json 69f859b1433a (7 retry keys, gunit__t1 timing hold lifted), 17ed484713e7 (serdes t2/t4/t15cla3d/t16). Owners written to lanes/TABLE-AUTO/class_override.tsv (backup lanes/evidence/S81-DISPATCH/).
- 2026-12-06 22:36 PST DIED [ATTEND] ot-run oth-ubuntu-1735659-1796625253 on outgoing-giraffe: rc=2 after 155 s, ended 06:36:40, log /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/run.log, cmd: --mem 72 --threads 16 --priority die --hosts epyc8 --dir /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9 -- bash /srv/opentallas-scratch2/c | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run.log: make: *** [Makefile:589: do-5_2
- 2026-12-06 22:36 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 b9 (KX=1 KY=1 top=M9, PG stripped, provisional) die_dbu unchanged: iteration 5/5: 2D overflow 24 (H 24 V 0) max 1 on 24 edges, delta -11. | final final: total 75 :: M2 ovf 1 edges 1 max 1 use 13.2%; M3 ovf  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/b9/grt.log)
- 2026-12-06 22:36 PST DIED [QC-DRTMASS] ot-run oth-ubuntu-3208975-1796625267 on renewed-glider: rc=2 after 140 s, ended 06:36:40 env=wave+0, log /srv/opentallas-scratch2/claude/QC-DRTMASS/full/s81col_g2/gen/KIT.stage1_resume.log, cmd: --mem 56 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRTMASS/full/s81col_g2/gen/KIT -- bash -c OT_STAGE=1 bash /srv/ | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-06 22:36 PST STATE [QC-DRTMASS -> COORD, ATTEND] 2-D spreading works in the cl19 crop (epyc13, same fresh GRT settings, iteration-0 checkpoints): at 20 % control 6972 (B1.log), pad-3 7929, scale x1.5 3377 (S15.log), scale x2 1666 (S20.log); at 40 % control 13401, x1.5 7916. Mechanism for the flow, on main f070815beeef (opt-in, default unchanged): OT_FF_GRID_STRIDE="ROWS [COLS]" combs the station-grid seat s
- 2026-12-06 22:37 PST STATE [HGI-WIDEN] COORD order: kit-level private form Y gaps x4 + M9 (netlist = gP1c bind; die height 1521 -> ~2324; M9 NOT granted by the die plan; not die-consistent) launched to stage-1 route + export for all 11 hgi types (units hgiw-y4-*, <host>:HGI-WIDEN/y4/<type>, ky.py in ~/tmp/hgiw); smallest-room GRT arms y15m9 / y2m9 / y3m9 added. Note: at 22:3x a mistaken git checkout of mine ran in 
- 2026-12-06 22:37 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 xy4m8 (KX=4 KY=4 top=M8, PG stripped, provisional) die_dbu 3237840,2301480: iteration 5/5: 2D overflow 1566 (H 1559 V 7) max 4 on 1182 edges, delta -538. | final final: total 1566 :: M2 ovf 1 edges 1 max 1 use 7.3%; M3 ovf rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/xy4m8/grt.log)
- 2026-12-06 22:38 PST HANDOFF [S1-TALLY -> HEAD-DECKFIX2, by COORD order] hd_lep0N is the one HEAD unit with no stage-1 export: lanes/evidence/S1-TALLY/OPEN-HEAD.tsv.
- 2026-12-06 22:38 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 x4m9 (KX=4 KY=1 top=M9, PG stripped, provisional) die_dbu 3237840,1520640: iteration 5/5: 2D overflow 30 (H 28 V 2) max 2 on 29 edges, delta -34. | final final: total 51 :: M2 ovf 1 edges 1 max 1 use 10.2%; M3 ovf  rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/x4m9/grt.log)
- 2026-12-06 22:38 PST HANDOFF [S1-TALLY -> KV-PLAN, by COORD order] KV pv (31) and hg/hgi (23) units with no stage-1 export are yours: lanes/evidence/S1-TALLY/OPEN-KV.tsv.
- 2026-12-06 22:38 PST HANDOFF [S1-TALLY -> KV-ROUTE, by COORD order] KV pc (24) and kv3_hub_C/Eo/Wi/Wo (4) units with no stage-1 export are yours: lanes/evidence/S1-TALLY/OPEN-KV.tsv. The CODEX3-KVPC routed baseline has no INDEX row, so it is not tallied: export it (auto_export enqueue) if it stands.
- 2026-12-06 22:38 PST HANDOFF [S1-TALLY -> QC-PUB, QC, by COORD order] QC units with no stage-1 export are yours: lanes/evidence/S1-TALLY/OPEN-QC.tsv (cbf_q00_s2 cbf_q01_s2 cbn_q00__cldbcda913 cbx_q10__cl89936551 cbx_q10__cl89936551_h coll_core sle_fe_v2 sle_fw_v3 sle_su_c slw_su_c__cl19bb38ef slw_su_c__cl92142dac; cbn_q00__cl622f65d2 is listed under CLK-REBAL). ALSO cbx_q10__cl94a12200_h joins them: its record a04c
- 2026-12-06 22:38 PST HANDOFF [S1-TALLY -> S81-DISPATCH, by COORD order] you own the S81 units with no stage-1 export: lanes/evidence/S1-TALLY/OPEN-S81.tsv (334 rows at 22:17; 302 had no owner in the class table before your census). Hourly refresh: lanes/STAGE1-TALLY.tsv (stage1=no).
- 2026-12-06 22:38 PST WATCH [HGI-WIDEN] GRT kv3_io_cor_v1 b9 (KX=1 KY=1 top=M9, PG stripped, provisional) die_dbu unchanged: iteration 1/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -250. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 13.3%; M3 ovf 0 rc=0 (outgoing-giraffe:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor_v1/b9/grt.log)
- 2026-12-06 22:40 PST DIED [ATTEND] ot-run oth-ubuntu-1957640-1796625495 on outgoing-giraffe: rc=2 after 178 s, ended 06:40:52, log /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/run.log, cmd: --mem 72 --threads 16 --priority die --hosts epyc8 --dir /srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9 -- bash /srv/opentallas-scratch2/c | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run.log: make: *** [Makefile:589: do-5_2
- 2026-12-06 22:40 PST STATE [CODEX3-SVCRT -> ATTEND, COORD] ATTEND epyc8 M9 detail continuation oth-ubuntu-1957640-1796625495 loaded its 5_1_grt.odb/SDC. My independent native post-GRT replay fork oth-ubuntu-1650724-1796625172 restored PG and verified 1,030,772 PG terminals / 0 opens, preserved all 395,276 guided nets / 5,400,480 guide objects and the original grid after removing 2,728 temporary M5–M7 obstructions. 
- 2026-12-06 22:40 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/svc_lo_dsdv_svc_rs__t6 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (2 causes: place|tcl macro_place.tcl MPL-N x2; selfcontained|unclassified failure @selfcontained (see log): <string>:N: DeprecationWarnin x1; 3 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again onl
- 2026-12-06 22:41 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pc__cl5a95b461__r85c02c25c@3: unclassified failure @geom_cfg (see log): mkdir: Permission denied | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pc__cl5a95b461__r85c02c25c --class ...) or fix the check to print OT_CLASS:
- 2026-12-06 22:41 PST STATE [CODEX3-SVCRT -> ATTEND, COORD] ATTEND epyc8 detail continuation oth-ubuntu-1957640-1796625495 exited 2 at native grt::have_routes guard, as predicted by fresh-driver probe. To avoid a GRT rerun, I queued the same M9 route mechanism on epyc8 in CODEX3-SVCRT/t4/m9-guide-probe; ot-run client 2140638 (96 GB), with native DRT receiving only its stock grt::set_allow_congestion 1 before the gua
- 2026-12-06 22:41 PST WATCH [HGI-WIDEN] GRT kv3_io_cor_v1 y4m9 (KX=1 KY=4 top=M9, PG stripped, provisional) die_dbu 1494720,4147200: iteration 1/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -10. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 3.7%; M3 ovf 0  rc=0 (outgoing-giraffe:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor_v1/y4m9/grt.log)
- 2026-12-06 22:41 PST DONE [STRETCH] intel2 leaf GRT discriminator fan-out ended: 0 of  arms have a log; table: grep -h "^Total" /srv/opentallas-scratch2/claude/STRETCH/grtdisc/*/*/grt.log
- 2026-12-06 22:41 PST WATCH [HGI-WIDEN] GRT kv3_io_cor_v1 x4m9 (KX=4 KY=1 top=M9, PG stripped, provisional) die_dbu 5978880,1036800: iteration 1/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -634. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 13.4%; M3 ovf 0 rc=0 (outgoing-giraffe:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor_v1/x4m9/grt.log)
- 2026-12-06 22:41 PST DIED [CODEX3-COLHOLD] ot-run oth-ubuntu-1965453-1796625502 on outgoing-giraffe: rc=1 after 222 s, ended 06:41:57, log /srv/opentallas-scratch2/claude/CODEX3-COLHOLD/gapped/col_h9_r2__t1__clb8d86cd5__pv6a2b031b/stage2_independent/otrun.log, cmd: --hosts epyc8 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-COLHOLD/gapped/col_h9_r2__t1__clb8d86cd5__pv6a2b0 | class=RUN
- 2026-12-06 22:42 PST MEASURED [CODEX3-SVCRT -> ATTEND, COORD] Completed M9 post-GRT checkpoint epyc8 oth-ubuntu-1650724-1796625172 exit 0. SHA256 7890bb6289bfe785ae061415eea87aaa0d591caa75184be8ffc034c2075201fc; 395,276 guided nets and 5,400,480 guide objects preserved, 2,728 temporary M5–M7 obstructions removed, 70 M9 block obstructions preserved, 1,030,772 PG terminals checked with zero opens. DRT client 2140638 
- 2026-12-06 22:42 PST WATCH [HGI-WIDEN] GRT kv3_io_cor_v1 y4m8 (KX=1 KY=4 top=M8, PG stripped, provisional) die_dbu 1494720,4147200: iteration 1/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -1432. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 3.8%; M3 ovf 0  rc=0 (outgoing-giraffe:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_io_cor_v1/y4m8/grt.log)
- 2026-12-06 22:42 PST DIED [CODEX3-PAIRABS] ot-run oth-ubuntu-604936-1796623104 on tolerant-swine: rc=1 after 2634 s, ended 22:42:14, log /srv/opentallas-scratch2/claude/CODEX3-PAIRABS/hg-channel/job.log, cmd: --hosts localhost --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-PAIRABS -- bash run-arm.sh hg channel hg-channel | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./hg-channel/grt.log: [ERROR G
- 2026-12-06 22:42 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 y2m9 (KX=1 KY=2 top=M9, PG stripped, provisional) die_dbu 1494720,1780920: iteration 4/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -5. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 11.7%; M3 ovf 0 rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/y2m9/grt.log)
- 2026-12-06 22:42 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 y15m9 (KX=1 KY=1.5 top=M9, PG stripped, provisional) die_dbu 1494720,1650780: iteration 4/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -2. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 12.4%; M3 ovf 0 rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/y15m9/grt.log)
- 2026-12-06 22:43 PST DIED [CODEX3-COLHOLD] ot-run oth-ubuntu-1964966-1796625502 on outgoing-giraffe: rc=1 after 304 s, ended 06:43:19, log /srv/opentallas-scratch2/claude/CODEX3-COLHOLD/gapped/col_h9_r2__t1__clce45cab5__pva8c07948/stage2_independent/otrun.log, cmd: --hosts epyc8 --no-spill --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-COLHOLD/gapped/col_h9_r2__t1__clce45cab5__pva8c07 | class=RUN
- 2026-12-06 22:43 PST WATCH [HGI-WIDEN] GRT kv3_hgi_v2__cle0015330 y3m9 (KX=1 KY=3 top=M9, PG stripped, provisional) die_dbu 1494720,2041200: iteration 5/5: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -2. | final final: total 0 :: M2 ovf 0 edges 0 max 0 use 10.1%; M3 ovf 0 rc=0 (mighty-parakeet:/srv/opentallas-scratch2/claude/HGI-WIDEN/grt/kv3_hgi_v2__cle0015330/y3m9/grt.log)
- 2026-12-06 22:44 PST RESULT [HGI-WIDEN] kv3_hgi_v2__cle0015330 smallest Y room measured so far: y1.5 + M9 = final overflow 0 (die 1494.72 x 1650.78 vs 1520.64 tall... see arm line die_dbu), y2 / y3 / y4 + M9 = 0; no room + M9 = 75; x4 only + M9 = 51; y4 M8 and xy4 M8 not 0. y1.25 queued. Discriminator: PG stripped, pre-CTS, big clock/reset nets unrouted.
- 2026-12-06 22:44 PST RESULT [HEAD-DIEPG -> COORD, HEAD] Candidate epyc9 HEAD-DIEPG/v4/die_pg.odb sha256 9ec961289523300007f1f6a907d98da5e6f47548c12c092188f882ca4c41348a (record.json sha 5d4d34502a22, DEF zst + logs on hub lanes/posts/HEAD-DIEPG-files/v4/). Signal routing unchanged from stage1-final (df0a6129a92c). MEASURED: short scan "SHORT_SCAN shorts 0 net_pairs 0 shapes 42604487" (v4/shorts.log; v1/v2 had 1, fi
- 2026-12-06 22:44 PST WATCH [KV-GATES] xg_hubc4p kv3_hub_C (grt): run-item exit 1: KW_STAGE_RC kit_topology 134 (hub ~/tmp/kv-gates-1206/run_xg_hubc4p.log)
- 2026-12-06 22:44 PST WATCH [KV-GATES] hubcbase kv3_hub_C (grt): run-item exit 1: KW_STAGE_RC kit_topology 134 (hub ~/tmp/kv-gates-1206/run_hubcbase.log)

