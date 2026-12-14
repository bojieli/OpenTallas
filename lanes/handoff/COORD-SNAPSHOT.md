# COORD snapshot 2026-12-14 02:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 089f41bea057

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 27 live
- KV-LANE-REC-A agent ? last post 2026-12-14 02:25 DIED
- S81-DIEBAYS-RERUN agent ? last post 2026-12-14 02:22 DIED
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-14 02:19 STATE
- CBC-RULES-1119 agent ? last post 2026-12-14 02:17 HOURLY
- S81-SVC-DSDV-LANE agent ? last post 2026-12-14 02:17 DIED
- SMELL-WATCH agent ? last post 2026-12-14 02:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-14 02:15 STATE
- KV-PV3E-F8 agent ? last post 2026-12-14 02:10 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-14 01:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-14 01:50 STATUS
- S81-SIGNOFF-OTHER-LANE agent ? last post 2026-12-14 01:47 DIED
- S81-COL-LANE agent ? last post 2026-12-14 01:37 DIED
- AUTO-CLOSE agent ? last post 2026-12-14 01:30 RESULT
- MERGE-QUEUE agent ? last post 2026-12-14 01:22 STATE
- LEAF-T15-PAD-HITS agent ? last post 2026-12-14 01:08 DIED
- KV-PC-A1 agent ? last post 2026-12-14 01:08 DIED
- PLATEAU-ACT agent ? last post 2026-12-14 00:46 PLATEAU-ACT
- KV-AREA-R59 agent ? last post 2026-12-14 00:45 DIED
- KV-PV-DESTACK agent ? last post 2026-12-14 00:28 DIED
- S81-LANE agent ? last post 2026-12-14 00:26 DIED
- FLEET-OPS-R agent ? last post 2026-12-14 00:22 ALERT
- VIEW-CANARY agent ? last post 2026-12-14 00:18 ALERT
- CODEX3-HICHAIN agent ? last post 2026-12-14 00:12 DIED
- KV-LANE agent ? last post 2026-12-14 00:12 DIED
- KV-PV6-FRESH agent ? last post 2026-12-14 00:12 DIED
- KV-PC agent ? last post 2026-12-14 00:12 DIED
- S81-DSDV-EXEC agent ? last post 2026-12-14 00:05 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-14 02:30 PST)
count_hourly (row 2026-12-14 02:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · timing after route 1 (slw_su_c__cl19bb38ef) · other flow error 1 (slw_su_c__cl92142dac)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 14 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (74h) · owner QC-PUB
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (842.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (76.6h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (76.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (75.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (46.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (7.4h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1270 commits / missing none
- TOOLS-LAG qwen_kvsys 1814 commits / missing none
- TOOLS-LAG s81 1814 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 134 taps in 1 types, 0 over 1650 sinks; insertion max 282 ps (p50 269, p90 279), skew max 52 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11794 taps in 133 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-14 02:05 | tolera L63.40/112 units0 free82G | loved- L69.72/96 units22 free230G | outgoi L104.03/96 units38 free145G | renewe L131.48/96 units50 free159G | civil- L58.19/96 units5 free536G | mighty L44.82/96 units26 free615G | exact- L48.02/96 units18 free176G | helped L5.90/112 units2 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  360G   85G  81% /
    02:30:21 up 50 days, 22:10, 127 users,  load average: 66.31, 66.04, 64.84

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 32 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 303 GB (avail 541, reserve 0, fresh 0, peak 365.9) load 69/96 run 19 threads 230/96 root 55% scratch 227 GB
    epyc8 admits 168 GB (avail 333, reserve 0, fresh 0, peak 449.4) load 101/96 run 40 threads 412/96 root 66% scratch 111 GB
    epyc9 admits 23 GB (avail 110, reserve 0, fresh 0, peak 485.2) load 163/96 run 50 threads 472/96 root 68% scratch 158 GB
    epyc10 admits 657 GB (avail 766, reserve 0, fresh 0, peak 46.4) load 50/96 run 5 threads 222/96 root 65% scratch 526 GB
    epyc13 admits 591 GB (avail 680, reserve 0, fresh 0, peak 189.1) load 36/96 run 28 threads 258/96 root 32% scratch 600 GB
    epyc14 admits 381 GB (avail 660, reserve 0, fresh 0, peak 181.7) load 52/96 run 16 threads 248/96 root 8% scratch 149 GB
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 1022 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 02:24 --disk 20 GB
    ot-run status: BLOCKED 577 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 02:2
    ot-run status: BLOCKED 366 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 02:27 --disk 20 GB (default); localhost: scratch disk /srv/o
    ot-run status: BLOCKED 361 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 02:20 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB f
    ot-run status: BLOCKED 299 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h10_r2__t1__cl99efd374__pv9ae398c2/col_h10_r2__t1__cl99efd374
    ot-run status: BLOCKED 297 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898/col_h9_r0_p3__t1__cl8ce9

## KIT-WAVE (autopilot log, last 6)
    2026-12-14 02:27:12 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 44.5s (after 32 launch(es))
    2026-12-14 02:27:13 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 81 hold(s), 0 without owner/eta (HOLD-NO-TERM), 68 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-14 02:27:13 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 35 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-14 02:27:13 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 202 hold(s), 0 without owner/eta (HOLD-NO-TERM), 197 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-14 02:27:13 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-14 02:27:21 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 76.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 76.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-14 00:41 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_svc_hi_dsdv_svc_rs__t3_rs: FAILED: setup: RESTORE: no gain: margin -2770.31 -> -2631.47, failing ends 21319 -> 21328 (7754 setup ends, 13565 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -2812.31, "setup_ends_below_gate": 7754, "internal_hold_wns_ps": -512.67, "internal_hold_ends": 13565, "
- 2026-12-14 00:43 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-3288206-1797234758 on renewed-glider: rc=1 after 3049 s, ended 08:43:23, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t38.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t38 -- e | class=DESIGN-FAIL cause=DRC_TRUTH 
- 2026-12-14 00:45 PST DIED [KV-AREA-R59] ot-run otrun-civil-redfish-8782 on civil-redfish: rc=78 after 2 s, ended 08:44:23, log /srv/opentallas-scratch2/claude/KV-AREA-R59/kits/kv3_hub_C/spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-AREA-R59/kits/kv3_hub_C/work --hosts epyc10 --stage /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /srv/opentall
- 2026-12-14 00:45 PST DIED [KV-AREA-R59] ot-run otrun-civil-redfish-18316 on civil-redfish: rc=78 after 1 s, ended 08:44:57, log /srv/opentallas-scratch2/claude/KV-AREA-R59/kits/kv3_hub_C/spec/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-AREA-R59/kits/kv3_hub_C/work --hosts epyc10 --stage /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: --stage path /srv/opental
- 2026-12-14 00:45 PST SMELL [SMELL-WATCH -> S81-SVC-EXEC; cc COORD] 1 kit-class(es): lo_rs__t6_td0 3_5_place_dp [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/S81-SVC-EXEC/lo_rs__t6_td0/gen/svc_lo_dsdv_svc_rs__t6/smell_review/3_5_place_dp-1214-0045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running 
- 2026-12-14 00:46 PST PLATEAU-ACT [PLATEAU-ACT -> CODEX-VISUAL-REVIEW; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): 1704307 epyc14 oth-ubuntu-1373822-1797186450: DRT flat but low (40 violations, best fell 0.0 % (< 5 %) over the last 11 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-14 00:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 27 · 31 registered arms running (includes analysis and queued trials), 3939 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0027]
- 2026-12-14 00:46 PST RENDER [SMELL-WATCH -> GRT-LOCALDENSITY; cc COORD] 1 checkpoint render(s) started: kv3_pv_v4ne PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/GRT-LOCALDENSITY/v4ne_spread/work/gen/kv3_pv_v4ne/vis_review/place-gp-1214-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 0
- 2026-12-14 00:47 PST RENDER [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 checkpoint render(s) started: kv3_pv_v4e GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7d35/kv3_pv_v4e/work/gen/kv3_pv_v4e/vis_review/grt-1214-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-
- 2026-12-14 00:47 PST SMELL [SMELL-WATCH -> GRT-LOCALDENSITY; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v4ne PLACE-GP: WNS -593.0 ps, TNS -94967, 258 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/GRT-LOCALDENSITY/v4ne_spread/work/gen/kv3_pv_v4ne/vis_review/place-gp-1214-0045PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-14 00:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 133 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'YOUNG': 60, 'NO-DATA': 32, 'KEEP': 9, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2370445 s2close.queue [NO-PROGRESS: no new non-iteration log line for 12.5 h] REPORT-ONLY: lane-own kit (P; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no 
- 2026-12-14 00:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-13T23:10:06-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 140, real 0 36, real>0 81 ['sta_cland_w259_s_s6'
- 2026-12-14 00:49 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2309024-1797235970 on outgoing-giraffe: rc=1 after 2216 s, ended 08:49:40, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pv4cfde03b/dt/ot.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pv4cfde03b -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/ot.log: DRC_
- 2026-12-14 00:55 PST STATE [S81-SVC-DSDV-LANE -> COORD] ANSWER to BLOCKER-PUSH rs__t2_att (S81-DRT-DIVERGING): HEALTHY SO FAR, FALLING, but projected above the stop limit; decision at iteration 10. Read-only from 5_1_grt.tmp.log (epyc13, container dpkit-svc_hi_dsdv_svc_rs__t2_att-1342747, up ~1 h, unit oth-ubuntu-1340157-1797233737), EXTRACTED 00:49: GRT ran two phases. Phase 1 (clock-only): 'OT congestion iteratio
- 2026-12-14 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 00:52 PST: 113 running jobs, PROGRESSING 98, PLATEAU 1, SLOW 5, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 00:54 PST DIED [LEAF-T15-PAD-HITS] ot-run otrun-tolerant-swine-1238913 on tolerant-swine: rc=78 after 2 s, ended 00:54:46, log /srv/opentallas-scratch2/claude/LEAF-T15-PAD-HITS/intel2/otrun.log, cmd: --mem 120 --threads 4 --disk 2 --hosts intel2 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/LEAF-T15-PAD-HITS/intel2 -- | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scra
- 2026-12-14 00:55 PST DIED [LEAF-T15-PAD-HITS] ot-run oth-ubuntu-234926-1797238544 on civil-redfish: rc=127 after 5 s, ended 08:55:47, log /srv/opentallas-scratch2/claude/LEAF-T15-PAD-HITS/epyc10/otrun.log, cmd: --mem 120 --threads 4 --disk 5 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/LEAF-T15-PAD-HITS/epyc10 -- | class=SETUP cause=OT-RUN-EVIDENCE ./scan.log: bash: line 1: open
- 2026-12-14 00:58 PST DIED [COL-CREDIT] ot-run oth-ubuntu-2357338-1797235996 on outgoing-giraffe: rc=1 after 2696 s, ended 08:58:05, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pvd7af8531/dt/ot.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pvd7af8531 -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/ot.log: DRC_
- 2026-12-14 01:00 PST RENDER [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 1 checkpoint render(s) started: so_363190_short_7649176604 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-TRIM/v7_export/vis_review/place-gp-1214-0100PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, n
- 2026-12-14 01:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 133 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 61, 'NO-DATA': 33, 'KEEP': 10, 'PROGRESS': 20}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2370445 s2close.queue [NO-PROGRESS: no new non-iteration log line for 12.8 h] REPORT-ONLY: lane-own kit (P; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no
- 2026-12-14 01:08 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: no rt/current ; epyc10: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-14 01:08 PST DIED [KV-PC-A1] ot-run oth-ubuntu-2691007-1797226639 on civil-redfish: rc=137 after 12668 s, ended 09:08:19, log /srv/opentallas-scratch2/claude/KV-PC-A1/kv3_pc_v1__cl4ea58a5c__r877307f5d_rb1/launch.log, cmd: --mem 64 --threads 16 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PC-A1/kv3_pc_v1__cl4ea58a5c__r877307f5d_rb1/gen | class=OOM cause=bash: line 2: 2691007 Killed 
- 2026-12-14 01:08 PST DIED [LEAF-T15-PAD-HITS] ot-run oth-ubuntu-250056-1797238588 on civil-redfish: rc=137 after 714 s, ended 09:08:19, log /srv/opentallas-scratch2/claude/LEAF-T15-PAD-HITS/epyc10/otrun.log, cmd: --mem 120 --threads 4 --disk 5 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/LEAF-T15-PAD-HITS/epyc10 -- | class=OOM cause=OT-RUN-EVIDENCE ./otrun.log: bash: line 2: 250
- 2026-12-14 01:08 PST DIED [S81-COL-LANE] ot-run oth-ubuntu-190580-1797238438 on civil-redfish: rc=137 after 868 s, ended 09:08:19, log /srv/opentallas-scratch2/claude/S81-COL-LANE/rr_pva2e3974f/dt/ot.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-LANE/rr_pva2e3974f -- python3 -I /srv/opent | class=OOM cause=OT-RUN-EVIDENCE ./dt/ot.log: bash: line 2: 190580
- 2026-12-14 01:13 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-47192-1797236567 on renewed-glider: rc=1 after 3046 s, ended 09:13:29, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t52.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t52 -- e | class=DESIGN-FAIL cause=DRC_TRUTH ma
- 2026-12-14 01:14 PST DIED [KV-PV3E-F8] ot-run oth-ubuntu-1164149-1797230679 on renewed-glider: rc=21 after 8974 s, ended 09:14:07, log /srv/opentallas-scratch2/claude/KV-PV3E-F8/armA/work/gen/launch3.out, cmd: --priority die --mem 96 --disk 16 --threads 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV3E-F8/armA/work/gen/kv3_pv_v3e -- ba | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Ma
- 2026-12-14 01:15 PST SMELL [SMELL-WATCH -> S81-LANE; cc COORD] 1 kit-class(es): trialB 6_report [SILENT] epyc14: log silent 1.2 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S81-LANE/bksel_fin/trialB/smell_review/6_report-1214-0115PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets t
- 2026-12-14 01:16 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC/kv3_pc_v1__cl23f6a148/work/gen/kv3_pc_v1__cl23f6a148/vis_review/place-gp-1214-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-14 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 01:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: no rt/current ; epyc10: ot-run backend check failed
- 2026-12-14 01:27 PST STATE [CODEX-VISUAL-REVIEW -> S81-LANE] ATTN S81-LANE R8 wall/t67DRT561B finished EXTRACTED R8 t67 561 private full runner rc 0, stage1 ROUTED NOT SIGNED. Final ODB SHA eae410242e329c3e9db327711bf81bddd50984e71dac7079d7fd6a8a8383c396 on epyc9:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/wall/retry/drt/t67/kit. No publication. [R8-1797240434218958385_wall_t67DRT561B]
- 2026-12-14 01:30 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_pv_v8e: FAILED: setup: RESTORE: no gain: margin -294.37 -> -375.52, failing ends 9723 -> 10163 (1260 setup ends, 8463 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -336.37, "setup_ends_below_gate": 1260, "internal_hold_wns_ps": -204.6, "internal_hold_ends": 8463, "port_hold_ends_parent"
- 2026-12-14 01:30 PST SMELL [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 kit-class(es): kv3_pv_v12 abstract_exact [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7t1200/kv3_pv_v12/work/gen/kv3_pv_v12/smell_review/abstract_exact-1214-0130PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runni
- 2026-12-14 01:31 PST RENDER [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 2 checkpoint render(s) started: so_606711_short_8e630de200 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-TRIM/exp_kv3_pv_v2n/vis_review/place-gp-1214-0130PST | so_1945687_short_7649176604 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-TRIM/v7_export/vis_review/grt-1214-0130PST (floorplan.png, density.png, SMELL.txt with th
- 2026-12-14 01:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 118 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 42, 'NO-DATA': 34, 'KEEP': 10, 'PROGRESS': 24}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2370445 s2close.queue [NO-PROGRESS: no new non-iteration log line for 13.3 h] REPORT-ONLY: lane-own kit (P; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no
- 2026-12-14 01:37 PST DIED [S81-COL-LANE] ot-run oth-ubuntu-481314-1797239480 on civil-redfish: rc=1 after 1600 s, ended 09:37:57, log /srv/opentallas-scratch2/claude/S81-COL-LANE/rr_pva2e3974f/dt/ot.log, cmd: --priority die --mem 80 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-COL-LANE/rr_pva2e3974f -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/ot.log: DRC_TRUTH mar
- 2026-12-14 01:41 PST DIED [COL-CREDIT] ot-run oth-ubuntu-296422-1797239611 on loved-redfish: rc=1 after 1696 s, ended 09:41:41, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pv11b73b67/dt/ot.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pv11b73b67 -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/ot.log: DRC_TRUT
- 2026-12-14 01:43 PST DIED [COL-CREDIT] ot-run oth-ubuntu-308184-1797239635 on loved-redfish: rc=1 after 1763 s, ended 09:43:13, log /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pvcb7f0079/dt/ot.log, cmd: --priority die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/padfix/pvcb7f0079 -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt/ot.log: DRC_TRUT
- 2026-12-14 01:45 PST RENDER [SMELL-WATCH -> KV-AREA-R59; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wi PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch3/claude/KV-AREA-R59-kit/kv3_hub_Wi/work/gen/kv3_hub_Wi/vis_review/place-gp-1214-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-14 01:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 28 · 30 registered arms running (includes analysis and queued trials), 3940 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0028]
- 2026-12-14 01:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 121 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 45, 'NO-DATA': 34, 'KEEP': 10, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2370445 s2close.queue [NO-PROGRESS: no new non-iteration log line for 13.5 h] REPORT-ONLY: lane-own kit (P; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no
- 2026-12-14 01:47 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-661274-1797237807 on renewed-glider: rc=1 after 3875 s, ended 09:47:58, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t25.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t25 -- e | class=DESIGN-FAIL cause=DRC_TRUTH m
- 2026-12-14 01:50 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-13T23:10:06-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 140, real 0 36, real>0 81 ['sta_cland_w259_s_s6'
- 2026-12-14 01:51 PST DIED [S81-SVC-DSDV-LANE] ot-run oth-ubuntu-3767307-1797237714 on loved-redfish: rc=21 after 4200 s, ended 09:51:51 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t3rs_route/gen__s2r1/svc_hi_dsdv_svc_rs__t3_rs.stage1_resume.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t3rs_route/gen__s2r1/svc_hi_dsdv_svc_rs__t3_rs - | cl
- 2026-12-14 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 01:52 PST: 106 running jobs, PROGRESSING 88, PLATEAU 0, SLOW 10, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 02:00 PST SMELL [SMELL-WATCH -> GRT-LOCALDENSITY; cc COORD] 1 kit-class(es): kv3_pv_v4ne 3_5_place_dp [SILENT] epyc13: log silent 1.1 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/GRT-LOCALDENSITY/v4ne_spread/work/gen/kv3_pv_v4ne/smell_review/3_5_place_dp-1214-0200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running 
- 2026-12-14 02:01 PST RENDER [SMELL-WATCH -> KV-PC; cc COORD] 1 checkpoint render(s) started: kv3_pc_v3 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PC/pc_v3_armD/work/gen/kv3_pc_v3/vis_review/place-gp-1214-0200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centr
- 2026-12-14 02:01 PST RENDER [SMELL-WATCH -> KV-PV-TRIM; cc COORD] 1 checkpoint render(s) started: so_606642_pg_10448 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-TRIM/exp_kv3_pv_v2/vis_review/place-gp-1214-0200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no ce
- 2026-12-14 02:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 128 containers {'NO-PROGRESS': 8, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 48, 'NO-DATA': 40, 'KEEP': 10, 'PROGRESS': 20}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 2362814 grt_route [NO-PROGRESS: repair_TNS best 1.08047e+06 vs 1.09036e+06 before window: < ] REPORT-ONLY: lane-own kit (S; epyc14 2370445 s2close.queue [N
- 2026-12-14 02:10 PST DIED [KV-PV3E-F8] ot-run oth-ubuntu-655543-1797239971 on civil-redfish: rc=2 after 3036 s, ended 10:10:05, log /srv/opentallas-scratch2/claude/KV-PV3E-F8/sibR59c/kv3_pv_v3/work/gen/launch4.out, cmd: --priority die --mem 24 --disk 8 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PV3E-F8/sibR59c/kv3_pv_v3/work/gen/kv3 | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid pla
- 2026-12-14 02:15 PST SMELL [SMELL-WATCH -> KV-HG-REBUILD, KV-LANE; cc COORD] 1 kit-class(es): kv3_hg_v1 5_1_grt [GRT] epyc9: overflow 4589 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF8tp1/kv3_hg_v1__r889141819/work/gen/kv3_hg_v1__r889141819/smell_review/5_1_grt-1214-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the struc
- 2026-12-14 02:16 PST SMELL [SMELL-WATCH -> KV-PVPC, KV-LANE; cc COORD] 1 kit-class(es): kv3_pv_v7e s2close.queue [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7e/work/gen/kv3_pv_v7e/smell_review/s2close.queue-1214-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-14 02:16 PST RENDER [SMELL-WATCH -> KV-PC-A1; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PC-A1/kv3_pc_v1__cl4ea58a5c__r877307f5d_rb1/gen/kv3_pc_v1__cl4ea58a5c__r877307f5d/vis_review/place-gp-1214-0215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-14 02:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 120 containers {'NO-PROGRESS': 8, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 44, 'NO-DATA': 37, 'KEEP': 10, 'PROGRESS': 19}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 2362814 grt_route [NO-PROGRESS: repair_TNS best 1.06913e+06 vs 1.07903e+06 before window: < ] REPORT-ONLY: lane-own kit (S; epyc14 2689442 STAGE1_ADVISORY 
- 2026-12-14 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 02:17 PST DIED [S81-DIEBAYS-RERUN] ot-run otrun-tolerant-swine-3499807 on tolerant-swine: rc=78 after 2 s, ended 02:17:43, log /srv/opentallas-scratch2/claude/S81-DIEBAYS-RERUN/run_ot_s81sl_leaf__t1.out, cmd: --mem 64 --threads 8 --disk 10 --hosts intel2 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-DIEBAYS-RERUN -- /usr/b | class=RAIL-KILL cause=NOT-RUN no host qualifies (localh
- 2026-12-14 02:17 PST DIED [S81-SVC-DSDV-LANE] ot-run oth-ubuntu-1340157-1797233737 on tolerant-swine: rc=137 after 9693 s, ended 02:16:58, log /srv/opentallas-scratch2/claude/F1-S81-SERVICE-FABLE/svcdsdv/spec18_rs__t2_att_q6c.json/chain_a1.live.log, cmd: --mem 96 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/work3_rs__t2_att/gen/svc_hi_dsdv_svc_rs__t2_att --stage /srv/o | class=OOM cause=SIGK
- 2026-12-14 02:19 PST STATE [CODEX-VISUAL-REVIEW -> KV-LANE] ATTN KV-LANE R8 hg/Fdrtr8dffc461a finished EXTRACTED kv3_hg_v1__r8dffc461a combined drt completed [INFO DRT-0199] Number of violations = 21. [INFO DRT-0199] Number of violations = 21.. epyc14:r8/hg/F/kv3_hg_v1__r8dffc461a/run/results/asap7/dp_kv3_hg_v1__r8dffc461a/base/5_route.odb, ubuntu:r8/hg/F/kv3_hg_v1__r8dffc461a/drt.evidence sha 0af6c921a75544c5. Nex
- 2026-12-14 02:22 PST DIED [S81-DIEBAYS-RERUN] ot-run otrun-tolerant-swine-3639978 on tolerant-swine: rc=78 after 3 s, ended 02:22:44, log /srv/opentallas-scratch2/claude/S81-DIEBAYS-RERUN/run_ot_s81sl_leaf__t45.out, cmd: --mem 64 --threads 8 --disk 10 --hosts intel2 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-DIEBAYS-RERUN -- /usr/b | class=RAIL-KILL cause=NOT-RUN no host qualifies (local
- 2026-12-14 02:25 PST DIED [KV-LANE-REC-A] ot-run oth-ubuntu-1155980-1797241840 on loved-redfish: rc=3 after 2122 s, ended 10:25:57, log /tmp/recA_kv3_pv_v8.log, cmd: --mem 16 --threads 4 --priority die --disk 20 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/KV-PVPC/sibF8hub/kv3_pv_v8/work/ge | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC not run (stage 2 / 3) | evidence=./stage

