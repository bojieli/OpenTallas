# COORD snapshot 2026-12-25 08:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7965183a05b9

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- hub-coord agent ? last post 2026-12-25 08:13 DIED
- private agent ? last post 2026-12-25 08:12 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET
- S81-LEAF-LIBS agent ? last post 2026-12-25 08:12 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 08:11 DIED
- FLEET-FIX agent ? last post 2026-12-25 08:10 FLEET-FIX
- C1X-A agent ? last post 2026-12-25 08:09 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 08:08 DIED
- COUNT agent ? last post 2026-12-25 08:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 08:07 STATE
- S81-LEAF agent ? last post 2026-12-25 08:06 DIED
- KV-HUBS agent ? last post 2026-12-25 08:03 DIED
- SMELL-WATCH agent ? last post 2026-12-25 08:01 RENDER
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- TOOLFIX agent ? last post 2026-12-25 07:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 07:55 DIED
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 07:52 STATE
- HEAD-REBUILD agent ? last post 2026-12-25 07:52 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 07:51 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-25 07:50 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 07:49 STATUS
- HEAD-DRC-FIX agent ? last post 2026-12-25 07:45 DIED
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-25 07:39 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-25 07:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT
- NOPROG-WATCHDOG agent ? last post 2026-12-25 07:00 STATE
- S81-RTL-MAIN agent ? last post 2026-12-25 06:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 06:46 ALARM
- SVC-RTL agent ? last post 2026-12-25 06:33 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 06:08 DIED
- S81-LEPW-ROW agent ? last post 2026-12-25 06:08 DIED
- TOOLFIX-HELPER agent ? last post 2026-12-25 06:08 DIED
- FLEET-OPS-R agent ? last post 2026-12-25 06:02 ALERT
- DRC-TRUTH-POOL agent ? last post 2026-12-25 05:55 DIED
- DIE-S81 agent ? last post 2026-12-25 05:41 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-25 05:38 DIED
- KVLEAF agent ? last post 2026-12-25 05:19 DIED
- VIEW-CANARY agent ? last post 2026-12-25 05:17 ALERT
- QC-REBUILD-B agent ? last post 2026-12-25 05:16 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 08:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 73 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (346.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.4h) · owner S81-INT-R3
- [ ] STALE.KV 67 (cores 0, types 67) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 13, unowned 3, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1111.8h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (345h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (316.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4157 commits / missing none
- TOOLS-LAG qwen_kvsys 4157 commits / missing none
- TOOLS-LAG s81 4157 commits / missing none
- TOOLS-LAG s81_head 83 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 08:05 | tolera L76.93/112 units0 free136G | loved- L57.89/96 units15 free166G | outgoi L65.51/96 units27 free125G | renewe L84.07/96 units23 free116G | civil- L78.77/96 units28 free118G | mighty L47.81/96 units19 free241G | exact- L68.73/96 units30 free100G | helped L127.77/112 units26 free125G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    08:15:20 up 62 days,  3:55, 236 users,  load average: 85.35, 78.49, 71.60

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 99 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 388 GB (avail 614, reserve 151.7, fresh 0, peak 25.1) load 57/96 run 22 threads 269/96 root 74% scratch 149 GB DRAINING (149 of 150 GB, new job dir
    epyc8 admits 271 GB (avail 430, reserve 0, fresh 0, peak 399.1) load 56/96 run 23 threads 377/96 root 73% scratch 129 GB
    epyc9 admits 446 GB (avail 576, reserve 0, fresh 0, peak 519.6) load 78/96 run 27 threads 490/96 root 72% scratch 106 GB DRAINING (106 of 150 GB, new job dirs r
    epyc10 admits 264 GB (avail 390, reserve 0, fresh 0, peak 644.9) load 90/96 run 29 threads 618/96 root 65% scratch 136 GB DRAINING (136 of 150 GB, new job dirs 
    epyc13 admits 93 GB (avail 423, reserve 205, fresh 0, peak 76.3) load 107/96 run 37 threads 968/96 root 55% scratch 300 GB
    epyc14 admits 273 GB (avail 495, reserve 0, fresh 0, peak 446.2) load 65/96 run 34 threads 481/96 root 70% scratch 129 GB
    intel3 admits 266 GB (avail 484, reserve 0, fresh 0, peak 399.4) load 154/112 run 31 threads 494/112 root 70% scratch 123 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 08:14:40 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 08:14:40 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 08:15:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 4167 commits / missing none
    2026-12-25 08:15:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4167 commits / missing none
    2026-12-25 08:15:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 93 commits / missing none
    2026-12-25 08:15:12 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4167 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 07:45 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1720349-1798202342 on outgoing-giraffe: rc=1 after 11172 s, ended 15:45:07, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pv5e/dt.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pv5e --mem 82 --threads 16 -- env OT_LANE=DRC-FIX OT_DRC_TRUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt.log: DRC_TRUTH markers 1916 
- 2026-12-25 07:45 PST DIED [S81-LEAF] ot-run oth-ubuntu-543922-1798213513 on renewed-glider: rc=1 after 5 s, ended 15:45:15, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t59.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t59.l
- 2026-12-25 07:45 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbx_q10__cl89936551 deck_pin [SILENT] epyc10: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 07:46 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc10: log silent 3.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 07:46 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 07:49 PST DIED [hub-coord] ot-run oth-ubuntu-871602-1798188322 on tolerant-swine: rc=1 after 27883 s, ended 07:49:05, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h10_r2__t1__cl99efd374__pv1619ecc6.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__cl99efd374__pv1619ecc6 --hosts epyc9 - | cl
- 2026-12-25 07:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 07:50 PST DIED [S81-SLICE] ot-run oth-ubuntu-2438690-1798213796 on mighty-parakeet: rc=1 after 9 s, ended 15:50:01, log /srv/opentallas-scratch2/claude/S81-SLICE/enge2/newreg.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/enge2 -- bash /srv/opentallas-scratch2/cla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./newreg.log: [ERROR STA-2600] -filt
- 2026-12-25 07:50 PST DIED [C1X-A] ot-run oth-ubuntu-2387412-1798213792 on tolerant-swine: rc=1 after 32 s, ended 07:50:20, log none, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 30 --threads 2 -- docker run --rm --network none --memory 30g -u 1000:1 | class=DESIGN-FAIL cause=./rb/route_binding.1caa03fa8ba4b209.check/check.log: Completing 80% with 1221 violations.
- 2026-12-25 07:50 PST DIED [S81-SLICE] ot-run oth-ubuntu-2449155-1798213812 on mighty-parakeet: rc=1 after 10 s, ended 15:50:20, log /srv/opentallas-scratch2/claude/S81-SLICE/enge2/newreg.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/enge2 -- bash /srv/opentallas-scratch2/cla | class=TOOL-TRACEBACK cause=Error: newreg.tcl, 19 instance objects do not have 
- 2026-12-25 07:50 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-2426065-1798213747 on ubuntu: rc=1 after 97 s, ended 07:50:35, log /tmp/claude-1000/s/119614727096/scratchpad/wv.log, cmd: --mem 24 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/sim3 -- bash /srv/opentallas-scratch2/claude/S81-S | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./wv.log: Exit status: 0; job log tail: ./wv.log: Fi
- 2026-12-25 07:51 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-3666935-1798213857 on loved-redfish: rc=1 after 14 s, ended 15:51:06, log none, cmd: --mem 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- bash /srv/opentallas-scratch2/claude/KV-PC-ROWS/v2/post_n6. | class=NO-LOG cause=rc 1 after 14 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 07:51 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3211269-1798199114 on renewed-glider: rc=137 after 14799 s, ended 15:51:38, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1225021141/grt_run.log, cmd: --mem 48 --threads 8 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/kw43-wa
- 2026-12-25 07:51 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2027824-1798213897 on civil-redfish: rc=2 after 11 s, ended 15:51:44, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/dsfd_cfifo_crs4/otrun.log, cmd: --mem 16 --threads 4 --hosts civil-redfish --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/dsfd_cfifo_crs4 -- env LM | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco1.log: Exit s
- 2026-12-25 07:52 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-765543-1798213925 on renewed-glider: rc=10 after 22 s, ended 15:52:23, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1225021141/grt_run.log, cmd: --mem 48 --threads 8 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/kw43-wave-11
- 2026-12-25 07:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 07:52 PST: 97 running jobs, PROGRESSING 88, PLATEAU 1, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-hos
- 2026-12-25 07:52 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3916074-1798213822 on outgoing-giraffe: rc=2 after 140 s, ended 15:52:37, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye1/otrun.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye1 -- bash / | class=BIND-FAIL cause=OT-RUN-EVIDEN
- 2026-12-25 07:53 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-818270 on renewed-glider: rc=78 after 1 s, ended 15:53:36, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gateb_eng.out, cmd: --hosts epyc9 --strict-host --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gateb_eng -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (144
- 2026-12-25 07:53 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-818272 on renewed-glider: rc=78 after 1 s, ended 15:53:36, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gateb_812.out, cmd: --hosts epyc9 --strict-host --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gateb_812 -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (144
- 2026-12-25 07:53 PST DIED [C1X-A] ot-run oth-ubuntu-2575386-1798213928 on tolerant-swine: rc=1 after 97 s, ended 07:53:43, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/m11c.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 30 --threads 2 -- docker run --rm --network none --memory 30g -u 1000:1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g/m11c.log: TypeError: dbWireDecoder.getRect
- 2026-12-25 07:53 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-2453976-1798204143 on loved-redfish: rc=5 after 9892 s, ended 15:53:45, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t60/r2.run.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/t60 --mem 100 --threads 16 -- bash /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r2.run.log: BASE-AFTER 8ee
- 2026-12-25 07:54 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2091): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-
- 2026-12-25 07:54 PST DIED [S81-SLICE] ot-run oth-ubuntu-2540569-1798213975 on mighty-parakeet: rc=2 after 86 s, ended 15:54:16, log /srv/opentallas-scratch2/claude/S81-SLICE/enge3/synth.log, cmd: --mem 40 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/enge3 -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./synth.log: make: *** [Makefile:308: /w
- 2026-12-25 07:54 PST DIED [hub-coord] ot-run oth-ubuntu-849920-1798214061 on tolerant-swine: rc=1 after 5 s, ended 07:54:23, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r2__t1__clce45cab5__pvf390b1f5.route.log, cmd: --mem 72 --threads 16 --disk 20 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r2__t1__clce45cab5__pvf390b1f5 --hosts epyc9 --  | class=D
- 2026-12-25 07:54 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-3393464-1798210677 on renewed-glider: rc=143 after 3404 s, ended 15:54:38 env=wave+2, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/kits/v8r13/place16.log, cmd: --hosts epyc9 --strict-host --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/kits/v8r13/gen -- env OT_LEC_ASYNC= | class=CANCEL cause=SIGTERM (rc 143): cancelled o
- 2026-12-25 07:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-881540-1798214105 on renewed-glider: rc=12 after 7 s, ended 15:55:09 env=wave+2, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/kits/v8r13/place16b.log, cmd: --hosts epyc9 --strict-host --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/kits/v8r13/gen -- env OT_LEC_ASYNC= | class=NO-PATTERN cause=RESYNTH-GUARD: make goal plac
- 2026-12-25 07:55 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2179761-1798214116 on civil-redfish: rc=2 after 24 s, ended 15:55:36, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/dsfd_bf_front_roots/otrun.log, cmd: --mem 24 --threads 4 --hosts civil-redfish --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/dsfd_bf_front_roots -- en | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco0.log: Ex
- 2026-12-25 07:56 PST DIED [TOOLFIX] ot-run oth-ubuntu-900048-1798214128 on renewed-glider: rc=2 after 47 s, ended 15:56:10, log /srv/opentallas-scratch2/claude/TOOLFIX-O/gt/t12_ce5e6d959f41/bind.log, cmd: --mem 75 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/gt/t12_ce5e6d959f41 -- sg ubuntu -c env PYT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_pre
- 2026-12-25 07:56 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-938715 on renewed-glider: rc=78 after 1 s, ended 15:56:22, log /srv/opentallas-scratch3/claude/PHY-BRIDGE/gateb_eng.out, cmd: --hosts epyc9 --strict-host --mem 40 --threads 8 --dir /srv/opentallas-scratch3/claude/PHY-BRIDGE/gateb_eng -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (0 of 1
- 2026-12-25 07:56 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-938724 on renewed-glider: rc=78 after 1 s, ended 15:56:22, log /srv/opentallas-scratch3/claude/PHY-BRIDGE/gateb_812.out, cmd: --hosts epyc9 --strict-host --mem 40 --threads 8 --dir /srv/opentallas-scratch3/claude/PHY-BRIDGE/gateb_812 -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (0 of 1
- 2026-12-25 07:58 PST DIED [COUNT] ot-run oth-ubuntu-3753276-1798213961 on loved-redfish: rc=3 after 331 s, ended 15:58:07, log /srv/opentallas-scratch2/claude/COUNT/pinscan_fw2/run.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pinscan_fw2 --mem 60 --threads 1 -- docker run --rm --network none - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: ODB_SHORT_SCAN FAIL COUNT-MISMATC
- 2026-12-25 07:58 PST DIED [hub-coord] ot-run oth-ubuntu-3981381-1798214312 on tolerant-swine: rc=4 after 29 s, ended 07:58:50, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/unit_pv4754d912.log, cmd: --mem 44 --threads 8 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r2__t1__clce45cab5__pv4754d912 --hosts epyc7 -- en | class=TOOL-TRACEBACK cause=OT-RUN
- 2026-12-25 07:59 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1636893-1798202218 on renewed-glider: rc=137 after 12128 s, ended 15:59:00 env=wave+10, log /srv/opentallas-scratch2/claude/QC-REBUILD/c4w/cts.log, cmd: --mem 48 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run
- 2026-12-25 07:59 PST DIED [S81-LEAF] ot-run oth-ubuntu-2716451-1798214313 on mighty-parakeet: rc=7 after 43 s, ended 15:59:11, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958.log, cmd: --mem 75 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958 -- bash /srv/opentall | class=TOOL-TRACEBACK cause=15:59Z STOP jogchk: KeyError: 'K' | evidence
- 2026-12-25 08:00 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbn_q00__cld7bf7197 deck_pin [SILENT] epyc10: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 08:01 PST RENDER [SMELL-WATCH -> S81-LEAF; cc COORD] 2 checkpoint render(s) started: ot_s81sl_leaf__t27 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch3/claude/S81-LEAF/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/place-gp-1225-0800PST | ot_s81sl_leaf__t34 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t34_r2/gen/ot_s81sl_leaf__t34/vis_review/place
- 2026-12-25 08:02 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-14758-1798214316 on outgoing-giraffe: rc=1 after 221 s, ended 16:02:14, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye2/otrun.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye2 -- bash / | class=TOOL-TRACEBACK cause=OT-RUN-EVI
- 2026-12-25 08:03 PST DIED [hub-coord] ot-run oth-ubuntu-1831615-1798188179 on tolerant-swine: rc=1 after 30759 s, ended 08:03:40, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h10_r2__t1__clac068e56.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__clac068e56 --hosts epyc14 -- env OT_ST | class=DESIGN-
- 2026-12-25 08:03 PST DIED [KV-HUBS] ot-run oth-ubuntu-2498716-1798214632 on civil-redfish: rc=125 after 7 s, ended 16:03:55, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/v2/geom.log, cmd: --hosts epyc10 --strict-host --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/v2/geom -- bash /srv/opentall | class=SETUP cause=tail: cannot open '/srv/opentallas-scratch2/claude/KV-H
- 2026-12-25 08:05 PST DIED [S81-LEAF] ot-run oth-ubuntu-2914382-1798214670 on mighty-parakeet: rc=143 after 78 s, ended 16:05:45, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958d.log, cmd: --mem 75 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958d -- env RTF=RT.d050 b | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evi
- 2026-12-25 08:05 PST DIED [S81-LEAF] ot-run oth-ubuntu-2789330-1798214436 on mighty-parakeet: rc=143 after 312 s, ended 16:05:45, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958.check.log, cmd: --mem 20 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958 -- env RTF=RT.ce5e CH | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 08:05 PST DIED [hub-coord] ot-run oth-ubuntu-1975904-1798190369 on tolerant-swine: rc=1 after 24388 s, ended 08:05:52, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p4__t1__clcb2fbfe8__pvec137455.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p4__t1__clcb2fbfe8__pvec137455 --hosts epyc1 |
- 2026-12-25 08:06 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-281375-1798214712 on outgoing-giraffe: rc=143 after 54 s, ended 16:06:01, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/step2.log, cmd: --mem 10 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row --hosts epyc8 -- bash step2.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-GUNIT (ot-heavy-stop, 
- 2026-12-25 08:06 PST DIED [S81-LEAF] ot-run oth-ubuntu-2981529-1798214786 on mighty-parakeet: rc=7 after 19 s, ended 16:06:42, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/kvt4.log, cmd: --mem 75 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/kvt4 -- env RTF=RT.d050 bash / | class=DESIGN-FAIL cause=SWITCH FAIL ['OT_S81SL_VP_CFX', 'OT_S81_VN_CONST_ZE
- 2026-12-25 08:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 08:08 PST DIED [COUNT] ot-run oth-ubuntu-17176-1798214593 on loved-redfish: rc=1 after 292 s, ended 16:08:01, log /srv/opentallas-scratch2/claude/COUNT/pinscan_fw2/run.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pinscan_fw2 --mem 60 --threads 1 -- docker run --rm --network none - | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: KeyError: 'bus' | evidence=./run
- 2026-12-25 08:08 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-265856-1798214691 on outgoing-giraffe: rc=2 after 240 s, ended 16:08:47, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye3/otrun.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye3 -- bash / | class=NO-PATTERN cause=OT-RUN-EVIDEN
- 2026-12-25 08:09 PST DIED [private] ot-run oth-ubuntu-972813-1798214221 on renewed-glider: rc=1 after 722 s, ended 16:09:00, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_k_cbf_q00_s2.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_LANE=QC-RE | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/o
- 2026-12-25 08:09 PST DIED [private] ot-run oth-ubuntu-972503-1798214221 on renewed-glider: rc=1 after 725 s, ended 16:09:03, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_k_cbf_q01_s2.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_LANE=QC-RE | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/o
- 2026-12-25 08:09 PST DIED [C1X-A] ot-run oth-ubuntu-3897369-1798214948 on tolerant-swine: rc=3 after 37 s, ended 08:09:41, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/fix969.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 30 --threads 2 -- docker run --rm --network none --memory 30g -u 1000:1 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g/fix969.log: Components of this program may b
- 2026-12-25 08:10 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 16:10Z: MemAvailable 445 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 08:10 PST DIED [private] ot-run oth-ubuntu-1153629-1798214417 on renewed-glider: rc=1 after 630 s, ended 16:10:42, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/v5kbind/slw_su_c__cl19bb38ef/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/su3tree -- env OT_LANE=QC-RE | class=NO-PATTERN cause=bind: plan_gate_pre LIST 
- 2026-12-25 08:10 PST DIED [private] ot-run oth-ubuntu-1153051-1798214417 on renewed-glider: rc=1 after 634 s, ended 16:10:46, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/v5kbind/sle_su_c/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/su3tree -- env OT_LANE=QC-RE | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /
- 2026-12-25 08:11 PST DIED [private] ot-run oth-ubuntu-1153513-1798214417 on renewed-glider: rc=1 after 654 s, ended 16:11:06, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/v5kbind/slw_su_c__cl92142dac/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/su3tree -- env OT_LANE=QC-RE | class=NO-PATTERN cause=bind: plan_gate_pre LIST 
- 2026-12-25 08:11 PST DIED [S81-SLICE-GUNIT] ot-run otrun-outgoing-giraffe-515810 on outgoing-giraffe: rc=78 after 4 s, ended 16:11:22, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/tabI.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row --hosts epyc8 -- bash /srv/opentallas-scratch2/claude/DIE-S81 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/o
- 2026-12-25 08:12 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 10201 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md PLACE-MEM.tsv autopilot/kit_wave_blocked.tsv bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DI
- 2026-12-25 08:12 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1675455-1798215122 on renewed-glider: rc=1 after 14 s, ended 16:12:10, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x/eco3_run.txt, cmd: --mem 80 --threads 32 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x -- bash /srv/opentallas-scratch2/ | class=DESIGN-FAIL cause=hold_eco_internal_run: refusing, this job's me
- 2026-12-25 08:12 PST DIED [private] ot-run oth-ubuntu-1153711-1798214417 on renewed-glider: rc=1 after 750 s, ended 16:12:42, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/q00ctl/bind_v5k.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/q00ctl/repo2 -- env OT_LANE=QC-REBUILD-B O | class=NO-PATTERN cause=bind: plan_gate_pre LIST REMAP-BASE /srv/op
- 2026-12-25 08:13 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3256743-1798215212 on mighty-parakeet: rc=1 after 5 s, ended 16:13:34, log /srv/opentallas-scratch2/claude/SVC-LO-C/row/w1_fin.log, cmd: --mem 16 --threads 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/row -- bash /srv/opentallas-scratch2/claude | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./w1_fin.log: KeyError: 'die' | evidence
- 2026-12-25 08:13 PST DIED [hub-coord] ot-run oth-ubuntu-4041350-1798215193 on tolerant-swine: rc=1 after 40 s, ended 08:13:48, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/rep2_pv082a7609.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv082a7609 --hosts intel3 -- env OT_ | class=NO-PATTERN cause=REP2 col_h

