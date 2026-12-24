# COORD snapshot 2026-12-24 14:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0329247e6d14

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- FLEET-FIX agent ? last post 2026-12-24 14:12 FLEET-FIX
- S81-COLUMNS-1221 agent ? last post 2026-12-24 14:11 DIED
- SIGN-HEAD agent ? last post 2026-12-24 14:10 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 14:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 14:07 STATE
- SIGN-QC-SLE agent ? last post 2026-12-24 14:07 DIED
- M11-SVC-HI agent ? last post 2026-12-24 14:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 14:06 DIED
- SMELL-WATCH agent ? last post 2026-12-24 14:03 RENDER
- SIGN-KV2 agent ? last post 2026-12-24 14:03 DIED
- hub-git-sync agent ? last post 2026-12-24 14:02 FLEET
- QC-PIPE-RTL agent ? last post 2026-12-24 14:02 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 14:01 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 13:59 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 13:59 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 13:58 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 13:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 13:52 STATE
- svc_lo_helper_rows agent ? last post 2026-12-24 13:49 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 13:48 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 13:44 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 13:41 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 13:36 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 13:36 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 13:34 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 13:32 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 13:30 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 13:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 13:28 WAIT-STATE
- SIGN-S81-1222 agent ? last post 2026-12-24 13:26 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 13:26 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 13:22 STATUS
- S81-DIE-KIT agent ? last post 2026-12-24 13:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 13:17 HOURLY
- DIE-QC2 agent ? last post 2026-12-24 13:16 DIED
- private agent ? last post 2026-12-24 13:08 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 13:07 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 13:06 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 13:03 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 13:00 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 12:49 RESULT
- OT-TOOLS-SYNC agent ? last post 2026-12-24 12:48 ALERT
- TOOLFIX-rcx agent ? last post 2026-12-24 12:36 DIED
- KV-WIDE agent ? last post 2026-12-24 12:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 12:34 DIED
- QC-REBUILD agent ? last post 2026-12-24 12:00 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 14:15 PST)
count_hourly (row 2026-12-24 13:05): signed any plan 653 | current plan 500 | deferred re-sign 23 (kv 3, qc 14, s81 6) | retired-plan 130 (head 1, kv 23, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 103/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 50 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 1, types 7) · by owner: S81-INT-R3 8
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (328.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.4h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 47 (cores 3, types 44) · by owner: KV-WAITBIND-R1 12, OPUS-FIX-KV-PV-R7 12, OPUS-FIX-KV-HGI-R6 9, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1093.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (327h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (298.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (259.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3658 commits / missing none
- TOOLS-LAG qwen_kvsys 3658 commits / missing none
- TOOLS-LAG s81 3658 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 14:05 | tolera L146.99/112 units0 free194G | loved- L147.16/96 units32 free543G | outgoi L113.34/96 units33 free321G | renewe L78.58/96 units25 free190G | civil- L92.23/96 units38 free537G | mighty L175.05/96 units44 free282G | exact- L83.01/96 units25 free277G | helped L159.62/112 units36 free181G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    14:15:25 up 61 days,  9:55, 248 users,  load average: 132.36, 133.59, 149.46

## ot-run status
    ot-run status: localhost admits 105 GB (avail 360, reserve 0, fresh 0, peak 85.8) load 133/112 run 28 threads 976/112 root 91% scratch 187 GB
    epyc7 admits 16 GB (avail 131, reserve 31.5, fresh 0, peak 34.9) load 142/96 run 39 threads 1133/96 root 65% scratch 502 GB
    epyc8 admits 226 GB (avail 422, reserve 0, fresh 0, peak 284.7) load 95/96 run 35 threads 431/96 root 73% scratch 305 GB
    epyc9 admits 114 GB (avail 249, reserve 0, fresh 0, peak 84.7) load 83/96 run 24 threads 461/96 root 66% scratch 180 GB
    epyc10 admits 130 GB (avail 275, reserve 0, fresh 0, peak 201.1) load 80/96 run 34 threads 418/96 root 66% scratch 527 GB
    epyc13 admits 71 GB (avail 225, reserve 40.8, fresh 0, peak 64.4) load 166/96 run 38 threads 579/96 root 61% scratch 284 GB
    epyc14 admits 98 GB (avail 225, reserve 0, fresh 0, peak 158.2) load 94/96 run 27 threads 668/96 root 66% scratch 275 GB
    intel3 admits 86 GB (avail 207, reserve 0, fresh 0, peak 40.6) load 146/112 run 36 threads 964/112 root 69% scratch 174 GB
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 14:12:27 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 128.5s (after 25 launch(es))
    2026-12-24 14:12:28 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-24 14:12:28 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-24 14:12:28 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-24 14:12:28 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-24 14:12:42 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 328.3 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 328.3 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 13:29 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-740576-1798146100 on civil-redfish: rc=1 after 1697 s, ended 21:29:44, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_rs_r15sfdbg/bind.log, cmd: --mem 48 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_rs_r15sfdbg -- sg ubuntu -c env | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueErr
- 2026-12-24 13:30 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-2289212-1798147740 on loved-redfish: rc=1 after 108 s, ended 21:30:39, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/verify1.log, cmd: --mem 12 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach -- env PYTHONDONTWRITEBYTECODE=1 python3 /srv/opental | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./verify1.log: AttributeError: mo
- 2026-12-24 13:31 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-3924267-1798147455 on mighty-parakeet: rc=1 after 427 s, ended 21:31:12, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_pdf75.log, cmd: --mem 45 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_dump.sh /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./plantrun_df75.log: At
- 2026-12-24 13:31 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 2 kit-class(es): tmpljqcua6n lb_1995_1995 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet | cbn_q00__cl622f65d2-76765eae9667 run [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless on
- 2026-12-24 13:32 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-870027-1798137844 on civil-redfish: rc=137 after 10099 s, ended 21:32:19, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/armb_c3xw6/gen/launch.log, cmd: --mem 48 --threads 8 --hosts epyc10 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/c3x_bind/armb_c | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-24 13:32 PST SMELL [SMELL-WATCH -> QC-IDLE-5; cc COORD] 1 kit-class(es): slw_sc_v1__cl64543eaf__cl5e017c6f 4_1_cts [CTS] epyc8: post-CTS hold -275 ps (< -50); render host-unfit: /srv/opentallas-scratch2 has 143 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also mee
- 2026-12-24 13:33 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-3870510-1798147319 on mighty-parakeet: rc=1 after 670 s, ended 21:33:04, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_pbbef.log, cmd: --mem 45 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_dump.sh /srv/opentallas-scratch2/claud | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./plantrun_bbef.log: At
- 2026-12-24 13:33 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 2 kit-class(es): dsdv_slice_c1x_C__t4 5_2_route [DRT] epyc14: iteration-3 violations 7032 (> 1500); fell < 70 % from iteration 3 to 6: 7032 -> 2147; render epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C5/gen/dsdv_slice_c1x_C__t4/smell_review/5_2_route-1224-1331PST (rendering) | dsdv_slice_c1x_C__t8 s2close.queue [SILENT] epyc14: l
- 2026-12-24 13:33 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): tmpmlpounes check [SILENT] intel2: log silent 1.3 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 13:34 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 10 timing-driven passes (> 8); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224124316/gen/hd_lep0N/smell_review/3_3_place
- 2026-12-24 13:34 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-4104674-1798135236 on renewed-glider: rc=2 after 12861 s, ended 21:34:50, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/armb_t7fp/gen/launch.log, cmd: --mem 65 --threads 12 --hosts epyc9 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/armb_t7fp/ge | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./launch.log: FA
- 2026-12-24 13:34 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-331091-1798147478 on renewed-glider: rc=1 after 1231 s, ended 21:34:55, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit4n_v2e_solve/solve_run.log, cmd: --mem 110 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/kit4n_v2e_solve -- env PIPE_RT=/srv/opentallas-scratch2/cla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./solve_r
- 2026-12-24 13:35 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t15 PLACE-GP: WNS -4129.2 ps, TNS -2467435, 1756 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15/vis_review/place-gp-1224-1315PST. Early trigger: start the structural fix now; the kit keeps running.
- 2026-12-24 13:36 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1530656-1798145141 on outgoing-giraffe: rc=124 after 3036 s, ended 21:36:14, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/snap_t6gap/apply.log, cmd: --hosts epyc8 --strict-host --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/snap_t6gap -- timeout 3000 do | class=TIMEOUT cause=timeout (rc 124) | evidence=./
- 2026-12-24 13:36 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-1417661-1798147735 on civil-redfish: rc=3 after 468 s, ended 21:36:38, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/units/kv3_io_cor/rb1/rb.log, cmd: --mem 90 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN/units/kv3_io_cor/rb1 --hosts epyc10 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND RE
- 2026-12-24 13:39 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-627894-1798148353 on loved-redfish: rc=1 after 23 s, ended 21:39:18, log /srv/opentallas-scratch2/claude/M11-SVC-HI/pktest/pack34/dump.log, cmd: --mem 40 -- docker run --rm -v /srv/opentallas-scratch2/claude/M11-SVC-HI/pktest/pack34:/w -v /srv/opentallas-scratch2/claude/M11-SVC-HI/pkt | class=TOOL-TRACEBACK cause=[ERROR STA-0340] cannot open '/w/dump2.tcl'. |
- 2026-12-24 13:40 PST DIED [SIGN-KV2] ot-run oth-ubuntu-665753-1798148444 on renewed-glider: rc=3 after 10 s, ended 21:40:50, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/iocor/rb1/rb.log, cmd: --mem 85 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/iocor/rb1 --hosts epyc9 -- python3 -I /srv/opentallas-scratch | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom
- 2026-12-24 13:41 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 21:41Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 13:41 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-4070376-1798147827 on mighty-parakeet: rc=2 after 690 s, ended 21:41:45, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_phy_bridge__eng/run_kit_eng3.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_phy_bridge__eng/phy_bridge__eng -- bash /srv | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_rou
- 2026-12-24 13:41 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1575595-1798148075 on civil-redfish: rc=3 after 443 s, ended 21:41:54, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t1/r1/rb/check.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dsdv_slice_lepe_nh_mus_LP__t1 --mem 63 --threads 8 -- python3 -I /srv/open | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/
- 2026-12-24 13:42 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-1506780-1798147896 on civil-redfish: rc=1 after 651 s, ended 21:42:13, log /srv/opentallas-scratch2/claude/SPREAD-TOOL-V/dry_r15sf/bind.log, cmd: --mem 60 --threads 4 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL-V/dry_r15sf -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROO | class=NO-PATTERN cause=TYPE_DEFINE_NOEFFECT svc_hi_dsdv_svc_rs__t6: OT_
- 2026-12-24 13:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 21:42Z: MemAvailable 311 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 13:42 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3995032-1798147641 on mighty-parakeet: rc=1 after 938 s, ended 21:42:53, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK2/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK2 --mem 48 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_tr
- 2026-12-24 13:44 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-2746168-1798147461 on outgoing-giraffe: rc=1 after 1195 s, ended 21:44:07, log /srv/opentallas-scratch2/claude/SPREAD-TOOL-V/dry_r15t7/bind.log, cmd: --mem 60 --threads 4 --dir /srv/opentallas-scratch2/claude/SPREAD-TOOL-V/dry_r15t7 -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROO | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: 
- 2026-12-24 13:46 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 13:46 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-259859-1798138801 on mighty-parakeet: rc=1 after 9985 s, ended 21:46:22, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_fw_v3_trim_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_sle_fw_v3_trim_GOLDEN_SIGNOFF_PENDING/run --mem 40 --threa | class=NO-PATTERN cause=ot-run: io 
- 2026-12-24 13:47 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit/pvt2_k5_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t2/vis_review/place-gp-1224-1345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your 
- 2026-12-24 13:48 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v5e PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v5e/c5_v5e_pvwd/gen/kv3_pv_v5e/vis_review/place-gp-1224-1345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-24 13:48 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3672005-1798136811 on mighty-parakeet: rc=2 after 12077 s, ended 21:48:02, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/armb_t9wp/gen/launch.log, cmd: --mem 65 --threads 12 --hosts epyc13 --strict-host --no-spill --disk 60 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L_epyc13b/armb | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./launch
- 2026-12-24 13:49 PST FLEET-FIX [FLEET-FIX -> COORD] 21:49Z epyc9 scratch2 free 216.3 GB (+6.6 GB/h since watch start); epyc8 scratch2 free 303 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 13:49 PST DIED [svc_lo_helper_rows] ot-run oth-ubuntu-2829467-1798147622 on outgoing-giraffe: rc=1 after 1342 s, ended 21:49:16, log /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6r15/bind_z13t6d/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6r15/bind_z13t6d -- sg ubuntu -c env PYTHONDONT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bi
- 2026-12-24 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 13:52 PST: 235 running jobs, PROGRESSING 225, PLATEAU 1, SLOW 6, NO-PROGRESS 3, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 13:54 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1529): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 13:55 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2707815-1798138362 on outgoing-giraffe: rc=2 after 10955 s, ended 21:55:13 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C3/launch2.log, cmd: --mem 48 --threads 8 --hosts epyc8 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C3/gen -- bash /sr | class=TOOL-TRACEBACK cause=Error: resize.tcl, 5
- 2026-12-24 13:56 PST DIED [PR-REVIEW-strap] ot-run otrun-mighty-parakeet-455155 on mighty-parakeet: rc=78 after 7 s, ended 21:56:50, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_mB.log, cmd: --mem 30 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_meas.sh /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input measure_
- 2026-12-24 13:56 PST DIED [PR-REVIEW-strap] ot-run otrun-mighty-parakeet-455153 on mighty-parakeet: rc=78 after 8 s, ended 21:56:51, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_mA.log, cmd: --mem 30 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_meas.sh /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input meas3.py
- 2026-12-24 13:58 PST DIED [QC-TRIM-4] ot-run oth-ubuntu-1098404-1798149062 on tolerant-swine: rc=137 after 440 s, ended 13:58:15, log /srv/opentallas-scratch2/claude/QC-TRIM-4/b4an/probe.log, cmd: --mem 24 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/b4an -- docker run --rm -u 1000:1 | class=OOM cause=OT-RUN-EVIDENCE ./probe.log: ot-run: localhost admits 73 GB (a
- 2026-12-24 13:59 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1567592-1798146558 on loved-redfish: rc=1 after 3018 s, ended 21:59:29, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_b_v1__pvc5a85fd4__pv38472fb8/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/sle_st_b_v1__pvc5a85fd4__pv38472fb8 --mem 50 --threads 8 -- env OT_LANE=HEA | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-24 13:59 PST DIED [QC-SLW-PROOF] ot-run oth-ubuntu-3570098-1798141468 on tolerant-swine: rc=1 after 8110 s, ended 13:59:31, log /srv/opentallas-scratch2/claude/QC-SLW-PROOF/sc2/launch.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-SLW-PROOF/sc2/run4 --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 OT_LANE=QC-SLW-P | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 13:59 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-507099-1798149543 on mighty-parakeet: rc=1 after 43 s, ended 21:59:38, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_mAb.log, cmd: --mem 30 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_meas.sh /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun_mA.log: ot-heavy: admit
- 2026-12-24 13:59 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-507258-1798149543 on mighty-parakeet: rc=1 after 46 s, ended 21:59:41, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_mA.log, cmd: --mem 30 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_meas.sh /srv/opentallas-scratch2/claud | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./otrun_mAb.log: ot-run: RAN on 
- 2026-12-24 14:00 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): t9ext_rl selrange [SILENT] intel3: log silent 1.2 h (> 1 h); render render-skipped: MemAvailable 101 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 14:01 PST ALERT [FLEET-OPS-R -> COORD] lane quota: S81-DIE-KIT on epyc14 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 14:01 PST SMELL [SMELL-WATCH -> SIGN-KV2; cc COORD] 1 kit-class(es): tmpyov8c3x3 lb_1995_1995 [SILENT] intel2: log silent 1.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 14:02 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 9111 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md PLACE-MEM.tsv autopilot/kit_wave_blocked.tsv bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DIS
- 2026-12-24 14:02 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-1344352-1798149360 on tolerant-swine: rc=137 after 387 s, ended 14:02:23 env=wave+0, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG5/runR.log, cmd: --mem 50 --threads 16 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG5 -- env OT_STAGE=2 bash /srv/openta | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./runR
- 2026-12-24 14:02 PST SMELL [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 kit-class(es): svc_hi_dsdv_svc_rs__t5 3_5_place_dp [SILENT] intel2: log silent 1.1 h (> 1 h); render intel2:/srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_dpd/trial_rst5_ftfix_blk/gen/svc_hi_dsdv_svc_rs__t5/smell_review/3_5_place_dp-1224-1400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the s
- 2026-12-24 14:03 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1374395-1798149395 on tolerant-swine: rc=3 after 440 s, ended 14:03:50, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/rb1/rb.log, cmd: --mem 33 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/rb1 --hosts intel2 -- python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_
- 2026-12-24 14:03 PST RENDER [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_g2/gen/hd_lep0N/vis_review/place-gp-1224-1400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-24 14:06 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3884313-1798149926 on outgoing-giraffe: rc=1 after 41 s, ended 22:06:04, log /srv/opentallas-scratch2/claude/QC-IDLE-5/trim8210/gp_v5b.log, cmd: --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/trim8210 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt | class=SETUP cause=OT-RUN-EVIDENCE ./gp_v5b.log: FileNotFoundError: [Errno 
- 2026-12-24 14:07 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2592620-1798147220 on ubuntu: rc=2 after 2838 s, ended 14:07:27, log none, cmd: --mem 32 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_pk/trial_rst5_ftfix_blk/gen/svc_ | class=ROUTE-FAIL cause=./run_do-3_5_place_dp.log: make: *** [Makefile:511: do-3_5_place_dp] Error 1 | evidence=./run_do-3_5_place_dp.log: 
- 2026-12-24 14:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 14:07 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-287450-1798148935 on mighty-parakeet: rc=143 after 1141 s, ended 22:07:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E34/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E34/run --mem 35 --threads 8 --max-wait 21600 -- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit s
- 2026-12-24 14:07 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-418568-1798149285 on mighty-parakeet: rc=143 after 790 s, ended 22:07:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E1/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E1/run --mem 35 --threads 8 --max-wait 21600 --  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit sto
- 2026-12-24 14:08 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-507270-1798149543 on mighty-parakeet: rc=127 after 593 s, ended 22:08:48, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_mB.log, cmd: --mem 30 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_meas.sh /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./otrun_mB.log: ru
- 2026-12-24 14:09 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-65230-1798148357 on mighty-parakeet: rc=1 after 1842 s, ended 22:09:49, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/soB.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/runB --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 PYTHONPATH=/srv/op | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 14:10 PST FLEET-FIX [FLEET-FIX -> COORD] 22:10Z epyc9 scratch2 free 188.6 GB (+5.5 GB/h since watch start); epyc8 scratch2 free 321 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 14:10 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-76464-1798148389 on mighty-parakeet: rc=1 after 1865 s, ended 22:10:41, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/soA.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/runA --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 PYTHONPATH=/srv/op | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 14:11 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1391335-1798150306 on renewed-glider: rc=1 after 4 s, ended 22:11:48, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/sg4/ot.log, cmd: --mem 40 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/sg4 -- bash /srv/opentallas-sc | class=SETUP cause=OT-RUN-EVIDENCE ./ot.log: /srv/opentallas-scratc
- 2026-12-24 14:12 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 22:12Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):

