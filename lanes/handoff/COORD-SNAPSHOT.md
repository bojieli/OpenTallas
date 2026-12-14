# COORD snapshot 2026-12-14 15:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f50872147635

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 12 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-14 14:57 STATUS
- NOPROG-FIX-1115 agent ? last post 2026-12-14 14:52 STATE
- AUTO-CLEAN agent ? last post 2026-12-14 14:52 INFO
- AUTO-CLOSE agent ? last post 2026-12-14 14:48 RESULT
- SMELL-WATCH agent ? last post 2026-12-14 14:46 SMELL
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-14 14:46 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-14 14:46 ALERT
- VIEW-CANARY agent ? last post 2026-12-14 14:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-14 14:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-14 14:00 STATE
- S81-LANE agent ? last post 2026-12-14 12:55 DIED
- hub-git-sync agent ? last post 2026-12-14 12:02 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-14 15:00 PST)
count_hourly (row 2026-12-14 14:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 15 current-event (+9 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner S81-INT-R3
- [ ] STALE.QC 6 (cores 2, types 4) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1, QC-PUB 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner QC-PLAN
  - type sle_ctl__cla4f6f12f · FAIL route ROUTING @ 2026-12-11 00:28 (86.5h) · owner QC-PUB
- [ ] STALE.KV 6 (cores 1, types 5) · by owner: FAM-KV-IOPC-R4 2, KV-AREA 1, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (854.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (89.1h) · owner OPUS-FIX-KV-HUB-R6
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (89.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (87.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (59.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (19.9h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1286 commits / missing none
- TOOLS-LAG qwen_kvsys 1830 commits / missing none
- TOOLS-LAG s81 1830 commits / missing none
- TOOLS-LAG s81_head 16 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 134 taps in 1 types, 0 over 1650 sinks; insertion max 282 ps (p50 269, p90 279), skew max 52 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11458 taps in 131 types, 150 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-14 14:05 | tolera L20.23/112 units0 free83G | loved- L49.38/96 units17 free505G | outgoi L37.85/96 units21 free3G | renewe L36.87/96 units28 free4G | civil- L7.94/96 units1 free476G | mighty L7.65/96 units18 free485G | exact- L60.21/96 units13 free38G | helped L6.65/112 units2 free0G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    15:00:17 up 51 days, 10:40, 120 users,  load average: 31.90, 31.82, 30.93

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 75 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 653 GB (avail 786, reserve 0, fresh 0, peak 276.9) load 33/96 run 14 threads 210/96 root 53% scratch 489 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FLO
    epyc9 admits 682 GB (avail 859, reserve 0, fresh 0, peak 319.7) load 16/96 run 33 threads 302/96 root 68% scratch 74 GB DRAINING (74 of 90 GB, new job dirs refu
    epyc10 admits 935 GB (avail 983, reserve 0, fresh 0, peak 46.4) load 6/96 run 1 threads 4/96 root 50% scratch 475 GB
    epyc13 admits 791 GB (avail 852, reserve 0, fresh 0, peak 0) load 8/96 run 18 threads 144/96 root 32% scratch 485 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 22 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 1772 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 14:59 --disk 20 GB
    ot-run status: BLOCKED 1327 min F3-S81-LEAF /srv/opentallas-scratch2/claude/F3-S81-LEAF/s75-sparse-1210/ot_s81sl_leaf__t75/kit/gen__s2r1/ot_s81sl_leaf__t75: 14:
    ot-run status: BLOCKED 1116 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 14:57 --disk 20 GB (default); localhost: scratch disk /srv/
    ot-run status: BLOCKED 1111 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 14:54 --disk 8 GB; intel3: scratch disk /srv/opentallas-scratch has 0 GB 
    ot-run status: BLOCKED 313 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pv70f04488/col_h9_r1__t1__cl49d7a23e__
    ot-run status: BLOCKED 258 min COL-CREDIT /srv/opentallas-scratch2/claude/COL-CREDIT/cfg7/roll/col_h9_r1__t1__cl49d7a23e__pvafa6f454/col_h9_r1__t1__cl49d7a23e__

## KIT-WAVE (autopilot log, last 6)
    2026-12-14 14:59:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 1830 commits / missing none
    2026-12-14 14:59:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 16 commits / missing none
    2026-12-14 14:59:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 1286 commits / missing none
    2026-12-14 14:59:19 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 16.3s (after 31 launch(es))
    2026-12-14 14:59:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-14 14:59:26 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 89.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 89.1 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-14 13:22 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-2451660-1797144592 on ubuntu: rc=1 after 138754 s, ended 13:22:15, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/leaf1/probe/t36/launch.log, cmd: --mem 68 --threads 8 --hosts epyc8 --disk 12 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/leaf1/probe/t36 -- bash grt.sh ot_s8 | class=TOOL-TRACEBACK cause=[ERROR RSZ-0060] Max buff
- 2026-12-14 13:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 13:23 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 86 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 13:25 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_kv3_hg_v1p3__r838481cd7: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log); register: register loop wrote no certified acl.odb (rc 1, /srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF5d/kv3_hg_v1p3__r838481cd7/work/gen/kv3_hg_v1p3__r838481cd7/s2close/i1_register.l
- 2026-12-14 13:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T13:19:24-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 151, real 0 36, real>0 90 ['sta_cland_w259_s_s6'
- 2026-12-14 13:30 PST SMELL [SMELL-WATCH -> KV-PC; cc COORD] 1 kit-class(es): kv3_pc_v3 s2close.queue [SILENT] epyc9: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 0 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over
- 2026-12-14 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 69 containers {'NO-PROGRESS': 9, 'YOUNG': 23, 'NO-DATA': 14, 'KEEP': 7, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.3037 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvtrim_sb_pv_v2 stats_before [NO-PROGRESS: no
- 2026-12-14 13:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 3)
- 2026-12-14 13:32 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 87 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 13:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 13:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 13:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 13:43 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 81 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 13:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 71 containers {'NO-PROGRESS': 10, 'YOUNG': 26, 'NO-DATA': 14, 'KEEP': 6, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.3037 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc13 2362814 grt_route [NO-PROGRESS: repair_TNS be
- 2026-12-14 13:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 40 · 29 registered arms running (includes analysis and queued trials), 3941 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0040]
- 2026-12-14 13:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2377802-1797283221 on loved-redfish: rc=1 after 1642 s, ended 21:47:37, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v1__cl9d029624/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_fw_v1__cl9d029624 -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-14 13:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T13:19:24-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 151, real 0 36, real>0 90 ['sta_cland_w259_s_s6'
- 2026-12-14 13:48 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2404338-1797283308 on loved-redfish: rc=1 after 1591 s, ended 21:48:14, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q01__clab6e67f2/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q01__clab6e67f2 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-14 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 13:52 PST: 50 running jobs, PROGRESSING 38, PLATEAU 0, SLOW 4, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 13:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T13:48:20-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 153, real 0 36, real>0 92 ['sta_cland_w259_s_s6'
- 2026-12-14 13:55 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 80 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 13:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T13:48:20-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 153, real 0 36, real>0 92 ['sta_cland_w259_s_s6'
- 2026-12-14 14:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 68 containers {'NO-PROGRESS': 9, 'YOUNG': 24, 'NO-DATA': 14, 'KEEP': 6, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_lo_dsdv_svc_rs__t2 3_3_place_gp [NO-PROGRESS: overflow best 0.3037 vs 0.218 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc14 kvpvtrim_sb_pv_v2 stats_before [NO-PROGRESS: no
- 2026-12-14 14:02 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 83 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 4)
- 2026-12-14 14:02 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:03 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 83 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 14:07 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 76 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 14:07 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2885828-1797284887 on loved-redfish: rc=1 after 1472 s, ended 22:12:33, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbf_q00__cl870de686/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbf_q00__cl870de686 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-14 14:12 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:12 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2899996-1797284923 on loved-redfish: rc=1 after 1446 s, ended 22:12:45, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q01__cld9ff4c40/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q01__cld9ff4c40 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-14 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-14 14:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/sle_cland_w515_s_201
- 2026-12-14 14:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 9 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/kv3_astk, qwen_kvsys/qkd_hr_cdc_ch, qwen_kvsys/qkd_hr_cdc_hi, qwen_kvsys/qkd_hr_core_rx, qwen_kvsys/qkd_hr_ingest_eng, qwen_kvsys/qkd_hr_phy_adp, qwen_kvsys/qkd_hr_phy_pad, qwen_kvsys/qkd_kvs_pcc, qwen_kvsys/qkd_kvs_pcf_h_head_p
- 2026-12-14 14:17 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:12:51-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 155, real 0 36, real>0 94 ['sta_cland_w259_s_s6'
- 2026-12-14 14:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 5 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_bksel_q, s81/dsdv_eng_rr_e, s81/dsfd_node_NNfd, s81/ot_s81_mu72_lnland, s81/ot_s81_mu72_lnland_nst
- 2026-12-14 14:22 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 75 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 14:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:27 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:30 PST SMELL [SMELL-WATCH -> KV-LANE; cc COORD] 1 kit-class(es): pg_connectivity pg_check [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-14 14:30 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 76 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
- 2026-12-14 14:31 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 76 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 14:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3392538-1797286393 on loved-redfish: rc=1 after 1426 s, ended 22:36:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q11__cl49ae4555/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q11__cl49ae4555 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-14 14:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3386509-1797286383 on loved-redfish: rc=1 after 1452 s, ended 22:37:09, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q11__cl49ae4555/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/cbn_q11__cl49ae4555 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: 
- 2026-12-14 14:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] 
- 2026-12-14 14:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 14:42 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_pv_v12e: FAILED: setup: RESTORE: no gain: margin -923.83 -> -816.27, failing ends 12685 -> 12698 (513 setup ends, 12172 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -965.83, "setup_ends_below_gate": 513, "internal_hold_wns_ps": -245.57, "internal_hold_ends": 12172, "port_hold_ends_pare
- 2026-12-14 14:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 14:45 PST SMELL [SMELL-WATCH -> KV-HG, KV-LANE; cc COORD] 1 kit-class(es): kv3_hg_v1p2 stage1 [SILENT] epyc7: log silent 1.1 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/KV-HG/sib_cur_d35/kv3_hg_v1p2/work/gen/kv3_hg_v1p2/smell_review/stage1-1214-1445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT can
- 2026-12-14 14:46 PST RENDER [SMELL-WATCH -> NOPROG-FLOW-RESUME; cc COORD] 1 checkpoint render(s) started: kv3_pv_v12e PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7/kv3_pv_v12e/work/gen__s2r1/kv3_pv_v12e/vis_review/place-gp-1214-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-14 14:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 41 · 29 registered arms running (includes analysis and queued trials), 3941 finished, 33 candidates for owner gate, 60 blocked. No count credit. [R8-hour-0041]
- 2026-12-14 14:46 PST SMELL [SMELL-WATCH -> NOPROG-FLOW-RESUME; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v12e PLACE-GP: WNS -752.4 ps, TNS -25008, 54 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7/kv3_pv_v12e/work/gen__s2r1/kv3_pv_v12e/vis_review/place-gp-1214-1445PST. Early trigger: start the structural fix now; the kit keeps runni
- 2026-12-14 14:46 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 089f41bea057: RuntimeError: /srv/opentallas-scratch2/claude/rt: 75 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-14 14:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 14:48 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_pve: FAILED: clock: RESTORE: no gain: margin -743.24 -> -368.46, failing ends 7900 -> 7904; pads: RESTORE: no gain: margin -743.24 -> -752.92, failing ends 7900 -> 289; setup: RESTORE: no gain: margin -743.24 -> -743.23, failing ends 7900 -> 7910 (55 setup ends, 7845 internal hold ends still open) | timed from fresh (no record of this datab
- 2026-12-14 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-14 14:52 PST: 46 running jobs, PROGRESSING 32, PLATEAU 0, SLOW 6, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-14 14:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'
- 2026-12-14 14:52 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 9 GB, top writers 4 h: KV-HG-REBUILD 20 GB, moved 6 GB, precheck-cache 0 GB, ABSTRACT-PINRULE 0 GB, ATTEND 0 GB | epyc7 freed 0 GB, top writers 4 h: KV-PVPC 32 GB, KV-HG 23 GB, PC-REBUILD 12 GB, S81-COL-LANE 4 GB, S81-LANE 1 GB | epyc8 freed 3 GB, top writers 4 h: KV-PVPC 19 GB, KV-LANE 16 GB, PC-REBUILD 4 GB, F3-S81-LEAF 4 GB, kw
- 2026-12-14 14:57 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-14T14:37:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 156, real 0 36, real>0 95 ['sta_cland_w259_s_s6'

