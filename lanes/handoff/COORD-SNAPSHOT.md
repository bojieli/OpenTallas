# COORD snapshot 2026-12-24 19:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: fbcd9d5f411d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 47 live
- CLOSURE-SVC-LO agent ? last post 2026-12-24 18:58 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 18:58 DIED
- LECFS-HDCTL agent ? last post 2026-12-24 18:58 DIED
- private agent ? last post 2026-12-24 18:57 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 18:57 DIED
- FLEET-FIX agent ? last post 2026-12-24 18:53 FLEET-FIX
- NOPROG-FIX-1115 agent ? last post 2026-12-24 18:52 STATE
- RS-T6-ROWS agent ? last post 2026-12-24 18:52 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 18:51 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 18:47 ALERT
- SMELL-WATCH agent ? last post 2026-12-24 18:47 RENDER
- COLUMNS-STAGE2 agent ? last post 2026-12-24 18:41 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 18:40 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 18:40 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 18:39 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 18:37 DIED
- SIGN-HEAD agent ? last post 2026-12-24 18:33 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 18:30 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 18:29 STATUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 18:25 NEEDS-ACTION
- SIGN-QC-SLW agent ? last post 2026-12-24 18:21 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 18:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 18:17 HOURLY
- KV-TIME-SIGN agent ? last post 2026-12-24 18:17 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 18:16 DIED
- DIE-QC2 agent ? last post 2026-12-24 18:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 18:07 STATE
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
- QC-REBUILD-3 agent ? last post 2026-12-24 16:43 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 16:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:30 STATE
- SIGN-KV2 agent ? last post 2026-12-24 16:30 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-24 16:10 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 16:04 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 16:03 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 19:00 PST)
count_hourly (row 2026-12-24 18:05): signed any plan 655 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 104/126 signed · kit rows: other flow error 17 (cbn_q00__cldbcda913, +16) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 59 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 7 (cores 1, types 6) · by owner: S81-INT-R3 7
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.1h) · owner S81-INT-R3
- [ ] STALE.KV 57 (cores 3, types 54) · by owner: OPUS-FIX-KV-HGI-R6 17, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 3, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1098.6h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (333.1h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (331.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (263.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (192.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3814 commits / missing none
- TOOLS-LAG qwen_kvsys 3814 commits / missing none
- TOOLS-LAG s81 3814 commits / missing none
- TOOLS-LAG s81_head 11 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 18:05 | tolera L146.15/112 units0 free153G | loved- L99.83/96 units36 free191G | outgoi L57.63/96 units21 free166G | renewe L112.75/96 units20 free304G | civil- L125.76/96 units37 free264G | mighty L115.13/96 units33 free250G | exact- L85.48/96 units20 free151G | helped L150.92/112 units31 free163G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   43G  91% /
    19:00:23 up 61 days, 14:40, 222 users,  load average: 120.37, 123.34, 128.62

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 104 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 194 GB (avail 366, reserve 36.4, fresh 0, peak 87.5) load 89/96 run 28 threads 418/96 root 63% scratch 82 GB DRAINING (82 of 90 GB, new job dirs re
    epyc8 admits 190 GB (avail 340, reserve 0, fresh 0, peak 227.3) load 50/96 waiters 1:40 GB oldest 0.0 h run 23 threads 386/96 root 72% scratch 109 GB
    epyc9 admits 291 GB (avail 454, reserve 0, fresh 0, peak 360.7) load 70/96 run 24 threads 324/96 root 66% scratch 227 GB
    epyc10 admits 44 GB (avail 143, reserve 0, fresh 0, peak 273.9) load 66/96 waiters 2:96 GB oldest 0.4 h run 32 threads 718/96 root 66% scratch 232 GB
    epyc13 admits 152 GB (avail 344, reserve 35.9, fresh 0, peak 107.8) load 149/96 run 40 threads 720/96 root 60% scratch 216 GB
    epyc14 admits 125 GB (avail 267, reserve 0, fresh 0, peak 317.9) load 91/96 run 22 threads 1005/96 root 66% scratch 184 GB
    intel3 admits 201 GB (avail 384, reserve 0, fresh 0, peak 94.6) load 91/112 run 23 threads 895/112 root 69% scratch 150 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 19:00:04 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t5: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-24 19:00:05 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl7a55c676: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 19:00:05 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t7: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s
    2026-12-24 19:00:05 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-24 19:00:06 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc7 -> epyc8 (most free memory)
    2026-12-24 19:00:06 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 18:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 3 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 18:17 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): kv3_pv_v2 run [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:17 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-1848047-1798158837 on ubuntu: rc=3 after 6214 s, ended 18:17:25, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/close_hroot.log, cmd: --mem 55 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIGN | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hroot/close_005821.log:
- 2026-12-24 18:18 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v7 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7/vis_review/place-gp-1224-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: s
- 2026-12-24 18:18 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2462809-1798165060 on mighty-parakeet: rc=127 after 51 s, ended 02:18:24, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q/q.log, cmd: --mem 14 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q -- docker run --rm --netwo | class=SETUP cause=OT-RUN-EVIDENCE ./q.log: docker: Error response from daemon:
- 2026-12-24 18:18 PST FLEET-FIX [FLEET-FIX -> COORD] 02:18Z epyc9 scratch2 free 294.4 GB (+8.1 GB/h since watch start); epyc8 scratch2 free 156 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 18:18 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t7 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L14/t7fp_cts/dsdv_slice_c1x_C__t7/vis_review/place-gp-1224-1815PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
- 2026-12-24 18:18 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3202982-1798162954 on loved-redfish: rc=3 after 6332 s, ended 02:18:55, log /srv/opentallas-scratch2/claude/QC-IDLE-5/ss_fe7/ss.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/ss_fe7 --mem 90 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-IDLE-5 python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ss.log: - stage 1 record: timing, LEC a
- 2026-12-24 18:19 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2493665-1798165126 on mighty-parakeet: rc=1 after 48 s, ended 02:19:28, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q/q.log, cmd: --mem 14 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q -- docker run --rm --netwo | class=TOOL-TRACEBACK cause=Error: q.tcl, 14 Invalid method. Must be one of: conf
- 2026-12-24 18:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2566146-1798165233 on mighty-parakeet: rc=1 after 43 s, ended 02:21:13, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q/q.log, cmd: --mem 14 --threads 2 --disk 2 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08q -- docker run --rm --netwo | class=TOOL-TRACEBACK cause=Error: q.tcl, 20 Invalid method. Must be one of: conf
- 2026-12-24 18:21 PST DIED [private] ot-run oth-ubuntu-2584493-1798164366 on outgoing-giraffe: rc=4 after 943 s, ended 02:21:46, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/s
- 2026-12-24 18:22 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 02:22Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 18:23 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1761667-1798160720 on loved-redfish: rc=137 after 4669 s, ended 02:23:01 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_relaunch_place.log, cmd: --mem 48 --threads 8 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7 --  | class=OOM cause=OT-RUN-EVIDENCE ./pack34/dump.log: 
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_kvs_pcf_golden1224_rb signed but not counted for 3.3 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcf/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_astk_ex_s_golden1224_rb signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.4 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_astk_ex_s/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_pv_fin_s8_pin_golden1224_rb signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_pv_fin_s8_pin/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w32_ns_58467_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.2 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w32_ns_58467/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w525_ns_4e51a_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.4 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w525_ns_4e51a/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w652_ns_2a350_ctx signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w652_ns_2a350/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_hr_core_rx_golden1224_rb signed but not counted for 3.2 h: missing gate export (set aside: not exported after one retry (spool age 2.4 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_hr_core_rx/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w524_ns_52911_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w524_ns_52911/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w781_ns_9f2d9_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w781_ns_9f2d9/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w292_ns_abd47_ctx signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w292_ns_abd47/so_ctx/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/kv_cland_w1057_ew_94a44_golden1224_rb signed but not counted for 3.1 h: missing gate export (set aside: not exported after one retry (spool age 2.3 h): /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/kv_cland_w1057_ew_94a44/so_rb/signoff.json); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-24 18:26 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3136789-1798165600 on outgoing-giraffe: rc=10 after 7 s, ended 02:26:43 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/route_t15b.log, cmd: --mem 50 --threads 16 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15 --hosts epyc8 --strict-host -- bash /srv/op | class=SETUP cause=FAIL_PREFLOOR stage resume: goal do-5_
- 2026-12-24 18:26 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 18:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 18:30 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3867760-1798152690 on civil-redfish: rc=2 after 13136 s, ended 02:30:22, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_slice_c1x_C__t6-d28a1555ac70/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/dsdv_slice_c1x_C__t6-d28a1555ac70 -- env OT_DRC_TRU | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./
- 2026-12-24 18:30 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD-OWN; cc COORD] 1 kit-class(es): TILELAYERS_DO_NOT_COUNT otrun [SILENT] epyc13: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:31 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:31 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-3321257-1798165912 on renewed-glider: rc=1 after 5 s, ended 02:31:54, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/col_h9_r0_p6__t1__pvea45abf3/eco6/ot-run.log, cmd: --mem 60 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/col_h9_r0_p6__t1__pvea45abf3/eco | class=DESIGN-FAIL cause=OT-RUN-EVIDE
- 2026-12-24 18:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 02:32Z: MemAvailable 32 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 18:32 PST RENDER [SMELL-WATCH -> S81-INT-R3, CLOSURE-SVC-LO, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t4 GRT on intel3: intel3:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T4g/kit/gen/svc_lo_dsdv_svc_rs__t4/vis_review/grt-1224-1830PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Laun
- 2026-12-24 18:33 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3356619-1798160648 on civil-redfish: rc=3 after 5349 s, ended 02:33:10, log /srv/opentallas-scratch2/claude/SIGN-HEAD/dt_hd_spn/run.log, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/dt_hd_spn -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I /srv | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH FAILED Called
- 2026-12-24 18:35 PST DIED [private] ot-run oth-ubuntu-3296672-1798165974 on outgoing-giraffe: rc=3 after 128 s, ended 02:34:59, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT/logs/otrun_s3g.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/nk_t6_DO_NOT_COUNT --mem 40 --threads 16 --max-wai | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE 
- 2026-12-24 18:37 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-59014-1798162662 on civil-redfish: rc=3 after 3596 s, ended 02:37:33, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rbq/slw_su_l0__cl1a1c1f8f-779aec274dbf/check.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rbq/slw_su_l0__cl1a1c1f8f-779aec274dbf --mem 56 --threads 8  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c
- 2026-12-24 18:39 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2600502-1798164408 on outgoing-giraffe: rc=1 after 1938 s, ended 02:39:01, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4j/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r16t4j -- sg ubuntu -c env PYTHOND | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-24 18:39 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3289587-1798165953 on outgoing-giraffe: rc=1 after 421 s, ended 02:39:31, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9y/fs_scan.log, cmd: --mem 30 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9y -- env OT_REPO_ROOT=/srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fs_scan.log: FSTART_DEPTH_SC
- 2026-12-24 18:39 PST FLEET-FIX [FLEET-FIX -> COORD] 02:39Z epyc9 scratch2 free 271.7 GB (+7.3 GB/h since watch start); epyc8 scratch2 free 126 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 18:39 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1755): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 18:40 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2928717-1798166145 on mighty-parakeet: rc=1 after 269 s, ended 02:40:10, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/probe_pic/v10_cut_all.log, cmd: --mem 40 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/probe_pic -- docker run --rm -v /srv/o | class=TOOL-TRACEBACK cause=Error: cut_all.tcl, 26 expected i
- 2026-12-24 18:40 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-3988575-1798135722 on civil-redfish: rc=2 after 30706 s, ended 02:40:23 env=wave+6, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8sp1i/route.launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t8sp1i/gen -- bash  | class=TOOL-TRACEBACK cause=Error: resize.tc
- 2026-12-24 18:41 PST DIED [COLUMNS-STAGE2] ot-run oth-ubuntu-3081076-1798166501 on mighty-parakeet: rc=4 after 5 s, ended 02:41:43 env=wave+0, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/pvea_work/ot-run.log, cmd: --mem 100 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/hold1/pvea_work -- env OT_LANE=S81-C | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot-run.
- 2026-12-24 18:45 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1503812-1798166646 on loved-redfish: rc=1 after 104 s, ended 02:45:45, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo/run2.out, cmd: --mem 24 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/pinov/z6lo -- bash run2.sh | class=RUNTIME-INPUT-MISSING cause=cut: g600/CHECK.tsv: No such file or directory | evidenc
- 2026-12-24 18:45 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc7: log silent 1.8 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:46 PST SMELL [SMELL-WATCH -> SIGN-QC-QFD-OWN; cc COORD] 1 kit-class(es): odb otrun [SILENT] epyc13: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 18:47 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: 3311679 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v1nB_pv_v1n_1224/c5_v1n_v1nB_1224/gen/kv3_pv_v1n/vis_review/place-gp-1224-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (O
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

