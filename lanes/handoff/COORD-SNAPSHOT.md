# COORD snapshot 2026-12-25 10:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0b477e228c4e

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- S81-LEAF-RING agent ? last post 2026-12-25 09:59 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 09:56 DIED
- C1X-A agent ? last post 2026-12-25 09:55 DIED
- S81-LEAF-REBUILD agent ? last post 2026-12-25 09:55 DIED
- FLEET-FIX agent ? last post 2026-12-25 09:53 FLEET-FIX
- DIE-HEAD-QC agent ? last post 2026-12-25 09:53 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 09:52 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 09:52 STATUS
- hub-coord agent ? last post 2026-12-25 09:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 09:52 STATE
- S81-LEAF agent ? last post 2026-12-25 09:51 DIED
- SVC-LO-A agent ? last post 2026-12-25 09:50 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 09:48 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 09:46 DIED
- AUTO-CLEAN agent ? last post 2026-12-25 09:45 ALERT
- KV-HUBS agent ? last post 2026-12-25 09:40 DIED
- SMELL-WATCH agent ? last post 2026-12-25 09:30 SMELL
- DIE-QC2 agent ? last post 2026-12-25 09:24 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 09:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 09:17 HOURLY
- S81-STREET agent ? last post 2026-12-25 09:11 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-25 09:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 09:07 STATE
- QC-REBUILD-B agent ? last post 2026-12-25 09:07 DIED
- COUNT agent ? last post 2026-12-25 09:05 DIED
- SVC-RTL agent ? last post 2026-12-25 09:03 DIED
- SVC-HI agent ? last post 2026-12-25 09:02 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 09:00 STATE
- KV-HUB-HGI agent ? last post 2026-12-25 08:59 DIED
- DRC-FIX agent ? last post 2026-12-25 08:56 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 08:50 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 08:34 DIED
- DIE-S81 agent ? last post 2026-12-25 08:31 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 08:29 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 08:26 ALERT
- S81-GUNIT-SCAN agent ? last post 2026-12-25 08:19 DIED
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- private agent ? last post 2026-12-25 08:12 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- TOOLFIX agent ? last post 2026-12-25 07:56 DIED
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 10:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 76 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (348.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.1h) · owner S81-INT-R3
- [ ] STALE.KV 72 (cores 0, types 72) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 23, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1113.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (346.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (318.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (278.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4223 commits / missing none
- TOOLS-LAG qwen_kvsys 4223 commits / missing none
- TOOLS-LAG s81 4223 commits / missing none
- TOOLS-LAG s81_head 149 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 09:05 | tolera L122.31/112 units0 free89G | loved- L62.24/96 units16 free131G | outgoi L78.83/96 units28 free81G | renewe L57.32/96 units13 free66G | civil- L132.98/96 units54 free128G | mighty L141.85/96 units39 free268G | exact- L96.47/96 units30 free84G | helped L156.01/112 units23 free98G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    10:00:48 up 62 days,  5:40, 211 users,  load average: 14.22, 30.88, 59.51

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 122 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 168 GB (avail 461, reserve 149.8, fresh 12, peak 82.8) load 84/96 run 22 threads 298/96 root 79% scratch 149 GB DRAINING (149 of 150 GB, new job di
    epyc8 admits 323 GB (avail 476, reserve 0, fresh 0, peak 501.8) load 169/96 waiters 2:60 GB oldest 0.0 h run 38 threads 463/96 root 73% scratch 62 GB DRAINING (
    epyc9 admits 246 GB (avail 359, reserve 0, fresh 0, peak 180.2) load 100/96 run 29 threads 289/96 root 77% scratch 70 GB DRAINING (70 of 150 GB, new job dirs re
    epyc10 admits 561 GB (avail 658, reserve 0, fresh 0, peak 254) load 87/96 run 37 threads 681/96 root 65% scratch 114 GB DRAINING (114 of 150 GB, new job dirs re
    epyc13 admits 41 GB (avail 310, reserve 172.8, fresh 0, peak 48) load 139/96 waiters 2:144 GB oldest 0.0 h run 44 threads 599/96 root 72% scratch 198 GB
    epyc14 admits 403 GB (avail 611, reserve 0, fresh 0, peak 408.8) load 105/96 run 28 threads 508/96 root 70% scratch 80 GB DRAINING (80 of 90 GB, new job dirs re
    intel3 admits 567 GB (avail 714, reserve 0, fresh 0, peak 127.9) load 65/112 run 18 threads 312/112 root 71% scratch 108 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 09:58:22 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 
    2026-12-25 09:58:23 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-25 09:58:23 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4984 (every 3, rt tools:3c0eb2): last measurement reused
    2026-12-25 09:59:25 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 56.7s (after 5 launch(es))
    2026-12-25 09:59:26 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 09:59:36 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 348.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 348.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 09:07 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-2710970-1798218227 on outgoing-giraffe: rc=137 after 244 s, ended 17:07:45, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/kt5.log, cmd: --mem 17 --threads 6 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./kt5.
- 2026-12-25 09:08 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-3977572-1798218462 on renewed-glider: rc=1 after 37 s, ended 17:08:17, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/run/ot_s81sl_leaf__t62__d67a8288e282_ten3 --mem 8 --thread | class=DESIGN-FAIL cause=./split/tt/run.log: SO STD_MIN_NONPORT n 1244 wns -138.11 core_n 831 core_wns -138.11 | evidence=./spli
- 2026-12-25 09:09 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2768232-1798218316 on outgoing-giraffe: rc=1 after 250 s, ended 17:09:20, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: SEQ2 FA
- 2026-12-25 09:10 PST DIED [hub-coord] ot-run otrun-tolerant-swine-355705 on tolerant-swine: rc=78 after 7 s, ended 09:10:07, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/ports_intel3.log, cmd: --mem 15 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts intel3 -- env OT_LANE=S81-COL bash /srv/opentallas- | class=NOT-RUN cause=NOT-RUN SETUP: NOT
- 2026-12-25 09:11 PST DIED [S81-STREET] ot-run oth-ubuntu-1203266-1798218656 on mighty-parakeet: rc=1 after 24 s, ended 17:11:15, log /srv/opentallas-scratch2/claude/S81-STREET/r29/run.log, cmd: --mem 45 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/r29 -- bash /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run.log: T29_STREETS STOP die wire over 
- 2026-12-25 09:11 PST DIED [KV-HUBS] ot-run oth-ubuntu-669097-1798217860 on mighty-parakeet: rc=1 after 860 s, ended 17:11:55, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2 -- bash /srv/opentallas-scratch2/claude/KV-HU | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scratch2/
- 2026-12-25 09:12 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3129227-1798218460 on loved-redfish: rc=143 after 272 s, ended 17:12:07, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/otrun_c2_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | e
- 2026-12-25 09:15 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2965030-1798218643 on outgoing-giraffe: rc=1 after 292 s, ended 17:15:31, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: SEQ2 FA
- 2026-12-25 09:15 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 2 kit-class(es): cbn_q11__cl5cc92dfe deck_pin [SILENT] epyc10: log silent 2.8 h (> 1 h); render no-odb-yet | cbx_q10__cl89936551_h deck_pin [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-25 09:16 PST RENDER [SMELL-WATCH -> S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t27 GRT on epyc13: epyc13:/srv/opentallas-scratch3/claude/S81-LEAF/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/grt-1225-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-25 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 09:17 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3416706-1798218923 on loved-redfish: rc=143 after 138 s, ended 17:17:33, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=CANCEL cause=Terminated python3 -B trunk.py ../m6_tree.json m
- 2026-12-25 09:17 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3156830-1798218957 on outgoing-giraffe: rc=1 after 98 s, ended 17:17:31, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v5neXa/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v5neXa -- bash /srv/opentallas-scrat | class=CANCEL cause=OT-RUN-EVIDENCE ./all.log: Terminated p
- 2026-12-25 09:18 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2134864-1798208587 on tolerant-swine: rc=3 after 10511 s, ended 09:18:15, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_bb_hg_EN_0__1_m2eol/r1/g/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_bb_hg_EN_0__1_m2eol --mem 90 --threads 8 -- env OT_LANE=HEAD-DRC-FIX O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-25 09:19 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 17:19Z: MemAvailable 395 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 09:21 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3499555-1798219062 on loved-redfish: rc=143 after 229 s, ended 17:21:23, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk2.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./job_trunk2.log: Terminated py
- 2026-12-25 09:23 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3741709-1798219408 on loved-redfish: rc=1 after 8 s, ended 17:23:30, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/job_leg7.log, cmd: --mem 40 --threads 4 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13 -- bash legsolo_dhq.sh m | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: 
- 2026-12-25 09:24 PST DIED [DIE-QC2] ot-run oth-ubuntu-2098640-1798182297 on outgoing-giraffe: rc=1 after 37161 s, ended 17:24:11, log /srv/opentallas-scratch2/claude/DIE-QC2/v5bkit/ot_r150.log, cmd: --mem 230 --threads 10 --disk 20 --hosts epyc8 --priority die -- /srv/opentallas-scratch2/claude/DIE-QC2/v5bkit/bin/qc5.sh r150 150 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log: 1798219451 mem 6
- 2026-12-25 09:25 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3662716-1798219292 on loved-redfish: rc=143 after 249 s, ended 17:25:32, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk3.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./job_trunk3.log: Terminated py
- 2026-12-25 09:26 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3855652-1798219538 on loved-redfish: rc=1 after 35 s, ended 17:26:08, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk4.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./job_trunk4.log: AssertionErro
- 2026-12-25 09:26 PST DIED [KV-HUBS] ot-run oth-ubuntu-1627009-1798219324 on mighty-parakeet: rc=1 after 258 s, ended 17:26:19, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g1.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g1 -- bash /srv/opentallas-scratch2/claude/KV-HU | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scratch2
- 2026-12-25 09:26 PST DIED [KV-HUBS] ot-run oth-ubuntu-1627018-1798219324 on mighty-parakeet: rc=1 after 258 s, ended 17:26:19, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold -- bash /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-s
- 2026-12-25 09:26 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3180888-1798218993 on outgoing-giraffe: rc=1 after 615 s, ended 17:26:44, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: BIND_RC
- 2026-12-25 09:28 PST DIED [KV-HUBS] ot-run oth-ubuntu-1823289-1798219585 on mighty-parakeet: rc=143 after 149 s, ended 17:28:48, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2 -- bash /srv/opentallas-scratch2/claude/KV-HU | class=CANCEL cause=Terminated python3 -I -B tools/die_plan/bind.py bind $1 
- 2026-12-25 09:30 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2071): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194
- 2026-12-25 09:30 PST DIED [hub-coord] ot-run otrun-tolerant-swine-2172270 on tolerant-swine: rc=80 after 9 s, ended 09:30:06, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/so13_pvfd79e8b6.log, cmd: --mem 50 --threads 8 --disk 6 --dir /srv/opentallas-scratch3/claude/S81-COL/kits --hosts epyc13 -- env OT_LANE=S81-COL KIT0=/srv/opentallas- | class=NOT-RUN cause=NOT-RUN WILL N
- 2026-12-25 09:30 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 2 kit-class(es): kit gate.ys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | kit gate.ys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-
- 2026-12-25 09:36 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3826105-1798219882 on outgoing-giraffe: rc=1 after 341 s, ended 17:36:59, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp2/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp2 -- bash /srv/opentallas-scratc | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./all.lo
- 2026-12-25 09:37 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-4029194-1798220232 on outgoing-giraffe: rc=1 after 17 s, ended 17:37:23, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/ol/run.log, cmd: --mem 24 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/ol -- bash /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=Error: ol.tcl, 1 invalid command name "ot_
- 2026-12-25 09:40 PST DIED [KV-HUBS] ot-run oth-ubuntu-2118020-1798219995 on mighty-parakeet: rc=1 after 465 s, ended 17:40:54, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2e.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2e -- bash /srv/opentallas-scratch2/claude/KV-H | class=DESIGN-FAIL cause=BIND_RC 1 | evidence=./bind.log: bind: plan_gate_pre
- 2026-12-25 09:40 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-667936-1798220361 on renewed-glider: rc=137 after 103 s, ended 17:40:58, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_iq29/run.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c29 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_iq29/
- 2026-12-25 09:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-667905-1798220361 on renewed-glider: rc=137 after 105 s, ended 17:41:00, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_iqold/run.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c29 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_iq29
- 2026-12-25 09:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1556561-1798220363 on civil-redfish: rc=137 after 111 s, ended 17:41:08, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_kv29/run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c2 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_kv29/
- 2026-12-25 09:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1556560-1798220363 on civil-redfish: rc=137 after 113 s, ended 17:41:10, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_kvold/run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c2 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_kv29
- 2026-12-25 09:43 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-147831-1798220231 on loved-redfish: rc=2 after 358 s, ended 17:43:01, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/job_chain.log, cmd: --mem 50 --threads 26 --disk 3 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13 -- bash chain_dhq.sh | class=CANCEL cause=./job_chain.log: Terminated ( cd /srv/opentallas-scratch
- 2026-12-25 09:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 98 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 09:45 PST DIED [hub-coord] ot-run oth-ubuntu-2879189-1798218125 on tolerant-swine: rc=7 after 2589 s, ended 09:45:01, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/c3_pv082a7609.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv082a7609 --hosts epyc7 -- env OT_S | class=NO-PATTERN cause=C3 17:44:3
- 2026-12-25 09:45 PST DIED [hub-coord] ot-run oth-ubuntu-2878134-1798218123 on tolerant-swine: rc=7 after 2591 s, ended 09:45:01, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/c3_pvd8c0565f.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r0_p4__t1__pvd8c0565f --hosts epyc7 -- env OT_ | class=NO-PATTERN cause=C3 17:44:3
- 2026-12-25 09:46 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-720053-1798220467 on renewed-glider: rc=137 after 346 s, ended 17:46:48, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_iqold/run.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c29 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_iqol
- 2026-12-25 09:46 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-720247-1798220468 on renewed-glider: rc=137 after 348 s, ended 17:46:50, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_iq29/run.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c29 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_iqold
- 2026-12-25 09:47 PST DIED [C1X-A] ot-run oth-ubuntu-4076369-1798220312 on outgoing-giraffe: rc=137 after 551 s, ended 17:47:33 env=wave+6, log /srv/opentallas-scratch2/claude/C1X-A/k/place2_c1xw3.out, cmd: --mem 30 --threads 8 --dir /srv/opentallas-scratch2/claude/C1X-A/k/kit_c1xw3/gen/dsdv_slice_c1x_C__t3 --stage /srv/opentallas-scratch2/claud | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./run_place
- 2026-12-25 09:48 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-4075165-1798220310 on outgoing-giraffe: rc=1 after 588 s, ended 17:48:10, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp2/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp2 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: SEQ2 FA
- 2026-12-25 09:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 09:50 PST DIED [SVC-LO-A] ot-run oth-ubuntu-2932176-1798214704 on mighty-parakeet: rc=137 after 6340 s, ended 17:50:39 env=wave+6, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_r17t7k/place.out, cmd: --mem 52 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_r17t7k/kit/gen/svc_lo_dsdv_svc_rs__t7 --stage /srv/ | class=OOM cause=SIGKILL (rc 137), memory lim
- 2026-12-25 09:51 PST DIED [S81-LEAF] ot-run oth-ubuntu-2899321-1798221028 on mighty-parakeet: rc=1 after 52 s, ended 17:51:13, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/scan27/open.out, cmd: --mem 20 --threads 1 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/scan27 --hosts epyc13 --strict-host -- docker run --rm --network no | class=TOOL-TRACEBACK cause=KeyError: 'DBS'
- 2026-12-25 09:52 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-708704-1798206823 on outgoing-giraffe: rc=143 after 14310 s, ended 17:52:06, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/holdfix25/v8c_grt.log, cmd: --hosts epyc8 --strict-host --mem 60 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/holdfix25/v8c/gen -- env OT_STAGE=2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-25 09:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 09:52 PST: 157 running jobs, PROGRESSING 149, PLATEAU 0, SLOW 1, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 09:52 PST DIED [C1X-A] ot-run otrun-tolerant-swine-4054401 on tolerant-swine: rc=78 after 1 s, ended 09:52:38, log none, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/t8g/c8 --mem 20 --threads 2 -- docker run --rm --network none --mem | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (111 of 140 GB scratch free); a draining host tak
- 2026-12-25 09:52 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 09:52 PST DIED [hub-coord] ot-run oth-ubuntu-898927-1798220878 on tolerant-swine: rc=1 after 291 s, ended 09:52:43, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/chain_pv87d52780.log, cmd: --mem 32 --threads 4 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w --hosts epyc9 -- env OT_LANE=S81-COL bash /srv/opentallas | class=TOOL-TRACEBACK cause=Error
- 2026-12-25 09:53 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 17:53Z: MemAvailable 659 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 09:53 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-767692-1798221199 on loved-redfish: rc=1 after 9 s, ended 17:53:22, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/job_leg8.log, cmd: --mem 40 --threads 4 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13 -- bash legsta_dhq.sh m8 | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: '
- 2026-12-25 09:55 PST DIED [C1X-A] ot-run oth-ubuntu-417915-1798221127 on outgoing-giraffe: rc=1 after 195 s, ended 17:55:15, log /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/ot_s81sl_leaf__t21 -- env RT=/sr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reh.log: ValueE
- 2026-12-25 09:55 PST DIED [C1X-A] ot-run oth-ubuntu-417959-1798221127 on outgoing-giraffe: rc=1 after 196 s, ended 17:55:16, log /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28/dsdv_slice_c1x_C__t5 -- env RT=/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./reh.log: Valu
- 2026-12-25 09:55 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-546887-1798221320 on outgoing-giraffe: rc=1 after 10 s, ended 17:55:26, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/ol/run.log, cmd: --mem 24 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/ol -- bash /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=Error: ol.tcl, 1 invalid command name "ot_l
- 2026-12-25 09:56 PST DIED [HEAD-REBUILD] ot-run otrun-mighty-parakeet-3177111 on mighty-parakeet: rc=80 after 5 s, ended 17:56:10 env=wave+15, log /srv/opentallas-scratch3/claude/HEAD-REBUILD/h9e/run.out, cmd: --mem 24 --threads 8 --disk 5 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch3/claude/HEAD-REBUILD/h9e -- bash /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas
- 2026-12-25 09:59 PST DIED [S81-LEAF-RING] ot-run otrun-renewed-glider-1305029 on renewed-glider: rc=78 after 0 s, ended 17:59:29, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/S81-LEAF-RING/out/st_sdt1__clfe1f0815 --mem 16 --threads 2 -- docker run --rm --network none --us | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-LEAF-RING/out/st_sdt1__clfe1f0815 is under /dev/shm, a RAM filesystem (its records 
- 2026-12-25 09:59 PST DIED [S81-LEAF-RING] ot-run otrun-renewed-glider-1306520 on renewed-glider: rc=78 after 0 s, ended 17:59:31, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/S81-LEAF-RING/out/st_sdt2 --mem 16 --threads 2 -- docker run --rm --network none --user 1000:1000 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-LEAF-RING/out/st_sdt2 is under /dev/shm, a RAM filesystem (its records spend memory
- 2026-12-25 09:59 PST DIED [S81-LEAF-RING] ot-run otrun-renewed-glider-1317913 on renewed-glider: rc=78 after 0 s, ended 17:59:53, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/S81-LEAF-RING/out/st_sdt15__cla3d02796 --mem 16 --threads 2 -- docker run --rm --network none --u | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-LEAF-RING/out/st_sdt15__cla3d02796 is under /dev/shm, a RAM filesystem (its records
- 2026-12-25 09:59 PST DIED [S81-LEAF-RING] ot-run otrun-renewed-glider-1318777 on renewed-glider: rc=78 after 0 s, ended 17:59:55, log none, cmd: --hosts epyc9 --strict-host --dir /dev/shm/S81-LEAF-RING/out/st_sdt1__clb45db5be --mem 16 --threads 2 -- docker run --rm --network none --us | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-LEAF-RING/out/st_sdt1__clb45db5be is under /dev/shm, a RAM filesystem (its records 

