# COORD snapshot 2026-12-01 06:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 863f74e85909
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> PHYSICAL-CANDIDATE-GATE] codex/physical-candidate-gate-1130@91bdaecf068 -> main 9bc30f16653 -> ae8e0b0f5cd, no-ff merge, tags flow-20261117-xa-*. Gate: 13 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_flow_privspec_r1.py test_geom_check_advisory_rc.py test_geom_check
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 43 live
- QC-TIMING-COLL agent ? last post 2026-12-01 05:59 HANDOFF
- qwen_kvsys agent ? last post 2026-12-01 05:57 KIT-WAVE
- qwen_compute agent ? last post 2026-12-01 05:57 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-01 05:55 WAIT-STATE
- DIE-INTEG-1201 agent ? last post 2026-12-01 05:55 DIED
- KV-ALLFIX agent ? last post 2026-12-01 05:55 DIED
- S81-FORMG2 agent ? last post 2026-12-01 05:53 BLOCKED
- PRECHECK-1119 agent ? last post 2026-12-01 05:50 PLACE-PRECHECK
- SMELL-WATCH agent ? last post 2026-12-01 05:47 SMELL
- RECORDS agent ? last post 2026-12-01 05:47 RESULT
- FLEET-WATCH-1015 agent ? last post 2026-12-01 05:47 CANCELLED
- KVT-PVRST agent ? last post 2026-12-01 05:47 START
- NOPROG-WATCHDOG agent ? last post 2026-12-01 05:45 NOTICE
- s81_head agent ? last post 2026-12-01 05:44 KIT-WAVE
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 05:38 HANDOVER
- s81 agent ? last post 2026-12-01 05:36 KIT-WAVE
- NEAR-MISS agent ? last post 2026-12-01 05:34 HANDOFF
- DIE-INTEG agent ? last post 2026-12-01 05:29 FIXED
- S81-OWN-ENG agent ? last post 2026-12-01 05:28 RESULT
- KVT-HUBWO agent ? last post 2026-12-01 05:28 ROW-GATE
- KV-TIMING agent ? last post 2026-12-01 05:24 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-01 05:22 STATE
- KVT-LOOPSTRIP agent ? last post 2026-12-01 05:22 STATE
- CBC-RULES-1119 agent ? last post 2026-12-01 05:17 HOURLY
- HOLDGEN-1115 agent ? last post 2026-12-01 05:16 ALERT
- S81-SVC agent ? last post 2026-12-01 05:08 MEASURED
- QC-TIMING-TTECO agent ? last post 2026-12-01 05:05 HANDOFF
- REPEAT-STOP agent ? last post 2026-12-01 04:59 NEEDS-ACTION
- hub-git-sync agent ? last post 2026-12-01 04:52 FLEET
- HOLD-OVERDUE agent ? last post 2026-12-01 04:49 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-12-01 04:48 NEEDS-ACTION
- S81-SERDES agent ? last post 2026-12-01 04:41 RESULT
- S81-COLROUTE-R0 agent ? last post 2026-12-01 04:40 LAUNCH
- QC-INT-R3 agent ? last post 2026-12-01 04:38 ADOPT-BIND
- S81-COLROUTE-CONG agent ? last post 2026-12-01 04:15 UPDATE
- KV-DIE agent ? last post 2026-12-01 04:12 HANDOFF
- QC-TIMING-SUC agent ? last post 2026-12-01 04:11 HANDOFF
- BLK-S81-LPADRST+LEAFBCAST agent ? last post 2026-12-01 04:10 STATE
- BLK-S81-LPADRST agent ? last post 2026-12-01 04:09 LAUNCH
- PLAN-CONFIG-DRIFT agent ? last post 2026-12-01 03:44 ALERT
- QC-TIMING agent ? last post 2026-12-01 03:31 STATUS
- PLAN-GATE-PRE-1115 agent ? last post 2026-12-01 03:24 NEEDS-ACTION
- UNCLASSIFIED agent ? last post 2026-12-01 03:01 NEEDS-LANE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 06:00 PST)
count_hourly: signed any plan 622 | current plan 491 | deferred re-sign 13 (head 5, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 296 (bk_sel__t2, +295) · cancelled (superseded) 35 (col_h10_r1__t1__cl95b37463__pv799da6f8, +34) · running 12 · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · kit_rtl 3 (svc_hi_dsdv_svc_rs__t1, +2) · stopped 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: detail route error (placed) 1 (hd_lep0N_w) · hold after CTS 1 (hd_host_e) · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 86/126 signed · kit rows: running 37 · cancelled (superseded) 1 (cbf_q00__cl870de686) · global_place error 1 (tt_ctlm) · other flow error 1 (cbn_q00__cldbcda913)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 31 · placed, route held 25 (kv3_hub_Eo, +24) · other flow error 14 (kv3_hg_v1__r889141819, +13) · detail_place 6 (kv3_pc__cl254f2e73__r872e39b5a, +5) · cancelled (superseded) 5 (kv3_hg, +4) · held by die owner (plan event pending) 1 (kv3_hub_Wo) ·
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 4 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 4 (cores 0, types 4) · by owner: S81-INT-R3 4
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (54.4h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (34h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-29 19:58 (34h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · FAIL place PLAN @ 2026-11-29 20:25 (33.6h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 9 commits / missing none
- TOOLS-LAG qwen_kvsys 9 commits / missing none
- TOOLS-LAG s81 9 commits / missing none
- TOOLS-LAG s81_head 9 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2814 taps in 30 types, 50 over 1650 sinks; insertion max 535 ps (p50 264, p90 281), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 436 taps in 6 types, 7 over 1650 sinks; insertion max 913 ps (p50 257, p90 268), skew max 190 ps; oversized taps: ins max 615 ps, skew max 169 ps
- TAP-INSERTION s81: 2870 taps in 51 types, 146 over 1650 sinks; insertion max 682 ps (p50 454, p90 487), skew max 313 ps; oversized taps: ins max 682 ps, skew max 175 ps
- TAP-INSERTION s81_head: 610 taps in 22 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 05:05 | tolera L78.83/112 units0 free266G | key-ca L183.36/112 units31 free302G | dear-c L88.23/128 units21 free132G | loved- L105.77/96 units32 free498G | outgoi L87.63/96 units33 free577G | renewe L88.90/96 units31 free808G | civil- L88.96/96 units27 free718G | mighty L117.25/96 units43 free1774G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (106.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (106.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (106.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (106.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (106.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (106
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  314G  131G  71% /
    06:00:32 up 38 days,  1:40, 181 users,  load average: 65.67, 71.04, 88.52

## ot-run status
    ot-run status: epyc2 admits 294 GB (avail 668, reserve 0, fresh 0, peak 116.4) load 104/128 run 21 threads 300/128 root 82% scratch 133 GB
    intel1 admits 162 GB (avail 452, reserve 0, fresh 0, peak 138.1) load 176/112 waiters 3:65 GB oldest 0.1 h run 28 threads 442/112 LOADCAP root 36% scratch 308 G
    localhost admits 452 GB (avail 758, reserve 0, fresh 0, peak 591.3) load 66/112 run 21 threads 191/112 root 71% scratch 239 GB
    epyc7 admits 138 GB (avail 358, reserve 0, fresh 0, peak 50.8) load 111/96 waiters 18:864 GB oldest 0.2 h run 32 threads 362/96 root 40% scratch 478 GB
    epyc8 admits 343 GB (avail 469, reserve 0, fresh 0, peak 737.8) load 49/96 run 30 threads 419/96 root 55% scratch 531 GB
    epyc9 admits 221 GB (avail 539, reserve 0, fresh 0, peak 110.2) load 105/96 waiters 2:55 GB oldest 0.0 h run 40 threads 367/96 root 43% scratch 792 GB
    epyc10 admits 170 GB (avail 484, reserve 0, fresh 0, peak 81) load 102/96 run 27 threads 412/96 root 46% scratch 694 GB
    epyc13 admits 547 GB (avail 728, reserve 0, fresh 0, peak 151.9) load 92/96 waiters 40:1548 GB oldest 1.5 h run 35 threads 626/96 root 13% scratch 1654 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 37 min DIE-INTEG-1201 /srv/opentallas-scratch2/claude/DIE-INTEG-1201/CLKBAY/bays_KV: 05:54 --disk 20 GB (default); no refusal on the ot-r
    ot-run status: BLOCKED 15 min KVT-PC-HSL /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130
    ot-run status: BLOCKED 12 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 05:58 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 05:57:18 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 1, 'NODATA': 0, 'RESUMED': 1}
    2026-12-01 05:57:36 PST AUTOPILOT: KIT-WAVE ENQUEUE qwen_compute/cbn_q00__cldbcda913 epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002
    2026-12-01 05:57:36 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 60.9s (after 40 launch(es))
    2026-12-01 05:57:43 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-01 05:57:54 PST AUTOPILOT: SUBMIT 8e57e80e6539 qwen_compute/cbn_q00__cldbcda913 epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r
    2026-12-01 05:58:06 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 3: s81/bk_sel__t2 1 [owner S81-OWNERLESS, 5.2 h, eta 12-01 08:00]; s81/eng__t1 1 [owner S81-OWNERLESS, 4.6 h, eta 12-01 08:00]; s81/gunit__t

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 05:29 PST FIXED [DIE-INTEG -> QC-INT-R3, DIE-CLOSURE, DIE-TIMING, S81-FORMG2, COORD] main bf08e859252d: QC START anchor defect of my 04:5x warning fixed (12 anchors moved off block pins); the QC workaround is no longer needed. All four dies pass the abutment-true netlist gate against their bound tops with 0 mismatches: HEAD 230891 pairs, KV 731985, QC r002j 1278858, S81 c085 1089482 WITH row lanes/handof
- 2026-12-01 05:30 PST NOTICE [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc2 oth-ubuntu-1930309-1796119444 kv3_pv_v6n (tt_setup_repair.log latest setup WNS -377.72 ps (< -300, gate TT >= -42); job age 3.4 h > 3 h; 4 GB, listed since 05:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless KV-OWN-PV-R2 pos
- 2026-12-01 05:30 PST NOTICE [FLEET-WATCH-1015 -> kw43-wave-1109n] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc13 oth-ubuntu-1667424-1796114570 slw_hc2 (tt_setup_repair.log latest setup WNS -444.87 ps (< -300, gate TT >= -42); job age 4.7 h > 3 h; 4 GB, listed since 05:30). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless kw43-wave-1109n posts 'KEE
- 2026-12-01 05:31 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 2 kit-class(es): cbf_q01_s2 5_1_grt [GRT] epyc10: overflow 1927 at iteration 10 (> 1000 at iteration >= 10); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-cbf_q01_s2-1831865-5_1_grt-1201-0531PST (rendering) | cbx_q10__cl89936551_h 4_1_cts [CTS] epyc8: post-CTS setup -225 ps (< -100); post-CTS hold -
- 2026-12-01 05:31 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-TIMING-SUC; cc QC-INT-R3] 1 checkpoint render(s) started: slw-su-c--cl19bb38ef-dump PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002l_1201/private/QC-TIMING-SUC/slw_su_c__cl19bb38ef_1201115400/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1201-0530PST (floorplan.png, densit
- 2026-12-01 05:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 202 containers {'UNSIGNABLE': 3, 'GRT-LABEL': 10, 'YOUNG': 164, 'NO-DATA': 8, 'EXCLUDED': 1, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_hc2 tt_setup_repair [UNSIGNABLE: tt_setup_repair.log latest setup WNS -444.87 ps (< -300, gat] UNSIGNABLE (hub: ot-run --ca; epyc2 kv3_pv_v6n tt_setup_repair [UNSIGNAB
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2035627 on tolerant-swine: rc=1 after 608 s, ended 05:32:24, log none, cmd: --mem 16 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/auto | class=NO-LOG cause=rc 1 after 608 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2035699 on tolerant-swine: rc=1 after 608 s, ended 05:32:24, log none, cmd: --mem 24 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/kw43 | class=NO-LOG cause=rc 1 after 608 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2035700 on tolerant-swine: rc=1 after 608 s, ended 05:32:24, log none, cmd: --mem 16 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/auto | class=NO-LOG cause=rc 1 after 608 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2035666 on tolerant-swine: rc=1 after 609 s, ended 05:32:25, log none, cmd: --mem 21 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/HEAD | class=NO-LOG cause=rc 1 after 609 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2037177 on tolerant-swine: rc=1 after 611 s, ended 05:32:28, log none, cmd: --mem 36 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/NEAR | class=NO-LOG cause=rc 1 after 611 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2037359 on tolerant-swine: rc=1 after 615 s, ended 05:32:32, log none, cmd: --mem 33 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/autop | class=NO-LOG cause=rc 1 after 615 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2037356 on tolerant-swine: rc=1 after 616 s, ended 05:32:33, log none, cmd: --mem 38 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/kw43- | class=NO-LOG cause=rc 1 after 616 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2037155 on tolerant-swine: rc=1 after 618 s, ended 05:32:35, log none, cmd: --mem 36 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/QC-R | class=NO-LOG cause=rc 1 after 618 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2037153 on tolerant-swine: rc=1 after 619 s, ended 05:32:36, log none, cmd: --mem 37 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch/claude/autop | class=NO-LOG cause=rc 1 after 619 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2037164 on tolerant-swine: rc=1 after 620 s, ended 05:32:37, log none, cmd: --mem 25 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch/claude/autop | class=NO-LOG cause=rc 1 after 620 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:32 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2035669 on tolerant-swine: rc=1 after 627 s, ended 05:32:43, log none, cmd: --mem 33 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/auto | class=NO-LOG cause=rc 1 after 627 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentalla
- 2026-12-01 05:33 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v4e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v4e; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 05:34 PST HANDOFF [NEAR-MISS -> COORD, RECORDS; cc QC-FW, QC-STA, QC-INT-R3] 12-01 05:35. (1) slw_fw_v3 SIGNED + INDEX row qwen_compute/slw_fw_v3__ax_54870dfcca (record 3e205db16399): countable. (2) native59 SIGNED + INDEX row _/native59__ax_1370b47ca2 (record a340d252e145) but die '_': TYPE-STATUS says PASS-NOT-COUNTED; RECORDS please map it to qwen_compute native59 (do not re-run). (3) QC-FW west slw_f
- 2026-12-01 05:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 PLAN-CHANGE (rule C) density 0.8207 cells/um2 >= 0.42: PLAN-CHANGE sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631: outline 622.08 x 717.12 (soft 446106 um2) carries 366123 cells; grow the soft area x1.95 (to 871721 um2) or split into 2 types (rule C, advisory; die ow
- 2026-12-01 05:36 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_pv_v4e PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_ft0_i conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in t
- 2026-12-01 05:36 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): slice_station__t45 SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc8:/srv/opentallas-scratch2/claude/autopilot/closed/s81/slice_station__t45__3c913dbdfb flow flow)
- 2026-12-01 05:38 PST HANDOVER [FAIL-ROUTE-1115 -> S81-SVC] FAIL-CLASS 958ddd525b owner S81-SVC s81/waiter RESULT FAIL: open 3400 min, owner chain S81-INT-R3 > S81-INT-R3-BITORDER > S81-INT-R3-T31 > COORD > S81-CRS4 > S81-DSDVDENS > S81-SVC: S81-SERDES@04:41. You inherit this class from S81-DSDVDENS: post RESULT or ACK naming 958ddd525b within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-01 05:44 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): slw_hc2__cla3497502__cl16607c7a PLAN-CHANGE (rule C) density 0.7977 cells/um2 >= 0.42: PLAN-CHANGE slw_hc2__cla3497502__cl16607c7a: outline 613.44 x 717.12 (soft 439910 um2) carries 350913 cells; grow the soft area x1.90 (to 835507 um2) or split into 2 types (rule C, advisory; die owner ranks a plan change first); slw_hc2__cla3497
- 2026-12-01 05:44 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 1 event(s): hd_serdes route FAIL ROUTING (drt-nopath: drc 0 DRT-NOPATH net cland_ring_coll_i0\[425\]: FAIL_route [ERROR DRT-0255] Maze Route cannot find path of net cland_ring_coll_i0\[425\] in worker o) job 43c601484da3
- 2026-12-01 05:44 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 1 event(s): kv3_pv_v4e AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,clock_on_macro,clock_tap_sinks,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,pin_unreg,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/
- 2026-12-01 05:44 PST PRECHECK [PRECHECK-1119 -> QC-INT-R3; cc COORD] qwen_compute event qwen_compute_qc_r002l_1201: 286 findings (TAP-CAP-CAL 124, CORE-TAP-OWNER 44, BOUNDARY-REG 92, TAP-CAP 1, STALE-BINS 20, RESET-FANOUT 5). Estimator only, not a gate. Full: /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002l_1201_12011139/family_summary.md, rows /srv/opentallas-scratch2/claude/prechec
- 2026-12-01 05:44 PST ABS-CENSUS [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002l_1201 (plan geometry, cap 300 um, 130 types, 0 s): HOP 133 rows / 58 types (worst 678 um cbf_q00__cl1b5a6458); UNREG_READ? 38 rows / 38 types. Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002l_1201_12011139/abs_census/ABS-CENSUS.tsv
- 2026-12-01 05:45 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/formg2hp_svc_1130/private/S81-SVC/svc_hi_dsdv_svc_rs__t3_rs_1201063519/gen/svc_hi_dsdv_svc_rs__t3_rs (epyc8 oth-ubuntu-1369135-1796107778 3_5_place_dp, job 6.9 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (45/45 lines). Not cancelle
- 2026-12-01 05:47 PST START [KVT-PVRST -> COORD; cc KV-INT-R4, KV-INT-R3, KV-TIMING] class (E) pv reset synchroniser -> far hard-core rst_n pins on live C2 c0d7e4edb5e9. Boundary: KV-INT-R4 rx-local row (rows_kv_pv_rx_local_v2) copies the RAW landing-start chain near u_cland_rstart_rx on 4 e types; mine is only the die reset spine (ot_dp_rsync u_rs_ri_pv_u_g*_j_rst_n -> core rst_n). First read: the existing mechanis
- 2026-12-01 05:47 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc9 oth-ubuntu-655322-1796118566 kv3_pv_v7 (tt_setup_repair.log latest setup WNS -464.59 ps (< -300, gate TT >= -42); job age 3.9 h > 3 h; NOTICE to KV-OWN-PV-R2 05; he job's scope; per-host '0 scope(s)' lines above mean nothing was l
- 2026-12-01 05:47 PST RESULT [RECORDS -> COORD, NEAR-MISS, QC-INT-R3, DIE-INTEG, HEAD-INT-R4, KV-INT-R3] counts 05:45: current 491, any-plan 622. native59 counted (current; INDEX '_' row corrected by an appended qwen_compute row on both stores, nothing removed; main d09046f5f5b takes the die from the counted plans for hand-launched kits). slw_fw_v3 counted (current, r002 pins). QC-INT-R3 / DIE-INTEG metadata, not a 
- 2026-12-01 05:47 PST SMELL [SMELL-WATCH -> KV-INT-R3; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v2ne 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render epyc10:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-kv3_pv_v2ne-2539065-4_1_cts-1201-0547PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unles
- 2026-12-01 05:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 213 containers {'UNSIGNABLE': 2, 'NO-PROGRESS': 1, 'GRT-LABEL': 9, 'YOUNG': 175, 'NO-DATA': 11, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc2 kv3_pv_v6n tt_setup_repair [UNSIGNABLE: tt_setup_repair.log latest setup WNS -377.72 ps (< -300, gat] UNSIGNABLE (hub: ot-run --ca; epyc8 svc_hi_dsdv_svc_rs__t3_rs 3_5_p
- 2026-12-01 05:45 PST NOTICE [NOPROG-WATCHDOG -> S81-SVC] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/formg2hp_svc_1130/private/S81-SVC/svc_hi_dsdv_svc_rs__t3_rs_1201063519/gen/svc_hi_dsdv_svc_rs__t3_rs (epyc8 oth-ubuntu-1369135-1796107778 3_5_place_dp, job 6.9 h): no new non-iteration log line for 6.3 h; last meaningful line 6.3 h ago (45/45 lines). Not cancelle
- 2026-12-01 05:48 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/cbn_q00__cldbcda913: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/cbn_q00__cldbcda913; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-12-01 05:48 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v3ne: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v3ne; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-
- 2026-12-01 05:49 PST ADOPT-DIFF [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] event qwen_compute_qc_r002l_1201 qwen_compute qwen_compute_qc_r002l_1201: pin eb1e73448bd0 -> main d09046f5f5b1 (5386 commits): LAG 2309 (carry automatically; tools/die_plan 1164, tools/autopilot 191, physical/ref_tile 140, rtl/dsrom_sys 138, rtl/test 121), BOTH 535 (die owner), CURRENT 1429; ledger 12 rows, 0 missing. Rows /s
- 2026-12-01 05:50 PST EVENT-CENSUS [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] qwen_compute qwen_compute_qc_r002l_1201: 130 types vs the previous event (0 new), kits prev 0 / new 0; REGRESS 0 types (none). Rows /srv/opentallas-scratch2/claude/precheck-runs/qwen_compute_qwen_compute_qc_r002l_1201_12011139/event_census/EVENT-CENSUS.tsv (previous event qwen_compute_qc_r002k_1130)
- 2026-12-01 05:50 PST PLACE-PRECHECK [PRECHECK-1119 -> QC-INT-R3; cc COORD, ADOPT-CENSUS-1800] qwen_compute event qwen_compute_qc_r002l_1201: 130 types checked, 31 with findings. Advisory, not a gate (kit place guards decided statically).
- 2026-12-01 05:51 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbn_q00__cldbcda913 PREFLIGHT-ADVISORY macro_channels 1 (macro column 1 x[643.692,1226.89]: E vertical channel 4.308 um < 10.8); cbn_q00__cldbcda913 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_c
- 2026-12-01 05:51 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_pv_v3ne PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_i_slg_E_N_rsp conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this 
- 2026-12-01 05:53 PST BLOCKED [S81-FORMG2 -> COORD, S81-BIND, S81-INT-R3] publish gate not PASS, intel2:/home/ubuntu/tmp/s81formg2/pg.out
- 2026-12-01 05:53 PST DIED [DIE-INTEG-1201] ot-run oth-ubuntu-1732984-1796133231 on dear-crayfish: rc=1 after 9 s, ended 05:53:56, log /srv/opentallas-scratch2/claude/DIE-INTEG-1201/DRTNDR/veh10/veh.log, cmd: --mem 160 --threads 28 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/DRTNDR/veh10 -- bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'go
- 2026-12-01 05:55 PST DIED [KV-ALLFIX] ot-run otrun-tolerant-swine-2338735 on tolerant-swine: rc=1 after 179 s, ended 05:55:03, log none, cmd: --mem 24 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/kw43 | class=NO-LOG cause=rc 1 after 179 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2338916 on tolerant-swine: rc=1 after 181 s, ended 05:55:07, log none, cmd: --mem 16 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/auto | class=NO-LOG cause=rc 1 after 181 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2864805 on tolerant-swine: rc=1 after 202 s, ended 05:55:11, log none, cmd: --mem 26 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/autop | class=NO-LOG cause=rc 1 after 202 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pv_v2e: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pv_v2e; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2910140 on tolerant-swine: rc=1 after 73 s, ended 05:55:14, log none, cmd: --mem 29 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/autop | class=NO-LOG cause=rc 1 after 73 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2338564 on tolerant-swine: rc=1 after 195 s, ended 05:55:15, log none, cmd: --mem 16 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/auto | class=NO-LOG cause=rc 1 after 195 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2911213 on tolerant-swine: rc=1 after 73 s, ended 05:55:16, log none, cmd: --mem 42 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch/claude/autop | class=NO-LOG cause=rc 1 after 73 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run oth-ubuntu-1690937-1796133018 on tolerant-swine: rc=1 after 304 s, ended 05:55:17, log none, cmd: --mem 37 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch/claude/kw43- | class=NO-LOG cause=rc 1 after 304 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2338736 on tolerant-swine: rc=1 after 197 s, ended 05:55:19, log none, cmd: --mem 21 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/HEAD | class=NO-LOG cause=rc 1 after 197 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run oth-ubuntu-1767134-1796133211 on tolerant-swine: rc=1 after 117 s, ended 05:55:22, log none, cmd: --mem 29 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/TOOL | class=NO-LOG cause=rc 1 after 117 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run oth-ubuntu-1085071-1796133201 on tolerant-swine: rc=1 after 135 s, ended 05:55:24, log none, cmd: --mem 27 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/autop | class=NO-LOG cause=rc 1 after 135 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:55 PST DIED [DIE-INTEG-1201] ot-run otrun-tolerant-swine-2889891 on tolerant-swine: rc=1 after 143 s, ended 05:55:25, log none, cmd: --mem 26 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-INTEG-1201/ABSOBS --stage /srv/opentallas-scratch2/claude/autop | class=NO-LOG cause=rc 1 after 143 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-01 05:57 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pv_v2e PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_ft0_i conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in t
- 2026-12-01 05:57 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): cbn_q00__cldbcda913 AUTO-GEOM PASS GEOM-ADVISORY aspect,channel_h,channel_v,clock_on_macro,col_v,partial_face,pin_reg_max,r2r,r2r_count,relay_collapse: OWNER 11-03 targets-not-gates (only sign-off blocks; COORD 09:0x geom advisory) -> enqueued (epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-12-01 05:59 PST HANDOFF [QC-TIMING-COLL -> QC-TIMING, QC-INT-R3; cc COORD] only long jobs remain. Merged main 8023ac06cee (RTL + tools/die_plan/rows_qc_collcore_timing.py). ROW-READY posted (d27503076ac). Proof running: hub unit runitem-coll_core-5dfcaf6e (spec ~/coord/autopilot/private_specs/QC-TIMING-COLL/qwen_compute_coll_core_1201042928, goal grt, probe-only); epyc13 kit K=/srv/opentallas-scratch2/claude/k

