# COORD snapshot 2026-12-25 09:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b6a5fcb1c17f

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- KV-HUB-HGI agent ? last post 2026-12-25 08:59 DIED
- hub-coord agent ? last post 2026-12-25 08:58 DIED
- SVC-RTL agent ? last post 2026-12-25 08:58 DIED
- KV-HUBS agent ? last post 2026-12-25 08:57 DIED
- FLEET-FIX agent ? last post 2026-12-25 08:57 KEEP-SWEEP
- S81-STREET agent ? last post 2026-12-25 08:56 DIED
- DRC-FIX agent ? last post 2026-12-25 08:56 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 08:55 DIED
- S81-LEAF agent ? last post 2026-12-25 08:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 08:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 08:50 STATUS
- S81-SLICE-GUNIT agent ? last post 2026-12-25 08:50 DIED
- C1X-A agent ? last post 2026-12-25 08:47 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 08:46 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 08:46 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 08:45 STATE
- S81-LEAF-RING agent ? last post 2026-12-25 08:37 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 08:34 DIED
- SVC-HI agent ? last post 2026-12-25 08:34 DIED
- DIE-S81 agent ? last post 2026-12-25 08:31 DIED
- SMELL-WATCH agent ? last post 2026-12-25 08:30 SMELL
- KV-PC-ROWS agent ? last post 2026-12-25 08:29 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 08:29 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 08:26 ALERT
- KV-PV-REBUILD agent ? last post 2026-12-25 08:20 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-25 08:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 08:17 HOURLY
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- private agent ? last post 2026-12-25 08:12 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET
- COUNT agent ? last post 2026-12-25 08:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 08:07 STATE
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- TOOLFIX agent ? last post 2026-12-25 07:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 07:55 DIED
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 07:52 DIED
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-25 07:39 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT
- S81-RTL-MAIN agent ? last post 2026-12-25 06:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 06:46 ALARM
- S81-LEPW-ROW agent ? last post 2026-12-25 06:08 DIED
- TOOLFIX-HELPER agent ? last post 2026-12-25 06:08 DIED
- FLEET-OPS-R agent ? last post 2026-12-25 06:02 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 09:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 75 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (347.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (347.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (347.1h) · owner S81-INT-R3
- [ ] STALE.KV 70 (cores 1, types 69) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 15, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1112.6h) · owner FAM-KV-HROOT-R1
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (347.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (345.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (317.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4177 commits / missing none
- TOOLS-LAG qwen_kvsys 4177 commits / missing none
- TOOLS-LAG s81 4177 commits / missing none
- TOOLS-LAG s81_head 103 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 08:05 | tolera L76.93/112 units0 free136G | loved- L57.89/96 units15 free166G | outgoi L65.51/96 units27 free125G | renewe L84.07/96 units23 free116G | civil- L78.77/96 units28 free118G | mighty L47.81/96 units19 free241G | exact- L68.73/96 units30 free100G | helped L127.77/112 units26 free125G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    09:00:28 up 62 days,  4:40, 231 users,  load average: 132.04, 115.83, 98.40

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 85 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 387 GB (avail 683, reserve 222.3, fresh 20, peak 5.7) load 57/96 run 16 threads 173/96 root 79% scratch 144 GB DRAINING (144 of 150 GB, new job dir
    epyc8 admits 276 GB (avail 431, reserve 0, fresh 0, peak 446.9) load 69/96 run 28 threads 377/96 root 73% scratch 83 GB DRAINING (83 of 90 GB, new job dirs refu
    epyc9 admits 568 GB (avail 720, reserve 0, fresh 0, peak 243.3) load 64/96 waiters 1:12 GB oldest 0.0 h run 15 threads 228/96 root 76% scratch 64 GB DRAINING (6
    epyc10 admits 0 GB (avail 47, reserve 0, fresh 0, peak 209.1) load 142/96 waiters 3:31 GB oldest 0.1 h run 53 threads 838/96 root 65% scratch 129 GB DRAINING (1
    epyc13 admits 121 GB (avail 406, reserve 161, fresh 0, peak 75) load 145/96 waiters 1:200 GB oldest 0.0 h run 41 threads 992/96 root 61% scratch 272 GB
    epyc14 admits 381 GB (avail 661, reserve 0, fresh 0, peak 416.1) load 125/96 run 29 threads 534/96 root 70% scratch 80 GB DRAINING (80 of 90 GB, new job dirs re
    intel3 admits 454 GB (avail 620, reserve 0, fresh 0, peak 369) load 108/112 run 24 threads 445/112 root 71% scratch 94 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 19 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE: 08:55 --disk 1 GB; localhost: scratch disk /srv/opentallas-scratch2 has

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 08:56:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 4177 commits / missing none
    2026-12-25 08:56:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 103 commits / missing none
    2026-12-25 08:56:02 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 4177 commits / missing none
    2026-12-25 08:57:13 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 67.7s (after 0 launch(es))
    2026-12-25 08:57:14 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 08:57:27 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 347.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 347.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 08:16 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-695417-1798215319 on outgoing-giraffe: rc=137 after 88 s, ended 16:16:43, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/syn5.log, cmd: --mem 17 --threads 6 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=OOM cause=4.2. Executing MEMORY_MAP pass (converting memori
- 2026-12-25 08:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 08:17 PST DIED [hub-coord] ot-run oth-ubuntu-555015-1798186241 on tolerant-swine: rc=1 after 29206 s, ended 08:17:14, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p5__t1__pvf71da13a.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf71da13a --hosts epyc7 -- env OT_S | class=DESIGN
- 2026-12-25 08:17 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-493525-1798215040 on outgoing-giraffe: rc=1 after 415 s, ended 16:17:29, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye4/otrun.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/trial_DO_NOT_COUNT_pv3q8_v3Ye4 -- bash / | class=TOOL-TRACEBACK cause=OT-RUN-EV
- 2026-12-25 08:19 PST DIED [S81-GUNIT-SCAN] ot-run otrun-ubuntu-2273290 on ubuntu: rc=78 after 0 s, ended 08:19:56, log /tmp/claude-1000/s/119614727096/scratchpad/run60.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /dev/shm/claude/S81-GUNIT-SCAN-t60 -- bash /dev/shm/claude/S81-GUNIT-SCAN-t60/run.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/claude/S81-GUNIT-SCAN-t60 is under /dev/shm, a RAM filesystem (its re
- 2026-12-25 08:19 PST DIED [S81-STREET] ot-run oth-ubuntu-323636-1798215040 on loved-redfish: rc=7 after 562 s, ended 16:19:55, log /srv/opentallas-scratch2/claude/S81-STREET/b1/t28/run28.log, cmd: --mem 75 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/b1/t28 -- sg ubuntu -c bash /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run28.log: FAIL landing setup ok; la
- 2026-12-25 08:20 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3461142-1798215599 on loved-redfish: rc=97 after 6 s, ended 16:20:02 env=wave+10, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v1nW12_pv_1225/place.live.log, cmd: --mem 72 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v1nW12_pv_1225/c5_v1n_v1nW12m/gen/kv3_pv_v1n --hosts epyc13 --stage | class=DESIGN-FAIL cause=KW_RT_TOOLS FAIL: die t
- 2026-12-25 08:20 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-905322-1798215619 on outgoing-giraffe: rc=143 after 17 s, ended 16:20:32, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/bench5m.log, cmd: --mem 14 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=CANCEL cause=OT-RUN-EVIDENCE ./bench5m.log: Terminated t
- 2026-12-25 08:21 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-2022373-1798215646 on renewed-glider: rc=1 after 26 s, ended 16:21:08, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/cmap_iq/run.log, cmd: --mem 30 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cmap-cma | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments 
- 2026-12-25 08:21 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3112014-1798215648 on civil-redfish: rc=1 after 44 s, ended 16:21:27, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/cmap_kv/run.log, cmd: --mem 30 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cmap-cm | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments f
- 2026-12-25 08:22 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-2070005-1798215736 on renewed-glider: rc=1 after 25 s, ended 16:22:36, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/cmap_iq/run.log, cmd: --mem 30 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cmap-cma | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments 
- 2026-12-25 08:22 PST DIED [C1X-A] ot-run oth-ubuntu-602639-1798215731 on tolerant-swine: rc=1 after 275 s, ended 08:22:42, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/fix969.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 30 --threads 2 -- docker run --rm --network none --memory 30g -u 1000:1 | class=RAIL-KILL cause=ot-run: PIN-WAIT: pinned localhost admits no job now (localhost: 
- 2026-12-25 08:22 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3171373-1798215738 on civil-redfish: rc=1 after 38 s, ended 16:22:51, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/cmap_kv/run.log, cmd: --mem 30 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cmap-cm | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments f
- 2026-12-25 08:23 PST DIED [S81-LEAF] ot-run oth-ubuntu-2968826-1798214767 on mighty-parakeet: rc=7 after 1053 s, ended 16:23:36, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958d.log, cmd: --mem 75 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t53cl958d -- env RTF=RT.d050 b | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No su
- 2026-12-25 08:24 PST DIED [S81-LEAF] ot-run oth-ubuntu-3064170-1798214904 on mighty-parakeet: rc=7 after 956 s, ended 16:24:17, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t71.log, cmd: --mem 75 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28b/B/t71 -- env RTF=RT.d050 bash /s | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno 2] No such file
- 2026-12-25 08:25 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2098): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194
- 2026-12-25 08:26 PST ALERT [FLOW-HEALTH-1 -> COORD, COORD] kit_wave.json DRIFT in die(s) s81: the working autopilot/kit_wave.json (sha1 079379a49043) differs from origin/coord/state for 2 ticks (6 min): the edit is unpushed (failed coord-commit?) and invisible to everything that reads origin. Fix: bash ~/coord/bin/coord-commit.sh "kit_wave.json" autopilot/kit_wave.json
- 2026-12-25 08:27 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-3687958 on mighty-parakeet: rc=78 after 5 s, ended 16:27:20, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new/dsdv_bksel_q/ot.log, cmd: --mem 24 --threads 2 --disk 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new/dsdv_bksel_q -- bash /srv | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script
- 2026-12-25 08:29 PST DIED [hub-coord] ot-run oth-ubuntu-832549-1798215696 on tolerant-swine: rc=7 after 480 s, ended 08:29:24, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/c3_pvf71da13a.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf71da13a --hosts epyc7 -- env OT_S | class=NO-PATTERN cause=C3 16:28:55 
- 2026-12-25 08:29 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2093402-1798213996 on civil-redfish: rc=1 after 2195 s, ended 16:29:47, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol/ma/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-eol/ma --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-25 08:29 PST DIED [KV-PC-ROWS] ot-run otrun-loved-redfish-1197887 on loved-redfish: rc=78 after 5 s, ended 16:29:54, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/tmp/treesha.otrun, cmd: --mem 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- bash /srv/opentallas-scratch2/claude/KV-PC-ROWS/v2/treesha.s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-25 08:30 PST DIED [S81-LEAF] ot-run oth-ubuntu-2397431-1798216223 on renewed-glider: rc=1 after 32 s, ended 16:30:50, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t13.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t13
- 2026-12-25 08:30 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbf_q00__cl870de686 deck_pin [SILENT] epyc10: log silent 2.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 08:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 170 containers {'NO-PROGRESS': 3, 'YOUNG': 125, 'NO-DATA': 29, 'KEEP': 6, 'PROGRESS': 7}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 15.0 h] REPORT-ONLY: lane-own kit (p; epyc9 festive_antonelli f_lk_phase.eq_ok [NO-PROGRESS: no new non-iteration log line for 12.0
- 2026-12-25 08:31 PST DIED [DIE-S81] ot-run oth-ubuntu-2438420-1798213796 on tolerant-swine: rc=143 after 2524 s, ended 08:31:53, log /home/ubuntu/s81kO/sites28.log, cmd: --mem 165 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/siteT28 -- /srv/opentallas-scratch2/cl | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 08:34 PST DIED [SVC-HI] ot-run oth-ubuntu-3425586-1798216102 on civil-redfish: rc=143 after 359 s, ended 16:34:11, log /srv/opentallas-scratch2/claude/SVC-HI/cut/otrun.log, cmd: --mem 14 --dir /srv/opentallas-scratch2/claude/SVC-HI/cut --hosts epyc10 -- bash -c bash go.sh t5 a > go_t5a.log 2>&1; bash go.sh t6 a > go_ | class=CANCEL cause=OT-RUN-EVIDENCE ./otrun.log: Terminated bash go.sh t6 a > go_t6a.lo
- 2026-12-25 08:34 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-2240475-1798214220 on civil-redfish: rc=2 after 2281 s, ended 16:34:57, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/dsfd_bf_front_roots/otrun.log, cmd: --mem 24 --threads 4 --hosts civil-redfish --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/lec77/dsfd_bf_front_roots -- en | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun.log:
- 2026-12-25 08:35 PST DIED [hub-coord] ot-run otrun-tolerant-swine-1420769 on tolerant-swine: rc=78 after 3 s, ended 08:35:32, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/ports_intel3.log, cmd: --mem 15 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts intel3 -- env OT_LANE=S81-COL bash /srv/opentallas- | class=NOT-RUN cause=NOT-RUN SETUP: NO
- 2026-12-25 08:37 PST DIED [S81-LEAF] ot-run oth-ubuntu-1535003-1798216614 on loved-redfish: rc=1 after 31 s, ended 16:37:20 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/t34pad/job.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/t34pad --mem 40 --threads 8 -- bash /srv/opentallas-scratch2 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./job.log: ECO FAIL | eviden
- 2026-12-25 08:37 PST DIED [S81-LEAF-RING] ot-run otrun-tolerant-swine-1553927 on tolerant-swine: rc=78 after 3 s, ended 08:37:44, log /srv/opentallas-scratch2/claude/S81-LEAF-RING/fs45/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-RING/fs45 --mem 16 --threads 2 -- docker run --rm --network none | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /sr
- 2026-12-25 08:38 PST DIED [hub-coord] ot-run oth-ubuntu-1547096-1798216628 on tolerant-swine: rc=4 after 84 s, ended 08:38:22, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/stp.log, cmd: --mem 17 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc7 -- env OT_LANE=S81-COL bash /srv/opentallas-s | class=NO-PATTERN cause=PORTS SHA DIFFERS col_
- 2026-12-25 08:39 PST DIED [S81-LEAF] ot-run oth-ubuntu-1638523-1798216737 on loved-redfish: rc=1 after 21 s, ended 16:39:14 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/t34pad/job.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/t34pad --mem 40 --threads 8 -- bash /srv/opentallas-scratch2 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./job.log: ECO FAIL | eviden
- 2026-12-25 08:39 PST DIED [hub-coord] ot-run oth-ubuntu-1620571-1798216712 on tolerant-swine: rc=4 after 90 s, ended 08:39:52, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/stp.log, cmd: --mem 17 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc7 -- env OT_LANE=S81-COL bash /srv/opentallas-s | class=DESIGN-FAIL cause=FAIL col_h10_r2__t1__
- 2026-12-25 08:41 PST DIED [S81-STREET] ot-run oth-ubuntu-1738477-1798216868 on loved-redfish: rc=7 after 11 s, ended 16:41:14, log /srv/opentallas-scratch2/claude/S81-STREET/b1/t28/run28.log, cmd: --mem 75 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/b1/t28 -- sg ubuntu -c bash /srv/opentalla | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (ep
- 2026-12-25 08:41 PST DIED [hub-coord] ot-run oth-ubuntu-1676874-1798216803 on tolerant-swine: rc=4 after 91 s, ended 08:41:24, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/stp.log, cmd: --mem 17 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc7 -- env OT_LANE=S81-COL bash /srv/opentallas-s | class=DESIGN-FAIL cause=FAIL col_h9_r1__t1__c
- 2026-12-25 08:41 PST DIED [hub-coord] ot-run oth-ubuntu-4070263-1798215239 on tolerant-swine: rc=143 after 1674 s, ended 08:41:48, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/rep2_pv082a7609.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv082a7609 --hosts intel3 -- env OT_ | class=CANCEL cause=SIGTERM (r
- 2026-12-25 08:45 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 16:45Z: MemAvailable 115 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 08:45 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1907211-1798217108 on loved-redfish: rc=1 after 13 s, ended 16:45:16, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/otrun_c_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate 
- 2026-12-25 08:45 PST DIED [KV-HUBS] ot-run oth-ubuntu-4130483-1798216702 on mighty-parakeet: rc=143 after 426 s, ended 16:45:25, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold -- bash /srv/opentallas-scratch2/claud | class=CANCEL cause=Terminated python3 -I -B tools/die_plan/bind.py e
- 2026-12-25 08:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 123 containers {'NO-PROGRESS': 2, 'YOUNG': 89, 'NO-DATA': 20, 'KEEP': 7, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 festive_antonelli f_lk_phase.eq_ok [NO-PROGRESS: no new non-iteration log line for 12.2 h] REPORT-ONLY: no ot-heavy sco; epyc9 kind_poitras out [NO-PROGRESS: no new non-iteration log line for 13
- 2026-12-25 08:46 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-1868946-1798217056 on loved-redfish: rc=1 after 127 s, ended 16:46:19, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/job_legsolo.log, cmd: --mem 60 --threads 4 --disk 1 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13 -- bash legsolo_dhq.sh m | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./job_legsolo.log: clock_b
- 2026-12-25 08:46 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1951866-1798217169 on loved-redfish: rc=1 after 39 s, ended 16:46:43, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/otrun_c_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate 
- 2026-12-25 08:47 PST DIED [C1X-A] ot-run oth-ubuntu-1963226-1798217184 on loved-redfish: rc=1 after 49 s, ended 16:47:09, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/fix969.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 45 --threads 2 -- docker run --rm --network none --memory  | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./g/fix969.log: AssertionError | evidence=./g/fix9
- 2026-12-25 08:47 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 08:48 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-1481024-1798216402 on outgoing-giraffe: rc=137 after 906 s, ended 16:48:20, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/trial5_a.log, cmd: --mem 17 --threads 6 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-25 08:49 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1925870-1798216983 on outgoing-giraffe: rc=143 after 423 s, ended 16:49:59, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/step3K.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row --hosts epyc8 -- bash step3K.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-GUNIT (ot-heavy-st
- 2026-12-25 08:50 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1925854-1798216983 on outgoing-giraffe: rc=143 after 423 s, ended 16:49:59, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/tabK.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row --hosts epyc8 -- bash tabK.sh tabK | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-GUNIT (ot-heavy-s
- 2026-12-25 08:50 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-3871577-1798216360 on mighty-parakeet: rc=143 after 1067 s, ended 16:50:18, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/trial/check.log, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/trial --hosts epyc13 -- env CHECKONLY=1 bash bindG.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81
- 2026-12-25 08:50 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 08:51 PST DIED [hub-coord] ot-run oth-ubuntu-3763815-1798185116 on tolerant-swine: rc=1 after 32378 s, ended 08:51:28, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h10_r0_p4__t1__pvd8c0565f.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r0_p4__t1__pvd8c0565f --hosts epyc8 -- env OT_ | class=DESI
- 2026-12-25 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 08:52 PST: 133 running jobs, PROGRESSING 122, PLATEAU 0, SLOW 2, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 08:54 PST DIED [S81-LEAF] ot-run oth-ubuntu-3215764-1798217626 on renewed-glider: rc=1 after 21 s, ended 16:53:59, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t59.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t59
- 2026-12-25 08:55 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-2163987-1798217321 on outgoing-giraffe: rc=137 after 434 s, ended 16:55:45, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/trial5_a.log, cmd: --mem 17 --threads 6 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-25 08:56 PST DIED [DRC-FIX] ot-run oth-ubuntu-557806-1798217678 on mighty-parakeet: rc=1 after 93 s, ended 16:56:04, log /srv/opentallas-scratch3/claude/DRC-FIX/pkt/qfd_dv_s8x_btab-4bc4f616620d_ck24/fix/fix.log, cmd: --hosts epyc13 --strict-host --threads 1 --dir /srv/opentallas-scratch3/claude/DRC-FIX/pkt/qfd_dv_s8x_btab-4bc4f616620d_ck24 --mem 9 -- dock | class=DESIGN-FAIL cause=ot-run: WARNING: epyc13: -
- 2026-12-25 08:56 PST DIED [S81-STREET] ot-run otrun-outgoing-giraffe-2469305 on outgoing-giraffe: rc=78 after 0 s, ended 16:56:58, log none, cmd: --mem 40 --threads 8 --hosts epyc8 --strict-host --dir /dev/shm/S81-STREET/r29 -- bash /dev/shm/S81-STREET/r29/run.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-STREET/r29 is under /dev/shm, a RAM filesystem (its records spend memory and its di
- 2026-12-25 08:57 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2084): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194
- 2026-12-25 08:57 PST DIED [KV-HUBS] ot-run oth-ubuntu-211299-1798217137 on mighty-parakeet: rc=1 after 725 s, ended 16:57:35, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold -- bash /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log: FileNotFo
- 2026-12-25 08:58 PST DIED [hub-coord] ot-run oth-ubuntu-1136891-1798216984 on tolerant-swine: rc=7 after 907 s, ended 08:58:00, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/c3_pvf71da13a.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf71da13a --hosts epyc14 -- env OT_ | class=NO-PATTERN cause=C3 16:58:00
- 2026-12-25 08:58 PST DIED [SVC-RTL] ot-run otrun-outgoing-giraffe-2524044 on outgoing-giraffe: rc=78 after 0 s, ended 16:58:47, log none, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /dev/shm/SVC-RTL-rbw-t9 -- sg ubuntu -c env OT_PLAN_GATE_PRE=warn PYTHONDONTWRITEBYTE | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL-rbw-t9 is under /dev/shm, a RAM filesystem (its records spend memory and its di
- 2026-12-25 08:59 PST DIED [KV-HUB-HGI] ot-run otrun-renewed-glider-3462471 on renewed-glider: rc=78 after 1 s, ended 16:59:15, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_e2.log, cmd: --hosts epyc9 --strict-host --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_e2 -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (70

