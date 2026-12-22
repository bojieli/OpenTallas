# COORD snapshot 2026-12-22 11:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 48c7ee436e21

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- SIGN-QC-SLW agent ? last post 2026-12-22 11:14 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 11:14 DIED
- DIE-KV agent ? last post 2026-12-22 11:13 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 11:13 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 11:13 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 11:12 DIED
- DIE-QC2 agent ? last post 2026-12-22 11:11 DIED
- QC-START agent ? last post 2026-12-22 11:11 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-22 11:11 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 11:10 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-22 11:06 ALERT
- DIE-HEAD agent ? last post 2026-12-22 11:06 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 11:05 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 11:05 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 11:04 DIED
- SIGN-S81 agent ? last post 2026-12-22 11:02 DIED
- PR-REVIEW-3 agent ? last post 2026-12-22 11:02 FOLLOW-UPS
- SMELL-WATCH agent ? last post 2026-12-22 11:01 SMELL
- PHY-BRIDGE agent ? last post 2026-12-22 10:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 10:52 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-22 10:51 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 10:45 STATE
- FLEET-FIX agent ? last post 2026-12-22 10:45 KEEP-SWEEP
- PIN-GAP agent ? last post 2026-12-22 10:45 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 10:42 STATUS
- M11-SVC-HI agent ? last post 2026-12-22 10:37 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 10:37 STATE
- QC-DRC-CLASS agent ? last post 2026-12-22 10:30 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 10:17 HOURLY
- DIE-HEAD-PIPE agent ? last post 2026-12-22 10:15 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 10:15 ALARM
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 10:06 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED
- QC-REBUILD agent ? last post 2026-12-22 08:56 STATUS
- S81-OUTLINE-FIT agent ? last post 2026-12-22 08:38 HOURLY
- SIGN-HEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 08:33 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 08:28 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 11:15 PST)
count_hourly (row 2026-12-22 11:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (277.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.4h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 0, types 57) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1042.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (276h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (247.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (208.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2423 commits / missing none
- TOOLS-LAG qwen_kvsys 7 commits / missing none
- TOOLS-LAG s81 2967 commits / missing none
- TOOLS-LAG s81_head 7 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 11:05 | tolera L17.26/112 units0 free280G | loved- L163.84/96 units39 free1043G | outgoi L84.01/96 units19 free49G | renewe L151.06/96 units57 free106G | civil- L122.10/96 units28 free119G | mighty L165.39/96 units41 free356G | exact- L150.42/96 units32 free60G | helped L158.42/112 units33 free229G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    11:15:21 up 59 days,  6:55, 197 users,  load average: 15.59, 16.01, 15.40

## ot-run status
    ot-run status: localhost admits 809 GB (avail 938, reserve 0, fresh 0, peak 0) load 16/112 run 3 threads 19/112 root 80% scratch 277 GB
    epyc7 admits 369 GB (avail 463, reserve 0, fresh 0, peak 559.7) load 110/96 waiters 26:839 GB oldest 0.2 h run 32 threads 836/96 root 41% scratch 1014 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 31 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc9 admits 151 GB (avail 307, reserve 0, fresh 0, peak 415.1) load 143/96 run 55 threads 573/96 root 69% scratch 82 GB DRAINING (82 of 90 GB, new job dirs ref
    epyc10 admits 174 GB (avail 350, reserve 0, fresh 0, peak 456.8) load 104/96 run 32 threads 566/96 root 76% scratch 115 GB
    epyc13 admits 136 GB (avail 283, reserve 0, fresh 0, peak 750) load 180/96 run 41 threads 566/96 root 67% scratch 347 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    intel3 admits 33 GB (avail 125, reserve 0, fresh 0, peak 39.6) load 154/112 waiters 1:16 GB oldest 0.0 h run 30 threads 378/112 root 8% scratch 227 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 26 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_b: 11:09 --disk 8 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 26 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_a: 11:10 --disk 8 GB; epyc14: scratch disk /srv/opentallas-scratch 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 11:14:57 PST AUTOPILOT: KIT-WAVE ORPHAN epyc8 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-22 11:15:03 PST AUTOPILOT: KIT-WAVE GEN-DISK-LOW work_root epyc14: s81_head=2<40 GB free<needed (root-fs lane: root_floor_gb + root_gen_room_gb; scratch lane: gen_disk_min_gb; not a gen host f
    2026-12-22 11:15:03 PST AUTOPILOT: KIT-WAVE GEN-DISK-LOW work_root epyc8: qwen_compute=32<40 s81=32<40 s81_head=32<40 GB free<needed (root-fs lane: root_floor_gb + root_gen_room_gb; scratch lane: gen_
    2026-12-22 11:15:11 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-22 11:15:11 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-22 11:15:12 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:e7e8870f6d23 -> tools:bac76eb6085f (rt 48c7ee436e21): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 10:42 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3283647-1797963313 on outgoing-giraffe: rc=1 after 1660 s, ended 18:42:49, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 10:43 PST DIED [DIE-KV] ot-run oth-ubuntu-1116048-1797964492 on renewed-glider: rc=1 after 1181 s, ended 18:43:34, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11b.run, cmd: --mem 30 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9,epyc14,epyc7 -- bash combo_c11b.sh | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default); no refusal on the ot-run
- 2026-12-22 10:44 PST DIED [SIGN-QC-SLE] ot-run otrun-mighty-parakeet-2617996 on mighty-parakeet: rc=78 after 4 s, ended 18:44:20, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498 --mem 20 --threads 2 -- openroad -no_init -ex | class=NOT-RUN cause=NOT-RUN SETUP: interpreter openroad not found on this host (rc 127)
- 2026-12-22 10:44 PST DIED [PIN-GAP] ot-run oth-ubuntu-1532378-1797964963 on loved-redfish: rc=3 after 103 s, ended 18:44:20, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r5 -- docker run --rm --network none --memo | class=NO-PATTERN cause=rc 3 after 103 s, no log
- 2026-12-22 10:44 PST DIED [SIGN-QC-SLE] ot-run otrun-mighty-parakeet-2621262 on mighty-parakeet: rc=78 after 3 s, ended 18:44:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498/pins3498.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498 --mem 20 --threads 2 -- openroad -no_init -ex | class=NOT-RUN cause=NOT-RUN SETUP: interpreter o
- 2026-12-22 10:45 PST DIED [PIN-GAP] ot-run oth-ubuntu-1532531-1797964963 on loved-redfish: rc=3 after 161 s, ended 18:45:19, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r5 -- docker run --rm --network none --memo | class=NO-PATTERN cause=rc 3 after 161 s, no log
- 2026-12-22 10:45 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (285): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 10:45 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 3 kit-class(es): lepw_pinacc 5_2_route [DRT] intel3: iteration-3 violations 7953 (> 1500); fell < 70 % from iteration 3 to 6: 7953 -> 2890; render intel3:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/lepw_pinacc/gen/dsdv_slice_lepw_mu_C__t1/smell_review/5_2_route-1222-1045PST (rendering) | m11 5_2_route [DRT] intel3: iteration-3 violations 7862 (
- 2026-12-22 10:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 177 containers {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 2, 'YOUNG': 121, 'NO-DATA': 33, 'KEEP': 12, 'PROGRESS': 6}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRE
- 2026-12-22 10:48 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-1593088 on loved-redfish: rc=78 after 7 s, ended 18:48:20, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5t_dry.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 10:50 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1633433-1797965371 on loved-redfish: rc=1 after 43 s, ended 18:50:01, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5t_dry.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_tab
- 2026-12-22 10:51 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1692715-1797965472 on loved-redfish: rc=1 after 49 s, ended 18:51:44, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5t_dry.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_tab
- 2026-12-22 10:51 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3349177-1797963514 on outgoing-giraffe: rc=1 after 2003 s, ended 18:51:53, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-22 10:52 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1783283-1797965506 on renewed-glider: rc=1 after 31 s, ended 18:52:05, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt3/ot.out, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt3 --mem 24 --threads 2 -- bash /srv/opentallas-scra | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hol
- 2026-12-22 10:52 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1783756-1797965507 on renewed-glider: rc=1 after 34 s, ended 18:52:08, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt2/ot.out, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt2 --mem 24 --threads 2 -- bash /srv/opentallas-scra | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hol
- 2026-12-22 10:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 10:52 PST: 181 running jobs, PROGRESSING 163, PLATEAU 2, SLOW 7, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 10:54 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1849973-1797965625 on ubuntu: rc=1 after 76 s, ended 10:54:54, log none, cmd: --mem 4 --threads 1 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/pin -- bash -c cd /srv/opentallas-scratch2/claud | class=NO-LOG cause=rc 1 after 76 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:56 PST DIED [DIE-KV] ot-run oth-ubuntu-1674127-1797965278 on renewed-glider: rc=1 after 532 s, ended 18:56:45, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12t.run, cmd: --mem 44 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash kit_c12t.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c12t/kit.log: type kv3_hg_v1__r88f4bfb40: hard core astk__u_strip_u_strip_
- 2026-12-22 10:58 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2251887-1797963342 on loved-redfish: rc=1 after 2555 s, ended 18:58:12 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/so_orig.log, cmd: --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 60 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS 
- 2026-12-22 10:59 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1421839-1797960626 on ubuntu: rc=21 after 5336 s, ended 10:59:00, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/route_A.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_ | class=CANCEL cause=OT-RUN-EVIDENCE ./hd_lep0N/run_route.log: make: ***
- 2026-12-22 11:00 PST DIED [DIE-QC2] ot-run oth-ubuntu-1963171-1797965923 on loved-redfish: rc=1 after 120 s, ended 19:00:31, log /srv/opentallas-scratch2/claude/DIE-QC2/fwd.out, cmd: --mem 40 --threads 2 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- python3 -I /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file or directory: '/
- 2026-12-22 11:00 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): m11 5_2_route [SILENT] intel3: log silent 1.0 h (> 1 h); render intel3:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/lepw_pair/m11/gen/dsdv_slice_lepw_mu_C__t1/smell_review/5_2_route-1222-1100PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are 
- 2026-12-22 11:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3710867-1797966047 on civil-redfish: rc=1 after 37 s, ended 19:01:18, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q00__cldbcda913.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbn_q00__cldb
- 2026-12-22 11:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3711683-1797966047 on civil-redfish: rc=1 after 39 s, ended 19:01:20, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbx_q10__cl89936551.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbx_q10__cl89
- 2026-12-22 11:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3711678-1797966047 on civil-redfish: rc=1 after 39 s, ended 19:01:20, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q11__cl5cc92dfe.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbn_q11__cl5c
- 2026-12-22 11:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3711676-1797966047 on civil-redfish: rc=1 after 41 s, ended 19:01:22, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbf_q00_s2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbf_q00_s2.log: $.part
- 2026-12-22 11:01 PST SMELL [SMELL-WATCH -> TRUTH-RECHECK; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 11:02 PST DIED [SIGN-S81] ot-run oth-ubuntu-3038276-1797966166 on mighty-parakeet: rc=3 after 11 s, ended 19:02:49, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_vn_b/r1/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rip/ot_s81sl_vn_b --mem 64 --threads 8 -- python3 -I /srv/opentallas-scra | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: 
- 2026-12-22 11:02 PST FOLLOW-UPS [PR-REVIEW-3 -> PIN-GAP; cc COORD] after #734 and #736 merge (details in my PR comments, one list):
- 2026-12-22 11:04 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1380206-1797964914 on loved-redfish: rc=1 after 1350 s, ended 19:04:14, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t4/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t4 -- sg ubuntu -c env PYTHONDO | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3950
- 2026-12-22 11:04 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3817814-1797966269 on civil-redfish: rc=1 after 11 s, ended 19:04:36, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q00__cldbcda913.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g4_cbn_q11__
- 2026-12-22 11:04 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3818883-1797966270 on civil-redfish: rc=1 after 11 s, ended 19:04:36, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q11__cl5cc92dfe.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g4_cbn_q00__
- 2026-12-22 11:04 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3818891-1797966270 on civil-redfish: rc=1 after 12 s, ended 19:04:37, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbx_q10__cl89936551.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g4_cbx_q10__
- 2026-12-22 11:04 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3818941-1797966270 on civil-redfish: rc=1 after 13 s, ended 19:04:38, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbf_q00_s2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g4_cbf_q00_s2.log: Mo
- 2026-12-22 11:04 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2859734-1797955551 on mighty-parakeet: rc=1 after 10730 s, ended 19:04:35, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fe_v2/fs/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fe_v2 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLE python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./fs/v/drc_truth.lo
- 2026-12-22 11:05 PST DIED [S81-START-PROVIDER] ot-run otrun-mighty-parakeet-3099386 on mighty-parakeet: rc=78 after 4 s, ended 19:05:18, log none, cmd: --mem 6 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- python3 -I /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/S81-START-PROVIDER/bin/q.py has a syntax error: G
- 2026-12-22 11:05 PST DIED [S81-START-PROVIDER] ot-run otrun-mighty-parakeet-3104762 on mighty-parakeet: rc=78 after 4 s, ended 19:05:27, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/q.log, cmd: --mem 6 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- python3 -I /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2
- 2026-12-22 11:05 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1380494-1797964914 on loved-redfish: rc=1 after 1426 s, ended 19:05:30, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5 -- sg ubuntu -c env PYTHONDO | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3950
- 2026-12-22 11:05 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-3112020-1797966339 on mighty-parakeet: rc=1 after 14 s, ended 19:05:49, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/q.log, cmd: --mem 6 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- python3 -I /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/q.log: KeyError:
- 2026-12-22 11:06 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3288 min, rt/current ddfb9f54584d: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 11:06 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1998026-1797965979 on loved-redfish: rc=1 after 445 s, ended 19:06:46, log /srv/opentallas-scratch2/claude/DIE-HEAD/real3/kit2.stage.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PIPE_RT=/srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./real3/kit2.stage.log: PIPE_FAIL 
- 2026-12-22 11:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877492-1797966385 on civil-redfish: rc=1 after 37 s, ended 19:06:57, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q11__cl5cc92dfe.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbn_q11__cl5c
- 2026-12-22 11:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877940-1797966385 on civil-redfish: rc=1 after 38 s, ended 19:06:58, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q00__cldbcda913.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbn_q11__cl5c
- 2026-12-22 11:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877921-1797966385 on civil-redfish: rc=1 after 39 s, ended 19:06:59, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbf_q00_s2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbf_q00_s2.log: $.part
- 2026-12-22 11:07 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877947-1797966385 on civil-redfish: rc=1 after 40 s, ended 19:07:00, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbx_q10__cl89936551.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbx_q10__cl89
- 2026-12-22 11:08 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1797001-1797962965 on mighty-parakeet: rc=1 after 3529 s, ended 19:08:09, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR --mem 52 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-22 11:08 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2376224-1797966528 on loved-redfish: rc=1 after 24 s, ended 19:08:55, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/swap_bt3/ot3.out, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/swap_bt3 --mem 24 --threads 2 -- bash -c bash /srv/opent | class=SETUP cause=/srv/opentallas-scratch2/claude/SIGN-QC-SLW/.wdef.sh:
- 2026-12-22 11:10 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_phy_bridge__6: PASS: extracted TT setup 429.14 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 429.14, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2492, "passed": true} | final {"tt_wns_ps": 429.14, "setup_ends_below_gate": 0, "in
- 2026-12-22 11:11 PST DIED [DIE-QC2] ot-run oth-ubuntu-155476-1797963052 on loved-redfish: rc=1 after 3631 s, ended 19:11:07, log /srv/opentallas-scratch2/claude/DIE-QC2/kit3/otrun.log, cmd: --mem 150 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- bash /srv/opentallas-scratch2/claude/DI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit3/kit.log: ValueError: entry footprin
- 2026-12-22 11:11 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3299798-1797966242 on loved-redfish: rc=1 after 537 s, ended 19:11:14, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/elemA_ctl/so.log, cmd: --hosts epyc14,epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/elemA_ctl --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I / | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_scan/scan.lo
- 2026-12-22 11:11 PST DIED [QC-START] ot-run oth-ubuntu-2033427-1797962227 on civil-redfish: rc=1 after 4463 s, ended 19:11:25, log /srv/opentallas-scratch2/claude/QC-START/logs/start_dry2.log, cmd: --mem 36 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-START/runs/dry2 -- env KEEP_GB=0 PIPE_RT=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./start/ca/CHAIN.log: STA_LEGACY 0 (LE
- 2026-12-22 11:11 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917805-1797966479 on civil-redfish: rc=1 after 228 s, ended 19:11:43, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbf_q00_s2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g4_cbf_q00_s2.log: V
- 2026-12-22 11:12 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3273785-1797966742 on mighty-parakeet: rc=3 after 13 s, ended 19:12:27, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR/r1/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR --mem 34 --threads 8 -- python3 -I /srv/opentallas-scratch | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log:
- 2026-12-22 11:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917879-1797966479 on civil-redfish: rc=1 after 275 s, ended 19:12:30, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbx_q10__cl89936551.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4_c
- 2026-12-22 11:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917669-1797966479 on civil-redfish: rc=1 after 285 s, ended 19:12:40, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q11__cl5cc92dfe.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4_c
- 2026-12-22 11:13 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917893-1797966479 on civil-redfish: rc=1 after 312 s, ended 19:13:07, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q00__cldbcda913.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4_c
- 2026-12-22 11:13 PST DIED [DIE-KV] ot-run oth-ubuntu-2299605-1797966648 on renewed-glider: rc=1 after 167 s, ended 19:13:30, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12t.run, cmd: --mem 44 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash kit_c12t.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c12t/kit.log: ValueError: landing route target requires a valid physic
- 2026-12-22 11:13 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2368344-1797954332 on mighty-parakeet: rc=1 after 12509 s, ended 19:13:45, log none, cmd: --die --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fe_v2__cle312294d-ad1a053eb525 -- bash  | class=NO-LOG cause=rc 1 after 12509 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./d
- 2026-12-22 11:14 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1910079-1797962018 on civil-redfish: rc=1 after 4854 s, ended 19:14:27 env=wave+3, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl19bb38ef_P/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl19bb38ef_P --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_
- 2026-12-22 11:14 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1942477-1797954487 on ubuntu: rc=143 after 12409 s, ended 11:14:49, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/bench7.epyc9.otrun.log, cmd: --mem 24 --threads 32 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/bench7 -- bash /srv/opentallas-scratch2/claude/HEAD-LEP | class=CANCEL cause=OT-RUN-EVIDENCE ./stages/case_mut_rxhprectl/

