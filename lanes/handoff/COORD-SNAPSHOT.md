# COORD snapshot 2026-12-09 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5a22ce979056
- 2026-12-09 02:57 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BASHENV] claude/fleet-shim-bashenv-1209@e6aaf08d461 -> main 5adc790751c -> c6352d73e46, no-ff merge, tags flow-20261117-zv-*. Gate: remote gate record from civil-redfish 2026-12-09 10:56 UTC on main 5adc790751c: 2 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_auto_clean.py test_terminated_hosts.py. Lane FLEET-SHIM-BASHENV.
- 2026-12-09 03:11 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@4be7cfdcdc5 -> main c6352d73e46 -> 1882b0c8dff, no-ff merge, tags flow-20261117-zw-*. Gate: remote gate record from renewed-glider 2026-12-09 11:11 UTC on main c6352d73e46: 29 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm physical/die_plan/hbm_arch_cores physical/die_plan/qwen_compute
- 2026-12-09 03:55 PST MERGED [MERGE-QUEUE -> FLEET-SHIM-BIN] claude/fleet-shim-bin-1209@738abab1cb0 -> main 1882b0c8dff -> a4a606841b9, no-ff merge, tags flow-20261117-zx-*. Gate: gate record from hub 2026-12-09 03:52 PST on main 1882b0c8dff: 2 test file(s) pass (+16 source dir(s) the tests name: physical/die_plan/hbm/cores/harden physical/die_plan/hbm_arch_cores physical/die_plan/hbm_arch_cores/sm physical/die_plan

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- FAIL-ROUTE-1115 agent ? last post 2026-12-09 10:28 NEEDS-LANE
- S81-XG-NARROW agent ? last post 2026-12-09 10:24 DIED
- MERGE-QUEUE agent ? last post 2026-12-09 10:22 STATE
- PLACE-S81-DSDV agent ? last post 2026-12-09 10:18 DIED
- SMELL-WATCH agent ? last post 2026-12-09 10:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-09 10:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-09 10:15 NOTICE
- TABLE-AUTO agent ? last post 2026-12-09 10:12 STATE
- PLACE-KV-HUB agent ? last post 2026-12-09 10:11 STATE
- MERGE-QUEUE-1 agent ? last post 2026-12-09 10:07 STATE
- qwen_compute agent ? last post 2026-12-09 10:06 KIT-WAVE
- S81-SERDES2 agent ? last post 2026-12-09 10:04 R32
- HEAD-FIX agent ? last post 2026-12-09 10:03 DIED
- kw43-wave-1109n agent ? last post 2026-12-09 10:02 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-09 09:52 STATE
- PLACE-KV agent ? last post 2026-12-09 09:50 DIED
- s81_head agent ? last post 2026-12-09 09:47 KIT-WAVE
- DIE-S81-KV agent ? last post 2026-12-09 09:43 T2ATT-C-ROW
- REPEAT-STOP agent ? last post 2026-12-09 09:42 NEEDS-ACTION
- ac2watch, agent ? last post 2026-12-09 09:30 WATCH
- s81 agent ? last post 2026-12-09 09:30 KIT-WAVE
- OT-TOOLS-SYNC agent ? last post 2026-12-09 09:19 ALERT
- STACK-TOOLS agent ? last post 2026-12-09 09:18 STATE
- VIEW-CANARY agent ? last post 2026-12-09 09:17 ALERT
- FLOW-CANARY-R2 agent ? last post 2026-12-09 09:00 VERDICT
- FLEET-OPS-R agent ? last post 2026-12-09 08:53 ALERT
- PLACE-KV-HGI agent ? last post 2026-12-09 08:43 STATE
- KV-AREA agent ? last post 2026-12-09 08:40 FT-RESEAT-ROW
- DIE-S1-OTHERS agent ? last post 2026-12-09 08:28 DIED
- QC-STAGE agent ? last post 2026-12-09 08:12 HANDOFF
- PLACE-KV-PC agent ? last post 2026-12-09 08:12 PC-PLACE-7
- KV-AREA-HUB agent ? last post 2026-12-09 08:10 PC-DROP-ROW
- HOLD-OVERDUE agent ? last post 2026-12-09 08:09 ALERT
- TOKEN-PAIR agent ? last post 2026-12-09 07:59 DIED
- PLACE-KV-PV agent ? last post 2026-12-09 07:56 STATE
- AUTO-CLOSE agent ? last post 2026-12-09 07:53 RESULT
- KV-HG-STAGES agent ? last post 2026-12-09 07:44 ANSWERS
- KIT-WAVE agent ? last post 2026-12-09 07:41 WAIT-STATE
- PLACE-S81-LEAF agent ? last post 2026-12-09 07:32 DIED
- PLATEAU-ACT agent ? last post 2026-12-09 07:31 PLATEAU-ACT
- PLACE-KV, agent ? last post 2026-12-09 07:30 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-09 10:30 PST)
count_hourly (row 2026-12-09 10:05): signed any plan 635 | current plan 478 | deferred re-sign 37 (head 3, kv 2, qc 27, s81 5) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_eng_rr_h0, dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 143 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +142) · timing after route 105 (col_h10_r1__t1__cl95b37463__pv0713a75a, +104) · other flow error 45 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +44) · cancelled (superse
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · signed (count pending) 1 (hd_serdes) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 59/69 signed · open: signed record held from the count (C-PARENT-PAIR) 6 (qfd_qc_su_lane_w_l0, qfd_qc_su_lane_w_l1, qfd_qc_su_lane_w_l4, +3) · no kit-wave row 4 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1, qfd_qc_su_lane_w_l2, +1)
- [ ] FAIL.QC.TYPES 93/126 signed · kit rows: held by die owner (plan event pending) 12 (cbx_q10__cl94a12200_h, +11) · cancelled (superseded) 8 (cbf_q00_s2, +7) · running 5 · running (lint advisory) 1 (coll_core)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 48 (kv3_hg_v1__r889141819, +47) · cancelled (superseded) 34 (kv3_hg, +33) · other flow error 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 8 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 7 (cores 1, types 6) · by owner: S81-INT-R3 6, S81-CORES 1
  - core dsdv_eng_rr_h0 · no kit-wave row · owner S81-CORES
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (88.2h) · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:09 (81.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom QUEUE-CANCELLED @ 2026-12-06 01:19 (81.2h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (56.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · FAIL place FLOW @ 2026-12-07 06:35 (51.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (40.6h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (66.6h) · owner unowned
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 1 (cores 1, types 0) · by owner: unowned 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (88.2h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 847 commits / missing none
- TOOLS-LAG qwen_kvsys 1391 commits / missing none
- TOOLS-LAG s81 1391 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 766 taps in 5 types, 5 over 1650 sinks; insertion max 457 ps (p50 266, p90 282), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 21374 taps in 214 types, 229 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-09 10:05 | tolera L147.23/112 units0 free534G | loved- L137.34/96 units53 free1476G | outgoi L191.36/96 units60 free1320G | renewe L183.13/96 units70 free3575G | civil- L191.16/96 units44 free2968G | mighty L1.34/96 units14 free3614G | exact- L132.33/96 units65 free2053G | helped L150.03/112 units34 free2103G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  355G   90G  80% /
    10:30:29 up 46 days,  6:10, 209 users,  load average: 117.71, 126.15, 133.39

## ot-run status
    ot-run status: localhost admits 117 GB (avail 378, reserve 0, fresh 0, peak 337.9) load 118/112 run 28 threads 270/112 root 80% scratch 519 GB
    epyc7 admits 221 GB (avail 415, reserve 0, fresh 0, peak 397.3) load 177/96 waiters 1:73 GB oldest 45.3 h run 53 threads 510/96 root 55% scratch 1523 GB
    epyc8 admits 236 GB (avail 438, reserve 0, fresh 0, peak 430) load 182/96 waiters 1:49 GB oldest 45.2 h run 55 threads 486/96 root 70% scratch 1508 GB
    epyc9 admits 208 GB (avail 395, reserve 0, fresh 0, peak 332.9) load 168/96 waiters 1:66 GB oldest 39.5 h run 63 threads 626/96 root 45% scratch 3577 GB
    epyc10 admits 129 GB (avail 273, reserve 0, fresh 0, peak 936.8) load 207/96 run 41 threads 408/96 root 58% scratch 2965 GB
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 72 GB (avail 186, reserve 0, fresh 0, peak 176.5) load 172/96 run 66 threads 518/96 root 7% scratch 2009 GB
    intel3 admits 274 GB (avail 487, reserve 0, fresh 0, peak 230.6) load 136/112 run 33 threads 392/112 root 4% scratch 2095 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-09 10:29:53 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-09 10:29:56 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-09 10:30:01 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-09 10:30:08 PST AUTOPILOT: KIT-WAVE REAP-PROBE live: refresh started in the background for 1 root(s) (cache age 574 s)
    2026-12-09 10:30:08 PST AUTOPILOT: KIT-WAVE REAP-PROBE prog: refresh started in the background for 1 root(s) (cache age 573 s)
    2026-12-09 10:30:08 PST AUTOPILOT: KIT-WAVE REAP-DEAD SILENT s81|ot_s81sl_leaf__t32|b8fcfc133f6f1: unit active, no output for 272 min; alive: intel2:2645921,intel2:2645944,intel2:2649122; progressing 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-09 09:20 PST WATCH [S81-SERDES2 timer] padeco2-t2 unit=inactive |padeco2-t12 unit=inactive |t3-route |t14-pmagap 0 |t14-stg 5_3_fillcell.log 1 |t15a212-record 1 0 |t3-redo unit=active stage=2_floorplan.odb fail=0 ||
- 2026-12-09 09:30 PST KIT-WAVE [s81] -> S81 die owner (COORD): 2 event(s): col_h10_r1__t1__cl95b37463__pv799da6f8 STAGE-1 ROUTED (not signed off; timing is stage 2) job 8cb46fba6608; col_h10_r1__t1__cl95b37463__pv799da6f8 STAGE-2 LAUNCHED (timing pass of the ROUTED kit)
- 2026-12-09 09:30 PST WATCH [ac2watch, epyc7] /srv/opentallas-scratch2/claude/ot-jobs/ot_s81sl_leaf__t15-route-loved-redfish-1958272-1796632517/work/s2close: gone
- 2026-12-09 09:30 PST NOTICE [NOPROG-WATCHDOG -> S81-ALLFIX-INT, COORD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t5_1207183307/gen/svc_lo_dsdv_svc_rs__t5 (epyc9 oth-ubuntu-3688455-1796711856 4_1_cts, job 33.6 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (15009/15009 lines). Not cance
- 2026-12-09 09:31 PST SMELL [SMELL-WATCH -> SIGN-QC-HEAD; cc COORD] 1 kit-class(es): hd_ctl s2close.queue14 [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/HEAD-FIX/clkspot-v2/hd_ctl/hd_ctl/smell_review/s2close.queue14-1209-0931PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancell
- 2026-12-09 09:32 PST RENDER [SMELL-WATCH -> PLACE-S81-SVC; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t4_att PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t4att_T4Q/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/place-gp-1209-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/
- 2026-12-09 09:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2_T2C/gen/svc_hi_dsdv_svc_rs__t2/vis_review/place-gp-1209-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job end
- 2026-12-09 09:33 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: svc_hi_dsdv_svc_rs__t2 PLACE-GP: WNS -96619.2 ps, TNS -292050944, 29367 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2_T2C/gen/svc_hi_dsdv_svc_rs__t2/vis_review/place-gp-1209-0930P
- 2026-12-09 09:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 279 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 138, 'NO-DATA': 19, 'KEEP': 40, 'PROGRESS': 15, 'PAUSED': 61}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 dsdv_slice_lepw_mus_C__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 13.3 h] REPORT-ONLY: lane-own kit (S; epyc9 svc_lo_dsdv_svc_rs__t1 4_1_cts
- 2026-12-09 09:30 PST NOTICE [NOPROG-WATCHDOG -> S81-ALLFIX-INT] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t5_1207183307/gen/svc_lo_dsdv_svc_rs__t5 (epyc9 oth-ubuntu-3688455-1796711856 4_1_cts, job 33.6 h): no new non-iteration log line for 6.0 h; last meaningful line 6.0 h ago (15009/15009 lines). Not cancelled (l
- 2026-12-09 09:34 PST PROGRESS [PLACE-KV] both C5 examples are past the point where they stopped last night. kv3_hub_Wi: synthesis done 07:53, no FAIL_PREFLOOR and no guard-module lint stop this time (kit generated today from exbind/view on rt c8c81d3173db; guard NOT switched off, nothing changed by me), in floorplan metrics since 08:52. kv3_pv_v12e: floorplan + PDN done 09:11 (bays), global placement running (overf
- 2026-12-09 09:42 PST DIED [PLACE-S81-DSDV] ot-run oth-ubuntu-3366324-1796807177 on loved-redfish: rc=2 after 30953 s, ended 17:42:05 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spk/gen/dsdv_slice_lepe_mu_C__t1.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spk/gen/dsdv_slice_lepe_mu_C__t1 -- bash -c pyth | class=ROUTE-FAIL ca
- 2026-12-09 09:42 PST NEEDS-ACTION [REPEAT-STOP -> HEAD-100, COORD] s81_head/hd_st_n3_transit BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|plan geometry / site; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock hd_st_n3_transit place` (or `*`) names it
- 2026-12-09 09:43 PST T2ATT-C-ROW [DIE-S81-KV] clean plan of record + t2_att in slot 1512 x 1857.6 + variant C macro sites (98), 32 core taps moved, 124 covered die taps re-sited (mean 33 um), root tap moved 34.6 um: static die check (G0) PASS, 0 errors. Plan (examples only, not published): lanes/evidence/DIE-S81-KV/plan_s81_t2att_C_rebound.json sha 7267f22838ed. 100 um tap-sink radius not re-derived (needs block pl
- 2026-12-09 09:45 PST SMELL [SMELL-WATCH -> PLACE-KV; cc COORD] 1 kit-class(es): kv3_hgi_v5 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/PLACE-KV/hgi/v5D/kv3_hgi_v5/smell_review/4_1_cts-1209-0945PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-09 09:46 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): cbn_q01__cldd6ea846 4_1_cts [CTS] epyc10: post-CTS hold -126 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbn_q01__cldd6ea846-2197603-4_1_cts-1209-0945PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; th
- 2026-12-09 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 4 flagged of 275 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 1, 'YOUNG': 130, 'NO-DATA': 19, 'KEEP': 36, 'PROGRESS': 17, 'PAUSED': 69}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 dsdv_slice_lepw_mus_C__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 13.5 h] REPORT-ONLY: lane-own kit (S; epyc9 svc_lo_dsdv_svc_rs__t1 4_1_cts
- 2026-12-09 09:47 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_st_n3_transit FAIL PLAN (plan geometry / site @place: FAIL_route make exit 2: 3_5_place_dp.log: [ERROR DPL-0033] detailed placement checks failed during check placement.) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_st_n3_transit/attempt_4/gen/h
- 2026-12-09 09:48 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 1eaa36ee76 owner COORD s81_head/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: 1 item(s) failed and not answered: hd_st_n3_transit. Owner: post RESULT or ACK naming 1eaa36ee76 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-12-09 09:50 PST DIED [PLACE-KV] ot-run oth-ubuntu-2538932-1796830898 on outgoing-giraffe: rc=2 after 7773 s, ended 17:50:49, log /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/work/gen/kv3_hub_Wi/otw_place.out, cmd: --mem 64 --threads 16 --dir /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/work/gen/kv3_hub_Wi --hosts epyc8 --no-spill --prior | class=SETUP cause=KIT_PREFLIGHT SKIP macr
- 2026-12-09 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-09 09:52 PST: 252 running jobs, PROGRESSING 196, PLATEAU 12, SLOW 12, NO-PROGRESS 5, PAUSED 27 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-09 09:50 PST STATE [PLACE-KV-HUB] FAIL-PLACE kv3_hub_Wi (log /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/work/gen/kv3_hub_Wi/otw_place.out; /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/work/gen/kv3_hub_Wi/FAIL_PREFLOOR )
- 2026-12-09 09:54 PST CHAIN-ENDED [PLACE-KV-HUB] kv3_hub_Wi unit placekv-ex-kv3-hub-Wi ended; STATE, log tails, pictures saved in lanes/evidence/PLACE-KV/pv/c5ex/kv3_hub_Wi
- 2026-12-09 09:56 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q01__cld9ff4c40 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,clock_tap_empty,col_v,partial_face,pin_reg_max,pin_reg_p90,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs
- 2026-12-09 10:00 PST STATE [PLACE-KV-HUB] TOOLS kv3_hub_Wi rt 3be43ff8b72a (contains 5086fbb9cb0) die_bays.tcl cb821a1fd12f die_bays.py e03b965af38a m9_tappads.tcl a323a3746330 stack13.py 9325df8f0dc9 plan 2448abac9e8fc6a6 label EXAMPLES-ONLY, EQUIVALENCE PENDING
- 2026-12-09 10:01 PST SMELL [SMELL-WATCH -> PLACE-S81-DSDV; cc COORD] 1 kit-class(es): dsdv_slice_lepe_mu_C__t1 3_3_place_gp [PLACE] epyc7: placement density 1.0868 (> 0.8); render epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spnh/gen/dsdv_slice_lepe_mu_C__t1/smell_review/3_3_place_gp-1209-1000PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the 
- 2026-12-09 10:01 PST SMELL [SMELL-WATCH -> QC-PUB; cc COORD] 1 kit-class(es): slw_fe_v1__clfe325744__cl08d14f0d 5_1_grt [SILENT] epyc8: log silent 1.2 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/QC-PUB/west-fe-cl08d14f0d-a3-station-1208/cont/gen/slw_fe_v1__clfe325744__cl08d14f0d/smell_review/5_1_grt-1209-1000PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-09 10:01 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-115767-1796727708 on renewed-glider: rc=143 after 111611 s, ended 18:01:53 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t1_1207183759/gen/svc_lo_dsdv_svc_rs__t1.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave
- 2026-12-09 10:02 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 4 kit-class(es): sle_hc2 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-21-4_1_cts-1209-1000PST (rendering) | slw_su_c__cl92142dac 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render epyc10:/srv/opentallas-scratc
- 2026-12-09 10:02 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3688455-1796711856 on renewed-glider: rc=143 after 127492 s, ended 18:02:23 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs__t5_1207183307/gen/svc_lo_dsdv_svc_rs__t5.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wav
- 2026-12-09 10:00 PST STATE [PLACE-KV-HUB] PLAN-AUDIT kv3_hub_Wi defects 18 (channel / edge / overlap / seat-under-core / tap-on-core: 0) picture /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/audit/kv3_hub_Wi.png
- 2026-12-09 10:01 PST STATE [PLACE-KV-HUB] OVERLAY kv3_hub_Wi positions-only type overlay /srv/opentallas-scratch2/claude/PLACE-KV/pv/hubwi_adp_overlay.json sha a2a2df61f1b3 (type_overlay.py check OK before launch)
- 2026-12-09 10:01 PST STATE [PLACE-KV-HUB] NOTE kv3_hub_Wi OT_BIND_PLAN_CHECK=0 for this private example (kit_rtl.plan_bind is the wave kit plan bind; the view bind is checked against the view plan by stage bind)
- 2026-12-09 10:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t2 5_1_grt [GRT] epyc7: overflow 18073 at iteration 10 (> 1000 at iteration >= 10); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t2_T2C/gen/svc_hi_dsdv_svc_rs__t2/smell_review/5_1_grt-1209-1000PST (rendering). Early trigger (OWNER 04:1x): 
- 2026-12-09 10:02 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3659411-1796711766 on renewed-glider: rc=143 after 127614 s, ended 18:02:54 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/svc_lo_dsdv_svc_rs_w__t1_1207183644/gen/svc_lo_dsdv_svc_rs_w__t1.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43
- 2026-12-09 10:03 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SERDES2, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: serdes__t3 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_wstage/gen/serdes__t3/vis_review/place-gp-1209-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-09 10:03 PST DIED [HEAD-FIX] ot-run oth-ubuntu-249925-1796839416 on loved-redfish: rc=1 after 13 s, ended 18:03:43, log /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_spn_eshim_tx_l.log, cmd: --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/spotfix/hd_spn_eshim_tx_l --hosts epyc7 --no-spill -- bash /srv/opentall | class=SETUP cause=sha256sum: /srv/opentallas-scratch2/claude/HEAD-FIX/
- 2026-12-09 10:03 PST DIED [S81-XG-NARROW] ot-run oth-ubuntu-1752936-1796839425 on tolerant-swine: rc=2 after 7 s, ended 10:03:48, log none, cmd: --mem 16 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-XG-NARROW/wt2 -- bash /srv/opentallas-scratch2/claude/S81-XG-N | class=SETUP cause=died after 7 s with no log: the command failed at start (rc 2)
- 2026-12-09 10:04 PST SMELL [SMELL-WATCH -> PLACE-S81-SVC; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: svc_hi_dsdv_svc_rs__t4_att PLACE-GP: WNS -420185.0 ps, TNS -4300839936, 86116 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/kits/t4att_T4Q/gen/svc_hi_dsdv_svc_rs__t4_att/vis_review/place-gp-1209-0930PST. Early trigger: start the structural fi
- 2026-12-09 10:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 269 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 3, 'YOUNG': 126, 'NO-DATA': 21, 'KEEP': 35, 'PROGRESS': 17, 'PAUSED': 64}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 dsdv_slice_lepw_mus_C__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 13.8 h] REPORT-ONLY: lane-own kit (S; epyc9 svc_lo_dsdv_svc_rs__t1 4_1_cts
- 2026-12-09 10:04 PST R32 [S81-SERDES2 -> COORD] serdes t3 out of stage 2: the only old t3 stage-2-derived job on any allowed host was the AUTO-CLOSE register-first copy gen__s2r0 (intel2, GRT 5h55m, ot-run unit oth-ubuntu-3639755-1796817671, ot-run client pid 3634833, container dpkit-serdes__t3-3640977 id f03d3138fb4e): PAUSED (docker pause on that exact container id; not killed, resumable with docker unpause f03d3
- 2026-12-09 10:06 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): coll_ft__cla4a25d77 signoff FAIL TIMING (routed: TT 132.23 FF -116.56 ps hold_ff: FAIL WNS -10.30 ps < 0) job 2a85e404ac3b
- 2026-12-09 10:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-09 10:11 PST STATE [PLACE-KV-HUB] PG-MACRO kv3_hub_Wi macros left out of the PG macro grid by the generator (pdn.tcl PG-CORECONN-2 skipped lines): 0
- 2026-12-09 10:11 PST STATE [PLACE-KV-HUB] KIT kv3_hub_Wi /srv/opentallas-scratch2/claude/PLACE-KV/pv/c5ex/kv3_hub_Wi/work/gen/kv3_hub_Wi stack13=yes max_layer=M9 bays_hook=1 kit_die_bays.tcl=cb821a1fd12f pad_hook=1 (in hold_repair_pre.tcl) preflight_rc=0
- 2026-12-09 10:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 586 unsigned rows, 14 changed since 2026-12-09 09:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-09 10:15 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l6/qfd_qc_su_lane_w_l6_w3b7dc5 (epyc9 oth-ubuntu-819546-1796790812 5_1_grt, job 13.7 h): repair_Viol best 81 vs 81 before window: < 2 % in 6 h; repair_Viol best 81 last 81 rows 68 | before-window best 81, window best 81. Not cancelled (lane-own kit, COORD 11-
- 2026-12-09 10:16 PST SMELL [SMELL-WATCH -> SIGN-S81; cc COORD] 1 kit-class(es): 6_final.odb pg_check [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-09 10:16 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t57 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/b57-growN2/ot_s81sl_leaf__t57/kit/gen/ot_s81sl_leaf__t57/vis_review/grt-1209-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-09 10:17 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: bk_sel__t2 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/bk_sel__t2/attempt_3/gen/bk_sel__t2/vis_review/grt-1209-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log the
- 2026-12-09 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-09 10:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 264 containers {'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 122, 'NO-DATA': 22, 'KEEP': 36, 'PROGRESS': 16, 'PAUSED': 65}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 qfd_qc_su_lane_w_l6_w3b7dc5 5_1_grt [NO-PROGRESS: repair_Viol best 81 vs 81 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (Q; epyc10 hd_lep0N 5_1_grt [G
- 2026-12-09 10:15 PST NOTICE [NOPROG-WATCHDOG -> QC-STAGE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l6/qfd_qc_su_lane_w_l6_w3b7dc5 (epyc9 oth-ubuntu-819546-1796790812 5_1_grt, job 13.7 h): repair_Viol best 81 vs 81 before window: < 2 % in 6 h; repair_Viol best 81 last 81 rows 68 | before-window best 81, window best 81. Not cancelled (lane-own kit, COORD 11-
- 2026-12-09 10:18 PST DIED [S81-XG-NARROW] ot-run oth-ubuntu-1974214-1796839713 on tolerant-swine: rc=2 after 571 s, ended 10:18:00, log /srv/opentallas-scratch2/claude/S81-XG-NARROW/log/gen3.log, cmd: --mem 16 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-XG-NARROW/wt3 -- bash /srv/opentallas-scratch2/claude/S81-XG-N | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scrat
- 2026-12-09 10:18 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 1eaa36ee76 s81_head/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: 1 item(s), no RESULT/ACK from COORD in 30 min: hd_st_n3_transit. COORD: start or assign a lane for this class; this relay does not repeat (class 1eaa36ee76).
- 2026-12-09 10:18 PST DIED [PLACE-S81-DSDV] ot-run oth-ubuntu-1389391-1796831159 on loved-redfish: rc=2 after 9166 s, ended 18:18:27 env=wave+0, log /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spnh/gen/dsdv_slice_lepe_mu_C__t1.launch2.log, cmd: --priority die --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PLACE-S81-DSDV/le.spnh/gen/dsdv_slice_lepe_mu_C__t1 | class=TOOL-TRACEBACK caus
- 2026-12-09 10:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current e42ec662881d != hub 755b864ee0ae. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-09 10:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) 
- 2026-12-09 10:24 PST DIED [S81-XG-NARROW] ot-run oth-ubuntu-2881156-1796840331 on tolerant-swine: rc=2 after 317 s, ended 10:24:05, log /srv/opentallas-scratch2/claude/S81-XG-NARROW/log/gen3.log, cmd: --mem 16 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-XG-NARROW/wt3 -- bash /srv/opentallas-scratch2/claude/S81-XG-N | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scrat
- 2026-12-09 10:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 1eaa36ee76 s81_head/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: 1 item(s), no RESULT/ACK from COORD in 40 min: hd_st_n3_transit. COORD: start or assign a lane for this class; this relay does not repeat (class 1eaa36ee76).

