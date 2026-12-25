# COORD snapshot 2026-12-25 08:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ce5e6d959f41

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 42 live
- S81-LEAF agent ? last post 2026-12-25 07:59 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- hub-coord agent ? last post 2026-12-25 07:58 DIED
- COUNT agent ? last post 2026-12-25 07:58 DIED
- SVC-LO-C agent ? last post 2026-12-25 07:56 DIED
- TOOLFIX agent ? last post 2026-12-25 07:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 07:55 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 07:55 DIED
- FLEET-FIX agent ? last post 2026-12-25 07:54 KEEP-SWEEP
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- C1X-A agent ? last post 2026-12-25 07:53 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 07:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 07:52 STATE
- HEAD-REBUILD agent ? last post 2026-12-25 07:52 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 07:51 DIED
- S81-GUNIT-SCAN agent ? last post 2026-12-25 07:50 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 07:49 STATUS
- SMELL-WATCH agent ? last post 2026-12-25 07:46 SMELL
- HEAD-DRC-FIX agent ? last post 2026-12-25 07:45 DIED
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-25 07:39 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- CBC-RULES-1119 agent ? last post 2026-12-25 07:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT
- MERGE-QUEUE-1 agent ? last post 2026-12-25 07:07 STATE
- private agent ? last post 2026-12-25 07:06 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 07:00 STATE
- S81-RTL-MAIN agent ? last post 2026-12-25 06:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 06:46 ALARM
- SVC-RTL agent ? last post 2026-12-25 06:33 DIED
- KV-HUBS agent ? last post 2026-12-25 06:27 DIED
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
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 08:00 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 77 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (346.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (346.1h) · owner S81-INT-R3
- [ ] STALE.KV 71 (cores 0, types 71) · by owner: OPUS-FIX-KV-PV-R7 23, OPUS-FIX-KV-HGI-R6 22, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1111.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (344.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (316.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (276.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (205.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4157 commits / missing none
- TOOLS-LAG qwen_kvsys 4157 commits / missing none
- TOOLS-LAG s81 4157 commits / missing none
- TOOLS-LAG s81_head 83 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 07:05 | tolera L39.49/112 units0 free158G | loved- L66.03/96 units10 free116G | outgoi L69.14/96 units19 free142G | renewe L78.46/96 units20 free222G | civil- L62.79/96 units23 free131G | mighty L16.94/96 units11 free188G | exact- L68.89/96 units16 free134G | helped L68.48/112 units19 free147G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    08:00:19 up 62 days,  3:40, 212 users,  load average: 86.28, 78.64, 60.35

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 148 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 303 GB (avail 646, reserve 220.4, fresh 16, peak 57.8) load 62/96 run 13 threads 208/96 root 74% scratch 187 GB
    epyc8 admits 319 GB (avail 461, reserve 0, fresh 0, peak 403.7) load 61/96 run 19 threads 336/96 root 73% scratch 127 GB
    epyc9 admits 485 GB (avail 614, reserve 0, fresh 0, peak 518.8) load 61/96 waiters 9:164 GB oldest 0.0 h run 24 threads 428/96 root 71% scratch 125 GB DRAINING 
    epyc10 admits 285 GB (avail 399, reserve 0, fresh 0, peak 994.4) load 82/96 waiters 4:115 GB oldest 0.0 h run 27 threads 579/96 root 65% scratch 121 GB DRAINING
    epyc13 admits 289 GB (avail 653, reserve 232.6, fresh 16, peak 66.8) load 21/96 run 15 threads 881/96 root 52% scratch 156 GB
    epyc14 admits 368 GB (avail 634, reserve 0, fresh 0, peak 505.3) load 60/96 run 31 threads 386/96 root 70% scratch 100 GB
    intel3 admits 318 GB (avail 564, reserve 0, fresh 0, peak 291) load 105/112 run 28 threads 438/112 root 70% scratch 127 GB
    next 16-thread 32 GB job -> epyc13

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 07:56:33 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 07:56:42 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 346.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 346.1 h, FLAGGED
    2026-12-25 07:59:53 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-25 07:59:56 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-25 07:59:56 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-25 07:59:58 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 06:52 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2128): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-
- 2026-12-25 06:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 06:52 PST: 130 running jobs, PROGRESSING 121, PLATEAU 1, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 07:00 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 15:00Z: MemAvailable 665 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 07:00 PST SMELL [SMELL-WATCH -> KV-HUBS; cc COORD] 1 kit-class(es): kv3_hub_Wo 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 14 timing-driven passes (> 8); render epyc9:/srv/opentallas-scratch2/claude/KV-HUBS/kits/wo_h8/gen/kv3_hub_Wo/smell_review/3_3_place_gp-1225-0700PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep ru
- 2026-12-25 07:01 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-A, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_ctl PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-A/sle_ctl__cla4f6f12f_1225090749/gen/sle_ctl__cla4f6f12f/vis_review/place-gp-1225-0700PST (floorplan.png, density.png, S
- 2026-12-25 07:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 125 containers {'NO-PROGRESS': 2, 'YOUNG': 71, 'NO-DATA': 28, 'KEEP': 15, 'PROGRESS': 9}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 13.8 h] REPORT-ONLY: lane-own kit (Q; epyc9 kind_poitras out [NO-PROGRESS: no new non-iteration log line for 12.0 h] REPORT-ONLY: n
- 2026-12-25 07:02 PST DIED [hub-coord] ot-run oth-ubuntu-487789-1798183846 on tolerant-swine: rc=1 after 27102 s, ended 07:02:24, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pv082a7609.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv082a7609 --hosts intel3 -- env OT_ | class=DESIGN
- 2026-12-25 07:06 PST DIED [private] ot-run oth-ubuntu-226472-1798194865 on renewed-glider: rc=3 after 16346 s, ended 15:06:46, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/hc1_e683/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/hc1_e683/j --mem 72 --threads 24 --max-wait 144 | class=TOOL-TRACEBACK cause=Error: route.tcl, 6 DRT-0206
- 2026-12-25 07:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 07:09 PST DIED [hub-coord] ot-run oth-ubuntu-1845795-1798190218 on tolerant-swine: rc=1 after 21157 s, ended 07:09:28, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r1__t1__cl49d7a23e__pv152ea348.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv152ea348 --hosts epyc10 - | cl
- 2026-12-25 07:15 PST SMELL [SMELL-WATCH -> S81-LEAF; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t31 4_1_cts [CTS] intel3: post-CTS setup -419 ps (< -100); post-CTS hold -58 ps (< -50); render host-unfit: /srv/opentallas-scratch2 has 144 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-25 07:16 PST PLATEAU-ACT [PLATEAU-ACT -> HEAD-REBUILD; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): hd_lep0N epyc14 oth-ubuntu-2511177-1798181705: DRT flat but low (1 violations, best fell 0.0 % (< 5 %) over the last 26 iterations (3.0 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now; ECO-HANDOFF (report-only, auto at <= 20 violations): would arm QC-DRT-ECO waiter.sh
- 2026-12-25 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 07:20 PST DIED [S81-LEAF] ot-run oth-ubuntu-2058935-1798182397 on renewed-glider: rc=6 after 29642 s, ended 15:20:33 env=wave+9, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/rebuild/serdes__t1__clfe1f0815/gen/grt_serdes__t1__clfe1f0815.log, cmd: --mem 50 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/rebuild/serdes__t1__clfe1f0815/gen/serdes__t1__clfe1f0815 --stage / | class=DESIGN-
- 2026-12-25 07:22 PST DIED [S81-SLICE] ot-run oth-ubuntu-391230-1798208330 on mighty-parakeet: rc=1 after 3820 s, ended 15:22:26, log /srv/opentallas-scratch2/claude/S81-SLICE/enge2/synth.log, cmd: --mem 40 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/enge2 -- bash /srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./synth.log: LEC_ASYNC: pre-route LEC 
- 2026-12-25 07:23 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2099): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-
- 2026-12-25 07:26 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_glue: FAILED: clock: step failed: None; pads: step failed: None; register: register loop wrote no certified acl.odb (rc 3, /srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG6x/ptG5__s2r1/glue/s2close/i1_register.log); setup: step failed: None (592 setup ends, 2494 internal hold ends still open) | timed from fresh (no record of this database) | f
- 2026-12-25 07:30 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): out check [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 07:31 PST RENDER [SMELL-WATCH -> KV-HUBS; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wo PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-HUBS/kits/wo_h8/gen/kv3_hub_Wo/vis_review/place-gp-1225-0730PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cent
- 2026-12-25 07:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-636364-1798199446 on civil-redfish: rc=4 after 13269 s, ended 15:31:46 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_kv_leaf__t4_r2/gen/grt_ot_s81sl_kv_leaf__t4.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_kv_leaf__t4_r2/gen/ot_s81sl_kv_leaf__t4 --stage /srv | class=DESIGN-FAIL 
- 2026-12-25 07:35 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 15:35Z: MemAvailable 445 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 07:35 PST DIED [DIE-QC2] ot-run oth-ubuntu-2966661-1798203990 on outgoing-giraffe: rc=1 after 8949 s, ended 15:35:34, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobqdj_C.log, cmd: --mem 90 --threads 14 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- bash qdj.sh C | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./jobqdj_C.log: QJEND rc=1; job log tail: ./jo
- 2026-12-25 07:39 PST DIED [DIE-QC2] ot-run oth-ubuntu-2965038-1798203988 on outgoing-giraffe: rc=1 after 9179 s, ended 15:39:22, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobqdj_B.log, cmd: --mem 90 --threads 14 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- bash qdj.sh B | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./jobqdj_B.log: QJEND rc=1; job log tail: ./jo
- 2026-12-25 07:40 PST DIED [hub-coord] ot-run oth-ubuntu-734125-1798195631 on tolerant-swine: rc=1 after 17578 s, ended 07:40:04, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/md_pv4ef1b59c.log, cmd: --mem 48 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts epyc9 -- env OT_LANE=S81-COL bash /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-25 07:44 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-25 07:44 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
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

