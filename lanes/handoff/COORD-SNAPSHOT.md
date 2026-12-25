# COORD snapshot 2026-12-25 05:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 3a4e4b37a6cf

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- KV-HGI-WIDE agent ? last post 2026-12-25 05:29 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 05:27 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 05:26 DIED
- private agent ? last post 2026-12-25 05:22 DIED
- SMELL-WATCH agent ? last post 2026-12-25 05:19 RENDER
- KVLEAF agent ? last post 2026-12-25 05:19 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 05:17 DIED
- FLEET-FIX agent ? last post 2026-12-25 05:17 KEEP-SWEEP
- CBC-RULES-1119 agent ? last post 2026-12-25 05:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-25 05:17 ALERT
- QC-REBUILD-B agent ? last post 2026-12-25 05:16 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 05:15 NOTICE
- MERGE-QUEUE-1 agent ? last post 2026-12-25 05:07 STATE
- hub-coord agent ? last post 2026-12-25 05:05 DIED
- S81-LEAF agent ? last post 2026-12-25 05:02 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 05:02 DIED
- DIE-S81 agent ? last post 2026-12-25 05:01 DIED
- SVC-LO-B agent ? last post 2026-12-25 04:59 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-25 04:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 04:52 STATE
- kw43-wave-1109n agent ? last post 2026-12-25 04:51 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 04:49 ALERT
- KV-HUBS agent ? last post 2026-12-25 04:47 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 04:44 STATUS
- S81-LEAF-LIBS agent ? last post 2026-12-25 04:37 DIED
- DIE-QC2 agent ? last post 2026-12-25 04:35 DIED
- S81-SLICE agent ? last post 2026-12-25 04:29 DIED
- SVC-LO-C agent ? last post 2026-12-25 04:27 DIED
- C1X-B agent ? last post 2026-12-25 04:20 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 04:20 DIED
- TOOLFIX-O agent ? last post 2026-12-25 04:17 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 04:13 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 03:50 ALARM
- FLEET-OPS-R agent ? last post 2026-12-25 03:47 ALERT
- PVSO agent ? last post 2026-12-25 03:39 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 03:33 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 03:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-25 03:25 NEEDS-ACTION
- S81-RTL-MAIN agent ? last post 2026-12-25 03:23 DIED
- s81 agent ? last post 2026-12-25 03:12 KIT-WAVE
- C3X-LEPE agent ? last post 2026-12-25 03:09 DIED
- DIE-KV agent ? last post 2026-12-25 02:47 DIED
- S81-STREET agent ? last post 2026-12-25 02:41 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-25 02:35 DIED
- S81-GUNIT agent ? last post 2026-12-25 02:34 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 05:30 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 152 (col_h10_r1__t1__cl95b37463__pv0713a75a, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 67 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (343.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (343.6h) · owner S81-INT-R3
- [ ] STALE.KV 61 (cores 0, types 61) · by owner: OPUS-FIX-KV-PV-R7 21, OPUS-FIX-KV-HGI-R6 16, KV-WAITBIND-R1 15, FAM-KV-IOPC-R4 2, unowned 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1109.1h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (342.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (313.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (274.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (203.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4103 commits / missing none
- TOOLS-LAG qwen_kvsys 4103 commits / missing none
- TOOLS-LAG s81 4103 commits / missing none
- TOOLS-LAG s81_head 29 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 05:05 | tolera L202.11/112 units0 free199G | loved- L110.46/96 units18 free211G | outgoi L115.95/96 units45 free231G | renewe L116.52/96 units38 free120G | civil- L85.25/96 units33 free156G | mighty L110.49/96 units19 free123G | exact- L216.72/96 units69 free267G | helped L114.02/112 units33 free207G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    05:30:34 up 62 days,  1:10, 273 users,  load average: 177.37, 173.10, 171.07

## ot-run status
    ot-run status: localhost admits 75 GB (avail 216, reserve 0, fresh 0, peak 77.3) load 177/112 waiters 2:141 GB oldest 0.1 h run 17 threads 739/112 root 91% scra
    epyc7 admits 99 GB (avail 339, reserve 112.9, fresh 0, peak 79.2) load 182/96 run 25 threads 357/96 root 74% scratch 146 GB DRAINING (146 of 150 GB, new job dir
    epyc8 admits 243 GB (avail 385, reserve 0, fresh 0, peak 1137.9) load 214/96 waiters 4:52 GB oldest 0.0 h run 58 threads 522/96 root 73% scratch 193 GB
    epyc9 admits 249 GB (avail 458, reserve 0, fresh 0, peak 429.8) load 190/96 run 55 threads 593/96 root 71% scratch 343 GB
    epyc10 admits 223 GB (avail 418, reserve 0, fresh 0, peak 317.2) load 93/96 waiters 2:90 GB oldest 0.0 h run 33 threads 593/96 root 65% scratch 159 GB
    epyc13 admits 280 GB (avail 467, reserve 39.9, fresh 69, peak 29.8) load 118/96 run 20 threads 912/96 root 49% scratch 110 GB DRAINING (110 of 150 GB, new job d
    epyc14 admits 173 GB (avail 341, reserve 0, fresh 0, peak 286.3) load 199/96 run 59 threads 656/96 root 69% scratch 220 GB
    intel3 admits 209 GB (avail 396, reserve 0, fresh 0, peak 326.5) load 123/112 run 39 threads 506/112 root 70% scratch 163 GB
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 12 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/landings/kv3_pv_v7-7649176604ab: 05:28 --disk 1 GB; no refusal on the ot

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 05:28:02 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-25 05:28:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 4103 commits / missing none
    2026-12-25 05:28:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4103 commits / missing none
    2026-12-25 05:28:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 29 commits / missing none
    2026-12-25 05:28:54 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4103 commits / missing none
    2026-12-25 05:30:37 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 100.0s (after 16 launch(es))

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 04:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1427543-1798201959 on outgoing-giraffe: rc=1 after 1125 s, ended 12:51:20, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t6_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t6_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:51 PST DIED [S81-LEAF] ot-run oth-ubuntu-2081833-1798202763 on outgoing-giraffe: rc=1 after 323 s, ended 12:51:18, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h/cen2.log, cmd: --mem 12 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h -- python3 -I /srv/opentallas-scr | class=TOOL-TRACEBACK cause=svc_hi_dsdv_svc_rs__t6 window grid+explicit UNEV
- 2026-12-25 04:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1424341-1798201956 on outgoing-giraffe: rc=1 after 1134 s, ended 12:51:27, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t7_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t7_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:52 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1421621-1798201953 on outgoing-giraffe: rc=1 after 1175 s, ended 12:52:05, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t4_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t4_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:52 PST DIED [hub-coord] ot-run oth-ubuntu-2330900-1798203116 on tolerant-swine: rc=1 after 29 s, ended 04:52:16, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/core13.log, cmd: --mem 14 --threads 4 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=TOOL-TRACEBACK cause=Error: hold_eco
- 2026-12-25 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 04:52 PST: 221 running jobs, PROGRESSING 213, PLATEAU 0, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 04:53 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2545593-1798202031 on civil-redfish: rc=1 after 1184 s, ended 12:53:17, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5_run3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5_run3 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:53 PST DIED [S81-LEAF] ot-run oth-ubuntu-1261049-1798201937 on mighty-parakeet: rc=1 after 1292 s, ended 12:53:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff2_K3.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/K3 -- sg ubuntu -c bash /srv/opent | class=DESIGN-FAIL cause=WARN DERIVEDNAME slice_station__t7__cl362204c4
- 2026-12-25 04:54 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-616207-1798201472 on loved-redfish: rc=9 after 1788 s, ended 12:54:09, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/n1.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- env TREE=tree3 REUSE=/srv/opentallas-scratch2/claude/KV-PC- | class=DESIGN-FAIL cause=BIND_RC 0
- 2026-12-25 04:54 PST DIED [S81-LEAF] ot-run oth-ubuntu-620861-1798195473 on renewed-glider: rc=3 after 7785 s, ended 12:54:11, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x/eco1.run.log, cmd: --mem 100 --threads 16 --disk 14 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x -- bash /srv/opentalla | class=DESIGN-FAIL cause=/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x alr
- 2026-12-25 04:54 PST DIED [DIE-S81] ot-run oth-ubuntu-1706164-1798203193 on tolerant-swine: rc=143 after 69 s, ended 04:54:18, log /home/ubuntu/s81kO/gallh.log, cmd: --mem 40 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/gateall_T28h -- /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 04:54 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1474022-1798202013 on outgoing-giraffe: rc=1 after 1254 s, ended 12:54:21, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4_run3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4_run3 -- env -u OT_PLAN_GATE_PRE P | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME 
- 2026-12-25 04:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2387120-1798203197 on outgoing-giraffe: rc=1 after 104 s, ended 12:54:53, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/joint/j.log, cmd: --hosts epyc8 --strict-host --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/joint -- bash j. | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./j.log: M
- 2026-12-25 04:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-1260850-1798201937 on mighty-parakeet: rc=1 after 1492 s, ended 12:57:01, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff2_A2.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/A2 -- sg ubuntu -c bash /srv/opent | class=DESIGN-FAIL cause=WARN DERIVEDNAME slice_station__t7__cl362204c4
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-4016839-1798200334 on loved-redfish: rc=1 after 3123 s, ended 12:57:24, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/v3c_t2/bind.log, cmd: --mem 60 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/v3c_t2 -- sg ubuntu -c env PYTHONDONTW | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: TIED u_rsv_04.u.g_lsx.g_
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-914345-1798201853 on loved-redfish: rc=1 after 1612 s, ended 12:57:34, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-918332-1798201856 on loved-redfish: rc=1 after 1608 s, ended 12:57:34, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-913064-1798201852 on loved-redfish: rc=1 after 1628 s, ended 12:57:48, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:59 PST DIED [SVC-LO-B] ot-run oth-ubuntu-3942830-1798200242 on loved-redfish: rc=1 after 3319 s, ended 12:59:09, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/v3c_t3/bind.log, cmd: --mem 60 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/v3c_t3 -- sg ubuntu -c env PYTHONDONTW | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: TIED u_rsv_06.u.g_lsx.g_
- 2026-12-25 05:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): kv3_bb_hgi_EN_0__1 4_1_cts [CTS] epyc9: post-CTS hold -180 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/c2_hgi_EN_0__1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets 
- 2026-12-25 05:01 PST DIED [DIE-S81] ot-run oth-ubuntu-2613368-1798203573 on outgoing-giraffe: rc=1 after 116 s, ended 13:01:17, log /srv/opentallas-scratch2/claude/DIE-S81/o/gate_pre/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-S81/o/gate_pre -- env -u OT_PLAN_GATE_PRE PYTHOND | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/
- 2026-12-25 05:01 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): glue 5_2_route [DRT] epyc13: fell < 70 % from iteration 3 to 6: 781 -> 242; render host-unfit: /srv/opentallas-scratch2 has 126 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the u
- 2026-12-25 05:01 PST DIED [S81-LEAF] ot-run oth-ubuntu-306629-1798201016 on loved-redfish: rc=3 after 2711 s, ended 13:01:56, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t60/r1.run.log, cmd: --hosts epyc7 --strict-host --mem 100 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t60 -- bash /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1.run.log: BASE-AFTER 8eec5d259
- 2026-12-25 05:02 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-2616807-1798203510 on renewed-glider: rc=137 after 219 s, ended 13:02:03 env=wave+10, log /srv/opentallas-scratch2/claude/QC-REBUILD/c4z/place2.log, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./ru
- 2026-12-25 05:02 PST DIED [S81-LEAF] ot-run oth-ubuntu-363971-1798199659 on mighty-parakeet: rc=143 after 4091 s, ended 13:02:21, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/bind_K3.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/K3 -- sg ubuntu -c bash /srv/opent | class=BIND-FAIL cause=Terminated env OT_PLAN_VALIDATE_SCOPE=type OT_BIND_
- 2026-12-25 05:02 PST SMELL [SMELL-WATCH -> S81-LEAF; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t71 4_1_cts [CTS] intel3: CTS stage 2.1 h (> 2 h); render intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t71_r2/gen/ot_s81sl_leaf__t71/smell_review/4_1_cts-1225-0500PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running 
- 2026-12-25 05:04 PST DIED [private] ot-run oth-ubuntu-241619-1798200619 on renewed-glider: rc=1 after 3228 s, ended 13:04:03, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q11__cl49ae4555/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q11__cl49ae4555/j --mem  | class=NO-PATTERN cause=ot-run: io press
- 2026-12-25 05:04 PST SMELL [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 kit-class(es): ot_s81sl_kv_leaf__t2 port_bind [SILENT] epyc14: log silent 1.0 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/kvF11i/gen/ot_s81sl_kv_leaf__t2/smell_review/port_bind-1225-0500PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-25 05:05 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: cbn_q00 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/cbn_q00__cldbcda913_1225032152/gen/cbn_q00__cldbcda913/vis_review/place-gp-1225-0500PST (floorplan.png, density.png, S
- 2026-12-25 05:05 PST DIED [hub-coord] ot-run oth-ubuntu-2866163-1798203899 on tolerant-swine: rc=1 after 48 s, ended 05:05:41, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreproof_old.log, cmd: --mem 20 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=SETUP cause=FileNotFoundError
- 2026-12-25 05:05 PST DIED [hub-coord] ot-run oth-ubuntu-2866152-1798203899 on tolerant-swine: rc=1 after 51 s, ended 05:05:44, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreproof_new.log, cmd: --mem 20 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=SETUP cause=FileNotFoundError
- 2026-12-25 05:05 PST DIED [hub-coord] ot-run oth-ubuntu-2866162-1798203899 on tolerant-swine: rc=1 after 51 s, ended 05:05:44, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/coreproof_eco.log, cmd: --mem 20 --threads 4 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=SETUP cause=FileNotFoundError
- 2026-12-25 05:06 PST RENDER [SMELL-WATCH -> S81-INT-R3, SVC-LO-C, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: phy_bridge__eng GRT on intel2: intel2:/srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/cts_engw/phy_bridge__eng/vis_review/grt-1225-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-25 05:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 05:10 PST DIED [KV-HG] ot-run oth-ubuntu-2505470-1798204209 on loved-redfish: rc=1 after 21 s, ended 13:10:26, log /srv/opentallas-scratch2/claude/KV-HG/bench_ectl/c48.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/bench_ectl --mem 16 --threads 8 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./b48/x48_asbuilt.log: - Verilator: cpu 13.304 
- 2026-12-25 05:11 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 13:11Z: MemAvailable 444 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 05:15 PST DIED [KV-HG] ot-run oth-ubuntu-1898496-1798203321 on loved-redfish: rc=143 after 1196 s, ended 13:15:10, log /srv/opentallas-scratch2/claude/KV-HG/bench_ectl/hx.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/bench_ectl --mem 40 --threads 8 -- bash /srv/opentallas-scratch2/cla | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./b48/x48
- 2026-12-25 05:15 PST NOTICE [NOPROG-WATCHDOG -> SIGN-QC-QFD-OWN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-KRUN-2/cl89a/pack/odb (epyc13 oth-ubuntu-662710-1798160958 otrun, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP ot
- 2026-12-25 05:16 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3715914-1798204577 on renewed-glider: rc=3 after 12 s, ended 13:16:23, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_tx-530beb43933b/rb.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_tx-530beb43933b --mem 18 --threads 6 -- pytho | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: RO
- 2026-12-25 05:16 PST DIED [private] ot-run oth-ubuntu-233672-1798200614 on renewed-glider: rc=1 after 3990 s, ended 13:16:37, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q01__cld9ff4c40/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbn_q01__cld9ff4c40/j --mem  | class=NO-PATTERN cause=ot-run: io press
- 2026-12-25 05:16 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-3421764-1798204583 on outgoing-giraffe: rc=14 after 38 s, ended 13:16:52, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/kit_v4g/place.log, cmd: --mem 17 --threads 6 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/kit_v4g/launch2/gen/coll_core --stage /srv/opentallas-s | class=SETUP cause=OT-RUN-EVIDENCE ./env_provenance_check
- 2026-12-25 05:17 PST ALERT [VIEW-CANARY -> COORD, QC-HEAD-LANE, QC-PUB] 1 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_compute/qfd_dv_s5_sc2_leaf_dn0
- 2026-12-25 05:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 05:17 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): iqf__t1-36c61bad9f9c ports_tt [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 05:17 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2126): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-
- 2026-12-25 05:17 PST DIED [KV-PC-ROWS] ot-run otrun-loved-redfish-2781722 on loved-redfish: rc=78 after 8 s, ended 13:17:34, log none, cmd: --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- python3 -B /srv/opentallas-scratch2/claude/KV-PC-ROWS/rows/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-PC-ROWS/rows/p5.json; NOT-RUN SETUP m
- 2026-12-25 05:18 PST SMELL [SMELL-WATCH -> QC-REBUILD; cc COORD] 1 kit-class(es): tmpwiu__1hz lb_1995_1995 [SILENT] epyc14: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 05:18 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3522344-1798204729 on outgoing-giraffe: rc=3 after 13 s, ended 13:18:55, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_queue-13bf032b0279/rb.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_queue-13bf032b0279 --mem 18 --threads 6 -- py | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.lo
- 2026-12-25 05:19 PST DIED [KVLEAF] ot-run otrun-renewed-glider-3834221 on renewed-glider: rc=78 after 7 s, ended 13:19:01 env=wave+4, log none, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KVLEAF/fg --mem 4 --threads 1 -- python3 -I bench.py fg_old.py /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KVLEAF/fg/oldnogc.json
- 2026-12-25 05:19 PST DIED [KVLEAF] ot-run otrun-renewed-glider-3841646 on renewed-glider: rc=78 after 5 s, ended 13:19:07 env=wave+4, log none, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KVLEAF/fg --mem 4 --threads 1 -- python3 -I bench.py fg_old.py /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KVLEAF/fg/oldprof.json
- 2026-12-25 05:19 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): t1q00 4_1_cts [CTS] epyc7: CTS stage 2.2 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/QC-REBUILD-3/t1q00/gen/cbf_q00_s2/smell_review/4_1_cts-1225-0517PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 05:19 PST DIED [private] ot-run oth-ubuntu-977332-1798202925 on tolerant-swine: rc=143 after 1866 s, ended 05:19:47, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/QC-SIGN-B/npscan/out, cmd: --hosts tolerant-swine --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/npscan/j --mem 32 --threads 2 --max-wait 14400  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-25 05:19 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-LEAF, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: ot_s81sl_leaf__t27 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/place-gp-1225-0515PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your 
- 2026-12-25 05:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 239 containers {'NO-PROGRESS': 1, 'NO-DATA': 40, 'YOUNG': 178, 'KEEP': 8, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 12.0 h] REPORT-ONLY: lane-own kit (Q
- 2026-12-25 05:15 PST NOTICE [NOPROG-WATCHDOG -> SIGN-QC-QFD-OWN] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/QC-KRUN-2/cl89a/pack/odb (epyc13 oth-ubuntu-662710-1798160958 otrun, job 12.1 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (5/5 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post KEEP ot
- 2026-12-25 05:22 PST DIED [private] ot-run oth-ubuntu-1956319-1798202619 on outgoing-giraffe: rc=1 after 2365 s, ended 13:22:56, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_f1316359/cbx_q10__cl89936551_h/submit.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_f1316359/cbx_q10__cl89936551_h/j --mem 44 --th | class=NO-PATTERN cause=ot-run: io 
- 2026-12-25 05:26 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3089951-1798191641 on civil-redfish: rc=3 after 13578 s, ended 13:26:53, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol --mem 64 --threads 8 -- python3 -I /srv/opentallas-scratch3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/rb/check.log
- 2026-12-25 05:27 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-8289-1798205202 on renewed-glider: rc=1 after 28 s, ended 13:27:02, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/startv6k/job.log, cmd: --mem 40 --threads 4 --disk 1 --hosts epyc9 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/startv6k -- bash start6k.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job.log: START6K rc=1 f"more flops ({
- 2026-12-25 05:29 PST DIED [KV-HGI-WIDE] ot-run otrun-renewed-glider-100813 on renewed-glider: rc=78 after 5 s, ended 13:29:08, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11.log, cmd: --hosts epyc9 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11 -- bash /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-25 05:29 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-119017-1798205364 on renewed-glider: rc=2 after 9 s, ended 13:29:27, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11.log, cmd: --hosts epyc9 --strict-host --mem 20 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_r11 -- bash /srv/opentallas-scratc | class=NO-PATTERN cause=OUTDIR exists: /srv/opentallas-scratch2/claude/KV-HGI-WI

