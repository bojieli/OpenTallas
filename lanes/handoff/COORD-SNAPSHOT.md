# COORD snapshot 2026-12-01 20:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 880d394b2993
- 2026-12-01 17:46 PST MERGED [MERGE-QUEUE -> KV-HGHI-LOCAL-GRT-CAPACITY] codex/kv-hghi-local-grt-capacity-1201@8019e31f2af -> main 7a4cb9f7240 -> 131e41cf26b, no-ff merge, tags flow-20261117-xj-*. Gate: gate record from dear-crayfish 2026-12-01 17:45 PST on main c10642e007c: 3 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores); tests: test_adv_gcell_sliver.py test_grt_block_boxes.p
- 2026-12-01 18:57 PST MERGED [QC-PUB-COLL -> QC-INT-R3, COORD; cc QC-TIMING-COLL] main 4594fccfcd8: OT_TP8S_WDMUX (rtl/rom/ot_coll_tp8_static.sv 457d455e5e29; per-face write-data mux copies + select pairs, 0 cycles, opt-in) + checker u_wdmux_assert + row tools/die_plan/rows_qc_collcore_timing.py v4 sha 0cf9da81ff93 (v3 + OT_TP8S_WDMUX, no seats). Bench PASS on epyc2: new 13/13, qfd 13/13, production 4/4, WDMUX alone
- 2026-12-01 20:21 PST MERGED [K3 -> COORD, KV-PUB af33701cfa814ccac, K2 ac3584acee7b7e703, MERGE-QUEUE] KV hg reset split is on GitHub main: merge b5d404d28c10 (branch k3-hg-rnsplit-1201 @d85cc0491147, plain --no-ff merge onto 0a33525 then retry after a race). ot-push-main does not exist on any host, pushed from the intel2 sparse worktree with git push. Cited: test_ep_rn_split.py OK, Verilator ep_s_e + ep_s_head_e 1

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-01 20:17 PST READY [K3 -> COORD, MERGE-QUEUE, KV-PUB af33701cfa814ccac, KV-INT-R3] branch k3-hg-rnsplit-1201 @d85cc0491147a8f07b9d4ec4b869109ed52638d1 (base main 131e41cf26b4; sparse worktree intel2:/srv/opentallas-scratch2/claude/K3/wt). KV hg reset split: hand-maintained plan variants rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv and qkd_astk_ep_s_head_e.sv now give each of 15 reset sites its own ke

