# COORD snapshot 2026-12-18 14:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8f516f6d4f08
- 2026-12-17 11:27 PST MERGED [MERGE-QUEUE -> CLK-TRIM-ROLLBACK] claude/clk-trim-rollback-1217@cb7d476df37 -> main 244dd0f0c39 -> 76993a5fedb, no-ff merge, tags flow-20261210-eg-*. Gate: remote gate record from renewed-glider 2026-12-17 19:27 UTC on main 244dd0f0c39: 1 test file(s) pass (+2 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm_arch_cores) (4 failure(s) also fail on main: baseline); te
- 2026-12-17 11:42 PST MERGED [MERGE-QUEUE -> NOPROG-RESUME] claude/noprog-resume-1217@b6d60cbf05f -> main 76993a5fedb -> 57e5d0eb1f3, no-ff merge, tags flow-20261210-eh-*. Gate: remote gate record from renewed-glider 2026-12-17 19:42 UTC on main 76993a5fedb: 31 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/qwen_kvsys/plan_of_record) (2 failure(s) also fail on main: baseline); tests: test_drt_
- 2026-12-17 11:43 PST MERGED [MERGE-QUEUE -> TREE-RESTORE-OVERLAY] claude/tree-restore-overlay-1217@5130c07b8d2 -> main 57e5d0eb1f3 -> 436f8c48328, no-ff merge, tags flow-20261210-ei-*. Gate: remote gate record from renewed-glider 2026-12-17 19:40 UTC on main 76993a5fedb: 3 test file(s) pass; tests: test_tree_verify.py test_tree_verify_admission.py test_tree_verify_overlay.py. Lane TREE-RESTORE-OVERLAY.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 16 live
- KV-PV-REBUILD agent ? last post 2026-12-18 14:14 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-18 14:13 STATUS
- SMELL-WATCH agent ? last post 2026-12-18 14:00 SMELL
- NOPROG-FIX-1115 agent ? last post 2026-12-18 13:52 STATE
- KV-HUBC agent ? last post 2026-12-18 13:34 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-18 13:30 STATE
- S81-SVC-OWNER agent ? last post 2026-12-18 13:29 DIED
- CBC-RULES-1119 agent ? last post 2026-12-18 13:17 HOURLY
- AUTO-CLEAN agent ? last post 2026-12-18 12:53 INFO
- hub-git-sync agent ? last post 2026-12-18 12:49 FLEET
- qwen_compute agent ? last post 2026-12-18 12:27 KIT-WAVE
- VIEW-CANARY agent ? last post 2026-12-18 12:18 ALERT
- KIT-WAVE agent ? last post 2026-12-18 12:13 WAIT-STATE
- AUTO-CLOSE agent ? last post 2026-12-18 12:02 RESULT
- AUTOPILOT agent ? last post 2026-12-18 11:50 NEEDS-ACTION
- FLEET-FIX agent ? last post 2026-12-18 11:20 HELD-HOSTS-WRITER

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-18 14:15 PST)
count_hourly (row 2026-12-18 14:05): signed any plan 641 | current plan 504 | deferred re-sign 16 (head 1, kv 2, qc 8, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 8 (sle_su_l0__cl086d85ba, +7) · running 5 · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (184.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (184.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (184.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (184.4h) · owner QC-PLAN
- [ ] STALE.KV 59 (cores 0, types 59) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (949.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (184.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (183h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (154.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (115.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (44.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2 commits / missing none
- TOOLS-LAG qwen_kvsys 2378 commits / missing none
- TOOLS-LAG s81 2 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 119 taps in 1 types, 0 over 1650 sinks; insertion max 343 ps (p50 270, p90 281), skew max 56 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 10906 taps in 127 types, 139 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 73 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-18 14:05 | tolera L64.83/112 units0 free448G | loved- L82.70/96 units17 free2567G | outgoi L31.20/96 units21 free55G | renewe L122.18/96 units41 free1011G | civil- L71.75/96 units17 free158G | mighty L93.70/96 units20 free494G | exact- L62.65/96 units18 free2418G | helped L37.58/112 units13 free168G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (1 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,66 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  337G  108G  76% /
    14:15:18 up 55 days,  9:55, 207 users,  load average: 58.57, 59.95, 59.78

## ot-run status
    ot-run status: localhost admits 346 GB (avail 673, reserve 0, fresh 0, peak 123.1) load 59/112 run 13 threads 144/112 root 76% scratch 641 GB
    epyc7 admits 188 GB (avail 339, reserve 0, fresh 0, peak 565.9) load 75/96 run 16 threads 354/96 root 55% scratch 2572 GB
    epyc8 admits 579 GB (avail 723, reserve 0, fresh 0, peak 345.1) load 21/96 run 21 threads 212/96 root 67% scratch 51 GB DRAINING (51 of 90 GB, new job dirs refu
    epyc9 admits 194 GB (avail 373, reserve 0, fresh 0, peak 113.1) load 106/96 run 42 threads 484/96 root 68% scratch 1009 GB
    epyc10 admits 299 GB (avail 535, reserve 0, fresh 0, peak 462.2) load 64/96 run 19 threads 204/96 root 53% scratch 157 GB
    epyc13 admits 293 GB (avail 419, reserve 0, fresh 0, peak 163.7) load 85/96 run 20 threads 300/96 root 38% scratch 492 GB
    epyc14 admits 189 GB (avail 365, reserve 0, fresh 0, peak 332.6) load 61/96 run 20 threads 368/96 root 20% scratch 2395 GB
    intel3 admits 386 GB (avail 554, reserve 0, fresh 0, peak 320.6) load 34/112 run 15 threads 420/112 root 8% scratch 166 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 94 min S81-SVC-OWNER /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_hi_dsdv_s
    ot-run status: BLOCKED 93 min S81-SVC-OWNER /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsdv_s
    ot-run status: BLOCKED 91 min S81-SVC-OWNER /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC-OWNER/svc_lo_dsdv_s
    ot-run status: BLOCKED 27 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r
    ot-run status: BLOCKED 23 min RELAUNCH-ALL-M9 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/RELAUNCH-ALL-M9/col_h10_r

## KIT-WAVE (autopilot log, last 6)
    2026-12-18 14:11:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 2 commits / missing none
    2026-12-18 14:11:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2 commits / missing none
    2026-12-18 14:12:48 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-18 14:12:48 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 79.6s (after 25 launch(es))
    2026-12-18 14:12:49 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-18 14:12:57 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 184.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 184.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-18 12:31 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3542504-1797617226 on mighty-parakeet: rc=1 after 8658 s, ended 20:31:18, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r81da466fe/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r81da466fe -- python3 -I /sr | class=TOOL-TRACEBACK cause=no cause line | ev
- 2026-12-18 12:31 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:31:23-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:31 PST RENDER [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 1 checkpoint render(s) started: kv3_pv_v4e PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v4e/work/gen/kv3_pv_v4e/vis_review/place-gp-1218-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self
- 2026-12-18 12:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t6 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-SVC-OWNER/gplplain/t6_ov030/gen/svc_lo_dsdv_svc_rs__t6/vis_review/place-gp-1218-1230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). L
- 2026-12-18 12:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 146 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 2, 'YOUNG': 68, 'NO-DATA': 37, 'KEEP': 15, 'PROGRESS': 17, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 12:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:31:23-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:31:23-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:31:23-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2058183-1797621587 on civil-redfish: rc=1 after 5089 s, ended 20:44:33, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r838481cd7/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_hg_v1p3__r838481cd7 -- python3 -I /srv | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-18 12:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:45 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] 2 kit-class(es): kv3_pv_v7e drc_after [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet | kv3_pv_v3ne drc_t96 [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsigna
- 2026-12-18 12:46 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t7 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t7_m11/gen/dsdv_slice_c1x_C__t7/smell_review/4_1_cts-1218-1245PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-18 12:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 139 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 2, 'YOUNG': 63, 'NO-DATA': 36, 'KEEP': 15, 'PROGRESS': 15, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [N
- 2026-12-18 12:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:49 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 398 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: lanes/ALERTS-DISK.txt (writers: lanes/ALERTS-DISK.txt[mtime 12:45:07]). The autopilot reads a stale coord checkout until it clears.
- 2026-12-18 12:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 12:52 PST: 134 running jobs, PROGRESSING 118, PLATEAU 1, SLOW 4, NO-PROGRESS 10, PAUSED 1 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 12:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 12:53 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 4 GB, top writers 4 h: flow-canary 19 GB, AUTO-CLOSE 18 GB, SIGN-QC-HEAD-R2 6 GB, S81-LEAF-OVF 6 GB, S81-SVC-OWNER 5 GB | epyc7 freed 5 GB, top writers 4 h: KV-PV-REBUILD 21 GB, MERGED-DRC 14 GB, QC-DRC-REPAIR2 11 GB, flow-canary 9 GB, kw43-wave-1109 8 GB | epyc8 freed 17 GB, top writers 4 h: kw43-wave-1109n 24 GB, CODEX-S81-SIGN-
- 2026-12-18 12:56 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3032571-1797625891 on loved-redfish: rc=1 after 1519 s, ended 20:56:46, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P16_c5_v2ne_padram/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P16_c5_v2ne_padram --hosts epyc7 -- bash -c export | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: E
- 2026-12-18 12:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 13:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t5_att 3_5_place_dp [SILENT] epyc8: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 88 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancel
- 2026-12-18 13:01 PST SMELL [SMELL-WATCH -> KV-PV-STRAP; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v4e PLACE-GP: WNS -711.4 ps, TNS -122127, 258 endpoints < -150; epyc9:/srv/opentallas-scratch2/claude/KV-PV-STRAP/halo_kv3_pv_v4e/work/gen/kv3_pv_v4e/vis_review/place-gp-1218-1230PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-18 13:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 141 containers {'NO-PROGRESS': 7, 'GRT-LABEL': 3, 'YOUNG': 63, 'NO-DATA': 36, 'KEEP': 15, 'PROGRESS': 16, 'PAUSED': 1}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [
- 2026-12-18 13:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 13:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 13:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 13:15 PST SMELL [SMELL-WATCH -> S81-DSDV-OUTLINE; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t4 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-OUTLINE/arm_xout_m11/gen/dsdv_slice_c1x_C__t4/smell_review/4_1_cts-1218-1315PST (rendering) | dsdv_slice_c1x_C__t4 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81
- 2026-12-18 13:16 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 2 kit-class(es): dsdv_slice_c3x_C__t1 4_1_cts [SILENT] epyc9: log silent 1.2 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/c3x_t1_m11/gen/dsdv_slice_c3x_C__t1/smell_review/4_1_cts-1218-1315PST (rendering) | dsdv_slice_lepe_mu_C__t1 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2
- 2026-12-18 13:16 PST RENDER [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t1 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/ae_t1_arm/gen/dsdv_slice_c1x_C__t1/vis_review/place-gp-1218-1315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-18 13:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 140 containers {'NO-PROGRESS': 5, 'GRT-LABEL': 3, 'YOUNG': 60, 'NO-DATA': 40, 'KEEP': 14, 'PROGRESS': 18}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-18 13:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 13:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T12:44:36-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 45, real>0 101 ['sta_cl
- 2026-12-18 13:20 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3493056-1797626831 on civil-redfish: rc=1 after 2006 s, ended 21:20:32, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl254f2e73__r8b421e514/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc__cl254f2e73__r8b421e514 -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-18 13:20 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-2027489-1797628833 on civil-redfish: rc=1 after 4 s, ended 21:20:35, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/grow/g4.otrun.log, cmd: --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/grow -- bash gbind2.sh svc_hi_dsdv_svc_rs__t4_att g4 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4.otrun.log: gbind2.sh: line 8
- 2026-12-18 13:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:23:22-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:29 PST DIED [S81-SVC-OWNER] ot-run oth-ubuntu-2065050-1797628870 on civil-redfish: rc=1 after 485 s, ended 21:29:13, log /srv/opentallas-scratch2/claude/S81-SVC-OWNER/grow/g4.otrun.log, cmd: --mem 96 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-SVC-OWNER/grow -- bash gbind2.sh svc_hi_dsdv_svc_rs__t4_att g4 | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4.otrun.log: File
- 2026-12-18 13:30 PST SMELL [SMELL-WATCH -> KV-INT-R3, KV-OWN-HUB-R2, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_hub_Wi 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1218055538/gen/kv3_hub_Wi/smell_review/4_1_cts-1218-1330PST (rendering). Early trigger (OWNER 04
- 2026-12-18 13:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 6 flagged of 133 containers {'NO-PROGRESS': 4, 'GRT-LABEL': 2, 'YOUNG': 62, 'NO-DATA': 36, 'KEEP': 14, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t3 4_1_cts [NO-PROGRESS: n
- 2026-12-18 13:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:34 PST DIED [KV-HUBC] ot-run oth-ubuntu-1452116-1797603177 on loved-redfish: rc=21 after 26506 s, ended 21:34:37 env=wave+3, log /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_C_1216182640/gen/kv3_hub_C.stage1_resume.log, cmd: --mem 64 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/
- 2026-12-18 13:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:45 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t8 4_1_cts [CTS] epyc9: CTS stage 2.2 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t8_m11/gen/dsdv_slice_c1x_C__t8/smell_review/4_1_cts-1218-1345PST (rendering) | dsdv_slice_c3x_C__t1 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/S81-
- 2026-12-18 13:46 PST SMELL [SMELL-WATCH -> SIGNED-DRC-SWEEP2; cc COORD] 1 kit-class(es): kv3_hg_v1p4 run [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-18 13:46 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): t6_ov025 3_5_place_dp [SILENT] intel2: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 120 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-18 13:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-18 13:52 PST: 124 running jobs, PROGRESSING 110, PLATEAU 1, SLOW 5, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-18 13:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:58 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2044425-1797628849 on civil-redfish: rc=1 after 2290 s, ended 21:58:55, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc_v1__cl23f6a148/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/kv3_pc_v1__cl23f6a148 -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log
- 2026-12-18 13:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:26:44-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 13:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:58:57-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:00 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1913902-1797630592 on loved-redfish: rc=2 after 637 s, ended 22:00:25, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft2/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft2 --hosts epyc7 -- bash -c expo | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: L
- 2026-12-18 14:00 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-SVC-OWNER, COORD; cc S81-INT-R3] 1 kit-class(es): t6_ov030 3_5_place_dp [SILENT] intel2: log silent 1.2 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/S81-SVC-OWNER/gplplain/t6_ov030/gen/svc_lo_dsdv_svc_rs__t6/smell_review/3_5_place_dp-1218-1400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix 
- 2026-12-18 14:01 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2385844-1797631285 on loved-redfish: rc=2 after 27 s, ended 22:01:47, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft3/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft3 --hosts epyc7 -- bash -c expo | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./elab.log: 
- 2026-12-18 14:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:58:57-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:58:57-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-18T13:58:57-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 164, done 170, real 0 48, real>0 98 ['sta_cla
- 2026-12-18 14:14 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2414191-1797631326 on loved-redfish: rc=1 after 718 s, ended 22:14:02, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft3/ot-run.log, cmd: --mem 320 --threads 32 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_P17_c5_v3split/soft3 --hosts epyc7 -- bash -c expo | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.l

