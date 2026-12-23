# COORD snapshot 2026-12-23 10:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 601d0aad0177

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- QC-SLW-PROOF agent ? last post 2026-12-23 10:14 DIED
- M11-SVC-HI agent ? last post 2026-12-23 10:12 DIED
- FLEET-FIX agent ? last post 2026-12-23 10:12 FLEET-FIX
- QC-IDLE-5 agent ? last post 2026-12-23 10:12 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 10:11 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 10:10 DIED
- WS-DISK agent ? last post 2026-12-23 10:10 FLEET-FIX
- SIGN-QC-REST agent ? last post 2026-12-23 10:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 10:07 STATE
- KV-PV-REBUILD agent ? last post 2026-12-23 10:06 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 10:06 ALERT
- SIGN-QC-QFD agent ? last post 2026-12-23 10:06 DIED
- SMELL-WATCH agent ? last post 2026-12-23 10:04 RENDER
- QC-DRC-CLASS agent ? last post 2026-12-23 10:03 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 10:02 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 10:00 DIED
- SIGN-HEAD agent ? last post 2026-12-23 09:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 09:53 STATE
- S81-DSDV-LIVE agent ? last post 2026-12-23 09:53 DIED
- TOOLFIX-GRT926 agent ? last post 2026-12-23 09:52 DIED
- PIN-GAP agent ? last post 2026-12-23 09:49 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 09:48 STATUS
- DIE-QC2 agent ? last post 2026-12-23 09:47 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 09:45 DIED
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
- FLEET-OPS-R agent ? last post 2026-12-23 09:03 ALERT
- S81-START-PROVIDER agent ? last post 2026-12-23 08:54 DIED
- KV-WIDE agent ? last post 2026-12-23 08:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 08:53 DIED
- private agent ? last post 2026-12-23 08:46 DIED
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 10:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (300.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.4h) · owner S81-INT-R3
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1065.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (300.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (299h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (270.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (231.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (160.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3059 commits / missing none
- TOOLS-LAG qwen_kvsys 3603 commits / missing none
- TOOLS-LAG s81 3603 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 10:05 | tolera L136.03/112 units0 free307G | loved- L188.42/96 units42 free243G | outgoi L85.37/96 units35 free102G | renewe L66.99/96 units42 free76G | civil- L139.35/96 units34 free138G | mighty L88.76/96 units19 free115G | exact- L213.12/96 units48 free82G | helped L169.09/112 units33 free134G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    10:15:30 up 60 days,  5:55, 293 users,  load average: 138.58, 140.62, 139.74

## ot-run status
    ot-run status: localhost admits 126 GB (avail 392, reserve 0, fresh 0, peak 644.6) load 139/112 waiters 3:262 GB oldest 0.0 h run 37 threads 813/112 root 92% sc
    epyc7 admits 54 GB (avail 157, reserve 0, fresh 0, peak 329.4) load 187/96 waiters 5:289 GB oldest 1.2 h run 38 threads 657/96 root 68% scratch 230 GB
    epyc8 admits 339 GB (avail 596, reserve 0, fresh 0, peak 206.6) load 61/96 waiters 3:170 GB oldest 0.0 h run 30 threads 359/96 root 70% scratch 70 GB DRAINING (
    epyc9 admits 367 GB (avail 639, reserve 0, fresh 0, peak 205.8) load 41/96 run 42 threads 581/96 root 73% scratch 69 GB DRAINING (69 of 90 GB, new job dirs refu
    epyc10 admits 0 GB (avail 153, reserve 0, fresh 0, peak 673.9) load 181/96 waiters 21:944 GB oldest 2.7 h run 33 threads 400/96 root 70% scratch 143 GB
    epyc13 admits 460 GB (avail 616, reserve 0, fresh 0, peak 117.9) load 93/96 run 23 threads 657/96 root 57% scratch 103 GB
    epyc14 admits 27 GB (avail 117, reserve 0, fresh 0, peak 280.5) load 201/96 waiters 14:904 GB oldest 1.4 h run 49 threads 560/96 root 80% scratch 76 GB DRAINING
    intel3 admits 45 GB (avail 143, reserve 0, fresh 0, peak 400.7) load 169/112 waiters 10:516 GB oldest 1.7 h run 32 threads 675/112 root 80% scratch 128 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 173 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 120 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run sid
    ot-run status: BLOCKED 109 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:57 --disk 20 GB (default); no ref
    ot-run status: BLOCKED 92 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v1__cl989804f6__cl18eece69: 10:08 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 59 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v2__pv30dda31f__pv88773f93: 10:08 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 51 min KV-WIDE /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen: 10:15 --disk 20 GB; no refusal on the ot-run side: the host queue (o
    ot-run status: BLOCKED 46 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cl6bcaba89: 10:11 --disk 3 GB; no refusal on the ot-run s
    ot-run status: BLOCKED 45 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc2__cla3497502__cl16607c7a: 10:11 --disk 3 GB; no refusal on 
    ot-run status: BLOCKED 31 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_rep: 10:14 --disk 20 GB (default); no refusal on the ot-run side: th
    ot-run status: BLOCKED 31 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pv48_ident: 10:14 --disk 20 GB (default); no refusal on the ot-run side:
    ot-run status: BLOCKED 30 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_ctl2: 09:56 --disk 20 GB (default); no refusal on the ot-run side: t
    ot-run status: BLOCKED 28 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/pin72/slw_hc3__clccfc3e6b__pv39aac7a1: 10:10 --disk 3 GB; epyc14: Comman
    ot-run status: BLOCKED 20 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_so2: 10:15 --disk 20 GB (default); no refusal on the ot-run side: the 
    ot-run status: BLOCKED 20 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/g48_repe: 10:15 --disk 20 GB (default); no refusal on the ot-run side: t

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 10:15:33 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/glue: LBL-FAIL: lanes/VIS-COVERAGE.tsv row glue is FAIL: no relaunch / first attempt until its family row is PROBE-PASS or NONE-NE
    2026-12-23 10:15:34 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/sle_su_l0__cl086d85ba: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for sle_su_l0__cl086d85ba: not held [+5 identical line(s) in the last h
    2026-12-23 10:15:34 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 10:15:34 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/sle_su_l0__cl086d85ba: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c
    2026-12-23 10:15:34 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 10:15:34 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/slw_su_l0__cl1a1c1f8f: CAUSE-CAP [owner QC-INT-R3]: attempt 1 failed on UNCLASSIFIED|stack13_ceiling|unclassified failure @stackN_c

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-23 10:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 369 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 10:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 381 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 10:00 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3316146-1798048814 on mighty-parakeet: rc=1 after 25 s, ended 18:00:35, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/pingap010f/pd.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/pingap010f --mem 24 --threads 2 -- docker run --rm --network none --memory | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pd.log: TypeError: in meth
- 2026-12-23 10:00 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-2235150 on renewed-glider: rc=78 after 3 s, ended 18:00:46, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk
- 2026-12-23 10:00 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1546640-1798044316 on outgoing-giraffe: rc=1 after 4543 s, ended 18:00:49, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4z/bind.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4z -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENC
- 2026-12-23 10:00 PST DIED [S81-DSDV-DEAD] ot-run otrun-renewed-glider-2237287 on renewed-glider: rc=78 after 3 s, ended 18:00:49, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X/bind.log, cmd: --mem 64 --threads 4 --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X -- sg ubuntu -c en | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch disk
- 2026-12-23 10:01 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): 1bdf50fc52fc check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet | e27a4a4b9636 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-23 10:01 PST FLEET-FIX [WS-DISK -> COORD] workstation / is back above 10 GB free (13 GB) at 2026-12-23T18:00:01Z.
- 2026-12-23 10:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 380 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 10:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 3 kit-class(es): chk check [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet | p3 regrid2 [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-23 10:02 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-2673372 on tolerant-swine: rc=78 after 5 s, ended 10:02:11, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 10:02 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2276736-1798048952 on renewed-glider: rc=1 after 8 s, ended 18:02:35, log /srv/opentallas-scratch2/claude/HEAD-LEP0N/lepw/d327/ot.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/lepw/d327 --mem 24 --threads 2 -- bash -c docker run --rm --network none -u 1 | class=SETUP cause=OT-RUN-EVIDENCE ./ot.log: bash: line 1: /w/pindump.log: No s
- 2026-12-23 10:03 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 350 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 10:03 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t5 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T5p/kit/gen/svc_lo_dsdv_svc_rs__t5/vis_review/place-gp-1223-1000PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-23 10:03 PST FLEET-FIX [FLEET-FIX -> COORD] 18:03Z epyc9 scratch2 free 70.2 GB; epyc9 root 128 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 15 29.1663 1.79095; last manifest line: 2026-12-23T18:03:08Z
- 2026-12-23 10:03 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 330 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 10:03 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3390218-1798048998 on mighty-parakeet: rc=1 after 22 s, ended 18:03:35, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/pingap010f/pd.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/pingap010f --mem 24 --threads 2 -- docker run --rm --network none --memory | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pd.log: TypeError: in meth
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

