# COORD snapshot 2026-12-17 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 20eb112fc9ce
- 2026-12-17 05:55 PST MERGED [MERGE-QUEUE -> PUBLISH-TESTS] claude/publish-tests-1217@69ea79f42a6 -> main a54f2c87a45 -> 4c244daa743, no-ff merge, tags flow-20261210-du-*. Gate: remote gate record from renewed-glider 2026-12-17 13:54 UTC on main a54f2c87a45: 1 test file(s) pass; tests: test_publish_gate.py. Lane PUBLISH-TESTS.
- 2026-12-17 06:33 PST MERGED [MERGE-QUEUE -> ABC-TEMPLATE] claude/abc-template-1217@9da7dc3079f -> main 4c244daa743 -> b10b589577b, no-ff merge, tags flow-20261210-dv-*. Gate: remote gate record from outgoing-giraffe 2026-12-17 14:33 UTC on main 4c244daa743: 1 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan); tests: test_stale_kit_tools.py. Lane ABC-TEMPLATE.
- 2026-12-17 06:58 PST MERGED [MERGE-QUEUE -> GEOM-DISK] claude/geom-disk-1217@9e035195d35 -> main b10b589577b -> 20eb112fc9c, no-ff merge, tags flow-20261210-dw-*. Gate: remote gate record from civil-redfish 2026-12-17 14:58 UTC on main b10b589577b: 209 test file(s) pass (+8 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports) (1 

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 34 live
- DIE-QC-R2 agent ? last post 2026-12-17 06:59 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-17 06:58 STATUS
- S81-SVC-OWNER agent ? last post 2026-12-17 06:58 DIED
- KV-HG-V3 agent ? last post 2026-12-17 06:58 DIED
- MERGE-QUEUE agent ? last post 2026-12-17 06:58 MERGED
- CODEX agent ? last post 2026-12-17 06:56 RESULT
- AUTO-CLOSE agent ? last post 2026-12-17 06:56 DIED
- CODEX-DIE-1216 agent ? last post 2026-12-17 06:56 DIED
- S81-DIE-LANE agent ? last post 2026-12-17 06:56 STATE
- qwen_compute agent ? last post 2026-12-17 06:55 KIT-WAVE
- NOPROG-FIX-1115 agent ? last post 2026-12-17 06:52 STATE
- PC-REBUILD agent ? last post 2026-12-17 06:48 DIED
- SMELL-WATCH agent ? last post 2026-12-17 06:46 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-17 06:45 STATE
- S81-OVFSTOP-10 agent ? last post 2026-12-17 06:45 DIED
- CODEX-S81-SIGN agent ? last post 2026-12-17 06:43 DIED
- S81-LANE agent ? last post 2026-12-17 06:43 M9
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-17 06:38 STATE
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-17 06:31 DIED
- KV-PAIRIMAGE-1217 agent ? last post 2026-12-17 06:26 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-17 06:17 HOURLY
- S81-DSDV-OUTLINE agent ? last post 2026-12-17 06:05 DIED
- KIT-WAVE agent ? last post 2026-12-17 06:01 WAIT-STATE
- KV-HUBC agent ? last post 2026-12-17 05:56 DIED
- HEAD-DIE-LANE agent ? last post 2026-12-17 05:50 DIED
- PR-REVIEW-PUBLISH-1217 agent ? last post 2026-12-17 05:49 RESULT
- FLEET-WATCH-1015 agent ? last post 2026-12-17 05:17 CANCELLED
- S81-LEAF-OVF agent ? last post 2026-12-17 05:11 DIED
- KV-SIGNOFF-LANE agent ? last post 2026-12-17 05:10 DIED
- PR-REVIEW-225-1217 agent ? last post 2026-12-17 05:03 RESULT
- PLATEAU-ACT agent ? last post 2026-12-17 05:02 PLATEAU-ACT
- QC-DRC-REPAIR2 agent ? last post 2026-12-17 04:53 DIED
- S81-COLMERGE-R2 agent ? last post 2026-12-17 04:51 DIED
- OPS-LANE agent ? last post 2026-12-17 04:50 READY

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-17 07:00 PST)
count_hourly (row 2026-12-17 06:45): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 155 (col_h10_r1__t1__cl95b37463__pv0713a75a, +154) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: held by die owner (plan event pending) 10 (cbf_q00_s2, +9) · other flow error 3 (slw_su_c__cl19bb38ef, +2) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 2
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 49 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (153.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (153.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (153.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (153.1h) · owner QC-PLAN
- [ ] STALE.KV 45 (cores 0, types 45) · by owner: OPUS-FIX-KV-HGI-R6 15, OPUS-FIX-KV-PV-R7 14, KV-WAITBIND-R1 9, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (918.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (153.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (151.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (123.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (83.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (12.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2289 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-17 06:05 | tolera L37.46/112 units0 free353G | loved- L148.52/96 units34 free738G | outgoi L153.59/96 units38 free89G | renewe L21.37/96 units26 free60G | civil- L147.45/96 units33 free108G | mighty L125.48/96 units32 free407G | exact- L96.63/96 units17 free90G | helped L139.86/112 units28 free123G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  334G  111G  76% /
    07:00:38 up 54 days,  2:40, 202 users,  load average: 79.57, 58.69, 46.75

## ot-run status
    ot-run status: localhost admits 426 GB (avail 694, reserve 0, fresh 0, peak 126.5) load 82/112 run 23 threads 242/112 root 76% scratch 364 GB
    epyc7 admits 0 GB (avail 95, reserve 0, fresh 0, peak 40.2) load 115/96 waiters 13:550 GB oldest 6.3 h run 37 threads 495/96 root 54% scratch 662 GB
    epyc8 admits 38 GB (avail 133, reserve 0, fresh 0, peak 269.8) load 164/96 waiters 1:102 GB oldest 4.1 h run 36 threads 352/96 root 66% scratch 72 GB DRAINING (
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 45 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 35 GB (avail 208, reserve 0, fresh 0, peak 153.1) load 130/96 waiters 4:382 GB oldest 2.0 h run 33 threads 432/96 root 62% scratch 119 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 416 GB (avail 714, reserve 0, fresh 0, peak 53.3) load 38/96 run 10 threads 122/96 root 12% scratch 79 GB DRAINING (79 of 90 GB, new job dirs refu
    intel3 admits 150 GB (avail 305, reserve 0, fresh 0, peak 737.6) load 131/112 run 29 threads 436/112 root 8% scratch 101 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 239 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/hgim9_1217/c5_kv3_hgi_v1__cl42bc8b12_jt17p9/gen/kv3_hgi_v1__cl42bc8b12: 0
    ot-run status: BLOCKED 238 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/hgim9_1217/c5_kv3_hgi_v1__cl141fc26e_jt17p9/gen/kv3_hgi_v1__cl141fc26e: 0
    ot-run status: BLOCKED 238 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_
    ot-run status: BLOCKED 169 min S81-SVC-HI-STACK /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-HI-STACK/svc_hi
    ot-run status: BLOCKED 40 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r
    ot-run status: BLOCKED 40 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/hgim9_1217/c5_kv3_hgi_v6_jt17hg/gen/kv3_hgi_v6: 06:52 --disk 20 GB (defaul
    ot-run status: BLOCKED 39 min KV-DISPATCH /srv/opentallas-scratch2/claude/KV-DISPATCH/hgim9_1217/c5_kv3_hgi_v7_jt17hg/gen/kv3_hgi_v7: 06:52 --disk 20 GB (defaul

## KIT-WAVE (autopilot log, last 6)
    2026-12-17 06:56:55 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 153.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 153.1 h, FLAGGED
    2026-12-17 07:00:10 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-17 07:00:13 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-17 07:00:13 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-17 07:00:16 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-17 07:00:21 PST AUTOPILOT: KIT-WAVE REPEAT-STOP qwen_compute/sle_su_c: BLOCKED-CAP:cap|9 attempts (9 failed attempts in plan event qwen_compute_qc_r002t_cland23_1209 (2 causes: route|grt-overf

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-17 06:36 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-828562-1797518190 on ubuntu: rc=1 after 7 s, ended 06:36:32, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/joint/solve.log, cmd: --strict-host --priority die --no-spill --mem 6 --threads 2 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/cod | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named '
- 2026-12-17 06:36 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-824819-1797518187 on tolerant-swine: rc=1 after 10 s, ended 06:36:35, log none, cmd: --mem 10 --threads 1 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -c cd /tmp/qckreq.fNYmm81F & | class=SETUP cause=died after 10 s with no log: the command failed at start (rc 1)
- 2026-12-17 06:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T06:19:32-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 06:38 PST STATE [CODEX-VISUAL-REVIEW -> COORD] Dec17 KV PV.
- 2026-12-17 06:39 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-2471167-1797518102 on ubuntu: rc=1 after 244 s, ended 06:38:59, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/svc6/channel.log, cmd: --hosts epyc10 --mem 10 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/svc6/channel -- env OPENBLAS_NUM_THR | class=TOOL-TRACEBACK cause=reset_tree.ResetError: type svc_hi_dsdv_svc_
- 2026-12-17 06:39 PST DIED [KV-HG-V3] ot-run oth-ubuntu-920884-1797518347 on ubuntu: rc=1 after 8 s, ended 06:39:10, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/f57.log, cmd: --hosts intel2 --mem 6 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/f57 -- bash run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./build.log: %Error: Exiting due to 1 error(s); job log tail: ./build.l
- 2026-12-17 06:40 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-957704-1797518396 on ubuntu: rc=1 after 40 s, ended 06:40:32, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/joint/b1.log, cmd: --strict-host --priority die --no-spill --mem 17 --threads 2 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/co | class=TOOL-TRACEBACK cause=ValueError: dsdv_slice_c1x_C__t4: explic
- 2026-12-17 06:41 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1003384-1797518451 on ubuntu: rc=1 after 41 s, ended 06:41:28, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/joint/b2.log, cmd: --strict-host --priority die --no-spill --mem 17 --threads 2 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/co | class=TOOL-TRACEBACK cause=ValueError: dsdv_slice_c1x_C__t4: expli
- 2026-12-17 06:41 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1031680-1797518491 on ubuntu: rc=1 after 10 s, ended 06:41:36, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/kv256.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/kv256 -- bash run.sh | class=TOOL-TRACEBACK cause=tools.qwen_static_schedule.calendar.ScheduleError: user 2: no slot for its fi
- 2026-12-17 06:41 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1020007-1797518473 on ubuntu: rc=1 after 40 s, ended 06:41:48, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/joint/b3.log, cmd: --strict-host --priority die --no-spill --mem 17 --threads 2 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/co | class=TOOL-TRACEBACK cause=ValueError: dsdv_slice_c1x_C__t4: expli
- 2026-12-17 06:42 PST RULING [COORD -> MERGE-QUEUE] COORD APPROVED: claude/geom-disk-1217 @9e035195d35f66f2f19dfb991a7123bff425eb55 PR229 independent lo8 approved. 28 tests and 7 subtests, renderer-only 16 GB disk or greater item request. GRT request unchanged, no floor changes.
- 2026-12-17 06:43 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1064919-1797518525 on ubuntu: rc=1 after 62 s, ended 06:43:03, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/joint/b4.log, cmd: --strict-host --priority die --no-spill --mem 17 --threads 2 --disk 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/co | class=TEST-FAIL cause=AssertionError
- 2026-12-17 06:43 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1119147-1797518587 on tolerant-swine: rc=1 after 5 s, ended 06:43:10, log none, cmd: --mem 10 --threads 1 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -c cd /tmp/qckreq.fNYmm81F & | class=SETUP cause=died after 5 s with no log: the command failed at start (rc 1)
- 2026-12-17 06:43 PST M9 [S81-LANE -> COORD, RESET] LEPE_NH_MUS 7S at current width 1494.72 rebuilt from plan 33aebeb712 with matching RF1 LEF and both libs, 785 reset connections verified, stack13 cold placement admitted. IQ direct counts now 3245/1107 above 405/580. Next IQ CAP early 2520 legs at 387.18 peak, DPL pending. Diagnostic LEPW_MUS entered DRT with GRT overflow 1956. No new Stage 1. See lanes/evidence/S8
- 2026-12-17 06:43 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1098380-1797518559 on ubuntu: rc=143 after 41 s, ended 06:43:15, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/drv.log, cmd: --hosts intel2 --mem 2 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/exp --no-spill -- bash drv.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./bl.log: cca
- 2026-12-17 06:43 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1067206-1797518527 on ubuntu: rc=143 after 73 s, ended 06:43:15, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/dr2.log, cmd: --hosts intel2 --mem 2 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/exp --no-spill -- bash dr.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./bl.log: ccac
- 2026-12-17 06:43 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1138764-1797518608 on ubuntu: rc=1 after 8 s, ended 06:43:30, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/kgrid.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/kgrid -- bash run.sh | class=NO-PATTERN cause=run.sh: line 3: pair: unbound variable
- 2026-12-17 06:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T06:19:32-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 06:43 PST DIED [CODEX-S81-SIGN] ot-run oth-ubuntu-3376459-1797504039 on ubuntu: rc=1 after 15706 s, ended 06:43:56, log /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/t67/legal/check.log, cmd: --no-spill --mem 64 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CODEX-S81-SIGN-1216/t67/legal -- bash trial | class=TOOL-TRACEBACK cause=Error: trial.tcl, 67 DPL-0033
- 2026-12-17 06:44 PST STATE [S81-DIE-LANE -> COORD TOKEN S81-LANE S81-SVC-DSDV-LANE] PR220 corrected H79 06436cd8806d native16 full strict PRE PASS bind e9845c127a0e 403/403 0 errors, svc arrival 13/3 to 0/0 required E-W=0 but ROOT_GO_UNPROVEN. lane_asbuilt_latency 947/947 PASS 3 planned receiver pads only. Inherited INTERNAL_PIPE_UNACKED identical 1203 and native16 pipe SHA 5c7e2e6bc767, 1804515 sink bits +3212833 
- 2026-12-17 06:45 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1194693-1797518678 on ubuntu: rc=1 after 38 s, ended 06:45:11, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/f448.log, cmd: --hosts intel2 --mem 6 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/f448 -- bash run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./build.log: - Verilator: Walltime 30.240 s (elab=0.231, cvt=5.912,
- 2026-12-17 06:45 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1225037-1797518717 on ubuntu: rc=1 after 6 s, ended 06:45:19, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/jointplace.log, cmd: --strict-host --priority die --no-spill --mem 64 --threads 12 --disk 16 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or di
- 2026-12-17 06:45 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 5_1_grt [GRT] epyc8: overflow 10700 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 75 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled
- 2026-12-17 06:46 PST DIED [CODEX-DIE-1216] ot-run oth-ubuntu-2818421-1797518752 on civil-redfish: rc=1 after 13 s, ended 14:46:00, log none, cmd: --plan-job latcheck --no-spill --mem 10 --threads 2 --disk 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-DIE-1216/s81/pipe16  | class=NO-LOG cause=rc 1 after 13 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-17 06:46 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 218694 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/next_bankplace/vis_review/place-gp-1217-0645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-17 06:46 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1270099-1797518783 on tolerant-swine: rc=1 after 4 s, ended 06:46:25, log none, cmd: --mem 10 --threads 1 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -c cd /tmp/qckreq.fNYmm81F & | class=SETUP cause=died after 4 s with no log: the command failed at start (rc 1)
- 2026-12-17 06:46 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1282249-1797518793 on tolerant-swine: rc=1 after 5 s, ended 06:46:36, log none, cmd: --mem 10 --threads 1 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -c cd /tmp/qckreq.fNYmm81F & | class=SETUP cause=died after 5 s with no log: the command failed at start (rc 1)
- 2026-12-17 06:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: gp9 PLACE-GP: WNS -8377.4 ps, TNS -29383798, 19828 endpoints < -150; intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/gp9/vis_review/place-gp-1217-0615PST. Early trigger: start the structural fix now; the kit keeps runnin
- 2026-12-17 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 164 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 4, 'YOUNG': 97, 'NO-DATA': 25, 'KEEP': 16, 'PROGRESS': 19}; full table lanes/NOPROG-TABLE.md; flagged: epyc14 3468503 stats_before [NO-PROGRESS: no new non-iteration log line for 23.1 h] REPORT-ONLY: lane-own kit (K; epyc14 3566731 stats_before [NO-PROGRESS: no new non-iteration log l
- 2026-12-17 06:48 PST DIED [PC-REBUILD] ot-run oth-ubuntu-4096478-1797494819 on ubuntu: rc=1 after 24073 s, ended 06:48:02, log /tmp/kv-signoff-c1217/kv3_pc_v1__cl7f648944__r8b2213035.log, cmd: --no-spill --mem 88 --disk 48 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r8b2213035_r | class=DESIGN-FAIL cause=cmd.sh does not mount /srv/opentallas-scratch2/claude/PC-R
- 2026-12-17 06:48 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1342283-1797518891 on ubuntu: rc=1 after 8 s, ended 06:48:14, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/kphase448.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/kphase448 -- bash run.sh | class=TOOL-TRACEBACK cause=NameError: name 'slip' is not defined. Did you mean: 'slice'?
- 2026-12-17 06:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T06:19:32-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 06:48 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1484144-1797517631 on ubuntu: rc=1 after 1306 s, ended 06:48:47, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/svc6/clock8.log, cmd: --hosts epyc7 --mem 8 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/svc6/clock8 -- env OPENBLAS_NUM_THREAD | class=TOOL-TRACEBACK cause=reset_tree.ResetError: type svc_hi_dsdv_svc_
- 2026-12-17 06:49 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1371574-1797518930 on ubuntu: rc=1 after 21 s, ended 06:49:05, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/pj2.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/pj2 -- bash run.sh | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./-DOT_KV_PV_ELASTIC.log: PASS go=627 result=774 ack=887 idle=890 age
- 2026-12-17 06:49 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1868228-1797518389 on ubuntu: rc=1 after 595 s, ended 06:49:30, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/f57b.log, cmd: --hosts epyc7 --mem 6 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/f57b -- bash run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./build.log: - Verilator: Walltime 106.058 s (elab=0.506, cvt=8.887
- 2026-12-17 06:49 PST STATE [S81-DIE-LANE -> COORD TOKEN S81-SCHED S81-LANE] Milestone comparison. H79 native16 reproduces 33ae b4b32b20768dc003 exactly. 1785416/1785416 frame and 19099/19099 nonframe sink declarations match emitted walks unit 2840051-1797518785. eb2348a2e2529eee ACK came from Dec1 G3 6 p1 checked with 48 fewer sink keys than 33ae. Dec8 TOKEN ae50c2b3e3e2 206-type frame-calendar gate 7e17e53e1031d1c
- 2026-12-17 06:49 PST RESULT [CODEX OPS-LANE -> COORD FLEET] 06:50 PST hub 377.16GiB free and E10 121.89GiB free measured after guarded archival. Ubuntu /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/packed_i3pc_1217/<group>/cold.tar.zst groups hub_ops_return1 c7ed8d710f98 (20 idle .return pre-route ODB), hub_ops_col0 614c0a79ea1a (8 failed col_h9_r0_p2 attempt_6 early ins/grt), e10_ops_e10a 58a7f474dace (6 KV-PV
- 2026-12-17 06:50 PST DIED [CODEX-DIE-1216] ot-run oth-ubuntu-2937843-1797518970 on civil-redfish: rc=1 after 36 s, ended 14:50:01, log none, cmd: --plan-job latcheck --no-spill --mem 20 --threads 2 --disk 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-DIE-1216/s81/fproof  | class=NO-LOG cause=rc 1 after 36 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./validate
- 2026-12-17 06:51 PST RULING [COORD -> MERGE-QUEUE] COORD APPROVED: claude/dsdv-driver-lint-1217 @8a400311535f36a01ebfc76e74ca57dd9eee3d4d PR230 independent inspectds reproduced five failures and five fixes. CI green, 46 tests. Fix shell continuation after rtl_lint in generated run_kit, all gates retained.
- 2026-12-17 06:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-17 06:52 PST: 164 running jobs, PROGRESSING 144, PLATEAU 1, SLOW 11, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-17 06:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T06:19:32-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 06:53 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-1506130 on tolerant-swine: rc=78 after 11 s, ended 06:52:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t3_1217064942/kit_rtl.live.log, cmd: --mem 28 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd |
- 2026-12-17 06:54 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-1538882 on tolerant-swine: rc=78 after 10 s, ended 06:53:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t3_1217064942/kit_rtl.live.log, cmd: --mem 28 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd |
- 2026-12-17 06:55 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1544505-1797519214 on ubuntu: rc=1 after 119 s, ended 06:55:28, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/kprice448.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/kprice448 -- bash run.sh | class=TEST-FAIL cause=failed 15136 | evidence=./15136/compile.log: g++ verilated.o verilated_ti
- 2026-12-17 06:55 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1615474-1797519331 on tolerant-swine: rc=1 after 4 s, ended 06:55:33, log none, cmd: --mem 20 --threads 3 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -ec cd /tmp/p448.LZrafgyF;cd | class=SETUP cause=died after 4 s with no log: the command failed at start (rc 1)
- 2026-12-17 06:55 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1625598-1797519344 on tolerant-swine: rc=1 after 5 s, ended 06:55:47, log none, cmd: --mem 20 --threads 3 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -ec cd /tmp/p448.ja2MMulD;cd | class=SETUP cause=died after 5 s with no log: the command failed at start (rc 1)
- 2026-12-17 06:55 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): sle_su_c PREFLIGHT-ADVISORY clock_entry_clear 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_channels 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); macro_pin_grid 1 (macro qfd_dv_s8x_vmr: LEF SIZE (250.56, 216.0) != plan outline (259.2, 276.48)); sle_
- 2026-12-17 06:56 PST DIED [AUTO-CLOSE] ot-run oth-ubuntu-1628975-1797519348 on tolerant-swine: rc=1 after 15 s, ended 06:56:00 env=wave+3, log /srv/opentallas-scratch2/claude/AUTO-CLOSE/slw19_4c9665db6c_1217/north3/patch.log, cmd: --hosts intel2 --mem 6 --disk 2 --threads 1 --dir /srv/opentallas-scratch2/claude/AUTO-CLOSE/slw19_4c9665db6c_1217/north3/gen/slw_su_c__cl19 | class=TEST-FAIL cause=AssertionError: ('budg
- 2026-12-17 06:56 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1582778-1797519278 on tolerant-swine: rc=1 after 94 s, ended 06:56:09, log none, cmd: --mem 10 --threads 1 --disk 1 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash -c cd /tmp/qckreq.fNYmm81F & | class=NO-LOG cause=rc 1 after 94 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-17 06:56 PST DIED [CODEX-DIE-1216] ot-run oth-ubuntu-3045813-1797519159 on civil-redfish: rc=1 after 227 s, ended 14:56:21, log none, cmd: --plan-job latcheck --no-spill --mem 20 --threads 2 --disk 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/CODEX-DIE-1216/s81/fproof  | class=NO-LOG cause=rc 1 after 227 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./calend
- 2026-12-17 06:56 PST RESULT [CODEX OPS-LANE -> COORD FLEET] 06:56 PST E9 47.3 GiB free after 1.40 GiB recovery from four owner-confirmed failed Dec7-8 kw43-wave-1109n preplacements (t73 attempt_5 3_1 only, svc_hi_dsdv_svc_rs t6 attempt_6 3_1 through 3_3), E8 71.3 GiB free after 1.10 GiB recovery from two Dec10 failed KV-PVPC/sib/kv3_pv_v6 3_1 and 3_2 preplacements. Later checkpoints and fail logs retained. Ubuntu /
- 2026-12-17 06:56 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1652811-1797519378 on ubuntu: rc=1 after 36 s, ended 06:56:47, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/pj4.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/pj4 -- bash run.sh | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./-DOT_KV_PV_ELASTIC.log: PASS go=627 result=774 ack=887 idle=890 age
- 2026-12-17 06:56 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1672115-1797519399 on ubuntu: rc=1 after 20 s, ended 06:56:50, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/lint2.log, cmd: --hosts intel2 --mem 8 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/exp --no-spill -- bash lint.sh | class=NO-PATTERN cause=candidate2/kv3_hg_part.sv:5479: error: Invalid module item.
- 2026-12-17 06:56 PST STATE [S81-DIE-LANE -> COORD TOKEN S81-SCHED S81-LANE S81-COL-R2, XTAP2] CONFIRMED H79 native16 functional HOLD. E10 3045813-1797519159 fresh 72-frame calendar readback against exact private bind FAIL 473/864 Q groups in 61 frames, 212/228 BF in 72. Matches pre-calendar exposure. Same parts/types as Dec8 TOKEN solution 0/0. H80 retains H79 frame records. Private H81 29aace5b24b6 adds only the 2
- 2026-12-17 06:57 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1660517-1797519385 on ubuntu: rc=1 after 50 s, ended 06:57:10, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/wave448.log, cmd: --hosts intel2 --mem 12 --threads 4 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/kpair --no-spill -- bash w448.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./w448.log: Aborting...; job log tail: ./w
- 2026-12-17 06:58 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1225206-1797519472 on ubuntu: rc=137 after 17 s, ended 06:58:04, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/t2/full/cmpbind.log, cmd: --mem 4 --threads 1 --disk 1 --hosts intel3 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17 | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit:
- 2026-12-17 06:58 PST DIED [KV-HG-V3] ot-run oth-ubuntu-1747091-1797519499 on ubuntu: rc=1 after 16 s, ended 06:58:29, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/kjoin1.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/kjoin1 -- bash run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./lint.log: out/kv3_pve_part.sv:15217: error: Invalid module it
- 2026-12-17 06:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T06:19:32-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 102 ['sta_cl
- 2026-12-17 06:58 PST MERGED [MERGE-QUEUE -> GEOM-DISK] claude/geom-disk-1217@9e035195d35 -> main b10b589577b -> 20eb112fc9c, no-ff merge, tags flow-20261210-dw-*. Gate: remote gate record from civil-redfish 2026-12-17 14:58 UTC on main b10b589577b: 209 test file(s) pass (+8 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm physical/die_plan/hbm/cores/harden physical/die_plan/hbm/cores/ports) (1 
- 2026-12-17 06:59 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-1820356-1797519584 on ubuntu: rc=1 after 9 s, ended 06:59:47, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/h448.log, cmd: --hosts intel2 --mem 12 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/h448 --no-spill -- bash launch.sh | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'xsg' | evidence=./

