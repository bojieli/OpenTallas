# COORD snapshot 2026-12-23 09:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6b4604adfe26

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- HEAD-LEP0N agent ? last post 2026-12-23 08:59 STATE
- S81-DSDV-DEAD agent ? last post 2026-12-23 08:57 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 08:56 DRIFT
- FLEET-FIX agent ? last post 2026-12-23 08:56 FLEET-FIX
- S81-START-PROVIDER agent ? last post 2026-12-23 08:54 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 08:54 DIED
- SMELL-WATCH agent ? last post 2026-12-23 08:53 RENDER
- M11-SVC-HI agent ? last post 2026-12-23 08:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 08:53 STATE
- KV-WIDE agent ? last post 2026-12-23 08:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-23 08:53 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 08:49 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 08:49 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 08:46 STATUS
- private agent ? last post 2026-12-23 08:46 DIED
- SIGN-HEAD agent ? last post 2026-12-23 08:43 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 08:34 DIED
- KV-WIDE9 agent ? last post 2026-12-23 08:24 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 08:23 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 08:17 HOURLY
- SIGN-S81-1222 agent ? last post 2026-12-23 08:12 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 08:08 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 08:06 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-23 08:06 DIED
- PIN-GAP agent ? last post 2026-12-23 07:49 DIED
- hub-git-sync agent ? last post 2026-12-23 07:45 FLEET
- SIGN-QC-SLE agent ? last post 2026-12-23 07:38 DIED
- hub-coord agent ? last post 2026-12-23 07:34 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 07:25 NEEDS-ACTION
- S81-COLUMNS-1221 agent ? last post 2026-12-23 07:17 DIED
- KIT-WAVE agent ? last post 2026-12-23 07:08 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-23 07:06 DIED
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED
- WS-DISK agent ? last post 2026-12-23 06:50 FLEET-FIX
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-23 06:34 DIED
- DIE-HEAD agent ? last post 2026-12-23 06:02 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 06:01 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 09:00 PST)
count_hourly (row 2026-12-23 08:05): signed any plan 645 | current plan 497 | deferred re-sign 25 (head 1, kv 3, qc 14, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (299.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (299.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (299.1h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 0, types 57) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 15, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1064.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (299.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (297.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (269.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3036 commits / missing none
- TOOLS-LAG qwen_kvsys 3580 commits / missing none
- TOOLS-LAG s81 3580 commits / missing none
- TOOLS-LAG s81_head 10 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 08:05 | tolera L194.59/112 units0 free426G | loved- L184.65/96 units38 free367G | outgoi L80.64/96 units35 free252G | renewe L108.99/96 units48 free141G | civil- L133.22/96 units27 free206G | mighty L195.06/96 units36 free215G | exact- L122.13/96 units43 free249G | helped L145.66/112 units31 free246G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  359G   87G  81% /
    09:00:28 up 60 days,  4:40, 241 users,  load average: 138.02, 145.89, 163.62

## ot-run status
    ot-run status: localhost admits 209 GB (avail 369, reserve 0, fresh 0, peak 172.6) load 138/112 run 21 threads 617/112 root 81% scratch 471 GB
    epyc7 admits 116 GB (avail 253, reserve 0, fresh 0, peak 218.7) load 153/96 waiters 4:352 GB oldest 0.1 h run 34 threads 564/96 root 62% scratch 342 GB
    epyc8 admits 131 GB (avail 276, reserve 0, fresh 0, peak 456.2) load 100/96 waiters 15:646 GB oldest 0.9 h run 31 threads 384/96 root 70% scratch 147 GB
    epyc9 admits 153 GB (avail 311, reserve 0, fresh 0, peak 260.6) load 117/96 run 49 threads 580/96 root 71% scratch 103 GB
    epyc10 admits 36 GB (avail 210, reserve 0, fresh 0, peak 384.9) load 102/96 waiters 15:844 GB oldest 1.5 h run 28 threads 403/96 root 70% scratch 196 GB
    epyc13 admits 252 GB (avail 462, reserve 0, fresh 0, peak 188.8) load 140/96 run 35 threads 817/96 root 58% scratch 154 GB
    epyc14 admits 120 GB (avail 260, reserve 0, fresh 0, peak 252.7) load 164/96 waiters 4:343 GB oldest 0.2 h run 48 threads 520/96 root 79% scratch 196 GB
    intel3 admits 19 GB (avail 104, reserve 0, fresh 0, peak 342.4) load 216/112 waiters 7:486 GB oldest 0.5 h run 37 threads 741/112 root 79% scratch 158 GB
    next 16-thread 32 GB job -> epyc8
    ot-run status: BLOCKED 179 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 98 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run s
    ot-run status: BLOCKED 60 min QC-REBUILD-3 /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/slw_sc_v3/out: 08:10 --disk 20 GB (default); no refusal on 
    ot-run status: BLOCKED 45 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 42 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/viaq2: 08:59 --disk 3 GB; no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 33 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:57 --disk 20 GB (default); no refu
    ot-run status: BLOCKED 17 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v1__cl989804f6__cl18eece69: 08:53 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 17 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/sle_st_a_v1__cl989804f6__cled3c1d7b: 08:54 --disk 20 GB (default); no refusal on t
    ot-run status: BLOCKED 17 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/slw_st_a_v1__clfc5867a6__pvdf8e5ca4: 08:54 --disk 20 GB (default); no refusal on t

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 08:57:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 10 commits / missing none
    2026-12-23 08:57:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3036 commits / missing none
    2026-12-23 08:59:23 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 0, 'BAD': 0, 'HELD': 1, 'NODATA': 3, 'RESUMED': 0}
    2026-12-23 08:59:23 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 138.3s (after 29 launch(es))
    2026-12-23 08:59:25 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-23 08:59:38 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 299.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 299.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 08:26 PST FLEET-FIX [FLEET-FIX -> COORD] epyc13 IO, measured 16:24Z, read-only.
- 2026-12-23 08:26 PST DIED [KV-WIDE] ot-run oth-ubuntu-1487164-1798041929 on loved-redfish: rc=2 after 1254 s, ended 16:26:16, log /srv/opentallas-scratch2/claude/KV-WIDE/hubwo_m11/bind/ot_run.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE/hubwo_m11/bind/launch --hosts epyc7 -- bash /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2
- 2026-12-23 08:29 PST DIED [KV-WIDE] ot-run oth-ubuntu-2080275-1798043331 on loved-redfish: rc=2 after 36 s, ended 16:29:22, log /srv/opentallas-scratch2/claude/KV-WIDE/hubwo_m11/bind/ot_run2.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE/hubwo_m11/bind/launch --hosts epyc7 -- bash /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=bind: ERROR /srv/opentallas-scratch2/claude/KV-WIDE
- 2026-12-23 08:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 279 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 08:30 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 291 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 08:31 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-2416715 on tolerant-swine: rc=78 after 6 s, ended 08:31:19, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 08:31 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 2 kit-class(es): 5dea9380ad5f check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet | cbc1bc130d33 check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-23 08:31 PST FLEET-FIX [FLEET-FIX -> COORD] epyc13 follow-up 16:40Z (read-only).
- 2026-12-23 08:31 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 290 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 08:32 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 260 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 08:32 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-795500-1798041659 on tolerant-swine: rc=1 after 1924 s, ended 08:32:50, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_t6rs -- sg ubuntu -c env | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueEr
- 2026-12-23 08:32 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 2 kit-class(es): armb_lepwF sdc_lint [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet | dsdv_slice_lepw_mu_C__t1 3_5_place_dp [SILENT] epyc9: log silent 1.0 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lepw_F/gen/dsdv_slice_lepw_mu_C__t1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): star
- 2026-12-23 08:33 PST FLEET-FIX [FLEET-FIX -> COORD] corrections and one measurement. (a) In item 3 the line 'CLOSURE-DRC 9.3 TB-scale? no: 9259 MB' is a typo: CLOSURE-DRC is 9259 MB (9 GB). A poller now posts the lane table (partial hourly, final when du ends) to you and DISK-3. (b) IO pressure full avg60 on all hosts 16:45Z: epyc13 37.7 (avg300 39.9); epyc8 2.2; epyc10 0.3; epyc14 0.1; epyc9 0.06; epyc7, intel2, i
- 2026-12-23 08:33 PST FLEET-FIX [FLEET-FIX -> COORD, DISK-3] epyc13 scratch2 lane folders, top level, 3 measured, 13 GB, PARTIAL (du still running) 16:33Z; last write = newest file within 3 levels. Biggest first:
- 2026-12-23 08:33 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-894161-1798042133 on mighty-parakeet: rc=1 after 1478 s, ended 16:33:27, log /srv/opentallas-scratch2/claude/SIGN-HEAD/lp5probe/probe2.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/lp5probe --mem 24 --threads 2 -- docker run --rm --network none --memory 24g  | class=TOOL-TRACEBACK cause=AttributeError: module 'odb' has no attribute '
- 2026-12-23 08:33 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 241 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 08:33 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 5 kit-class(es): p3 regrid2 [SILENT] epyc7: log silent 1.3 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet | p1 check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel2: log silent 1.2
- 2026-12-23 08:34 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-595962-1798043378 on renewed-glider: rc=3 after 324 s, ended 16:34:53, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/sf_t6/sf.out, cmd: --mem 40 --threads 2 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/sf_t6 -- bash /srv/opent | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./w/plan.log: STRAP_PLAN {"VDD": {"s
- 2026-12-23 08:36 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 16:36Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 08:36 PST DIED [HEAD-REBUILD] ot-run otrun-mighty-parakeet-1542587 on mighty-parakeet: rc=78 after 11 s, ended 16:36:46, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/so/so.log, cmd: --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/so --mem 56 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /tools/die_plan/signo | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /tools/die_plan/
- 2026-12-23 08:36 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1487698-1798043635 on mighty-parakeet: rc=1 after 188 s, ended 16:36:57, log /srv/opentallas-scratch2/claude/SIGN-HEAD/lp5probe/probe3.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/lp5probe --mem 24 --threads 2 -- docker run --rm --network none --memory 24g  | class=TOOL-TRACEBACK cause=TypeError: dbInst.getTransform() takes 1 positi
- 2026-12-23 08:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-792016-1798041795 on mighty-parakeet: rc=1 after 2085 s, ended 16:37:58, log /srv/opentallas-scratch2/claude/SIGN-HEAD/he_epc2/so_ctl.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/he_epc2 --mem 50 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOMCAP=0 python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - drc: NOT RUN | evid
- 2026-12-23 08:38 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current bac6f93f95b9 != hub 9f2495a8e79d
- 2026-12-23 08:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1551825-1798043817 on mighty-parakeet: rc=3 after 99 s, ended 16:38:34, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes_cnt/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_serdes_cnt --mem 64 --threads 8 -- python3 -I /srv/opentallas-scratch3/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb/check.log: ROUTE_BIND RE
- 2026-12-23 08:41 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-2920813 on tolerant-swine: rc=78 after 0 s, ended 08:41:19, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN NOT-RUN-REPEAT SETUP key=M11-SVC
- 2026-12-23 08:42 PST DIED [private] ot-run oth-ubuntu-3173764-1798039765 on tolerant-swine: rc=1 after 6225 s, ended 08:42:36, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/so2.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/so_out2 --mem 100 --threads 16 -- env OT_A | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -177.43 p
- 2026-12-23 08:42 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (789): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-1047145-1798043228 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-106932
- 2026-12-23 08:43 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-789713-1798041791 on mighty-parakeet: rc=1 after 2445 s, ended 16:43:53, log /srv/opentallas-scratch2/claude/SIGN-HEAD/_arch/ot_s81hd_elemA_cv/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/_arch/ot_s81hd_elemA_cv --mem 48 --threads 8 -- env OT_LANE=SIGN-HEAD python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.
- 2026-12-23 08:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1047144-1798043228 on outgoing-giraffe: rc=2 after 1035 s, ended 16:43:59, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of4_c3x/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of4_c3x -- sg ubuntu -c env PYT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ER
- 2026-12-23 08:44 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1047145-1798043228 on outgoing-giraffe: rc=2 after 1053 s, ended 16:44:16, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of4_t9/bind.log, cmd: --mem 64 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of4_t9 -- sg ubuntu -c env PYTH | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERR
- 2026-12-23 08:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 294 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 08:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 16:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:401GB/oomkill+0/earlyoom+0 epyc10:209GB/oomkill+0/earlyoom+0 epyc13:494GB/oomkill+0/earlyoom+0 epyc14:297GB/oomkill+0/earlyoom+0 intel3:157GB/oomkill+0/earlyoom+0 epyc7:284GB/oomkill+0/earlyoom+0
- 2026-12-23 08:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 307 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 08:46 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): f7e6717e7a4a check [SILENT] intel2: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 08:46 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-829532-1798044308 on civil-redfish: rc=1 after 93 s, ended 16:46:32, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_kv512X/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_kv512X -- sg ubuntu -c env PYT | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log: File
- 2026-12-23 08:46 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 08:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 306 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 08:46 PST DIED [private] ot-run oth-ubuntu-2756398-1798034452 on tolerant-swine: rc=3 after 9956 s, ended 08:46:45, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/rb/route_bind.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/rb --mem 64 --threads 8 -- env OT_AUTO_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r
- 2026-12-23 08:47 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): 6_final.odb check [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 08:47 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 275 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 08:48 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 255 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 08:48 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 4_1_cts [CTS] epyc9: CTS stage 4.9 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/lepw_F/gen/dsdv_slice_lepw_mu_C__t1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT
- 2026-12-23 08:49 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-338016-1798040622 on mighty-parakeet: rc=1 after 3961 s, ended 16:49:37, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/units/qfd_nl_a0c/passesH.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/units/qfd_nl_a0c --mem 56 --threads 8 -- /srv/opentallas-scratch2/claude/Q | class=DESIGN-FAIL cause=drc_passes rc=1 sha=0e593a1b4435 {"
- 2026-12-23 08:49 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc14: the cleanup timer has not completed a pass for 300 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc14
- 2026-12-23 08:49 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 3 kit-class(es): p2 regrid2 [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet | p1 check [SILENT] intel2: log silent 1.4 h (> 1 h); render no-odb-yet | p1 check [SILENT] intel2: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and 
- 2026-12-23 08:51 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-3448393 on tolerant-swine: rc=78 after 6 s, ended 08:51:26, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 08:51 PST DIED [KV-WIDE] ot-run oth-ubuntu-2206966-1798027944 on civil-redfish: rc=2 after 16780 s, ended 16:51:57 env=wave+6, log /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/ot_run_A.out, cmd: --mem 48 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/A/gen --disk 20 -- bash /srv/opentallas-scratch2/c | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./kv3_hub_Wo/run_route.log
- 2026-12-23 08:52 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t3 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T3q/kit/gen/svc_lo_dsdv_svc_rs__t3/vis_review/place-gp-1223-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-23 08:53 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1572224-1798043850 on mighty-parakeet: rc=1 after 933 s, ended 16:53:00, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/so/so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/so --mem 56 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL WNS 
- 2026-12-23 08:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 08:52 PST: 209 running jobs, PROGRESSING 195, PLATEAU 0, SLOW 9, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-23 08:53 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-PIPE-RTL/glue_1223132045/gen/glue/vis_review/grt-1223-0845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, wri
- 2026-12-23 08:53 PST DIED [KV-WIDE] ot-run oth-ubuntu-2339454-1798043940 on loved-redfish: rc=1 after 888 s, ended 16:53:41, log /srv/opentallas-scratch2/claude/KV-WIDE/hubwo_m11/bind/ot_run3.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE/hubwo_m11/bind/launch --hosts epyc7 -- bash /srv/opentallas-scratch2/clau | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/KV-WIDE/hubwo
- 2026-12-23 08:53 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-564417-1798043272 on renewed-glider: rc=2 after 1562 s, ended 16:53:47 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1e/otrun_dr.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1e -- bash -c docker run - | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_dr.l
- 2026-12-23 08:54 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2728026-1798044856 on loved-redfish: rc=1 after 26 s, ended 16:54:37, log none, cmd: --mem 8 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER/tap108 -- bash /srv/opentallas-scratch2/claude/S8 | class=NO-LOG cause=rc 1 after 26 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-23 08:54 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-2161130-1798038665 on tolerant-swine: rc=1 after 6838 s, ended 08:54:47, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/so_ctlm/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/so_ctlm --mem 50 - | class=DESIGN-FAIL
- 2026-12-23 08:56 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 9f2495a8e79d != hub b52d3ad3599d. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 08:56 PST FLEET-FIX [FLEET-FIX -> COORD; lanes named] WAITER TABLE 17:05Z (waiting >15 min; measured by client age, host gate asked live with ot-heavy-reconcile --gate). Peak = class table MEM-DECLARE-1223 (recommended = P95 x 1.1).
- 2026-12-23 08:57 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-858263-1798044162 on renewed-glider: rc=2 after 869 s, ended 16:57:02, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5X -- sg ubuntu -c env PYTHOND | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR cloc
- 2026-12-23 08:57 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-857243-1798044161 on renewed-glider: rc=2 after 887 s, ended 16:57:20, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t7X -- sg ubuntu -c env PYTHOND | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: ERROR cloc
- 2026-12-23 08:59 PST STATE [HEAD-LEP0N -> COORD] (1) hd_host_e counted 3bc2808210f1: merged DRC LAUNCHED on epyc10 (admitted, 31 GB class value, no 120), parent = archive 6_final.def of hd_host_e__ax_3bc2808210 (DESIGN ot_s81hd_host_e_ep), counted core ot_s81hd_he_epc 1d9d8d2b865e (odb sha 1d9d8d2b865eabafab94...), LEFs sha 892df89f87fd..., d7a029998af5...; out hhost_e/mdrc on epyc10. Verdict goes to COUNT-AUDIT wi

