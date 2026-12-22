# COORD snapshot 2026-12-22 11:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6b6b5f44957d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 39 live
- HEAD-LEP0N agent ? last post 2026-12-22 10:59 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 10:58 DIED
- DIE-KV agent ? last post 2026-12-22 10:56 DIED
- PHY-BRIDGE agent ? last post 2026-12-22 10:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 10:52 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-22 10:51 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 10:51 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 10:45 STATE
- FLEET-FIX agent ? last post 2026-12-22 10:45 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-22 10:45 SMELL
- PIN-GAP agent ? last post 2026-12-22 10:45 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 10:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 10:42 STATUS
- M11-SVC-HI agent ? last post 2026-12-22 10:37 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 10:37 STATE
- HEAD-REBUILD agent ? last post 2026-12-22 10:36 DIED
- QC-START agent ? last post 2026-12-22 10:36 DIED
- DIE-HEAD agent ? last post 2026-12-22 10:33 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 10:30 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 10:26 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 10:17 HOURLY
- DIE-HEAD-PIPE agent ? last post 2026-12-22 10:15 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 10:15 ALARM
- AUTO-CLOSE agent ? last post 2026-12-22 10:14 RESULT
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 10:06 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 10:06 DIED
- DIE-QC2 agent ? last post 2026-12-22 10:06 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 10:04 ALERT
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED
- QC-REBUILD agent ? last post 2026-12-22 08:56 STATUS
- S81-OUTLINE-FIT agent ? last post 2026-12-22 08:38 HOURLY
- SIGN-HEAD agent ? last post 2026-12-22 08:35 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 08:33 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 08:28 ALERT
- TRUTH-RECHECK agent ? last post 2026-12-22 08:19 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 11:00 PST)
count_hourly (row 2026-12-22 10:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 58 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (277.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.1h) · owner S81-INT-R3
- [ ] STALE.KV 52 (cores 0, types 52) · by owner: OPUS-FIX-KV-HGI-R6 20, OPUS-FIX-KV-PV-R7 14, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 4, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (207.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (136.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2405 commits / missing none
- TOOLS-LAG qwen_kvsys 5 commits / missing none
- TOOLS-LAG s81 2949 commits / missing none
- TOOLS-LAG s81_head 5 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 10:05 | tolera L11.02/112 units0 free292G | loved- L152.80/96 units35 free1229G | outgoi L80.26/96 units23 free51G | renewe L190.28/96 units61 free245G | civil- L140.70/96 units34 free143G | mighty L227.42/96 units60 free390G | exact- L136.12/96 units38 free159G | helped L151.79/112 units32 free255G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    11:00:26 up 59 days,  6:40, 194 users,  load average: 15.66, 13.28, 13.69

## ot-run status
    ot-run status: localhost admits 818 GB (avail 947, reserve 0, fresh 0, peak 0) load 16/112 run 3 threads 19/112 root 80% scratch 280 GB
    epyc7 admits 108 GB (avail 209, reserve 0, fresh 0, peak 651.1) load 141/96 waiters 23:739 GB oldest 0.5 h run 36 threads 857/96 root 41% scratch 1059 GB
    epyc8 admits 567 GB (avail 673, reserve 0, fresh 0, peak 90.8) load 84/96 run 19 threads 341/96 root 67% scratch 54 GB DRAINING (54 of 90 GB, new job dirs refus
    epyc9 admits 106 GB (avail 238, reserve 0, fresh 0, peak 368.9) load 151/96 waiters 3:183 GB oldest 0.1 h run 53 threads 541/96 root 69% scratch 115 GB
    epyc10 admits 106 GB (avail 238, reserve 0, fresh 0, peak 265) load 138/96 waiters 1:123 GB oldest 3.8 h run 31 threads 575/96 root 76% scratch 112 GB
    epyc13 admits 153 GB (avail 309, reserve 0, fresh 0, peak 632.7) load 197/96 waiters 1:100 GB oldest 4.8 h run 44 threads 602/96 root 67% scratch 357 GB
    epyc14 admits 179 GB (avail 350, reserve 0, fresh 0, peak 427.8) load 151/96 waiters 3:306 GB oldest 0.7 h run 37 threads 483/96 root 21% scratch 67 GB DRAINING
    intel3 admits 40 GB (avail 137, reserve 0, fresh 0, peak 204.6) load 163/112 run 35 threads 384/112 root 8% scratch 227 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 11 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_b: 10:59 --disk 8 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 11 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_a: 11:00 --disk 8 GB; no refusal on the ot-run side: the host queue

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 10:58:51 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 102.2s (after 19 launch(es))
    2026-12-22 10:58:52 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-22 10:58:52 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-22 10:58:52 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-22 10:58:52 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-22 10:59:01 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 277.1 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 277.1 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 10:13 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (272): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 10:14 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_dsdv_slice_lepe_nh_mus_C__t1: FAILED: setup: RESTORE: no gain: margin -787.34 -> -664.19, failing ends 17018 -> 17023 (5881 setup ends, 11137 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -829.34, "setup_ends_below_gate": 5881, "internal_hold_wns_ps": -375.78, "internal_hold_ends": 11137, 
- 2026-12-22 10:15 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3692750-1797962153 on loved-redfish: rc=143 after 1154 s, ended 18:15:03, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/trial1_w1.log, cmd: --mem 20 --threads 4 --disk 3 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- python3 -B /srv/opental | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 10:15 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3696159-1797962156 on loved-redfish: rc=143 after 1151 s, ended 18:15:03, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/trial1_w2.log, cmd: --mem 20 --threads 4 --disk 3 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/wk -- python3 -B /srv/opental | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 10:15 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: ;
- 2026-12-22 10:15 PST SMELL [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h r
- 2026-12-22 10:16 PST DIED [DIE-KV] ot-run oth-ubuntu-2220677-1797963249 on renewed-glider: rc=1 after 611 s, ended 18:16:04, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11b.run, cmd: --mem 30 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9,epyc14,epyc7 -- bash combo_c11b.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c11/chain/combo.log: ModuleNotFoundError: No module 
- 2026-12-22 10:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 10:18 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-898139 on renewed-glider: rc=78 after 5 s, ended 18:18:53, log /srv/opentallas-scratch2/claude/M11-SVC-HI/b5rs/var/otrun.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/b5rs/var -- bash -c python3 -I /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentalla
- 2026-12-22 10:21 PST DIED [S81-START-PROVIDER] ot-run otrun-mighty-parakeet-2089874 on mighty-parakeet: rc=78 after 4 s, ended 18:21:02, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve3m.otrun.log, cmd: --priority die --mem 4 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- env TOOLS=/srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 10:21 PST DIED [DIE-HEAD] ot-run oth-ubuntu-604275-1797963700 on loved-redfish: rc=1 after 18 s, ended 18:21:46, log /srv/opentallas-scratch2/claude/DIE-HEAD/real3dry/kit2.stage.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env KEEP_GB=40 bash /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./real3dry/kit2.stage.log: PIPE_FAIL 
- 2026-12-22 10:22 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 10:22 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc8: rt/current 99f9e89154e9 != hub d943f5afc6e4 ; epyc9 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc9 /usr/local
- 2026-12-22 10:26 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2171967-1797963879 on mighty-parakeet: rc=1 after 132 s, ended 18:26:46, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve3m.otrun.log, cmd: --priority die --mem 4 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- env TOOLS=/srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/solve3m
- 2026-12-22 10:26 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-2200412-1797963974 on mighty-parakeet: rc=1 after 38 s, ended 18:26:47, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve3m.otrun.log, cmd: --priority die --mem 4 --threads 1 --disk 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- env TOOLS=/srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/solve3m.
- 2026-12-22 10:27 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2164606-1797962494 on civil-redfish: rc=1 after 1563 s, ended 18:27:33, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_l1__cla2a78701/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_l1__cla2a78701 --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.log: - 
- 2026-12-22 10:30 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-3884511-1797960728 on renewed-glider: rc=3 after 4707 s, ended 18:30:05, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_fe_v2/run.out, cmd: --mem 56 --threads 8 --hosts renewed-glider --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/passes/sle_fe_v2 -- /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=grep: /srv/opentallas-scratch
- 2026-12-22 10:31 PST DIED [PIN-GAP] ot-run oth-ubuntu-862388-1797964114 on loved-redfish: rc=1 after 596 s, ended 18:31:10, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r1 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 596 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:32 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1235845-1797964344 on loved-redfish: rc=9 after 22 s, ended 18:32:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/slw_st_a_v2__cl9f076a5c/ot.out, cmd: --priority die --hosts epyc7,epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/slw_st_a_v2__cl9f076a5c --mem 128 --threads 8 -- b | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt fr
- 2026-12-22 10:33 PST DIED [DIE-HEAD] ot-run oth-ubuntu-829141-1797964064 on loved-redfish: rc=1 after 334 s, ended 18:33:04, log /srv/opentallas-scratch2/claude/DIE-HEAD/real3dry/kit2.stage.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PIPE_RT=/srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./real3dry/kit2.stage.log: PIPE_
- 2026-12-22 10:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-685429-1797963026 on renewed-glider: rc=1 after 1376 s, ended 18:33:09, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3 -- sg ubuntu -c env PY | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3
- 2026-12-22 10:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-686092-1797963027 on renewed-glider: rc=1 after 1450 s, ended 18:34:23, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att -- sg ubuntu -c env | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/r
- 2026-12-22 10:34 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-685457-1797963026 on renewed-glider: rc=1 after 1451 s, ended 18:34:24, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1 -- sg ubuntu -c env PY | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3
- 2026-12-22 10:35 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-2432282-1797953984 on ubuntu: rc=143 after 10556 s, ended 10:35:35, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/bench6.otrun.log, cmd: --mem 24 --threads 32 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/bench6 -- bash /srv/opentallas-scratch2/claude/HEAD-LE | class=CANCEL cause=OT-RUN-EVIDENCE ./stages/case_rxh2_only/build.log:
- 2026-12-22 10:36 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1939261-1797962515 on renewed-glider: rc=2 after 2395 s, ended 18:36:05 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3/otrun_grt.log, cmd: --mem 48 --threads 12 --hosts epyc7,epyc9,epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t3 -- bash -c do | class=TEST-FAIL cause=OT_LATCH_RESTORE post_cts: 0 f
- 2026-12-22 10:36 PST DIED [QC-START] ot-run otrun-civil-redfish-3116418 on civil-redfish: rc=78 after 4 s, ended 18:36:21, log /srv/opentallas-scratch2/claude/QC-START/runs/dry2/start/ca_v2/log, cmd: --mem 16 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-START -- env QCS_TOOLS=/srv/opentallas-scratch2/claude/QC-START | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 10:36 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1099170 on loved-redfish: rc=1 after 117 s, ended 18:36:23, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r2 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 117 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:36 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-583421 on loved-redfish: rc=1 after 910 s, ended 18:36:24, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r1 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 910 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:36 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3771331-1797964596 on outgoing-giraffe: rc=3 after 733 s, ended 18:36:40, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armM_move/r1/rb/check.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armM_move --mem 72 --threads 8 -- python3 -I /srv/openta | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./r1/rb/check.l
- 2026-12-22 10:36 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3779910-1797964610 on outgoing-giraffe: rc=3 after 731 s, ended 18:36:53, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk/r1/rb/check.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk --mem 72 --threads 8 -- python3 -I /srv/opental | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./r1/rb/check.lo
- 2026-12-22 10:37 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3783404-1797964620 on outgoing-giraffe: rc=1 after 489 s, ended 18:37:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8/so.log, cmd: --hosts outgoing-giraffe --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__cl3edce1b8 --mem 80 --threads 16 -- env OT_A | class=RAIL-KILL cause=OT-RUN-EVIDENCE ./so.log: ot
- 2026-12-22 10:37 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3363280-1797956506 on mighty-parakeet: rc=2 after 8131 s, ended 18:37:08 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gp01_rs_t5_att/otrun.log, cmd: --mem 48 --threads 12 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/gp01_rs_t5_att -- bash -c docker run | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5 PLA
- 2026-12-22 10:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (4 new): epyc7 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc7 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc9 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; ep
- 2026-12-22 10:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-22 10:40 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-973216-1797964274 on loved-redfish: rc=1 after 3584 s, ended 18:40:30 env=wave+1, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913/rb2.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cldbcda913 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 - | class=DESIGN-FAIL cause=./rb2/rb/check.log: ot-run:
- 2026-12-22 10:40 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1184477 on loved-redfish: rc=1 after 240 s, ended 18:40:33, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r3 -- docker run --rm --network none --memo | class=NO-LOG cause=rc 1 after 240 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:40 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1184474 on loved-redfish: rc=1 after 241 s, ended 18:40:34, log none, cmd: --mem 32 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r2 -- docker run --rm --network none --memo | class=NO-LOG cause=rc 1 after 241 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 10:42 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1359642 on loved-redfish: rc=1 after 57 s, ended 18:42:28, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r4 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 57 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:42 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-1358672 on loved-redfish: rc=1 after 59 s, ended 18:42:29, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r4 -- docker run --rm --networ | class=NO-LOG cause=rc 1 after 59 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:42 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3283647-1797963313 on outgoing-giraffe: rc=1 after 1660 s, ended 18:42:49, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/glue --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: 
- 2026-12-22 10:43 PST DIED [DIE-KV] ot-run oth-ubuntu-1116048-1797964492 on renewed-glider: rc=1 after 1181 s, ended 18:43:34, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/combo_c11b.run, cmd: --mem 30 --threads 16 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9,epyc14,epyc7 -- bash combo_c11b.sh | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (default); no refusal on the ot-run
- 2026-12-22 10:44 PST DIED [SIGN-QC-SLE] ot-run otrun-mighty-parakeet-2617996 on mighty-parakeet: rc=78 after 4 s, ended 18:44:20, log none, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498 --mem 20 --threads 2 -- openroad -no_init -ex | class=NOT-RUN cause=NOT-RUN SETUP: interpreter openroad not found on this host (rc 127)
- 2026-12-22 10:44 PST DIED [PIN-GAP] ot-run oth-ubuntu-1532378-1797964963 on loved-redfish: rc=3 after 103 s, ended 18:44:20, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/n3/out_r5 -- docker run --rm --network none --memo | class=NO-PATTERN cause=rc 3 after 103 s, no log
- 2026-12-22 10:44 PST DIED [SIGN-QC-SLE] ot-run otrun-mighty-parakeet-2621262 on mighty-parakeet: rc=78 after 3 s, ended 18:44:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498/pins3498.out, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_fw_v1__cl9d029624__db3498 --mem 20 --threads 2 -- openroad -no_init -ex | class=NOT-RUN cause=NOT-RUN SETUP: interpreter o
- 2026-12-22 10:45 PST DIED [PIN-GAP] ot-run oth-ubuntu-1532531-1797964963 on loved-redfish: rc=3 after 161 s, ended 18:45:19, log none, cmd: --mem 16 --threads 1 --disk 3 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PIN-GAP/hh/out_r5 -- docker run --rm --network none --memo | class=NO-PATTERN cause=rc 3 after 161 s, no log
- 2026-12-22 10:45 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (285): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 10:45 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 3 kit-class(es): lepw_pinacc 5_2_route [DRT] intel3: iteration-3 violations 7953 (> 1500); fell < 70 % from iteration 3 to 6: 7953 -> 2890; render intel3:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/lepw_pinacc/gen/dsdv_slice_lepw_mu_C__t1/smell_review/5_2_route-1222-1045PST (rendering) | m11 5_2_route [DRT] intel3: iteration-3 violations 7862 (
- 2026-12-22 10:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 177 containers {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 2, 'YOUNG': 121, 'NO-DATA': 33, 'KEEP': 12, 'PROGRESS': 6}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.2 h] REPORT-ONLY: lane-own kit (K; epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRE
- 2026-12-22 10:48 PST DIED [S81-GROWTH-PLAN] ot-run otrun-loved-redfish-1593088 on loved-redfish: rc=78 after 7 s, ended 18:48:20, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5t_dry.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opental
- 2026-12-22 10:50 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1633433-1797965371 on loved-redfish: rc=1 after 43 s, ended 18:50:01, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5t_dry.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_tab
- 2026-12-22 10:51 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1692715-1797965472 on loved-redfish: rc=1 after 49 s, ended 18:51:44, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5t_dry.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- b | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_tab
- 2026-12-22 10:51 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3349177-1797963514 on outgoing-giraffe: rc=1 after 2003 s, ended 18:51:53, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/
- 2026-12-22 10:52 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1783283-1797965506 on renewed-glider: rc=1 after 31 s, ended 18:52:05, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt3/ot.out, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt3 --mem 24 --threads 2 -- bash /srv/opentallas-scra | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hol
- 2026-12-22 10:52 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1783756-1797965507 on renewed-glider: rc=1 after 34 s, ended 18:52:08, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt2/ot.out, cmd: --priority die --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/dm_bt2 --mem 24 --threads 2 -- bash /srv/opentallas-scra | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hol
- 2026-12-22 10:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 10:52 PST: 181 running jobs, PROGRESSING 163, PLATEAU 2, SLOW 7, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 10:54 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1849973-1797965625 on ubuntu: rc=1 after 76 s, ended 10:54:54, log none, cmd: --mem 4 --threads 1 --disk 1 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/pin -- bash -c cd /srv/opentallas-scratch2/claud | class=NO-LOG cause=rc 1 after 76 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 10:56 PST DIED [DIE-KV] ot-run oth-ubuntu-1674127-1797965278 on renewed-glider: rc=1 after 532 s, ended 18:56:45, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12t.run, cmd: --mem 44 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash kit_c12t.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c12t/kit.log: type kv3_hg_v1__r88f4bfb40: hard core astk__u_strip_u_strip_
- 2026-12-22 10:58 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2251887-1797963342 on loved-redfish: rc=1 after 2555 s, ended 18:58:12 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/so_orig.log, cmd: --hosts epyc7,epyc9,epyc14 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 60 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS 
- 2026-12-22 10:59 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1421839-1797960626 on ubuntu: rc=21 after 5336 s, ended 10:59:00, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/route_A.otrun.log, cmd: --mem 24 --threads 8 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_ | class=CANCEL cause=OT-RUN-EVIDENCE ./hd_lep0N/run_route.log: make: ***

