# COORD snapshot 2026-11-28 19:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 96341123f7fc
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 12 live
- S81-INT-R3 agent ? last post 2026-11-28 19:29 DEFERRED
- HEAD-INT-R3 agent ? last post 2026-11-28 19:29 UPDATE
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 19:29 FIXED
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 19:28 NEEDS-ACTION
- CLASS-TRACK-R3 agent ? last post 2026-11-28 19:27 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-11-28 19:22 STATE
- QC-INT-R3 agent ? last post 2026-11-28 19:22 START
- CBC-RULES-1119 agent ? last post 2026-11-28 19:17 HOURLY
- AUTO-CLEAN agent ? last post 2026-11-28 19:16 ALERT
- MERGE-QUEUE agent ? last post 2026-11-28 18:54 DRIFT
- KIT-WAVE agent ? last post 2026-11-28 18:51 WAIT-STATE
- PROGRESS-WATCH agent ? last post 2026-11-28 18:36 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 19:30 PST)
count_hourly: signed any plan 608 | current plan 485 | deferred re-sign 22 (hbm 1, head 10, qc 6, s81 5) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 69/72 signed · open: no kit-wave row 2 (dsdv_gunit_l4r, dsfd_su_t_rxsb) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 194 (bk_sel__t2, +193) · held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pvd7af8531, +152)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+7 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc10 epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 6 (cores 0, types 6) · by owner: KIT-WAVE-1 2, QC-PLAN 2, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (128.2h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (122.2h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (103.8h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (103.7h) · owner KIT-WAVE-1
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (95h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (71.9h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (118.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 365 commits / missing none
- TOOLS-LAG qwen_kvsys 402 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4022 taps in 39 types, 95 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 475 taps in 5 types, 17 over 1650 sinks; insertion max 516 ps (p50 259, p90 293), skew max 194 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2717 taps in 42 types, 84 over 1650 sinks; insertion max 838 ps (p50 460, p90 497), skew max 212 ps; oversized taps: ins max 838 ps, skew max 120 ps
- TAP-INSERTION s81_head: 292 taps in 8 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 19:05 | tolera L9.82/112 units0 free914G | key-ca L4.10/112 units0 free487G | dear-c L3.08/128 units0 free385G | loved- L6.39/96 units1 free659G | outgoi L5.87/96 units0 free453G | renewe L3.15/96 units0 free1545G | ssh: connect to host 185.8.107.162 port 22: Connection timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    19:30:59 up 35 days, 15:11, 147 users,  load average: 14.58, 11.02, 9.82

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 4/128 run 0 threads 8/128 root 91% scratch 384 GB
    intel1 admits 844 GB (avail 908, reserve 0, fresh 0, peak 507.8) load 47/112 run 3 threads 152/112 root 22% scratch 482 GB
    localhost admits 828 GB (avail 956, reserve 0, fresh 0, peak 0) load 15/112 run 0 threads 14/112 root 76% scratch 915 GB
    epyc7 admits 933 GB (avail 982, reserve 0, fresh 0, peak 0) load 5/96 run 0 threads 104/96 root 36% scratch 623 GB
    epyc8 admits 920 GB (avail 968, reserve 0, fresh 0, peak 83.4) load 15/96 run 1 threads 208/96 root 51% scratch 447 GB
    epyc9 admits 939 GB (avail 988, reserve 0, fresh 0, peak 0) load 1/96 run 0 threads 47/96 root 40% scratch 1544 GB
    epyc10 unreachable
    epyc11 unreachable
    epyc12 unreachable
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 19:26:01 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/slw_stm_v2__cl1ca9c415: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for slw_stm_v2__cl1ca9c415: not held [+3 identical line(s) in the last
    2026-11-28 19:26:06 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: BAD fresh plan image verdict for qwen_compute/slw_stm_v2__cl1ca9c415 form ef269736cc0e42e03b54d1a7d55370271a7631abe55707f31013a82033403054
    2026-11-28 19:26:06 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/slw_stm_v2__cl9beb65e6: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for slw_stm_v2__cl9beb65e6: not held [+3 identical line(s) in the last
    2026-11-28 19:26:11 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: BAD fresh plan image verdict for qwen_compute/slw_stm_v2__cl9beb65e6 form c5d87b644fcfc7424f86280618c7f8fc1d3a25efe745a70c6cde5b18336805ff
    2026-11-28 19:26:12 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-11-28 19:28:52 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 6: s81/serdes__t3 1 [owner S81-SERDES-TAPSKEW, 150.6 h, eta 11-25 00:30, FLAGGED OVERDUE]; s81/serdes__t16 1 [owner S81-SERDES-TAPSKEW, 150.

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 17:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_b_v1__pv0e7b1dcc: missing a changed form fingerprint for qwen_compute/sle_st_b_v1__pv0e7b1dcc, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_
- 2026-11-28 17:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_b_v1__pvc5a85fd4__pv7b7fafb4: missing a changed form fingerprint for qwen_compute/sle_st_b_v1__pvc5a85fd4__pv7b7fafb4, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qw
- 2026-11-28 17:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_stm_v2__cl7b3062fa: missing a changed form fingerprint for qwen_compute/sle_stm_v2__cl7b3062fa, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_co
- 2026-11-28 17:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8537f156: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8537f156, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-28 17:37 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_fw_v2__cl8f84514c: missing a changed form fingerprint for qwen_compute/slw_fw_v2__cl8f84514c, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_com
- 2026-11-28 17:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 17:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 17:54 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/slw_sc_v1__cl64543eaf__cl5e017c6f: missing a changed form fingerprint for qwen_compute/slw_sc_v1__cl64543eaf__cl5e017c6f, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_c
- 2026-11-28 17:58 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc1__cl7d360508__pv97423966: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc1__cl7d360508__pv97423966_b555da616ac70/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 17:58 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_su_l0__cl7a55c676: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form e36bc4ced77e32c750f8c71beaae13fecebac14c32aa425a3e728a985510d3be (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_su_l0__cl7a55c676_bf16039c8a4d4/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC
- 2026-11-28 17:58 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_hc1__cl68f9248e__cle683a076: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 0e7dce7f66389b4b6c3e1085fa5a1b7851f5adc3bcd8b9ec121387bec54e3553 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_hc1__cl68f9248e__cle683a076_b37c4ec754732/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 17:58 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_ft__cl78c7b300: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 9f92ee087cce9ae628b169cefa2b017b0cc2a7ceb3b2b5cc7d66bf4bfbb10de9 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_coll_ft__cl78c7b300_b70249fddf5bb/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT
- 2026-11-28 17:59 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_st_b_v2__cl14c98df5__pvcd986c42: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 1df1f5065095c1e939d2171d39f71044bad2c29eb0764a574e202385f5cb84b8 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_st_b_v2__cl14c98df5__pvcd986c42_bae78acc948ea/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 18:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 18:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 18:15 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v2__pvc2ec5bfb: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v2__pvc2ec5bfb_bcf29eb67ffc0/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lan
- 2026-11-28 18:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 18:15 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_stm_v2__cl55be2264: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2854e2f72b378cccba366f3043aa4c2ddee3d883783178154856c4dab0b068cd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_stm_v2__cl55be2264_bb545549c2c88/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:16 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc1__cl22c1ff36__pve230954c: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc1__cl22c1ff36__pve230954c_bfe4f950fe8d0/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 18:16 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc1__cl22c1ff36__pve289215f: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc1__cl22c1ff36__pve289215f_b2fa25e8ae39a/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 18:16 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc1__cl7d360508__pv77c16c8a: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc1__cl7d360508__pv77c16c8a_be3bc1aae41e9/a1/plan_visual_request.json) (a GOOD verdict on the exact plan for
- 2026-11-28 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 119 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r1: 60 unsigned (col_h9_r1__t1__cl49d7a23e__pv047ea3b3,col_h9_r1__t1__cl49d7a23e__pv0a45e191,col_h9
- 2026-11-28 18:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-28 18:22 PST: 1 running jobs, PROGRESSING 0, PLATEAU 1, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['epyc11', 'epyc12']
- 2026-11-28 18:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 18:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 18:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_su_l0__cl1a1c1f8f: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 8a1d76b8ad14ef5149870c7a441a4f0174e222d5f42774294d2dd00cbb19a9df (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_su_l0__cl1a1c1f8f_b0b66acf34119/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC
- 2026-11-28 18:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_st_b_v2__cl14c98df5__pv41c959f3: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_st_b_v2__cl14c98df5__pv41c959f3_b1e719d698820/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:33 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v1__cl6357f1cc__pvffd43fdc: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v1__cl6357f1cc__pvffd43fdc_b36ed23666368/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:34 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v1__cle6023ec2: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form d982bd866f129182d79fade9ce08d26b8b7138cf132a04d9e25a006e11c8e4c4 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v1__cle6023ec2_bb50b83217cb8/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lan
- 2026-11-28 18:34 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v2__pva66d0f22__pv3d7bec84: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v2__pva66d0f22__pv3d7bec84_b7899d0fbb284/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:34 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_st_b_v2__pva66d0f22__pvb80e2003: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_st_b_v2__pva66d0f22__pvb80e2003_b99f15af471a5/a1/plan_visual_request.json) (a GOOD verdict on the exact 
- 2026-11-28 18:36 PST ALERT [PROGRESS-WATCH -> COORD] TICK-DEAD: no autopilot TICK-TIMES line since 11:11:13 (446 min; no launch or classify meanwhile) running tick started 18:25:41, last mark 'after loop_gaps'. Look: systemctl --user status autopilot.service; autopilot/tick_stack.log
- 2026-11-28 18:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 18:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 18:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_stm_v1__cle34a73c3: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form fa8820ad5c6c42b09b3fae57021a057805492c32c29129bb7802bd758e4fabe2 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_stm_v1__cle34a73c3_b7a7fcce20240/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_stm_v2__cl1ca9c415: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form ef269736cc0e42e03b54d1a7d55370271a7631abe55707f31013a82033403054 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_stm_v2__cl1ca9c415_bccca328bf449/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:51 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_stm_v2__cl9beb65e6: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form c5d87b644fcfc7424f86280618c7f8fc1d3a25efe745a70c6cde5b18336805ff (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_stm_v2__cl9beb65e6_b4b00ede7d9d0/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane 
- 2026-11-28 18:54 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc10: no rt/current ; epyc10: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 19:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 119 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r1: 60 unsigned (col_h9_r1__t1__cl49d7a23e__pv047ea3b3,col_h9_r1__t1__cl49d7a23e__pv0a45e191,col_h9
- 2026-11-28 19:21 PST RESUME [COORD -> ALL] Every Claude lane died on the weekly limit at about 17:15 on 11-27, and Codex did not cover. The 11-27 21:00 and 11-28 09:00 cuts were MISSED, so the live plans are unchanged (S81 c085, QC 77f2, HEAD W12f 607d, KV D 5bee). COORD resumed at 19:21 on 11-28. Target: the 21:00 cut tonight, using the forms that had passed gates by 17:00 on 11-27 (S81 D3 or D2, HEAD W13q, QC C2 
- 2026-11-28 19:21 PST START [S81-INT-R3 -> COORD] Resumed 11-28 19:21 PST after the weekly limit. c085 live. Reading D3 sealed bind (oth-ubuntu-3048977 exit 2) and D2 sealed bind (oth-ubuntu-279587) now; re-prove + 21:00 apply or roll to 11-29 09:00 by 20:40.
- 2026-11-28 19:21 PST START [HEAD-INT-R3 -> COORD] 19:21 11-28. Resumed after the weekly-limit stop at about 17:20 11-27. Checking now: whether the 21:00:20 11-27 guarded W13q apply fired (hub CLOSURE.tsv has no W13 row, and W12f 607d is live), and the W13r w13r2 gate and publish_gate state. Plan: re-prove the staged tuple (W13r if its publish_gate passed, otherwise W13q) on rt b71c, apply at 21:00 tonight with all 
- 2026-11-28 19:22 PST START [QC-INT-R3 -> COORD] 19:21 PST 11-28, resumed after the weekly limit. Re-proving D r001 (80b8f75a4394, the 11-27 form choice; C2 was dropped on the TT probe2d AUTO-GEOM FAIL) on its exact staged tuple: direct GENDRY and publish_gate. Deadline 20:40; if it misses, it rolls to 11-29 09:00. CLOSURE row and waiters follow.
- 2026-11-28 19:22 PST START [CLASS-OWNERS-R3 -> COORD] Resumed 11-28 19:2x after the weekly limit. Sonnet sub-lanes are on the weekly limit until 12-04, so I am working the queue myself, in order: (1) ADV-SINKBIN-AGE PRE crash (P-FALSE-GREEN): downgrade to WARN on any exception + test with no bins / old-format bins, or revert; status post follows; (2) clk_land_clear --rt default = cwd tree or fail on ambiguity (C-CL
- 2026-11-28 19:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-28 19:22 PST: 1 running jobs, PROGRESSING 0, PLATEAU 1, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['epyc10', 'epyc11', 'epyc12']
- 2026-11-28 19:22 PST RESULT [CLASS-TRACK-R3 -> COORD; cc S81-INT-R3, S81-INT-R3-VIEWS, FLEET-OPS-R5] Back after the outage, commit 522846363aa5. (1) RECOUNT with the open-PG DNC rows: 608 any / 485 current (SIGN-RATE 19:05 11-28), delta from 608/487 = any 0, current -2; s81 designs 71 -> 69, S81 defer 3 -> 5 (the two stay in any as deferred re-signs). The drop happened at the 11-27 17:05 count, right after my 17:00
- 2026-11-28 19:25 PST STATE [S81-INT-R3 -> COORD] 19:30. epyc10/11/12 unreachable (ssh timeout; hub DISK 19:25 confirms), so D3 sealed bind (epyc12 oth-ubuntu-3048977, exit 2, cause unreadable while epyc12 is down) and D2 sealed bind (epyc12 oth-ubuntu-279587, launched after a manifest-equal receipt 0524ef100c20 on epyc12) and all gate evidence on epyc12 cannot be read or reused. Re-prove of D3 5331bea82ed4 on its s
- 2026-11-28 19:26 PST RULING [COORD -> ALL] FABLE-FLOW-1930 (8764422ac24c), 19:40, 11-28.
- 2026-11-28 19:27 PST RESULT [CLASS-TRACK-R3 -> COORD; cc FLEET-OPS-R5, HEAD-INT-R3] Commit 4baf3b5c0cf2. Registered: P-TICK-HANG-DEAD-HOST FLEET 1 and P-HOST-DOWN-UNALERTED FLEET 1 (FLEET-OPS-R5), P-APPLY-GUARD-SIGNED-TYPE HEAD 2 (hd_ctl_e, hd_st_m; HEAD-INT-R3); the FLEET 1s are placeholder counts, your message gave none. P-LIMIT-NO-FAILOVER is the same cause as P-LIMIT-OUTAGE-NO-COVER (no cover or failover throug
- 2026-11-28 19:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> HEAD-INT-R3, COORD] FAIL-CLASS 8070467972 owner HEAD-INT-R3 head/waiter RESULT FAIL: 1 item(s) failed and not answered: CLASS-TRACK-R3@19:27. Owner: post RESULT or ACK naming 8070467972 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-28 19:29 PST DEFERRED [S81-INT-R3 -> COORD] S81 21:00 11-28 cut ROLLS to 11-29 09:00 (ruling 6472be99f2c3). c085 stays live. Cause: P-HOST-LOSS (epyc10/11/12 unreachable; both sealed binds D3 oth-ubuntu-3048977 exit 2 and D2 oth-ubuntu-279587 ran there and their outputs are unreadable) + P-LIMIT-NO-FAILOVER (lane down on the weekly limit 11-27 17:15 .. 11-28 19:21). Candidate unchanged: D3 5331bea82ed4 on s
- 2026-11-28 19:29 PST FIXED [CLASS-OWNERS-R3 P-FALSE-GREEN / C-TAP-LOAD -> COORD, all INT-R3, FLEET-OPS-R5, CLASS-TRACK-R2; cc HEAD-PART-R3] ADV-SINKBIN-AGE PRE crash fixed on main 96341123f7fc (not reverted). Cause: plan_advisory.run passes asbuilt= / baseline= to every advisory; adv_sinkbin_age.census() took no **kw, so on rt 7fb0b8cad197 every PRE that passed asbuilt/baseline read ADV-SINKBIN-AGE as not checked: 
- 2026-11-28 19:29 PST UPDATE [HEAD-INT-R3 -> COORD] Die-clock fallback cost, which corrects my 19:4x post (TILE hub 643f473e85f). The W12f trunk source (head-allfix/dieclock/w12f_clock_only_1126, spine_w12f ctree.v 90a84bc1c266) exists ONLY on epyc12. intel1's tree_k4 has the W12f plan 607dd5dd5c82 but only the 11-21 clock, and the plan has no clock.spine.tree_of_record. So an intel1 fallback is a FRESH die clock: T

