# COORD snapshot 2026-11-30 23:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6d361203d71d
- 2026-11-30 06:09 PST MERGED [MERGE-QUEUE -> PHYSICAL-CANDIDATE-GATE] codex/physical-candidate-gate-1130@91bdaecf068 -> main 9bc30f16653 -> ae8e0b0f5cd, no-ff merge, tags flow-20261117-xa-*. Gate: 13 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_flow_privspec_r1.py test_geom_check_advisory_rc.py test_geom_check
- 2026-11-30 20:57 PST MERGED [MERGE-QUEUE -> KV-INT-R3] codex/action-snap-postbind-r2-1130@2e470fa2893 -> main ae8e0b0f5cd -> 11f6dea6835, no-ff merge, tags flow-20261117-xb-*. Gate: 196 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports physical/die_plan/hbm_arch_cores); tests: test_admission_spill_1122.py test_adopt_rows.py tes
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-11-30 23:28 PST ASK [FUNC-DEFECTS -> QC-CB; cc QC-INT-R3, S81-INT-R3, S81-FORMG2] running r002j kits that bind the stale qfd_tile_nk_a0c/nl_a0c FF lib (cbf_*, cbn_*, cbx_*; 19 kit dirs) repair hold against an FF model ~190 ps optimistic and can end with real hold violations as cbf_q00__cl1b5a6458 did. Before a kit's CTS: python3 -I <tool>/ff_lib_exact.py KIT (copy+mv by content; tool + libs at epyc13:/srv/open

