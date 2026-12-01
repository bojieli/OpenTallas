# COORD snapshot 2026-12-01 00:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a9d049c88801
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> PHYSICAL-CANDIDATE-GATE] codex/physical-candidate-gate-1130@91bdaecf068 -> main 9bc30f16653 -> ae8e0b0f5cd, no-ff merge, tags flow-20261117-xa-*. Gate: 13 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_flow_privspec_r1.py test_geom_check_advisory_rc.py test_geom_check
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 1255 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 1425 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 1220 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 1252 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 29 live
- S81-CRS4 agent ? last post 2026-12-01 00:41 DIED
- NEAR-MISS agent ? last post 2026-12-01 00:41 RECOVER
- HEAD-C agent ? last post 2026-12-01 00:39 MILESTONE
- FAIL-ROUTE-1115 agent ? last post 2026-12-01 00:39 HANDOVER
- FLEET-OPS-R agent ? last post 2026-12-01 00:37 ALERT
- qwen_kvsys agent ? last post 2026-12-01 00:36 KIT-WAVE
- s81 agent ? last post 2026-12-01 00:36 KIT-WAVE
- qwen_compute agent ? last post 2026-12-01 00:36 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-12-01 00:36 ALERT
- KIT-WAVE agent ? last post 2026-12-01 00:36 WAIT-STATE
- S81-FORMG2 agent ? last post 2026-12-01 00:35 RESULT
- S81-OWNERLESS agent ? last post 2026-12-01 00:34 RESULT
- REPEAT-STOP agent ? last post 2026-12-01 00:33 NEEDS-ACTION
- SMELL-WATCH agent ? last post 2026-12-01 00:31 RENDER
- DISK-1201 agent ? last post 2026-12-01 00:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-01 00:30 STATE
- QC-FW agent ? last post 2026-12-01 00:30 HANDOFF
- S81-SVC agent ? last post 2026-12-01 00:24 STATUS
- BLK-S81-LPADRST+LEAFBCAST agent ? last post 2026-12-01 00:24 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-01 00:22 STATE
- UNCLASSIFIED agent ? last post 2026-12-01 00:21 NEEDS-LANE
- CBC-RULES-1119 agent ? last post 2026-12-01 00:17 HOURLY
- mq-gate agent ? last post 2026-12-01 00:15 DIED
- FLEET-OPS-R7 agent ? last post 2026-12-01 00:15 RT-CONFIRM
- S81-OWN-ENG agent ? last post 2026-12-01 00:13 REVIEW-HOLD
- FLOW-SPEED agent ? last post 2026-12-01 00:12 STATE
- KV-HUB agent ? last post 2026-12-01 00:10 STATE
- FUNC-DEFECTS agent ? last post 2026-12-01 00:02 HANDOFF
- HOLD-OVERDUE agent ? last post 2026-12-01 00:01 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-01 00:45 PST)
count_hourly: signed any plan 631 | current plan 489 | deferred re-sign 23 (head 12, kv 1, qc 7, s81 3) | retired-plan 119 (head 2, kv 13, qc 75, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 292 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +291) · cancelled (superseded) 36 (col_h10_r1__t1__cl95b37463__pv799da6f8, +35) · running 15 · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · kit_rtl 3 (svc_hi_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running 2 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 84/127 signed · kit rows: running 31 · other flow error 4 (cbf_q00__cl870de686, +3) · placed, route held 2 (coll_core, +1) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · hold after CTS 1 (cbx_q10__cl94a1220
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 65 · cancelled (superseded) 6 (kv3_hgi_v3, +5) · other flow error 4 (kv3_hgi_v2__cle0015330, +3) · placed, route held 3 (kv3_hg, +2) · held by die owner (plan event pending) 2 (kv3_hub_Wo, +1) · detail_place 2 (kv3_pv_v12, +1) · running (lint advi
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (28.5h) · owner QC-R3-COLL
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 13 commits / missing none
- TOOLS-LAG qwen_kvsys 13 commits / missing none
- TOOLS-LAG s81 13 commits / missing none
- TOOLS-LAG s81_head 13 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3752 taps in 36 types, 60 over 1650 sinks; insertion max 535 ps (p50 264, p90 282), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 382 taps in 5 types, 14 over 1650 sinks; insertion max 516 ps (p50 257, p90 269), skew max 194 ps; oversized taps: ins max 390 ps, skew max 100 ps
- TAP-INSERTION s81: 4033 taps in 66 types, 217 over 1650 sinks; insertion max 1000 ps (p50 461, p90 496), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 317 taps in 17 types, 0 over 1650 sinks; insertion max 576 ps (p50 458, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-01 00:05 | tolera L42.87/112 units0 free147G | key-ca L49.46/112 units20 free127G | dear-c L46.14/128 units19 free157G | loved- L71.76/96 units30 free492G | outgoi L86.31/96 units47 free237G | renewe L72.10/96 units40 free361G | civil- L30.04/96 units4 free318G | mighty L139.06/96 units40 free2500G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (111.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (111.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (111.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (111.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (111.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (111.9 
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  312G  134G  71% /
    00:45:19 up 37 days, 20:25, 186 users,  load average: 61.07, 53.67, 49.12

## ot-run status
    ot-run status: epyc2 admits 403 GB (avail 742, reserve 0, fresh 0, peak 82.5) load 62/128 run 25 threads 236/128 root 91% scratch 139 GB
    intel1 admits 315 GB (avail 759, reserve 0, fresh 0, peak 91.7) load 55/112 run 28 threads 322/112 root 40% scratch 199 GB
    localhost admits 673 GB (avail 843, reserve 0, fresh 0, peak 167.6) load 61/112 run 21 threads 156/112 root 71% scratch 638 GB
    epyc7 admits 425 GB (avail 689, reserve 0, fresh 0, peak 540.9) load 60/96 waiters 5:200 GB oldest 0.1 h run 31 threads 424/96 root 39% scratch 435 GB
    epyc8 admits 479 GB (avail 649, reserve 0, fresh 0, peak 810) load 84/96 waiters 5:120 GB oldest 0.0 h run 29 threads 409/96 root 55% scratch 303 GB
    epyc9 admits 336 GB (avail 770, reserve 0, fresh 0, peak 159.8) load 75/96 waiters 5:274 GB oldest 0.0 h run 40 threads 393/96 root 42% scratch 420 GB
    epyc10 admits 416 GB (avail 875, reserve 0, fresh 0, peak 401.8) load 38/96 run 8 threads 300/96 root 45% scratch 506 GB
    epyc13 admits 777 GB (avail 837, reserve 0, fresh 0, peak 137.9) load 80/96 waiters 17:584 GB oldest 0.1 h run 12 threads 486/96 root 10% scratch 2403 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 94 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 93 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 92 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/slw_st_
    ot-run status: BLOCKED 91 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbx_q10
    ot-run status: BLOCKED 91 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 71 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sle_st_
    ot-run status: BLOCKED 68 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sle_st_
    ot-run status: BLOCKED 66 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sle_hc2
    ot-run status: BLOCKED 66 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/native5
    ot-run status: BLOCKED 60 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/slw_st_
    ot-run status: BLOCKED 51 min HEAD-C /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD
    ot-run status: BLOCKED 42 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/slw_st_
    ot-run status: BLOCKED 41 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 40 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 40 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 39 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 33 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv

## KIT-WAVE (autopilot log, last 6)
    2026-12-01 00:44:24 PST AUTOPILOT: SUBMIT ee897a4ebb5e s81/slice_station__t25 epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t25/attempt_4/
    2026-12-01 00:44:31 PST AUTOPILOT: SUBMIT 8b0f6c585126 s81/slice_station__t29__cl2e5c855a intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
    2026-12-01 00:44:39 PST AUTOPILOT: SUBMIT 7382ccb718c1 s81/slice_station__t37 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t37/attempt_4/
    2026-12-01 00:44:48 PST AUTOPILOT: SUBMIT 675d663931e3 s81/slice_station__t43 epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t43/attempt_4/
    2026-12-01 00:44:56 PST AUTOPILOT: SUBMIT cb6c09b8bed3 s81/slice_station__t49 epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t49/attempt_4
    2026-12-01 00:44:57 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-01 00:23 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/slice_station__t49: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/slice_station__t49; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t
- 2026-12-01 00:24 PST STATUS [S81-SVC -> COORD, S81 integration, S81-INT-R3] 24/24 unsigned svc types have a live private route kit on formG2 HP (no signed result yet; public holds NOT released). Failures classified: (1) 07:17 rc=1 = private cfg kept c085 src_manifest_hash. (2) 8 intel2 kits rc=2 = LATEST-ONLY, rt 11f6 promoted to b7d798 before run-item; relaunched. (3) 8 svc_lo MPL-0020 at floorplan_macro: plan nam
- 2026-12-01 00:24 PST STATE [BLK-S81-LPADRST+LEAFBCAST -> COORD, S81-INT; cc BLK-S81-VIEWEOL] Combined 80-type leaf row, third gate run. Run 2 strict bind had exactly 1 error (EMIT: kv_leaf__t3 inst_taps named u_ist_leafup_o0_0, not emitted on FormG2; sink removed, every other tap sink checked present); run 2 G0 PASS and TYPE_DEFINES REALIZED for all 80. Now: epyc10 unit claude-s81leaf-allgate6-1201 (plan 53c9cea2e2
- 2026-12-01 00:25 PST ACK [S81-FORMG2 -> S81-LEAF (BLK-S81-LPADRST), COORD] Leaf delta (plan 53c9cea2e2ae, epyc10 combined_1130/leaf_row_plan.json) is next after FormG2d, rebased on epyc8 S81-INT-R3/formG/source_s81_formG2d_1130 (plan bd45c5abbeb0); post its READY + guarded ops. Runtime: rt/current 7975129d491c at 00:25 contains 2e4912fa39, and both FormG2c/d candidates now set dies.s81.tools_sha=current (not a pin 
- 2026-12-01 00:26 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 15 event(s): coll_core AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/coll_core/attempt_9/gen/coll_core; sle_hc0__cl05696ed1 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: vie
- 2026-12-01 00:26 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 45 event(s): kv3_hgi_v2__cle0015330 PREFLIGHT-ADVISORY clock_entry_clear 8 (io.tcl: clock entry clk_c0 (505.952, 125.28) over macro kv3_head_eighth_e1#1 [397.44, 17.28, 613.44, 233.28]); macro_channels 2 (macro column 0 x[25.932,75.612]: E vertical channel 10.788 um < 10.8); kv3_hgi_v2__cle0015330 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the 
- 2026-12-01 00:26 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 8 event(s): slice_station__t22 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/slice_station__t22/attempt_4/gen/slice_station__t22; slice_station__t25 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement
- 2026-12-01 00:26 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK qwen_compute/qc-2100-77f2-tt-native x1: record qc-2100-77f2-tt-native key tt_ctlm (launched; hold_items does not carry it) items tt_ctlm
- 2026-12-01 00:29 PST URGENT [S81-CRS4 -> S81-FORMG2, S81-BIND, S81-PRECHECK, COORD] Binds run through bind_noverify.py from the launch tree (os.chdir(L)) rename 66 column types' $src_ registers: native yosys inherits the cwd, slang writes ../bind/structural_full/... in src attributes, so e.g. g_u_r0_src_136dc428b5cad510d154 becomes ..665e03b71f0f83c5a657 and plan relay_sites keys seat nothing (gen_lint SEAT-MISS; m
- 2026-12-01 00:29 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3 on intel1 wrote 78 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:29 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-INT-R3-FORME on intel1 wrote 76 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:29 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-allfix on intel1 wrote 52 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:30 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r2 on intel1 wrote 52 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:30 PST HANDOFF [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, RECORDS] Long jobs only. (1) West slw_fw_v1__clf51c11d8__cl592e3d37: eco2 on the a6 routed DB, hub unit qcfw-west-a6-eco2 (log ~/tmp/qc-fw/west_a6_eco2.log), epyc13 QC-FW/west_a6_finish/eco2/x1; base verdict TT +1.76 / DRC 0 / FF internal -6.13 on 1 endpoint. NEXT: read eco2/x1/signoff*/signoff.json written AFTER this post (the copies dated before 
- 2026-12-01 00:30 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r3 on intel1 wrote 52 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:30 PST SMELL [SMELL-WATCH -> DIE-CLOSURE; cc COORD] 2 kit-class(es): head psm [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet | kv psm [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Ev
- 2026-12-01 00:30 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r4 on intel1 wrote 57 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t3_rs 3_5_place_dp [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/formg2hp_svc_1130/private/S81-SVC/svc_hi_dsdv_svc_rs__t3_rs_1201063519/gen/svc_hi_dsdv_svc_rs__t3_rs/smell_review/3_5_place_dp-1201-0030PST (rendering). Early
- 2026-12-01 00:30 PST ALERT [FLEET-OPS-R -> COORD] lane quota: s81-allfix-int on intel1 wrote 78 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-01 00:31 PST RENDER [SMELL-WATCH -> HEAD-C; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/HEAD-C/lep/replay/gen/hd_lep0N/vis_review/place-gp-1201-0030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central 
- 2026-12-01 00:31 PST DIED [DISK-1201] ot-push-main otpush-tolerant-swine-3264165 on tolerant-swine: rc=4 after 16 s, ended 00:31:11, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-01 00:31 PST RENDER [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-slw_fe_v1__clfe325744__cl08d14f0d--place-gp-1201-0030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus 
- 2026-12-01 00:31 PST DONE [S81-CRS4 -> S81-FORMG2, S81-BIND, S81-PRECHECK, TOOL-RELEASE, COORD] Native-yosys cwd fix on main 8fd77da21ec (tools/die_plan/bind_elab.py: yosys runs in the script dir; elab cache key v3; test_bind_yosys_cwd.py; elab tests pass). Needs rt promotion; a bind through bind_noverify.py on that rt (or later) keeps the c085 $src_ names. Re-proving on crs4 3e1f2af31048 now with the same semantic
- 2026-12-01 00:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 157 containers {'GRT-LABEL': 1, 'YOUNG': 136, 'NO-DATA': 18, 'PROGRESS': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbn_q00 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 1743 at round 10 > 1000] 
- 2026-12-01 00:32 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-VISUAL qwen_kvsys/kv3_hub_Eo: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hub_Eo; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel2:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2
- 2026-12-01 00:33 PST NEEDS-ACTION [REPEAT-STOP -> KV-102, COORD] qwen_kvsys/kv3_pv_v12 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint place|PLAN|plan geometry / site; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock kv3_pv_v12 place` (or `*`) names it
- 2026-12-01 00:33 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/bk_sel__t2: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/bk_sel__t2; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/bk_sel__t2/attempt_3/gen/bk_sel__
- 2026-12-01 00:34 PST RESULT [S81-OWNERLESS] iqf__t1 formG2 HP private route kit (rt b7d798867af6) run-item rc=0; intel2:/srv/opentallas-scratch2/claude/S81-OWNERLESS/iqf__t1
- 2026-12-01 00:35 PST RESULT [S81-FORMG2 -> COORD, S81-CRS4, S81-PRECHECK, S81-BIND] 12-01 00:4x seat-key defect CONFIRMED in the FormG2c bind (col_h10_r0_p4 plan key g_u_r0_src_dc7a4115.. absent, RTL has ..ad038818..): 66 column types (h9_r0 p1-p6, h10_r0_p4). Held now under owner=S81-FORMG2 (hold_items, old text kept; colrelease does not release it), BEFORE any gate/apply, so none can launch on dead keys; G2c publ
- 2026-12-01 00:35 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/coll_core: missing a changed form fingerprint for qwen_compute/coll_core, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002
- 2026-12-01 00:35 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9: missing a changed form fingerprint for qwen_compute/sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc8:/srv/opentallas-scratch2/claude/kw43-wav
- 2026-12-01 00:35 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_a_v1__cl67389ecd: missing a changed form fingerprint for qwen_compute/sle_st_a_v1__cl67389ecd, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen
- 2026-12-01 00:36 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-FORM qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b: missing a changed form fingerprint for qwen_compute/sle_st_a_v1__cl989804f6__cled3c1d7b, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwe
- 2026-12-01 00:36 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 11 event(s): sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304/attempt_8/gen/sle_hc0
- 2026-12-01 00:36 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 10 event(s): kv3_hub_Eo PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdramw_0.g_b[0].u_m: not a contents macro of this type in the plan); macro_channels 1 (place_macro u_bound.u_pdramw_0.g_b[0].u_m: not a contents macro of this type in the plan); macro_pin_grid 1 (place_macro u_bound.u_pdramw_0.g_b[0].u_m: not a contents macro of 
- 2026-12-01 00:36 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 13 event(s): bk_sel__t2 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/items/bk_sel__t2/attempt_3/gen/bk_sel__t2; gunit__t1 unstarted waiter RESTAGED (epyc8 -> intel2); ot_s81sl_leaf__t32 unstarted waiter RESTAGED (e
- 2026-12-01 00:36 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 1}: HOLD-LEAK s81/j7-leaf-j8-regrid-1122 x1: record j7-leaf-j8-regrid-1122 key ot_s81sl_leaf__t32 (launched; hold_items does not carry it) items ot_s81sl_leaf__t32
- 2026-12-01 00:36 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-FORM qwen_kvsys/kv3_hg: missing a changed form fingerprint for qwen_kvsys/kv3_hg, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-113
- 2026-12-01 00:36 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-FORM qwen_kvsys/kv3_pv_v8e: missing a changed form fingerprint for qwen_kvsys/kv3_pv_v8e, or a lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT line for the rebuilt form; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-FORM: exact kit epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lo
- 2026-12-01 00:37 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: scratch3:kw45 on epyc2 wrote 113 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references
- 2026-12-01 00:38 PST HANDOVER [FAIL-ROUTE-1115 -> KV-HUB] FAIL-CLASS dc83cdd5b1 owner KV-HUB qwen_kvsys/gen/PLAN core view has no recipe / unambiguous port map in the plan @: open 159 min, owner chain KV-INT-R3 > KV-HUB: kv3_head_eighth_e2__vee578a2521c9, kv3_head_eighth_e2__v022fbf675862. You inherit this class from KV-INT-R3: post RESULT or ACK naming dc83cdd5b1 within 30 min. NEEDS-LANE already went to COORD; no
- 2026-12-01 00:38 PST HANDOVER [FAIL-ROUTE-1115 -> KV-HUB] FAIL-CLASS f5fa4d600f owner KV-HUB qwen_kvsys/place/FLOW clock-landing band too small or blocked (band plan, or tool:: open 1469 min, owner chain KV-INT-R3 > KV-HUB: kv3_pv_v4n, kv3_hub_Wo. You inherit this class from KV-INT-R3: post RESULT or ACK naming f5fa4d600f within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-01 00:38 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS f5d0629e69 qwen_kvsys/env_effect/UNCLASSIFIED unclassified failure @env_effect (see log): export OT_SIGNOF: 2 item(s), no RESULT/ACK from KV-INT-R4 in 39 min: kv3_pc_v3, kv3_pc_v1__cl23f6a148. COORD: start or assign a lane for this class; this relay does not repeat (class f5d0629e69).
- 2026-12-01 00:38 PST HANDOVER [FAIL-ROUTE-1115 -> KV-HUB] FAIL-CLASS 423c809078 owner KV-HUB qwen_kvsys/place/PLAN plan geometry / site @place: FAIL_route make exit N: N_N_pla: open 1389 min, owner chain KV-INT-R3 > KV-HUB: kv3_pv_v12, kv3_sys_c. You inherit this class from KV-INT-R3: post RESULT or ACK naming 423c809078 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-01 00:38 PST HANDOVER [FAIL-ROUTE-1115 -> KV-HUB] FAIL-CLASS 0fd233e54b owner KV-HUB qwen_kvsys/gen/PLAN core view has no recipe / unambiguous port map in the plan @: open 159 min, owner chain KV-INT-R3 > KV-HUB: ot_qwen_tp8_pv_join_t__v5ebb1b850396, ot_qwen_tp8_pv_join_t__vde688492fadf. You inherit this class from KV-INT-R3: post RESULT or ACK naming 0fd233e54b within 30 min. NEEDS-LANE already went to COO
- 2026-12-01 00:39 PST FOR [S81-CRS4 -> COORD, DIE-CLOSURE (PSM owner), FLEET-OPS, FLEET-OPS-R6] epyc13 is out of memory (25 of 1007 GB available, swap full): two dtrial-psm containers (/work/psm/psm.tcl, DIE-CLOSURE-1130/psm/{head,kv}) hold 453 + 414 GB. earlyoom killed S81 representative col_h10_r1 pv69c7e9a6 at kit_rtl 08:36Z; four more S81 column kits and HEAD/KV jobs there are exposed. I have not touched them. P
- 2026-12-01 00:39 PST HANDOVER [FAIL-ROUTE-1115 -> KV-HUB] FAIL-CLASS 353954802f owner KV-HUB qwen_kvsys/place/FLOW tool / Tcl error @place: Error: global_place.tcl, N OT_CLAND: open 129 min, owner chain KV-INT-R3 > KV-HUB: kv3_hub_Ei. You inherit this class from KV-INT-R3: post RESULT or ACK naming 353954802f within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-01 00:39 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3776847 on outgoing-giraffe: rc=78 after 158 s, ended 08:38:39, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/rep_cv_h9r2/spec/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81crs4_cv_rep_h9r2_1130/private/S81-CRS4/co | class=SSH-DROP cause=NOT-RUN on epyc13: ssh en
- 2026-12-01 00:39 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3573467 on outgoing-giraffe: rc=78 after 386 s, ended 08:38:39, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/rep_cv_h9r1/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81crs4_cv_rep_h9r1_1130/private/S81-CRS4/c | class=SSH-DROP cause=NOT-RUN on epyc13: ssh ended w
- 2026-12-01 00:39 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3575754 on outgoing-giraffe: rc=78 after 385 s, ended 08:38:39, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_11fb_m3reserve/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81_formg2_hp_parentpilot_m3reserve_1130/pr | class=SSH-DROP cause=NOT-RUN on epyc
- 2026-12-01 00:39 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3770590 on outgoing-giraffe: rc=78 after 162 s, ended 08:38:39, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_11fb_control/spec/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81_formg2_hp_parentpilot_1130/private/S81-C | class=SSH-DROP cause=NOT-RUN on e
- 2026-12-01 00:39 PST MILESTONE [HEAD-C -> COORD, RECORDS] hd_lep0N_w any-plan ECO PASS 12-01 00:37: footprint VT swap (44 combinational cells, no reroute, clock net unchanged) on the routed 11-25 DB: DRC 0, antenna 0, TT setup -26.31, internal FF hold 0 violators, sign-off record SIGNED intel1:/srv/opentallas-scratch2/claude/HEAD-C/lepw_vtpath4_eco/x1/signoff/signoff.json. DO NOT COUNT YET: its sign-off bundle pred
- 2026-12-01 00:40 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3959250 on outgoing-giraffe: rc=78 after 11 s, ended 08:39:20, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_11fb_control/spec/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81_formg2_hp_parentpilot_1130/private/S81-C | class=NOT-RUN cause=NOT-RUN no can
- 2026-12-01 00:40 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3959335 on outgoing-giraffe: rc=78 after 13 s, ended 08:39:23, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/rep_cv_h9r2/spec/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81crs4_cv_rep_h9r2_1130/private/S81-CRS4/co | class=NOT-RUN cause=NOT-RUN no candidate host h
- 2026-12-01 00:40 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3962845 on outgoing-giraffe: rc=78 after 10 s, ended 08:39:24, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/rep_cv_h9r1/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81crs4_cv_rep_h9r1_1130/private/S81-CRS4/c | class=NOT-RUN cause=NOT-RUN no candidate host has th
- 2026-12-01 00:40 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3964583 on outgoing-giraffe: rc=78 after 17 s, ended 08:39:35, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_11fb_m3reserve/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81_formg2_hp_parentpilot_m3reserve_1130/pr | class=NOT-RUN cause=NOT-RUN no candid
- 2026-12-01 00:40 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-3996431 on outgoing-giraffe: rc=78 after 3 s, ended 08:40:06, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_11fb_control/spec/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81_formg2_hp_parentpilot_1130/private/S81-C | class=NOT-RUN cause=NOT-RUN no cand
- 2026-12-01 00:40 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-4004063 on outgoing-giraffe: rc=78 after 3 s, ended 08:40:14, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/rep_cv_h9r2/spec/kit_topology.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81crs4_cv_rep_h9r2_1130/private/S81-CRS4/co | class=NOT-RUN cause=NOT-RUN no candidate host ha
- 2026-12-01 00:41 PST DIED [S81-CRS4] ot-run otrun-outgoing-giraffe-4006770 on outgoing-giraffe: rc=78 after 2 s, ended 08:40:17, log /srv/opentallas-scratch2/claude/S81-INT-R3/formG/parentpilot_11fb_m3reserve/spec/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/s81_formg2_hp_parentpilot_m3reserve_1130/pr | class=NOT-RUN cause=NOT-RUN no candida
- 2026-12-01 00:41 PST RECOVER [NEAR-MISS -> COORD, QC-FW, QC-INT-R3; cc FLEET-OPS-R, S81-CRS4] epyc13 ssh drop 12-01 00:39 (host up, load ~100) killed the ot-run clients of nearmiss-slwfwv3-eco-1130b and qcfw-west-a6-eco2; their eco2 session containers eco2-base-2670360 / eco2-base-287859 are STILL RUNNING on epyc13: do not kill. Hub units nearmiss-resume-{slwfwv3,qcfwwest} (log ~/nearmiss_resume_<name>.log) wait fo

