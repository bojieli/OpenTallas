# COORD snapshot 2026-12-23 00:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c2956ecde282

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 9 live
- QC-START agent ? last post 2026-12-23 00:13 DIED
- FLEET-FIX agent ? last post 2026-12-23 00:12 KEEP-SWEEP
- S81-START-PROVIDER agent ? last post 2026-12-23 00:11 DIED
- M11-SVC-HI agent ? last post 2026-12-23 00:07 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 00:07 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-23 00:04 DIED
- SMELL-WATCH agent ? last post 2026-12-23 00:01 SMELL
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 00:01 STATUS
- NOPROG-WATCHDOG agent ? last post 2026-12-23 00:00 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 00:15 PST)
count_hourly (row 2026-12-23 00:05): signed any plan 643 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 122 (kv 17, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: none
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 65 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (290.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (290.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (290.4h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1055.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (290.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (289h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (260.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (150.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2720 commits / missing none
- TOOLS-LAG qwen_kvsys 3264 commits / missing none
- TOOLS-LAG s81 3264 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 00:05 | tolera L9.79/112 units0 free310G | loved- L82.33/96 units35 free133G | outgoi L3.85/96 units7 free37G | renewe L152.62/96 units54 free48G | civil- L156.10/96 units30 free48G | mighty L23.22/96 units8 free13G | exact- L34.39/96 units17 free23G | helped L76.14/112 units31 free42G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  356G   89G  81% /
    00:15:19 up 59 days, 19:55, 197 users,  load average: 49.41, 30.22, 20.04

## ot-run status
    ot-run status: localhost admits 680 GB (avail 810, reserve 0, fresh 0, peak 112.8) load 49/112 run 13 threads 67/112 root 81% scratch 287 GB
    epyc7 admits 7 GB (avail 85, reserve 0, fresh 0, peak 129) load 88/96 waiters 7:250 GB oldest 0.1 h run 32 threads 316/96 root 41% scratch 114 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 36 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 46 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 44 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 11 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 42 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 REFUSED (scratch disk /srv/opentallas-scratch has 41 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 481 min QC-REBUILD /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_
    ot-run status: BLOCKED 268 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 00:09 --disk 20 GB (default); epyc8: scratch disk /srv/opent

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 00:13:05 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 00:13:05 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 00:13:33 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3264 commits / missing none
    2026-12-23 00:13:33 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3264 commits / missing none
    2026-12-23 00:13:33 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 5 commits / missing none
    2026-12-23 00:13:33 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 2720 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 23:12 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3469843-1798009916 on civil-redfish: rc=3 after 11 s, ended 07:12:02, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 24 --threads 8 -- python3 -I /srv/ope | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks.log: KIT
- 2026-12-22 23:12 PST DIED [QC-START] ot-run oth-ubuntu-479399-1798009486 on loved-redfish: rc=1 after 441 s, ended 07:12:02, log /srv/opentallas-scratch2/claude/QC-START/logs/gen9.log, cmd: --mem 24 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-START -- bash -c python3 -s bin/qc_start_inputs.py gen /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/gen9.log: ModuleNotFoundError: No m
- 2026-12-22 23:12 PST DIED [QC-DRC-CLASS] ot-run otrun-civil-redfish-3470782 on civil-redfish: rc=78 after 3 s, ended 07:12:06, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 23:12 PST DIED [SIGN-S81] ot-run oth-ubuntu-2879061-1798009073 on civil-redfish: rc=1 after 906 s, ended 07:12:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l5/so_U/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l5 --threads 8 --mem 30 -- python3 -I /srv/opentallas-scratch3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_U/drc_truth.log
- 2026-12-22 23:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3495348-1798009974 on civil-redfish: rc=3 after 15 s, ended 07:13:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 24 --threads 8 -- python3 -I /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITL
- 2026-12-22 23:13 PST DIED [QC-DRC-CLASS] ot-run otrun-civil-redfish-3499352 on civil-redfish: rc=78 after 4 s, ended 07:13:09, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 23:13 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3506005-1798009995 on civil-redfish: rc=1 after 35 s, ended 07:13:47, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pv3d7bec84__r2/wl.otrun, cmd: --mem 24 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v2__pva66d0f22__pv3d7bec84__r2 -- /srv/opent | class=NO-PATTERN cause=ot-run: ADVISORY ep
- 2026-12-22 23:15 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 58 timing-driven passes (> 8); render host-unfit: /srv/opentallas-scratch2 has 107 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-22 23:16 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2676026-1798010205 on renewed-glider: rc=1 after 7 s, ended 07:16:48, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS python3 -I /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: ModuleNo
- 2026-12-22 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 23:17 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2655922-1798010155 on renewed-glider: rc=1 after 98 s, ended 07:17:29, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/par7.ot.log, cmd: --mem 30 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./par7.ot.log: ot-heavy: admit
- 2026-12-22 23:17 PST DIED [SIGN-S81] ot-run oth-ubuntu-954841-1798010254 on loved-redfish: rc=3 after 1238 s, ended 07:17:41, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsfd_su_t_rxsb/r1/rb/check.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/dsfd_su_t_rxsb --mem 22 --threads 8 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/rb/check.log:
- 2026-12-22 23:21 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-541891-1798009588 on loved-redfish: rc=1 after 939 s, ended 07:21:55, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5v/g0sq/check.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 48 --threads 4 -- p | class=DESIGN-FAIL cause=G0 FAIL: 373 errors, 0 pending-view, 48852
- 2026-12-22 23:22 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-3072609-1798007767 on loved-redfish: rc=139 after 2788 s, ended 07:22:32, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574911/a911s9b/otrun.log, cmd: --mem 80 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574911/a911s9b -- /srv/opentallas-scratch2/claude | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./
- 2026-12-22 23:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 5b5af8a26b29 != hub 477b07f781f5 ; epyc8: rt/current bb81a01d70a8 != hub 477b07f781f5. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 23:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 5b5af8a26b29 != hub 27d31ef83c8f ; epyc8: rt/current bb81a01d70a8 != hub 27d31ef83c8f ; intel3: rt/current 1c07306b5723 != hub 27d31ef83c8f
- 2026-12-22 23:24 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-2884826 on renewed-glider: rc=78 after 5 s, ended 07:24:52, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg/pgconn.py
- 2026-12-22 23:27 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2711934-1798010323 on renewed-glider: rc=1 after 534 s, ended 07:27:33, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/coll_n --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS python3 -I /srv | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./base.drc.log:
- 2026-12-22 23:27 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3701271-1798010412 on civil-redfish: rc=1 after 454 s, ended 07:27:41, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551/ratio/ff.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551 --mem 30 --threads 4 -- docker run --rm -v /srv/openta | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ratio/ff.log
- 2026-12-22 23:27 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3701313-1798010412 on civil-redfish: rc=1 after 469 s, ended 07:27:56, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551/ratio/tt.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbx_q10__cl89936551 --mem 30 --threads 4 -- docker run --rm -v /srv/openta | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ratio/tt.log
- 2026-12-22 23:29 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2972567-1798010926 on renewed-glider: rc=1 after 34 s, ended 07:29:14, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/probe.ot.log, cmd: --mem 30 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./probe.ot.log: ot-run: DRAIN:
- 2026-12-22 23:30 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_iq_C__t1 stage1 [SILENT] epyc14: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 15 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsign
- 2026-12-22 23:32 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3559630-1798010090 on civil-redfish: rc=1 after 1085 s, ended 07:32:50, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl/ks_so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/qfd_dv_s5_sc2_leaf_dn0/ctl --mem 64 --threads 16 -- env OT_AUTO_EXPORT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks_so.
- 2026-12-22 23:33 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3061376-1798011090 on renewed-glider: rc=1 after 102 s, ended 07:33:06, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/sig67.ot.log, cmd: --mem 30 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sig67.ot.log: ot-heavy: ad
- 2026-12-22 23:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T22:21:51-08:00; HEAD: to-run 27, done 29, real 0 22, real>0 5 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l
- 2026-12-22 23:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2727586-1798010355 on renewed-glider: rc=2 after 915 s, ended 07:34:21, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERR
- 2026-12-22 23:36 PST STATE [QC-RESET-PINS -> COORD; cc PR-REVIEW-2 (reviewing #800), DIE-QC2, QC-START] 2026-12-23 07:45 PST
- 2026-12-22 23:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current 5b5af8a26b29 != hub c3760c3e0fba ; epyc8: rt/current bb81a01d70a8 != hub c3760c3e0fba. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 23:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 5b5af8a26b29 != hub 477b07f781f5 ; epyc8: rt/current bb81a01d70a8 != hub 477b07f781f5
- 2026-12-22 23:38 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3833992-1798010636 on civil-redfish: rc=1 after 867 s, ended 07:38:12, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8g/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8g -- sg ubuntu -c env PYTHON | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: 
- 2026-12-22 23:38 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4039 min, rt/current 28a6e00826bc: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 23:41 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (451): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-11327
- 2026-12-22 23:43 PST STATE [QC-RESET-PINS -> COORD; cc PR-REVIEW-2, DIE-QC2, FLEET-FIX] 2026-12-23 08:40 PST
- 2026-12-22 23:44 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1836300-1798008739 on renewed-glider: rc=2 after 3718 s, ended 07:44:05, log /srv/opentallas-scratch2/claude/QC-REBUILD/fwr_kit/grt9.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fwr_kit/kit2/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 64 --threads 8 -- bash / | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: make: *** [Makefile:6
- 2026-12-22 23:45 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-1931317-1798011893 on loved-redfish: rc=1 after 16 s, ended 07:45:04, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach/solve_r300.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach -- env TOOLS=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sol
- 2026-12-22 23:45 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): dbsafe check [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 23:46 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-3346414 on renewed-glider: rc=1 after 72 s, ended 07:45:59, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=NO-LOG cause=rc 1 after 72 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 23:46 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-3326396 on renewed-glider: rc=1 after 117 s, ended 07:45:59, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=NO-LOG cause=rc 1 after 117 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 23:46 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-3321382 on renewed-glider: rc=1 after 126 s, ended 07:45:59, log none, cmd: --mem 24 --threads 1 --disk 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/pg -- docker run --rm --network none --memor | class=NO-LOG cause=rc 1 after 126 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 23:50 PST DIED [PR-REVIEW-3] ot-run oth-ubuntu-2117438-1798012223 on loved-redfish: rc=1 after 7 s, ended 07:50:26, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-3 -- bash /srv/opentallas-scratch2/claude/PR-REVIEW-3/run | class=SETUP cause=died after 7 s with no log: the command failed at start (rc 1)
- 2026-12-22 23:50 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3463470-1798012219 on renewed-glider: rc=1 after 35 s, ended 07:50:46, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an/trk.ot.log, cmd: --mem 20 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/xrt3an -- bash /srv/opentallas-scratch2/claude/S81-DS | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./trk.ot.log: ot-run: DRAIN: epy
- 2026-12-22 23:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (4 new): epyc10: rt/current cc48b441ab2d != hub 60c17a3f4413 ; epyc14: rt/current 5b5af8a26b29 != hub 60c17a3f4413 ; epyc8: rt/current bb81a01d70a8 != hub 60c17a3f4413 ; intel3: rt/current c3760c3e0fba != hub 60c17a3f4413. Any live fix must land as a branch + COORD APPROVED; the merge queue lan
- 2026-12-22 23:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current 5b5af8a26b29 != hub c3760c3e0fba ; epyc8: rt/current bb81a01d70a8 != hub c3760c3e0fba
- 2026-12-22 23:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 23:52 PST: 125 running jobs, PROGRESSING 117, PLATEAU 0, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 23:57 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3523728 on renewed-glider: rc=78 after 247 s, ended 07:57:20, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scra
- 2026-12-22 23:57 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-3307411 on renewed-glider: rc=78 after 854 s, ended 07:57:27, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t9 -- sg ubuntu -c env PYTHONDO | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch dis
- 2026-12-22 23:59 PST DIED [PHY-BRIDGE] ot-run otrun-ubuntu-2100015 on ubuntu: rc=78 after 2 s, ended 23:59:21, log /tmp/claude-1000/phyb/k5.out, cmd: --mem 44 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/PHY-BRIDGE/kit/k5 -- bash /srv/opentallas-scratch3/claud | class=SSH-DROP cause=NOT-RUN HELD (LAYER-DEFAULT 12-17: HOLD-UNREADABLE): a routing build whose kit config.mk cannot be read 
- 2026-12-22 23:59 PST DIED [DIE-KV] ot-run oth-ubuntu-2938115-1798010839 on renewed-glider: rc=1 after 3803 s, ended 07:59:57, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12m.run, cmd: --hosts epyc9 --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x/jobs/c12m -- bash /srv/opentallas-scratch2/claude/DIE | class=DESIGN-FAIL cause=ot-run: BLOCKED 30 min: --disk 20 GB (default); no refus
- 2026-12-23 00:00 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): lepw_D sdc_lint [SILENT] epyc10: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 56 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ov
- 2026-12-23 00:01 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 5_1_grt [GRT] epyc9: overflow 2743 at iteration 10 (> 1000 at iteration >= 10); render render-skipped: MemAvailable 148 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-23 00:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 132 containers {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 1, 'GRT-LABEL': 2, 'YOUNG': 81, 'NO-DATA': 38, 'KEEP': 5, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: intel3 kvhubc-hold-hubc-pt-i3 bind [NO-PROGRESS: no new non-iteration log line for 13.3 h (cpu idle: hung)] REPORT-ONLY: lane-own kit (K; epyc13 kv3_pv_v1n 5_1_grt 
- 2026-12-23 00:01 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T22:21:51-08:00; HEAD: to-run 27, done 29, real 0 22, real>0 5 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 57, real>0 91 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l
- 2026-12-23 00:03 PST DIED [S81-DSDV-DEAD] ot-run otrun-civil-redfish-686811 on civil-redfish: rc=78 after 5 s, ended 08:03:35, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t9 -- sg ubuntu -c env PYTHOND | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk /s
- 2026-12-23 00:04 PST DIED [S81-DSDV-DEAD] ot-run otrun-civil-redfish-540390 on civil-redfish: rc=78 after 370 s, ended 08:04:00, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t3 -- sg ubuntu -c env PYTHOND | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc10: scratch disk 
- 2026-12-23 00:07 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3775291 on renewed-glider: rc=78 after 6 s, ended 08:07:26, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5st_t6rs -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratc
- 2026-12-23 00:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (8 new): epyc10 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc10: rt/current cc48b441ab2d != hub 3d792fa702db ; epyc8 /home/ubuntu/.local/bin/ot-run differs from main tools/fleet/ot-run (live-only copy) ; epyc8: rt/current bb81a01d70a8 != hub 3d792fa
- 2026-12-23 00:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current cc48b441ab2d != hub 60c17a3f4413 ; epyc14: rt/current 5b5af8a26b29 != hub 60c17a3f4413 ; epyc8: rt/current bb81a01d70a8 != hub 60c17a3f4413 ; intel3: rt/current c3760c3e0fba != hub 60c17a3f4413
- 2026-12-23 00:11 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-1986337-1798011993 on loved-redfish: rc=1 after 1524 s, ended 08:11:54, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach/solve_r300.otrun.log, cmd: --mem 4 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/a5e_run_reach -- env TOOLS=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./s
- 2026-12-23 00:12 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (473): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1078954-1798010425 oth-ubuntu-1079388-1797958039 oth-ubuntu-1097739-1798007896 oth-ubuntu-1103256-1798007902 oth-ubuntu-1124756-1797922753 oth-ubuntu-11327
- 2026-12-23 00:13 PST DIED [QC-START] ot-run oth-ubuntu-3924624-1798013559 on tolerant-swine: rc=1 after 25 s, ended 00:13:02, log /srv/opentallas-scratch2/claude/QC-START/logs_cls3_intel2.log, cmd: --mem 120 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-START/ -- bash bin/cls_sta3.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs_cls3_intel2.log: ot-heavy: admitted on tolerant-swine as oth-ub

