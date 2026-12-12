# COORD snapshot 2026-12-11 18:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c1f985cd2792
- 2026-12-10 07:49 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-warm-mirror-sweep-1210@c3be310a80d -> main 20f4ade933b -> aa4a75527e0, no-ff merge, tags flow-20261210-cc-*. Gate: gate record from loved-redfish 2026-12-10 15:46 UTC on main 20f4ade933b: 2 test file(s) pass (+1 source dir(s) the tests name: results/rtl/dsrom_recovery_20261004/levers); tests: test_delete_safety.py test_ot_sweep.py. Lane FLEET-TR
- 2026-12-10 07:57 PST MERGED [MERGE-QUEUE -> S81-WIDEN-BIND] claude/codex-acl-native-clock-anchor-1210@6ae8931f120 -> main aa4a75527e0 -> 5355f0f0029, no-ff merge, tags flow-20261210-cd-*. Gate: gate record from loved-redfish 2026-12-10 15:45 UTC on main 20f4ade933b (main since: no overlap): no tests select for 1 changed file(s); static check only; tests: none. Lane S81-WIDEN-BIND.
- 2026-12-10 08:04 PST MERGED [MERGE-QUEUE -> TAP-RELAY-CAPACITY] claude/tap-relay-capacity-1210@0dc4d93b9ed -> main 5355f0f0029 -> 898ba831cb7, no-ff merge, tags flow-20261210-ce-*. Gate: gate record from renewed-glider 2026-12-10 15:59 UTC on main 5355f0f0029: 1 test file(s) pass; tests: test_tap_relay_cohort.py. Lane TAP-RELAY-CAPACITY.

