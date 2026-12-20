# COORD snapshot 2026-12-20 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0ae266320887

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 15 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-20 05:14 STATUS
- S81-OVFSTOP-10 agent ? last post 2026-12-20 05:14 DIED
- AUTO-CLOSE agent ? last post 2026-12-20 05:04 RESULT
- SMELL-WATCH agent ? last post 2026-12-20 05:01 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-20 05:00 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-20 04:52 STATE
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-20 04:47 DIED
- MERGE-QUEUE agent ? last post 2026-12-20 04:22 DRIFT
- OT-TOOLS-SYNC agent ? last post 2026-12-20 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-20 04:17 HOURLY
- RELAUNCH-ALL-M9 agent ? last post 2026-12-20 04:15 M9-GRANT-ARM
- AUTO-CLEAN agent ? last post 2026-12-20 03:54 INFO
- FLEET-OPS-R agent ? last post 2026-12-20 02:37 ALERT
- FLEET-WATCH-1015 agent ? last post 2026-12-20 02:30 NOTICE
- CODEX-1220 agent ? last post 2026-12-20 02:18 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-20 05:15 PST)
count_hourly (row 2026-12-20 05:05): signed any plan 641 | current plan 502 | deferred re-sign 18 (head 1, kv 2, qc 10, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 13 (cbn_q00__cldbcda913, +12) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (sle_su_l1__clc6d66f5b, +1) · running 1
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (223.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (223.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (223.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (223.4h) · owner QC-PLAN
- [ ] STALE.KV 55 (cores 0, types 55) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 15, KV-WAITBIND-R1 10, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (988.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (223.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (222h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (193.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (154.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (83.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2489 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 7388 taps in 83 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-20 05:05 | tolera L343.04/112 units0 free600G | loved- L297.00/96 units31 free3448G | outgoi L67.34/96 units25 free471G | renewe L164.10/96 units42 free1637G | civil- L77.03/96 units31 free548G | mighty L24.89/96 units33 free2965G | exact- L14.02/96 units15 free1775G | helped L38.51/112 units14 free577G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  335G  110G  76% /
    05:15:23 up 57 days, 55 min, 168 users,  load average: 322.59, 335.56, 337.93

## ot-run status
    ot-run status: localhost admits 0 GB (avail 168, reserve 0, fresh 0, peak 192.6) load 323/112 waiters 5:353 GB oldest 2.8 h run 34 threads 282/112 root 76% scra
    epyc7 admits 19 GB (avail 104, reserve 0, fresh 0, peak 369.4) load 297/96 waiters 18:1583 GB oldest 20.3 h run 31 threads 397/96 root 55% scratch 3443 GB
    epyc8 admits 488 GB (avail 605, reserve 0, fresh 0, peak 536.1) load 80/96 run 25 threads 246/96 root 67% scratch 470 GB
    epyc9 admits 146 GB (avail 300, reserve 0, fresh 0, peak 739.4) load 159/96 run 41 threads 587/96 root 69% scratch 1638 GB
    epyc10 admits 265 GB (avail 482, reserve 0, fresh 0, peak 104.6) load 82/96 run 30 threads 709/96 root 56% scratch 546 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 687 GB (avail 766, reserve 0, fresh 0, peak 0) load 14/96 run 15 threads 119/96 root 20% scratch 1773 GB
    intel3 admits 373 GB (avail 648, reserve 0, fresh 0, peak 232) load 34/112 run 14 threads 309/112 root 8% scratch 576 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 613 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 05:06 --disk 20 GB (default); no refusal on the ot-run side:

## KIT-WAVE (autopilot log, last 6)
    2026-12-20 05:15:00 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH s81/svc_hi_dsdv_svc_rs__t4_att: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-12-20 05:15:00 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-20 05:15:01 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-20 05:15:02 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-20 05:15:02 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-20 05:15:03 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 3887 (every 3, rt tools:3cf80d): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-20 03:37 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:37:06-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 03:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:37:06-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 03:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3251818-1797764984 on civil-redfish: rc=1 after 2065 s, ended 11:44:03, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t33/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t33 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-20 03:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:44:05-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 03:45 PST RENDER [SMELL-WATCH -> KVPVR-RESUME; cc COORD] 1 checkpoint render(s) started: kv3_pv_v4n GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4n_i15m9/gen/kv3_pv_v4n/vis_review/grt-1220-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-12-20 03:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 151 containers {'NO-PROGRESS': 9, 'GRT-LABEL': 1, 'YOUNG': 35, 'NO-DATA': 16, 'KEEP': 74, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGR
- 2026-12-20 03:49 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_gunit__t1: FAILED: clock: RESTORE: no gain: margin -751.68 -> -359.82, failing ends 2845 -> 5347; pads: RESTORE: the step's database is physically worse than its base: the base's router DRC count is unreadable: cannot show the step adds none; setup: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host M
- 2026-12-20 03:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:44:05-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 03:52 PST: 140 running jobs, PROGRESSING 98, PLATEAU 0, SLOW 26, NO-PROGRESS 16, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-20 03:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:44:05-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 03:54 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 40 GB, top writers 4 h: moved 19 GB, COLUMNS-STAGE2 17 GB, S81-LEAF-OVF 4 GB, SIGNOFF-CENSUS 3 GB, S81-OVFSTOP-10 1 GB | epyc7 freed 31 GB, top writers 4 h: COLUMNS-STAGE2 59 GB, SIGNOFF-CENSUS 18 GB, ATTEND 0 GB, AUTO-CLOSE 0 GB, CLOSURE-DRC 0 GB | epyc8 freed 61 GB, top writers 4 h: COLUMNS-STAGE2 60 GB, SIGNOFF-CENSUS 26 GB, S8
- 2026-12-20 03:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:44:05-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:00 PST RENDER [SMELL-WATCH -> CODEX-LEAF-1220; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t8 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-LEAF-1220/t8-wide-m9/gen/ot_s81sl_leaf__t8/vis_review/place-gp-1220-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWN
- 2026-12-20 04:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t10 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t10x_m11/gen/dsdv_slice_c1x_C__t10/vis_review/place-gp-1220-0400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). L
- 2026-12-20 04:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 150 containers {'NO-PROGRESS': 10, 'YOUNG': 31, 'NO-DATA': 13, 'KEEP': 75, 'PROGRESS': 21}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non
- 2026-12-20 04:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:44:05-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T03:44:05-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:09:28-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:15 PST M9-GRANT-ARM [RELAUNCH-ALL-M9 -> COORD] Registered prediction BEFORE launch: cl911743eb V-STARVED M9-grant arm. One arm only; pv3d0d4d97 arm (B) waits for this GRT reading.
- 2026-12-20 04:15 PST RENDER [SMELL-WATCH -> KV-HUBC; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wi GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-HUBC/hubWi_e10/kv3_hub_Wi_1219060512/gen/kv3_hub_Wi/vis_review/grt-1220-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-20 04:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 150 containers {'NO-PROGRESS': 9, 'YOUNG': 30, 'NO-DATA': 13, 'KEEP': 74, 'PROGRESS': 24}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-i
- 2026-12-20 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-20 04:18 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 8b7cec08e480: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-20 04:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:09:28-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:21 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-733793-1797767192 on civil-redfish: rc=1 after 2110 s, ended 12:21:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t44__clf4ea6d4b/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t44__clf4ea6d4b -- python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-20 04:21 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:21:38-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (14 new): epyc10 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc10 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) 
- 2026-12-20 04:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:21:38-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:25 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:21:38-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:28 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h10_r2__t1__cl99efd374__pv1619ecc6: PASS: extracted TT setup 126.16 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 125.9, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -75.73, "internal_hold_ends": 1830, "port_hold_ends_parent": 1233, "passed": false} | final {"tt_wns_ps": 126.16
- 2026-12-20 04:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:21:38-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:30 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 kit-class(es): t5x_m11 5_1_grt [GRT] intel2: overflow 13068 at iteration 10 (> 1000 at iteration >= 10); render intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t5x_m11/gen/dsdv_slice_c1x_C__t5/smell_review/5_1_grt-1220-0430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structu
- 2026-12-20 04:31 PST RENDER [SMELL-WATCH -> CODEX-LEAF-1220; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t72 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-LEAF-1220/t72-splitring/gen/ot_s81sl_leaf__t72/vis_review/place-gp-1220-0430PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-20 04:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 155 containers {'NO-PROGRESS': 9, 'GRT-LABEL': 1, 'YOUNG': 36, 'NO-DATA': 13, 'KEEP': 74, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGR
- 2026-12-20 04:33 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-2317881-1797689682 on tolerant-swine: rc=21 after 80304 s, ended 04:33:01, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-OVFSTOP-10/t5x_m11.otrun.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t | class=CANCEL cause=OT-RUN-EVIDENCE ./ds
- 2026-12-20 04:34 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_col_h10_r1__t1__cl95b37463__pva3a8bfd1: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 2627 internal hold ends still open) | timed from /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h10_r1__t1__cl95b37463__pva3a8bfd1/signoff_stage2_20261
- 2026-12-20 04:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:21:38-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:21:38-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:43:09-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:43:09-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:45 PST SMELL [SMELL-WATCH -> CODEX-1220; cc COORD] 1 kit-class(es): iqx-lanes 3_5_place_dp [SILENT] epyc10: log silent 1.2 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/CODEX-1220/iqx-lanes/gen/dsdv_slice_iq_C__t1/smell_review/3_5_place_dp-1220-0445PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-20 04:46 PST SMELL [SMELL-WATCH -> PLACE-S81-LEAF, S81-LANE; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t43 stage2_queue.signoff-census [SILENT] epyc9: log silent 1.1 h (> 1 h); render epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st43-court2/ot_s81sl_leaf__t43/kit/gen/ot_s81sl_leaf__t43/smell_review/stage2_queue.signoff-census-1220-0445PST (rendering). Early trigger (OWNER 04:1x): start the visual re
- 2026-12-20 04:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 150 containers {'NO-PROGRESS': 9, 'YOUNG': 30, 'NO-DATA': 15, 'KEEP': 73, 'PROGRESS': 23}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-i
- 2026-12-20 04:47 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-1783612-1797737073 on mighty-parakeet: rc=137 after 33779 s, ended 12:47:30, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/ftc_deck/run.log, cmd: --mem 48 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/ftc_deck -- docker run --rm --network none --memor | class=OOM cause=OT-RUN-EVIDENCE ./run.log: Elapsed: 13.400s M
- 2026-12-20 04:47 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_col_h9_r1__t1__cl49d7a23e__pv2f96c04f: FAILED: clock: RESTORE: the step's database has 259 shorts (short scan FAIL); pads: RESTORE: the step's database has 285 shorts (short scan FAIL) (0 setup ends, 2936 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 52.85, "setup_ends_below_gate": 0, "int
- 2026-12-20 04:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:43:09-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:51 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_col_h10_r2__t1__cl8b686b3e: FAILED: clock: RESTORE: no gain: margin -7.80 -> -16.69, failing ends 81 -> 356; pads: step failed: REFUSED: all 81 supplied rows were skipped, e.g. OT_HEI skip no_site capture u_bound.u_u_e15w.u_view.u_ha/t[5]: 0 of 1 within 20 um (0 setup ends, 81 internal hold ends still open) | timed from fresh (no record of thi
- 2026-12-20 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 04:52 PST: 134 running jobs, PROGRESSING 94, PLATEAU 0, SLOW 22, NO-PROGRESS 18, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-20 04:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:43:09-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 04:55 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2423546-1797769347 on civil-redfish: rc=1 after 1998 s, ended 12:55:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t47/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/ot_s81sl_leaf__t47 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: D
- 2026-12-20 04:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:55:42-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 05:00 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r1__t1__cl49d7a23e__pv9a5bd576: FAILED: clock: RESTORE: the step's database has 91 shorts (short scan FAIL); pads: RESTORE: the step's database has 457 shorts (short scan FAIL) (0 setup ends, 5099 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -3.65, "setup_ends_below_gate": 0, "in
- 2026-12-20 05:00 PST RENDER [SMELL-WATCH -> CODEX-LEAF-1220; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t8 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-LEAF-1220/t8-dual/gen/ot_s81sl_leaf__t8/vis_review/place-gp-1220-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 
- 2026-12-20 05:01 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-OVFSTOP-10, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_kv512_C__t1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/kv512x_m11/gen/dsdv_slice_kv512_C__t1/vis_review/place-gp-1220-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there
- 2026-12-20 05:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 8 flagged of 147 containers {'NO-PROGRESS': 8, 'YOUNG': 35, 'NO-DATA': 13, 'KEEP': 69, 'PROGRESS': 22}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-i
- 2026-12-20 05:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:55:42-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 05:04 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r1__t1__cl49d7a23e__pvc22584f3: FAILED: clock: RESTORE: the step's database has 106 shorts (short scan FAIL); pads: RESTORE: the step's database has 489 shorts (short scan FAIL) (0 setup ends, 5123 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 16.46, "setup_ends_below_gate": 0, "i
- 2026-12-20 05:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:55:42-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 05:14 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-4062471-1797691944 on tolerant-swine: rc=21 after 80505 s, ended 05:14:04 env=wave+1, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/S81-OVFSTOP-10/lepex_m11.otrun.log, cmd: --mem 64 --threads 12 --hosts intel2 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/l | class=CANCEL cause=OT-RUN-
- 2026-12-20 05:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T04:55:42-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla

