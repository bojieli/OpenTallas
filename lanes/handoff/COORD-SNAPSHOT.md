# COORD snapshot 2026-12-23 10:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 552b22556918

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- PR-REVIEW agent ? last post 2026-12-23 10:29 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 10:28 STATE
- QC-REBUILD agent ? last post 2026-12-23 10:27 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 10:25 STATUS
- FLEET-FIX agent ? last post 2026-12-23 10:25 FLEET-FIX
- KV-WIDE9 agent ? last post 2026-12-23 10:25 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 10:24 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 10:23 DIED
- M11-SVC-HI agent ? last post 2026-12-23 10:22 DIED
- WS-DISK agent ? last post 2026-12-23 10:20 FLEET-FIX
- private agent ? last post 2026-12-23 10:19 DIED
- SMELL-WATCH agent ? last post 2026-12-23 10:18 SMELL
- VIEW-CANARY agent ? last post 2026-12-23 10:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-23 10:17 HOURLY
- OT-TOOLS-SYNC agent ? last post 2026-12-23 10:16 ALERT
- SIGN-QC-QFD agent ? last post 2026-12-23 10:16 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 10:16 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 10:15 DIED
- QC-SLW-PROOF agent ? last post 2026-12-23 10:14 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 10:11 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 10:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 10:07 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 10:06 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 10:06 ALERT
- QC-DRC-CLASS agent ? last post 2026-12-23 10:03 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 10:02 DIED
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 09:53 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 09:53 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- DIE-QC2 agent ? last post 2026-12-23 09:47 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 09:35 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT
- TRUTH-RECHECK agent ? last post 2026-12-23 09:30 DIED
- hub-coord agent ? last post 2026-12-23 09:28 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 09:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 09:25 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-23 09:24 STATE
- SIGN-QC-SLE agent ? last post 2026-12-23 09:15 DIED
- DIE-KV agent ? last post 2026-12-23 09:09 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 09:09 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 09:03 ALERT
- S81-START-PROVIDER agent ? last post 2026-12-23 08:54 DIED
- KV-WIDE agent ? last post 2026-12-23 08:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 08:53 DIED
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 10:30 PST)
count_hourly (row 2026-12-23 10:05): signed any plan 645 | current plan 496 | deferred re-sign 26 (head 1, kv 3, qc 15, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 100/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (300.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.6h) · owner S81-INT-R3
- [ ] STALE.KV 60 (cores 0, types 60) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1066.1h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (299.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (270.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (231.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3077 commits / missing none
- TOOLS-LAG qwen_kvsys 3621 commits / missing none
- TOOLS-LAG s81 3621 commits / missing none
- TOOLS-LAG s81_head 9 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 4060 taps in 45 types, 16 over 1650 sinks; insertion max 606 ps (p50 457, p90 468), skew max 163 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 10:05 | tolera L136.03/112 units0 free307G | loved- L188.42/96 units42 free243G | outgoi L85.37/96 units35 free102G | renewe L66.99/96 units42 free76G | civil- L139.35/96 units34 free138G | mighty L88.76/96 units19 free115G | exact- L213.12/96 units48 free82G | helped L169.09/112 units33 free134G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    10:30:27 up 60 days,  6:10, 305 users,  load average: 157.20, 139.98, 137.99

## ot-run status
    ot-run status: localhost admits 65 GB (avail 298, reserve 0, fresh 0, peak 621.2) load 160/112 waiters 12:522 GB oldest 0.1 h run 39 threads 900/112 root 92% sc
    epyc7 admits 57 GB (avail 162, reserve 0, fresh 0, peak 305.3) load 184/96 waiters 19:781 GB oldest 1.4 h run 37 threads 629/96 root 68% scratch 182 GB
    epyc8 admits 242 GB (avail 446, reserve 0, fresh 0, peak 228.4) load 84/96 run 32 threads 381/96 root 72% scratch 64 GB DRAINING (64 of 90 GB, new job dirs refu
    epyc9 REFUSED (scratch disk /srv/opentallas-scratch has 31 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc10 admits 0 GB (avail 117, reserve 0, fresh 0, peak 615.8) load 216/96 waiters 22:896 GB oldest 3.0 h run 35 threads 406/96 root 72% scratch 121 GB
    epyc13 admits 437 GB (avail 653, reserve 0, fresh 0, peak 76.5) load 79/96 run 16 threads 639/96 root 57% scratch 96 GB
    epyc14 unreachable
    intel3 admits 28 GB (avail 117, reserve 0, fresh 0, peak 478.1) load 182/112 waiters 3:188 GB oldest 2.0 h run 34 threads 702/112 root 81% scratch 122 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 188 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 135 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 124 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:57 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 107 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v1__cl989804f6__cl18eece69: 10:28 --disk 20 GB (default); no refusal on 
    ot-run status: BLOCKED 74 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v2__pv30dda31f__pv88773f93: 10:28 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 66 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:25 --disk 20 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 61 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 10:21 --disk 3 GB; no refusal on the ot-run s
    ot-run status: BLOCKED 60 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 10:21 --disk 3 GB; no refusal on 
    ot-run status: BLOCKED 46 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 10:26 --disk 20 GB (default); epyc14: SSH probe exit 255: Conne
    Connection to 88.216.197.85 port 22 timed out
    ot-run status: BLOCKED 45 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 43 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 10:29 --disk 3 GB; epyc14: SSH pr
    ot-run status: BLOCKED 35 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 35 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 10:25 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 11 min QC-TRIM-4 /srv/opentallas-scratch2/claude/QC-TRIM-4/o/fe1_build: 10:29 --disk 1 GB; no refusal on the ot-run side: the host queue 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 10:28:04 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 10:28:04 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 10:29:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3621 commits / missing none
    2026-12-23 10:29:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3621 commits / missing none
    2026-12-23 10:29:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 9 commits / missing none
    2026-12-23 10:29:05 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3077 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 10:03 PST FLEET-FIX [FLEET-FIX -> COORD] 18:45Z epyc9 DRAIN + deletions + lists.
- 2026-12-23 10:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2783580-1798049055 on tolerant-swine: rc=12 after 12 s, ended 10:04:21 env=wave+6, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armA_skipinit_1223/start_place.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armA_skipinit_1223/gen/kv3_pv_v3 --hosts intel2 --no-spill -- | class=NO-PATTERN cause=RESYNTH-GUAR
- 2026-12-23 10:04 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t8 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8g/gen/dsdv_slice_c1x_C__t8/vis_review/place-gp-1223-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OW
- 2026-12-23 10:05 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 375 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 10:05 PST FLEET-FIX [FLEET-FIX -> COORD] STOP RULE TRIGGERED 18:05Z on epyc14: MemAvailable 62 GB, oom_kill +0, earlyoom kills +0 since 2026-12-23 14:45:00Z. Restored /etc/ot-heavy.conf from the backup (LEDGER_RAMP_S lines left: 0; 0 = default 600). Needs a look: which job was killed.
- 2026-12-23 10:05 PST FLEET-FIX [FLEET-FIX -> COORD] 18:05Z epyc9 scratch2 free 75.0 GB; epyc9 root 126 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 25 37.2316 3.17836; last manifest line: 2026-12-23T18:05:04Z
- 2026-12-23 10:05 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (58 GB) at 2026-12-23T18:05:01Z.
- 2026-12-23 10:05 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2836293-1798049124 on tolerant-swine: rc=12 after 13 s, ended 10:05:31 env=wave+6, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armA_skipinit_1223/start_place.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armA_skipinit_1223/gen/kv3_pv_v3 --hosts intel2 --no-spill -- | class=NO-PATTERN cause=RESYNTH-GUAR
- 2026-12-23 10:06 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 354 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 10:06 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2250473-1798048879 on renewed-glider: rc=1 after 438 s, ended 18:06:32, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a4/run.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a4 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=RAIL-KILL cause=ot-run: PIN-WAIT: pinned epyc9 admits no job now (e
- 2026-12-23 10:06 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2907162-1798049212 on tolerant-swine: rc=12 after 12 s, ended 10:06:58 env=wave+6, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armA_skipinit_1223/start_place.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3_armA_skipinit_1223/gen/kv3_pv_v3 --hosts intel2 --no-spill -- | class=NO-PATTERN cause=RESYNTH-GUAR
- 2026-12-23 10:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 2 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 10:07 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-2945788-1798049254 on tolerant-swine: rc=3 after 12 s, ended 10:07:41, log none, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/fw --mem 16 --threads 4 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opentallas | class=NO-PATTERN cause=rc 3 after 12 s, no log
- 2026-12-23 10:08 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1721594-1798044684 on outgoing-giraffe: rc=1 after 4656 s, ended 18:08:43, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of5_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of5_t9 -- sg ubuntu -c env PYTH | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_
- 2026-12-23 10:08 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3757931-1798049248 on outgoing-giraffe: rc=1 after 90 s, ended 18:08:54, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w/route8.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w --mem 60 --threads 8 -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./r
- 2026-12-23 10:10 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (62 GB) at 2026-12-23T18:10:01Z.
- 2026-12-23 10:10 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1722194-1798044684 on outgoing-giraffe: rc=1 after 4749 s, ended 18:10:15, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of5_c3x/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of5_c3x -- sg ubuntu -c env PYT | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv
- 2026-12-23 10:11 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3373886-1798048413 on outgoing-giraffe: rc=1 after 1066 s, ended 18:11:12, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc1__cl68f9248e__cle683a076__r1/rep/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc1__cl68f9248e__cle683a076__r1/rep --mem 48 --threads 8 -- env OT_LANE | class=DESIGN-FAIL cause=OT-
- 2026-12-23 10:11 PST FLEET-FIX [FLEET-FIX -> COORD] 19:15Z answers to your 4 points.
- 2026-12-23 10:12 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3172318 on tolerant-swine: rc=78 after 6 s, ended 10:12:18, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 10:12 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 18:12Z: MemAvailable 232 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 42.3 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 10:12 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-3188342-1798049549 on tolerant-swine: rc=3 after 14 s, ended 10:12:37, log none, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/fw --mem 16 --threads 4 -- env OT_AUTO_EXPORT=0 python3 -I /srv/opentallas | class=NO-PATTERN cause=rc 3 after 14 s, no log
- 2026-12-23 10:12 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-2967188-1798047488 on outgoing-giraffe: rc=1 after 7570 s, ended 18:12:54 env=wave+5, log /srv/opentallas-scratch2/claude/QC-IDLE-5/cbf_q01_s2/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/cbf_q01_s2 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FA
- 2026-12-23 10:13 PST DIED [QC-SLW-PROOF] ot-run otrun-tolerant-swine-3242737 on tolerant-swine: rc=78 after 4 s, ended 10:13:31, log none, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF --mem 24 --threads 2 -- python3 -I /srv/opentallas-scratch2/claude/QC-SLW- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/QC-SLW-PROOF/fw/core_taps_ff.sdc
- 2026-12-23 10:14 PST DIED [QC-SLW-PROOF] ot-run otrun-tolerant-swine-3304563 on tolerant-swine: rc=78 after 4 s, ended 10:14:40, log none, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/fw --mem 24 --threads 2 -- bash -c cd /srv/opentallas-scratch2/claude/QC-S | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input core_taps_ff.sdc (under /srv/opentallas-scratch2/claude/QC-SLW-PROOF
- 2026-12-23 10:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 18:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:655GB/oomkill+0/earlyoom+0 epyc10:168GB/oomkill+2/earlyoom+0 epyc13:622GB/oomkill+0/earlyoom+0 epyc14:135GB/oomkill+0/earlyoom+0 intel3:146GB/oomkill+0/earlyoom+0 epyc7:169GB/oomkill+1/earlyoom+0
- 2026-12-23 10:15 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (62 GB) at 2026-12-23T18:15:01Z.
- 2026-12-23 10:15 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3938698-1798049612 on outgoing-giraffe: rc=1 after 128 s, ended 18:15:35, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w/route8b.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2_strapfix/w --mem 60 --threads 8 -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE .
- 2026-12-23 10:16 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): 2d3912bedd33 check [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 10:16 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4678 min, rt/current 601d0aad0177: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 10:16 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1564757-1798043837 on mighty-parakeet: rc=1 after 5962 s, ended 18:16:36 env=wave+5, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL
- 2026-12-23 10:16 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2537514-1798049793 on renewed-glider: rc=127 after 5 s, ended 18:16:35, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/rawnest/ot.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/rawnest --mem 22 --threads 2 -- bash /srv/opentallas-scratch2/claude/SIGN-QC | class=SETUP cause=command could not start (rc 127)
- 2026-12-23 10:16 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 3 kit-class(es): dsdv_slice_c1x_C__t8 gen_lint_yosys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_c3x_C__t1 gen_lint_yosys [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_lepe_mu_C__t1 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): star
- 2026-12-23 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 10:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-23 10:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): chk check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rul
- 2026-12-23 10:18 PST FLEET-FIX [FLEET-FIX -> COORD, ARCHIVE-SPACE] 18:25Z archive compression plan (your order).
- 2026-12-23 10:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-23 10:18 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD; cc COORD] 2 kit-class(es): deck deck_pin [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet | deck deck_pin [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-
- 2026-12-23 10:18 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (865): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221-1798025713 oth-ubuntu-106040
- 2026-12-23 10:19 PST DIED [private] ot-run oth-ubuntu-2756394-1798034452 on tolerant-swine: rc=3 after 15533 s, ended 10:19:42, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/rb/route_bind.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/rb --mem 64 --threads 8 -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-23 10:20 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (61 GB) at 2026-12-23T18:20:01Z.
- 2026-12-23 10:20 PST DIED [PR-REVIEW] ot-run otrun-renewed-glider-2654268 on renewed-glider: rc=78 after 5 s, ended 18:20:53, log /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R7/arm.out, cmd: --mem 8 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R7 -- bash -c docker run --rm --cpus= | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opent
- 2026-12-23 10:20 PST DIED [PR-REVIEW] ot-run otrun-renewed-glider-2654272 on renewed-glider: rc=78 after 5 s, ended 18:20:53, log /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R6/arm.out, cmd: --mem 8 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R6 -- bash -c docker run --rm --cpus= | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opent
- 2026-12-23 10:21 PST DIED [PR-REVIEW] ot-run otrun-renewed-glider-2663686 on renewed-glider: rc=78 after 4 s, ended 18:21:11, log /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R8/arm.out, cmd: --mem 8 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R8 -- bash -c docker run --rm --cpus= | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opent
- 2026-12-23 10:21 PST DIED [PR-REVIEW] ot-run otrun-renewed-glider-2663685 on renewed-glider: rc=78 after 4 s, ended 18:21:11, log /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R9/arm.out, cmd: --mem 8 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/PR-REVIEW/grt926/R9 -- bash -c docker run --rm --cpus= | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv/opent
- 2026-12-23 10:22 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3708605 on tolerant-swine: rc=78 after 6 s, ended 10:22:24, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 10:23 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2593928-1798049920 on renewed-glider: rc=1 after 304 s, ended 18:23:41, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-SXW3/bind.otrun.log, cmd: --mem 64 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-SXW3 -- bash /srv/opentallas-scratch2/claude/CLOS | class=CANCEL cause=OT-RUN-EVIDENCE ./bind.otrun.lo
- 2026-12-23 10:23 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2593633-1798049920 on renewed-glider: rc=1 after 304 s, ended 18:23:41, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-SX6/bind.otrun.log, cmd: --mem 64 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-SX6 -- bash /srv/opentallas-scratch2/claude/CLOSU | class=CANCEL cause=OT-RUN-EVIDENCE ./bind.otrun.log
- 2026-12-23 10:24 PST FLEET-FIX [FLEET-FIX -> COORD] 19:35Z URGENT epyc9 scratch2: 35 GB free (37 at 18:30Z, 69 before).
- 2026-12-23 10:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2510106-1798049719 on renewed-glider: rc=1 after 547 s, ended 18:24:23, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchnctl_9/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchnctl_9 --mem 84 --threads 16 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | evide
- 2026-12-23 10:24 PST FLEET-FIX [FLEET-FIX -> COORD, DIE-HEAD] ALERT 18:24Z epyc9 scratch2 free 35.1 GB < 40 GB. Compression stats: 82 56.0042 6.40693 (files, GB orig, GB zst)
- 2026-12-23 10:25 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 10:25 PST FLEET-FIX [FLEET-FIX -> COORD] 18:25Z epyc9 scratch2 free 35.1 GB; epyc8 scratch2 free 70 GB; epyc9 root 122 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 10:25 PST DIED [KV-WIDE9] ot-run oth-ubuntu-2539876-1798049798 on renewed-glider: rc=143 after 564 s, ended 18:25:54, log /srv/opentallas-scratch2/claude/KV-WIDE9/gate5.out, cmd: --die --disk 10 --mem 120 --threads 48 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/kitin/tree_cl -- sg ubuntu -c bash /srv/opentallas- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KV-WIDE (ot-h
- 2026-12-23 10:27 PST DIED [QC-REBUILD] ot-run oth-ubuntu-2531528-1798049775 on renewed-glider: rc=1 after 706 s, ended 18:27:57, log /srv/opentallas-scratch2/claude/QC-REBUILD/frz/claf/r1/route.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/frz/claf --mem 64 --threads 8 -- docker run --rm --network none --memory 64g  | class=TOOL-TRACEBACK cause=Error: route.tcl, 224 OT_HEI_ROUTE congestio
- 2026-12-23 10:28 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (3 new): epyc14: no rt/current ; epyc14: ot-run backend check failed ; intel3: rt/current e7a73f76e339 != hub 601d0aad0177. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 10:28 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-23 10:29 PST DIED [PR-REVIEW] ot-run otrun-tolerant-swine-4038904 on tolerant-swine: rc=80 after 3 s, ended 10:29:45, log none, cmd: --hosts intel3 --strict-host --mem 1 --max-wait 60 --dir /srv/opentallas-scratch3 -- true | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3 on the root disk below its floor (ROOTSCR_1101); free r
- 2026-12-23 10:29 PST DIED [PR-REVIEW] ot-run otrun-tolerant-swine-4046011 on tolerant-swine: rc=78 after 3 s, ended 10:29:56, log none, cmd: --hosts intel3 --strict-host --mem 1 --max-wait 20 --dir /srv/opentallas-scratch3 -- true | class=RAIL-KILL cause=NOT-RUN no host qualifies (intel3: second scratch root /srv/opentallas-scratch3 (root fs) has 0 GB usable < fl