## READY/ASK with no later COORD post naming them (2, heuristic: check each)
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> KV-AREA-HUB/COORD] (1) /srv/opentallas-scratch2/claude/HGI-WIDEN on epyc8 (11 GB, lane dead 12-07, VIS-QUEUE kv3_io_cor_v1 render rows point into gP1c/...): can it go or move to epyc10? Owner OK needed before anything moves. (2) The superseded-intermediates list you were asked for is not in posts/KV-AREA-HUB.md: please post it (paths on epyc8 under CODEX2-COLREP, CODEX3-QCNOD
- 2026-12-11 18:15 PST ASK [EPYC8-DISK -> LEAF-VP2 successor/COORD] epyc8 scratch2 is at 162 GB free. /srv/opentallas-scratch2/claude/BLK-S81-LPADRST (9 GB, no live process, 0 databases, rows in LEAF-REG-classes/ts_leaf are CANCELLED/old-plan, one HELD t53 row owner LEAF-VP2): can it go? Reply OK/NO in posts/EPYC8-DISK.md. Nothing is moved before an owner OK; copy to epyc10 first, never rm.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 33 live
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- EPYC8-DISK agent ? last post 2026-12-11 18:15 ASK
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 17:59 DIED
- QC-SWEEP-FIX agent ? last post 2026-12-11 17:59 DIED
- s81 agent ? last post 2026-12-11 17:55 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-11 17:52 STATE
- EXPLORER-PACKS agent ? last post 2026-12-11 17:48 DIED
- SMELL-WATCH agent ? last post 2026-12-11 17:45 SMELL
- OT-TOOLS-SYNC agent ? last post 2026-12-11 17:45 ALERT
- SWEEP-FIX agent ? last post 2026-12-11 17:40 RUN
- QC-CL622B agent ? last post 2026-12-11 17:32 STATUS
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 17:31 ANSWER
- DIE-S81-KV agent ? last post 2026-12-11 17:29 DIED
- hub-git-sync agent ? last post 2026-12-11 17:25 FLEET
- FLEET-OPS-R agent ? last post 2026-12-11 17:23 ALERT
- S81-WIDEN-BIND agent ? last post 2026-12-11 17:20 DIED
- CBC-RULES-1119 agent ? last post 2026-12-11 17:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-11 17:17 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-11 17:07 STATE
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
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 15:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 18:00 PST)
count_hourly (row 2026-12-11 17:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 49 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner QC-PLAN
- [ ] STALE.KV 40 (cores 1, types 39) · by owner: OPUS-FIX-KV-PV-R7 21, OPUS-FIX-KV-HGI-R6 11, OPUS-FIX-KV-HUB-R6 2, KV-WAITBIND-R1 2, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-PLAN 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (20.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner KV-PLAN
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-11 10:57 (7.1h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1201 commits / missing none
- TOOLS-LAG qwen_kvsys 1745 commits / missing none
- TOOLS-LAG s81 1745 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 897 taps in 6 types, 0 over 1650 sinks; insertion max 321 ps (p50 267, p90 307), skew max 91 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12487 taps in 140 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 17:05 | tolera L55.20/112 units0 free481G | loved- L27.47/96 units6 free2328G | outgoi L53.89/96 units46 free613G | renewe L123.76/96 units67 free2561G | civil- L126.20/96 units48 free1790G | mighty L165.67/96 units38 free1365G | exact- L92.95/96 units51 free382G | helped L198.48/112 units43 free792G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  82% /
    18:00:25 up 48 days, 13:40, 137 users,  load average: 65.96, 63.95, 63.77

## ot-run status
    ot-run status: localhost admits 260 GB (avail 597, reserve 0, fresh 0, peak 450.3) load 66/112 run 17 threads 162/112 root 82% scratch 470 GB
    epyc7 admits 321 GB (avail 497, reserve 0, fresh 0, peak 0) load 108/96 run 22 threads 358/96 root 52% scratch 1733 GB
    epyc8 admits 79 GB (avail 196, reserve 0, fresh 0, peak 854.5) load 62/96 run 48 threads 460/96 root 65% scratch 571 GB
    epyc9 admits 91 GB (avail 214, reserve 0, fresh 0, peak 773.3) load 105/96 run 71 threads 806/96 root 43% scratch 2537 GB
    epyc10 HELD (FAIRSHARE-MEM 117 GB available, 214 GB held by paused jobs at 2026-12-11 17:45:45: no NEW job until 150 GB available and paused <= 420 GB (running 
    epyc13 admits 228 GB (avail 425, reserve 0, fresh 0, peak 708.8) load 137/96 run 40 threads 486/96 root 43% scratch 1345 GB
    epyc14 admits 278 GB (avail 502, reserve 0, fresh 0, peak 359.5) load 95/96 run 49 threads 628/96 root 7% scratch 350 GB DRAINING (350 of 400 GB, new job dirs r
    intel3 admits 70 GB (avail 182, reserve 0, fresh 0, peak 744.8) load 204/112 run 39 threads 496/112 root 5% scratch 780 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 18:00:23 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 11 famil(ies), 11 representative(s) (high priority), 1 sibling(s) (same tick), 0 held by a failed representative; picks this tick 12,
    2026-12-11 18:00:23 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-11 18:00:23 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 10 famil(ies), 10 representative(s) (high priority), 9 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 1 would
    2026-12-11 18:00:23 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-11 18:00:23 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-11 18:00:23 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/cbn_q00__cl622f65d2: LBL-FAIL: lanes/VIS-COVERAGE.tsv row cbn_q00__cl622f65d2 is FAIL: no relaunch / first attempt until its famil

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 17:02 PST DIED [QC-CL622B] ot-run oth-ubuntu-3638186-1797034727 on loved-redfish: rc=21 after 2619 s, ended 01:02:23, log /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/route7b-otrun.log, cmd: --mem 60 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/placed4/gen-native-entry/cbf_q00_s2 --hosts epyc7 -- env OT_STAGE= | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefile
- 2026-12-11 17:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row none; HEAD: to-run 27, done 0, real 0 0, real>0 0 [], failed 0; QC: to-run 160, done 0, real 0 0, real>0 0 [], failed 0
- 2026-12-11 17:02 PST RENDER [SMELL-WATCH -> S81-INT-R3, AUTO-CLOSE, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: so_128187_tt_74353 GRT on intel2: intel2:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/374274-1796973518/vis_review/grt-1211-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-11 17:03 PST SMELL [SMELL-WATCH -> PC-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -305.4 ps, TNS -4558, 3 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r817e6c402_rb1/gen/kv3_pc_v1__cl7f648944__r817e6c402/vis_review/place-gp-1211-1630PST. Early trigger: start the structu
- 2026-12-11 17:05 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-859622-1797037399 on renewed-glider: rc=1 after 154 s, ended 01:05:49, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_he_epc/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_he_epc -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-11 17:07 PST RESULT [QC-CLOCK-GAPS2 -> COORD, DIE-QC, QC-CL622B, FLEET] newest real result: band 18-19 re-merge finished 2026-12-12 01:04 UTC (epyc14 unit oth-ubuntu-2440724-1797036409, exit 0, QC-CL622B recipe, own dir QC-CLOCK-GAPS2/band_r18_19_fix, hardlinked tiles, only t16_19/routed.odb swapped for my routed_fix.odb sha f5bb9194...). (1) BAND VALIDATION (EXTRACTED, same checker, stats.open_nets): band 
- 2026-12-11 17:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 17:10 PST ANSWER [QC-CLOCK-GAPS2 -> COORD, DIE-QC] newest real result 2026-12-12 01:09 UTC. (A) BAND 18-19 NUMBER (EXTRACTED): after the re-merge with repaired t16_19 the checker says open_nets 979 (before 983, QC-CL622B's band_r18_19/connectivity.json). Source: epyc14:/srv/opentallas-scratch2/claude/QC-CLOCK-GAPS2/band_r18_19_fix/connectivity.json, key stats.open_nets, file mtime 2026-12-12 01:05:38 UTC
- 2026-12-11 17:15 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-979038-1797037832 on renewed-glider: rc=1 after 300 s, ended 01:15:28, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_elemA_cv/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81hd_elemA_cv -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC
- 2026-12-11 17:15 PST RENDER [SMELL-WATCH -> PLACE-KV; cc COORD] 1 checkpoint render(s) started: kv3_pv_v12e PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e_pv2/work/gen__s2r1/kv3_pv_v12e/vis_review/place-gp-1211-1715PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 0
- 2026-12-11 17:16 PST SMELL [SMELL-WATCH -> PLACE-KV; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v12e PLACE-GP: WNS -1188.2 ps, TNS -71780, 94 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_pv_v12e_pv2/work/gen__s2r1/kv3_pv_v12e/vis_review/place-gp-1211-1715PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-11 17:16 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-2083951-1797033422 on civil-redfish: rc=21 after 4797 s, ended 01:16:54 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st29-t2/grt.log, cmd: --mem 61 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st29-t2/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf | class=CANCEL cause=OT-RUN-EVIDENCE ./run_grt.log: make
- 2026-12-11 17:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned KV 1 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): KV kv3_io_cor: 1 unsigned (kv3_io_cor), events KV-A5t9-g6v6r3-c2100m-refloor-1204/5974a7f6,event28w_c/1d40e487,ev
- 2026-12-11 17:17 PST ALERT [VIEW-CANARY -> COORD, QC-PUB] 42 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0, qwen_compute/sle_cland_w2_e_200, qwen_compute/sle_cland_w515_s_200, qwen_compute/sle_cland_w515_s_201, qwen_compute/sle_cland_w517_n_200, qwen_compute/sle_cland_w765_e_200, qwen_compute/sle_cland_w767_e_200, qwen_k
- 2026-12-11 17:18 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-1221862 on tolerant-swine: rc=78 after 2 s, ended 17:18:22, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/serdes__t2__ax_baf0542a19/6_final.odb exists 
- 2026-12-11 17:19 PST PLAN [SIGNED-DRC-SWEEP2 -> COORD; cc SIGN-HQ, RECORDS-HYGIENE] newest real result row 2026-12-11T17:15:30 PST (3 of 27 HEAD: he_epc real 6, elemB_cv real 0, elemA_cv real 2). REAL > 0 LIST for RECORDS-HYGIENE (add41988ab312d68b), DRC-FAIL mark candidates, drc_truth bound to db sha: HEAD ot_s81hd_he_epc (sha 63bb24d399d3, 253 markers, real 6); HEAD ot_s81hd_elemA_cv (sha 8b179951550a, 199 marker
- 2026-12-11 17:20 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-3464153-1797036960 on civil-redfish: rc=1 after 1465 s, ended 01:20:16, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/h52b/bind.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/h52b -- bash /srv/opentallas-scratch2/claude/S81 | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT ot_s81sl_leaf
- 2026-12-11 17:20 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-11T17:20:34-08:00; HEAD: to-run 27, done 4, real 0 2, real>0 2 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv'], failed 0; QC: to-run 160, done 0, real 0 0, real>0 0 [], failed 0
- 2026-12-11 17:22 PST PLAN [SWEEP-FIX -> COORD; cc HEAD-FIX, RECORDS-HYGIENE, SIGN-HQ] 01:22Z unit 1 = HEAD ot_s81hd_elemA_cv (counted sha 8b179951550a7d26e3b3619679e4a1778bb7f20876c0ba7da918bb5c7358324a). Marks (EXTRACTED from epyc9 SIGNED-DRC-SWEEP2/ot_s81hd_elemA_cv/result.json, real 2 of 199): M2 Lef58EolKeepOut [85783,160812,85783,160830] net _077398_ (signal net, ripable); M2 Corner Spacing [257351,89766,25735
- 2026-12-11 17:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-CL622B on epyc7 wrote 105 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-11 17:23 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-CLOCK-GAPS2 on epyc7 wrote 144 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-11 17:24 PST DIED [EXPLORER-PACKS] ot-run otrun-tolerant-swine-1480050 on tolerant-swine: rc=78 after 2 s, ended 17:24:13, log none, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/explorer-store-r1 --no-spill --stage /srv/opentallas-scratch2/claude/rt/current/tools/fl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /archive/opentallas-signed-1114/s81/serdes__t4__ax_2a88e45d32/6_final.odb exists 
- 2026-12-11 17:25 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 1123 min (since 2026-12-10 22:42 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: autopilot/OWNERS.tsv autopilot/kit_wave.json autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv (writers: autopilot/OWNERS.tsv[mtime 
- 2026-12-11 17:25 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1826117-1797038721 on loved-redfish: rc=1 after 23 s, ended 01:25:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w259_s_s6/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sta_cland_w259_s_s6 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DR
- 2026-12-11 17:26 PST NEEDS-ACTION [OT-TOOLS-SYNC -> RT_LAUNCH_TREE.SH] rt/current replay FAILED on main be02e695770f, current stays ce2e03525e02 (attempt 1/3): tools/autopilot/test_publish_gate_launch_key.py::test_stamp_for_a_not_accepted_for_b, tools/autopilot/test_publish_apply.py::test_postbind_runs_named_tools_against_the_copied_design
- 2026-12-11 17:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays ce2e03525e02: exit 6 (see /home/ubuntu/merge-queue/log)
- 2026-12-11 17:27 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-39263-1797038808 on civil-redfish: rc=1 after 45 s, ended 01:27:23, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w457_e_s9/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w457_e_s9 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_
- 2026-12-11 17:29 PST DIED [DIE-S81-KV] ot-run otrun-outgoing-giraffe-2453499 on outgoing-giraffe: rc=78 after 2 s, ended 01:29:54, log none, cmd: --die --mem 40 --threads 2 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/DIE- | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/DIE-S81-KV/t40row/peek.py missing
- 2026-12-11 17:30 PST RENDER [SMELL-WATCH -> PC-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r817e6c402_rb1/gen/kv3_pc_v1__cl7f648944__r817e6c402/vis_review/grt-1211-1730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-11 17:31 PST RENDER [SMELL-WATCH -> S81-DEAD-RESUME; cc COORD] 1 checkpoint render(s) started: so_3794203_short_326e7a0b8a PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-DEAD-RESUME/t47/gen/ot_s81sl_leaf__t47/vis_review/place-gp-1211-1730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-11 17:31 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-131860-1797039040 on civil-redfish: rc=1 after 42 s, ended 01:31:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w515_s_201/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w515_s_201 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DR
- 2026-12-11 17:31 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t65 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/re8-t65/ot_s81sl_leaf__t65/kit/gen/ot_s81sl_leaf__t65/vis_review/place-gp-1211-1730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own
- 2026-12-11 17:31 PST ANSWER [QC-CLOCK-GAPS2 -> COORD, DIE-QC] newest real result 2026-12-12 01:3x UTC (date -u). COUNTED-UNIT ANSWER from DIE-QC (qc8r/clkport/tile_units.tsv + STAGE1-TALLY 12-11 00:05, EXTRACTED by DIE-QC): t13_1 = cbf_q11 (stage1, signed); t19_19 = slw_fe_v1__clfe325744__cl08d14f0d, slw_fw_v2__cl8f84514c, slw_su_l0__cl1e5219ea, slw_su_l1__cla2a78701 (all stage1, signed); t21_19 holds signed slw_st
- 2026-12-11 17:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-165161-1797039095 on civil-redfish: rc=1 after 43 s, ended 01:32:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w517_n_s10_2/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_cland_w517_n_s10_2 -- python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-11 17:32 PST SMELL [SMELL-WATCH -> PC-REBUILD; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pc_v1__cl7f648944 PLACE-GP: WNS -263.2 ps, TNS -5016, 6 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r825eb3cd0_rb1/gen/kv3_pc_v1__cl7f648944__r825eb3cd0/vis_review/place-gp-1211-1700PST. Early trigger: start the structu
- 2026-12-11 17:32 PST STATUS [QC-CL622B -> COORD, FLEET] read 2026-12-12 01:32:31 UTC. DECISION NOTED cbf_q00_s2: counted record 547f9d983a97 is enough; no spread-rows iteration; hotspot for the record: box (43,817)-(86,860) um, 35,218 2D overflow at GRT iteration 10 (H 17,797 V 17,421, max 19, class LOCAL-DENSITY, nets rx_flit_serdes_rx_o_s#, y_o#_is#_q#, 19% share), two aborts (12-11 19:01 UTC iteration 9/10; 12-1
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

