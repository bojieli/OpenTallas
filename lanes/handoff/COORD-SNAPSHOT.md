# COORD snapshot 2026-12-18 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: a67037d4869d
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 20 live
- UNCLASSIFIED agent ? last post 2026-12-18 10:29 NEEDS-LANE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-18 10:28 STATUS
- FLOW-GUARD agent ? last post 2026-12-18 10:28 ALERT
- KV-PV-REBUILD agent ? last post 2026-12-18 10:26 DIED
- qwen_compute agent ? last post 2026-12-18 10:25 KIT-WAVE
- HOLD-OVERDUE agent ? last post 2026-12-18 10:25 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-18 10:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-18 10:15 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-18 10:15 STATE
- MERGE-QUEUE agent ? last post 2026-12-18 10:15 KNOWN-RED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-18 09:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-18 09:52 STATE
- S81-OVFSTOP-10 agent ? last post 2026-12-18 09:50 DIED
- AUTO-CLOSE agent ? last post 2026-12-18 09:49 RESULT
- FAM-RECORD-DRC-OUT agent ? last post 2026-12-18 09:48 DIED
- PLATEAU-ACT agent ? last post 2026-12-18 09:46 PLATEAU-ACT
- S81-DSDV-PREFLOOR agent ? last post 2026-12-18 09:24 DIED
- S81-LEAF-OVF agent ? last post 2026-12-18 09:07 DIED
- FLEET-OPS-R agent ? last post 2026-12-18 08:56 ALERT
- AUTO-CLEAN agent ? last post 2026-12-18 08:23 INFO

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-18 10:30 PST)
count_hourly (row 2026-12-18 10:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: running 8 · running (lint advisory) 4 (cbf_q00_s2, +3) · other flow error 3 (slw_su_c__cl19bb38ef, +2) · congestion 2 (cbn_q00__cl622f65d2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 56 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (180.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (180.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (180.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (180.6h) · owner QC-PLAN
- [ ] STALE.KV 51 (cores 0, types 51) · by owner: OPUS-FIX-KV-HGI-R6 22, KV-WAITBIND-R1 13, OPUS-FIX-KV-PV-R7 8, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (946.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (180.6h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (179.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (150.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (111.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (40.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3 commits / missing none
- TOOLS-LAG qwen_kvsys 2359 commits / missing none
- TOOLS-LAG s81 3 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-18 10:05 | tolera L12.80/112 units0 free329G | loved- L75.09/96 units18 free278G | outgoi L41.23/96 units19 free143G | renewe L159.38/96 units53 free1088G | civil- L18.03/96 units7 free58G | mighty L54.16/96 units15 free617G | exact- L94.43/96 units25 free2548G | helped L74.35/112 units13 free235G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (1 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,62 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    10:30:22 up 55 days,  6:10, 172 users,  load average: 15.87, 16.42, 15.10

## ot-run status
    ot-run status: localhost admits 631 GB (avail 863, reserve 0, fresh 0, peak 2.9) load 16/112 run 5 threads 58/112 root 76% scratch 351 GB
    epyc7 admits 143 GB (avail 290, reserve 0, fresh 0, peak 398.8) load 102/96 run 19 threads 358/96 root 54% scratch 554 GB
    epyc8 admits 624 GB (avail 768, reserve 0, fresh 0, peak 332.9) load 50/96 run 23 threads 216/96 root 67% scratch 130 GB
    epyc9 admits 68 GB (avail 178, reserve 0, fresh 0, peak 581.9) load 116/96 run 52 threads 552/96 root 68% scratch 1074 GB
    epyc10 admits 668 GB (avail 798, reserve 0, fresh 0, peak 200.7) load 35/96 run 6 threads 170/96 root 52% scratch 50 GB DRAINING (50 of 90 GB, new job dirs refu
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 33 GB (avail 205, reserve 0, fresh 0, peak 80.7) load 117/96 waiters 9:808 GB oldest 0.2 h run 33 threads 406/96 root 20% scratch 2532 GB
    intel3 admits 260 GB (avail 428, reserve 0, fresh 0, peak 186.5) load 73/112 run 15 threads 318/112 root 8% scratch 226 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 218 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-18 10:30:12 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-18 10:30:12 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/sle_su_l0__cl7a55c676 [owner QC-INT-R3]: full input hash 549aa7722bb2eda4ef62 equals the attempt that failed in the tool (rt sh
    2026-12-18 10:30:13 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/slw_su_l0__cl76fb247e [owner QC-INT-R3]: full input hash 8ff1de40f17171cd6297 equals the attempt that failed in the tool (rt sh
    2026-12-18 10:30:13 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/sle_su_l0__cl086d85ba [owner QC-INT-R3]: full input hash 419933747aecd27547ab equals the attempt that failed in the tool (rt sh
    2026-12-18 10:30:13 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/slw_su_l0__cl1a1c1f8f [owner QC-INT-R3]: full input hash ee7c065251f1e8e6e2f9 equals the attempt that failed in the tool (rt sh
    2026-12-18 10:30:13 PST AUTOPILOT: KIT-WAVE SKIP-SAME-INPUT qwen_compute/slw_su_l0__cl1e5219ea [owner QC-INT-R3]: full input hash 3ce05ac14cfcbd115c42 equals the attempt that failed in the tool (rt sh

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-18 09:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:24 PST DIED [S81-DSDV-PREFLOOR] ot-run oth-ubuntu-2044413-1797614692 on tolerant-swine: rc=12 after 19 s, ended 09:24:56, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-DSDV-PREFLOOR/c1x_t3.m11exoff.otrun.log, cmd: --mem 48 --threads 12 --hosts epyc14 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3. | class=SETUP cause=RESYNTH-GU
- 2026-12-18 09:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:30 PST SMELL [SMELL-WATCH -> SIGNED-DRC-SWEEP2; cc COORD] 1 kit-class(es): kv3_hg_v1 run [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 09:31 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_o11c/gen/kv3_pv_v3/vis_review/place-gp-1218-0930PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launche
- 2026-12-18 09:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:33 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-1700331-1797614159 on tolerant-swine: rc=1 after 1087 s, ended 09:33:58, log none, cmd: --hosts epyc14 --mem 96 --threads 48 --priority plan --plan-job bind --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/ot-build/qwen_com | class=NO-LOG cause=rc 1 after 1087 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./b_
- 2026-12-18 09:34 PST DIED [FAM-RECORD-DRC-OUT] ot-run oth-ubuntu-23687-1797610129 on renewed-glider: rc=1 after 5150 s, ended 17:34:34, log /srv/opentallas-scratch2/claude/FAM-RECORD-DRC-OUT/0c6ee24bef95/run.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/FAM-RECORD-DRC-OUT/0c6ee24bef95 -- env OT_HEAVY_STAGE=2 python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TR
- 2026-12-18 09:35 PST KNOWN-RED [MERGE-QUEUE -> KIT_RESUME] main 5c2d6f8f971 ('kit_resume: later-stage config variables and stage1_fast files no longer discard a good checkpoint (') made test(s) red: 1 new failure(s) (not failing on main bbb3f1b80b5; still failing on a serial rerun of the branch): tools/autopilot/test_resume_stage_local_1216.py::test_the_stale_entry_is_replaced_but_only_for_an_input_not_newer_than_i
- 2026-12-18 09:38 PST DIED [FAM-RECORD-DRC-OUT] ot-run oth-ubuntu-3288031-1797615282 on renewed-glider: rc=1 after 207 s, ended 17:38:04, log /srv/opentallas-scratch2/claude/FAM-RECORD-DRC-OUT/22342baf8789/run.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/FAM-RECORD-DRC-OUT/22342baf8789 -- env OT_HEAVY_STAGE=2 python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-18 09:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:45 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p11/gen__s2r1/kv3_pv_v6 (epyc7 oth-ubuntu-2510053-1797565445 5_2_route, job 14.0 h): drt_violations best 1499 vs 1527 before window: < 2 % in 6 h; drt_violations best 1499 last 1917 rows 25 | before-window best 1527, window best 1499. Not cancelled (lane-own kit, COORD 11-22
- 2026-12-18 09:46 PST PLATEAU-ACT [PLATEAU-ACT -> KV-PV-REBUILD; cc COORD] CANCEL-ELIGIBLE: 1 kit(s): kv3_pv_v6 epyc7 oth-ubuntu-2510053-1797565445: DRT DEAD (1917 violations, best fell 1.8 % (< 5 %) over the last 10 iterations (5.0 h)), job 14.0 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scratch2/claude/KV-
- 2026-12-18 09:46 PST RENDER [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/kv512_t1_m11/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1218-0945PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable
- 2026-12-18 09:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 124 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'NO-DATA': 37, 'YOUNG': 43, 'KEEP': 21, 'PROGRESS': 11, 'PAUSED': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 09:45 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p11/gen__s2r1/kv3_pv_v6 (epyc7 oth-ubuntu-2510053-1797565445 5_2_route, job 14.0 h): drt_violations best 1499 vs 1527 before window: < 2 % in 6 h; drt_violations best 1499 last 1917 rows 25 | before-window best 1527, window best 1499. Not cancelled (lane-own kit, COORD 11-22
- 2026-12-18 09:48 PST DIED [FAM-RECORD-DRC-OUT] ot-run oth-ubuntu-3716473-1797615826 on renewed-glider: rc=1 after 276 s, ended 17:48:17, log /srv/opentallas-scratch2/claude/FAM-RECORD-DRC-OUT/c191ce94c328/run.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/FAM-RECORD-DRC-OUT/c191ce94c328 -- env OT_HEAVY_STAGE=2 python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-18 09:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:49 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_pc_v1__cl7f648944__r8f64f1de3: FAILED: clock: RESTORE: no gain: margin -629.69 -> -375.62, failing ends 5440 -> 5983; pads: RESTORE: no gain: margin -629.69 -> -1663.03, failing ends 5440 -> 3892; setup: RESTORE: no gain: margin -629.69 -> -629.76, failing ends 5440 -> 5445 (3801 setup ends, 1639 internal hold ends still open) | timed fro
- 2026-12-18 09:50 PST DIED [S81-OVFSTOP-10] ot-run otrun-tolerant-swine-2152703 on tolerant-swine: rc=78 after 4 s, ended 09:50:37, log none, cmd: --check --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae | class=NOT-RUN cause=NOT-RUN every requested host is held (epyc13: HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (CO
- 2026-12-18 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 09:52 PST: 116 running jobs, PROGRESSING 98, PLATEAU 1, SLOW 5, NO-PROGRESS 9, PAUSED 3 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 09:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 09:59 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-3222900-1797616734 on mighty-parakeet: rc=1 after 68 s, ended 17:59:58, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sta_ho/sta_cland_w515_s_s10/so.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sta_ho/sta_cland_w515_s_s10 -- env OT_LANE=SIGN-QC | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log
- 2026-12-18 10:00 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2ne PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2ne_o11c/gen/kv3_pv_v2ne/vis_review/place-gp-1218-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-l
- 2026-12-18 10:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 130 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 58, 'NO-DATA': 27, 'KEEP': 23, 'PROGRESS': 11, 'PAUSED': 3}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 10:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:15 PST KNOWN-RED [MERGE-QUEUE -> Bojie Li] main 78581ab14ce ('GRT knobs: one allowlist (tools/fleet/grt_env_pass.py) for ot-run and the kit drivers; run_kit.sh pa') made test(s) red: 1 new failure(s) (not failing on main e9eb96d8709; still failing on a serial rerun of the branch): tools/die_plan/test_gen_phys_tee_status.py::test_every_tee_reads_a_message_producer. Not blocking anyone; fix on main (ot-
- 2026-12-18 10:15 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3n PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v3n/work/gen/kv3_pv_v3n/vis_review/place-gp-1218-1015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-18 10:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 135 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 29, 'KEEP': 22, 'PROGRESS': 12, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-18 10:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-17T18:09:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 10:24 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3754473 on tolerant-swine: rc=78 after 0 s, ended 10:23:43, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v2e_1218101158/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude | class
- 2026-12-18 10:24 PST DIED [KV-PV-REBUILD] ot-run otrun-tolerant-swine-3754529 on tolerant-swine: rc=78 after 0 s, ended 10:23:43, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v4n_1218101300/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_m9pair --hosts epyc13 --stage /srv/opentallas-scratch2/claude | class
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

