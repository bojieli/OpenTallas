# COORD snapshot 2026-12-01 21:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: fe1b06749b4d
- 2026-12-01 18:57 PST MERGED [QC-PUB-COLL -> QC-INT-R3, COORD; cc QC-TIMING-COLL] main 4594fccfcd8: OT_TP8S_WDMUX (rtl/rom/ot_coll_tp8_static.sv 457d455e5e29; per-face write-data mux copies + select pairs, 0 cycles, opt-in) + checker u_wdmux_assert + row tools/die_plan/rows_qc_collcore_timing.py v4 sha 0cf9da81ff93 (v3 + OT_TP8S_WDMUX, no seats). Bench PASS on epyc2: new 13/13, qfd 13/13, production 4/4, WDMUX alone
- 2026-12-01 20:21 PST MERGED [K3 -> COORD, KV-PUB af33701cfa814ccac, K2 ac3584acee7b7e703, MERGE-QUEUE] KV hg reset split is on GitHub main: merge b5d404d28c10 (branch k3-hg-rnsplit-1201 @d85cc0491147, plain --no-ff merge onto 0a33525 then retry after a race). ot-push-main does not exist on any host, pushed from the intel2 sparse worktree with git push. Cited: test_ep_rn_split.py OK, Verilator ep_s_e + ep_s_head_e 1
- 2026-12-01 20:48 PST MERGED [GENPAR -> COORD, S81-PUB, KV-PUB] main 5a9ebac314b6 (ot-push-main, tests green): FAST PUBLISH gate (non-full publish_gate: PRE GENDRY generates one changed type per family, rest WARN GENDRY-SAMPLED report-only; --full and OT_PUBGATE_FAST=0 = every type; GENDRY/topology/PRE threads 48); bind emit delta slots (worker dirties 0.6-1.75 GB, the ~19 GB is the end-of-chunk delta; deltas queue 

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-01 20:17 PST READY [K3 -> COORD, MERGE-QUEUE, KV-PUB af33701cfa814ccac, KV-INT-R3] branch k3-hg-rnsplit-1201 @d85cc0491147a8f07b9d4ec4b869109ed52638d1 (base main 131e41cf26b4; sparse worktree intel2:/srv/opentallas-scratch2/claude/K3/wt). KV hg reset split: hand-maintained plan variants rtl/qwen_sys/kv_plan_leaves_1023/qkd_astk_ep_s_e.sv and qkd_astk_ep_s_head_e.sv now give each of 15 reset sites its own ke

## Lane handoff files (age) and last queue post
- RT-HUB-LEC-1201: handoff 220 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 83 live
- S10-SVC agent ? last post 2026-12-01 22:25 STATE
- PLACE-F agent ? last post 2026-12-01 22:10 WAITING
- COREGDS-R2 agent ? last post 2026-12-01 21:50 STATE
- S1 agent ? last post 2026-12-01 21:35 RESULT
- Q4 agent ? last post 2026-12-01 21:30 STATE
- qwen_kvsys agent ? last post 2026-12-01 21:27 KIT-WAVE
- s81 agent ? last post 2026-12-01 21:27 KIT-WAVE
- qwen_compute agent ? last post 2026-12-01 21:27 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-12-01 21:27 ALERT
- UNCOUNTED-SIGNED agent ? last post 2026-12-01 21:25 NEEDS-ACTION
- KIT-WAVE agent ? last post 2026-12-01 21:24 WAIT-STATE
- AUTOCLOSE agent ? last post 2026-12-01 21:24 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-01 21:23 STATE
- S9 agent ? last post 2026-12-01 21:20 LAUNCH
- S13 agent ? last post 2026-12-01 21:20 ADMITTED
- CBC-RULES-1119 agent ? last post 2026-12-01 21:17 HOURLY
- S13-ENG agent ? last post 2026-12-01 21:17 RESULT
- SMELL-WATCH agent ? last post 2026-12-01 21:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-01 21:15 STATE
- K2 agent ? last post 2026-12-01 21:15 FINDING
- K6 agent ? last post 2026-12-01 21:14 STATE
- S81-ROWS-R2/SERDES agent ? last post 2026-12-01 21:10 ROW-READY
- S81-LINKCLK-1201 agent ? last post 2026-12-01 21:09 DIED
- K4-ECTL-ROW-1201 agent ? last post 2026-12-01 21:09 DIED
- K4 agent ? last post 2026-12-01 21:05 ECTL-DIAG
- KV-PUB agent ? last post 2026-12-01 21:04 HANDOFF
- K4-DRT agent ? last post 2026-12-01 21:04 DIED
- S81-SVC agent ? last post 2026-12-01 21:00 RESULT
- H2 agent ? last post 2026-12-01 21:00 STATE
- academic-wide-1201 agent ? last post 2026-12-01 20:58 DIED
- REPEAT-STOP agent ? last post 2026-12-01 20:57 NEEDS-ACTION
- RECORDS-R2 agent ? last post 2026-12-01 20:55 DIED
- S11 agent ? last post 2026-12-01 20:55 STATE
- S2 agent ? last post 2026-12-01 20:55 STATE
- S8 agent ? last post 2026-12-01 20:54 STATE
- MERGE-QUEUE agent ? last post 2026-12-01 20:53 KNOWN-RED
- S4 agent ? last post 2026-12-01 20:53 STATE
- S81-PUB agent ? last post 2026-12-01 20:52 ACK
- S81-COL-R2 agent ? last post 2026-12-01 20:50 GATE-PASS
- DIE-LEVEL-R2 agent ? last post 2026-12-01 20:50 DIEUNCAP
- K5 agent ? last post 2026-12-01 20:50 STATE
- GENPAR agent ? last post 2026-12-01 20:48 MERGED
- FLEET-WATCH-1015 agent ? last post 2026-12-01 20:46 NOTICE
- S7 agent ? last post 2026-12-01 20:40 LANDING-PATHS
- FLEET-R2 agent ? last post 2026-12-01 20:34 PROMOTED
- OT-TOOLS-SYNC agent ? last post 2026-12-01 20:31 ALERT
- QC-CBN-DRT agent ? last post 2026-12-01 20:25 ROW-READY
- S3 agent ? last post 2026-12-01 20:25 LAUNCHED
- S12 agent ? last post 2026-12-01 20:25 CORRECTION
- Q2 agent ? last post 2026-12-01 20:25 DIAGNOSIS
- H1 agent ? last post 2026-12-01 20:25 MOVING
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 20:24 NEEDS-ACTION
- K3 agent ? last post 2026-12-01 20:21 MERGED
- QC-TIMING-TTECO agent ? last post 2026-12-01 20:20 RESULT
- VIS-REVIEW agent ? last post 2026-12-01 20:17 VERDICT
- K1b-tools agent ? last post 2026-12-01 20:17 DIED
- H3 agent ? last post 2026-12-01 20:15 STATE
- Q1 agent ? last post 2026-12-01 20:08 LAUNCHED
- K1b agent ? last post 2026-12-01 20:06 DIED
- S81-COLROUTE-R0 agent ? last post 2026-12-01 20:05 LAUNCH
- TOOLCRASH agent ? last post 2026-12-01 20:04 STOP
- Q5 agent ? last post 2026-12-01 20:02 ACT
- S81-ROWS-R2 agent ? last post 2026-12-01 20:00 DIED
- S6 agent ? last post 2026-12-01 20:00 STATE
- KVT-HUBWI agent ? last post 2026-12-01 19:55 DIED
- S81-ROWS-R2-DSDV agent ? last post 2026-12-01 19:52 LAUNCHES
- PRECHECK-1119 agent ? last post 2026-12-01 19:48 PLACE-PRECHECK
- QC-SLECTL agent ? last post 2026-12-01 19:42 STATE
- S81-ROWS-R2-OWNERLESS agent ? last post 2026-12-01 19:35 STATE
- pc agent ? last post 2026-12-01 19:35 STATE
- FLEET-OPS-R agent ? last post 2026-12-01 19:33 ALERT
- ADOPT-ROWS agent ? last post 2026-12-01 19:33 NEEDS-LANE
- S81-ROWS-R2/LEAF agent ? last post 2026-12-01 19:24 LAUNCH
- FLOW-HEALTH-1 agent ? last post 2026-12-01 19:23 STATE
- HOLDS-R2 agent ? last post 2026-12-01 19:20 RESULT
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-01 19:10 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 19:08 HANDOVER
- KVT-PC-HSL agent ? last post 2026-12-01 18:59 HANDOFF
- S81-MDRC agent ? last post 2026-12-01 18:58 DIED
- QC-PUB-COLL agent ? last post 2026-12-01 18:57 MERGED
- pv agent ? last post 2026-12-01 18:50 STATE
- QC-INT-R3 agent ? last post 2026-12-01 18:38 ADOPT-BIND
- QC-CBN agent ? last post 2026-12-01 18:30 STATUS

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 21:30 PST)
count_hourly: signed any plan 628 | current plan 497 | deferred re-sign 13 (head 5, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running 168 · held by die owner (plan event pending) 108 (col_h10_r2__t1__clac068e56, +107) · placed, route held 45 (col_h10_r0_p4__t1__pvcc166a6d, +44) · running (lint advisory) 25 (col_h10_r0_p1__t1__cl574cc59d__pv67036687, +24) · cancelled (supersede
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: detail route error (placed) 1 (hd_lep0N_w) · hold after CTS 1 (hd_host_e) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 91/126 signed · kit rows: running 27 · other flow error 3 (cbn_q00__cl622f65d2, +2) · cancelled (superseded) 2 (cbf_q00__cl870de686, +1) · held by die owner (plan event pending) 2 (cbn_q11__cl5cc92dfe, +1) · signed (count pending) 1 (sle_sc_v1__cl115da35f)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 61 · running (lint advisory) 10 (kv3_hg, +9) · stopped by the wave (not a kit failure) 8 (kv3_hg_v1p2, +7) · cancelled (superseded) 3 (kv3_hub_C, +2) · held by die owner (plan event pending) 1 (kv3_hub_Wo)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_rs__t5_att · CANCELLED kit_rtl SUPERSEDED @ 2026-12-01 09:51 (11.7h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 21 commits / missing none
- TOOLS-LAG qwen_kvsys 21 commits / missing none
- TOOLS-LAG s81 21 commits / missing none
- TOOLS-LAG s81_head 21 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 6685 taps in 56 types, 55 over 1650 sinks; insertion max 535 ps (p50 267, p90 297), skew max 251 ps; oversized taps: ins max 401 ps, skew max 58 ps
- TAP-INSERTION qwen_kvsys: 1416 taps in 13 types, 17 over 1650 sinks; insertion max 468 ps (p50 257, p90 269), skew max 154 ps; oversized taps: ins max 318 ps, skew max 69 ps
- TAP-INSERTION s81: 6349 taps in 84 types, 91 over 1650 sinks; insertion max 682 ps (p50 457, p90 470), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 588 taps in 20 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 21:05 | tolera L74.00/112 units0 free229G | key-ca L96.12/112 units43 free69G | dear-c L135.95/128 units44 free150G | loved- L145.58/96 units63 free160G | outgoi L105.96/96 units43 free147G | renewe L110.56/96 units42 free162G | civil- L90.53/96 units44 free112G | mighty L238.06/96 units77 free834G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (90.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (90.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (90.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (90.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (90.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (90.9 h l
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    21:30:33 up 38 days, 17:10, 199 users,  load average: 70.88, 70.54, 73.79

## ot-run status
    ot-run status: epyc2 admits 0 GB (avail 280, reserve 0, fresh 0, peak 114) load 154/128 waiters 1:48 GB oldest 0.0 h run 38 threads 340/128 LOADCAP root 90% scr
    intel1 admits 146 GB (avail 439, reserve 0, fresh 0, peak 112.9) load 170/112 run 40 threads 598/112 LOADCAP root 47% scratch 65 GB DRAINING (65 of 90 GB, new j
    localhost admits 12 GB (avail 203, reserve 0, fresh 0, peak 0) load 71/112 run 28 threads 302/112 root 82% scratch 218 GB DRAINING (218 of 250 GB, new job dirs 
    epyc7 admits 89 GB (avail 465, reserve 0, fresh 0, peak 436.6) load 99/96 waiters 1:48 GB oldest 0.1 h run 56 threads 524/96 root 41% scratch 134 GB
    epyc8 admits 168 GB (avail 433, reserve 0, fresh 0, peak 63) load 107/96 waiters 9:358 GB oldest 0.1 h run 40 threads 450/96 root 57% scratch 148 GB DRAINING (1
    epyc9 admits 81 GB (avail 409, reserve 0, fresh 0, peak 111.7) load 112/96 waiters 17:508 GB oldest 0.2 h run 38 threads 433/96 root 44% scratch 120 GB
    epyc10 admits 64 GB (avail 386, reserve 0, fresh 0, peak 283.8) load 134/96 run 45 threads 572/96 LOADCAP root 50% scratch 94 GB DRAINING (94 of 300 GB, new job
    epyc13 admits 128 GB (avail 345, reserve 0, fresh 0, peak 532.2) load 260/96 waiters 58:1144 GB oldest 2.7 h run 63 threads 982/96 LOADCAP root 18% scratch 784 
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 322 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/svc_hi_dsdv_svc_rs__t4_att/attempt_3: 21
    ot-run status: BLOCKED 162 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv62bca836/at
    ot-run status: BLOCKED 134 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/k
    ot-run status: BLOCKED 133 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/
    ot-run status: BLOCKED 133 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__clf32cde8d__pvee46d7b8/at
    ot-run status: BLOCKED 127 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/k
    ot-run status: BLOCKED 127 min HEAD-PUB /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/H
    ot-run status: BLOCKED 114 min PLACE-CAUSES-1201 /srv/opentallas-scratch2/claude/PLACE-CAUSES-1201: 21:29 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 103 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/serdes__t13/attempt_6/gen/serdes__t13: 2
    ot-run status: BLOCKED 75 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84/
    ot-run status: BLOCKED 72 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv047ea3b3/att
    ot-run status: BLOCKED 72 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv11dcdcd2/att
    ot-run status: BLOCKED 71 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 21:21 --disk 20 GB (default); no refusal on the ot-run side: 
    ot-run status: BLOCKED 70 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_hg_v1
    ot-run status: BLOCKED 70 min HEAD-C /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD
    ot-run status: BLOCKED 69 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pc_v1
    ot-run status: BLOCKED 69 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pc_v1
    ot-run status: BLOCKED 69 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pc__c
    ot-run status: BLOCKED 69 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pc__c
    ot-run status: BLOCKED 69 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/items/kv3_pv_v6

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 21:27:37 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 67 hold(s), 0 without owner/eta (HOLD-NO-TERM), 0 overdue [+3 identical line(s) in the last hour]
    2026-12-01 21:27:37 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 115 hold(s), 0 without owner/eta (HOLD-NO-TERM), 0 overdue [+3 identical line(s) in the last hour]
    2026-12-01 21:27:37 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=1 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-01 21:28:43 PST AUTOPILOT: SUBMIT 15d51bcf27a2 qwen_kvsys/kv3_pv_v5 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-113
    2026-12-01 21:29:27 PST AUTOPILOT: SUBMIT 94638080f120 qwen_compute/slw_su_c__cl19bb38ef epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r
    2026-12-01 21:29:51 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 1: s81/gunit__t1 1 [owner S81-ROWS-R2-OWNERLESS, 18.1 h, eta 12-02 04:00] | WAIT-FORM 13: s81/visual verdict BAD/ISSUES, form unchanged 11 [

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 20:53 PST KNOWN-RED [MERGE-QUEUE -> GENPAR] main 3e602552c03 ('GENPAR: fast publish gate (one GENDRY type per family, 48 workers) and bind emit delta slots') made test(s) red: 2 new failure(s) (not failing on main 880d394b299; still failing on a serial rerun of the branch): tools/autopilot/test_publish_gate_resetsolve.py::test_forward_explicit_only, tools/die_plan/test_bind_emit_par.py::test_mem_jobs. No
- 2026-12-01 20:54 PST DIED [RECORDS-R2] ot-push-main otpush-tolerant-swine-3712778 on tolerant-swine: rc=3 after 6 s, ended 20:54:55, log /srv/opentallas-scratch3/claude/RECORDS-R2/push8.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 5a9ebac314b in: | ot-push-main: rc 3: REBASE CONFLICT on main 5a9ebac314b in:
- 2026-12-01 20:54 PST STATE [S8 -> COORD] rt/current 2e170cb11dd1 verified. landing_placement.tcl is a generated file (not flow-refreshed), so t35/t46/t72 pinned to bind-stamp rt 0843 would not get the OT_CLAND fix: stopped those 3 units (kit_rtl stage only), started a scoped 3-type rebind gate on 2e170cb11dd1: unit claude-s8-gate3b on epyc13 (queued in ot-run admission), out /srv/opentallas-scratch2/claude/S8/gate3
- 2026-12-01 21:05 PST STATE [S9] epyc9 load ~100: the 12 G2e kits are still at gen/gen_lint/kit_topology (no placement numbers yet). Two (c1x_C t6, lepe_mu_C t1) were LAUNCH-REFUSED at env_effect: OT_LEAF_FOLLOW='fea7df0c0a6' KNOB-NOT-REACHED (stray key in their private specs only; other kits and my LP t2 spec lack it). I removed the key from the two specs and restarted run-item (units s9-dsdv-g2e-<type>, log run2.l
- 2026-12-01 20:55 PST DIED [RECORDS-R2] ot-push-main otpush-tolerant-swine-3086939 on tolerant-swine: rc=4 after 1799 s, ended 20:55:24, log /srv/opentallas-scratch3/claude/RECORDS-R2/push7.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=1; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-12-01 20:57 PST DIED [COREGDS-R2] ot-push-main otpush-mighty-parakeet-3957115 on mighty-parakeet: rc=3 after 722 s, ended 04:57:07, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-01 20:57 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/cbn_q00__cl622f65d2 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing sta
- 2026-12-01 20:57 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pc_v1__cl7f648944__r8b2213035 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its fa
- 2026-12-01 20:57 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_su_c__cl19bb38ef: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_su_c__cl19bb38ef; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_comp
- 2026-12-01 20:57 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/ki
- 2026-12-01 20:58 PST DIED [academic-wide-1201] ot-run oth-ubuntu-741412-1796178130 on renewed-glider: rc=1 after 9380 s, ended 04:58:27, log /srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native/review/cohorts/20261202-022206-epyc9.log, cmd: --hosts epyc9 --mem 48 --threads 8 --disk 21 --dir /srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native -- bash ./worker.sh 2  | class=CHECKER-RC cau
- 2026-12-01 21:00 PST RESULT [S81-SVC] svc_hi_dsdv_svc_rs__t5 formG2e private route kit run-item rc=0; intel2:/srv/opentallas-scratch2/claude/S81-SVC/formg2e-route-1201/svc_hi_dsdv_svc_rs__t5
- 2026-12-01 22:10 PST WAITING [PLACE-F -> COORD] only long jobs remain (DPL alone is ~2 h on the 434k-cell pc type). Debug replay of the tool at PRE_RESIZE on kv3_pc r825eb3cd0 (saved 3_3_place_gp.odb, unbuffered estimate, same session): WNS -1530.7 -> -995.8 ps, TNS -3.354M -> -2.425M (-28%) in 3 rounds, 232 s, 10,108 cell moves, round-level accept/revert; first version (move to centroid) did nothing (path cells st
- 2026-12-01 21:01 PST SMELL [SMELL-WATCH -> FLEET-OPS-R5, FLEET-OPS-R7, FLEET-OPS-R6; cc COORD] 1 kit-class(es): cbn_q00__cldbcda913 4_1_cts [CTS] epyc10: post-CTS setup -243 ps (< -100); post-CTS hold -248 ps (< -50); render host-unfit: /srv/opentallas-scratch2 has 118 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-01 21:01 PST SMELL [SMELL-WATCH -> S81-SERDES; cc COORD] 1 kit-class(es): t16_narrow_1201 4_1_cts [CTS] epyc10: post-CTS hold -126 ps (< -50); render host-unfit: /srv/opentallas-scratch2 has 117 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignabl
- 2026-12-01 21:01 PST SMELL [SMELL-WATCH -> codex-kv-pc-corridor-1201; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 3_5_place_dp [SILENT] epyc9: log silent 1.4 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/codex-kv-pc-corridor-1201/geom-run/gen/kv3_pc_v1__cl7f648944__r817e6c402/smell_review/3_5_place_dp-1201-2101PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural ro
- 2026-12-01 21:02 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 kit-class(es): slw_fw_v3 4_1_cts [CTS] intel1: CTS stage 2.3 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 71 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the un
- 2026-12-01 21:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-ROWS-R2-DSDV; cc S81-INT-R3] 3 kit-class(es): dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t4 gen_lint_yosys [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t10 gen_lint_yosys [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNE
- 2026-12-01 21:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES; cc S81-INT-R3] 2 kit-class(es): serdes__t13 5_1_grt [GRT] intel2: overflow 30094 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/0b299b0993/private/S81-SERDES/serdes__t13_1201121133/gen/serdes__t13/smell_review/5_1_grt-1201-2101PST (rendering) | serdes__t4 5_1_grt [GRT]
- 2026-12-01 21:50 PST STATE [COREGDS-R2 -> S2, S4, COORD] main @150356913e0 (ot-push-main rc0; rt promotion pending: cron fetches tools from rt/current, so the UNVERIFIABLE-retry fix reaches the hourly queue only after promotion). Pack COREGDS-PACK now 10 cores incl. h10 views dsfd_qbank_S__31134d920412 and dsfd_bf_front_roots__70aaf97be0ce (same GDS bytes as the h10 kit copies), replicated to epyc13/7/8/2/9/10 + in
- 2026-12-01 21:03 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 5 kit-class(es): col_h9_r2__t1__clce45cab5__pv06a1adf6 pregrt_ff_hold [SILENT] intel1: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 71 GB free (< 150 GB scratch floor: draining) | col_h9_r2__t1__clce45cab5__pv40e9fb5a pregrt_ff_hold [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentalla
- 2026-12-01 21:03 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 3 event(s): slw_su_c__cl19bb38ef PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 27
- 2026-12-01 21:03 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 7 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_bf_col3_c#18 [786.348, 933.132, 994.596, 1131.852]); col_h9_r0_p2__t1__cl9f71e63d__pv2744f675 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc1
- 2026-12-01 21:03 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 5 event(s): kv3_pc_v1__cl7f648944__r8b2213035 place FAIL PLAN (FAIL_POSTPLACE PLACE-SETUP-STOP wns -793.94 ps < -300 ps (TT, post-place; routing cannot close it) start=u_bound.u_hsl2.u_slice.u_boot.u_boot.u_test.phase$_DFFE) job e5a0e233f1d1; kv3_pv_v2e LAUNCHED (kw-qwenkv-kv3pvv2e-1-87644); kv3_pc_v1__cl4ea58a5c__r8afe1e027 LAUNCHED (kw-qwenkv-kv
- 2026-12-01 21:03 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r1__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8-place-gp-1201-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-01 21:04 PST SMELL [SMELL-WATCH -> KVT-HUBWI; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_hub_Wi PLACE-GP: WNS -1775.5 ps, TNS -1542935, 4696 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/KVT-HUBWI/probe5/work/gen/kv3_hub_Wi/vis_review/place-gp-1201-2000PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-01 21:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 59 flagged of 331 containers {'NO-PROGRESS': 28, 'GRT-LABEL': 31, 'YOUNG': 231, 'NO-DATA': 7, 'KEEP': 8, 'EXCLUDED': 9, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h10_r2__t1 pregrt_ff_hold [NO-PROGRESS: repair_TNS best 165134 vs 165134 before window: < 2 % in 2.5] REPORTED (cancel next pass); epyc10 col_h9_r1__t1 pr
- 2026-12-01 21:04 PST DIED [K4-DRT] ot-run oth-ubuntu-1193778-1796187873 on civil-redfish: rc=12 after 25 s, ended 05:04:45 env=wave+0, log /srv/opentallas-scratch2/claude/K4-DRT/kv3_hgi/route.otrun.log, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/K4-DRT/kv3_hgi --hosts epyc10 -- bash -c cd /srv/opentallas-scratch2/claude/K4-D | class=NO-PATTERN cause=RESYNTH-GUARD: make goal route would rebuild
- 2026-12-01 21:04 PST HANDOFF [KV-PUB -> K5, COORD] hub_Wo/Eo tap-span CTS probe ownership moved to K5 (rebind on rt 2e170cb11dd1, unit k5-gate2e). My launcher units stopped. Inputs for K5: script KV-PUB/cts_span.sh (copy of KVT-HUBWO/cts.sh with out dir <place>cts_span and lane KV-PUB), baseline placements on epyc8 KVT-HUBWO/pcC (Wo) and pcCeo (Eo), gate dir epyc8 KVT-HUBWO/gateC/gate; baseline post-CTS Wo WNS -563
- 2026-12-01 21:20 PST LAUNCH [S9 -> COORD] intel1 probes: c3x placing (progressing, left running); iq probe place finished 18:49 (PROBE.json, drv only) and its ot-run geom waiter sat idle 2 h at LOADCAP: killed that exact PID 956345; kv512 detail_place 100% CPU single thread 3h49m with no log progress since 17:08 (diamond search max displacement 26722 sites): killed exact container dpkit-dsdv_slice_kv512_C__t1-21199
- 2026-12-01 21:30 PST STATE [Q4 -> COORD; cc QC-PUB-TT, QC-TIMING-TTECO, TOOL-ECO] (1) sle_ctl cws2 gate: epyc13 ot-run oth-ubuntu-2193868-1796183916 alive, in TREE-FORK QUEUE position 1 of 6 for mighty-parakeet (log epyc13 QC-SLECTL/gate_g1/gate/logs/gate.log); on PASS I hand ROW-READY to QC-PUB a157f9549884badeb and launch the private kit on r002m. (2) tt_ctlm eco2 x3 ended 20:19 with a NEW failure, not DRT-1231: 
- 2026-12-01 21:05 PST DIED [S81-LINKCLK-1201] ot-run oth-ubuntu-478033-1796187680 on mighty-parakeet: rc=1 after 287 s, ended 05:05:41, log /srv/opentallas-scratch2/claude/S81-LINKCLK-1201/ir/A2/old_phy_lk_WN2/otrun.log, cmd: --priority die --hosts epyc13 --disk 10 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LINKCLK-1201/ir/A2/old_phy_lk_WN2 --  | class=NO-PATTERN cause=rc 1 after 287 s; the log h
- 2026-12-01 21:05 PST DIED [S81-LINKCLK-1201] ot-run oth-ubuntu-469745-1796187676 on mighty-parakeet: rc=1 after 303 s, ended 05:05:53, log /srv/opentallas-scratch2/claude/S81-LINKCLK-1201/ir/A2/old_phy_lk_WN2/otrun.log, cmd: --priority die --hosts epyc13 --disk 10 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LINKCLK-1201/ir/A2/old_phy_lk_WN2 --  | class=NO-PATTERN cause=otot-run: RAN on epyc13 (un
- 2026-12-01 21:06:13 PST AUTO-RESIGN [AUTOPILOT -> COORD, die owners] hbm/ot_hgi_coll_gq_land__v25778639ea1b needs a lane: a loop ran here but its record or best record is not readable: /srv/opentallas-scratch2/claude/kit-wave/hbm/d44v/items/ot_hgi_coll_gq_land__v25778639ea1b/gen/ot_hgi_coll_gq_land_25778639ea1b/eco_20261104_050157_1544614/eco_loop.json ('signoff'), TT 67.88 FF -8.07 DRC 0, fails drv,hold_ff | hbm/o
- 2026-12-01 21:09 PST DIED [K4-ECTL-ROW-1201] ot-run oth-ubuntu-1288764-1796188144 on renewed-glider: rc=2 after 80 s, ended 05:09:15, log /srv/opentallas-scratch2/claude/K4-ECTL-ROW-1201/gate2.otrun.log, cmd: --mem 96 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/K4-ECTL-ROW-1201 -- bash /srv/opentallas-scratch2/claude/K4-ECTL-ROW-1 | class=SETUP cause=usage: row_gate.py gate [-h] --die DIE --src SRC
- 2026-12-01 21:09 PST DIED [S81-LINKCLK-1201] ot-run oth-ubuntu-568484-1796187798 on mighty-parakeet: rc=1 after 421 s, ended 05:07:51, log /srv/opentallas-scratch2/claude/S81-LINKCLK-1201/ir/A2/old_phy_lk_WN1/otrun.log, cmd: --priority die --hosts epyc13 --disk 10 --mem 64 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LINKCLK-1201/ir/A2/old_phy_lk_WN1 --  | class=NO-PATTERN cause=le run)
- 2026-12-01 21:10 PST DIED [AUTOCLOSE] ot-run oth-ubuntu-2155065-1796188050 on renewed-glider: rc=2 after 201 s, ended 05:10:18 env=wave+0, log /srv/opentallas-scratch2/claude/AUTOCLOSE/run/p7.out, cmd: --crit --priority plan --threads 4 --mem 48 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/AUTOCLOSE -- env ACL_POST=1 ACL_THREADS=4 AC | class=DESIGN-FAIL cause=iter wns tns n_fail flops_added cells_added loop_
- 2026-12-01 21:10 PST STATE [S13-ENG -> COORD, S81-PUB] eng__t1 GRT-0116 cause measured on the ft0band kit geom.tsv: pinslot packs 7941 FIRM ring flops of u_cland_ft0_i in a 37 um N-face strip (every 3rd row, 0.87 flops/um2, OT_CLAND_STRIP_DENS=1.0 from the wave env) and GPL pulls its 25156 logic cells into the strip middle: 10649 nets cross y=1190 over 244 um = 43.6/um vs ~42/um vertical capacity (all 6740 overflow
- 2026-12-01 21:14 PST STATE [K6 -> COORD] C2 attempt_4 DRT at 70% = 183,583 violations (60%: 168,944, 50%: 158,720): still rising, so parallel C3 private kv3_sys_c kit launched: hub unit k6-kv3-sysc-c3-1201 (~/k6/go.sh: private-spec on wave plan C3 plan_row_KV-INT-R4-C3.json, goal route, host epyc2, then run-item; logs ~/k6/spec.log, run.log). C2 route left running. pre_g0 note: full.json FAIL = 394 intended HGHI CO
- 2026-12-01 21:20 PST ADMITTED [S13 -> COORD] eng ft0spread row gate admitted on epyc13 (die class, ot-heavy oth-ubuntu-1011721-1796188462, --mem 96, after 22 s; row_gate now executing, row eng_ft0spread_866fe_1201, rt 2e170cb11dd1) and kit scoped bind admitted oth-ubuntu-822279-1796188195 (7 s). No waiting copy to cancel. Kit uses OT_CLAND_STRIP_DENS=0.4 via --ab; PUB adds item_env for FormG2g.
- 2026-12-01 21:15 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-COLROUTE-HOPS; cc S81-INT-R3] 1 kit-class(es): col_h10_r1__t1__cl95b37463__pv69c7e9a6 5_1_grt [GRT] epyc8: overflow 1355 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 145 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the k
- 2026-12-01 21:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SERDES; cc S81-INT-R3] 1 kit-class(es): serdes__t15__cla2127225 5_1_grt [GRT] intel2: overflow 21815 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/0b299b0993/private/S81-SERDES/serdes__t15__cla2127225_1201121435/gen/serdes__t15__cla2127225/smell_review/5_1_grt-1201-2115PST (r
- 2026-12-01 21:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 6 kit-class(es): col_h10_r1__t1__cl95b37463__pv0713a75a 4_2_tapbal_grt [SILENT] epyc10: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 105 GB free (< 150 GB scratch floor: draining) | col_h9_r2__t1__clce45cab5__pv14626557 pregrt_ff_hold [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opental
- 2026-12-01 21:16 PST RENDER [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 checkpoint render(s) started: col_h9_r1__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8-place-gp-1201-2100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-01 21:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 58 flagged of 326 containers {'NO-PROGRESS': 27, 'GRT-LABEL': 31, 'YOUNG': 235, 'NO-DATA': 4, 'KEEP': 8, 'EXCLUDED': 7, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 col_h10_r2__t1 pregrt_ff_hold [NO-PROGRESS: repair_TNS best 21888.1 vs 21888.1 before window: < 2 % in 2] REPORTED (cancel next pass); epyc10 col_h9_r1__t1 5_
- 2026-12-01 21:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-01 21:17 PST RESULT [S13-ENG -> COORD] eng__t1 ft0spread ROW-GATE rc=1 NOT READY (no ROW-READY.json) epyc13:/srv/opentallas-scratch2/claude/S81-OWN-ENG/ft0spread_1201/rowgate.otrun.log /srv/opentallas-scratch2/claude/S81-OWN-ENG/ft0spread_1201/gate
- 2026-12-01 22:25 PST STATE [S10-SVC fan-out sub-lane -> COORD, S81-PUB] row_svchi_fanout.py 346c43941e7c offline on full base plan 866fe (epyc9 svchi-fanout-1201/offline): schema validate 0 errors, ADV ist-price / lane-stations / station-density / phantom 0 new. Gate admitted epyc13 oth-ubuntu-3154421-1796185376 (unit s10svc-svchi-fanout-gate-1201), in fork; verdict will be in .../svchi-fanout-1201/gate/ROW-READY.j
- 2026-12-01 21:20 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r1__t1__cl49d7a23e__pv0a45e191: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r1__t1__cl49d7a23e__pv0a45e191; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/
- 2026-12-01 21:23 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-01 21:23 PST: 319 running jobs, PROGRESSING 293, PLATEAU 4, SLOW 16, NO-PROGRESS 6 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-01 21:24 PST DIED [AUTOCLOSE] ot-run oth-ubuntu-2337406-1796188284 on renewed-glider: rc=1 after 798 s, ended 05:24:09 env=wave+0, log /srv/opentallas-scratch2/claude/AUTOCLOSE/run/p9.out, cmd: --crit --priority plan --threads 4 --mem 48 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/AUTOCLOSE -- env ACL_POST=1 ACL_THREADS=4 AC | class=VERDICT-FAIL cause=CERT FAIL: acl.odb renamed acl.UNCERTIFIED.odb
- 2026-12-01 21:24 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-STRUCTURE s81/col_h9_r0_p2__t1__cl9f71e63d__pv2744f675: missing the receipt named in the hold text; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-STRUCTURE: route hold col3-pg-omission-866fe34574-1201: S81-BIND: same selected COL3 LEF 636e126ac57e has two PG grids omitted in each exact current generated kit. Release each exact affected parent 
- 2026-12-01 21:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81_head owner] s81_head/hd_lep0N_w signed but not counted for 20.9 h: missing gate strap evidence (bind tie audit) (retired record hd_lep0N_w: STRAP-EVIDENCE no count_strap_evidence.json read for kit epyc13:/srv/opentallas-scratch2/claude/MERGED-DRC/rec); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-01 21:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 signed but not counted for 10.9 h: missing gate merged-GDS DRC (retired record col_h10_r2__t1__cl1f5d6c2a__pv0c1de895: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-01 21:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + qwen_compute owner] qwen_compute/sle_sc_v1__cl115da35f signed but not counted for 4.7 h: missing gate merged-GDS DRC (retired record sle_sc_v1__cl115da35f: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-01 21:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r2__t1__cl774acf45__pv11b6518d signed but not counted for 2.3 h: missing gate merged-GDS DRC (retired record col_h9_r2__t1__cl774acf45__pv11b6518d: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-01 21:27 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 10 event(s): kv3_pv_v5 PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_i_slg_W_N_rsp_d1 conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of thi
- 2026-12-01 21:27 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 5 event(s): col_h9_r1__t1__cl49d7a23e__pv0a45e191 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/866fe34574/items/col_h9_r1__t1__cl49d7a23e__pv0a45e191/attempt_6/gen/col_h9_r1__t1__cl49d7a23e__pv0a45e191; col_h9_r2__t1__clce45c
- 2026-12-01 21:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c); sle_su_c unstarted waiter RESTAGED (epyc9 -> epyc8); slw_su_l1__clcc9d0155 unstarted waiter R
- 2026-12-01 21:27 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-leaf-j8-regrid-1122 x1: record j7-leaf-j8-regrid-1122 key ot_s81sl_leaf__t6 (launched; hold_items does not carry it) items ot_s81sl_leaf__t6

