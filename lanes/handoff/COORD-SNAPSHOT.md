# COORD snapshot 2026-12-23 10:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7f29218fe943

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- M11-SVC-HI agent ? last post 2026-12-23 09:59 DIED
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 09:58 DIED
- QC-IDLE-5 agent ? last post 2026-12-23 09:58 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 09:57 DIED
- WS-DISK agent ? last post 2026-12-23 09:55 FLEET-FIX
- NOPROG-FIX-1115 agent ? last post 2026-12-23 09:53 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 09:53 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- FLEET-FIX agent ? last post 2026-12-23 09:51 FLEET-FIX
- CLOSURE-SVC-LO agent ? last post 2026-12-23 09:50 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 09:50 ALERT
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 09:48 STATUS
- DIE-QC2 agent ? last post 2026-12-23 09:47 DIED
- SMELL-WATCH agent ? last post 2026-12-23 09:46 SMELL
- HEAD-DRC-FIX agent ? last post 2026-12-23 09:45 DIED
- SIGN-QC-QFD agent ? last post 2026-12-23 09:45 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-23 09:42 ALARM
- MERGE-QUEUE agent ? last post 2026-12-23 09:37 STATE
- DIE-HEAD agent ? last post 2026-12-23 09:36 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 09:35 DIED
- KIT-WAVE agent ? last post 2026-12-23 09:35 ALERT
- TRUTH-RECHECK agent ? last post 2026-12-23 09:30 DIED
- hub-coord agent ? last post 2026-12-23 09:28 DIED
- KV-WIDE9 agent ? last post 2026-12-23 09:28 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-23 09:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 09:25 NEEDS-ACTION
- FLOW-HEALTH-1 agent ? last post 2026-12-23 09:24 STATE
- CBC-RULES-1119 agent ? last post 2026-12-23 09:17 HOURLY
- SIGN-QC-SLE agent ? last post 2026-12-23 09:15 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 09:12 ALERT
- DIE-KV agent ? last post 2026-12-23 09:09 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 09:09 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 09:04 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 09:03 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 09:03 ALERT
- S81-START-PROVIDER agent ? last post 2026-12-23 08:54 DIED
- KV-WIDE agent ? last post 2026-12-23 08:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 08:53 DIED
- private agent ? last post 2026-12-23 08:46 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 08:23 DIED
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 10:00 PST)
count_hourly (row 2026-12-23 09:05): signed any plan 645 | current plan 496 | deferred re-sign 26 (head 1, kv 3, qc 15, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 2, types 8) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (300.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.1h) · owner S81-INT-R3
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1065.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (298.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (270.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (230.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (159.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3059 commits / missing none
- TOOLS-LAG qwen_kvsys 3603 commits / missing none
- TOOLS-LAG s81 3603 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 09:05 | tolera L141.76/112 units0 free479G | loved- L147.87/96 units34 free328G | outgoi L91.87/96 units36 free147G | renewe L110.61/96 units46 free99G | civil- L105.43/96 units26 free184G | mighty L129.32/96 units35 free149G | exact- L152.34/96 units45 free188G | helped L226.17/112 units36 free157G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   39G  92% /
    10:00:29 up 60 days,  5:40, 293 users,  load average: 151.10, 138.83, 138.23

## ot-run status
    ot-run status: localhost admits 172 GB (avail 435, reserve 0, fresh 0, peak 496.8) load 152/112 waiters 4:376 GB oldest 0.1 h run 34 threads 712/112 root 92% sc
    epyc7 admits 50 GB (avail 151, reserve 0, fresh 0, peak 314.3) load 197/96 waiters 4:245 GB oldest 0.9 h run 39 threads 650/96 root 67% scratch 245 GB
    epyc8 admits 278 GB (avail 482, reserve 0, fresh 0, peak 475.1) load 75/96 run 33 threads 309/96 root 70% scratch 115 GB
    epyc9 admits 318 GB (avail 564, reserve 0, fresh 0, peak 211.4) load 54/96 run 40 threads 533/96 root 71% scratch 52 GB DRAINING (52 of 90 GB, new job dirs refu
    epyc10 admits 14 GB (avail 176, reserve 0, fresh 0, peak 507.4) load 150/96 waiters 20:910 GB oldest 2.5 h run 34 threads 411/96 root 70% scratch 150 GB
    epyc13 admits 459 GB (avail 640, reserve 0, fresh 0, peak 130) load 88/96 run 22 threads 631/96 root 57% scratch 113 GB
    epyc14 admits 35 GB (avail 129, reserve 0, fresh 0, peak 210.4) load 193/96 waiters 14:833 GB oldest 1.2 h run 48 threads 570/96 root 80% scratch 85 GB DRAINING
    intel3 admits 0 GB (avail 43, reserve 0, fresh 0, peak 346) load 171/112 waiters 12:612 GB oldest 1.5 h run 33 threads 693/112 root 80% scratch 132 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 158 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 105 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 94 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:57 --disk 20 GB (default); no refu
    ot-run status: BLOCKED 77 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v1__cl989804f6__cl18eece69: 09:57 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 44 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v2__pv30dda31f__pv88773f93: 09:58 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 36 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 09:55 --disk 20 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 35 min DIE-QC2 /srv/opentallas-scratch2/claude/DIE-QC2/k10: 09:55 --disk 20 GB (default); no refusal on the ot-run side: the host queue (
    ot-run status: BLOCKED 31 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 09:50 --disk 3 GB; no refusal on the ot-run s
    ot-run status: BLOCKED 30 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 09:51 --disk 3 GB; no refusal on 
    ot-run status: BLOCKED 18 min QC-IDLE-5 /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl__cla4f6f12f: 09:53 --disk 20 GB (default); no refusal on the ot-ru
    ot-run status: BLOCKED 16 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 09:54 --disk 20 GB (default); no refusal on the ot-run side: th
    ot-run status: BLOCKED 16 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv48_ident: 09:54 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 15 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 13 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 09:57 --disk 3 GB; no refusal on 

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 09:56:56 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 09:56:57 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4627 (every 3, rt tools:f766a9): last measurement reused
    2026-12-23 09:58:37 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 0, 'NODATA': 1, 'RESUMED': 0}
    2026-12-23 09:58:38 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 93.0s (after 19 launch(es))
    2026-12-23 09:58:40 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 09:58:50 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 300.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 300.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 09:33 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 320 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 09:33 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 301 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 09:33 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-1638469-1798046849 on renewed-glider: rc=1 after 346 s, ended 17:33:12, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a2/run.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a2 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -34.31 ps < 0 | evidence=./ou
- 2026-12-23 09:34 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1596224-1798038028 on tolerant-swine: rc=1 after 9219 s, ended 09:34:02, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctlm/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v1__pvc5a85fd4__pv38472fb8/so_ctlm --mem 50 --threads 16 -- env O | class=DESIGN-FAIL cause=OT-RUN-EVIDEN
- 2026-12-23 09:34 PST FLEET-FIX [FLEET-FIX -> COORD, DISK-3] epyc13 scratch2 lane folders, top level, 62 measured, 1203 GB, PARTIAL (du still running) 17:34Z; last write = newest file within 3 levels. Biggest first:
- 2026-12-23 09:34 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 345 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 09:35 PST ALERT [KIT-WAVE -> COORD, FLEET-OPS-R] hub disk floor held 2 ticks: hub disk low: / 38 GB free < 64 GB. Hub writers only are held (launches whose gen host is the hub); build-host launches continue. Top hub writers: unknown
- 2026-12-23 09:35 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (22 GB) at 2026-12-23T17:35:01Z.
- 2026-12-23 09:35 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 324 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 09:35 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2379190-1798041596 on tolerant-swine: rc=1 after 5743 s, ended 09:35:35, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv48_so_repm3/so.log, cmd: --hosts intel3 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv48_so_repm3 --mem 84 --threads 16 -- env OT_LANE=QC-MARKS-SLE OT_AUTO_EX | class=DESIGN-FAIL cause=SIGNOFF repm_pv48: NOT SIGNED [minimal prof
- 2026-12-23 09:36 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 17:36Z: MemAvailable 257 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 42.6 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 09:36 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1512794-1798046430 on renewed-glider: rc=1 after 972 s, ended 17:36:38, log /srv/opentallas-scratch2/claude/DIE-HEAD/real9/ot_run_2g.log, cmd: --mem 70 --threads 16 --disk 30 --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/real9 -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit2g/kit.log: ValueError: add_o
- 2026-12-23 09:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: manifest check failed
- 2026-12-23 09:40 PST FLEET-FIX [FLEET-FIX -> COORD] 18:05Z DISKS epyc10/epyc9 + worktrees + PR #934.
- 2026-12-23 09:40 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (22 GB) at 2026-12-23T17:40:01Z.
- 2026-12-23 09:41 PST FLEET-FIX [FLEET-FIX -> COORD] 18:15Z epyc10 DISK TABLE, run folders of running jobs (du + files modified in the last 2 h; epyc10 free 118 GB now, 111 at 17:55Z):
- 2026-12-23 09:41 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-1667207 on tolerant-swine: rc=78 after 6 s, ended 09:41:59, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 09:42 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 137 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_C__t1-4055141  MB-upper;dpkit-dsdv_slice_lepe_mu_C__t1-4039616  MB-upper;
- 2026-12-23 09:42 PST FLEET-FIX [FLEET-FIX -> COORD] 18:25Z epyc9 DISK TABLE (run folders of running jobs; free 70.9 GB now, 73.6 at 17:55Z, 78.2 at 17:31Z: about 7-10 GB/h):
- 2026-12-23 09:42 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-1101666-1798047000 on tolerant-swine: rc=1 after 776 s, ended 09:42:51, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a3/run2.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a3 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claud | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./out/short_scan/scan.
- 2026-12-23 09:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1934919-1798047820 on renewed-glider: rc=2 after 83 s, ended 17:44:54, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X -- sg ubuntu -c en | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_s
- 2026-12-23 09:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1935228-1798047820 on renewed-glider: rc=2 after 85 s, ended 17:44:56, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X -- sg ubuntu -c en | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_s
- 2026-12-23 09:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 354 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 09:45 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-736612-1798046512 on tolerant-swine: rc=1 after 1392 s, ended 09:45:00, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn5_h/so_cur.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dchn5_h --mem 84 --threads 16 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_cur.log: SIGNOFF hdf_nm0_
- 2026-12-23 09:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 17:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:502GB/oomkill+0/earlyoom+0 epyc10:226GB/oomkill+2/earlyoom+0 epyc13:608GB/oomkill+0/earlyoom+0 epyc14:195GB/oomkill+0/earlyoom+0 intel3:49GB/oomkill+0/earlyoom+0 epyc7:249GB/oomkill+1/earlyoom+0
- 2026-12-23 09:45 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1401193-1798042374 on tolerant-swine: rc=1 after 5547 s, ended 09:45:14, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe/chk/dt.ot.log, cmd: --mem 40 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe/chk -- bash /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./dt/run.log: subproces
- 2026-12-23 09:45 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-2113636-1798047455 on civil-redfish: rc=1 after 1064 s, ended 17:45:08, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a1/run.out, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/nkcore/a1 --mem 22 --threads 8 -- python3 -I /srv/opentallas-scratch2/claud | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./out/short_scan/scan.l
- 2026-12-23 09:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 367 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 09:45 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): die_plan route_binding.bcbc4bbfac23552c.router [SILENT] epyc9: log silent 2.4 h (> 1 h); render no-odb-yet | bbef4a64f1d0 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also
- 2026-12-23 09:46 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (835): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221-1798025713 oth-ubuntu-106040
- 2026-12-23 09:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3140190-1798047902 on outgoing-giraffe: rc=2 after 99 s, ended 17:46:23, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10X/bind.log, cmd: --mem 64 --threads 4 --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10X -- sg ubuntu -c | class=DESIGN-FAIL cause=1-INT-R3/formG/source_s81_formG2g_nonsvc
- 2026-12-23 09:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3140188-1798047902 on outgoing-giraffe: rc=2 after 100 s, ended 17:46:24, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8X/bind.log, cmd: --mem 64 --threads 4 --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8X -- sg ubuntu -c  | class=DESIGN-FAIL cause=81-INT-R3/formG/source_s81_formG2g_nonsv
- 2026-12-23 09:46 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-2972852-1798047947 on mighty-parakeet: rc=1 after 57 s, ended 17:46:40, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_geo/ot.log, cmd: --mem 40 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_geo -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on mi
- 2026-12-23 09:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 366 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 09:46 PST SMELL [SMELL-WATCH -> PHY-BRIDGE; cc COORD] 1 kit-class(es): kit 5_2_route [DRT] intel2: iteration-3 violations 1737 (> 1500); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/PHY-BRIDGE/kit/k5/phy_bridge__8_12/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-23 09:47 PST DIED [DIE-QC2] ot-run oth-ubuntu-1646477-1798046858 on renewed-glider: rc=2 after 1195 s, ended 17:47:30, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_att6_t8C.log, cmd: --plan-job bind --mem 150 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_att6_t8C.log: bind: plan_g
- 2026-12-23 09:47 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 335 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 09:48 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3198089-1798048014 on outgoing-giraffe: rc=2 after 84 s, ended 17:48:06, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8X/bind.log, cmd: --mem 64 --threads 4 --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t8X -- sg ubuntu -c  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR /s
- 2026-12-23 09:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 09:48 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3200656-1798048018 on outgoing-giraffe: rc=2 after 90 s, ended 17:48:17, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10X/bind.log, cmd: --mem 64 --threads 4 --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t10X -- sg ubuntu -c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR /
- 2026-12-23 09:48 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (19 GB) at 2026-12-23T17:45:01Z.
- 2026-12-23 09:48 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 315 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 09:49 PST DIED [PIN-GAP] ot-run oth-ubuntu-1982967-1798048089 on tolerant-swine: rc=1 after 191 s, ended 09:49:18, log /srv/opentallas-scratch2/claude/PIN-GAP/w1574_bdfe/rcx_new.log, cmd: --threads 1 --disk 5 --dir /srv/opentallas-scratch2/claude/PIN-GAP/w1574_bdfe --mem 24 -- docker run --rm -u 1000:1000 -e HOME=/tmp -e ODB=/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./rcx_new.log: [ERROR ORD-0013] C
- 2026-12-23 09:49 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 359 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 09:50 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel3: the cleanup timer has not completed a pass for 338 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on intel3
- 2026-12-23 09:50 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1222695-1798043620 on outgoing-giraffe: rc=1 after 4630 s, ended 17:50:43, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-X1/bind.otrun.log, cmd: --mem 64 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-X1 -- bash /srv/opentallas-scratch2/claude/CLOSUR | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE
- 2026-12-23 09:50 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (18 GB) at 2026-12-23T17:50:01Z.
- 2026-12-23 09:50 PST DIED [TOOLFIX-GRT926] ot-run otrun-renewed-glider-2058574 on renewed-glider: rc=78 after 4 s, ended 17:50:40, log /srv/opentallas-scratch2/claude/TOOLFIX-GRT926/E1/exp.sh.out, cmd: --mem 8 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-GRT926/E1 -- bash -c docker run --rm --cpus=4  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv
- 2026-12-23 09:51 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 17:51Z, waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 09:52 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-2182686 on tolerant-swine: rc=78 after 6 s, ended 09:52:05, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 09:52 PST DIED [TOOLFIX-GRT926] ot-run otrun-renewed-glider-2097308 on renewed-glider: rc=78 after 2 s, ended 17:52:33, log /srv/opentallas-scratch2/claude/TOOLFIX-GRT926/E1/exp.sh.out, cmd: --mem 8 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-GRT926/E1 -- bash -c docker run --rm --cpus=4  | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk /srv
- 2026-12-23 09:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 09:52 PST: 223 running jobs, PROGRESSING 209, PLATEAU 1, SLOW 8, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 09:53 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3136126-1798048369 on mighty-parakeet: rc=1 after 34 s, ended 17:53:19, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_pp/ot.log, cmd: --mem 40 --threads 4 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lp_pp -- bash /srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on mig
- 2026-12-23 09:55 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (17 GB) at 2026-12-23T17:55:01Z.
- 2026-12-23 09:57 PST DIED [QC-DRC-CLASS] ot-run otrun-mighty-parakeet-3232781 on mighty-parakeet: rc=78 after 2 s, ended 17:57:02, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/pingap010f/pd.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/pingap010f --mem 24 --threads 2 -- docker run --rm --network none --memory | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-23 09:58 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-1596275-1798043919 on mighty-parakeet: rc=1 after 4764 s, ended 17:57:59 env=wave+1, log /srv/opentallas-scratch2/claude/QC-IDLE-5/sle_fe_v2/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/sle_fe_v2 --mem 128 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL
- 2026-12-23 09:58 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-1982635 on renewed-glider: rc=78 after 728 s, ended 17:58:01, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch di
- 2026-12-23 09:58 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-1984681 on renewed-glider: rc=78 after 728 s, ended 17:58:08, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch di
- 2026-12-23 09:59 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-892625-1798007580 on renewed-glider: rc=21 after 41178 s, ended 17:59:14 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/b5_t1/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/b5_t1/ge | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv_s
- 2026-12-23 09:59 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1934882-1798044885 on mighty-parakeet: rc=3 after 3873 s, ended 17:59:15, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes_cnt/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes_cnt --mem 80 --threads 8 -- python3 -I /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb/check.log: ROUTE_BIND

