# COORD snapshot 2026-12-25 10:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: e79538604b26

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- C1X-B agent ? last post 2026-12-25 10:14 DIED
- SVC-RTL agent ? last post 2026-12-25 10:14 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 10:12 DIED
- KV-HUBS agent ? last post 2026-12-25 10:09 DIED
- S81-STREET agent ? last post 2026-12-25 10:09 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 10:07 STATE
- C1X-A agent ? last post 2026-12-25 10:04 DIED
- S81-RTL-MAIN agent ? last post 2026-12-25 10:04 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 10:04 DIED
- TOOLFIX agent ? last post 2026-12-25 10:03 DIED
- FLEET-FIX agent ? last post 2026-12-25 10:02 KEEP-SWEEP
- S81-LEAF-REBUILD agent ? last post 2026-12-25 10:02 DIED
- SMELL-WATCH agent ? last post 2026-12-25 10:01 SMELL
- S81-LEPW-ROW agent ? last post 2026-12-25 10:01 DIED
- AUTO-CLEAN agent ? last post 2026-12-25 10:00 ALERT
- S81-LEAF-RING agent ? last post 2026-12-25 09:59 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 09:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 09:52 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 09:52 STATUS
- hub-coord agent ? last post 2026-12-25 09:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 09:52 STATE
- S81-LEAF agent ? last post 2026-12-25 09:51 DIED
- SVC-LO-A agent ? last post 2026-12-25 09:50 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 09:48 DIED
- DIE-QC2 agent ? last post 2026-12-25 09:24 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 09:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 09:17 HOURLY
- S81-LEAF-TIMING agent ? last post 2026-12-25 09:08 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 09:07 DIED
- COUNT agent ? last post 2026-12-25 09:05 DIED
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
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 10:15 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 75 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (348.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (348.4h) · owner S81-INT-R3
- [ ] STALE.KV 69 (cores 0, types 69) · by owner: OPUS-FIX-KV-HGI-R6 23, OPUS-FIX-KV-PV-R7 21, KV-WAITBIND-R1 14, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1113.8h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (347h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (318.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (279.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (208.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4237 commits / missing none
- TOOLS-LAG qwen_kvsys 4237 commits / missing none
- TOOLS-LAG s81 4237 commits / missing none
- TOOLS-LAG s81_head 163 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 10:05 | tolera L25.21/112 units0 free131G | loved- L67.04/96 units20 free146G | outgoi L104.40/96 units32 free73G | renewe L167.20/96 units29 free71G | civil- L74.72/96 units32 free113G | mighty L126.48/96 units44 free192G | exact- L97.09/96 units29 free80G | helped L92.27/112 units17 free107G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    10:15:22 up 62 days,  5:55, 239 users,  load average: 67.37, 66.15, 59.86

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 131 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 136 GB (avail 385, reserve 101.3, fresh 0, peak 99.2) load 84/96 run 27 threads 333/96 root 79% scratch 146 GB DRAINING (146 of 150 GB, new job dir
    epyc8 admits 445 GB (avail 562, reserve 0, fresh 0, peak 247.8) load 43/96 run 22 threads 379/96 root 73% scratch 70 GB DRAINING (70 of 90 GB, new job dirs refu
    epyc9 admits 343 GB (avail 457, reserve 0, fresh 0, peak 101.3) load 57/96 waiters 3:90 GB oldest 0.0 h run 21 threads 282/96 root 77% scratch 66 GB DRAINING (6
    epyc10 admits 439 GB (avail 601, reserve 0, fresh 0, peak 489.4) load 86/96 run 43 threads 746/96 root 65% scratch 103 GB DRAINING (103 of 150 GB, new job dirs 
    epyc13 admits 118 GB (avail 234, reserve 7.7, fresh 0, peak 59.8) load 133/96 run 41 threads 447/96 root 73% scratch 179 GB
    epyc14 admits 439 GB (avail 657, reserve 0, fresh 0, peak 362.6) load 133/96 run 32 threads 589/96 root 70% scratch 76 GB DRAINING (76 of 90 GB, new job dirs re
    intel3 admits 352 GB (avail 512, reserve 0, fresh 0, peak 239) load 65/112 run 20 threads 420/112 root 71% scratch 113 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 10:15:17 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 5 would-b
    2026-12-25 10:15:17 PST AUTOPILOT: KIT-WAVE NO-LAUNCH s81: 8 eligible row(s), 0 scheduled this tick; skipped: 219x counted by the sign-off counter; 46x die-owned hold: owner=COORD eta=2026-12-13 12:00
    2026-12-25 10:15:17 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-25 10:15:17 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 0 scheduled this tick
    2026-12-25 10:15:17 PST AUTOPILOT: KIT-WAVE NO-LAUNCH s81_head: 6 eligible row(s), 0 scheduled this tick; skipped: 9x counted by the sign-off counter; 9x outside configured only_items; 6x DRAIN-HOLD e
    2026-12-25 10:15:17 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4987 (every 3, rt tools:3c0eb2): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-25 10:00 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-2823996-1798218415 on outgoing-giraffe: rc=143 after 3191 s, ended 18:00:00, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/taps/all.log, cmd: --mem 8 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/taps -- bash /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped 
- 2026-12-25 10:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 113 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 10:00 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc9: log silent 2.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 10:01 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbf_q01 deck_pin [SILENT] epyc10: log silent 3.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 10:01 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-A, QC-PUB; cc QC-INT-R3] 1 kit-class(es): sle_ctl__cla4f6f12f 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 71 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one als
- 2026-12-25 10:01 PST DIED [S81-LEPW-ROW] ot-run otrun-mighty-parakeet-3431384 on mighty-parakeet: rc=78 after 0 s, ended 18:01:43, log none, cmd: --hosts epyc13 --mem 10 --threads 2 --dir /dev/shm/S81-LEPW-ROW/review -- bash /dev/shm/S81-LEPW-ROW/review/wide.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-LEPW-ROW/review is under /dev/shm, a RAM filesystem (its records spend memory and i
- 2026-12-25 10:02 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2064): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-101850
- 2026-12-25 10:02 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-874576-1798221723 on outgoing-giraffe: rc=1 after 12 s, ended 18:02:09, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr/run.log, cmd: --mem 12 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/nr -- python3 /srv/opentallas-scratc | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: ValueError: unsu
- 2026-12-25 10:03 PST DIED [TOOLFIX] ot-run oth-ubuntu-1143682-1798221797 on loved-redfish: rc=1 after 14 s, ended 18:03:24, log none, cmd: --mem 10 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/cvk -- docker run --rm --network none --user 1000:10 | class=NO-LOG cause=rc 1 after 14 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 10:03 PST DIED [S81-RTL-MAIN] ot-run otrun-civil-redfish-2332684 on civil-redfish: rc=78 after 0 s, ended 18:03:50, log none, cmd: --mem 45 --threads 4 --hosts epyc10 --dir /dev/shm/S81-RTL-MAIN/runA -- python3 -I /srv/opentallas-scratch2/claude/rt/ce5e6d959f41/tools/die | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-RTL-MAIN/runA is under /dev/shm, a RAM filesystem (its records spend memory and its
- 2026-12-25 10:03 PST DIED [S81-RTL-MAIN] ot-run otrun-civil-redfish-2332685 on civil-redfish: rc=78 after 0 s, ended 18:03:50, log none, cmd: --mem 45 --threads 4 --hosts epyc10 --dir /dev/shm/S81-RTL-MAIN/runB -- python3 -I /srv/opentallas-scratch2/claude/rt/ce5e6d959f41/tools/die | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-RTL-MAIN/runB is under /dev/shm, a RAM filesystem (its records spend memory and its
- 2026-12-25 10:03 PST DIED [C1X-A] ot-run oth-ubuntu-720311-1798221559 on outgoing-giraffe: rc=102 after 283 s, ended 18:03:55, log /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28v3/r1_dsdv_slice_c1x_C__t5/reh.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28v3/r1_dsdv_slice_c1x_C__t5 -- env | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: 
- 2026-12-25 10:04 PST DIED [C1X-A] ot-run oth-ubuntu-723044-1798221560 on outgoing-giraffe: rc=102 after 291 s, ended 18:04:03, log /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28v3/r1_ot_s81sl_leaf__t21/reh.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch3/claude/DIE-S81/rehearse/t28v3/r1_ot_s81sl_leaf__t21 -- env R | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./reh.log: bi
- 2026-12-25 10:04 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-1148577-1798221801 on loved-redfish: rc=127 after 78 s, ended 18:04:35, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v8/job_lepp.log, cmd: --mem 16 --threads 7 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v8 -- bash lepp_dhq.sh | class=SETUP cause=OT-RUN-EVIDENCE ./job_lepp.log: lepp_dhq.sh: line 5:
- 2026-12-25 10:04 PST DIED [S81-RTL-MAIN] ot-run otrun-civil-redfish-2367175 on civil-redfish: rc=78 after 1 s, ended 18:04:35, log none, cmd: --mem 45 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/t29cmp/runA -- python3 -I /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (112 of 150 GB scratch free); a draining host takes 
- 2026-12-25 10:04 PST DIED [S81-RTL-MAIN] ot-run otrun-civil-redfish-2367170 on civil-redfish: rc=78 after 1 s, ended 18:04:35, log none, cmd: --mem 45 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/t29cmp/runB -- python3 -I /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (112 of 150 GB scratch free); a draining host takes 
- 2026-12-25 10:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 10:07 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3222314 on ubuntu: rc=78 after 0 s, ended 10:07:32, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/i3.res, cmd: --mem 65 --threads 16 --dir /dev/shm/SVC-RTL/h1/cc --hosts intel3 -- xargs -a /dev/shm/SVC-RTL/h1/cc/i3.txt -P 2 -L 1 bash /dev/shm/SVC-RTL/ | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL/h1/cc is under /dev/shm, a RAM filesystem (it
- 2026-12-25 10:07 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3222316 on ubuntu: rc=78 after 0 s, ended 10:07:32, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/i2.res, cmd: --mem 95 --threads 24 --dir /dev/shm/SVC-RTL/h1/cc --hosts intel2 -- xargs -a /dev/shm/SVC-RTL/h1/cc/i2.txt -P 3 -L 1 bash /dev/shm/SVC-RTL/ | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL/h1/cc is under /dev/shm, a RAM filesystem (it
- 2026-12-25 10:07 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3222315 on ubuntu: rc=78 after 0 s, ended 10:07:32, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/tb.res, cmd: --mem 36 --threads 8 --dir /dev/shm/SVC-RTL/h1/cc --hosts intel3 -- xargs -a /dev/shm/SVC-RTL/h1/cc/tb.txt -P 6 -L 1 bash /dev/shm/SVC-RTL/h | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL/h1/cc is under /dev/shm, a RAM filesystem (it
- 2026-12-25 10:07 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1184663-1798221859 on loved-redfish: rc=1 after 213 s, ended 18:07:45, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_lw.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./r3_lw.log: FileNotFoun
- 2026-12-25 10:08 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1184626-1798221859 on loved-redfish: rc=1 after 273 s, ended 18:08:45, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./r3_iq.log: OT-RUN-EVID
- 2026-12-25 10:08 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1183053-1798221858 on loved-redfish: rc=1 after 273 s, ended 18:08:45, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_iq.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./r3_kv.log: FileNotFoun
- 2026-12-25 10:09 PST DIED [S81-STREET] ot-run oth-ubuntu-3737965-1798222137 on mighty-parakeet: rc=1 after 12 s, ended 18:09:06 env=wave+9, log /srv/opentallas-scratch2/claude/S81-STREET/st/ev_leaf.log, cmd: --mem 40 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/st -- bash /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ev_leaf.log: EV-STOP no 3_
- 2026-12-25 10:09 PST DIED [KV-HUBS] ot-run oth-ubuntu-3422420-1798221697 on mighty-parakeet: rc=1 after 504 s, ended 18:09:52, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2p.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2p -- bash /srv/opentallas-scratch2/claude/KV-H | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./hook_check.log: FileNotF
- 2026-12-25 10:11 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3245496 on ubuntu: rc=78 after 0 s, ended 10:11:07, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rd.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /dev/shm/SVC-RTL-H2 -- bash /dev/shm/SVC-RTL-H2/j2.sh rd OT_SVC_ATT_RDPIPE OT_SVC_ATT_RDP | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL-H2 is under /dev/shm, a RAM filesystem (its recor
- 2026-12-25 10:11 PST DIED [SVC-RTL] ot-run otrun-ubuntu-3245494 on ubuntu: rc=78 after 0 s, ended 10:11:07, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_mem1.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /dev/shm/SVC-RTL-H2 -- bash /dev/shm/SVC-RTL-H2/j1.sh 1 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL-H2 is under /dev/shm, a RAM filesystem (its records spend memory and its disk h
- 2026-12-25 10:12 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1473415-1798222303 on loved-redfish: rc=1 after 25 s, ended 18:12:05, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/r3_ms.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=SETUP cause=OT-RUN-EVIDENCE ./r3_ms.log: FileNotFoundError: [Errno 2]
- 2026-12-25 10:12 PST DIED [C1X-B] ot-run otrun-outgoing-giraffe-1451860 on outgoing-giraffe: rc=78 after 0 s, ended 18:12:47 env=wave+6, log none, cmd: --mem 38 --threads 6 --dir /dev/shm/C1X-B/kit_c1xr7cs/gen/dsdv_slice_c1x_C__t7 --stage /dev/shm/C1X-B/kit_c1xr7cs/gen/dsdv_slice_c1x_C__t7 - | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/C1X-B/kit_c1xr7cs/gen/dsdv_slice_c1x_C__t7 is under /dev/shm, a RAM filesystem (
- 2026-12-25 10:14 PST DIED [C1X-B] ot-run otrun-outgoing-giraffe-1483548 on outgoing-giraffe: rc=78 after 1 s, ended 18:14:01, log none, cmd: --mem 45 --threads 6 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/kit_c1xr7ck/x35job --stage /srv/opentallas-scratch2/claude/S81- | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (71 of 90 GB scratch free); a draining host takes no 
- 2026-12-25 10:14 PST DIED [SVC-RTL] ot-run oth-ubuntu-1542222-1798222361 on ubuntu: rc=127 after 133 s, ended 10:14:49, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_mem1.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/j1.sh 1 | class=RUNTIME-INPUT-MISSING cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: bash /dev/
- 2026-12-25 10:14 PST DIED [SVC-RTL] ot-run oth-ubuntu-1542644-1798222361 on ubuntu: rc=127 after 133 s, ended 10:14:49, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_pvh.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/j2.sh pvh OT_ | class=RUNTIME-INPUT-MISSING cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: bash 
- 2026-12-25 10:14 PST DIED [SVC-RTL] ot-run oth-ubuntu-1542602-1798222361 on ubuntu: rc=127 after 136 s, ended 10:14:52, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_rd.out, cmd: --hosts intel2 --mem 30 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2_topt -- bash /dev/shm/SVC-RTL-H2/j2.sh rd OT_S | class=RUNTIME-INPUT-MISSING cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: bash /

