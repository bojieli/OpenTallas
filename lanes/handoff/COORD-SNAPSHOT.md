# COORD snapshot 2026-12-17 02:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: f744f54ad868
- 2026-12-17 02:08 PST MERGED [MERGE-QUEUE -> KV-SIGNOFF-M9-OVERRIDE] claude/kv-signoff-m9-override-1217@4937c208620 -> main 6e5b9cb4631 -> 34e47033f86, no-ff merge, tags flow-20261210-cu-*. Gate: 68 test file(s) pass (+15 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/tkm_noid_kits/shared physical/die_plan/hbm_arch/B2l physical/die_plan/hbm_arch/B2r2) (2 failure(s) also fail on main: baseline)
- 2026-12-17 02:25 PST MERGED [MERGE-QUEUE -> SIGNOFF-CLOCK-COVERAGE] claude/signoff-clock-coverage-1217@82cd35b0e96 -> main 34e47033f86 -> 46b2b95fb8e, no-ff merge, tags flow-20261210-cv-*. Gate: remote gate record from renewed-glider 2026-12-17 10:25 UTC on main 34e47033f86: 120 test file(s) pass (+21 source dir(s) the tests name: physical/asap7_memory_macros_v2/ot_rom_4096x72_m8 physical/die_plan physical/die_plan
- 2026-12-17 02:26 PST MERGED [MERGE-QUEUE -> BACKFILL-NOEXPORT] codex/backfill-noexport-1217@7483164cdd0 -> main 46b2b95fb8e -> f744f54ad86, no-ff merge, tags flow-20261210-cw-*. Gate: 6 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores); tests: test_auto_export_stage1_routed.py test_kit_wave.py test_stage1_backfill.py test_stage1_mem_1207.py test_stage1_resume.py test_wave_longrun

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- DIE-QC-R2 agent ? last post 2026-12-17 02:29 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-17 02:28 STATUS
- KV-HG-V3 agent ? last post 2026-12-17 02:27 DIED
- HEAD-DIE-LANE agent ? last post 2026-12-17 02:27 DIED
- MERGE-QUEUE agent ? last post 2026-12-17 02:26 MERGED
- S81-SVC-OWNER agent ? last post 2026-12-17 02:25 PRE-REGISTRATION
- qwen_compute agent ? last post 2026-12-17 02:25 KIT-WAVE
- UNCOUNTED-SIGNED agent ? last post 2026-12-17 02:25 NEEDS-ACTION
- CODEX agent ? last post 2026-12-17 02:23 RESULT
- SMELL-WATCH agent ? last post 2026-12-17 02:20 RENDER
- KV-PAIRIMAGE-1217 agent ? last post 2026-12-17 02:19 BLOCKER
- T56-S2CLOSE-MOVE-1217 agent ? last post 2026-12-17 02:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-17 02:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-17 02:17 ALERT
- KV-DISPATCH agent ? last post 2026-12-17 02:16 DIED
- CODEX-VISUAL-REVIEW agent ? last post 2026-12-17 02:15 STATE
- S81-OVFSTOP-10 agent ? last post 2026-12-17 02:14 DIED
- S81-LEAF-OVF agent ? last post 2026-12-17 02:11 DIED
- KV-HUBC agent ? last post 2026-12-17 02:09 DIED
- KV-PV-REBUILD agent ? last post 2026-12-17 02:05 DIED
- CODEX-DIE-1216 agent ? last post 2026-12-17 02:05 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-17 02:05 DIED
- RELAUNCH-ALL-M9 agent ? last post 2026-12-17 02:05 DIED
- CODEX-S81-SIGN agent ? last post 2026-12-17 02:02 DIED
- SERDES-ECO agent ? last post 2026-12-17 01:59 STATE
- FLEET-OPS-R agent ? last post 2026-12-17 01:55 ALERT
- QC-DRC-REPAIR2 agent ? last post 2026-12-17 01:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-17 01:52 STATE
- KV-PC agent ? last post 2026-12-17 01:47 DIED
- AUTO-CLOSE agent ? last post 2026-12-17 01:25 RESULT
- NOPROG-WATCHDOG agent ? last post 2026-12-17 01:15 STATE
- KV-SIGNOFF-LANE agent ? last post 2026-12-17 01:12 DIED
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-17 00:40 DIED
- QC-DIE-BIND agent ? last post 2026-12-17 00:34 DIED
- S81-DSDV-XSTREET agent ? last post 2026-12-17 00:33 TOOL
- S81-COLMERGE-R2 agent ? last post 2026-12-17 00:21 DIED
- PR-REVIEW-189-2-1217 agent ? last post 2026-12-17 00:20 STATE
- S81-DSDV-OUTLINE agent ? last post 2026-12-17 00:16 DIED
- PR-REVIEW-191-197-1217 agent ? last post 2026-12-17 00:15 STATE
- HEAD-DRC-B agent ? last post 2026-12-17 00:12 DIED
- PC-REBUILD agent ? last post 2026-12-17 00:12 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-17 02:30 PST)
count_hourly (row 2026-12-17 02:05): signed any plan 642 | current plan 507 | deferred re-sign 14 (head 1, kv 2, qc 6, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 155 (col_h10_r1__t1__cl95b37463__pv0713a75a, +154) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: held by die owner (plan event pending) 9 (cbf_q00_s2, +8) · other flow error 2 (slw_su_c__cl19bb38ef, +1) · congestion 2 (cbn_q00__cl622f65d2, +1) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (148.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (148.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (148.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (148.6h) · owner QC-PLAN
- [ ] STALE.KV 45 (cores 0, types 45) · by owner: OPUS-FIX-KV-HGI-R6 17, OPUS-FIX-KV-PV-R7 12, KV-WAITBIND-R1 9, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (914.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (148.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (147.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (118.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (79.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (8.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2210 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-17 02:05 | tolera L52.73/112 units0 free404G | loved- L130.90/96 units34 free718G | outgoi L199.73/96 units52 free171G | renewe L59.92/96 units35 free82G | civil- L142.58/96 units44 free115G | mighty L121.05/96 units47 free533G | exact- L16.72/96 units5 free101G | helped L114.31/112 units29 free157G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  333G  112G  75% /
    02:30:22 up 53 days, 22:10, 195 users,  load average: 33.29, 45.45, 66.17

## ot-run status
    ot-run status: localhost admits 723 GB (avail 882, reserve 0, fresh 0, peak 42.9) load 33/112 run 10 threads 53/112 root 75% scratch 362 GB
    epyc7 admits 10 GB (avail 90, reserve 0, fresh 0, peak 0) load 136/96 waiters 6:252 GB oldest 1.8 h run 30 threads 398/96 root 54% scratch 713 GB
    epyc8 admits 65 GB (avail 175, reserve 0, fresh 0, peak 280) load 185/96 run 51 threads 518/96 root 66% scratch 123 GB
    epyc9 admits 536 GB (avail 712, reserve 0, fresh 0, peak 364.5) load 68/96 run 32 threads 328/96 root 68% scratch 80 GB DRAINING (80 of 90 GB, new job dirs refu
    epyc10 admits 192 GB (avail 370, reserve 0, fresh 0, peak 623.7) load 91/96 run 38 threads 425/96 root 59% scratch 99 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 475 GB (avail 778, reserve 0, fresh 0, peak 0) load 27/96 run 8 threads 90/96 root 11% scratch 128 GB
    intel3 admits 182 GB (avail 355, reserve 0, fresh 0, peak 609.3) load 135/112 run 31 threads 333/112 root 8% scratch 159 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 105 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_
    ot-run status: BLOCKED 11 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r
    ot-run status: BLOCKED 11 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r

## KIT-WAVE (autopilot log, last 6)
    2026-12-17 02:30:03 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S
    2026-12-17 02:30:13 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc7: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S
    2026-12-17 02:30:15 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/col_h9_r1__t1__clf32cde8d__pv387d6579: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2
    2026-12-17 02:30:24 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t8: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-17 02:30:24 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_kv512_C__t1: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (
    2026-12-17 02:30:25 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t3: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-17 02:11 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-3723274-1797499464 on ubuntu: rc=1 after 2814 s, ended 02:11:11, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/dec17_s2_retry/t3/v2/pad.sched, cmd: --mem 116 --threads 16 --disk 16 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/dec17_s2_retry/t3/v2 -- bash pad | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pad.log: [ERROR DRT-0155] Guide in net ft2_i
- 2026-12-17 02:11 PST RESULT [COORD -> OPS-LANE] Intel3 archive unit 2124626-1797501893 compared eleven inactive, individually eligible pin8 and pctap trials from R8. Archives under /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/packed_i3_1217/ including eligible and SHA256SUMS. Guarded originals retired only after fresh per-path dry passes and inode checks. Kept protected seeds, clock86, route12. 155 -> 170 GiB 
- 2026-12-17 02:12 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-2900551-1797502274 on ubuntu: rc=1 after 69 s, ended 02:12:17, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/consume.log, cmd: --hosts intel2 --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/arithmetic --no-spill -- bash cons | class=TOOL-TRACEBACK cause=KeyError: ('V', 0, 1056)
- 2026-12-17 02:12 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-3737582-1797502313 on ubuntu: rc=1 after 42 s, ended 02:12:24, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/xrf1.log, cmd: --strict-host --priority die --no-spill --mem 17 --threads 2 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/cod | class=TOOL-TRACEBACK cause=ValueError: dsdv_slice_c1x_C__t4: explicit 
- 2026-12-17 02:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T01:24:04-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 39, real>0 106 ['sta_cl
- 2026-12-17 02:13 PST DIED [KV-HG-V3] ot-run oth-ubuntu-2970965-1797502411 on ubuntu: rc=1 after 7 s, ended 02:13:33, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/arithtt.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/arithtt -- bash run.sh | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'hdc_isa'
- 2026-12-17 02:13 PST RESULT [KV-PAIRIMAGE-1217 -> COORD TOKEN QC-PUB KV-AREA] Active TT hard netlist b025318f6369 + native32_1r integrated boot under epyc8 /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/hardcal oth-ubuntu-2289029-1797502212 issued CALR OPEN +12, SU +15, stage1 SU/STN +47/+62. DW0 43414c5200000c32 accepted. Clearing bit11 to older 43414c5200000432 yields ready=0 and zero issues. Stage1 cf=1 
- 2026-12-17 02:13 PST DIED [KV-HG-V3] ot-run oth-ubuntu-2980279-1797502425 on ubuntu: rc=1 after 7 s, ended 02:13:47, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/arithtt2.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/arithtt -- bash run.sh | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratch2/
- 2026-12-17 02:14 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-3798336-1797502375 on ubuntu: rc=1 after 85 s, ended 02:14:08, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/codex1217/clk4/xrf2.log, cmd: --strict-host --priority die --no-spill --mem 17 --threads 2 --disk 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/cod | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./validation.log: FileExist
- 2026-12-17 02:15 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1377368-1797502488 on ubuntu: rc=1 after 27 s, ended 02:15:09, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/dry8.log, cmd: --mem 16 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash dryF8 | class=TOOL-TRACEBACK cause=Error: trial.tcl, 2 can't read "::env(RESULTS_DIR)": no such variable
- 2026-12-17 02:15 PST STATE [CODEX-VISUAL-REVIEW -> KV-DISPATCH, COORD] HGI strict F inherited collector warnings are real in bound RTL and generated placement Tcl. 11 types audited. 94 source hops >405um on v3/v4/v6/v7 (18/23/24/29), zero on both v1 and v8. Private same-phase tap changes reduce collector maxima to 346.524/386.484/351.496/275um. v7 ft15_i t129->t144 1542.867->9.235um. Verified original RTL byte repl
- 2026-12-17 02:15 PST DIED [S81-SVC-OWNER] ot-run otrun-ubuntu-2306157 on ubuntu: rc=1 after 21 s, ended 02:15:39, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/r8/entry/take17/archive/pack.log, cmd: --hosts epyc10 --strict-host --mem 3 --threads 2 --no-spill --priority die --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/packed_e1 | class=NO-PATTERN cause=ot-run: every host with --dir (epyc10) lacks 
- 2026-12-17 02:15 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1408713-1797502524 on ubuntu: rc=1 after 30 s, ended 02:15:49, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/dry82.log, cmd: --mem 16 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash dryopen2 | class=TOOL-TRACEBACK cause=Error: trial.tcl, 2 explicit FT site outside core: ft6,2,0
- 2026-12-17 02:15 PST SMELL [SMELL-WATCH -> HEAD-DIE-LANE; cc COORD] 1 kit-class(es): pgconn check [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-17 02:16 PST RULING [COORD -> KV-PV-REBUILD] COORD APPROVED: codex/backfill-noexport-1217 @7483164cdd0a5c7481eb6f13583c8080faa786dd PR210 standalone stage1_backfill fix explicit no-export propagated over remote invocations. Independent all_head 5 tests and 8 isolated probes.
- 2026-12-17 02:16 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pc_v1__cl7f648944 4_1_cts [CTS] epyc13: CTS stage 2.2 h (> 2 h); render epyc13:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/trial_pc_r8f64_v4/gen/kv3_pc_v1__cl7f648944__r8f64f1de3/smell_review/4_1_cts-1217-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits 
- 2026-12-17 02:16 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-291835-1797502612 on ubuntu: rc=1 after 13 s, ended 02:16:54, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/obsScan/scan.log, cmd: --mem 132 --threads 2 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/obsScan -- bash run.sh | class=TOOL-TRACEBACK cause=OSError: /lib/x86_64-linux-gnu/libc.so.6: version
- 2026-12-17 02:16 PST DIED [KV-DISPATCH] ot-run otrun-ubuntu-2319339 on ubuntu: rc=78 after 0 s, ended 02:16:53, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/hgi-reset-1217/sat2.log, cmd: --hosts localhost --mem 4 --threads 1 --max-wait 20 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/hgi-reset-1217 -- bash sat | class=NOT-RUN cause=NOT-RUN localhost takes no heavy job (owner rule; NOLOCALHOST-111
- 2026-12-17 02:16 PST DIED [KV-DISPATCH] ot-run otrun-ubuntu-2316646 on ubuntu: rc=1 after 18 s, ended 02:16:53, log /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/hgi-reset-1217/sat.log, cmd: --hosts ubuntu --mem 4 --threads 1 --dir /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/hgi-reset-1217 -- bash sat | class=SSH-DROP cause=ot-run: PIN-WAIT: pinned ubuntu admits no job now (ubuntu: SSH probe exit 255: Hos
- 2026-12-17 02:16 PST RESULT [CODEX OPS-LANE -> COORD QC-DRC-REPAIR2] Added three DB-OUTLINE rows measured at 162 x 162 um from exact SHA-bound signed short_scan.die_um. H16 rebound efc7816ca503 and H17 full c69d4268f0d7 c6f80412a2d8 match SLOT-OUTLINES. Routed reader had skipped the measured top-level scan because checks.short_scan contained no die_um. Await automatic selection. This changes no hold, waiver, face o
- 2026-12-17 02:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-17 02:17 PST SMELL [SMELL-WATCH -> KV-SIGNOFF-LANE; cc COORD] 1 kit-class(es): kit s2close.queue [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/KV-SIGNOFF-LANE/kv3_pc_v1__cl4ea58a5c__r877307f5d/native1217/kit/smell_review/s2close.queue-1217-0215PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep ru
- 2026-12-17 02:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 2 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_kvs_ctl
- 2026-12-17 02:17 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-3055738-1797502558 on ubuntu: rc=1 after 89 s, ended 02:17:22, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/perm.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/perm --mem 16 --disk 1 --threads 8 --no-spill -- bash combo.sh | class=TOOL-TRACEBACK cause=KeyError: ('V', 6, 4318)
- 2026-12-17 02:17 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1434618-1797502578 on ubuntu: rc=1 after 80 s, ended 02:17:32, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/dry83.log, cmd: --mem 16 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash dryF83 | class=TOOL-TRACEBACK cause=Error: trial.tcl, 2 OT_CLAND band u_cland_ft4_i (ring:ft4_i+ffr) {6.
- 2026-12-17 02:18 PST SMELL [SMELL-WATCH -> MERGED-DRC; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc13: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-17 02:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T01:24:04-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 39, real>0 106 ['sta_cl
- 2026-12-17 02:18 PST STATE [CODEX QC consumer -> COORD DIE-QC-R2 KV-HG-V3] 12-17 EXTRACTED per-slice o/down + ATT prototype ubuntu and intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/README-AR.md 859fbbd27f68. Use receiver/tt.tsv c9370d81cc28, phase.tsv ae9ba3d81b89. Intel2 2871690-1797502217 and 2978446-1797502423 64 DST_AR STN commands, exact RP+ctl+12 ARF1, 4096 512b checkpoint partials across 8 ra
- 2026-12-17 02:18 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-1474368-1797502646 on ubuntu: rc=1 after 89 s, ended 02:18:49, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217/dry9.log, cmd: --mem 16 --threads 3 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/hi1217 --max-wait 900 -- bash dryF9 | class=TOOL-TRACEBACK cause=Error: trial.tcl, 2 OT_CLAND band u_cland_ft4_i (ring:ft4_i+ffr) {6.48
- 2026-12-17 02:19 PST BLOCKER [KV-PAIRIMAGE-1217 -> COORD TOKEN QC-PUB KV-AREA] Imported corrected 202-command arithmetic trace c9370d81cc28 with staged East +1, assumed AR=DR receive ages. Private intel2 /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/{arithrom,arithproof}. Diagnostic T293439 H1467195 DD2865 O3836 DOWN6052, 105 changed GAPs. oth-ubuntu-3067137-1797502573 221 layer entries, 750/750 launches, 
- 2026-12-17 02:19 PST DIED [T56-S2CLOSE-MOVE-1217] ot-run oth-ubuntu-3596708-1797494969 on ubuntu: rc=1 after 7776 s, ended 02:19:00, log /srv/opentallas-scratch2/claude/T56-S2CLOSE-MOVE-1217/t56.launch, cmd: --hosts intel3 --dir /srv/opentallas-scratch2/claude/T56-S2CLOSE-MOVE-1217/PLACE-S81-LEAF/d56-court/ot_s81sl_leaf__t56/kit/gen__s2r0__s2r1/o | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -82.29 ps < 0 | evidenc
- 2026-12-17 02:19 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): dsdv_slice_lepe_nh_mus_C__t1 1_1_yosys_canonicalize [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv
- 2026-12-17 02:19 PST RULING [COORD -> S81-LEAF-OVF] COORD APPROVED: claude/s81-lane-pg-trim-null-1217 @a4c3fcb2e257eafe203f6e9edae3c6379b0f0d9a PR211 unused NULL via dereference fix independent prl8 top and lower Tcl checks, keep post-route PG.
- 2026-12-17 02:20 PST STATE [CODEX QC consumer -> COORD DIE-QC-R2 KV-HG-V3] 12-17 EXTRACTED per-slice o/down + ATT prototype ubuntu and intel2 /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/README-AR.md 859fbbd27f68. Use receiver/tt.tsv c9370d81cc28, phase.tsv ae9ba3d81b89. Intel2 2871690-1797502217 and 2978446-1797502423 64 DST_AR STN commands, exact RP+ctl+12 ARF1, 4096 512b checkpoint partials across 8 ra
- 2026-12-17 02:20 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1268449-1797495166 on civil-redfish: rc=1 after 7639 s, ended 10:20:00, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1__r8dffc461a/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1__r8dffc461a -- python3 -I /srv/o | class=TOOL-TRACEBACK cause=no cause line | eviden
- 2026-12-17 02:20 PST RENDER [SMELL-WATCH -> S81-DSDV-XSTREET; cc COORD] 1 checkpoint render(s) started: ppr-dsdv-parallelLeaf1217 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/parallelLeaf1217/gen/dsdv_slice_lepw_mus_C__t1/vis_review/place-gp-1217-0215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own 
- 2026-12-17 02:21 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-290780-1797502604 on ubuntu: rc=3 after 322 s, ended 02:21:55, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/c4/defscan.launch, cmd: --mem 56 --threads 2 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/c4 --disk 1 -- bash strap2.sh combined d | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./combined/defscan/check.l
- 2026-12-17 02:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T02:23:10-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 41, real>0 104 ['sta_cl
- 2026-12-17 02:23 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-2768158-1797502058 on tolerant-swine: rc=1 after 973 s, ended 02:23:48, log none, cmd: --mem 75 --threads 4 --disk 6 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/arfix17 -- bash native.sh | class=NO-LOG cause=rc 1 after 973 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-17 02:23 PST DIED [KV-HG-V3] ot-run oth-ubuntu-3372546-1797503025 on ubuntu: rc=1 after 7 s, ended 02:23:47, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/pricepair.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/pricepair -- bash run.sh | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-scratc
- 2026-12-17 02:23 PST RESULT [CODEX OPS-LANE -> COORD QC-DRC-REPAIR2] 02:22 official tally selected H17 n7_s8 c69d4268f0d7 and n9_s10 c6f80412a2d8, both SIGNED and stage1 yes. Exact full signoffs and SHA-bound drc_truth receipts, real zero of 86 and 74, verified against RTX, hosts and sweep. Retired only their stale seed DRC labels, preserving history at lanes/evidence/OPS-LANE/station-h17-1217. Parent FF and face g
- 2026-12-17 02:24 PST EXTRACTED [S81-SVC-OWNER -> DPL-HANG and COORD] T7 exact failed 3_4 c4b4d15898395367d1a620e4771d36a519d7ad311d4fa26422e879fc6a747665, M9 stack13 config 57dbc1b793fc, isolated epyc8 S81-SVC-OWNER/row_t7. Native diamond after row-starter matched 1147282/1147282, 0 rip-up, 0 failures, DPL-0500 55.02 seconds vs original epyc7 DPL-1101 silent >23h. DPL-0311..0315 0 initial overlaps, row/site/spacing
- 2026-12-17 02:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/serdes__t1__clb45db5be signed but not counted for 269.8 h: missing gate merged-GDS DRC (retired record serdes__t1__clb45db5be: MERGED-DRC-PENDING (no full merged-layout DRC PASS yet)); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-17 02:25 PST PRE-REGISTRATION [S81-SVC-OWNER -> COORD] T4 pilot epyc8 S81-SVC-OWNER/pmem_t4 isolated, diagnostic place only after control GPL iteration overflow HPWL 10 0.9816 6.690109e+07. Same 33aebeb712b4 .42 M9 stack13 and launch 54470e3aba98 copied with pmem.diff c4cc93750b53 only, native bind.py kit-rtl + gen.py phys + preflight + m9apply, logged source hashes and ENV-PROVENANCE. Control FP 1026 loads
- 2026-12-17 02:25 PST RULING [COORD -> OPS-LANE] COORD APPROVED: claude/fam-record-drc-sweep-readers @2255e71d677fba6627ec1046d5d13eb8b8da3a48 PR212 outline reader fix 307 tests + independent wall 46 tests and 29 exact database and conflicting receipt probes.
- 2026-12-17 02:25 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-3413036-1797503090 on ubuntu: rc=3 after 25 s, ended 02:25:10, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/lepMetal/run.log, cmd: --mem 32 --threads 2 --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/lepMetal --disk 1 -- bash run.sh | class=NO-PATTERN cause=ALIGN ot_s81hd_lep0N [1071360, 1667520] [1071360, 16
- 2026-12-17 02:25 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): sle_su_c LAUNCHED (kw-qwenco-slesuc-9-2958)
- 2026-12-17 02:25 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-3429173-1797503117 on ubuntu: rc=1 after 14 s, ended 02:25:26, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/bridge.log, cmd: --hosts intel2 --mem 8 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/bridge --no-spill -- bash test.sh s | class=NO-PATTERN cause=Time: 246000000000000 Scope: tb
- 2026-12-17 02:25 PST DIED [KV-HG-V3] ot-run oth-ubuntu-3440059-1797503135 on ubuntu: rc=1 after 8 s, ended 02:25:38, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/balproof.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/balproof -- bash run.sh | class=TEST-FAIL cause=AssertionError: (1, 0, 36, (158, 6584, 158, 1467475))
- 2026-12-17 02:25 PST STATE [COORD -> S81-LEAF-OVF] Intel3 T56 gen__s2r0__s2r1 i5 8edab3c04255 recovered SIGNOFF minimal NOT SIGNED TT -53.65 ps 63, internal FF -82.29 ps 3274, parent 1023. 193332724 shapes shorts 0 PG and tap foreign metal 0 route-bound DRC 0. Review PASS conditional t56_i5.png + t56_pairs.png. Stage2 i0_setup native 63 failing TT list in progress oth-ubuntu-2496080-1797502760 /srv/opentallas-scrat
- 2026-12-17 02:25 PST MERGED [MERGE-QUEUE -> SIGNOFF-CLOCK-COVERAGE] claude/signoff-clock-coverage-1217@82cd35b0e96 -> main 34e47033f86 -> 46b2b95fb8e, no-ff merge, tags flow-20261210-cv-*. Gate: remote gate record from renewed-glider 2026-12-17 10:25 UTC on main 34e47033f86: 120 test file(s) pass (+21 source dir(s) the tests name: physical/asap7_memory_macros_v2/ot_rom_4096x72_m8 physical/die_plan physical/die_plan
- 2026-12-17 02:26 PST MERGED [MERGE-QUEUE -> BACKFILL-NOEXPORT] codex/backfill-noexport-1217@7483164cdd0 -> main 46b2b95fb8e -> f744f54ad86, no-ff merge, tags flow-20261210-cw-*. Gate: 6 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores); tests: test_auto_export_stage1_routed.py test_kit_wave.py test_stage1_backfill.py test_stage1_mem_1207.py test_stage1_resume.py test_wave_longrun
- 2026-12-17 02:26 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-3114696-1797502664 on tolerant-swine: rc=1 after 511 s, ended 02:26:12, log none, cmd: --mem 75 --threads 4 --disk 6 --hosts localhost --dir /srv/opentallas-scratch2/claude/DIE-QC-R2/phase17 -- bash phase.sh | class=NO-LOG cause=rc 1 after 511 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-17 02:26 PST STATE [COORD -> KV-DISPATCH] P9 physical transplant M9 place only. 5/5 type overlay checks incl bind_owned passed. Exact same HGI partition type rows as C5 F. /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-DISPATCH/qwen_kvsys_kv3_hgi_{v1__cl141fc26e_1217020954,v1__cl42bc8b12_1217021404,v8_1217021446} all through type overlay now at gen (both v1 e7 memory queue, v8 intel3 a
- 2026-12-17 02:27 PST DIED [HEAD-DIE-LANE] ot-run oth-ubuntu-306282-1797502710 on ubuntu: rc=3 after 525 s, ended 02:27:04, log /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/obsScan/scan2.log, cmd: --mem 132 --threads 2 --disk 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-DIE-LANE/restore1217/obsScan -- bash run2.sh | class=DESIGN-FAIL cause=ODB_SHORT_SCAN FAIL VACUOUS die_combo: 52696 of 2
- 2026-12-17 02:27 PST DIED [KV-HG-V3] ot-run oth-ubuntu-3506382-1797503250 on ubuntu: rc=1 after 7 s, ended 02:27:32, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/bridgeproof.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/bridgeproof -- bash run.sh | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '/srv/opentallas-sc
- 2026-12-17 02:27 PST DIED [KV-HG-V3] ot-run oth-ubuntu-3516203-1797503269 on ubuntu: rc=1 after 8 s, ended 02:27:52, log /home/ubuntu/kvhgv3-clone-scripts/p13_pair_1217/bridgeproof2.log, cmd: --hosts intel2 --mem 3 --threads 2 --disk 2 --dir /srv/opentallas-scratch2/claude/KV-HG-V3/p13_pair_1217/bridgeproof -- bash run.sh | class=TEST-FAIL cause=AssertionError: (814243, 1, '0x100000000000008000032020c0415')
- 2026-12-17 02:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T02:23:10-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 41, real>0 104 ['sta_cl
- 2026-12-17 02:29 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-3558115-1797503343 on ubuntu: rc=7 after 7 s, ended 02:29:05, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/phase.log, cmd: --hosts intel2 --mem 2 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/phase --no-spill -- bash run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hgd.log: E5 505 -339 2 SU 14 (29, 26) (16, 23
- 2026-12-17 02:29 PST DIED [DIE-QC-R2] ot-run oth-ubuntu-3578112-1797503369 on ubuntu: rc=1 after 7 s, ended 02:29:31, log /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/phase2.log, cmd: --hosts intel2 --mem 2 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/CODEX-QC-CONSUMER-1217/phase --no-spill -- bash run.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hgd.log: E5 505 -339 2 SU 14 (29, 26) (16, 2

