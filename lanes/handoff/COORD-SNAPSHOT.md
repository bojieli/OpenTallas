# COORD snapshot 2026-12-18 11:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3f7f4c31ace2
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 23 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-18 10:58 STATUS
- FLEET-OPS-R agent ? last post 2026-12-18 10:56 ALERT
- NOPROG-FIX-1115 agent ? last post 2026-12-18 10:52 STATE
- S81-SVC-OWNER agent ? last post 2026-12-18 10:51 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-18 10:51 DIED
- SMELL-WATCH agent ? last post 2026-12-18 10:46 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-18 10:45 STATE
- S81-DSDV-XSTREET agent ? last post 2026-12-18 10:40 DIED
- qwen_compute agent ? last post 2026-12-18 10:38 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-18 10:38 ALERT
- FAIL-ROUTE-1115 agent ? last post 2026-12-18 10:38 NEEDS-ACTION
- UNCLASSIFIED agent ? last post 2026-12-18 10:29 NEEDS-LANE
- FLOW-GUARD agent ? last post 2026-12-18 10:28 ALERT
- KV-PV-REBUILD agent ? last post 2026-12-18 10:26 DIED
- CBC-RULES-1119 agent ? last post 2026-12-18 10:17 HOURLY
- MERGE-QUEUE agent ? last post 2026-12-18 10:15 KNOWN-RED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-18 09:59 DIED
- AUTO-CLOSE agent ? last post 2026-12-18 09:49 RESULT
- FAM-RECORD-DRC-OUT agent ? last post 2026-12-18 09:48 DIED
- PLATEAU-ACT agent ? last post 2026-12-18 09:46 PLATEAU-ACT
- S81-DSDV-PREFLOOR agent ? last post 2026-12-18 09:24 DIED
- S81-LEAF-OVF agent ? last post 2026-12-18 09:07 DIED
- AUTO-CLEAN agent ? last post 2026-12-18 08:23 INFO

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-18 11:00 PST)
count_hourly (row 2026-12-18 10:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 8 (sle_su_l0__cl086d85ba, +7) · running 3 · congestion 2 (cbn_q00__cl622f65d2, +1) · no host 2 (cbn_q00__cldbcda913, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 60 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (181.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (181.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (181.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (181.1h) · owner QC-PLAN
- [ ] STALE.KV 55 (cores 0, types 55) · by owner: OPUS-FIX-KV-HGI-R6 22, KV-WAITBIND-R1 13, OPUS-FIX-KV-PV-R7 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (946.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (181.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (179.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (151.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (111.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2362 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-18 10:05 | tolera L12.80/112 units0 free329G | loved- L75.09/96 units18 free278G | outgoi L41.23/96 units19 free143G | renewe L159.38/96 units53 free1088G | civil- L18.03/96 units7 free58G | mighty L54.16/96 units15 free617G | exact- L94.43/96 units25 free2548G | helped L74.35/112 units13 free235G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (1 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,62 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    11:00:22 up 55 days,  6:40, 172 users,  load average: 14.94, 15.08, 13.50

## ot-run status
    ot-run status: localhost admits 655 GB (avail 886, reserve 0, fresh 0, peak 2.9) load 15/112 run 5 threads 58/112 root 76% scratch 345 GB
    epyc7 admits 149 GB (avail 280, reserve 0, fresh 0, peak 106.9) load 82/96 run 18 threads 326/96 root 54% scratch 554 GB
    epyc8 admits 525 GB (avail 745, reserve 0, fresh 0, peak 311.8) load 47/96 run 24 threads 220/96 root 67% scratch 118 GB
    epyc9 admits 67 GB (avail 177, reserve 0, fresh 0, peak 268.5) load 126/96 run 47 threads 524/96 root 68% scratch 1080 GB
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 34 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 110 GB (avail 244, reserve 0, fresh 0, peak 0) load 103/96 waiters 5:285 GB oldest 0.2 h run 22 threads 278/96 root 20% scratch 2504 GB
    intel3 admits 222 GB (avail 390, reserve 0, fresh 0, peak 186.5) load 70/112 run 15 threads 318/112 root 8% scratch 227 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 248 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-18 10:57:28 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-18 10:57:28 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-18 10:57:28 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 190 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-18 10:57:28 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-18 10:57:35 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 181.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 181.1 h, FLAGGED
    2026-12-18 11:00:24 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-18 10:24 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3759182 on tolerant-swine: rc=78 after 1 s, ended 10:23:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v2ne_1218101402/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2ne_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claud | clas
- 2026-12-18 10:24 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3759379 on tolerant-swine: rc=78 after 0 s, ended 10:23:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v3_1218101504/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude/ | class=
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3778988 on tolerant-swine: rc=78 after 0 s, ended 10:24:15, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v3_1218101504/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude/ | class=
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3780247 on tolerant-swine: rc=78 after 0 s, ended 10:24:16, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v4n_1218101300/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude | class
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3780885 on tolerant-swine: rc=78 after 0 s, ended 10:24:17, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v2e_1218101158/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude | class
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3787990 on tolerant-swine: rc=78 after 0 s, ended 10:24:29, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v2ne_1218101402/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2ne_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claud | clas
- 2026-12-18 10:25 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 6 event(s): sle_su_l0__cl7a55c676 LAUNCHED (kw-qwenco-slesul0cl7a55c676-1-18235); slw_su_l0__cl76fb247e LAUNCHED (kw-qwenco-slwsul0cl76fb247e-1-18236); slw_sc_v1__cl64543eaf__cl5e017c6f LAUNCHED (kw-qwenco-slwscv1cl64543eafcl5e017c6f-1-18237); sle_su_l0__cl086d85ba LAUNCHED (kw-qwenco-slesul0cl086d85ba-1-18237); slw_su_l0__cl1a1c1f8f LAUNCHED
- 2026-12-18 10:25 PST ALERT [HOLD-OVERDUE -> ATTEND, COL-CREDIT, COORD, KV-AREA-R59, KV-PC, PLACE-KV, QC-PUB, QC-STAGE, S81-DISPATCH, S81-DSDV, S81-LEAF-ERR, S81-LEAF-OVF, S81-OVFSTOP-10, S81-SERDES, S81-SVC, S81-WIDEN-BIND, SVC2, COORD] holds past their ETA: qwen_compute/cbf_q00_s2 [owner ATTEND]; qwen_compute/cbf_q01_s2 [owner ATTEND]; qwen_compute/cbn_q00__cldbcda913 [owner ATTEND]; qwen_compute/cbx_q10__cl94a122
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3812769 on tolerant-swine: rc=78 after 0 s, ended 10:25:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v3_1218101504/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude/ | class=
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3815829 on tolerant-swine: rc=78 after 0 s, ended 10:25:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v2e_1218101158/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude | class
- 2026-12-18 10:25 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3819988 on tolerant-swine: rc=78 after 1 s, ended 10:25:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v4n_1218101300/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude | class
- 2026-12-18 10:26 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3831457 on tolerant-swine: rc=78 after 0 s, ended 10:25:27, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v2ne_1218101402/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2ne_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claud | clas
- 2026-12-18 10:28 PST ALERT [FLOW-GUARD -> COORD; cc KIT-OPS] CLASS-BREAKER open: 'CLASS qwen_compute|stack13_ceiling|UNCLASSIFIED: unclassified failure @<id> (see log): LAUNCH-REFUSED (routing ceiling): stackN: OT_CONS_KIT=N caps signals at MN asks for a routing ceil' 3 fails in 30 min; first log /home/ubuntu/coord/autopilot/kit_wave/event-1e8a795a1875fb35--qwen_compute_sle_su_l0__cl086d85ba_b1c29be21eaf3/a1/stack1
- 2026-12-18 10:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:29 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/sle_su_l0__cl086d85ba@1: unclassified failure @stack13_ceiling (see log): LAUNCH-REFUSED (routing ceiling): stack13: OT_CONS_KIT=1 caps signals at M7 asks for a routing ceiling below M9; the default routing stack is M1-M9 and | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item sle_su_l0__cl086d85ba --cl
- 2026-12-18 10:29 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/sle_su_l0__cl7a55c676@1: unclassified failure @stack13_ceiling (see log): LAUNCH-REFUSED (routing ceiling): stack13: OT_CONS_KIT=1 caps signals at M7 asks for a routing ceiling below M9; the default routing stack is M1-M9 and | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item sle_su_l0__cl7a55c676 --cl
- 2026-12-18 10:29 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/slw_su_l0__cl1a1c1f8f@1: unclassified failure @stack13_ceiling (see log): LAUNCH-REFUSED (routing ceiling): stack13: OT_CONS_KIT=1 caps signals at M6 asks for a routing ceiling below M9; the default routing stack is M1-M9 and | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item slw_su_l0__cl1a1c1f8f --cl
- 2026-12-18 10:29 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/slw_su_l0__cl1e5219ea@1: unclassified failure @stack13_ceiling (see log): LAUNCH-REFUSED (routing ceiling): stack13: OT_CONS_KIT=1 caps signals at M6 asks for a routing ceiling below M9; the default routing stack is M1-M9 and | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item slw_su_l0__cl1e5219ea --cl
- 2026-12-18 10:29 PST NEEDS-LANE [UNCLASSIFIED -> QC-INT-R3] qwen_compute/slw_su_l0__cl76fb247e@1: unclassified failure @stack13_ceiling (see log): LAUNCH-REFUSED (routing ceiling): stack13: OT_CONS_KIT=1 caps signals at M7 asks for a routing ceiling below M9; the default routing stack is M1-M9 and | no rule names this error; classify it (kit_wave.py classify-fail --die qwen_compute --item slw_su_l0__cl76fb247e --cl
- 2026-12-18 10:30 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t6 5_1_grt [GRT] epyc9: overflow 1360 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t6.m11eol/gen/dsdv_slice_c1x_C__t6/smell_review/5_1_grt-1218-1030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-ca
- 2026-12-18 10:31 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t9 5_1_grt [GRT] epyc9: overflow 1156 at iteration 10 (> 1000 at iteration >= 10); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t9_arm/gen/dsdv_slice_c1x_C__t9/smell_review/5_1_grt-1218-1030PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix no
- 2026-12-18 10:31 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2e GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_o11c/gen/kv3_pv_v2e/vis_review/grt-1218-1030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no c
- 2026-12-18 10:31 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 5 event(s): sle_su_l0__cl086d85ba FAIL UNCLASSIFIED (unclassified failure @stack13_ceiling (see log): LAUNCH-REFUSED (routing ceiling): stack13: OT_CONS_KIT=1 caps signals at M7 asks for a routing ceiling below M9) evid epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
- 2026-12-18 10:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 151 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 3, 'NO-DATA': 45, 'YOUNG': 63, 'KEEP': 21, 'PROGRESS': 12, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 10:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:36 PST DIED [S81-DSDV-XSTREET] ot-run oth-ubuntu-598406-1797618362 on ubuntu: rc=1 after 629 s, ended 10:36:19, log none, cmd: --mem 40 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/t87fix/pg -- bash pic_run.sh | class=TOOL-TRACEBACK cause=./pic.log: AttributeError: module 'odb' has no attribute 'dbWireShapeItr'. Did you mean: 'dbITermShapeItr'? | evidence=./pic.log
- 2026-12-18 10:38 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS e194f5c099 owner COORD qwen_compute/stack13_ceiling/UNCLASSIFIED unclassified failure @stackN_ceiling (see log): LAUNCH-REFUS: 5 item(s) failed and not answered: slw_su_l0__cl76fb247e, slw_su_l0__cl1e5219ea, slw_su_l0__cl1a1c1f8f, sle_su_l0__cl7a55c676, sle_su_l0__cl086d85ba. Owner: post RESULT or ACK naming e194f5c099 (or an item) with the cau
- 2026-12-18 10:38 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): cbx_q10__cl94a12200_h LAUNCHED (kw-qwenco-cbxq10cl94a12200h-1-18971); cbn_q00__cldbcda913 LAUNCHED (kw-qwenco-cbnq00cldbcda913-1-18995)
- 2026-12-18 10:38 PST ALERT [HOLD-OVERDUE -> COL-CREDIT, COORD, KV-AREA-R59, KV-PC, PLACE-KV, QC-PUB, S81-DISPATCH, S81-DSDV, S81-LEAF-ERR, S81-LEAF-OVF, S81-OVFSTOP-10, S81-SERDES, S81-SVC, S81-WIDEN-BIND, SVC2, COORD] holds past their ETA: qwen_compute/coll_ft__cl78c7b300 [owner QC-PUB]; qwen_compute/coll_ftc [owner QC-PUB]; qwen_compute/coll_ftn [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/col
- 2026-12-18 10:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:39 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-506143-1797603027 on tolerant-swine: rc=2 after 16123 s, ended 10:39:05, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-OVFSTOP-10/ae_t9.otrun.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t9_arm/g | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./ds
- 2026-12-18 10:40 PST DIED [S81-DSDV-XSTREET] ot-run oth-ubuntu-997818-1797619082 on ubuntu: rc=1 after 132 s, ended 10:40:02, log /tmp/xstreet-tools/pic2.otrun.log, cmd: --mem 40 --threads 4 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/t87fix/pg -- bash pic2_run.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pic2.log: ValueError: invalid literal for int() with base 10: 'wire337381' | evi
- 2026-12-18 10:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:45 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 3 kit-class(es): kv3_pv_v2e drc_t96 [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet | kv3_pv_v5ne drc_t96 [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet | kv3_pv_v4e drc_t96 [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix no
- 2026-12-18 10:46 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_kv512_C__t1 3_5_place_dp [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/kv512_t1_m11/gen/dsdv_slice_kv512_C__t1/smell_review/3_5_place_dp-1218-1045PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; t
- 2026-12-18 10:46 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v3n PLACE-GP: WNS -584.2 ps, TNS -24278, 54 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v3n/work/gen/kv3_pv_v3n/vis_review/place-gp-1218-1015PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-18 10:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 156 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'NO-DATA': 44, 'YOUNG': 70, 'KEEP': 21, 'PROGRESS': 12, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 10:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:49 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-676647 on tolerant-swine: rc=78 after 0 s, ended 10:49:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-OVFSTOP-10/s81_dsdv_slice_lepw_mu_C__t1_1218100845/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/lepw_mu_gen2 --hosts epyc13 -- bash -c [ -f /srv/opentallas-scratc
- 2026-12-18 10:49 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-676299 on tolerant-swine: rc=78 after 0 s, ended 10:49:05, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t6_1218101749/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd | c
- 2026-12-18 10:49 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-676290 on tolerant-swine: rc=78 after 1 s, ended 10:49:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t4_1218101923/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:49 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-676358 on tolerant-swine: rc=78 after 1 s, ended 10:49:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t6_1218101433/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:49 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-676412 on tolerant-swine: rc=78 after 0 s, ended 10:49:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t1_1218101613/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd | c
- 2026-12-18 10:49 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-676416 on tolerant-swine: rc=78 after 0 s, ended 10:49:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t2_1218101254/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:50 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-698826 on tolerant-swine: rc=78 after 0 s, ended 10:49:34, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t1_1218101613/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd | c
- 2026-12-18 10:50 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-699236 on tolerant-swine: rc=78 after 0 s, ended 10:49:34, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t6_1218101433/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:50 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-699430 on tolerant-swine: rc=78 after 0 s, ended 10:49:35, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t4_1218101923/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:50 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-702475 on tolerant-swine: rc=78 after 1 s, ended 10:49:41, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-OVFSTOP-10/s81_dsdv_slice_lepw_mu_C__t1_1218100845/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/lepw_mu_gen2 --hosts epyc13 -- bash -c [ -f /srv/opentallas-scratc
- 2026-12-18 10:50 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-705041 on tolerant-swine: rc=78 after 1 s, ended 10:49:46, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t2_1218101254/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:50 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-705267 on tolerant-swine: rc=78 after 0 s, ended 10:49:46, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t6_1218101749/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd | c
- 2026-12-18 10:51 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-729854 on tolerant-swine: rc=78 after 0 s, ended 10:50:16, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t6_1218101433/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:51 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-734692 on tolerant-swine: rc=78 after 0 s, ended 10:50:21, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t4_1218101923/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:51 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-741407 on tolerant-swine: rc=78 after 0 s, ended 10:50:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t1_1218101613/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd | c
- 2026-12-18 10:51 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-744791 on tolerant-swine: rc=78 after 1 s, ended 10:50:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_lo_dsdv_svc_rs__t2_1218101254/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsd | c
- 2026-12-18 10:51 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-748042 on tolerant-swine: rc=78 after 0 s, ended 10:50:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-OVFSTOP-10/s81_dsdv_slice_lepw_mu_C__t1_1218100845/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/lepw_mu_gen2 --hosts epyc13 -- bash -c [ -f /srv/opentallas-scratc
- 2026-12-18 10:51 PST DIED [S81-SVC-OWNER] ot-run otrun-tolerant-swine-753650 on tolerant-swine: rc=78 after 1 s, ended 10:50:45, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/S81-SVC-OWNER/s81_svc_hi_dsdv_svc_rs__t6_1218101749/kit_rtl.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsd | c
- 2026-12-18 10:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 10:52 PST: 153 running jobs, PROGRESSING 139, PLATEAU 0, SLOW 4, NO-PROGRESS 9, PAUSED 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 10:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:56 PST ALERT [FLEET-OPS-R -> COORD] lane quota: KV-PV-REBUILD on epyc14 wrote 35 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-18 10:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl

