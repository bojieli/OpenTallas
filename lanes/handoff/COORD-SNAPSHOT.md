# COORD snapshot 2026-12-23 08:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6b4604adfe26

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- S81-DSDV-DEAD agent ? last post 2026-12-23 08:44 DIED
- SIGN-HEAD agent ? last post 2026-12-23 08:43 DIED
- FLEET-FIX agent ? last post 2026-12-23 08:42 KEEP-SWEEP
- private agent ? last post 2026-12-23 08:42 DIED
- M11-SVC-HI agent ? last post 2026-12-23 08:41 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 08:38 STATE
- HEAD-REBUILD agent ? last post 2026-12-23 08:36 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 08:34 DIED
- SMELL-WATCH agent ? last post 2026-12-23 08:33 SMELL
- AUTO-CLEAN agent ? last post 2026-12-23 08:33 ALERT
- KV-WIDE agent ? last post 2026-12-23 08:29 DIED
- KV-WIDE9 agent ? last post 2026-12-23 08:24 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 08:23 DIED
- QC-MARKS-SLW agent ? last post 2026-12-23 08:23 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 08:19 STATUS
- CBC-RULES-1119 agent ? last post 2026-12-23 08:17 HOURLY
- QC-MARKS-SLE agent ? last post 2026-12-23 08:12 DIED
- SIGN-S81-1222 agent ? last post 2026-12-23 08:12 DIED
- FLEET-OPS-R agent ? last post 2026-12-23 08:08 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 08:06 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-23 08:06 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 07:54 STATE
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 08:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 64 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (298.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.9h) · owner S81-INT-R3
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1064.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (298.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (297.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (269h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (158.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3036 commits / missing none
- TOOLS-LAG qwen_kvsys 3580 commits / missing none
- TOOLS-LAG s81 3580 commits / missing none
- TOOLS-LAG s81_head 21 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 08:05 | tolera L194.59/112 units0 free426G | loved- L184.65/96 units38 free367G | outgoi L80.64/96 units35 free252G | renewe L108.99/96 units48 free141G | civil- L133.22/96 units27 free206G | mighty L195.06/96 units36 free215G | exact- L122.13/96 units43 free249G | helped L145.66/112 units31 free246G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    08:45:41 up 60 days,  4:25, 272 users,  load average: 197.23, 189.25, 185.55

## ot-run status
    ot-run status: localhost admits 117 GB (avail 267, reserve 0, fresh 0, peak 143.6) load 197/112 run 23 threads 657/112 root 81% scratch 457 GB
    epyc7 admits 128 GB (avail 272, reserve 0, fresh 0, peak 192.5) load 145/96 waiters 2:192 GB oldest 0.0 h run 31 threads 556/96 root 62% scratch 368 GB
    epyc8 admits 84 GB (avail 204, reserve 0, fresh 0, peak 502) load 103/96 waiters 26:1224 GB oldest 0.7 h run 36 threads 414/96 root 70% scratch 167 GB
    epyc9 admits 204 GB (avail 388, reserve 0, fresh 0, peak 278.6) load 101/96 waiters 1:140 GB oldest 0.0 h run 49 threads 630/96 root 71% scratch 118 GB
    epyc10 admits 22 GB (avail 189, reserve 0, fresh 0, peak 317.9) load 119/96 waiters 21:1292 GB oldest 1.2 h run 27 threads 403/96 root 70% scratch 230 GB
    epyc13 admits 271 GB (avail 492, reserve 0, fresh 0, peak 154.6) load 150/96 run 38 threads 837/96 root 58% scratch 176 GB
    epyc14 admits 127 GB (avail 269, reserve 0, fresh 0, peak 282.5) load 122/96 waiters 2:98 GB oldest 0.0 h run 40 threads 472/96 root 79% scratch 226 GB
    intel3 admits 48 GB (avail 149, reserve 0, fresh 0, peak 358) load 204/112 waiters 10:944 GB oldest 0.6 h run 36 threads 771/112 root 79% scratch 176 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 164 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run 
    ot-run status: BLOCKED 83 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pkg_cf/so_repm: 07:43 --disk 20 GB (default); no refusal on the ot-run s
    ot-run status: BLOCKED 45 min QC-REBUILD-3 /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/slw_sc_v3/out: 08:10 --disk 20 GB (default); no refusal on 
    ot-run status: BLOCKED 30 min QC-MARKS-SLE /srv/opentallas-scratch2/claude/QC-MARKS-SLE/pinsw_epyc8: 08:26 --disk 20 GB (default); no refusal on the ot-run side
    ot-run status: BLOCKED 27 min QC-MARKS-SLW /srv/opentallas-scratch2/claude/QC-MARKS-SLW/viaq2: 08:39 --disk 3 GB; no refusal on the ot-run side: the host queue 
    ot-run status: BLOCKED 19 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_armB_1223/gen/kv3_pv_v1n: 08:37 --disk 20 GB (default); no refu

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 08:43:03 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 08:43:03 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 08:44:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3580 commits / missing none
    2026-12-23 08:44:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3580 commits / missing none
    2026-12-23 08:44:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 21 commits / missing none
    2026-12-23 08:44:27 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3036 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 08:15 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 16:15Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:208GB/oomkill+0/earlyoom+0 epyc10:197GB/oomkill+0/earlyoom+0 epyc13:583GB/oomkill+0/earlyoom+0 epyc14:167GB/oomkill+0/earlyoom+0 intel3:150GB/oomkill+0/earlyoom+0 epyc7:185GB/oomkill+0/earlyoom+0
- 2026-12-23 08:16 PST SMELL [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs__t7 5_1_grt [SILENT] epyc8: log silent 1.0 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T7b/kit/gen/svc_lo_dsdv_svc_rs__t7/smell_review/5_1_grt-1223-0816PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits k
- 2026-12-23 08:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 277 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 08:18 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_pvso_t2_rs otrun_dr [SILENT] epyc14: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t2_rs/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-23 08:18 PST DIED [private] ot-run oth-ubuntu-1521848-1798037937 on tolerant-swine: rc=1 after 4760 s, ended 08:18:11, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/so2.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbn_q00__cldbcda913/so_out2 --mem 100 --threads 16 -- env OT_A | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -307.97 p
- 2026-12-23 08:18 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 277 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 08:18 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1092412-1798042682 on mighty-parakeet: rc=3 after 21 s, ended 16:18:19, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_rep/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_rep --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: no
- 2026-12-23 08:18 PST DIED [QC-DRC-CLASS] ot-run otrun-mighty-parakeet-1098553 on mighty-parakeet: rc=78 after 1 s, ended 16:18:21, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_rep/ks_so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_rep --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/ope | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/op
- 2026-12-23 08:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 08:19 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1134284-1798042778 on mighty-parakeet: rc=3 after 13 s, ended 16:19:43, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_rep/ks.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/ks7b_rep --mem 24 --threads 8 -- python3 -I /srv/opentallas-scratch3/claud | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ks.log: KITLESS FAILED-INPUT: S
- 2026-12-23 08:19 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 247 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 08:19 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): chk check [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 08:20 PST FLEET-FIX [FLEET-FIX -> COORD] STOP RULE TRIGGERED 16:20Z on intel3: MemAvailable 76 GB, oom_kill +0, earlyoom kills +0 since 2026-12-23 14:45:00Z. Restored /etc/ot-heavy.conf from the backup (LEDGER_RAMP_S lines left: 0; 0 = default 600). Needs a look: which job was killed.
- 2026-12-23 08:20 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1105960-1798042711 on ubuntu: rc=1 after 146 s, ended 08:20:38, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_c3xt1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_of_c3xt1 -- sg ubuntu -c env P | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecting va
- 2026-12-23 08:20 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 2 kit-class(es): die_plan pws2 [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | coll_ftc_pws pws2 [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-
- 2026-12-23 08:21 PST DIED [M11-SVC-HI] ot-run otrun-tolerant-swine-1856244 on tolerant-swine: rc=78 after 6 s, ended 08:21:12, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs/bind.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5stft_t6rs -- sg ubuntu -c | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scr
- 2026-12-23 08:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current bac6f93f95b9 != hub 9f2495a8e79d. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-23 08:22 PST FLEET-FIX [FLEET-FIX -> COORD, all lanes] epyc13 slow copies, measured 16:25Z, nothing changed on epyc13 (test files removed).
- 2026-12-23 08:22 PST DIED [KV-WIDE9] ot-run oth-ubuntu-4185525-1798041593 on renewed-glider: rc=2 after 1350 s, ended 16:22:14, log /srv/opentallas-scratch2/claude/KV-WIDE9/bind_m11/ot_run.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE9/bind_m11/launch --hosts epyc9 -- bash /srv/opentallas-scratch2/claude/KV | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2; t
- 2026-12-23 08:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-798331-1798041662 on tolerant-swine: rc=1 after 1322 s, ended 08:22:47, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_pvso2/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_pvso2 -- sg ubuntu -c en | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueE
- 2026-12-23 08:22 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-794950-1798041659 on tolerant-swine: rc=1 after 1331 s, ended 08:22:56, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_t3/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_t3 -- sg ubuntu -c env P | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueErro
- 2026-12-23 08:23 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_sc_v1__cl64543eaf__cl5e017c6f 4_1_cts [CTS] epyc10: post-CTS hold -121 ps (< -50); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_sc_v1__cl64543eaf__cl5e017c6f_1223130233/gen/slw_sc_v1__cl6454
- 2026-12-23 08:23 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-3749454-1798038417 on mighty-parakeet: rc=1 after 4583 s, ended 16:23:16, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc1__cl68f9248e__cl144ee7b3__r2/rep/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc1__cl68f9248e__cl144ee7b3__r2/rep --mem 48 --threads 8 -- env OT_LAN | class=DESIGN-FAIL cause=OT-R
- 2026-12-23 08:23 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-796420-1798041660 on tolerant-swine: rc=1 after 1365 s, ended 08:23:31, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_t1/bind.log, cmd: --mem 64 --threads 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_g7_t1 -- sg ubuntu -c env P | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueErro
- 2026-12-23 08:23 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-337253-1798040621 on mighty-parakeet: rc=1 after 2401 s, ended 16:23:37, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/units/qfd_nl_a0c/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/units/qfd_nl_a0c --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.l
- 2026-12-23 08:24 PST DIED [KV-WIDE9] ot-run oth-ubuntu-506422-1798043039 on renewed-glider: rc=2 after 35 s, ended 16:24:27, log /srv/opentallas-scratch2/claude/KV-WIDE9/bind_m11/ot_run2.out, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-WIDE9/bind_m11/launch --hosts epyc9 -- bash /srv/opentallas-scratch2/claude/KV | class=DESIGN-FAIL cause=SEAL-GATE bind REPORT-ONLY: physical/qwen_slab_structu
- 2026-12-23 08:24 PST DIED [S81-DSDV-LIVE] ot-run otrun-renewed-glider-516571 on renewed-glider: rc=78 after 7 s, ended 16:24:42, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/sf_t6/sf.out, cmd: --mem 40 --threads 2 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/sf_t6 -- bash /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentalla
- 2026-12-23 08:25 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 16:25Z: MemAvailable 190 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 30.1 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 08:25 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: coll_core GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/coll_core_1223085818/gen/coll_core/vis_review/grt-1223-0815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer 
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

