# COORD snapshot 2026-12-24 19:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 5581cca4a7ac

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- DIE-HEAD-PIPE agent ? last post 2026-12-24 19:29 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 19:28 STATUS
- private agent ? last post 2026-12-24 19:28 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 19:27 ALERT
- QC-REBUILD agent ? last post 2026-12-24 19:27 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 19:25 NEEDS-ACTION
- FLEET-FIX agent ? last post 2026-12-24 19:24 FLEET-FIX
- S81-OUTLINE-FIT agent ? last post 2026-12-24 19:19 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 19:19 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 19:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 19:17 HOURLY
- SMELL-WATCH agent ? last post 2026-12-24 19:16 RENDER
- KV-PV-REBUILD agent ? last post 2026-12-24 19:16 DIED
- QC-REBUILD-3 agent ? last post 2026-12-24 19:15 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 19:13 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 19:11 DIED
- DIE-QC2 agent ? last post 2026-12-24 19:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 19:07 STATE
- SIGN-S81-1222 agent ? last post 2026-12-24 19:06 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 19:05 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 19:01 DIED
- SIGN-HEAD agent ? last post 2026-12-24 19:00 DIED
- LECFS-HDCTL agent ? last post 2026-12-24 18:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 18:52 STATE
- RS-T6-ROWS agent ? last post 2026-12-24 18:52 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 18:41 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 18:40 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 18:39 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 18:37 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 18:18 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 18:16 DIED
- QC-MARKS-SLE agent ? last post 2026-12-24 17:57 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 17:52 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 17:50 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-24 17:45 ALARM
- TOOLFIX-packproof agent ? last post 2026-12-24 17:35 DIED
- M11-SVC-HI agent ? last post 2026-12-24 17:33 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 17:30 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 17:29 DIED
- PLATEAU-ACT agent ? last post 2026-12-24 17:17 PLATEAU-ACT
- MERGE-QUEUE agent ? last post 2026-12-24 17:07 STATE
- FLEET-OPS-R agent ? last post 2026-12-24 16:59 ALERT
- S81-COLUMNS-1221 agent ? last post 2026-12-24 16:55 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 16:48 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:30 STATE
- SIGN-KV2 agent ? last post 2026-12-24 16:30 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 19:30 PST)
count_hourly (row 2026-12-24 19:05): signed any plan 655 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.6h) · owner S81-INT-R3
- [ ] STALE.KV 59 (cores 3, types 56) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 3, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1099.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.6h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (332.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (264.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (193.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3821 commits / missing none
- TOOLS-LAG qwen_kvsys 3821 commits / missing none
- TOOLS-LAG s81 3821 commits / missing none
- TOOLS-LAG s81_head 4 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 19:05 | tolera L125.81/112 units0 free104G | loved- L92.96/96 units26 free75G | outgoi L63.18/96 units23 free106G | renewe L78.46/96 units24 free208G | civil- L74.24/96 units29 free239G | mighty L124.41/96 units38 free213G | exact- L96.63/96 units23 free182G | helped L84.51/112 units21 free138G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    19:30:23 up 61 days, 15:10, 229 users,  load average: 110.28, 106.42, 109.48

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 95 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 135 GB (avail 341, reserve 78, fresh 15, peak 64.9) load 95/96 run 27 threads 509/96 root 63% scratch 115 GB
    epyc8 admits 283 GB (avail 403, reserve 0, fresh 0, peak 281.4) load 56/96 run 22 threads 370/96 root 72% scratch 74 GB DRAINING (74 of 90 GB, new job dirs refu
    epyc9 admits 379 GB (avail 554, reserve 0, fresh 0, peak 234.7) load 89/96 waiters 1:16 GB oldest 0.0 h run 28 threads 320/96 root 66% scratch 99 GB
    epyc10 admits 59 GB (avail 165, reserve 0, fresh 0, peak 204.4) load 99/96 waiters 1:58 GB oldest 0.2 h run 31 threads 804/96 root 66% scratch 325 GB
    epyc13 admits 139 GB (avail 334, reserve 44.9, fresh 0, peak 101.2) load 121/96 run 35 threads 670/96 root 60% scratch 195 GB
    epyc14 admits 177 GB (avail 263, reserve 0, fresh 0, peak 247.7) load 77/96 run 21 threads 955/96 root 66% scratch 153 GB
    intel3 admits 343 GB (avail 603, reserve 0, fresh 0, peak 402.8) load 80/112 run 24 threads 877/112 root 69% scratch 100 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 19:29:58 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 9 famil(ies), 9 representative(s) (high priority), 1 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 
    2026-12-24 19:29:58 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-24 19:29:58 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 3 famil(ies), 3 representative(s) (high priority), 3 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 2 would-b
    2026-12-24 19:29:58 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 5 famil(ies), 5 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 5, schedu
    2026-12-24 19:29:58 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-24 19:30:24 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY s81/dsdv_slice_c1x_C__t8: LBL-DRAFT: lanes/VIS-COVERAGE.tsv row dsdv_slice_c1x_C__t8 is DRAFT: no relaunch / first attempt until its family row

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 18:47 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6629 min, rt/current 252bbfd04d7c: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 18:51 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3122432-1798151623 on tolerant-swine: rc=3 after 15492 s, ended 18:51:51, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf2/slice_station__t27/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf2/slice_station__t27/rb --mem 80 --threads 8 -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./route_binding
- 2026-12-24 18:52 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1769217-1798167029 on loved-redfish: rc=1 after 114 s, ended 02:52:18, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run_g450.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run_g450.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g450/z.log: gaps 3 under60 3 util9>0.5; j
- 2026-12-24 18:52 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1769227-1798167029 on loved-redfish: rc=1 after 126 s, ended 02:52:30, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run_g600b.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run_g600b.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g600b/z.log: gaps 3 under60 3 util9>0.5
- 2026-12-24 18:52 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1769203-1798167029 on loved-redfish: rc=1 after 127 s, ended 02:52:31, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run_g450b.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run_g450b.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g450b/z.log: gaps 3 under60 3 util9>0.5
- 2026-12-24 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 18:52 PST: 176 running jobs, PROGRESSING 166, PLATEAU 0, SLOW 5, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 18:53 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:53Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 18:57 PST DIED [private] ot-run oth-ubuntu-3497641-1798166465 on outgoing-giraffe: rc=3 after 977 s, ended 02:57:19, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_s3g2.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./l
- 2026-12-24 18:57 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3790969-1798167254 on outgoing-giraffe: rc=1 after 203 s, ended 02:57:34, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk/run.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk  | class=TOOL-TRACEB
- 2026-12-24 18:58 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2649407-1798150162 on civil-redfish: rc=137 after 17326 s, ended 02:58:02 env=wave+6, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t2v10c/place_own.out, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_p_t2v10c/kit/gen/svc_lo_dsdv_svc_rs__t2 --stage /srv/ | class=OOM cause=SIGKILL (rc 137), m
- 2026-12-24 18:58 PST DIED [LECFS-HDCTL] ot-run oth-ubuntu-3887221-1798167502 on outgoing-giraffe: rc=3 after 11 s, ended 02:58:29 env=wave+0, log /srv/opentallas-scratch2/claude/LECFS-HDCTL/run_good.log, cmd: --hosts epyc8 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LECFS-HDCTL -- python3 /srv/opentallas-scratch2/claude/LECFS-HDCTL/ | class=SETUP cause=OT-RUN-EVIDENCE ./run_good.log: LEC ERROR: ot_s8
- 2026-12-24 18:58 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2992191-1798165055 on renewed-glider: rc=1 after 2469 s, ended 02:58:40, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_v4_PAD/r1/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_v4_PAD --mem 64 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tru
- 2026-12-24 18:58 PST DIED [LECFS-HDCTL] ot-run oth-ubuntu-3891167-1798167513 on outgoing-giraffe: rc=3 after 8 s, ended 02:58:38 env=wave+0, log /srv/opentallas-scratch2/claude/LECFS-HDCTL/run_swap.log, cmd: --hosts epyc8 --mem 40 --threads 4 --dir /srv/opentallas-scratch2/claude/LECFS-HDCTL -- python3 /srv/opentallas-scratch2/claude/LECFS-HDCTL/ | class=SETUP cause=OT-RUN-EVIDENCE ./run_swap.log: LEC ERROR: ot_s81
- 2026-12-24 19:00 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1762067-1798160720 on loved-redfish: rc=137 after 6907 s, ended 03:00:19 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_relaunch_place.log, cmd: --mem 48 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_pv_1224/c5_v5e_v5eW/gen/kv3_pv_v5e | class=OOM cause=SIGKILL (rc 137), memory limit | e
- 2026-12-24 19:00 PST FLEET-FIX [FLEET-FIX -> COORD] 03:00Z epyc9 scratch2 free 227.6 GB (+5.9 GB/h since watch start); epyc8 scratch2 free 109 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 19:00 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-973090-1798161677 on mighty-parakeet: rc=3 after 5969 s, ended 03:00:42, log /srv/opentallas-scratch2/claude/SIGN-HEAD/rb_hd_spn_wshim_tx/rb.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/rb_hd_spn_wshim_tx/b --mem 55 --threads 8 -- python3 -I /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./route_binding.6123686adf0f7
- 2026-12-24 19:01 PST SMELL [SMELL-WATCH -> KV-DIE-KIT; cc COORD] 2 kit-class(es): bays_tk6k71kx dump [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet | bays_lb5xx02b dump [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-an
- 2026-12-24 19:01 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3894363-1798167520 on outgoing-giraffe: rc=1 after 175 s, ended 03:01:33, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk/run.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/pool/ot_s81sl_leaf__t54__cl706d9749__d9c0e21cae1c/so/tapchk  | class=TOOL-TRACEB
- 2026-12-24 19:01 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): m deck_pin [SILENT] epyc13: log silent 1.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 19:02 PST SMELL [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 kit-class(es): slw_fe_v1__cl95cd1d0c 5_2_route [DRT] epyc10: iteration-3 violations 2940 (> 1500); render render-skipped: MemAvailable 134 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence
- 2026-12-24 19:03 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t30 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t30/vis_review/place-gp-1224-1900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-24 19:03 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 3965814 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224143811/gen/hd_lep0N/vis_review/place-gp-1224-1900PST (floorplan.png, density.png, SMELL.txt with the 
- 2026-12-24 19:05 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t30 PLACE-GP: WNS -3573.8 ps, TNS -2475373, 1665 endpoints < -150; intel3:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t30/vis_review/place-gp-1224-1900PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 19:05 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3756095-1798167089 on renewed-glider: rc=3 after 860 s, ended 03:05:45, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_io_cor_v1-0e5f5164187f/run.log, cmd: --mem 57 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/kv3_io_cor_v1-0e5f5164187f -- env OT_DRC_TRUTH_LOAD_ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-24 19:06 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3496954-1798166463 on outgoing-giraffe: rc=1 after 1554 s, ended 03:06:54 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/dsdv_slice_lepw_mu_LP__t2/D/so.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/dsdv_slice_lepw_mu_LP__t2/D --mem 60 --threads 8 -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=- hold_ff: 
- 2026-12-24 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 19:07 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 03:07Z: MemAvailable 185 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 19:08 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3611250-1798168076 on civil-redfish: rc=1 after 8 s, ended 03:08:00, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/bandprobe_c3xc13f_24.tsv.log, cmd: --mem 12 --threads 2 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222 -- docker run --rm -v /srv/opentallas-scra | class=TOOL-TRACEBACK cause=Error: bandprobe.tcl, 3
- 2026-12-24 19:08 PST DIED [DIE-QC2] ot-run oth-ubuntu-401487-1798159509 on outgoing-giraffe: rc=1 after 8587 s, ended 03:08:09, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4b_o_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2
- 2026-12-24 19:09 PST DIED [private] ot-run oth-ubuntu-4063698-1798167896 on outgoing-giraffe: rc=1 after 269 s, ended 03:09:22, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_so.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 60 --threads 16 --max-wai | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lo
- 2026-12-24 19:11 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1765): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 19:11 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3534450-1798166557 on outgoing-giraffe: rc=1 after 1755 s, ended 03:11:47, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4n/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4n -- sg ubuntu -c env PYTHOND | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-24 19:13 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-185405-1798168390 on renewed-glider: rc=1 after 8 s, ended 03:13:13, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/auto_v2e/ties_ot.log, cmd: --mem 30 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/auto_v2e -- bash /srv/opentallas-scratch2/claude | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ties_ot.log: TIES_RC=1;
- 2026-12-24 19:13 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2370535-1798164868 on mighty-parakeet: rc=3 after 3559 s, ended 03:13:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16rbA/rb.log, cmd: --mem 60 --threads 8 --disk 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c16rbA -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED obstru
- 2026-12-24 19:13 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2626724-1798165390 on mighty-parakeet: rc=1 after 3050 s, ended 03:13:54, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_st_a_v2_PIN/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_st_a_v2_PIN --mem 48 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-24 19:15 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-247730-1798168523 on renewed-glider: rc=14 after 7 s, ended 03:15:26, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4at/floorplan.out, cmd: --mem 32 --threads 8 --hosts epyc9 --strict-host --max-wait 7200 --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4at/gen -- bash /srv/op | class=SETUP cause=OT-RUN-EVIDENCE ./cbf_q00_s2/env_provenance_check.log:
- 2026-12-24 19:15 PST SMELL [SMELL-WATCH -> KV-BRIDGE; cc COORD] 1 kit-class(es): k_hgi_EN_0__1 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 9 -> 6; render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/k_hgi_EN_0__1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one
- 2026-12-24 19:16 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1761810-1798160720 on loved-redfish: rc=137 after 7868 s, ended 03:16:20 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_relaunch_place.log, cmd: --mem 48 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/c5_v7e_v23x/gen/kv3_pv_v7e  | class=OOM cause=SIGKILL (rc 137), memory limit | ev
- 2026-12-24 19:16 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v1n PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/s2q5_pv_v1n_1224/c5_v1n_s2q5_1224/gen/kv3_pv_v1n/vis_review/place-gp-1224-1915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-24 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 3 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 19:18 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-344147-1798168708 on renewed-glider: rc=3 after 16 s, ended 03:18:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_v4_PAD/r1/rb/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_hgi_v4_PAD --mem 63 --threads 8 -- python3 -I /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log: RO
- 2026-12-24 19:19 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-3469459-1798157748 on ubuntu: rc=1 after 11017 s, ended 19:19:16, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/kv3_hgi_v3.run.log, cmd: --mem 35 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hgi_v3/so_001552.lo
- 2026-12-24 19:19 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2779688-1798167689 on tolerant-swine: rc=1 after 1101 s, ended 19:19:46, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w/bind12/bind12.out, cmd: --mem 64 --threads 4 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kvt2w --hosts intel2 --strict-host --no-spill -- bash -c PLAN=/sr | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errn
- 2026-12-24 19:21 PST FLEET-FIX [FLEET-FIX -> COORD] 03:21Z epyc9 scratch2 free 145.9 GB (+3.4 GB/h since watch start); epyc8 scratch2 free 83 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 19:23 PST DIED [private] ot-run oth-ubuntu-257082-1798168766 on outgoing-giraffe: rc=1 after 261 s, ended 03:23:44, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_so2.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 60 --threads 16 --max-wai | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lo
- 2026-12-24 19:24 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 03:24Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 19:24 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 100 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_ectlk_q2_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 19:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:26 PST DIED [private] ot-run oth-ubuntu-473506-1798169177 on outgoing-giraffe: rc=1 after 10 s, ended 03:26:23, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/nk_r2.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622 --mem 12 --threads 2 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./nk_r2.log: AttributeError: m
- 2026-12-24 19:26 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-628089-1798169188 on renewed-glider: rc=1 after 9 s, ended 03:26:32, log none, cmd: --mem 60 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/auto_v2e -- env TIES=/srv/opentallas-scratch2/cl | class=SETUP cause=died after 9 s with no log: the command failed at start (rc 1) | evidence=./precheck.log: PRECHECK_OK [tapgate] /
- 2026-12-24 19:26 PST DIED [private] ot-run oth-ubuntu-478202-1798169186 on outgoing-giraffe: rc=1 after 12 s, ended 03:26:35, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/nk_old.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622 --mem 12 --threads 2 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./nk_old.log: AttributeError:
- 2026-12-24 19:26 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 97 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:27 PST DIED [private] ot-run oth-ubuntu-3083430-1798169180 on loved-redfish: rc=1 after 58 s, ended 03:27:13, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/par.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622 --mem 40 --threads 2 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./par.log: AttributeError: module 
- 2026-12-24 19:27 PST DIED [QC-REBUILD] ot-run oth-ubuntu-3433560-1798151961 on tolerant-swine: rc=1 after 17289 s, ended 19:27:25 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold2/eco2.log, cmd: --mem 100 --threads 16 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold2 -- python3 -I /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco2.log: HEARTBE
- 2026-12-24 19:27 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 4199b6843476: RuntimeError: /srv/opentallas-scratch2/claude/rt: 96 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
- 2026-12-24 19:28 PST DIED [private] ot-run oth-ubuntu-508224-1798169273 on outgoing-giraffe: rc=1 after 32 s, ended 03:28:22, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/nk_r2.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622 --mem 12 --threads 2 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments f
- 2026-12-24 19:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 19:28 PST DIED [private] ot-run oth-ubuntu-525212-1798169306 on outgoing-giraffe: rc=1 after 34 s, ended 03:28:56, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622/nk_old.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/cl622 --mem 12 --threads 2 -- docker run --rm --network  | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments 
- 2026-12-24 19:29 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-723042-1798169337 on renewed-glider: rc=1 after 8 s, ended 03:29:02, log none, cmd: --mem 60 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/auto_v2e -- env TIES=/srv/opentallas-scratch2/cl | class=SETUP cause=died after 8 s with no log: the command failed at start (rc 1) | evidence=./chain/combo.log: File "/srv/opentalla

