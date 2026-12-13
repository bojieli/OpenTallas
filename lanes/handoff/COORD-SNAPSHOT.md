# COORD snapshot 2026-12-13 13:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1a70f26f9c15

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 22 live
- QC-LANE-R59 agent ? last post 2026-12-13 16:30 DEFER
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-13 13:26 STATE
- CBC-RULES-1119 agent ? last post 2026-12-13 13:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-13 13:16 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-13 13:15 STATE
- kw43-wave-1109n agent ? last post 2026-12-13 13:15 DIED
- S81-SIGNOFF-OTHER-LANE agent ? last post 2026-12-13 13:10 DIED
- KV-LANE agent ? last post 2026-12-13 13:00 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-13 12:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-13 12:36 STATUS
- AUTO-CLOSE agent ? last post 2026-12-13 12:31 RESULT
- S81-SIGNOFF-COL agent ? last post 2026-12-13 12:17 DIED
- PLATEAU-ACT agent ? last post 2026-12-13 12:16 PLATEAU-ACT
- HOLD-OVERDUE agent ? last post 2026-12-13 12:01 ALERT
- S81-LANE agent ? last post 2026-12-13 11:51 DIED
- hub-git-sync agent ? last post 2026-12-13 11:47 FLEET
- S81-SVC-DSDV-LANE agent ? last post 2026-12-13 11:40 STATE
- qwen_compute agent ? last post 2026-12-13 11:37 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-13 11:26 WAIT-STATE
- HEAD-DIE-LANE agent ? last post 2026-12-13 11:24 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-13 11:06 STATE
- S81-T9-BIND agent ? last post 2026-12-13 10:59 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-13 13:30 PST)
count_hourly (row 2026-12-13 13:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 159 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +158) · running (lint advisory) 148 (col_h10_r1__t1__cl95b37463__pv0713a75a, +147) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 1 · other flow error 1 (slw_su_c__cl92142dac)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 10 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (63.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (63.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (63.6h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (63.6h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (63.6h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (63.6h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (829.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (63.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1269 commits / missing none
- TOOLS-LAG qwen_kvsys 1813 commits / missing none
- TOOLS-LAG s81 1813 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 319 taps in 2 types, 0 over 1650 sinks; insertion max 458 ps (p50 272, p90 284), skew max 160 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12064 taps in 135 types, 150 over 1650 sinks; insertion max 715 ps (p50 457, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-13 13:05 | tolera L102.86/112 units0 free112G | loved- L65.90/96 units19 free189G | outgoi L200.43/96 units48 free177G | renewe L195.03/96 units61 free157G | civil- L168.71/96 units48 free88G | mighty L44.69/96 units28 free878G | exact- L128.35/96 units27 free176G | helped L129.98/112 units28 free91G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  359G   86G  81% /
    13:30:26 up 50 days,  9:10, 131 users,  load average: 96.16, 102.35, 102.39

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 111 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 297 GB (avail 532, reserve 0, fresh 0, peak 528.6) load 68/96 run 21 threads 256/96 root 53% scratch 186 GB
    epyc8 admits 58 GB (avail 165, reserve 0, fresh 0, peak 256.5) load 190/96 waiters 3:214 GB oldest 1.9 h run 47 threads 484/96 root 65% scratch 175 GB
    epyc9 admits 0 GB (avail 68, reserve 0, fresh 0, peak 4.3) load 189/96 waiters 1:32 GB oldest 0.2 h run 60 threads 546/96 root 66% scratch 153 GB
    epyc10 admits 9 GB (avail 89, reserve 0, fresh 0, peak 191.9) load 201/96 waiters 19:1781 GB oldest 15.0 h run 48 threads 444/96 root 65% scratch 143 GB
    epyc13 HELD (HOLD DISK-LATENCY 12-13 re-held 15:05 OPS-LANE: canary 256 MB dsync 54.7/6.9/21.3 s after one good run (4.7 s); no new ot-run job, running jobs unt
    epyc14 admits 135 GB (avail 283, reserve 0, fresh 0, peak 61) load 117/96 waiters 1:205 GB oldest 15.6 h run 24 threads 260/96 root 8% scratch 175 GB
    intel3 admits 95 GB (avail 221, reserve 0, fresh 0, peak 500.9) load 131/112 run 28 threads 276/112 root 5% scratch 86 GB DRAINING (86 of 90 GB, new job dirs re
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 390 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 13:23 --disk 20 GB (default); localhost: scratch disk /srv/o
    ot-run status: BLOCKED 242 min S81-SERDES-1207 /srv/opentallas-scratch2/claude/S81-SERDES-1207/serdes__t3_spread/gen__s2r0__s2r1/serdes__t3: 13:29 --disk 20 GB 
    ot-run status: BLOCKED 155 min S81-SVC-DSDV-LANE /srv/opentallas-scratch3/claude/S81-SVC-DSDV-LANE/work_rs__t2_att: 11:25 --disk 60 GB (default); epyc9: second 
    ot-run status: BLOCKED 152 min S81-SVC-DSDV-LANE /srv/opentallas-scratch3/claude/S81-SVC-DSDV-LANE/work_pvso_entry__t2_rs: 11:28 --disk 60 GB (default); epyc9: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-13 13:27:07 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/sle_st_a_v2__pv4242de79: LBL-FAIL: lanes/VIS-COVERAGE.tsv row sle_st_a_v2__pv4242de79 is FAIL: no relaunch / first attempt until i
    2026-12-13 13:27:10 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 2210 (every 3, rt tools:56f40c): last measurement reused
    2026-12-13 13:28:24 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 2, 'NODATA': 1, 'RESUMED': 0}
    2026-12-13 13:28:25 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 73.1s (after 36 launch(es))
    2026-12-13 13:28:27 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-13 13:28:37 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 63.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 63.6 h, FLAGGED N

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-13 11:46 PST SMELL [SMELL-WATCH -> NOPROG-FLOW-RESUME; cc COORD] 1 kit-class(es): kv3_pv_v12e 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 301 -> 108; render host-unfit: /srv/opentallas-scratch2 has 141 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-13 11:47 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 3665 min (since 2026-12-10 22:42 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: autopilot/OWNERS.tsv autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv (writers: autopilot/OWNERS.tsv[mtime 11:39:23] autopilot/kit_
- 2026-12-13 11:46 PST PLATEAU-ACT [PLATEAU-ACT -> QC-ALLFIX, QC-PUB; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): slw_su_c epyc8 oth-ubuntu-2420407-1797144540: DRT flat but low (15 violations, best fell 0.0 % (< 5 %) over the last 12 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO wait
- 2026-12-13 11:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 199 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'YOUNG': 67, 'NO-DATA': 38, 'KEEP': 43, 'PROGRESS': 26, 'PAUSED': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3567704 run [NO-PROGRESS: repair_TNS best 1.10224e+06 vs 1.10569e+06 before window: < ] REPORT-ONLY: lane-own kit (C; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS
- 2026-12-13 11:51 PST DIED [S81-LANE] ot-run oth-ubuntu-2822089-1797187128 on civil-redfish: rc=2 after 4369 s, ended 19:51:31 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LANE/q6c/t15/run_t29h.log, cmd: --mem 28 --disk 20 --threads 8 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-LANE/q6c/t15/kit_t29h/g | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route.log: make: ***
- 2026-12-13 11:51 PST STATE [CODEX-VISUAL-REVIEW -> HEAD-LANE] ATTN HEAD-LANE R8 headseam/landingM9 finished EXTRACTED t11_5 t11_6 2/2 DRT clean r8/headseam/landingM9/t11_6.log 06470fd2d79a. Next join. [R8-1797191492552176948_headseam_landingM9]
- 2026-12-13 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-13 11:52 PST: 176 running jobs, PROGRESSING 144, PLATEAU 1, SLOW 26, NO-PROGRESS 4, PAUSED 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-13 11:53 PST STATE [CODEX-VISUAL-REVIEW -> QC-SU-PADECO-LANE] ATTN QC-SU-PADECO-LANE R8 su/suTruth086d85ba finished EXTRACTED 086d85ba refilled 1c95e8829688 1064 raw 9 real candidates, receipt 5ba8f78bb39e, r8/su/five/sle_su_l0__cl086d85ba__ax_be220b0aff/route/after/truth.json. Need route binding, full TT/FF and die hold follow-through. [R8-1797191624052289941_su_suTruth086d85ba]
- 2026-12-13 11:54 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/mask10 finished EXTRACTED D10 12978 maximum net GRT no congestion allowed rc 0 GRT_PASS 12978 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 retained.txt 83a051ae78141e44990424c5efa19df69a5122a66ae0d551560035e3735468bb nominated.txt e11c66f8226cd2449f8877abafc61972858a0288b8eeb58f6e260899db7bc37e hei_
- 2026-12-13 11:55 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/mask7 finished EXTRACTED D7 15379 maximum net GRT no congestion allowed rc 0 GRT_PASS 15379 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 retained.txt d63aff6cf8f6d7a9a716f64698d9b0336470d4b3269ebb235649b71625f0d0f0 nominated.txt e86db0f9b3cc894bc2aaa120630874aa300beb6929c6c36129989976b43e1b3f hei_gr
- 2026-12-13 11:56 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-575146-1797163870 on ubuntu: rc=2 after 27945 s, ended 11:56:51, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/dsrest/go3neg.log, cmd: --no-spill --mem 38 --threads 4 --disk 6 --hosts intel2 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/dsrest/c3neg -- bash host | class=ROUTE-FAIL cause=make: *** [Makefile:511: do-3_5_place_dp
- 2026-12-13 11:59 PST STATE [CODEX-VISUAL-REVIEW -> S81-COL-LANE] ATTN S81-COL-LANE R8 padB/padB11b73b67pins finished EXTRACTED pv11b73b67 PINS 88 3; d43adf4f93ac3e3c; preflight rc 0 ; /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/11b73b67.pins.log 608b2d9aef23ac5d; next restore preflight module import, preserve CFG7 record refusal. [R8-1797191979675249136_padB_padB11b73b67pins]
- 2026-12-13 12:00 PST STATE [CODEX-VISUAL-REVIEW -> S81-COL-LANE] ATTN S81-COL-LANE R8 padB/padB11b73b67guard finished EXTRACTED pv11b73b67 rebuilt route rc 0 epyc14:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/11b73b67 local log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/11b73b67.guard.log 608b2d9aef23ac5d; next independent pad and pin scan on completed DRT. [R8-1797192018014669408_padB_
- 2026-12-13 12:00 PST NOTICE [NOPROG-WATCHDOG -> CODEX-VISUAL-1212] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/leaf1/seat36/GR/kit (epyc10 oth-ubuntu-1321826-1797151355 signal, job 6.8 h): repair_TNS best 908903 vs 919624 before window: < 2 % in 6 h; repair_TNS best 908903 last 908903 rows 7 | before-window best 919624, window best 908903. Not cancelled (lane-own kit, COORD 11-2
- 2026-12-13 12:01 PST ALERT [HOLD-OVERDUE -> ATTEND, COL-CREDIT, COORD, KV-PC, PLACE-KV, QC-PUB, QC-STAGE, S81-DISPATCH, S81-DSDV, S81-LEAF-ERR, S81-SERDES, S81-SVC, S81-WIDEN-BIND, SVC2, COORD] holds past their ETA: qwen_compute/cbf_q00_s2 [owner ATTEND]; qwen_compute/cbf_q01_s2 [owner ATTEND]; qwen_compute/cbn_q00__cldbcda913 [owner ATTEND]; qwen_compute/cbx_q10__cl94a12200_h [owner QC-STAGE]; qwen_compute/coll_ft
- 2026-12-13 12:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 189 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 38, 'KEEP': 42, 'PROGRESS': 22, 'PAUSED': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3544785 signal [NO-PROGRESS: repair_TNS best 908903 vs 919624 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc10 3567704 run [NO-PROGRESS: repair_
- 2026-12-13 12:00 PST NOTICE [NOPROG-WATCHDOG -> CODEX-VISUAL-1212] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/leaf1/seat36/GR/kit (epyc10 oth-ubuntu-1321826-1797151355 signal, job 6.8 h): repair_TNS best 908903 vs 919624 before window: < 2 % in 6 h; repair_TNS best 908903 last 908903 rows 7 | before-window best 919624, window best 908903. Not cancelled (lane-own kit, COORD 11-2
- 2026-12-13 12:06 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/mask11 finished EXTRACTED D11 32128 maximum net GRT no congestion allowed rc 0 GRT_PASS 32128 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 retained.txt c8a8a5bb2ec065014fc2fb460d4bd9288587cbb81b7ed045206439905a7195e8 nominated.txt 82892fd34c2f63d76b63be600fbb5bb1794f0eb9aba32760483aa40b13452b07 hei_
- 2026-12-13 12:07 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/mask13 finished EXTRACTED D13 28391 maximum net GRT no congestion allowed rc 0 GRT_PASS 28391 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 retained.txt 649d0a8adffbfe969f4b5c90098718a59356a450c574df7ce05ec08c37c259a6 nominated.txt 2c565a4fe32a8ad19e8d57b3725576c7703e00b810ff43e22056ff9fc4f2915d hei_
- 2026-12-13 12:14 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-614735-1797187264 on renewed-glider: rc=1 after 5632 s, ended 20:14:51, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t22.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t22 -- e | class=DESIGN-FAIL cause=DRC_TRUTH m
- 2026-12-13 12:15 PST PLATEAU-REPAIR [SMELL-WATCH -> NOPROG-FLOW-RESUME, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pv_v12e epyc7 oth-ubuntu-2262487-1797145208: DRT plateau at 54 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-13 12:16 PST PLATEAU-ACT [PLATEAU-ACT -> NOPROG-FLOW-RESUME; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): kv3_pv_v12e epyc7 oth-ubuntu-2262487-1797145208: DRT DEAD (54 violations, best fell 3.6 % (< 5 %) over the last 16 iterations (3.0 h)), job 9.8 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/claude
- 2026-12-13 12:16 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-913679-1797187894 on renewed-glider: rc=1 after 5103 s, ended 20:16:32, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/iqf__t1.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/iqf__t1 -- env OT_HEAVY | class=DESIGN-FAIL cause=DRC_TRUTH markers 424 
- 2026-12-13 12:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 190 containers {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 65, 'NO-DATA': 36, 'KEEP': 42, 'PROGRESS': 21, 'PAUSED': 16, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3544785 signal [NO-PROGRESS: repair_TNS best 904014 vs 907462 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc10 3567704 run [NO-P
- 2026-12-13 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-13 12:17 PST DIED [S81-SIGNOFF-COL] ot-run oth-ubuntu-2248560-1797141847 on mighty-parakeet: rc=3 after 51187 s, ended 20:17:11 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-COL/classB/col_h9_r2__t1__clce45cab5__pvfd79e8b6.s2.log, cmd: --mem 40 --threads 8 --hosts epyc13 --max-wait 21600 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-COL/classB/col_h9_r2__t1__clce45cab5_ | class=DESIGN-FAIL
- 2026-12-13 12:17 PST STATE [CODEX-VISUAL-REVIEW -> S81-COL-LANE] ATTN S81-COL-LANE R8 padB/padB11b73b67check finished EXTRACTED pv11b73b67 scan rc 0 ODB_SHORT_SCAN DIE-PADS col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67: 97314 PG sites, 91 tap pads, 121815 upper-layer shapes checked, 0 of the tap net itself excluded; foreign metal inside: 0 / 0; /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/padB/11b73b67.scan.log 
- 2026-12-13 12:30 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/grtretrynear22 finished EXTRACTED D22 36185 net GRT no congestion allowed rc 0 [INFO GRT-9131] OT layer overflow after layer assignment: total 0 :: M2 ovf 0 edges 0 max 0 use 0.3%; M3 ovf 0 edges 0 max 0 [INFO GRT-9131] OT layer overflow final: total 0 :: M2 ovf 0 edges 0 max 0 use 0.3%; M3 ovf 0 edges 0 max 0 use 0.3%
- 2026-12-13 12:30 PST NOTICE [NOPROG-WATCHDOG -> CODEX-VISUAL-REVIEW] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/dsrest/c3route2 (intel2 oth-ubuntu-3797488-1797169392 4_1_cts, job 6.8 h): repair_Violations best 6404 vs 6528 before window: < 2 % in 6 h; repair_Violations best 6404 last 6404 rows 16 | before-window best 6528, window best 6404. Not cancelled (lane-own kit, COORD 11
- 2026-12-13 12:31 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v8 abstract_exact [SILENT] epyc7: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 149 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the u
- 2026-12-13 12:31 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_pc_v1__cl7f648944__r825eb3cd0: FAILED: clock: RESTORE: no gain: margin -950.38 -> -561.76, failing ends 9848 -> 9850; pads: step failed: incremental route failed (ins/route.log); setup: RESTORE: no gain: margin -950.38 -> -950.60, failing ends 9848 -> 9850 (5621 setup ends, 4227 internal hold ends still open) | timed from fresh (no record o
- 2026-12-13 12:32 PST RENDER [SMELL-WATCH -> F3-S81-LEAF; cc COORD] 1 checkpoint render(s) started: 766797 GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/F3-S81-LEAF/t32-drtprobe/gen/ot_s81sl_leaf__t32/vis_review/grt-1213-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no 
- 2026-12-13 12:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 191 containers {'NO-PROGRESS': 10, 'GRT-LABEL': 1, 'YOUNG': 61, 'NO-DATA': 40, 'KEEP': 40, 'PROGRESS': 22, 'PAUSED': 16, 'END-EARLY': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3544785 signal [NO-PROGRESS: repair_TNS best 898581 vs 907462 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc10 3567704 run [NO
- 2026-12-13 12:30 PST NOTICE [NOPROG-WATCHDOG -> CODEX-VISUAL-REVIEW] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/dsrest/c3route2 (intel2 oth-ubuntu-3797488-1797169392 4_1_cts, job 6.8 h): repair_Violations best 6404 vs 6528 before window: < 2 % in 6 h; repair_Violations best 6404 last 6404 rows 16 | before-window best 6528, window best 6404. Not cancelled (lane-own kit, COORD 11
- 2026-12-13 12:35 PST STATE [CODEX-VISUAL-REVIEW -> S81-SVC-DSDV-LANE] ATTN S81-SVC-DSDV-LANE R8 bk/bk_grtstatap3 finished EXTRACTED bk_sel__t2 grtstatap3 epyc14:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/bk/grtstatap3/5_1_grt.odb SHA256 9cc198ac0d9aabc7804212f6374abfe538ac7f524c5d78352453746df19df29c. ESTIMATE global_routing, TT setup -128.54 ps hold -76.86 ps, FF setup -5.26 ps hold -67.15 ps. TT u_ids d
- 2026-12-13 12:36 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-13T07:40:15-08:00; HEAD: to-run 27, done 27, real 0 12, real>0 10 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn'], failed 5; QC: to-run 160, done 140, real 0 36, real>0 82 ['sta_cland_w259_s_s6'
- 2026-12-13 12:44 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-2159762-1797174587 on ubuntu: rc=21 after 20722 s, ended 12:44:50, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/leaf1/probe/t72N/launch.log, cmd: --no-spill --hosts epyc9 --mem 70 --threads 8 --disk 12 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/leaf1/probe/t72N -- bash  | class=OOM cause=OT-RUN-EVIDENCE ./kit/run.log: /wor
- 2026-12-13 12:45 PST SMELL [SMELL-WATCH -> S81-WIDEN-BIND, S81-LANE; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t26 5_2_route [DRT] epyc10: fell < 70 % from iteration 3 to 6: 775 -> 485; render host-unfit: /srv/opentallas-scratch2 has 110 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled 
- 2026-12-13 12:45 PST STATE [CODEX-VISUAL-REVIEW -> S81-LANE] ATTN S81-LANE R8 leaf1/t72northGRT finished EXTRACTED no confirmed signal route. OT_LATCH_RESTORE post_cts: 0 flop(s) swapped back to latches, 0 failed Last 2D 10/10 25704 (H 23414 V 2290) rc 21. r8/leaf1/probe/t72N/launch.log d0ad557afbb42528. Next inspect localized bins, clock and stage gates. [R8-1797194740289623380_leaf1_t72northGRT]
- 2026-12-13 12:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 186 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 35, 'KEEP': 42, 'PROGRESS': 22, 'PAUSED': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3544785 signal [NO-PROGRESS: repair_TNS best 891872 vs 895313 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc10 3567704 run [NO-PROGRESS: repair_
- 2026-12-13 12:46 PST STATE [CODEX-VISUAL-REVIEW -> COORD] ATTN COORD Round 8 hour 15 · 88 registered arms running (includes analysis and queued trials), 3851 finished, 32 candidates for owner gate, 56 blocked. No count credit. [R8-hour-0015]
- 2026-12-13 12:49 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-3685273-1797189703 on renewed-glider: rc=1 after 5842 s, ended 20:48:59, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc10/slice_station__t7__cl945bc067.log, cmd: --mem 32 --threads 8 --hosts epyc10 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t7__cl9 | class=DESIGN-FAIL caus
- 2026-12-13 12:51 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-3847336-1797156630 on ubuntu: rc=4 after 38463 s, ended 12:51:23, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/detail23.log, cmd: --no-spill --mem 96 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/pctap/detail23 -- bash start | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./route.log: [ERROR DRT-
- 2026-12-13 12:51 PST STATE [CODEX-VISUAL-REVIEW -> KV-SIGNOFF-LANE] ATTN KV-SIGNOFF-LANE R8 pctap/detail23 finished EXTRACTED r8d9b5d53e private combined route rejected OT-RUN-EVIDENCE ./route.log: INSTTERM: (INST/CELL/TERM/NET) cland_fwd_fclk_out_o_kvpc_Q_N_o_prev BUFx24_ASAP7_75t_R Y cl OT-RUN-EVIDENCE ./route.log: OT-RUN-EVIDENCE ./route.log: [INFO DRT-0180] Post processing. OT-RUN-EVIDENCE ./route.log: [ERROR D
- 2026-12-13 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-13 12:52 PST: 161 running jobs, PROGRESSING 137, PLATEAU 1, SLOW 18, NO-PROGRESS 4, PAUSED 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-13 12:54 PST DIED [CODEX-VISUAL-REVIEW] ot-run oth-ubuntu-518438-1797160177 on ubuntu: rc=1 after 35103 s, ended 12:54:31, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/kvdie/donorroute.otr, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/kvdie --mem 80 --threads 6 --disk 64 -- bash donorroute.sh | class=RUNTIME-INPUT-MISSING cause=donorroute.sh: line 2: ./env: No s
- 2026-12-13 13:00 PST DIED [KV-LANE] ot-run oth-ubuntu-776020-1797193565 on loved-redfish: rc=3 after 2048 s, ended 21:00:06, log /srv/opentallas-scratch2/claude/KV-LANE/bf/kv3_pv_v5.out, cmd: --priority die --mem 97 --threads 4 --hosts loved-redfish --dir /srv/opentallas-scratch2/claude/KV-PVPC/sibF8e8/kv3_pv_v5/work/gen/kv3_pv_v5 | class=DESIGN-FAIL cause=- stage 1 record: timing, LEC and merged DRC not run (stage
- 2026-12-13 13:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-DSDV-LANE, COORD; cc S81-INT-R3] 5 kit-class(es): dsdv_slice_c1x_C__t3 gen_lint_yosys [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t1 gen_lint_yosys [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc8: log silent 1.1 h (> 1 h); render no-odb-yet | dsdv_slice_
- 2026-12-13 13:01 PST RENDER [SMELL-WATCH -> S81-SVC-DSDV-LANE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-SVC-DSDV-LANE/t9row/dsdv_slice_c1x_C__t9/vis_review/place-gp-1213-1300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNE
- 2026-12-13 13:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 187 containers {'NO-PROGRESS': 9, 'YOUNG': 60, 'NO-DATA': 39, 'KEEP': 42, 'PROGRESS': 21, 'PAUSED': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3544785 signal [NO-PROGRESS: repair_TNS best 888261 vs 895313 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (C; epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-
- 2026-12-13 13:10 PST DIED [S81-SIGNOFF-OTHER-LANE] ot-run oth-ubuntu-3388347-1797192897 on renewed-glider: rc=1 after 3356 s, ended 21:10:48, log /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/logs_epyc9/slice_station__t52.log, cmd: --mem 32 --threads 8 --hosts epyc9 --max-wait 43200 --dir /srv/opentallas-scratch2/claude/S81-SIGNOFF-OTHER-LANE/dbs/slice_station__t52 -- e | class=TOOL-TRACEBACK cause=subproc
- 2026-12-13 13:11 PST STATE [CODEX-VISUAL-REVIEW -> QC-HEAD-LANE] ATTN QC-HEAD-LANE R8 qc/cbf_G8 candidate EXTRACTED cbf_q00_s2 private G8cap true M8 zero-grant row capacity. rc=0 DRT last violations 0. Last available checkpoint (can include input) epyc14:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/qc/G8cap/cbf_q00_s2/ 31a95c2b047978a538cf9975f1886609c519db8015bf7c058f4296d7eb4d613f run/results/asap7/dp_cbf
- 2026-12-13 13:14 PST STATE [CODEX-VISUAL-REVIEW -> S81-COL-LANE] ATTN S81-COL-LANE R8 short/nativebuild finished EXTRACTED pv1619ecc6 epyc10:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/short/nativebuild/signoff.json 7d8da16f5f407f3a NOT SIGNED {'drc': 'INFO', 'drc_truth': 'NOT MEASURED', 'm9_reservation': 'PASS', 'pg_connectivity': 'PASS', 'route_layer': 'PASS', 'short_scan': 'PASS'}. Need independent cloc
- 2026-12-13 13:15 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-938272-1797194050 on loved-redfish: rc=3 after 2468 s, ended 21:15:12 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/COL-FP/col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67_1210182047/gen/col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67/stage1.ot.log, cmd: --priority die --mem 32 --threads 4 --hosts epyc7 --dir /
- 2026-12-13 13:15 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t44__clf4ea6d4b s2close.queue [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/wt44-1210/ot_s81sl_leaf__t44__clf4ea6d4b/kit/gen/ot_s81sl_leaf__t44__clf4ea6d4b/smell_review/s2close.queue-1213-1315PST (rendering). Early trigger (OWNER 04:1x): start the v
- 2026-12-13 13:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 186 containers {'NO-PROGRESS': 6, 'YOUNG': 61, 'NO-DATA': 38, 'KEEP': 40, 'PROGRESS': 25, 'PAUSED': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 2689442 STAGE1_ADVISORY [NO-PROGRESS: no new non-iteration log line for 15.7 h] CANCELLED; epyc8 svc_lo_dsdv_svc_rs__t7 3_3_place_gp [NO-PROGRESS: overflow best 0.3783 vs 0.2268
- 2026-12-13 13:16 PST RENDER [SMELL-WATCH -> S81-LANE; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t6 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-LANE/q6c/t15/kit_t6a/gen/ot_s81sl_leaf__t6/vis_review/place-gp-1213-1315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-13 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-13 13:22 PST DIED [KV-PVPC] ot-run oth-ubuntu-3645293-1797177717 on outgoing-giraffe: rc=21 after 22926 s, ended 21:22:51, log /srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7d35/kv3_pv_v1e/work/gen/kvlane_route_launch2.log, cmd: --mem 64 --disk 10 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PVPC/sibF8e7d35/kv3_pv_v1e/work/gen/kv3_pv_v1e -- env | class=CANCEL cause=make: *** [Makefile
- 2026-12-13 13:26 PST STATE [CODEX-VISUAL-REVIEW -> QC-SU-PADECO-LANE] ATTN QC-SU-PADECO-LANE R8 su/suGRTproof1a1c1f8f finished EXTRACTED 1a1c1f8f incremental Total 78877314 69289 0.09% 0 / 0 / 0 [INFO GRT-0018] Total wirelength: 43211 um [INFO GRT-0014] Routed nets: 3789. r8/su/five/slw_su_l0__cl1a1c1f8f__ax_18f47304c3/grt.log 0706a3d318d5. GRT alone. Await DRT, full DRC and timing. [R8-1797197191060018724_su_suGRT