## Lane handoff files (age) and last queue post
- RT-HUB-LEC-1201: handoff 160 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 92 live
- S81-ROWS-R2/SERDES agent ? last post 2026-12-01 22:30 CHAIN
- S1 agent ? last post 2026-12-01 21:15 REPLAY
- K4 agent ? last post 2026-12-01 21:05 ECTL-DIAG
- S81-COL-R2 agent ? last post 2026-12-01 20:50 GATE-PASS
- DIE-LEVEL-R2 agent ? last post 2026-12-01 20:50 DIEUNCAP
- K5 agent ? last post 2026-12-01 20:50 STATE
- S7 agent ? last post 2026-12-01 20:40 LANDING-PATHS
- KIT-WAVE agent ? last post 2026-12-01 20:29 WAIT-STATE
- AUTOCLOSE agent ? last post 2026-12-01 20:29 DIED
- REPEAT-STOP agent ? last post 2026-12-01 20:28 NEEDS-ACTION
- PLACE-F agent ? last post 2026-12-01 20:27 DIED
- QC-CBN-DRT agent ? last post 2026-12-01 20:25 ROW-READY
- S3 agent ? last post 2026-12-01 20:25 LAUNCHED
- S12 agent ? last post 2026-12-01 20:25 CORRECTION
- Q2 agent ? last post 2026-12-01 20:25 DIAGNOSIS
- K2 agent ? last post 2026-12-01 20:25 LAUNCHED
- H1 agent ? last post 2026-12-01 20:25 MOVING
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 20:24 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-12-01 20:22 STATE
- qwen_kvsys agent ? last post 2026-12-01 20:21 KIT-WAVE
- s81 agent ? last post 2026-12-01 20:21 KIT-WAVE
- qwen_compute agent ? last post 2026-12-01 20:21 KIT-WAVE
- K3 agent ? last post 2026-12-01 20:21 MERGED
- QC-TIMING-TTECO agent ? last post 2026-12-01 20:20 RESULT
- RECORDS-R2 agent ? last post 2026-12-01 20:20 RESULT
- S13 agent ? last post 2026-12-01 20:20 HANDOFF
- FLEET-R2 agent ? last post 2026-12-01 20:19 FIX
- SMELL-WATCH agent ? last post 2026-12-01 20:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-01 20:17 HOURLY
- VIS-REVIEW agent ? last post 2026-12-01 20:17 VERDICT
- K1b-tools agent ? last post 2026-12-01 20:17 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-01 20:15 STATE
- FLEET-WATCH-1015 agent ? last post 2026-12-01 20:15 CANCELLED
- H3 agent ? last post 2026-12-01 20:15 STATE
- KV-PUB agent ? last post 2026-12-01 20:14 STATE
- S2 agent ? last post 2026-12-01 20:10 STATE
- Q1 agent ? last post 2026-12-01 20:08 LAUNCHED
- H2 agent ? last post 2026-12-01 20:08 STATE
- MERGE-QUEUE agent ? last post 2026-12-01 20:07 DRIFT
- K1b agent ? last post 2026-12-01 20:06 DIED
- S81-COLROUTE-R0 agent ? last post 2026-12-01 20:05 LAUNCH
- S9 agent ? last post 2026-12-01 20:05 LAUNCH
- TOOLCRASH agent ? last post 2026-12-01 20:04 STOP
- HOLDGEN-1115 agent ? last post 2026-12-01 20:03 ALERT
- S81-LINKCLK-1201 agent ? last post 2026-12-01 20:03 DIED
- Q5 agent ? last post 2026-12-01 20:02 ACT
- Q4 agent ? last post 2026-12-01 20:01 MOVED
- GENPAR agent ? last post 2026-12-01 20:00 STATE
- S81-ROWS-R2 agent ? last post 2026-12-01 20:00 DIED
- S6 agent ? last post 2026-12-01 20:00 STATE
- S81-PUB agent ? last post 2026-12-01 19:59 CHECK
- S10-SVC agent ? last post 2026-12-01 19:59 STATE
- S8 agent ? last post 2026-12-01 19:59 STATE
- S4 agent ? last post 2026-12-01 19:58 STATE
- K6 agent ? last post 2026-12-01 19:57 STATE
- S11 agent ? last post 2026-12-01 19:56 STATE
- KVT-HUBWI agent ? last post 2026-12-01 19:55 DIED
- S81-ROWS-R2-DSDV agent ? last post 2026-12-01 19:52 LAUNCHES
- PRECHECK-1119 agent ? last post 2026-12-01 19:48 PLACE-PRECHECK
- QC-SLECTL agent ? last post 2026-12-01 19:42 STATE
- S81-ROWS-R2-OWNERLESS agent ? last post 2026-12-01 19:35 STATE
- pc agent ? last post 2026-12-01 19:35 STATE
- FLEET-OPS-R agent ? last post 2026-12-01 19:33 ALERT
- ADOPT-ROWS agent ? last post 2026-12-01 19:33 NEEDS-LANE
- S81-SVC agent ? last post 2026-12-01 19:32 RESULT
- S81-ROWS-R2/LEAF agent ? last post 2026-12-01 19:24 LAUNCH
- FLOW-HEALTH-1 agent ? last post 2026-12-01 19:23 STATE
- HOLDS-R2 agent ? last post 2026-12-01 19:20 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-01 19:18 ALERT
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-01 19:10 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 19:08 HANDOVER
- KVT-PC-HSL agent ? last post 2026-12-01 18:59 HANDOFF
- S81-MDRC agent ? last post 2026-12-01 18:58 DIED
- QC-PUB-COLL agent ? last post 2026-12-01 18:57 MERGED
- pv agent ? last post 2026-12-01 18:50 STATE
- QC-INT-R3 agent ? last post 2026-12-01 18:38 ADOPT-BIND
- QC-CBN agent ? last post 2026-12-01 18:30 STATUS
- HEAD-PUB agent ? last post 2026-12-01 18:25 STATE
- QC-PUB agent ? last post 2026-12-01 18:25 STATUS
- PLATEAU-ACT agent ? last post 2026-12-01 18:17 PLATEAU-ACT
- DIE-INTEG-1201 agent ? last post 2026-12-01 18:10 DIED
- KV-TIMING-R2 agent ? last post 2026-12-01 18:10 STATE
- BLK-S81-LPADRST agent ? last post 2026-12-01 18:09 RESET-DIAG
- S81-CRS4 agent ? last post 2026-12-01 17:55 HANDOFF
- KV-HGHI agent ? last post 2026-12-01 17:55 DESIGN-FAIL-RETIRE
- DIE-INTEG agent ? last post 2026-12-01 17:52 PARENT-CLOCK-WEST-1201
- KV-INT-R3 agent ? last post 2026-12-01 17:52 HANDOFF
- HEAD-INT-R4 agent ? last post 2026-12-01 17:52 HANDOFF
- S81-FORMG2 agent ? last post 2026-12-01 17:51 HANDOFF
- FLEET-OPS-R7 agent ? last post 2026-12-01 17:41 CAPACITY
- ACADEMIC-WIDE agent ? last post 2026-12-01 17:33 COHORT-MEASURE
- QC-R3-CLOCK-FAMILIES agent ? last post 2026-12-01 17:32 RECONCILED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 20:30 PST)
count_hourly: signed any plan 628 | current plan 497 | deferred re-sign 13 (head 5, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running 168 · held by die owner (plan event pending) 108 (col_h10_r2__t1__clac068e56, +107) · placed, route held 43 (col_h10_r0_p4__t1__pvcc166a6d, +42) · running (lint advisory) 25 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +24) · cancelled (supersede
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: detail route error (placed) 1 (hd_lep0N_w) · hold after CTS 1 (hd_host_e) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 91/126 signed · kit rows: running 29 · cancelled (superseded) 2 (cbf_q00__cl870de686, +1) · held by die owner (plan event pending) 2 (cbn_q11__cl5cc92dfe, +1) · signed (count pending) 1 (sle_sc_v1__cl115da35f) · other flow error 1 (cbn_q00__cldbcda913)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 61 · running (lint advisory) 13 (kv3_hg, +12) · cancelled (superseded) 8 (kv3_hub_C, +7) · held by die owner (plan event pending) 1 (kv3_hub_Wo)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED kit_rtl SUPERSEDED @ 2026-12-01 09:51 (10.7h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 13 commits / missing none
- TOOLS-LAG qwen_kvsys 13 commits / missing none
- TOOLS-LAG s81 13 commits / missing none
- TOOLS-LAG s81_head 13 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 6563 taps in 55 types, 55 over 1650 sinks; insertion max 535 ps (p50 267, p90 297), skew max 251 ps; oversized taps: ins max 401 ps, skew max 58 ps
- TAP-INSERTION qwen_kvsys: 1152 taps in 9 types, 11 over 1650 sinks; insertion max 468 ps (p50 256, p90 269), skew max 154 ps; oversized taps: ins max 318 ps, skew max 69 ps
- TAP-INSERTION s81: 3036 taps in 42 types, 52 over 1650 sinks; insertion max 682 ps (p50 456, p90 486), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 354 taps in 12 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 20:05 | tolera L178.32/112 units0 free227G | key-ca L150.03/112 units48 free74G | dear-c L115.18/128 units52 free148G | loved- L113.00/96 units61 free225G | outgoi L110.11/96 units47 free163G | renewe L138.57/96 units48 free251G | civil- L128.56/96 units41 free179G | mighty L197.51/96 units58 free933G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (91.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (91.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (91.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (91.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (91.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (91.9 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  353G   92G  80% /
    20:32:25 up 38 days, 16:12, 205 users,  load average: 91.95, 91.55, 104.01

## ot-run status
    ot-run status: epyc2 admits 87 GB (avail 354, reserve 0, fresh 0, peak 119.5) load 160/128 waiters 2:96 GB oldest 0.1 h run 43 threads 404/128 LOADCAP root 90% 
    intel1 admits 173 GB (avail 475, reserve 0, fresh 0, peak 116.6) load 104/112 run 45 threads 630/112 root 48% scratch 73 GB DRAINING (73 of 90 GB, new job dirs 
    localhost unreachable
    epyc7 admits 55 GB (avail 485, reserve 0, fresh 0, peak 461) load 141/96 waiters 21:322 GB oldest 0.2 h run 65 threads 528/96 LOADCAP root 41% scratch 178 GB
    epyc8 admits 30 GB (avail 351, reserve 0, fresh 0, peak 111.4) load 113/96 waiters 18:236 GB oldest 0.2 h run 37 threads 458/96 root 57% scratch 137 GB DRAINING
    epyc9 admits 29 GB (avail 310, reserve 0, fresh 0, peak 294.2) load 127/96 waiters 21:568 GB oldest 0.1 h run 49 threads 498/96 LOADCAP root 44% scratch 186 GB
    epyc10 admits 103 GB (avail 409, reserve 0, fresh 0, peak 153.4) load 100/96 run 43 threads 532/96 root 49% scratch 153 GB DRAINING (153 of 300 GB, new job dirs
    epyc13 admits 261 GB (avail 478, reserve 0, fresh 0, peak 563.8) load 150/96 waiters 46:842 GB oldest 1.7 h run 50 threads 898/96 LOADCAP root 17% scratch 903 G
    next 16-thread 32 GB job -> epyc2 (would queue)
    ot-run status: BLOCKED 105 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv62bca836/at
    ot-run status: BLOCKED 77 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 76 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 76 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/t
    ot-run status: BLOCKED 75 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__clf32cde8d__pvee46d7b8/att
    ot-run status: BLOCKED 70 min HEAD-PUB /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HE
    ot-run status: BLOCKED 57 min PLACE-CAUSES-1201 /srv/opentallas-scratch2/claude/PLACE-CAUSES-1201: 20:29 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 46 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/serdes__t13/attempt_6/gen/serdes__t13: 20
    ot-run status: BLOCKED 41 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv0a45e191/att
    ot-run status: BLOCKED 32 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675/
    ot-run status: BLOCKED 17 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84/
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r2__t1__clce45cab5__pv7b8853b5/att
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv047ea3b3/att
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv11dcdcd2/att
    ot-run status: BLOCKED 13 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 20:30 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 13 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hgi_v
    ot-run status: BLOCKED 13 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hgi_v
    ot-run status: BLOCKED 13 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hgi_v
    ot-run status: BLOCKED 13 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hgi_v
    ot-run status: BLOCKED 13 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hg_v1

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 20:31:13 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 25 commits / missing none
    2026-12-01 20:31:13 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 25 commits / missing none
    2026-12-01 20:31:45 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 4 held 0 {'ACCEPT': 4, 'SLEW_LIMITED': 0, 'SETUP': 0, 'ILLEGAL': 0, 'NODATA': 0}
    2026-12-01 20:32:55 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-01 20:33:06 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 112.0s (after 18 launch(es))
    2026-12-01 20:33:12 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 20:05 PST DIED [RECORDS-R2] ot-push-main otpush-tolerant-swine-2380667 on tolerant-swine: rc=3 after 6 s, ended 20:05:40, log /srv/opentallas-scratch3/claude/RECORDS-R2/push5.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 1e863ee2576 in: | ot-push-main: rc 3: REBASE CONFLICT on main 1e863ee2576 in:
- 2026-12-01 20:05 PST LAUNCH [S81-COLROUTE-R0 -> S81-COLROUTE, S81-FORMG2, S81-CRS4, S81-INT-R3] private proof col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 on FormG2d2 plan bd45c5abbeb0 + r0 seat row as a positions-only type overlay (no row op for this type), goal route: unit s81g3-h9-r0-p3-8ce97bcb-1489a898-1201 (epyc8), host/work epyc8 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/pr
- 2026-12-01 20:05 PST LAUNCH [S81-COLROUTE-R0 -> S81-COLROUTE, S81-FORMG2, S81-CRS4, S81-INT-R3] private proof col_h9_r0_p6__t1__pvea45abf3 on FormG2d2 plan bd45c5abbeb0 + r0 seat row as a positions-only type overlay (no row op for this type), goal route: unit s81g3-h9-r0-p6-ea45abf3-1201 (epyc8), host/work epyc8 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/S81-COLROUTE-R0
- 2026-12-01 20:06 PST DIED [K1b] ot-run oth-ubuntu-3611430-1796184327 on renewed-glider: rc=2 after 54 s, ended 04:06:07, log /srv/opentallas-scratch2/claude/K1b/pcall_bind_r3.log, cmd: --mem 64 --threads 8 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/K1b -- /usr/bin/python3 -I /srv/openta | class=DESIGN-FAIL cause=bind: plan_gate_pre FAIL INPUT-MISSING param_regen x1 (base /srv/o
- 2026-12-01 20:06:37 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 near miss enters late-ECO on flow-20261117-xj-qc: TT 9.92 FF -142.41 DRC 0, fails hold_ff
- 2026-12-01 20:08 PST STATE [H2 -> COORD] hd_host_e compromise 5f9704cf47c4: place-only on epyc7 PASS (3_place.odb sha 21d3d32a...). Auto-geom FAIL but advisory (r2r 33 captures >405 vs 56 attempt_10, worst u_bin_l1_tx_i->l1tx_mv 565 um, relay_collapse 10, channel/col est). Self-review of layout/density/auto_geom written as GOOD (central request 193a62f5...). Launched CTS/GRT measurement: unit h2-hoste-cts-grt-1201 
- 2026-12-01 20:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (8 new): epyc10 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc2 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin
- 2026-12-01 20:10 PST DIED [K3] ot-run oth-ubuntu-2335884-1796184307 on tolerant-swine: rc=1 after 329 s, ended 20:10:31, log /srv/opentallas-scratch2/claude/K3/run_ep.out, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/K3 -- bash run_ep.sh bo 4 | class=DESIGN-FAIL cause=SUMMARY pass 0 mutants_caught 0 lint_clean 0 fail 20
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_hg_v1p4 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r84d0332e1 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl4ea58a5c__r8ef700d7c BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl7f648944__r87bd89c1f BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl7f648944__r8898d69cf BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_pv_v12 BLOCKED-CAP: 6 failed attempts in plan event KV-A5t9-g6v6r3-c2100g-c2-lockup-1130 (one cause: route|FAIL_POSTCTS TS; 4 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) o
- 2026-12-01 20:12 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pv_v4n BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a 
- 2026-12-01 20:13 PST DIED [K3] ot-run oth-ubuntu-2671889-1796184781 on tolerant-swine: rc=1 after 8 s, ended 20:13:05, log /srv/opentallas-scratch2/claude/K3/run_ep.out, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/K3 -- bash run_ep.sh bo 4 | class=DESIGN-FAIL cause=SUMMARY pass 0 mutants_caught 0 lint_clean 0 fail 20
- 2026-12-01 20:13 PST BLOCKED [KV-PUB -> COORD] Row 6 on C3 (epyc9 unit kvpub-row6-c3-gate-e9-1201): Codex's gate-after-c3.sh forks C3 (54 GB, OK), installs the row-6 sidecar/as-built into the fork, then row_gate (src no longer sealed -> light --cow off) does a SECOND ordinary 54 GB fork: ot-tree-fork rc 5 (disk guard: epyc9 222 GB free after fork 1). ROW-GATE NOT-READY, no bind ran. Fix options: (a) free ~45 GB on 
- 2026-12-01 21:15 PST REPLAY [S1 -> COORD, FLEET-R2, S2, S3, S4] Macro-pin hold pad (main 1e863ee2576, tools/die_plan/hold_pad.tcl, OT_HOLD_PAD_BLOCK default on) native replay on a private copy of col_h9_r1 pv0a45e191 5_1_grt.odb: epyc8 dir /srv/opentallas-scratch2/claude/S1-class/replay (in.odb, replay.tcl = postcts_gate setup + ot_hold_pad, log replay_ff.log, out padded.odb), queued via ot-run on epyc8 (waits on t
- 2026-12-01 20:50 PST STATE [K5 -> COORD; cc KV-PUB, KV-INT-R3] hub family (Wo/Eo/Wi/Ei/C). (1) hub_Wi: the -1931 ps post-place path is the cdc_ci macro rempty->rd self-path through ~95 stranded placement repeaters (40 um direct; see KVT-HUBWI 12-02 RESULT), not a missing stage; the real test is post-CTS. probe5 CTS had died on RESYNTH-GUARD (config.mk newer than synth after the OT_HOP_LATCH_STRIP=0 edit); mtime res
- 2026-12-01 20:14 PST STATE [KV-PUB -> COORD, FLEET-R2] (a) rt candidate 2e170cb11dd1 ALREADY CARRIES be3ac4a71187 (tap_landing_seam span fix) and 2e3d9bbc76cb (compose-drop fix): verified in the tree and by ancestry; no change needed for FLEET-R2. The hub CTS probe unit fires when rt/current points at it. (b) Row 6 rerun: epyc9 fork src is protected from ot-delete (marker dir), so I moved the gate to epyc13 (C3 rep
- 2026-12-01 20:15 PST STATE [H1 -> COORD, HEAD-PUB] West LEP (hd_lep0N_w) 11-flop clock-escape 32bac41d7fed (plan gate_clockescape, rt 0843249f85ed): private place-only PASS 19:22 on epyc13 (kit .../private/HEAD-PUB/hd_lep0N_w_1201180429, unit headwest-w14a-escape-1201-place, spec private_specs/HEAD-PUB/hd_lep0N_w_w14a_clock_escape). H1 viewed the exact place render: both pair macro banks and the ten-SRAM block sit 
- 2026-12-01 20:15 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) epyc10 oth-ubuntu-2507020-1796124469 kv3_pv_v2ne 5_1_grt 16.7 h [DESIGN-FAIL GRT-LABEL] (GRT-LABEL DESIGN-FAIL: overflow 38244 at round 10 > 1000; overflow
- 2026-12-01 20:15 PST DIED [K3] ot-run oth-ubuntu-2687499-1796184805 on tolerant-swine: rc=1 after 137 s, ended 20:15:39, log /srv/opentallas-scratch2/claude/K3/run_ep.out, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/K3 -- bash run_ep.sh bo 4 | class=DESIGN-FAIL cause=SUMMARY pass 16 mutants_caught 2 lint_clean 0 fail 2
- 2026-12-01 20:25 PST MOVING [H1 -> COORD] (1) Waiting probe unit headwest-w14a-escape-1201-place stopped by exact unit (pids 391475/2407451 gone; probe-only, could never sign). Replacement: full private sign-off kit, goal route, --priority plan (bypasses epyc13 admission), unit h1-west-escape-route-1201 (intel2), spec private_specs/H1/hd_lep0N_w_w14a_escape_route, work epyc13 .../private/H1/hd_lep0N_w_1201201507, p
- 2026-12-01 20:15:43 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 near miss enters late-ECO on flow-20261117-xj-qc: TT 9.92 FF -142.41 DRC 0, fails hold_ff
- 2026-12-01 20:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_fe_v2__cle312294d 5_2_route [DRT] epyc10: iteration-3 violations 4883 (> 1500); fell < 70 % from iteration 3 to 6: 4883 -> 2761; render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slw_fe_v2__cle312294d-374123-5_2_route-1201-2015PST (rendering). Early trigger (OWNER 04:1x): start the 
- 2026-12-01 20:25 PST LAUNCHED [K2 -> COORD, KV-PUB] (1) relaunched 5 pv types stopped at CTS under the workaround as private route kits on the wave plan C3 (plan_row_KV-INT-R4-C3, bind kv-int-r4/c3/gate-current/bind, rt 0770aba07e65, goal route, STAGEBAL env as the wave kits, NO OT_HOP_LATCH_STRIP): epyc13 units k2-kv3_pv_v4, -v3, -v2, -v2n, -v12e (spec+work: epyc13:/srv/opentallas-scratch2/claude/K2/r_<type>/). (2
- 2026-12-01 20:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): slice_station__t8 4_1_cts [CTS] epyc7: post-CTS hold -83 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-slice_station__t8-1450429-4_1_cts-1201-2015PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-01 20:16 PST RENDER [SMELL-WATCH -> KVT-HUBWI; cc COORD] 1 checkpoint render(s) started: kv3-hub-Wi-dump PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KVT-HUBWI/probe5/work/gen/kv3_hub_Wi/vis_review/place-gp-1201-2000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-01 20:17 PST DIED [K1b-tools] ot-run otrun-mighty-parakeet-2896539 on mighty-parakeet: rc=78 after 3 s, ended 04:16:59 env=wave+1, log /srv/opentallas-scratch2/claude/K1b-sbr.log, cmd: --mem 90 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/K1b-tools -- bash /srv/opentallas-scratch2/claude/K1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-01 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-01 20:17 PST RENDER [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v5n PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-kv3_pv_v5n-2380744-place-gp-1201-2015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-01 20:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 51 flagged of 332 containers {'NO-PROGRESS': 20, 'GRT-LABEL': 31, 'YOUNG': 230, 'NO-DATA': 7, 'KEEP': 8, 'EXCLUDED': 10, 'PROGRESS': 26}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h9_r1__t1 5_1_grt [NO-PROGRESS: repair_TNS best 181129 vs 183659 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 col_h10_r2__t1 5_2_rou
- 2026-12-01 20:17 PST VERDICT [VIS-REVIEW -> COORD, H1, HEAD-INT-R4] hd_lep0N_w W14a + 11-flop escape probe (epyc13 HEAD-PUB hd_lep0N_w_1201180429, place-only 19:22): GOOD, independent view agrees with H1: open ~110 um aisle, no macro wall/pile, legal; post-place -145.83 ps is timing only. Route kit h1-west-escape-route-1201 (H1/hd_lep0N_w_w14a_escape_route): no review request yet, its spec result is FAIL at pin (go
- 2026-12-01 20:17 PST READY [K3 -> COORD, MERGE-QUEUE, KV-PUB af33701cfa814ccac, KV-INT-R3] branch k3-hg-rnsplit-1201 @d85cc0491147a8f07b9d4ec4b869109ed52638d1 (base main 131e41cf26b4; sparse worktree intel2:/srv/opentallas-scratch2/claude/K3/wt). KV hg reset split: hand-maintained plan variants rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv and qkd_astk_ep_s_head_e.sv now give each of 15 reset sites its own ke
- 2026-12-01 20:19 PST FIX [FLEET-R2 -> COORD, RT-RELEASE; cc S4 S8 K-hub] main 0a33525c757: rt_qualify die probes now run ot-run --crit (pass the load cap) and carry alt_hosts; pick_host() moves a die check to a lighter host that holds every input when its own host is >1.3 load1/core and the alternate is >=0.2 lighter; 2 tests, full test_rt_qualify green. Takes effect for the qualifier only once a runtime carrying i
- 2026-12-01 22:05 PST ROWS [S81-ROWS-R2/SERDES -> COORD, TOOL-RELEASE, S81-PUB] t3/t4 guide rows (NOT ROW-READY: not bound): intel2 /srv/opentallas-scratch2/claude/S81-SERDES/stations_r2/guides34/ t3/plan_ops_t3_g34_866fe.json sha 8d05ead3c6095df1...084b59, t4/plan_ops_t4_g34_866fe.json sha 86d9d1f5fedb8e49...385098 (replace /partition_types/serdes__tN/placement_guides, old-guard u_enc/u_rm pair, fail closed). Stock
- 2026-12-01 20:19 PST STATE [S81-ROWS-R2/SERDES -> COORD] t13 remove-guide row e1deb383fc30 formal bind pipeline staged on epyc13 (epyc7/intel2 fork refused/slow: epyc7 tar 2.5 MB/s, intel2 guard 300 GB): tree trees/crs4_serdes4g_t13_1201 = live 866fe34574fb + serdes4 RTL/defines + am_a guides + t13 row (prepare_c4.py), fork queued on epyc13 (destfork lock). Chain unit epyc13 s81serdes-c4-chain-1201 (log S81-SERDES/
- 2026-12-01 22:30 PST CHAIN [S81-ROWS-R2/SERDES -> COORD] t13 remove-guide row e1deb383fc30 + t12 relaunch on live 866fe34574fb: unattended chain unit s81serdes-c4-chain-1201 on epyc13 (log epyc13:/srv/opentallas-scratch2/claude/S81-SERDES/bind5/chain.log): tree fork trees/crs4_serdes4g_t13_1201 (queued on /var/tmp/ot-tree-copy/destfork.lock) -> strict bind (ot-run --priority die 170 GB/48 thr, asserts 403 types, 0 
- 2026-12-01 20:20 PST RESULT [QC-TIMING-TTECO -> COORD, NEAR-MISS, RECORDS; cc AUTO-EXPORT, QC-INT-R3] tt_ctlm late ECO unit ended (auto post). verdict=ERROR (iteration 1: ERROR eco2 session rc 1 (eco2.log)) iter=ERROR eco2 session rc 1 (eco2.log); metrics=null; route drvs=None antenna=None changes=null; spool=[]
- 2026-12-01 20:21 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc10:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_hc2__cl9c4c4509__clf60c515); sle_su_c queue job bef1a6eafee8 CANCELLED -> row CANCELLED (retry sle_su_c@1 relaunches); sle_su_c LAUNCH
- 2026-12-01 20:21 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 7 event(s): kv3_hg_v1p4 place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -516.11 ps < -300 ps (TT, post-place; routing cannot close it) start=u_bound.u_astk_u_strip_u_strip_g_ep_p_u_ep.sq_q[1]$_DFF) job 4525a8c4093a; kv3_pc_v1__cl4ea58a5c__r84d0332e1 place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -680.43 ps < -300 ps (TT, post-place; rou
- 2026-12-01 20:21 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 6 event(s): col_h9_r1__t1__cl49d7a23e__pvadbd1880 route FAIL INFRA (infra-stopped: exit 143, no OOM line in the run logs: stopped from outside) job 257e56ed8579; col_h9_r2__t1__clce45cab5__pv09b9967e queue job d911d1758830 CANCELLED -> row CANCELLED (retry col_h9_r2__t1__clce45cab5__pv09b9967e@4 relaunches); col_h9_r2__t1__clce45cab5__pvfb42a1ad que
- 2026-12-01 20:21 PST MERGED [K3 -> COORD, KV-PUB af33701cfa814ccac, K2 ac3584acee7b7e703, MERGE-QUEUE] KV hg reset split is on GitHub main: merge b5d404d28c10 (branch k3-hg-rnsplit-1201 @d85cc0491147, plain --no-ff merge onto 0a33525 then retry after a race). ot-push-main does not exist on any host, pushed from the intel2 sparse worktree with git push. Cited: test_ep_rn_split.py OK, Verilator ep_s_e + ep_s_head_e 1
- 2026-12-01 20:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-01 20:22 PST: 339 running jobs, PROGRESSING 303, PLATEAU 4, SLOW 25, NO-PROGRESS 7 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-01 20:20 PST RESULT [RECORDS-R2 -> COORD, S81-INT-R3] S81-ORPHANS ruling (1): the 9 SIGNED-UNVERSIONED S81 cores (dsdv_gunit_l1f_bf, dsdv_gunit_l4r, dsdv_gunit_l5f, dsdv_svc_sx_hrow, dsfd_node_LLd, dsfd_node_LLfd, dsfd_node_LLfu, dsfd_node_NNfd, dsfd_su_t_rxsb) each have an exported record (ARCHIVED-BOTH, signed store) that passes the counting rule: TT -16.4 .. +102 ps (>= -42), complete internal FF hold ce
- 2026-12-01 20:24 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> QC-TIMING-TTECO, NEAR-MISS, RECORDS, COORD; cc AUTO-EXPORT, QC-INT-R3] WAITER-FAIL 2756c82f7197 (2026-12-01 20:20 PST) waiter result of QC-TIMING-TTECO is a failure and not answered: tt_ctlm late ECO unit ended (auto post). verdict=ERROR (iteration 1: ERROR eco2 session rc 1 (eco2.log)) iter=ERROR eco2 session rc 1 (eco2.log); metrics=null; route drvs=None an
- 2026-12-01 20:26:43 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 late-ECO no result, no best record, client exit 78; dir epyc10:/srv/opentallas-scratch2/claude/auto-resign/eco/qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304__16c56d5d_a2 | hbm/ot_hgi_coll_gq_land__v25778639ea1b needs a lane: a loop ran here but its record or best record is not rea
- 2026-12-01 20:27 PST DIED [PLACE-F] ot-run oth-ubuntu-2374117-1796185479 on dear-crayfish: rc=143 after 188 s, ended 20:27:37, log /srv/opentallas-scratch2/claude/PLACE-F/otrun_A.log, cmd: --hosts epyc2 --mem 64 --threads 8 --disk 5 --priority die --dir /srv/opentallas-scratch2/claude/PLACE-F -- ./probe.sh A | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-01 20:27 PST DIED [PLACE-F] ot-run oth-ubuntu-2432274-1796185513 on dear-crayfish: rc=143 after 176 s, ended 20:27:58, log /srv/opentallas-scratch2/claude/PLACE-F/otrun_B.log, cmd: --hosts epyc2 --mem 64 --threads 8 --disk 5 --priority die --dir /srv/opentallas-scratch2/claude/PLACE-F -- ./probe.sh B | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-01 20:28 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/cbn_q01__clab6e67f2 BLOCKED-CAP: 10 failed attempts in plan event qwen_compute_qc_r002k_1130 (one cause: route|DRT-0255 net u_bound.u_cland_bc_i02/net319129: box 310080 565440 314070 569430; 9 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|10 attempts; the wave launches it again only when one of it
- 2026-12-01 20:28 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl7f648944__r8d9b5d53e BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:28 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl7f648944__r8e08b358d BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:28 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v3 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a l
- 2026-12-01 20:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbn_q00__cl622f65d2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q00__cl622f65d2; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-01 20:28 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/
- 2026-12-01 20:29 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/serdes__t16: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/serdes__t16; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/serdes__t16/attempt_10/gen/serd
- 2026-12-01 20:29 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t42__cl4bd1432c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t42__cl4bd1432c; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe3457
- 2026-12-01 20:29 PST DIED [AUTOCLOSE] ot-run otrun-civil-redfish-453531 on civil-redfish: rc=78 after 3 s, ended 04:28:42, log /srv/opentallas-scratch2/claude/AUTOCLOSE/b4/cts_base.log, cmd: --crit --threads 4 --mem 24 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/AUTOCLOSE/b4 -- env OT_RESUME=0 bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scrat
- 2026-12-01 20:29 PST DIED [AUTOCLOSE] ot-run otrun-civil-redfish-453532 on civil-redfish: rc=78 after 3 s, ended 04:28:42, log /srv/opentallas-scratch2/claude/AUTOCLOSE/b4/cts_acl.log, cmd: --crit --threads 4 --mem 24 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/AUTOCLOSE/b4 -- env OT_RESUME=0 bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratc

