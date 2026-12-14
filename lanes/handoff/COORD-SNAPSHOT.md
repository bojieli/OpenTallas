# COORD snapshot 2026-12-14 13:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f50872147635

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-14 12:57 STATUS
- S81-LANE agent ? last post 2026-12-14 12:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-14 12:52 STATE
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-14 12:50 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-14 12:35 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-14 12:30 STATE
- CBC-RULES-1119 agent ? last post 2026-12-14 12:17 HOURLY
- hub-git-sync agent ? last post 2026-12-14 12:02 FLEET
- PLATEAU-ACT agent ? last post 2026-12-14 11:45 PLATEAU-ACT
- AUTO-CLOSE agent ? last post 2026-12-14 11:40 RESULT
- KIT-WAVE agent ? last post 2026-12-14 11:35 WAIT-STATE
- SMELL-WATCH agent ? last post 2026-12-14 11:15 SMELL
- KV-PC-A1 agent ? last post 2026-12-14 11:11 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-14 11:05 STATE
- AUTO-CLEAN agent ? last post 2026-12-14 10:54 INFO

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-14 13:00 PST)
count_hourly (row 2026-12-14 12:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (84.5h) · owner QC-PUB
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (852.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (87.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (87.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (85.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (57.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (17.9h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1286 commits / missing none
- TOOLS-LAG qwen_kvsys 1830 commits / missing none
- TOOLS-LAG s81 1830 commits / missing none
- TOOLS-LAG s81_head 16 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 134 taps in 1 types, 0 over 1650 sinks; insertion max 282 ps (p50 269, p90 279), skew max 52 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11599 taps in 132 types, 150 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-14 12:05 | tolera L31.88/112 units0 free65G | loved- L62.36/96 units17 free524G | outgoi L47.08/96 units27 free4G | renewe L89.30/96 units43 free17G | civil- L6.19/96 units1 free476G | mighty L6.68/96 units18 free485G | exact- L19.66/96 units14 free68G | helped L4.35/112 units2 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    13:00:17 up 51 days,  8:40, 123 users,  load average: 36.63, 33.39, 33.30

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 87 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 445 GB (avail 613, reserve 0, fresh 0, peak 395.5) load 51/96 run 16 threads 232/96 root 53% scratch 523 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FLO
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FLO
    epyc10 admits 935 GB (avail 983, reserve 0, fresh 0, peak 46.4) load 5/96 run 1 threads 4/96 root 50% scratch 475 GB
    epyc13 admits 775 GB (avail 852, reserve 0, fresh 0, peak 0) load 7/96 run 18 threads 144/96 root 32% scratch 485 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 41 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 1652 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 12:58 --disk 20 GB
    ot-run status: BLOCKED 1207 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 13:
    ot-run status: BLOCKED 996 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 12:57 --disk 20 GB (default); localhost: scratch disk /srv/o
    ot-run status: BLOCKED 991 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 12:53 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB f
    ot-run status: BLOCKED 499 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv11c696bc/col_h9_r1__t1__cl49d7a23e__
    ot-run status: BLOCKED 193 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv70f04488/col_h9_r1__t1__cl49d7a23e__
    ot-run status: BLOCKED 138 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pvafa6f454/col_h9_r1__t1__cl49d7a23e__
    ot-run status: BLOCKED 104 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r2__t1__clb8d86cd5__pv8d57997d/col_h9_r2__t1__clb8d86cd5__

## KIT-WAVE (autopilot log, last 6)
    2026-12-14 12:57:23 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1830 commits / missing none
    2026-12-14 12:57:23 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 16 commits / missing none
    2026-12-14 12:57:23 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1286 commits / missing none
    2026-12-14 12:57:56 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 32.7s (after 31 launch(es))
    2026-12-14 12:57:57 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-14 12:58:03 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 87.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 87.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-14 11:45 PST PLATEAU-ACT [PLATEAU-ACT -> KV-HG, KV-LANE; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_hg_v1p2 epyc7 oth-ubuntu-2107392-1797226757: DRT flat but low (21 violations, best fell 0.0 % (< 5 %) over the last 21 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-14 11:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 38 · 29 registered arms running (includes analysis and queued trials), 3941 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0038]
- 2026-12-14 11:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 77 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 16, 'NO-DATA': 26, 'KEEP': 7, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2317 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvtrim_sb_pv_v2 stats_befor
- 2026-12-14 11:46 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 69 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:48 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 67 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:49 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 65 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 11:52 PST: 55 running jobs, PROGRESSING 42, PLATEAU 0, SLOW 3, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 11:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3421736-1797276519 on loved-redfish: rc=1 after 1659 s, ended 19:56:13, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 11:56 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T11:56:20-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 11:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T11:56:20-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:00 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3485280-1797276600 on loved-redfish: rc=1 after 1822 s, ended 20:00:15, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_sc_v1__cl115da35f -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 12:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 76 containers {'NO-PROGRESS': 11, 'GRT-LABEL': 1, 'YOUNG': 19, 'NO-DATA': 23, 'KEEP': 7, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2317 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 2362814 grt_route [NO-PROGRES
- 2026-12-14 12:02 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 5120 min (since 2026-12-10 22:42 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: autopilot/OWNERS.tsv autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv tools/count_hourly.py (writers: autopilot/OWNERS.tsv[mtime 11
- 2026-12-14 12:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:09 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 66 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:10 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 67 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:11 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:12 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-14 12:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:13 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 68 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 69 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 72 containers {'NO-PROGRESS': 9, 'YOUNG': 14, 'NO-DATA': 25, 'KEEP': 7, 'PROGRESS': 17}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.2502 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvtrim_sb_pv_v2 stats_before [NO-PROGRESS: no
- 2026-12-14 12:16 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 70 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 12:17 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:18 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 71 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:19 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 72 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:20 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 73 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:21 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 74 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:22 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 75 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:00:21-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 146, real 0 36, real>0 86 ['sta_cland_w259_s_s6'
- 2026-12-14 12:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 76 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 77 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 78 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:26 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-685270-1797278326 on loved-redfish: rc=1 after 1662 s, ended 20:26:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v1__clfe325744__cl08d14f0d/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fe_v1__clfe325744__cl08d14f0d -- python | class=DESIGN-FAIL cause=OT-RUN-EVIDENC
- 2026-12-14 12:27 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 79 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:26:28-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 147, real 0 36, real>0 87 ['sta_cland_w259_s_s6'
- 2026-12-14 12:28 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 80 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:29 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 81 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:29 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-788755-1797278567 on loved-redfish: rc=1 after 1618 s, ended 20:29:40, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbf_q00__cl1b5a6458/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbf_q00__cl1b5a6458 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-14 12:30 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 82 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 74 containers {'NO-PROGRESS': 10, 'YOUNG': 17, 'NO-DATA': 24, 'KEEP': 7, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.277 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 2362814 grt_route [NO-PROGRESS: repair_TNS bes
- 2026-12-14 12:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 83 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 84 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:29:47-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 148, real 0 36, real>0 88 ['sta_cland_w259_s_s6'
- 2026-12-14 12:33 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 85 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:34 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:35 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 88 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 12:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 12:37 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-3405009-1797135659 on ubuntu: rc=1 after 145026 s, ended 12:37:53, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r5/macro/t5/C/launch.log, cmd: --mem 68 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r5/macro/t5/C -- bash grt.sh ot_s81sl_leaf__t5 | class=TOOL-TRACEBACK cause=[ERROR RSZ-0060] Max buffer coun
- 2026-12-14 12:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 12:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 12:50 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-2468550-1797135661 on ubuntu: rc=1 after 145795 s, ended 12:50:43, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r5/macro/t36/C/launch.log, cmd: --mem 68 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r5/macro/t36/C -- bash grt.sh ot_s81sl_leaf__t36 | class=TOOL-TRACEBACK cause=[ERROR RSZ-0060] Max buffer co
- 2026-12-14 12:51 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1291175-1797280012 on loved-redfish: rc=1 after 1475 s, ended 20:51:21, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v1__cl1cbb7497/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fe_v1__cl1cbb7497 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 12:52 PST: 59 running jobs, PROGRESSING 44, PLATEAU 0, SLOW 5, NO-PROGRESS 10, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 12:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T12:51:27-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 149, real 0 36, real>0 89 ['sta_cland_w259_s_s6'
- 2026-12-14 12:55 PST DIED [S81-LANE] ot-run oth-ubuntu-3624138-1797180954 on outgoing-giraffe: rc=2 after 108156 s, ended 20:54:55 env=wave+3, log /srv/opentallas-scratch2/claude/S81-LANE/kvt2f/place2.live.log, cmd: --mem 96 --disk 30 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-LANE/kvt2f/gen/ot_s81sl_kv_leaf__t2 -- env OT_STAGE=1 | class=DESIGN-FAIL cause=STAGE1-PROFILE stage 1: route + sho
- 2026-12-14 12:55 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1360271-1797280211 on loved-redfish: rc=1 after 1516 s, ended 20:55:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fw_v3/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_fw_v3 -- python3 -I /srv/opentallas-scr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH 
- 2026-12-14 12:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 

