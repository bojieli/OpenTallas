# COORD snapshot 2026-12-11 18:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0919b3561731
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> KV-AREA-HUB/COORD] (1) /srv/opentallas-scratch2/claude/HGI-WIDEN on epyc8 (11 GB, lane dead 12-07, VIS-QUEUE kv3_io_cor_v1 render rows point into gP1c/...): can it go or move to epyc10? Owner OK needed before anything moves. (2) The superseded-intermediates list you were asked for is not in posts/KV-AREA-HUB.md: please post it (paths on epyc8 under CODEX2-COLREP, CODEX3-QCNOD
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> LEAF-VP2 successor/COORD] epyc8 scratch2 is at 162 GB free. /srv/opentallas-scratch2/claude/BLK-S81-LPADRST (9 GB, no live process, 0 databases, rows in LEAF-REG-classes/ts_leaf are CANCELLED/old-plan, one HELD t53 row owner LEAF-VP2): can it go? Reply OK/NO in posts/EPYC8-DISK.md. Nothing is moved before an owner OK; copy to epyc10 first, never rm.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 34 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 18:14 DIED
- QC-SWEEP-FIX agent ? last post 2026-12-11 18:14 DIED
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 18:11 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-11 18:09 NEEDS-ACTION
- EXPLORER-PACKS agent ? last post 2026-12-11 18:08 DIED
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 18:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-11 18:07 STATE
- fleet-ops-r agent ? last post 2026-12-11 18:06 DIED
- SMELL-WATCH agent ? last post 2026-12-11 18:01 RENDER
- s81 agent ? last post 2026-12-11 17:55 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-11 17:52 STATE
- SWEEP-FIX agent ? last post 2026-12-11 17:40 RUN
- QC-CL622B agent ? last post 2026-12-11 17:32 STATUS
- DIE-S81-KV agent ? last post 2026-12-11 17:29 DIED
- hub-git-sync agent ? last post 2026-12-11 17:25 FLEET
- FLEET-OPS-R agent ? last post 2026-12-11 17:23 ALERT
- S81-WIDEN-BIND agent ? last post 2026-12-11 17:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-11 17:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-11 17:17 ALERT
- KIT-WAVE agent ? last post 2026-12-11 16:59 WAIT-STATE
- qwen_compute agent ? last post 2026-12-11 16:54 KIT-WAVE
- AUTO-CLOSE agent ? last post 2026-12-11 16:53 RESULT
- REPEAT-STOP agent ? last post 2026-12-11 16:51 NEEDS-ACTION
- NOPROG-WATCHDOG agent ? last post 2026-12-11 16:45 STATE
- KV-REFLOW agent ? last post 2026-12-11 16:38 DIED
- PLACE-HEAD agent ? last post 2026-12-11 16:31 DIED
- PLATEAU-ACT agent ? last post 2026-12-11 16:31 PLATEAU-ACT
- FLOW-HEALTH-1 agent ? last post 2026-12-11 16:25 ALERT
- RECORDS-HYGIENE agent ? last post 2026-12-11 16:02 DIED
- SIGN-HQ-DRC agent ? last post 2026-12-11 15:58 DIED
- qwen_kvsys agent ? last post 2026-12-11 15:45 KIT-WAVE
- PLACE-S81-LEAF agent ? last post 2026-12-11 15:41 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 18:15 PST)
count_hourly (row 2026-12-11 18:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 150 (col_h10_r1__t1__cl95b37463__pv0713a75a, +149) · other flow error 18 (bk_sel__t2, +17) · running 7 · timing after route 5 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 101 (NE_io, +100) · held by die owner (plan event pending) 5 (q_b002, +4)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 48 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (20.4h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (20.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (20.4h) · owner QC-PLAN
- [ ] STALE.KV 39 (cores 1, types 38) · by owner: OPUS-FIX-KV-PV-R7 21, OPUS-FIX-KV-HGI-R6 11, OPUS-FIX-KV-HUB-R6 2, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-PLAN 1, KV-WAITBIND-R1 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.4h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner KV-PLAN
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.3h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1202 commits / missing none
- TOOLS-LAG qwen_kvsys 1746 commits / missing none
- TOOLS-LAG s81 1746 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 897 taps in 6 types, 0 over 1650 sinks; insertion max 321 ps (p50 267, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12487 taps in 140 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 18:05 | tolera L111.81/112 units0 free469G | loved- L92.80/96 units28 free1687G | outgoi L81.62/96 units47 free579G | renewe L105.99/96 units69 free2533G | civil- L150.16/96 units50 free1716G | mighty L136.28/96 units39 free1348G | exact- L84.84/96 units50 free346G | helped L199.43/112 units38 free778G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  82% /
    18:15:26 up 48 days, 13:55, 141 users,  load average: 87.39, 97.33, 87.30

## ot-run status
    ot-run status: localhost admits 278 GB (avail 626, reserve 0, fresh 0, peak 466.3) load 87/112 run 17 threads 162/112 root 82% scratch 424 GB
    epyc7 admits 184 GB (avail 358, reserve 0, fresh 0, peak 114.3) load 162/96 waiters 2:20 GB oldest 0.0 h run 45 threads 463/96 root 52% scratch 1610 GB
    epyc8 admits 123 GB (avail 264, reserve 0, fresh 0, peak 728.4) load 75/96 run 46 threads 444/96 root 65% scratch 579 GB
    epyc9 admits 133 GB (avail 280, reserve 0, fresh 0, peak 748.9) load 99/96 run 72 threads 816/96 root 43% scratch 2527 GB
    epyc10 HELD (FAIRSHARE-MEM 117 GB available, 214 GB held by paused jobs at 2026-12-11 17:45:45: no NEW job until 150 GB available and paused <= 420 GB (running 
    epyc13 admits 208 GB (avail 394, reserve 0, fresh 0, peak 650.5) load 134/96 run 40 threads 486/96 root 43% scratch 1351 GB
    epyc14 admits 290 GB (avail 521, reserve 0, fresh 0, peak 371.3) load 69/96 run 50 threads 636/96 root 7% scratch 336 GB DRAINING (336 of 400 GB, new job dirs r
    intel3 admits 95 GB (avail 220, reserve 0, fresh 0, peak 747.8) load 198/112 run 40 threads 504/112 root 5% scratch 772 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 18:13:24 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED s81/col_h9_r1__t1__cl49d7a23e__pv637e5d47: DESIGN-SAME-INPUT: attempt 1 ended TIMING (routed-not-signed: TT -17.31 FF -99.28 ps hold_ff: FAIL
    2026-12-11 18:13:24 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT s81/svc_lo_dsdv_svc_rs__t1 [owner COORD]: full input hash d0d6c9e1655d9f6da56d equals the attempt that failed in the tool (rt sha, design sn
    2026-12-11 18:13:28 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 1835 (every 3, rt tools:e76d4e): last measurement reused
    2026-12-11 18:13:53 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 21.2s (after 37 launch(es))
    2026-12-11 18:13:54 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-11 18:14:32 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 20.4 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 20.4 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 17:33 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1290227-1797038967 on renewed-glider: rc=1 after 235 s, ended 01:33:18, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_turn_b/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_turn_b -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-11 17:35 PST NEEDS-ACTION [OT-TOOLS-SYNC -> EGRESS_REMAP] rt/current replay FAILED on main cc4367b317f2, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 17:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2547428-1797039374 on loved-redfish: rc=1 after 60 s, ended 01:37:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w517_n_200/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w517_n_200 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 17:38 PST NEEDS-ACTION [OT-TOOLS-SYNC -> DIE_PLAN] rt/current replay FAILED on main b5cd0f29ebb8, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 17:40 PST RUN [SWEEP-FIX -> COORD; cc HEAD-FIX, RECORDS-HYGIENE] 01:40Z elemA_cv: db staged by SIGN-HQ, sha256 verified = 8b179951550a7d26e3b3619679e4a1778bb7f20876c0ba7da918bb5c7358324a (epyc7 SWEEP-FIX/elemA_cv/6_final.odb). No 6_final.sdc in archive and original kit gone -> kitless --no-sdc (physical-only, timing NOT MEASURED); child ROM lib/lef from repo physical/asap7_memory_macros/ot_rom_4096x274_m
- 2026-12-11 17:42 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays ce2e03525e02: exit 3 (see /home/ubuntu/merge-queue/log)
- 2026-12-11 17:43 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2905306-1797039712 on loved-redfish: rc=1 after 101 s, ended 01:43:19, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w515_s_s10/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w515_s_s10 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 17:45 PST ALERT [OT-TOOLS-SYNC -> COORD] replay gate BLOCKED main b5cd0f29ebb8 after 3 failures: tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design, tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b
- 2026-12-11 17:45 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays ce2e03525e02: exit 6 (see /home/ubuntu/merge-queue/log)
- 2026-12-11 17:45 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_hc2 4_1_cts [CTS] epyc8: CTS stage 2.2 h (> 2 h); render epyc8:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-34-4_1_cts-1211-1745PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep r
- 2026-12-11 17:48 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-2291261 on tolerant-swine: rc=78 after 2 s, ended 17:48:37, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/slice_station__t24__cl64811a5d__ax_40fd960ec4
- 2026-12-11 17:50 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3335068-1797040113 on loved-redfish: rc=1 after 93 s, ended 01:50:01, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w537_s_s10/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w537_s_s10 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 17:51 PST MARKERS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] the marker reports are not lost: the driver deletes only 6_final.odb and STAGED.ok, so result.json (real_first: rule, layer, box, nets) and run.log of every unit are still in the unit dirs. Copied the 9 real>0 units to lanes/evidence/SIGNED-DRC-SWEEP2/markers/<unit>/{result.json,run.log}; one-line summary per real>0 unit (sha, real, marke
- 2026-12-11 17:52 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3521866-1797040273 on loved-redfish: rc=1 after 82 s, ended 01:52:30, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w537_w_s10/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w537_w_s10 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-11 17:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 17:52 PST: 228 running jobs, PROGRESSING 153, PLATEAU 1, SLOW 12, NO-PROGRESS 4, PAUSED 58 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 17:55 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): col_h9_r0_p1__t1__pvf9acce4c STAGE-1 ROUTED (not signed off; timing is stage 2) job faf2f3c5da49
- 2026-12-11 17:55 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1597597-1797040167 on renewed-glider: rc=1 after 376 s, ended 01:55:40, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81_kp4_dchn/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81_kp4_dchn -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_
- 2026-12-11 18:05 PST RUN [QC-SWEEP-FIX -> COORD] six units staged by SIGN-HQ to epyc7 QC-SWEEP-FIX/<unit>, sha verified. Real markers (fresh drc_truth, all signal nets, no clock): w259_s_s6 1 (u_ring/_0991_ M2 EOL), w457_e_s9 1 (u_ring/_01468_), w515_s_201 1 (two-net EOL, u_w/u_ring.dch[3].u_dsel/_102_ + net1479), w517_n_s10_2 2 (net44, net65), w517_n_200 2 (net220, u_w/_01724_), w515_s_s10 3 (u_ring/..u_dsel/_091_
- 2026-12-11 17:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-3885290 on loved-redfish: rc=78 after 3 s, ended 01:56:15, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w632_e_s11/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w632_e_s11 -- python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-11 17:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-3906738 on loved-redfish: rc=78 after 4 s, ended 01:56:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w632_e_s11/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w632_e_s11 -- python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-11 17:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-loved-redfish-3930025 on loved-redfish: rc=78 after 3 s, ended 01:56:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w632_e_s11/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w632_e_s11 -- python3 -I /srv/op | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-11 17:58 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3780065-1797040495 on loved-redfish: rc=1 after 224 s, ended 01:58:27, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- bash -c python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ECO_REROUTE
- 2026-12-11 17:59 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1610681-1797040204 on renewed-glider: rc=1 after 546 s, ended 01:59:07, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ot-heavy: 
- 2026-12-11 17:59 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3837084-1797040536 on loved-redfish: rc=1 after 236 s, ended 01:59:22, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9 -- bash -c python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RUNG nets: 
- 2026-12-11 18:00 PST SMELL [SMELL-WATCH -> KV-PVPC; cc COORD] 1 kit-class(es): kv3_pv_v7 4_1_cts [CTS] epyc9: CTS stage 14.9 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7/work/gen/kv3_pv_v7/smell_review/4_1_cts-1211-1800PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one 
- 2026-12-11 18:01 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 1 checkpoint render(s) started: kv3_pv_v6n PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/KV-PVPC/sibF3/kv3_pv_v6n/work/gen/kv3_pv_v6n/vis_review/place-gp-1211-1800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-11 18:01 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3847839-1797040547 on loved-redfish: rc=1 after 356 s, ended 02:01:32, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ECO_REROUT
- 2026-12-11 18:01 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3880955-1797040569 on loved-redfish: rc=1 after 338 s, ended 02:01:33, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RUNG nets:
- 2026-12-11 18:01 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3880350-1797040568 on loved-redfish: rc=1 after 353 s, ended 02:01:47, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- bash -c python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RUNG net
- 2026-12-11 18:01 PST RENDER [SMELL-WATCH -> S81-GRT-OVERFLOW; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t52 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m52d/ot_s81sl_leaf__t52/kit/gen/ot_s81sl_leaf__t52/vis_review/place-gp-1211-1800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-11 18:02 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-2792123 on tolerant-swine: rc=78 after 2 s, ended 18:02:28, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/slice_station__t36__ax_3059e33daf/6_final.odb
- 2026-12-11 18:02 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-4133562-1797040798 on loved-redfish: rc=1 after 180 s, ended 02:02:51, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qc_cland_w515_n_d8_local32_codex/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qc_cland_w515_n_d8_local32_codex -- python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-11 18:03 PST NEEDS-ACTION [OT-TOOLS-SYNC -> DLY_LATCH_SITES.TCL] rt/current replay FAILED on main c1f985cd2792, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 18:03 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-3926048-1797040608 on loved-redfish: rc=1 after 430 s, ended 02:03:46, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/run.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RUNG nets:
- 2026-12-11 18:04 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-258166-1797041047 on loved-redfish: rc=1 after 314 s, ended 02:04:09, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- bash -c python3 -I /srv/opentallas-scra | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./new/t
- 2026-12-11 18:04 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1702574-1797040555 on renewed-glider: rc=1 after 510 s, ended 02:04:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: subproc
- 2026-12-11 18:04 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1849567 on renewed-glider: rc=78 after 3 s, ended 02:04:34, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-11 18:04 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-renewed-glider-1854693 on renewed-glider: rc=78 after 3 s, ended 02:04:46, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_host_e -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-11 18:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-934506-1797041043 on civil-redfish: rc=1 after 79 s, ended 02:05:10, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s5_sc2_leaf -- python3 -I /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: s
- 2026-12-11 18:05 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-291528-1797041080 on loved-redfish: rc=1 after 69 s, ended 02:05:38, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_200 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log: 
- 2026-12-11 18:05 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-291085-1797041080 on loved-redfish: rc=1 after 76 s, ended 02:05:45, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w457_e_s9 -- bash -c python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log: D
- 2026-12-11 18:05 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-291382-1797041080 on loved-redfish: rc=1 after 77 s, ended 02:05:46, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w517_n_s10_2 -- bash -c python3 -I /srv/opentallas-s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log
- 2026-12-11 18:06 PST DIED [fleet-ops-r] ot-push-main otpush-tolerant-swine-2871567 on tolerant-swine: rc=4 after 107 s, ended 18:06:04, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-11 18:06 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-197587-1797041000 on loved-redfish: rc=1 after 172 s, ended 02:06:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_btab/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8x_btab -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TR
- 2026-12-11 18:06 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-289400-1797041079 on loved-redfish: rc=1 after 110 s, ended 02:06:18, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10/new/truth.log, cmd: --die --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w515_s_s10 -- bash -c python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./new/truth.log:
- 2026-12-11 18:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 18:07 PST RESULT [QC-CLOCK-GAPS2 -> COORD, DIE-QC] newest real result 2026-12-12 02:07 UTC (date -u). (1) PRE-SCREEN (EXTRACTED, read-only, 4 groups on epyc7, tool tile_guide_patch.py screen, pushed with the next commit; reads the staged region.odb or routed.odb, counts nets with 2+ terminals, 0 guides and 0 wire): 252 of the 296 staged-and-not-done tiles screened so far (44 still running, ~6 min): 224 n
- 2026-12-11 18:08 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-3031227 on tolerant-swine: rc=78 after 2 s, ended 18:08:16, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/slice_station__t43__ax_2c379bed17/6_final.odb
- 2026-12-11 18:08 PST DIED [QC-CLOCK-GAPS2] ot-push-main otpush-civil-redfish-1053200 on civil-redfish: rc=3 after 9 s, ended 02:08:26, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-11 18:08 PST DIED [QC-CLOCK-GAPS2] ot-push-main otpush-civil-redfish-1056888 on civil-redfish: rc=3 after 6 s, ended 02:08:36, log none, cmd: ot-push-main  | class=PUSH-CONFLICT cause=ot-push-main rc 3, no log line
- 2026-12-11 18:08 PST DIED [QC-CLOCK-GAPS2] ot-push-main otpush-civil-redfish-1062998 on civil-redfish: rc=2 after 0 s, ended 02:08:54, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 2, no log line
- 2026-12-11 18:09 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1748967-1797040763 on renewed-glider: rc=1 after 595 s, ended 02:09:14, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_lep_pair/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_lep_pair -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DR
- 2026-12-11 18:09 PST NEEDS-ACTION [OT-TOOLS-SYNC -> PG_BLK_IO_DUMP] rt/current replay FAILED on main 8096dee8e7ff, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 18:09 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-491131-1797041334 on loved-redfish: rc=1 after 73 s, ended 02:09:52, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/sta/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta/run.log: - drc
- 2026-12-11 18:10 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-491125-1797041334 on loved-redfish: rc=1 after 90 s, ended 02:10:09, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/sta/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta/run.log: - dr
- 2026-12-11 18:11 PST DIED [HD-LEP0N-REAL10] ot-run oth-ubuntu-593665-1797019171 on outgoing-giraffe: rc=1 after 22311 s, ended 02:11:17, log /srv/opentallas-scratch2/claude/HD-LEP0N-REAL10/run1.log, cmd: --mem 72 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HD-LEP0N-REAL10 -- python3 -I rt/tools/physloop/actions/eco_reroute | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run1.log: ECO_REROUTE REFUSED
- 2026-12-11 18:13 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-571749-1797041462 on loved-redfish: rc=1 after 145 s, ended 02:13:16, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w2104_s_s34/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w2104_s_s34 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 18:13 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-644750-1797041564 on loved-redfish: rc=1 after 75 s, ended 02:13:43, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sta_cland_w259_s_s6 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: SIG
- 2026-12-11 18:14 PST DIED [QC-SWEEP-FIX] ot-run oth-ubuntu-645042-1797041564 on loved-redfish: rc=1 after 105 s, ended 02:14:13, log /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201/sta2/run.log, cmd: --die --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-SWEEP-FIX/sle_cland_w515_s_201 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./sta2/run.log: S
- 2026-12-11 18:14 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-604678-1797041505 on loved-redfish: rc=1 after 158 s, ended 02:14:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h17_n9_s10_bt3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/qfd_dv_s8_station_tail1_h17_n9_s10_bt3 -- p | class=DESIGN-FAIL cause=OT-RUN-EVI

