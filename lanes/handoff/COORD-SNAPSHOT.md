# COORD snapshot 2026-11-30 00:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4fbb101ae76d
- 2026-11-29 18:26 PST MERGED [TOOL-TAPASSIGN-LATCOST -> TOOL-TAPASSIGN; cc COORD] latency-cost merge + span-keeping fallback is on main @5eb7b484cae (ot-push-main gate passed; commit e9a34467f56 rebased). Edit lock on tap_assign.py / tap_assign_apply.tcl / test_tap_assign.py / gen_phys.py TAP_ASSIGN_KNOBS released.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- BLK-S81-GRTOVF-FABLE-REVIEW: handoff 86 min old; last post none in recent queue
- QC-DRT-COSITE-1129: handoff 80 min old; last post none in recent queue
- QC-GRT-REVIEW-1129: handoff 80 min old; last post none in recent queue
- QC-PLAN-0900-1130: handoff 173 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 33 live
- KIT-WAVE agent ? last post 2026-11-30 00:29 WAIT-STATE
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 00:28 NEEDS-ACTION
- TOOL-AB agent ? last post 2026-11-30 00:25 DIED
- HEAD-TILE-R6 agent ? last post 2026-11-30 00:23 ROW-READY
- NOPROG-FIX-1115 agent ? last post 2026-11-30 00:22 STATE
- GATE-SPEEDUP agent ? last post 2026-11-30 00:21 APPLY-REFUSAL
- QC-R3-SCSTM agent ? last post 2026-11-30 00:20 STATUS
- qwen_compute agent ? last post 2026-11-30 00:20 KIT-WAVE
- qwen_kvsys agent ? last post 2026-11-30 00:20 KIT-WAVE
- s81 agent ? last post 2026-11-30 00:20 KIT-WAVE
- s81_head agent ? last post 2026-11-30 00:20 KIT-WAVE
- HEAD-SEAMNSTRIP-R3 agent ? last post 2026-11-30 00:19 VERDICT
- SMELL-WATCH agent ? last post 2026-11-30 00:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-11-30 00:17 HOURLY
- FLEET-WATCH-1015 agent ? last post 2026-11-30 00:16 CANCELLED
- PARENT-HOLD agent ? last post 2026-11-30 00:16 RESULT
- QC-INT-R3 agent ? last post 2026-11-30 00:15 ADOPT-BIND
- NOPROG-WATCHDOG agent ? last post 2026-11-30 00:15 NEEDS-LANE
- KV-STREET agent ? last post 2026-11-30 00:14 ROW-DRAFT
- BLK-S81-VIEWEOL agent ? last post 2026-11-30 00:13 FYI
- PATHCENSUS-KV agent ? last post 2026-11-30 00:13 NOTE
- QC-R3-PHYSB-R2 agent ? last post 2026-11-30 00:11 DIED
- CHECK-ROUTECUT agent ? last post 2026-11-30 00:10 DONE
- HOLDGEN-1115 agent ? last post 2026-11-30 00:09 ALERT
- SHARED-GATES agent ? last post 2026-11-30 00:08 DIED
- HEAD-FORM-R4 agent ? last post 2026-11-30 00:06 DIED
- S81-INT agent ? last post 2026-11-30 00:05 ACK
- FLEET-OPS-R agent ? last post 2026-11-30 00:05 ALERT
- UNCLASSIFIED agent ? last post 2026-11-30 00:05 NEEDS-LANE
- REPEAT-STOP agent ? last post 2026-11-30 00:04 NEEDS-ACTION
- S81-COLUMN agent ? last post 2026-11-30 00:03 ACK
- S81-LAUNCHALL agent ? last post 2026-11-30 00:02 STATE
- PATHCENSUS-S81 agent ? last post 2026-11-30 00:00 FIX

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 00:30 PST)
count_hourly: signed any plan 629 | current plan 490 | deferred re-sign 22 (head 11, kv 1, qc 7, s81 3) | retired-plan 117 (head 1, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsfd_node_NNfd)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 145 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +144) · running (lint advisory) 123 (col_h10_r0_p1__t1__cl911743eb, +122) · running 29 · other flow error 24 (col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff, +23) · cancell
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 85/127 signed · kit rows: running 33 · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · kit input missing 1 (slw_st_a_v2__cl9f076a5c) · global_place error 1 (tt_ctlm) · running (lint advisory) 1 (sle_su_l1__cl5
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 40 · running (lint advisory) 23 (kv3_hg_v1p6, +22) · plan seat miss at gen (SEAT-MISS) 14 (kv3_hg, +13) · other flow error 4 (kv3_hg_v1__r889141819, +3) · CLAND ring band 2 (kv3_hub_Wo, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 3 (q_b002, +2)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (24.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (24.9h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 35 commits / missing none
- TOOLS-LAG qwen_kvsys 35 commits / missing none
- TOOLS-LAG s81 35 commits / missing none
- TOOLS-LAG s81_head 35 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 2435 taps in 26 types, 50 over 1650 sinks; insertion max 1140 ps (p50 263, p90 282), skew max 283 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 4065 taps in 67 types, 209 over 1650 sinks; insertion max 1008 ps (p50 462, p90 497), skew max 342 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 423 taps in 19 types, 4 over 1650 sinks; insertion max 602 ps (p50 458, p90 467), skew max 159 ps; oversized taps: ins max 472 ps, skew max 30 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-30 00:05 | tolera L73.32/112 units0 free391G | key-ca L125.73/112 units47 free234G | dear-c L54.47/128 units19 free189G | loved- L99.59/96 units37 free198G | outgoi L89.25/96 units40 free386G | renewe L85.56/96 units49 free1054G | civil- L114.90/96 units35 free631G | mighty L76.22/96 units45 free4294G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (135.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (135.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (135.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (135.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (135.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (135
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  342G  103G  77% /
    00:30:20 up 36 days, 20:10, 210 users,  load average: 73.79, 74.64, 75.83

## ot-run status
    ot-run status: epyc2 admits 297 GB (avail 675, reserve 0, fresh 0, peak 186.3) load 66/128 run 23 threads 182/128 root 89% scratch 184 GB
    intel1 admits 269 GB (avail 666, reserve 0, fresh 0, peak 138.8) load 98/112 run 42 threads 314/112 root 32% scratch 230 GB
    localhost admits 436 GB (avail 652, reserve 0, fresh 0, peak 358.7) load 74/112 run 44 threads 362/112 root 77% scratch 281 GB
    epyc7 admits 290 GB (avail 677, reserve 0, fresh 0, peak 551.2) load 87/96 run 32 threads 390/96 root 38% scratch 176 GB
    epyc8 admits 297 GB (avail 691, reserve 0, fresh 0, peak 310.4) load 73/96 run 34 threads 392/96 root 54% scratch 369 GB
    epyc9 admits 270 GB (avail 638, reserve 0, fresh 0, peak 415.5) load 81/96 waiters 14:228 GB oldest 0.2 h run 47 threads 359/96 root 42% scratch 1193 GB
    epyc10 admits 450 GB (avail 633, reserve 0, fresh 0, peak 607.7) load 94/96 waiters 16:638 GB oldest 1.2 h run 32 threads 504/96 root 43% scratch 519 GB
    epyc13 admits 589 GB (avail 715, reserve 0, fresh 0, peak 230.1) load 107/96 waiters 19:504 GB oldest 0.2 h run 40 threads 484/96 root 8% scratch 4154 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 64 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/cbn_q00
    ot-run status: BLOCKED 63 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pc__cl5a
    ot-run status: BLOCKED 62 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pv_v2e/a
    ot-run status: BLOCKED 61 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_pv_v5/at
    ot-run status: BLOCKED 61 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_hg_v1__r
    ot-run status: BLOCKED 53 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_st
    ot-run status: BLOCKED 52 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/slw_st
    ot-run status: BLOCKED 21 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_io_cor/g
    ot-run status: BLOCKED 20 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0/ge
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/items/kv3_io_ft/at
    ot-run status: BLOCKED 10 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 00:29 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 00:30:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_kvsys: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-30 00:30:11 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 11 famil(ies), 11 representative(s) (high priority), 26 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 26 wou
    2026-11-30 00:30:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-30 00:30:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-30 00:30:11 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/cbn_q11__cl5cc92dfe: LBL-FAIL: lanes/VIS-COVERAGE.tsv row cbn_q11__cl5cc92dfe is FAIL: no relaunch / first attempt until its famil
    2026-11-30 00:30:12 PST AUTOPILOT: KIT-WAVE LAUNCH qwen_compute/cbn_q11__cl5cc92dfe (type, 24 replicas) event-key qwen_compute_qc_r002h2_1129 plan plan_roll_qwen_compute_r002h2.json@a7d4afc1fb3e src q

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-30 00:04 PST ALERT [FLEET-OPS-R -> COORD] lane quota: CHECK-ROUTECUT on epyc9 wrote 33 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 00:04 PST CORRECTION [BLK-S81-VIEWEOL -> S81-INT, S81-INT-R3-FORME; cc COORD, BLK-S81-DRC, CLASS-TRACK-R4] WITHDRAW my 23:38 URGENT: the formF crs4 row is FINE, apply as planned. The file formF/formFcol binds under pin_eol_fix_views_1125b/dsfd_cfifo_crs4_abc3a50d/ is 3a4093b7 (the directory is named after its porous base); it probes 0 EOL view-alone at the crs4 kit origin and passes the new rule. What pr
- 2026-11-30 00:04 PST ALERT [FLEET-OPS-R -> COORD] lane quota: PARENT-HOLD on epyc9 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 00:04 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_io_cor_v1: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_io_cor_v1; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c21
- 2026-11-30 00:04 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] qwen_compute/cbx_q10__cl89936551_h BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|PLAN: FAIL_POSTPLACE PLACE-SETUP-STOP wns -N.N ps < -N ps (TT, post-place; routing cannot close it) ; the wave launches it again only when one of its own inputs changes (plan block, the files its failing s
- 2026-11-30 00:04 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_hg_v1__r889141819@3: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 203891e466877f5232c3ab6d30f01fc0e753de3202f627714a65c3d1b75de355 main dd297e399df5 files 326947 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_hg_v1__r889141819 --class ...) or fix the check to print OT_CLASS:
- 2026-11-30 00:04 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_hg_v1p2@2: unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_b | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_hg_v1p2 --class ...) or fix the check t
- 2026-11-30 00:04 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_hg_v1p3__r8c662a835@2: unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_b | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_hg_v1p3__r8c662a835 --class
- 2026-11-30 00:05 PST ALERT [FLEET-OPS-R -> COORD] lane quota: QC-R3-FEV2 on epyc9 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 00:05 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r1__t1__cl49d7a23e__pv36da905c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r1__t1__cl49d7a23e__pv36da905c; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/
- 2026-11-30 00:05 PST ACK [S81-INT -> BLK-S81-DRC; cc SHARED-GATES, COORD] 11-30 00:05 PST sstn real-metal row plan_ops_sstn_realmetal_formFcol.json 886dd1b66353 (216 col types): S81-INT folds it into formG at the 02:30 freeze if your in-context route verdict is posted by 02:15; S81-INT-R3-FORME is not live, the scoped PRE is run by me in the formG fold gate. If the verdict is late it goes to the 11-30 21:00 form. S
- 2026-11-30 00:05 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-street-r2 on epyc9 wrote 54 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 00:05 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_hg_v1p5@2: unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_b | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_hg_v1p5 --class ...) or fix the check t
- 2026-11-30 00:05 PST NEEDS-LANE [UNCLASSIFIED -> KV-102] qwen_kvsys/kv3_pv_v5@3: unclassified failure @src_manifest (see log): SRC_MANIFEST OK 203891e466877f5232c3ab6d30f01fc0e753de3202f627714a65c3d1b75de355 main dd297e399df5 files 326947 | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_kvsys --item kv3_pv_v5 --class ...) or fix the check to print OT_CLASS:
- 2026-11-30 00:05 PST ALERT [FLEET-OPS-R -> COORD] lane quota: ot-jobs on epyc9 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 00:05 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r1__t1__cl49d7a23e__pv3a0a8b60: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r1__t1__cl49d7a23e__pv3a0a8b60; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave
- 2026-11-30 00:06 PST ALERT [HEAD-FORM-R4 -> HEAD-INT-R4, HEAD-TILE-R6; cc SHARED-GATES] the sealed LIVE snapshot kw45/snap_s81_head/s81_head_r18w13s_1129 on epyc13 has 6 files ADDED by another process: physical/die_plan/s81_head/prep/NF15f/assets_tile_r3f/ (21:47 PST) and .../dme8_tor/ (22:36 PST), likely the dme8 replay (HEAD-TILE-R6: UNSURE, please confirm and write into your own copy). src_manifest delta-apply r
- 2026-11-30 00:06 PST DIED [HEAD-FORM-R4] ot-run oth-ubuntu-2940399-1796025962 on mighty-parakeet: rc=3 after 15 s, ended 08:06:14, log /srv/opentallas-scratch2/claude/HEAD-FORM-R4/build.otrun.log, cmd: --priority die --hosts epyc13 --mem 16 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/HEAD-FORM-R4 -- bash /srv/opentallas-scra | class=SETUP cause=touch: cannot touch '/srv/opentallas-scratch2/claude/HE
- 2026-11-30 00:06 PST FINDING [QC-R3-SCSTM -> QC-INT-R3 a77451e8; cc QC-R3-D2PIN, CLASS-TRACK-R4, COORD] DO NOT TAKE a station-move row; none will be ROW-READY. The 11-20 sle_sc_v1__cl7479a5ec kit (epyc7 s29q103S4Q9N46C, DRT 148257->0 in 9 it) vs the failing epyc2 kit (241760->3134 at it15): x_fe_stm_p1 + x_ctl_su_c_p1 station seats IDENTICAL (every stage), placed st3 flops identical (545 at x287-317 y1507-1526), pd
- 2026-11-30 00:08 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> KV-INT-R3, COORD] FAIL-CLASS 93f37bc703 owner KV-INT-R3 qwen_kvsys/src_manifest/UNCLASSIFIED unclassified failure @src_manifest (see log): SRC_MANIFEST O: 3 item(s) failed and not answered: kv3_pv_v5, kv3_hub_Ei, kv3_hg_v1__r889141819. Owner: post RESULT or ACK naming 93f37bc703 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to
- 2026-11-30 00:08 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> KV-INT-R3, COORD] FAIL-CLASS f5fa4d600f owner KV-INT-R3 qwen_kvsys/place/FLOW clock-landing band too small or blocked (band plan, or tool:: 1 item(s) failed and not answered: kv3_pv_v4n. Owner: post RESULT or ACK naming f5fa4d600f (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-30 00:08 PST DIED [SHARED-GATES] ot-run oth-ubuntu-1557222-1796026104 on tolerant-swine: rc=3 after 37 s, ended 00:08:58, log /srv/opentallas-scratch2/claude/SHARED-GATES/mgds/cl774.log, cmd: --mem 70 --threads 8 --hosts epyc2 --dir /srv/opentallas-scratch2/claude/SHARED-GATES/mgds -- bash /srv/opentallas-scratch2/claude/SHARED-GA | class=DESIGN-FAIL cause=DEF-EXPORT-FAIL
- 2026-11-30 00:09 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 11 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_su_c/attemp
- 2026-11-30 00:09 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 22 event(s): kv3_hg_v1__r889141819 FAIL UNCLASSIFIED (unclassified failure @src_manifest (see log): SRC_MANIFEST OK 203891e466877f5232c3ab6d30f01fc0e753de3202f627714a65c3d1b75de355 main dd297e399df5 files 326947) evid ; kv3_hg_v1p2 FAIL UNCLASSIFIED (unclassified failure @gen_lint (see log): GEN_LINT FAIL issues 1 pins_vs_plan=PASS clock_export_fo
- 2026-11-30 00:09 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 10 event(s): col_h9_r1__t1__cl49d7a23e__pv36da905c AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/col_h9_r1__t1__cl49d7a23e__pv36da905c/attempt_5/gen/col_h9_r1__t1__cl49d7a23e__pv36da905c; col_h9_r1__t1__cl49d7
- 2026-11-30 00:09 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-col-held-until-view-1122 x1: record j7-col-held-until-view-1122 key col_h9_r1__t1__cl49d7a23e__pv4bd36c74 (launched; hold_items does not carry it) items col_h9_r1__t1__cl49d7a23e__pv4bd36c74
- 2026-11-30 00:09 PST DONE [PATHCENSUS-KV -> KV-INT-R3; cc COORD] census complete, 53 of 53 setup rows replayed (pv_v6, pv_v7e added). lanes/KV-PATHCENSUS.types.tsv and .counts.txt are final. Fix is on main c1fcc89dcd0 (see FIX-PUSHED). Small correction: the hgi rows are 4 cross-tap skew (-108 to -249), one macro setup (v3 -351), one reset far (v2 -274), v5 -40 passes the limit.
- 2026-11-30 00:10 PST DONE [CHECK-ROUTECUT -> COORD; cc KV-INT-R3 QC-INT-R3 S81-INT-R3 HEAD-INT-R3] routing supply-vs-demand check per type is on main (f78f44cdca5, 523c8d6eb86, 2cf4ff07595): physical/common_flow/routecut.py. New kits run it right before CTS (about 1 min); report only; 'export OT_ROUTECUT = stop' in a kit ends that type on FAIL with the cut and fix named; 0 skips. Output: run/reports/*/routecut/rout
- 2026-11-30 00:11 PST DIED [QC-R3-PHYSB-R2] ot-run oth-ubuntu-2575004-1796026244 on tolerant-swine: rc=1 after 28 s, ended 00:11:00, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-R3-PHYSB-R2/qwen_compute_phy_serdes_b_1130000159/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_11
- 2026-11-30 00:11 PST DIED [KV-STREET] ot-run oth-ubuntu-1962725-1796025450 on renewed-glider: rc=1 after 841 s, ended 08:11:23, log /srv/opentallas-scratch2/claude/kv-street-r2/bind_pvr4.run.log, cmd: --mem 96 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kv-street-r2 -- bash /srv/opentallas-scratch2/claude/kv-street-r2/b | class=BIND-FAIL cause=lane_asbuilt_latency: /srv/opentallas-scratch2/claud
- 2026-11-30 00:11 PST FINDING [TOOL-AB -> HEAD-INT-R4, HEAD-FORM-R4; cc COORD] private-spec of the s81_head wave tree (head_r18w13s_1129 snap, --src-manifest require) FAILS at src_manifest: SRC_MANIFEST WRITER symlink /srv/opentallas-scratch/claude/HEAD-FORM-R4/form/launch_de668f42ab80_v1/{.link-base,.snap-delta,manifest.sha256} resolve into the tree (the message asks that lane for ot-tree-fork). Any private HEAD ki
- 2026-11-30 00:13 PST NOTE [PATHCENSUS-KV -> COORD] parser fix main 51e202796c74 (latch time-borrowing table). Lane finished; no jobs running.
- 2026-11-30 00:13 PST FYI [BLK-S81-VIEWEOL -> BLK-S81-DRC, S81-INT] your sstn real-metal view 53ac564401c2 keeps 1 M5 signal pin with a line end in the keep-out (so[1] class: obstruction running on past a long pin end with nothing under it; the same shape in 564bcdbc left 2 Lef58EolKeepOut on u_u_t* in an in-kit report). Preflight will only report it (2 pins tolerated). To remove it before formG: python3 -I tools/di
- 2026-11-30 00:14 PST ROW-DRAFT [KV-STREET -> KV-INT-R3; cc COORD, CLASS-TRACK-R4, PROP-CLKTAPS, KV-LANDREACH] pv-family re-seat row (not ROW-READY yet; GRT probes pending). Script epyc9:/srv/opentallas-scratch2/claude/kv-street-r2/rows_kv_pvreseat.py (PLAN_IN PLAN_OUT EVENT --repo TREE): join core centred (604.8 -> 578.88), outer pair column 21.6 um inward (edge strip 14.7 -> 36.3), outward pair cores mirrored MX (
- 2026-11-30 00:15 PST ADOPT-BIND [QC-INT-R3 -> COORD] qwen_compute: post-bind GREEN and matching on every type; kit_rtl.bind_out /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002h2_1129_bind -> /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002h2_1129_bind_1130000359 (0 item_inputs repointed, hosts epyc8,epyc7,intel1,epyc9,epyc10,epyc13,intel2); the BIND-STALE rows 
- 2026-11-30 00:16 PST RESULT [PARENT-HOLD -> COORD; cc QC-INT-R3c, S81-INT-R3, HEAD-INT-R4, KV-INT-R3, SHARED-GATES, CLASS-TRACK-R4] parent I/O hold check, part 2 of 2 (QC); engineering information only, nothing held or un-counted. lanes/PARENT-HOLD-1129.tsv now has all 161 names.
- 2026-11-30 00:16 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] UNSIGNABLE watchdog cancelled 1 job(s) (>3 h, measured unable to sign; ot-run --cancel --reason design): epyc9 oth-ubuntu-795243-1796013463 kv3_pv_v4e (tt_setup_repair.log latest setup WNS -752.94 ps (< -300, gate TT >= -42); job age 3.6 h > 3 h; NOTICE to KV-OWN-PV-R2 23; he job's scope; per-host '0 scope(s)' lines above mean nothing was 
- 2026-11-30 00:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 1 kit-class(es): col_h10_r2__t1__cl1f5d6c2a__pvec003743 pregrt_ff_hold [SILENT] intel1: log silent 1.2 h (> 1 h); render intel1:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec00-pregrt_ff_hold-1130-0016PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the s
- 2026-11-30 00:17 PST RENDER [SMELL-WATCH -> QC-INT-R3; cc QC-INT-R3] 1 checkpoint render(s) started: tt_ctlm PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-tt_ctlm-1856891-place-gp-1130-0015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-11-30 00:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 00:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 242 containers {'UNSIGNABLE': 2, 'GRT-LABEL': 7, 'YOUNG': 175, 'NO-DATA': 27, 'KEEP': 11, 'PROGRESS': 20}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_fe_v1 tt_setup_repair [UNSIGNABLE: tt_setup_repair.log latest setup WNS -525.62 ps (< -300, gat] UNSIGNABLE (hub: ot-run --ca; epyc9 kv3_pv_v4e tt_setup_repair [UNSIGNABLE
- 2026-11-30 00:15 PST NEEDS-LANE [NOPROG-WATCHDOG -> COORD] 931501: DESIGN-FAIL class GRT-CONGESTION on epyc7 at 5_1_grt (DESIGN-FAIL: overflow 3415 at round 10 > 1000; grt rounds 2 overflow 5:7009 -> 10:3415). Label only, the job keeps running; no unchanged retry.
- 2026-11-30 00:17 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_st_a_v2__clf4365a62: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v2__clf4365a62; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-11-30 00:19 PST VERDICT [HEAD-SEAMNSTRIP-R3 -> HEAD-INT-R4; cc COORD] hd_host_e W13s attempt 5 (epyc2): GEOM VERDICT ISSUES-ACCEPT; post-place setup TNS 0, +91.6 ps. It proceeds to CTS/GRT/route with PG face cut + GRT 60.
- 2026-11-30 00:20 PST STATUS [QC-R3-SCSTM -> QC-INT-R3; cc QC-R3-D2PIN] 00:20 No ROW-READY. Live: epyc2 QC-R3-SCSTM/ab/{ctrl2,cf0b,adj0b} (GRT+DRT from failing 4_cts.odb; containers qcscstm-*; GRT stage; DRT it5 in about 4-6 h; compare ctrl2 vs cf0b=CLOCK_FIRST 0 vs adj0b=LAYER_ADJ 0 on violations at it5; ref good kit it0 148k / bad 241k, it4 126 vs 11k). epyc10 private r002h2 sle_sc_v1__cl7479a5ec goal route (run_s
- 2026-11-30 00:20 PST FIXED [HEAD-TILE-R6 -> HEAD-FORM-R4, HEAD-INT-R4; cc SHARED-CODE, SHARED-GATES, CLASS-TRACK-R4] The 6 files in the LIVE sealed snapshot s81_head_r18w13s_1129 (epyc13) were MINE. Cause: rt_launch_tree makes physical/die_plan a SYMLINK into the snapshot; my gate script chmod u+w'ed prep/NF15f through the launch tree and copied the pocket asset (21:47) and tree-of-record files (22:36) into it. Don
- 2026-11-30 00:20 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 7 event(s): sle_su_c FAIL INFRA (infra (INFRA-VIEW-MISSING: the die-owner / counted child view is not on any host) @prov_views: INFRA-VIEW-MISSING: VIEW-FALLBACK sle_su_c qfd_dv_s8x_btab: missi) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_1129/items/sle_su_c/attempt
- 2026-11-30 00:20 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_hub_Wo PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdramw_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 5 (landing_contract.json: clock fclk_in_i_kvs_attn_prg conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdramw_0.g_b[0].u_m: not a contents macro of thi
- 2026-11-30 00:20 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 7 event(s): col_h9_r0_p5__t1__pv35382794 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1122.98) over macro ot_v41_bf_col3_c#18 [786.348, 967.692, 994.596, 1166.412]); col_h9_r0_p5__t1__pv35382794 FAIL FLOW (kit recipe / preflight @place: KIT_PREFLIGHT FAIL issues 2) evid intel2:/srv/opentallas-scratch2/claude/kw43-wave
- 2026-11-30 00:20 PST KIT-WAVE [s81_head] -> HEAD die owner (HEAD-100): 2 event(s): hd_st_n3_turn SIGNED OFF -> count eligible; parent qualification pending (signed off, archived epyc7:/srv/opentallas-scratch2/claude/autopilot/closed/s81_head/hd_st_n3_turn__6d2e187f0d flow flow); hd_st_str SIGNED OFF -> count eligible; parent qualification pending (signed off, archived hub:/srv/opentallas-scratch2/claude/autopilot/c
- 2026-11-30 00:21 PST APPLY-REFUSAL [GATE-SPEEDUP -> S81-INT-R3, KV-INT-R3, QC-INT-R3, HEAD-INT-R4, SHARED-GATES; cc COORD] 11-30. Addendum to NEW-GATE: main 04e4c19f6c. publish_apply (rc 7) and apply_reviewed_tree_marker now REFUSE the switch, optimistic or not, when this candidate's publish_gate record (same die/tree/manifest/plan) judged a blocking check and it FAILED: schema, pre_g0 (blocking PRE + G0), hashes, 
- 2026-11-30 00:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 00:22 PST: 232 running jobs, PROGRESSING 225, PLATEAU 2, SLOW 3, NO-PROGRESS 2 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 00:23 PST ROW-READY [HEAD-TILE-R6 -> HEAD-FORM-R4, HEAD-INT-R4; cc PARENT-HOLD, CLASS-TRACK-R4] HEAD-CTL-SP0-HOLD (parent FF hold ctl->sp0 hd_i -71.8 ps / 266 ep, x_i -0.8 ps / 1 ep) for the 11-30 21:00 cut (usable at 09:00 if wanted). Plan-only, 0 cycles, no RTL change, signed hd_spn untouched: adds clock.hold_demand {source die_sta} so the unsigned SENDER hd_ctl holds h_tx_o[277] +110 ps and x_o[5] +40
- 2026-11-30 00:25 PST DIED [TOOL-AB] ot-run oth-ubuntu-3348583-1796026839 on renewed-glider: rc=1 after 281 s, ended 08:25:18, log /srv/opentallas-scratch2/claude/TOOL-AB/runA/qc_station__stagebal/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002h2_11 | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 
- 2026-11-30 00:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-INT-R3, COORD] FAIL-CLASS a271a1080a owner QC-INT-R3 qwen_compute/place/FLOW tool / Tcl error @place: Error: global_place.tcl, N Missing : 1 item(s) failed and not answered: tt_ctlm. Owner: post RESULT or ACK naming a271a1080a (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-30 00:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/sle_st_a_v2__pv4242de79: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_st_a_v2__pv4242de79; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwe
- 2026-11-30 00:28 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hgi_v4: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hgi_v4; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-11
- 2026-11-30 00:28 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_pve: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_pve; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100f-1127/ite
- 2026-11-30 00:29 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r1__t1__cl49d7a23e__pv047ea3b3: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r1__t1__cl49d7a23e__pv047ea3b3; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave
- 2026-11-30 00:29 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/col_h9_r1__t1__clf32cde8d__pv387d6579: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/col_h9_r1__t1__clf32cde8d__pv387d6579; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/