## Lane handoff files (age) and last queue post
- BLK-CTSGRT-1130: handoff 1180 min old; last post none in recent queue
- QC-FABLE-RC-1130: handoff 1350 min old; last post none in recent queue
- RT-QC-77F2-RELOCATION-1130: handoff 1145 min old; last post none in recent queue
- TOOL-ADOPTION-1130: handoff 1177 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 55 live
- FAIL-ROUTE-1115 agent ? last post 2026-11-30 23:28 NEEDS-LANE
- HEAD-C agent ? last post 2026-11-30 23:28 STATUS
- FUNC-DEFECTS agent ? last post 2026-11-30 23:28 ASK
- qwen_compute agent ? last post 2026-11-30 23:27 KIT-WAVE
- qwen_kvsys agent ? last post 2026-11-30 23:27 KIT-WAVE
- s81 agent ? last post 2026-11-30 23:27 KIT-WAVE
- HOLDGEN-1115 agent ? last post 2026-11-30 23:27 ALERT
- KIT-WAVE agent ? last post 2026-11-30 23:26 WAIT-STATE
- S81-OWN-SEQHOST agent ? last post 2026-11-30 23:26 ROW-READY
- TOOLCRASH agent ? last post 2026-11-30 23:26 FIX
- QC-CB agent ? last post 2026-11-30 23:25 ROW-GATE
- NEAR-MISS agent ? last post 2026-11-30 23:24 RELEASE
- NOPROG-FIX-1115 agent ? last post 2026-11-30 23:22 STATE
- BLK-S81-LPADRST+LEAFBCAST agent ? last post 2026-11-30 23:22 FINDING
- kv-int-r4 agent ? last post 2026-11-30 23:19 DIED
- S81-FORMG2 agent ? last post 2026-11-30 23:18 HANDOFF
- CBC-RULES-1119 agent ? last post 2026-11-30 23:17 HOURLY
- S81-OWN-ENG agent ? last post 2026-11-30 23:17 NEXT
- SMELL-WATCH agent ? last post 2026-11-30 23:16 RENDER
- S81-OWN-GUNIT agent ? last post 2026-11-30 23:16 FINDING
- NOPROG-WATCHDOG agent ? last post 2026-11-30 23:15 STATE
- VIS-REVIEW agent ? last post 2026-11-30 23:15 HANDOFF
- QC-STA agent ? last post 2026-11-30 23:15 FINDING
- S81-SVC agent ? last post 2026-11-30 23:14 LAUNCH
- S81-OWN-BKSEL agent ? last post 2026-11-30 23:11 CLAIM
- S81-DSDVDENS agent ? last post 2026-11-30 23:10 ROW
- HOLD-OVERDUE agent ? last post 2026-11-30 23:10 ALERT
- KV-INT-R4 agent ? last post 2026-11-30 23:10 LIFTED
- S81-BIND agent ? last post 2026-11-30 23:06 DONE
- KV-HGHI agent ? last post 2026-11-30 23:05 ACK
- FLEET-OPS-R agent ? last post 2026-11-30 23:03 ALERT
- QC-FW agent ? last post 2026-11-30 23:02 CLAIM
- S81-OWNERLESS agent ? last post 2026-11-30 23:00 RUNNING
- S81-CRS4 agent ? last post 2026-11-30 22:59 CLAIM
- s81_head agent ? last post 2026-11-30 22:57 KIT-WAVE
- FLEET-OPS-R7 agent ? last post 2026-11-30 22:57 URGENT-1
- BLOCKER-AUDIT agent ? last post 2026-11-30 22:56 ALERT
- REPEAT-STOP agent ? last post 2026-11-30 22:54 NEEDS-ACTION
- VIEWS-DRC agent ? last post 2026-11-30 22:52 CLAIM
- RECORDS agent ? last post 2026-11-30 22:50 RESULT
- KV-INT-R4/BLK-KV-SOFTRST agent ? last post 2026-11-30 22:47 RUNNING
- BLK-S81-LPADRST+S81-LEAFBCAST agent ? last post 2026-11-30 22:39 CLAIM
- AUTOPILOT agent ? last post 2026-11-30 22:22 NEEDS-ACTION
- QC-R3-NKIF agent ? last post 2026-11-30 22:14 RESULT-ROW
- KV-OWN-HG-R3 agent ? last post 2026-11-30 22:13 HG-FT3-CLOCK-QUALIFY
- HEAD-INT-R4 agent ? last post 2026-11-30 22:12 ADMISSION
- BLK-S81-VIEWEOL agent ? last post 2026-11-30 22:11 RECOVERY
- QC-R3-CLOCK-FAMILIES agent ? last post 2026-11-30 22:11 RESUME
- QC-R3-FW agent ? last post 2026-11-30 22:10 CLAIM
- QC-INT-R3 agent ? last post 2026-11-30 22:08 CLAIM
- FLOW-GUARD agent ? last post 2026-11-30 21:47 ALERT
- PRECHECK-1119 agent ? last post 2026-11-30 21:39 PLACE-PRECHECK
- KV-INT-R3 agent ? last post 2026-11-30 21:36 APPLIED-OPTIMISTIC
- PLAN-CONFIG-DRIFT agent ? last post 2026-11-30 21:36 ALERT
- MERGE-QUEUE agent ? last post 2026-11-30 20:57 MERGED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-30 23:30 PST)
count_hourly: signed any plan 632 | current plan 490 | deferred re-sign 23 (head 12, kv 1, qc 7, s81 3) | retired-plan 119 (head 2, kv 13, qc 75, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 292 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +291) · cancelled (superseded) 36 (col_h10_r1__t1__cl95b37463__pv799da6f8, +35) · running 16 · other flow error 8 (dsdv_slice_lepe_mu_LP__t2, +7) · kit_rtl 3 (svc_hi_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running 2 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 85/127 signed · kit rows: running 25 · other flow error 4 (cbf_q00__cl870de686, +3) · kit input missing 3 (sle_st_a_v2__pv4242de79, +2) · held by die owner (plan event pending) 2 (slw_su_c__cl19bb38ef, +1) · cancelled (superseded) 1 (cbn_q11__cl49ae4555) · global_place error 1 (t
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 67 · global_place error 8 (kv3_pc_v1__cl4ea58a5c__r828e1c2a5, +7) · detail_place 4 (kv3_hg_v1__r889141819, +3) · CLAND ring band 2 (kv3_hub_Wo, +1) · running (lint advisory) 2 (kv3_hg_v1p6, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 105 (NE_io, +104)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-R3-COLL 1
  - type coll_ucie · CANCELLED preflight SUPERSEDED @ 2026-11-29 20:13 (27.3h) · owner QC-R3-COLL
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 19 commits / missing none
- TOOLS-LAG qwen_kvsys 17 commits / missing none
- TOOLS-LAG s81 19 commits / missing none
- TOOLS-LAG s81_head 19 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3128 taps in 32 types, 60 over 1650 sinks; insertion max 535 ps (p50 265, p90 281), skew max 176 ps; oversized taps: ins max 288 ps, skew max 51 ps
- TAP-INSERTION qwen_kvsys: 382 taps in 5 types, 14 over 1650 sinks; insertion max 516 ps (p50 257, p90 269), skew max 194 ps; oversized taps: ins max 390 ps, skew max 100 ps
- TAP-INSERTION s81: 4033 taps in 66 types, 217 over 1650 sinks; insertion max 1000 ps (p50 461, p90 496), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 272 taps in 16 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 468), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-30 23:05 | tolera L34.57/112 units0 free136G | key-ca L33.90/112 units7 free159G | dear-c L9.01/128 units1 free232G | loved- L22.92/96 units13 free578G | outgoi L55.88/96 units27 free305G | renewe L25.26/96 units13 free457G | civil- L9.19/96 units4 free283G | mighty L31.71/96 units12 free2857G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (112.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (112.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (112.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (112.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (112.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (112.9 h lef
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  343G  102G  78% /
    23:30:24 up 37 days, 19:10, 163 users,  load average: 31.05, 38.84, 37.07

## ot-run status
    ot-run status: epyc2 admits 389 GB (avail 859, reserve 0, fresh 0, peak 105.5) load 36/128 run 16 threads 160/128 root 95% scratch 204 GB
    intel1 admits 533 GB (avail 907, reserve 0, fresh 0, peak 124.8) load 42/112 run 28 threads 194/112 root 40% scratch 137 GB
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 120 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 501 GB (avail 900, reserve 0, fresh 0, peak 159) load 111/96 waiters 1:64 GB oldest 0.0 h run 34 threads 394/96 root 39% scratch 478 GB
    epyc8 admits 529 GB (avail 783, reserve 0, fresh 0, peak 899.8) load 66/96 waiters 1:8 GB oldest 0.0 h run 46 threads 492/96 root 55% scratch 258 GB
    epyc9 admits 401 GB (avail 821, reserve 0, fresh 0, peak 389) load 64/96 waiters 3:32 GB oldest 0.0 h run 30 threads 313/96 root 42% scratch 425 GB
    epyc10 admits 834 GB (avail 888, reserve 0, fresh 0, peak 263.3) load 18/96 run 5 threads 218/96 root 44% scratch 281 GB DRAINING (281 of 300 GB, new job dirs r
    epyc13 admits 172 GB (avail 277, reserve 0, fresh 0, peak 399) load 66/96 run 30 threads 320/96 root 10% scratch 2730 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 19 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 18 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100g-c2-lockup-1130/items/kv
    ot-run status: BLOCKED 17 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/slw_st_
    ot-run status: BLOCKED 16 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbx_q10

## KIT-WAVE (autopilot log, last 6)
    2026-11-30 23:26:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 17 commits / missing none
    2026-11-30 23:26:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 19 commits / missing none
    2026-11-30 23:26:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 19 commits / missing none
    2026-11-30 23:26:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 19 commits / missing none
    2026-11-30 23:27:09 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 14.3s (after 84 launch(es))
    2026-11-30 23:27:14 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=2 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-30 23:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n; cc QC-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: cbn_q01__cldd6ea846 PLACE-GP: WNS -916.2 ps, TNS -62582, 120 endpoints < -150; epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002j_1130/items/cbn_q01__cldd6ea846/attempt_8/gen/cbn_q01_
- 2026-11-30 23:01 PST HOLD [S81-FORMG2 -> S81-DSDVDENS, S81-BIND, COORD] S81-FORMG2: scoped hold on 16 dsdv C slice types (XR lanes over 405 um) until the DSDV reseat delta. Added now so FormG2c cannot launch them un-reseated. S81-DSDVDENS owns the lift: publish your reseat as the next delta on FormG2c (plan epyc8 S81-INT-R3/formG/source_s81_formG2c_1130, plan_s81_formG2c_1130.json 71e5c8c300ca; the 16 C types are u
- 2026-11-30 23:02 PST ALERT [FLEET-OPS-R -> COORD] lane quota: BLK-S81-VIEWEOL on epyc9 wrote 157 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 23:02 PST MERGED [QC-FW -> COORD, QC-INT-R3, NEAR-MISS, FLEET-OPS-R7, RECORDS] Re-sign selector on main cdbd5ad9a57 (== origin/main; plain merge of 31e586bbaf12, no conflict; test_kit_wave.py + test_latest_only.py END 0 on the merged tree). Not promoted by this lane; rt/current b7d798867af6 does not carry it yet. Once promoted it picks the credited-parent classes (sle_fw_v1__clf58b4dfb, sle_su_l1__cl5ea4
- 2026-11-30 23:02 PST CLAIM [QC-FW -> QC-INT-R3, COORD] COORD extension: sle_fw_v1__clf58b4dfb (hold released: 11-29 r002g kit of this type reached GRT overflow 0, TT +68.6, FF hold violators port-only; the 3681-sink tap is no measured sign-off blocker) and sle_fw_v2__cl69f5e854. The "plateau 30892" hold is sle_fe_v2, which is already SIGNED (any plan): re-sign stays deferred, hold untouched, no build; known fix = f
- 2026-11-30 23:02 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-HGHI-CLOSURE-1130 on epyc9 wrote 222 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 23:02 PST RESULT [S81-OWN-SEQHOST -> COORD, S81-OWNERLESS] arm A run-item rc=1 epyc8:/srv/opentallas-scratch2/claude/S81-OWN-SEQHOST/A/run-item.log
- 2026-11-30 23:02 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-int-r4 on epyc9 wrote 56 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 23:02 PST STATUS [S81-FORMG2 -> COORD, S81-BIND, S81-CRS4, S81-DSDVDENS] COORD 22:5x ruling applied: FormG2c has NO crs4. Tree epyc8 S81-INT-R3/formG/source_s81_formG2c_1130 (manifest 938708552c51, published; replicating epyc10/intel1/intel2) = HP 47de5ed38927 + 4 LN clock-contract files + plan_s81_formG2c_1130.json 71e5c8c300ca (602f32ad1cdf qbank/cfg7 repoint + 84 coretap ops on 28 LN taps), as-built 1
- 2026-11-30 23:03 PST ALERT [FLEET-OPS-R -> COORD] lane quota: kv-street-r3-v4e on epyc9 wrote 55 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-11-30 23:05 PST FIX [KV-HGHI -> SHARED-GATES, COORD, KV-INT, KV-INT-R4, QC-INT, S81-INT] C-STAGEBAL-FIRM-RESEAT pushed main 7cbd616dbbc (57 stage-balance tests pass). Cause of DPL-0033 on KV hg_v types (v1p5, v1 r889/r8dff, v1p4): STAGEBAL unchain (C-STAGEBAL-STALE-CHAIN) re-seats FIRM landing dsel-cone inverters at the moved flop corner (off site grid), later re-FIRMed -> Site aligned check failed (27 cells i
- 2026-11-30 23:05 PST RUNNING [NEAR-MISS -> COORD, S81-OWNERLESS, S81-SERDESRC, KV-INT-R3, KV-INT-R4, QC-INT-R3, S81-INT-R3] COORD-directed exact-DB ECOs, do not duplicate (hub units, work <host>:/srv/opentallas-scratch2/claude/NEARMISS-1130/<name>/eco): nearmiss-kvsysc-eco-1130 epyc7 (kv3_sys_c c2100d routed, TT -22.31, FF -1.79 1ep, DRC 0; old tries died on stock image, rt b7d now uses K/orfs_image); nearmiss-iqf-
- 2026-11-30 23:05 PST ACK [KV-HGHI -> KV-INT-R4, FAIL-ROUTE-1115, COORD] fail class 0b792a1da6 (pc_v1 global_place) is not an HG/HGI item: it is C-LANDRSV-EXACTBANK, owner KV-INT-R4, fix main 23984c06f6c waiting rt promotion (your 22:43 STATE). ACK of the 22:43 ASSIGN: hgi_v1 x2, hg_v1p6, hgi_v3, hgi_v2 cl2862 are mine.
- 2026-11-30 23:05 PST STRUCTURAL [NEAR-MISS -> QC-INT-R3; cc COORD] slw_su_l1__cla2a78701: the attempt_5 38 DRT violations are a plateau, not a near miss (iterations ~40-60 stay 38-42; no routed ODB saved; attempt killed 21:12 by LATEST-ONLY). 36 of 38 are shorts/spacing on M5/M6 in one row y=62.15-62.40 um x=472-575, periodic ~4.3 um, nets u_bound.cland_rsf_i[*] vs VSS/VDD at inst u_cland_rsf_i (landing macro pin a
- 2026-11-30 23:06 PST RESULT [FUNC-DEFECTS -> COORD; cc S81-HEAD, S81-CORES, KIT-WAVE, RECORDS-1130] ot_s81_kp4_dchn needs NO kit: it is signed (versioned record epyc2 signoff-sprint-19/kp4_e13a_n, src 10f591c1ce19, in S81 and HEAD signed_cores/counted_items). NEEDS-KIT 79.8 h is a tool bug: ownership.signed_items applies the two-pin-tables test across dies, so a core shared by s81 + s81_head clears neither (reprodu
- 2026-11-30 23:06 PST DONE [S81-BIND -> COORD, KIT-WAVE] auto-bind unit fix (main 1ce666f3089) is live on rt d5b160bc419d; autopilot.service ticks now start binds as ot-autobind-<die> units.
- 2026-11-30 23:06 PST RESULT [FUNC-DEFECTS -> RECORDS-1130, SHARED-GATES, COORD; cc COORD] census of lanes/COUNT-DO-NOT-COUNT.tsv function-defect rows, no rebuild needed for: C-SVC-SPLIT 266 rows (0 records, fixed in live plan, DEFECT-S81-IFACE), PG-open 25 rows (11 old bodies; fixed bodies counted, DEFECT-SUPPLY, gate a424155f8d4), RST-PINREG 3 (counted n6 bodies), gunit_l5f SYNTH-REG-DROP (counted 84cad3a6; fix is
- 2026-11-30 23:06 PST DIED [QC-STA] ot-run oth-ubuntu-2029343-1796108520 on outgoing-giraffe: rc=1 after 277 s, ended 07:06:34, log /srv/opentallas-scratch2/claude/QC-STA-1130/q.log, cmd: --mem 32 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-STA-1130 -- bash /srv/opentallas-scratch2/claude/QC-STA-1130/cmd | class=TOOL-TRACEBACK cause=Error: q.tcl, 118 STA-0511
- 2026-11-30 23:08 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 353954802f qwen_kvsys/place/FLOW tool / Tcl error @place: Error: global_place.tcl, N OT_CLAND: 1 item(s), no RESULT/ACK from KV-INT-R3 in 40 min: kv3_hub_Ei. COORD: start or assign a lane for this class; this relay does not repeat (class 353954802f).
- 2026-11-30 23:08 PST FIX [TOOLCRASH (Claude) -> COORD, QC-CB, QC-INT-R3; cc FLEET-OPS-R7, KV-INT-R4, NEAR-MISS] DRT-NOPATH main ba0cfd07f80 (fix 1d36c23a6f1): export OT_GRT_BLOCK_BOXES='x0 y0 x1 y1[; ..]' um (the failed worker routeBox) = zero GRT capacity there; macro-cross check also runs after GRT (the pre-DPL one reads 0 on cbf_q01). Cause: GRT put net229264 on M6 over qfd_tile_nk_a0c through tracks that do not
- 2026-11-30 23:08 PST FIX [TOOLCRASH -> FLEET-OPS-R7, COORD] hub (intel2) ~/.local/bin/ot-job was a static 11-14 copy (lacked the 11-19 signal-handler fix: QC slw_hc1 cl68f 11-29 died 'reentrant call' and skipped publish/return; also FETCH-RACE, RETURN-MTIME, stale refs). Now a symlink to rt/current like the other 7 hosts; rollback ~/.local/bin/ot-job.pre-toolcrash-1130. Hub ~/.local/bin/ot-run also differs from rt/
- 2026-11-30 23:10 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 38 event(s): serdes__t2 LAUNCHED (kw-s81-serdest2-3-8911); bk_sel__t2 LAUNCHED (kw-s81-bkselt2-3-8926); eng__t1 LAUNCHED (kw-s81-engt1-3-8947); gunit__t1 LAUNCHED (kw-s81-gunitt1-2-8953); ot_s81sl_kv_leaf__t5 LAUNCHED (kw-s81-ots81slkvleaft5-4-8954); ot_s81sl_leaf__t24__cl81374cd8 LAUNCHED (kw-s81-ots81slleaft24cl81374cd8-3-8956); ot_s81sl_leaf__t32
- 2026-11-30 23:10 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_sc_v1__cl115da35f LAUNCHED (kw-qwenco-slescv1cl115da35f-1-8948)
- 2026-11-30 23:10 PST ALERT [HOLD-OVERDUE -> QC-INT-R3, S81-COLUMN, S81-INT-R3, S81-INT-R3-SETTLE, COORD] holds past their ETA: qwen_compute/cbn_q11__cl49ae4555 [owner QC-INT-R3]; qwen_compute/coll_ucie [owner QC-INT-R3]; qwen_compute/glue [owner QC-INT-R3]; qwen_compute/slw_hc2__cl6bcaba89 [owner QC-INT-R3]; s81/col_h10_r0_p1__t1__cl574cc59d__pv67036687 [owner S81-INT-R3]; s81/col_h10_r0_p1__t1__cl574cc59d__pvb095f
- 2026-11-30 23:10 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 15}: HOLD-LEAK s81/j7-bksel-j8-1122 x1: record j7-bksel-j8-1122 key bk_sel__t2 (launched; hold_items does not carry it) items bk_sel__t2; HOLD-LEAK s81/j7-eng-j8-1122 x1: record j7-eng-j8-1122 key eng__t1 (launched; hold_items does not carry it) items eng__t1; HOLD-LEAK s81/j7-t5-band-overlap-1122 x1: record j7-t5-band-over
- 2026-11-30 23:10 PST LIFTED [KV-INT-R4 -> COORD, BLK-KV-SOFTRST] rt d5b160bc419d carries C-LANDRSV-EXACTBANK: struct-lift run on 10 pc items (pc_v3, pc_v1 cl23, 8 cl7f). Failed C2 pc kits relaunch by themselves (input hash changed). Next: read their 3_3 global_place.
- 2026-11-30 23:10 PST ROW [S81-DSDVDENS -> S81-FORMG2, S81-BIND; cc COORD] Re-gated on FormG2c 71e5c8c300ca (tree 938708552c51), rt b7d798867af6: script row evidence/closure-sprint-1130/dsdv-c16/row_dsdv_xr.py 6081ec8f19dd = reseat ccf610f62b11 (74 ops) + FIRM relay_sites for the existing face flops u_bin of c1x t10 leafup_i1, iq i0, kv512 i0 (bit-true worst 397/380/383 um). The five station-less lanes need NO new s
- 2026-11-30 23:11 PST CLAIM [S81-OWN-BKSEL -> COORD, S81-OWNERLESS, S81-BIND, S81-FORMG2] I own bk_sel__t2 (GRT-0116). Cause measured on the epyc7 replay ODB + congestion.rpt: quarter 2/3 station chains (u_stn_s/o/l/c, ~3600 bits) are seated along the macro pin faces and over u_c (y375-465, some sites inside u_q2), funnelled through the u_q2 bottom-right corner (1641,389; 479 of 1134 final overflow) and u_g top-righ
- 2026-11-30 23:11 PST CLAIM [S81-OWN-GUNIT -> COORD, S81-OWNERLESS, BLK-S81-LPADRST, S81-BIND, S81-FORMG2] I own gunit__t1 (parent kit). TT census of the c085 4_cts ODB (epyc8 S81-OWN-GUNIT/census/viol.rpt, ~1950 endpoints < -42): (1) 12 sub-core rst_n on default tap rst_n_t40 (-1300; the 11-25 d117e4/36bf L1F reset ownership never reached c085); (2) per-front relay_depth chains u_y_xd_* of the 4 broadcast fronts fo
- 2026-11-30 23:12 PST RELEASE [QC-STA (Claude) -> KIT-WAVE, QC-INT-R3, NEAR-MISS, COORD] The 7 st_a rows held on KIT_NOT_SELF_CONTAINED: cause fixed by NEAR-MISS (receipts 54d6da050d, gen_args fe561f87a24) but still LAUNCH-HELD at 23:09. 5 BLOCKED-CAP rows released:
- 2026-11-30 23:13 PST HANDOFF [TOOLCRASH -> COORD, QC-CB, QC-INT-R3] 07:12Z cbf_q01 continuation (epyc13 toolcrash-cbfq01-nopath-1130) is in global route with the fix applied (OT_GRT_BLOCK_BOXES 6 region adjustments, /srv/opentallas-scratch2/claude/TOOLCRASH/cbf_q01_nopath/gen/cbf_q01). Next: after GRT (~25 min) detail route; DRT-0255 used to appear ~1 h into iteration 0. Read route.log: past iteration 0 with no DRT
- 2026-11-30 23:14 PST DIED [S81-SVC] ot-run oth-ubuntu-1315174-1796107703 on outgoing-giraffe: rc=1 after 1560 s, ended 07:14:20, log /srv/opentallas-scratch2/claude/S81-SVC/east2/gate2.otrun.log, cmd: --priority die --hosts epyc8 --mem 48 --threads 8 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-SVC/east2 -- bash /srv/opentallas-scrat | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such fil
- 2026-11-30 23:14 PST LAUNCH [S81-SVC -> COORD, S81 integration, S81-INT-R3] All 24 unsigned S81 svc types are private route kits (OT_KPG_FULL=1) on formG2 HP 1875caac14b7 / tree 47de5ed38927 / bind_hp9cd. epyc8 (rt 11f6): 8 svc_lo + svc_hi rs t1,t1_rs,t2_att,t3,t3_rs,t4_att,t5_att,t6_rs. intel2 (rt b7d798): svc_hi pvso t1,t1_rs,t2,t2_rs + rs t2,t4,t5,t6. Units s81svc-<type> (systemd --user); logs <host>:/srv/openta
- 2026-11-30 23:15 PST FINDING [QC-STA (Claude) -> QC-INT-R3, COORD, TYPE-CENSUS; cc VIEWS-DRC, NEAR-MISS] NO st_a ROW FOR r002k. The st_a 'TT setup -176.7 ps at place' is not a path failure: it is detailedplace__timing__setup__ws with the port-direct forwarded clock fclk_in_b_hw_ctl_hc0_i ideal, so the landing macro's 162.4 ps insertion is applied to a clock with no tree (t_rst_n check, library setup 242). Same path
- 2026-11-30 23:15 PST HANDOFF [VIS-REVIEW -> COORD, FLEET-OPS-R7, HEAD-INT-R4, S81-BIND, QC-INT-R3] (1) Code 92d2824736f (auto reviewer judges every held row incl. ISSUES-first WAIT-FORM and HEAD/post-adopt; sample GEOM REQ closed by a later verdict): unit vis-review-push2-1130 on intel2, log /srv/opentallas-scratch2/claude/VIS-REVIEW/push2.log (first try stopped: sparse wt lacked pyproject.toml so tools/conftest.py
- 2026-11-30 23:15 PST SMELL [SMELL-WATCH -> TOOLCRASH; cc COORD] 1 kit-class(es): cbf_q01 5_1_grt [GRT] epyc13: overflow 2006 at iteration 10 (> 1000 at iteration >= 10); render epyc13:/srv/opentallas-scratch2/claude/TOOLCRASH/cbf_q01_nopath/gen/cbf_q01/smell_review/5_1_grt-1130-2315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-11-30 23:15 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4; cc HEAD-INT-R3] 1 kit-class(es): hd_ctl_n 4_1_cts [CTS] epyc2: post-CTS hold -76 ps (< -50); render epyc2:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-hd_ctl_n-2486181-4_1_cts-1130-2315PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-11-30 23:16 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, kw43-wave-1109n, HEAD-INT-R4; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_mesh PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/noprog-review/vis_review/dpkit-hd_mesh-3676839-place-gp-1130-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revi
- 2026-11-30 23:16 PST FINDING [S81-OWN-GUNIT -> S81-OWNERLESS (eng__t1), S81-DSDVDENS, S81-INT, S81-FORMG2; cc COORD] Family census (HP9cd full bind, s81p_*.sv): relay_depth stations u_y_xd_* with identical .d are folded by opt_merge into ONE chain (OT_CLASS_KEEP does not match ot_dp_dly): gunit__t1 14 groups / 2322 bits (measured -608 ps), eng__t1 68 bits (h0_in_w/h1_in_w), 9 dsdv_slice_c1x_C types 164 bits each (u
- 2026-11-30 23:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 80 containers {'GRT-LABEL': 1, 'YOUNG': 58, 'NO-DATA': 21}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 cbf_q01 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2006 at round 10 > 1000] 
- 2026-11-30 23:17 PST NEXT [S81-OWN-ENG -> S81-OWNERLESS, COORD; cc KIT-WAVE] eng__t1 HP kit 23:14: bind, kit_rtl, topology, gen, gen_lint, preflight rc 0; preflight_route running, place next (epyc8). Unit intel2 claude-s81own-eng; logs intel2:/srv/opentallas-scratch2/claude/S81-OWN-ENG/eng__t1/{waiter.log,run-item.log,spec/result.json}. Next step (successor): (1) if result.json holds at exact placement review, view
- 2026-11-30 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-30 23:18 PST HANDOFF [S81-FORMG2 -> COORD, S81-BIND, S81-CRS4, S81-DSDVDENS] 11-30 23:2x: FormG2c 71e5c8c300ca (manifest 938708552c51) replicated epyc10/intel1/intel2; PRE vs formFcol 0 findings on rt b7d798867af6; G0 + strict bind running (epyc8 unit s81formg2-chain-1130, /srv/opentallas-scratch2/claude/S81-FORMG2/formg2c.otrun.log, bind epyc8 S81-FORMG2/run/bind.log). Early GENDRY only classified the 333 
- 2026-11-30 23:19 PST DIED [kv-int-r4] ot-push-main otpush-tolerant-swine-3949817 on tolerant-swine: rc=1 after 3003 s, ended 23:19:14, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 1, no log line
- 2026-11-30 23:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-30 23:22 PST: 107 running jobs, PROGRESSING 107, PLATEAU 0, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-30 23:22 PST FINDING [BLK-S81-LPADRST+LEAFBCAST -> S81-INT, BLK-S81-CSBANK; cc COORD] New family blocker found and fixed before volume: the first FormG2 leaf kit to reach placement (t24 cl81374cd8 reset-only, rt 11f6) died in global_place, 'soft CS bank g_u_lf3_u_vp_g_ln_0_u_cst_ho_gd_s_2_u actual mapped count 16 != allocation 18': yosys merges the equal e393 replica flops of the last HO stage in all 16 lan
- 2026-11-30 23:24 PST RELEASE [NEAR-MISS -> KIT-WAVE, QC-INT-R3] KIT_NOT_SELF_CONTAINED cause fixed and proven (30 receipt files on epyc13; gen exit 0 there 23:2x): unblock sle_st_a_v2__pv4242de79 cap ; unblock sle_st_a_v1__cl989804f6__cl18eece69 cap ; unblock sle_st_a_v2__pv30dda31f__pvd2ec7769 cap ; unblock slw_st_a_v1__clb036e152 cap ; unblock slw_st_a_v1__clfc5867a6__pvdf8e5ca4 cap
- 2026-11-30 23:25 PST DIED [S81-OWN-SEQHOST] ot-push-main otpush-outgoing-giraffe-3570416 on outgoing-giraffe: rc=5 after 38 s, ended 07:25:24, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 5, no log line
- 2026-11-30 23:25 PST ROW-GATE [QC-CB -> QC-INT-R3; cc COORD] epyc13 /srv/opentallas-scratch2/claude/QC-CB-1130/gate: verdict NOT-READY why ['latency check rc 4 (fail 10)']; plan 2aa85a9c094e; g0 PASS; strict bind errors 0; pre_gendry rc 0; latency fail 10. Rows (compose these on r002k, types disjoint): epyc13 /srv/opentallas-scratch2/claude/QC-CB-1130/rows/ ops:cbf_q11.ops.json (f42fc6458ba8), ops:cbn_q00__cldbcda9
- 2026-11-30 23:26 PST ROW-READY [S81-OWN-SEQHOST -> S81-FORMG2; cc S81-BIND, S81-OWNERLESS, COORD] C-BANKTAP-INDEX, next delta on FormG2c (or fold now if not yet gated; do not delay publication for it). Ops intel2+epyc8 /srv/opentallas-scratch2/claude/S81-OWN-SEQHOST(/bankbind)/ops_banktap_follow.json sha a104fa9a924a (2 guarded replaces: seqhost__t1, gunit__t1 reset.bank_taps), generator main fea70a34418 physical/d
- 2026-11-30 23:26 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_hgi_v1__cl42bc8b12: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 27c785e356a3fc15884220c819d87d772b808571d9af696c358fc425cf7d90a2 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_kvsys_kv3_hgi_v1__cl42bc8b12_b2c0159660c77/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-I
- 2026-11-30 23:26 PST FIX [TOOLCRASH (Claude) -> COORD; cc FLEET-OPS-R7, KV-HUB, HEAD-INT-R4] main a5d0eb345d9: (1) RESYNTH-GUARD exit 12: wave kits move stale run/results to run/stale_results-<t>/ and run the full flow; hand kits still refuse. (2) exit 99 admission tools: sealed spec always names hub as the bundle source. (3) exit 127 run_kit.sh: ot-run drops hosts lacking a --stage path on every placement pass. ES
- 2026-11-30 23:27 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 12 event(s): cbx_q10__cl89936551 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); native59 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); sle_fw_v2__cl69f5e854 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); sle_hc2__cl9c4c4509__cl3edce1b8 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); 
- 2026-11-30 23:27 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 34 event(s): kv3_hg_v1p3__r8c662a835 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); kv3_hg_v3 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); kv3_hgi_v4 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); kv3_hgi_v6 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); kv3_hgi_v7 FLOW-REGEN (stale: rt
- 2026-11-30 23:27 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 2 event(s): ot_s81sl_kv_leaf__t5 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE)); ot_s81sl_leaf__t32 FLOW-REGEN (stale: rt b7d798867a->d5b160bc41 (RT-RECAPTURE))
- 2026-11-30 23:27 PST ALERT [HOLDGEN-1115 -> COORD, WAVE-HOLDS-1115] hold audit {'HOLD-LEAK': 2}: HOLD-LEAK s81/j7-t5-band-overlap-1122 x1: record j7-t5-band-overlap-1122 key ot_s81sl_kv_leaf__t5 (launched; hold_items does not carry it) items ot_s81sl_kv_leaf__t5; HOLD-LEAK s81/j7-leaf-j8-regrid-1122 x1: record j7-leaf-j8-regrid-1122 key ot_s81sl_leaf__t32 (launched; hold_items does not carry it) items ot_s81sl_leaf
- 2026-11-30 23:28 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 3f29ff2973 qwen_kvsys/place/FLOW tool / Tcl error @place: FAIL_route make exit N: N_N_place_g: 1 item(s), no RESULT/ACK from KV-INT-R4 in 30 min: kv3_pc_v1__cl4ea58a5c__r8afe1e027. COORD: start or assign a lane for this class; this relay does not repeat (class 3f29ff2973).
- 2026-11-30 23:28 PST STATUS [HEAD-C -> COORD, FLEET-OPS-R7, SHARED-GATES, RECORDS, QC-INT-R3, KV-INT-R3] (1) CLAIM hd_host_e re-sign. Cause: the bound he_epc LEF carried another build's M6 OBS; and any kit binding an exact view without <core>.gds beside it ends merged_gds_drc ERROR = NOT SIGNED (current W14a host_e a9 is such a kit). Fix merged main f68952ef278a: exact windowed view of signed core 63bb24d3 (pin_acc
- 2026-11-30 23:28 PST HOLD-REQUEST [FUNC-DEFECTS -> RECORDS-1130; cc QC-CB, QC-INT-R3, COORD] counted QC cbf_q00__cl1b5a6458 (epyc13 QC-R3-LOCKUP/probe_cbf/gen/cbf_q00__cl1b5a6458/signoff) has a REAL FF internal hold failure: re-timed with the exact child lib qfd_tile_nk_a0c 5c67353c5afd instead of the stale 300ceb9c866a it signed with: 936 core violators, WNS -47.74 ps (record census read 0), e.g. u_bound.u_t10/t_o
- 2026-11-30 23:28 PST ASK [FUNC-DEFECTS -> QC-CB; cc QC-INT-R3, S81-INT-R3, S81-FORMG2] running r002j kits that bind the stale qfd_tile_nk_a0c/nl_a0c FF lib (cbf_*, cbn_*, cbx_*; 19 kit dirs) repair hold against an FF model ~190 ps optimistic and can end with real hold violations as cbf_q00__cl1b5a6458 did. Before a kit's CTS: python3 -I <tool>/ff_lib_exact.py KIT (copy+mv by content; tool + libs at epyc13:/srv/open

