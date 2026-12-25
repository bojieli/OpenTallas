# COORD snapshot 2026-12-25 08:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 994204690d29

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- hub-coord agent ? last post 2026-12-25 08:41 DIED
- S81-STREET agent ? last post 2026-12-25 08:41 DIED
- S81-LEAF agent ? last post 2026-12-25 08:39 DIED
- S81-LEAF-RING agent ? last post 2026-12-25 08:37 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 08:34 DIED
- SVC-HI agent ? last post 2026-12-25 08:34 DIED
- DIE-S81 agent ? last post 2026-12-25 08:31 DIED
- SMELL-WATCH agent ? last post 2026-12-25 08:30 SMELL
- NOPROG-WATCHDOG agent ? last post 2026-12-25 08:30 STATE
- KV-PC-ROWS agent ? last post 2026-12-25 08:29 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 08:29 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 08:26 ALERT
- FLEET-FIX agent ? last post 2026-12-25 08:25 KEEP-SWEEP
- C1X-A agent ? last post 2026-12-25 08:22 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 08:22 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 08:20 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 08:20 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-25 08:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 08:17 HOURLY
- S81-SLICE-GUNIT agent ? last post 2026-12-25 08:15 DIED
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- private agent ? last post 2026-12-25 08:12 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET
- COUNT agent ? last post 2026-12-25 08:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 08:07 STATE
- KV-HUBS agent ? last post 2026-12-25 08:03 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- TOOLFIX agent ? last post 2026-12-25 07:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 07:55 DIED
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 07:52 STATE
- HEAD-REBUILD agent ? last post 2026-12-25 07:52 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 07:49 STATUS
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-25 07:39 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT
- S81-RTL-MAIN agent ? last post 2026-12-25 06:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 06:46 ALARM
- SVC-RTL agent ? last post 2026-12-25 06:33 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 06:08 DIED
- S81-LEPW-ROW agent ? last post 2026-12-25 06:08 DIED
- TOOLFIX-HELPER agent ? last post 2026-12-25 06:08 DIED
- FLEET-OPS-R agent ? last post 2026-12-25 06:02 ALERT
- DRC-TRUTH-POOL agent ? last post 2026-12-25 05:55 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 08:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 76 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2 epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (346.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.9h) · owner S81-INT-R3
- [ ] STALE.KV 72 (cores 1, types 71) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 21, KV-WAITBIND-R1 15, FAM-KV-IOPC-R4 3, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 2, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1112.3h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.9h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.9h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (345.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (317h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner FAM-KV-IOPC-R4
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (206.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4169 commits / missing none
- TOOLS-LAG qwen_kvsys 4169 commits / missing none
- TOOLS-LAG s81 4169 commits / missing none
- TOOLS-LAG s81_head 95 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 08:05 | tolera L76.93/112 units0 free136G | loved- L57.89/96 units15 free166G | outgoi L65.51/96 units27 free125G | renewe L84.07/96 units23 free116G | civil- L78.77/96 units28 free118G | mighty L47.81/96 units19 free241G | exact- L68.73/96 units30 free100G | helped L127.77/112 units26 free125G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    08:46:21 up 62 days,  4:26, 232 users,  load average: 100.45, 80.80, 77.76

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 87 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 451 GB (avail 754, reserve 233.8, fresh 0, peak 20.9) load 38/96 run 16 threads 182/96 root 76% scratch 105 GB DRAINING (105 of 150 GB, new job dir
    epyc8 admits 205 GB (avail 361, reserve 0, fresh 0, peak 791.8) load 149/96 run 42 threads 454/96 root 73% scratch 89 GB DRAINING (89 of 90 GB, new job dirs ref
    epyc9 admits 392 GB (avail 590, reserve 0, fresh 0, peak 602.4) load 69/96 run 26 threads 408/96 root 75% scratch 97 GB DRAINING (97 of 150 GB, new job dirs ref
    epyc10 admits 27 GB (avail 116, reserve 0, fresh 0, peak 303.7) load 118/96 waiters 1:42 GB oldest 0.1 h run 55 threads 847/96 root 65% scratch 124 GB DRAINING 
    epyc13 admits 0 GB (avail 585, reserve 168.4, fresh 8, peak 56.7) load 156/96 run 44 threads 1063/96 root 59% scratch 281 GB
    epyc14 admits 353 GB (avail 618, reserve 0, fresh 0, peak 442.5) load 113/96 run 36 threads 598/96 root 70% scratch 93 GB
    intel3 admits 386 GB (avail 571, reserve 0, fresh 0, peak 297.3) load 105/112 waiters 2:64 GB oldest 0.0 h run 25 threads 438/112 root 71% scratch 96 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 08:42:40 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 08:42:40 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 08:42:41 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4972 (every 3, rt tools:3c0eb2): last measurement reused
    2026-12-25 08:43:46 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 59.1s (after 24 launch(es))
    2026-12-25 08:43:47 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 08:43:56 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 346.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 346.9 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-25 08:15 PST DIED [C1X-A] ot-run oth-ubuntu-70314-1798215278 on tolerant-swine: rc=1 after 43 s, ended 08:15:17, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/fix969.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g --mem 30 --threads 2 -- docker run --rm --network none --memory 30g -u 1000:1 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g/fix969.log: IndexError: list index out of 
- 2026-12-25 08:15 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-314568-1798214763 on outgoing-giraffe: rc=143 after 562 s, ended 16:15:22, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/step2.log, cmd: --mem 10 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row --hosts epyc8 -- bash step2.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-GUNIT (ot-heavy-stop,
- 2026-12-25 08:15 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-629135-1798215220 on outgoing-giraffe: rc=143 after 106 s, ended 16:15:23, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row/tabI.log, cmd: --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/row --hosts epyc8 -- bash tab.sh tabI | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=S81-GUNIT (ot-heavy-sto
- 2026-12-25 08:15 PST DIED [S81-LEAF-LIBS] ot-run otrun-tolerant-swine-141590 on tolerant-swine: rc=78 after 3 s, ended 08:15:42, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new/dsdv_bksel_q/ot.log, cmd: --mem 24 --threads 2 --disk 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new/dsdv_bksel_q -- bash /srv | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratc
- 2026-12-25 08:15 PST DIED [S81-LEAF-LIBS] ot-run otrun-tolerant-swine-141589 on tolerant-swine: rc=78 after 3 s, ended 08:15:42, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new/dsdv_bk_g/ot.log, cmd: --mem 24 --threads 2 --disk 4 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/new/dsdv_bk_g -- bash /srv/op | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch d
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

