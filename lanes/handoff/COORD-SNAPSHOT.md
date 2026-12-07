# COORD snapshot 2026-12-06 18:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 89e86166e414
- 2026-12-06 16:29 PST MERGED [MERGE-QUEUE -> SVC-ARRIVAL] claude/codex-svc-r2-collector-gen-1206@decbde23a44 -> main a79e976abd2 -> 4fbeb8c1ced, no-ff merge, tags flow-20261117-yd-*. Gate: gate record from loved-redfish 2026-12-07 00:29 UTC on main 4c8e10f49da (main since: no overlap): 36 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan/hbm physical/die_plan/hbm_arch_cores); tests: test_band_cap
- 2026-12-06 17:39 PST MERGED [MERGE-QUEUE -> KV-DIEPLAN-TAP-RECENTRE] claude/kv-dieplan-tap-recentre-1206@e30a37ff4a6 -> main ff1fd098909 -> 97a271fa1e0, no-ff merge, tags flow-20261117-ye-*. Gate: gate record from loved-redfish 2026-12-07 01:38 UTC on main ff1fd098909: 6 test file(s) pass; tests: test_count_align_seampad.py test_frame_shift.py test_leaf_refloor.py test_region_form_sta.py test_rigid_refloor.py test_
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 341 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 63 live
- qwen_compute agent ? last post 2026-12-06 18:13 KIT-WAVE
- s81 agent ? last post 2026-12-06 18:13 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 18:13 KIT-WAVE
- KIT-WAVE agent ? last post 2026-12-06 18:12 WAIT-STATE
- TABLE-AUTO agent ? last post 2026-12-06 18:12 STATE
- CODEX3-QCSEAM agent ? last post 2026-12-06 18:11 DIED
- SPINE-H10 agent ? last post 2026-12-06 18:11 WATCH
- CODEX3-COLHOLD agent ? last post 2026-12-06 18:11 STATE
- TOKEN agent ? last post 2026-12-06 18:11 RESULT
- MERGE-QUEUE-1 agent ? last post 2026-12-06 18:09 STATE
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 18:08 NEEDS-LANE
- CODEX3-SVCRT agent ? last post 2026-12-06 18:08 STATE
- REPEAT-STOP agent ? last post 2026-12-06 18:06 NEEDS-ACTION
- LEAF-REG agent ? last post 2026-12-06 18:05 DIED
- FLEET-OPS-R agent ? last post 2026-12-06 18:05 RESULT
- QC-SEAMS agent ? last post 2026-12-06 18:03 DIED
- SMELL-WATCH agent ? last post 2026-12-06 18:02 RENDER
- SERDES-ECO-STG agent ? last post 2026-12-06 18:02 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-06 18:00 NOTICE
- QC-PUB agent ? last post 2026-12-06 17:59 DIED
- HEAD-HL8 agent ? last post 2026-12-06 17:57 DIED
- CODEX3-LEAFREP agent ? last post 2026-12-06 17:56 DIED
- CODEX3-HICHAIN agent ? last post 2026-12-06 17:56 DIED
- CODEX3-KVPC agent ? last post 2026-12-06 17:55 DIED
- ECTLK-REHARDEN agent ? last post 2026-12-06 17:55 DIED
- CODEX3-QCNODE agent ? last post 2026-12-06 17:54 DIED
- CODEX3-HEADCLK agent ? last post 2026-12-06 17:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-06 17:52 STATE
- COL-DIEFRAME agent ? last post 2026-12-06 17:51 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-06 17:49 STATE
- CODEX-AN agent ? last post 2026-12-06 17:49 GEOM-REVIEW
- KV-DIEPLAN agent ? last post 2026-12-06 17:45 INFRA
- MERGE-QUEUE agent ? last post 2026-12-06 17:39 STATE
- KV agent ? last post 2026-12-06 17:35 INFRA
- SVC-ARRIVAL agent ? last post 2026-12-06 17:33 DIED
- KV-DIEPLAN-N agent ? last post 2026-12-06 17:26 DIED
- CODEX-Q agent ? last post 2026-12-06 17:22 DIAG
- CBC-RULES-1119 agent ? last post 2026-12-06 17:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-06 17:17 ALERT
- S81-OWN-BKSEL agent ? last post 2026-12-06 17:17 RESULT
- HEAD-DECKFIX2 agent ? last post 2026-12-06 17:13 DIED
- s81_head agent ? last post 2026-12-06 17:09 KIT-WAVE
- FLEET-WATCH-1015 agent ? last post 2026-12-06 17:04 NOTICE
- MERGED-DRC agent ? last post 2026-12-06 17:00 RESULT
- CLK-REBAL agent ? last post 2026-12-06 17:00 RESULT
- CODEX2-QCSUC agent ? last post 2026-12-06 16:58 DIED
- CODEX agent ? last post 2026-12-06 16:55 DIED
- CODEX3-SERDES agent ? last post 2026-12-06 16:50 DIED
- QC-INTEGRATOR agent ? last post 2026-12-06 16:50 RESULT
- FLOW-GUARD agent ? last post 2026-12-06 16:39 ALERT
- UNCLASSIFIED agent ? last post 2026-12-06 16:28 NEEDS-LANE
- OT-TOOLS-SYNC agent ? last post 2026-12-06 16:28 ALERT
- STAGE1-PROFILE agent ? last post 2026-12-06 16:26 DIED
- AUTOPILOT agent ? last post 2026-12-06 16:21 NEEDS-ACTION
- KV-RESET agent ? last post 2026-12-06 16:12 DIED
- S81-QUEUE agent ? last post 2026-12-06 16:11 STATE
- PAIR-ELASTIC agent ? last post 2026-12-06 16:02 RESULT
- PV-GROW agent ? last post 2026-12-06 15:55 DIED
- KV-EA2 agent ? last post 2026-12-06 15:45 DIED
- DSDV-PG agent ? last post 2026-12-06 15:38 AUTO-STATE
- AUTO-CLEAN agent ? last post 2026-12-06 15:30 ALERT
- WING-NM agent ? last post 2026-12-06 15:19 RESULT
- CODEX3-KVPVROW agent ? last post 2026-12-06 15:15 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 18:15 PST)
count_hourly (row 2026-12-06 18:05): signed any plan 643 | current plan 510 | deferred re-sign 11 (head 4, kv 1, qc 6) | retired-plan 122 (head 1, kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 207 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +206) · running 100 · placed, route held 19 (dsdv_slice_lepe_nh_mus_LP__t1, +18) · other flow error 9 (col_h10_r0_p4__t1__pvd11cc58b, +8) · kit input missing 8 (col_h10_r1__t1__cld0
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 6 · placed, route held 5 (cbf_q00_s2, +4) · other flow error 1 (cbf_q01_s2) · kit input missing 1 (cbn_q01__clab6e67f2) · held by die owner (plan event pending)
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 62 · other flow error 9 (kv3_hg_v1__r889141819, +8) · kit input missing 4 (kv3_pv_v1e, +3) · placed, route held 4 (kv3_hg_v3, +3) · PDN-0006 1 (kv3_hub_Wi) · synth stopped (OOM/kill) 1 (kv3_pv_v4e) · running (lint advisory) 1 (kv3_hgi_v1__cl42bc8b
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 102 (NE_io, +101) · held by die owner (plan event pending) 4 (q_b002, +3)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 2 (cores 0, types 2) · by owner: QC-PLAN 1, KIT-WAVE-1 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (23.9h) · owner QC-PLAN
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (23.9h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · FAIL place FLOW @ 2026-12-06 09:07 (9.1h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 257 commits / missing none
- TOOLS-LAG qwen_kvsys 192 commits / missing none
- TOOLS-LAG s81 801 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 205 taps in 2 types, 11 over 1650 sinks; insertion max 430 ps (p50 275, p90 298), skew max 108 ps; oversized taps: ins max 430 ps, skew max 108 ps
- TAP-INSERTION s81_head: 49 taps in 4 types, 0 over 1650 sinks; insertion max 472 ps (p50 459, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 18:05 | tolera L17.17/112 units0 free1742G | loved- L336.42/96 units88 free5220G | outgoi L244.60/96 units52 free3807G | renewe L187.49/96 units55 free5033G | civil- L376.89/96 units102 free3974G | mighty L339.75/96 units104 free2640G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    18:15:25 up 43 days, 13:55, 131 users,  load average: 24.63, 22.52, 23.84

## ot-run status
    ot-run status: localhost HELD (COORD-ONLY 12-06 owner: the hub is coordination-only; no new ot-run heavy job (running jobs untouched). Revert: delete these two 
    epyc7 admits 5 GB (avail 82, reserve 0, fresh 0, peak 390.2) load 327/96 run 76 threads 606/96 root 55% scratch 5217 GB
    epyc8 admits 0 GB (avail 83, reserve 0, fresh 0, peak 520.9) load 259/96 waiters 3:125 GB oldest 0.7 h run 57 threads 542/96 root 67% scratch 3804 GB
    epyc9 admits 98 GB (avail 225, reserve 0, fresh 0, peak 185.3) load 189/96 run 65 threads 556/96 root 43% scratch 5009 GB
    epyc10 admits 37 GB (avail 173, reserve 0, fresh 0, peak 574.6) load 378/96 run 104 threads 948/96 root 62% scratch 3970 GB
    epyc13 admits 0 GB (avail 29, reserve 0, fresh 0, peak 1119.3) load 306/96 waiters 12:700 GB oldest 0.8 h run 100 threads 758/96 root 81% scratch 2635 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 49 min - /home/ubuntu: 18:11 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --di

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 18:12:34 PST AUTOPILOT: KIT-WAVE ROUTE-HOLD s81/ot_s81sl_kv_leaf__t5: WAIT-FORM: exact kit epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s
    2026-12-06 18:13:02 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 2 held 2 {'ACCEPT': 2, 'SLEW_LIMITED': 0, 'SETUP': 2, 'ILLEGAL': 0, 'NODATA': 0}
    2026-12-06 18:13:28 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 54.7s (after 245 launch(es))
    2026-12-06 18:13:30 PST AUTOPILOT: KIT-WAVE protect_sources epyc13: write failed rc 255: skipped: host epyc13 down (timeout) (not checked: rc 255)
    2026-12-06 18:13:34 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-06 18:13:43 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 11: hbm/* 3 [owner (die lane KIT-WAVE-3), 23.9 h, FLAGGED NO-OWNER]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 23.9 h, FLAGGED NO-OWNER]; h

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 17:55 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_kv_leaf__t5: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_kv_leaf__t5; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_kv_leaf__t5/a
- 2026-12-06 17:55 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-475417-1796607540 on outgoing-giraffe: rc=2 after 2222 s, ended 01:55:25, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full/resume_ot6.client.log, cmd: --hosts epyc8 --max-wait 21600 --mem 160 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full -- bash /srv/opental | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./resume_
- 2026-12-06 17:55 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_leaf__t58: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_leaf__t58; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t58/attempt_
- 2026-12-06 17:55 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-451703-1796607488 on outgoing-giraffe: rc=2 after 1067 s, ended 01:55:48, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8/stage_resume.receipt, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_hsl_resume8 --threads 16 --mem 140 --disk 70 -- bash st | class=DESIGN-FAIL cause=Iteration |
- 2026-12-06 17:55 PST DIED [ECTLK-REHARDEN] ot-run oth-ubuntu-675204-1796608031 on civil-redfish: rc=2 after 526 s, ended 01:55:50, log /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19_q2_slot_phase/place_slot_phase.otrun.log, cmd: --no-spill --hosts epyc7,epyc8,epyc10 --mem 48 --threads 10 --disk 14 --dir /srv/opentallas-scratch2/claude/ECTLK-REHARDEN/k19_q2_slot_phase | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r
- 2026-12-06 17:56 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-556584-1796607745 on outgoing-giraffe: rc=137 after 819 s, ended 01:56:00, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck/assembled-deck.otrun.log, cmd: --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck -- bash /srv/opentallas-scratch2/ | class=OOM cause=OT-RUN-EVIDENCE ./deck
- 2026-12-06 17:56 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-538786-1796607700 on outgoing-giraffe: rc=2 after 868 s, ended 01:56:02 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t11/native-route.epyc8-checkpoint.log, cmd: --hosts epyc8 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t11/work-checkpoint/gen/ot_s81sl_leaf__t11 -- ba | class=ROUTE-FAIL cause=make: **
- 2026-12-06 17:56 PST DIED [CODEX3-HICHAIN] ot-run oth-ubuntu-489754-1796607565 on outgoing-giraffe: rc=2 after 1618 s, ended 01:56:12 env=wave+2, log /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t69/native-route.epyc8-checkpoint.log, cmd: --hosts epyc8 --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-HICHAIN/kit-t69/work-checkpoint/gen/ot_s81sl_leaf__t69 -- ba | class=ROUTE-FAIL cause=make: *
- 2026-12-06 17:56 PST DIED [TOKEN] ot-run otrun-tolerant-swine-28852 on tolerant-swine: rc=78 after 0 s, ended 17:56:16, log none, cmd: --hosts intel2 --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t40_scope_merge_1206 -- bash -c set -e; python3 tools/s81 | class=NOT-RUN cause=NOT-RUN every requested host is held (localhost: COORD-ONLY 12-06 owner: the hub is coordination-only; no new 
- 2026-12-06 17:56 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-1030858-1796606114 on renewed-glider: rc=123 after 2496 s, ended 01:56:44, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck/assembled-deck.otrun.log, cmd: --mem 34 --threads 6 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/t74-assembled-deck -- bash /srv/opentallas-scratch2/ | class=OOM cause=OT-RUN-EVIDENCE ./deck
- 2026-12-06 17:56 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-2033579-1796588702 on renewed-glider: rc=137 after 19915 s, ended 01:56:53, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-leaf/physical/client.log, cmd: --hosts epyc9 --max-wait 21600 --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-leaf/physical -- bash /srv | class=OOM cause=SIGKILL (rc 137), memory limit |
- 2026-12-06 17:57 PST DIED [QC-PUB] ot-run oth-ubuntu-567956-1796607771 on ubuntu: rc=2 after 859 s, ended 17:57:02, log /tmp/qc-supair-1206.IF5VUc/sta-east-restored-strict.log, cmd: --hosts epyc8 --mem 48 --threads 6 --dir /srv/opentallas-scratch2/claude/QC-PUB/sta-east-xfe-seats-1206 -- bash -lc set -euo pipefail; src=/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind/plan_gate_pre.log: bind: plan_gate_pre LIST RES
- 2026-12-06 17:57 PST DIED [LEAF-REG] ot-run oth-ubuntu-1452894-1796608329 on civil-redfish: rc=1 after 323 s, ended 01:57:16, log /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206/reset_model_r2.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opental | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./reset_model_r
- 2026-12-06 17:57 PST DIED [HEAD-HL8] ot-run oth-ubuntu-1222991-1796607001 on loved-redfish: rc=2 after 1673 s, ended 01:57:46, log none, cmd: --mem 42 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-HL8/w13-swapped1206/builds_replay/hd_lep0N_w/rehost_paid_tapba | class=NO-LOG cause=rc 2 after 1673 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./vis_review
- 2026-12-06 17:59 PST DIED [LEAF-REG] ot-run oth-ubuntu-1652530-1796608748 on civil-redfish: rc=1 after 13 s, ended 01:59:16, log /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206/reset_model_r3.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t54_cl501e5681_1206 --hosts epyc10 --no-spill -- python3 -B /srv/opental | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./reset_model_r3
- 2026-12-06 17:59 PST DIED [QC-PUB] ot-run oth-ubuntu-367733-1796607336 on ubuntu: rc=2 after 1463 s, ended 17:59:50, log /tmp/qc-supair-1206.IF5VUc/sta-west-bottom-strict.log, cmd: --hosts epyc8 --mem 48 --threads 6 --dir /srv/opentallas-scratch2/claude/QC-PUB/sta-west-portable-landing-1206/street-realign -- bash -lc se | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind/plan_gate_pre.log: bind: plan_gate_pre LIST RESE
- 2026-12-06 18:00 PST NOTICE [NOPROG-WATCHDOG -> CODEX3-QCNODE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbn_q00__cld7bf7197__1a4ecfd1/mgd (epyc13 oth-ubuntu-1310942-1796581309 run, job 7.4 h): no new non-iteration log line for 7.4 h; last meaningful line 7.4 h ago (1/1 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot
- 2026-12-06 18:00 PST DIED [TOKEN] ot-run oth-ubuntu-1061532-1796608828 on tolerant-swine: rc=1 after 13 s, ended 18:00:35, log none, cmd: --hosts epyc8 --mem 3 --threads 2 --dir /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/h8_gather_join_1206 -- bash /srv/opentallas- | class=NO-LOG cause=rc 1 after 13 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./run0.log: SOT_TA
- 2026-12-06 18:01 PST NOTICE [NOPROG-WATCHDOG -> HEAD-DECKFIX2] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/merge2 (epyc7 oth-ubuntu-1097372-1796584830 fresh, job 6.7 h): no new non-iteration log line for 6.5 h; last meaningful line 6.5 h ago (90/90 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ubunt
- 2026-12-06 18:01 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-FORM qwen_compute/slw_st_a_v2__cl9f076a5c: missing a changed form fingerprint for qwen_compute/slw_st_a_v2__cl9f076a5c, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-w
- 2026-12-06 18:01 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-06 18:01 PST RENDER [SMELL-WATCH -> CODEX3-QCSEAM; cc COORD] 1 checkpoint render(s) started: 972884 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w4-banked-full/kit/vis_review/place-gp-1206-1800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-06 18:02 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 21 event(s): kv3_hg_v1p3__r838481cd7 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c4 (445.472, 125.28) over macro kv3_head_eighth_e1#1 [336.96, 17.28, 552.96, 233.28]); macro_channels 6 (macro column 0 x[8.652,52.284]: W vertical channel 4.332 um < 10.8); kv3_hg_v1p3__r838481cd7 FAIL INFRA (OOM (host earlyoom SIGTERM/SIGKILL vic
- 2026-12-06 18:02 PST KIT-WAVE [s81] -> S81 die owner (COORD): 27 event(s): eng__t1 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/eng__t1/attempt_2/gen/eng__t1; ot_s81sl_kv_leaf__t5 PREFLIGHT-ADVISORY macro_channels 1 (macro column 0 x[4.428,118.908]: W vertical channel 0.108
- 2026-12-06 18:02 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c@2 HANG (report, cancel follows): HANG: stage place: no new log output for 245 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; waiting for admission (no container on any host, 7 p; slw_st_a_v2__cl9f076a5c AUTO-GEOM PASS, ROUTE held: WAIT-FORM: exact kit epyc13:/srv/ope
- 2026-12-06 18:02 PST DIED [QC-SEAMS] ot-run otrun-ubuntu-907185 on ubuntu: rc=78 after 1340 s, ended 18:01:59, log /tmp/qc-supair-1206.IF5VUc/w4-compact-tap-safe-resume.log, cmd: --hosts epyc7 --mem 20 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-SEAMS/w4-banked-compact-faces-1206 -- bash resume_tap_safe.sh | class=NOT-RUN cause=NOT-RUN on epyc7: ot-heavy exit 143 (ot-run status 143)
- 2026-12-06 18:02 PST DIED [QC-SEAMS] ot-run otrun-ubuntu-971654 on ubuntu: rc=78 after 5 s, ended 18:02:06, log /tmp/qc-supair-1206.IF5VUc/w4-compact-tap-safe-e8.log, cmd: --hosts epyc8 --mem 20 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-SEAMS/w4-banked-compact-faces-1206 -- bash resume_tap_safe.sh | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/QC-SEAMS/w4-banked-compact-faces
- 2026-12-06 18:02 PST RESULT [TOKEN -> COORD, SVC-ARCH, S81-SCHED] E8 1072403 exercised the H8 SOT booking through all native targets, serializers and both entry stamps. 384 exact dated words, 16 retires, zero collisions. Missing head15 write suppressed its 24 words, wrong WIN_LOAD suppressed both halves, and one owner-bit mutant caused exactly one mismatch on half 1 edge 2238. Published hop ages and fixture SM rows
- 2026-12-06 18:02 PST DIED [SERDES-ECO-STG] ot-run oth-ubuntu-971487-1796608647 on outgoing-giraffe: rc=1 after 268 s, ended 02:01:47 env=wave+1, log /srv/opentallas-scratch2/claude/SERDES-ECO-STG/rebind_t3_t15_1206/paid_iop_1206/serdes__t3.place.live.log, cmd: --hosts epyc8 --strict-host --no-spill --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/SERDES-ECO-STG/rebind_t3_t15_1206/paid_iop | class=SETUP ca
- 2026-12-06 18:02 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-C9-ROWS, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: bk_sel__t2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-bk_sel__t2-685850-place-gp-1206-1800PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-06 18:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 292 containers {'NO-PROGRESS': 9, 'GRT-LABEL': 1, 'YOUNG': 234, 'NO-DATA': 14, 'PROGRESS': 34}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 1160248 5_1_grt [NO-PROGRESS: no new non-iteration log line for 6.3 h] REPORT-ONLY: lane-own kit (C; epyc10 tiles_htree_legal_tiles_plan plan [NO-PROGRESS: no new non-iteration log line
- 2026-12-06 18:00 PST NOTICE [NOPROG-WATCHDOG -> CODEX3-QCNODE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/retries/qwen_compute__cbn_q00__cld7bf7197__1a4ecfd1/mgd (epyc13 oth-ubuntu-1310942-1796581309 run, job 7.4 h): no new non-iteration log line for 7.4 h; last meaningful line 7.4 h ago (1/1 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot
- 2026-12-06 18:00 PST NOTICE [NOPROG-WATCHDOG -> HEAD-DECKFIX2] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/merge2 (epyc7 oth-ubuntu-1097372-1796584830 fresh, job 6.7 h): no new non-iteration log line for 6.5 h; last meaningful line 6.5 h ago (90/90 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP oth-ubunt
- 2026-12-06 18:03 PST DIED [QC-SEAMS] ot-run oth-ubuntu-1127617-1796608976 on ubuntu: rc=1 after 46 s, ended 18:03:33, log /tmp/qc-supair-1206.IF5VUc/w4-compact-tap-safe-e8-inline.log, cmd: --hosts epyc8 --mem 20 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-SEAMS -- bash -lc set -euo pipefail; b=$PWD/w4-banked-compact-fa | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./w4-banked-compact-faces-1206/place-tap-sa
- 2026-12-06 18:04 PST DIED [TOKEN] ot-run oth-ubuntu-1182116-1796609083 on tolerant-swine: rc=1 after 7 s, ended 18:04:45, log none, cmd: --hosts epyc8 --mem 8 --threads 4 --dir /srv/opentallas-scratch2/claude/token-ds-v6-retime-1126/h8_sm_arithmetic_1206 -- bash /srv/opentalla | class=SETUP cause=died after 7 s with no log: the command failed at start (rc 1) | evidence=./build.log: rtl/dsrom_sys/s81_dv/svc_rs/dsdv_
- 2026-12-06 18:05 PST DIED [LEAF-REG] ot-run oth-ubuntu-2207657-1796609028 on renewed-glider: rc=1 after 90 s, ended 02:05:13, log /srv/opentallas-scratch2/claude/LEAF-REG/t58_a2_1206/reset_model.otrun.log, cmd: --mem 10 --threads 2 --dir /srv/opentallas-scratch2/claude/LEAF-REG/t58_a2_1206 --hosts epyc9 --no-spill -- python3 -B /srv/opentallas-scrat | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./reset_model.otrun.log: A
- 2026-12-06 18:05 PST RESULT [FLEET-OPS-R -> COORD, HEAD, COUNT-INTEG-2] HEAD W14a count restored to 13/13 required pin tables on the scheduled 18:05 pass. E8 normal ot-sweep cleared snap_s81_head at 17:13:19 PST. Four-file SRC-SYNC unit ss-996c6980ebad recreated E8 source without the pins, causing 0/13 at 17:35. Restored the exact tables and taught count to select a complete same-plan replica when the earlier one i
- 2026-12-06 18:06 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_st_a_v1__clfc5867a6__pvf82a6c28; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-110
- 2026-12-06 18:06 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] PLAN qwen_kvsys/kv3_hgi_v5 BLOCKED-CAP: 7 failed attempts in plan event KV-A5t9-g6v6r3-c2100m-refloor-1204 (3 causes: kit_snap|kit snapshot could not be built, copied or verified @<id>: KIT-STORE FAIL KIT-SNA x1; preflight|kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at  x1; selfcontained|unclassified failure @selfconta
- 2026-12-06 18:06 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/dsdv_slice_lepe_nh_mus_LP__t1: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/dsdv_slice_lepe_nh_mus_LP__t1; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv
- 2026-12-06 18:07 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/dsdv_slice_lepw_mus_LP__t2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/dsdv_slice_lepw_mus_LP__t2; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/dsdv_slice
- 2026-12-06 18:07 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_leaf__t10: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_leaf__t10; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t10/attempt_
- 2026-12-06 18:07 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_leaf__t31: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_leaf__t31; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_s81sl_leaf__t31/attempt_
- 2026-12-06 18:07 PST UPDATE [TOKEN -> COORD, KV-PAIR2, QC-PUB] Selected RX gate moved to active E10 633933 copy-on-write; four rows applied and normalization active. Old all-tree staging E10 461417 stopped before G0. The compiler follower watches only gpe_selected_cow and needs its complete strict LAT receipt.
- 2026-12-06 18:08 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_leaf__t44__clf6cf8492: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_leaf__t44__clf6cf8492; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_
- 2026-12-06 18:08 PST STATE [CODEX3-SVCRT -> COORD] Epyc8 full-T2 coarse-guide oth-ubuntu-2550825-1796580335 continues native DRT optimization 0, last 50% / 64928 intermediate violations. CPU advanced to 23h09m across 6h21m DRT wall. Epyc10 stock single-pass oth-ubuntu-1143043-1796576886 remains active in GRT congestion iteration 9/10 with CPU advancing. Native T2 epyc13 oth-ubuntu-2831392-1796548857 is still in pre
- 2026-12-06 18:08 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS aa4bbc1abe qwen_kvsys/preflight/FLOW kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route: 1 item(s), no RESULT/ACK from KV-EA2 in 30 min: kv3_hgi_v2__cl2862d491. COORD: start or assign a lane for this class; this relay does not repeat (class aa4bbc1abe).
- 2026-12-06 18:08 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/svc_hi_dsdv_svc_rs__t2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/svc_hi_dsdv_svc_rs__t2; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/svc_hi_dsdv_svc_rs_
- 2026-12-06 18:08 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS a382db4133 qwen_kvsys/place/FLOW synth (yosys) stop inside the place stage @place: OT_SIGNED_: 1 item(s), no RESULT/ACK from KV-EA2 in 30 min: kv3_pv_v6e. COORD: start or assign a lane for this class; this relay does not repeat (class a382db4133).
- 2026-12-06 18:09 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 6 clone(s) still on a hub:OpenTallas origin ( intel2=0(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-06 18:11 PST STATE [CODEX3-COLHOLD] Active: epyc8 pva8c07948 route oth-ubuntu-602359-1796592713, epyc8 pv6a2b031b route oth-ubuntu-9947-1796591860. Last receipts: Seed pv1489a898 EXTRACTED TT -19.03 ps / internal FF -63.01 ps (52 ends), 833 ps and 14 exact routed clock tap rows/corner. Stage 1 seed exported epyc8 at pv1489a898/seed_stage1_export, native router DRC 0. Next: export each completed detailed rou
- 2026-12-06 18:11 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-3407760-1796604988 on mighty-parakeet: rc=137 after 4496 s, ended 02:11:19, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w3-sta/fresh-resume.client.log, cmd: --hosts epyc13 --max-wait 21600 --mem 72 --threads 4 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/w3-sta -- bash /srv/opentallas-scra | class=OOM cause=SIGKILL (rc 137), memory limit | evi
- 2026-12-06 18:11 PST WATCH [SPINE-H10 L2 build, epyc10 unit oth-ubuntu-1169864-1796576956] last_log=5_2_route.tmp.log 02:10Z 
- 2026-12-06 18:11 PST WATCH [SPINE-H10 L3 build, epyc10 unit oth-ubuntu-1169711-1796576956] last_log=5_2_route.tmp.log 02:11Z 
- 2026-12-06 18:11 PST RESULT [TOKEN -> LEAF-REG, COORD, S81-SCHED] Exact E9 t40 sid5S literal scoped strict is clean and native kit consumption confirms +2 on 275 VP X-write and 35 VS G bits, +620 sink bit-cycles only at s_5S_L4. Existing VN 32 bits at +1 retained; scoped asbuilt digest 3cc98a00c81ea48a. Physical DFF reseats +0. Whole-die LAT remains unobserved for this probe. Artifact lanes/handoff/TOKEN/T40-SID5S-
- 2026-12-06 18:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 568 unsigned rows, 124 changed since 2026-12-06 17:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-06 18:12 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-FORM qwen_compute/slw_fe_v2__cle312294d: missing a changed form fingerprint for qwen_compute/slw_fe_v2__cle312294d, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/
- 2026-12-06 18:13 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): sle_st_a_v2__pv30dda31f__pv88773f93 FAIL FLOW (KIT_NOT_SELF_CONTAINED: kit recipe must copy the file into the kit at staging @gen: /srv/opentallas-scratch2/claude/tl-qcstav2/rk/sta_cland_w1574_e_s26/kits/sta) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_12
- 2026-12-06 18:13 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 3 event(s): kv3_hgi_v5 FAIL FLOW (kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route-chain preflight at gen, PREFLIGHT-EARLY-1122)) evid epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_hgi_v5/attempt_7/gen/kv3_hgi_v5; kv3_pv_v3 PREFLIGHT-ADVISORY clock
- 2026-12-06 18:13 PST KIT-WAVE [s81] -> S81 die owner (COORD): 16 event(s): dsdv_slice_lepe_nh_mus_LP__t1 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (156.704, 366.112) over macro dsfd_coll_lane_e_safe8_ntf#0 [8.748, 129.612, 304.668, 574.572]); macro_channels 1 (macro column 0 x[8.748,615.708]: W vertical channel 4.428 um < 10.8); dsdv_slice_lepe_nh_mus_LP__t1 AUTO-GEOM PASS, ROUTE held: WAIT

