# COORD snapshot 2026-12-24 14:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7ec0ac03e0d1

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 50 live
- DIE-HEAD-PIPE agent ? last post 2026-12-24 14:27 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 14:27 DIED
- FLEET-FIX agent ? last post 2026-12-24 14:26 KEEP-SWEEP
- CLOSURE-SVC-LO agent ? last post 2026-12-24 14:26 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 14:23 STATUS
- MERGE-QUEUE agent ? last post 2026-12-24 14:23 DRIFT
- SMELL-WATCH agent ? last post 2026-12-24 14:21 RENDER
- S81-DIE-KIT agent ? last post 2026-12-24 14:21 DIED
- VIEW-CANARY agent ? last post 2026-12-24 14:18 ALERT
- HEAD-REBUILD agent ? last post 2026-12-24 14:18 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 14:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 14:17 HOURLY
- QC-TRIM-4 agent ? last post 2026-12-24 14:17 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 14:15 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-24 14:15 STATE
- QC-REBUILD agent ? last post 2026-12-24 14:15 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-24 14:11 DIED
- SIGN-HEAD agent ? last post 2026-12-24 14:10 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 14:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 14:07 STATE
- SIGN-QC-SLE agent ? last post 2026-12-24 14:07 DIED
- M11-SVC-HI agent ? last post 2026-12-24 14:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 14:06 DIED
- SIGN-KV2 agent ? last post 2026-12-24 14:03 DIED
- hub-git-sync agent ? last post 2026-12-24 14:02 FLEET
- QC-PIPE-RTL agent ? last post 2026-12-24 14:02 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 14:01 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-24 13:59 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 13:59 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 13:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 13:52 STATE
- svc_lo_helper_rows agent ? last post 2026-12-24 13:49 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 13:48 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 13:44 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 13:36 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 13:32 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 13:30 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 13:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 13:28 WAIT-STATE
- SIGN-S81-1222 agent ? last post 2026-12-24 13:26 DIED
- QC-RESET-PINS agent ? last post 2026-12-24 13:26 DIED
- DIE-QC2 agent ? last post 2026-12-24 13:16 DIED
- private agent ? last post 2026-12-24 13:08 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 13:07 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 13:03 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 13:00 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 12:49 RESULT
- TOOLFIX-rcx agent ? last post 2026-12-24 12:36 DIED
- KV-WIDE agent ? last post 2026-12-24 12:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 12:34 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 14:30 PST)
count_hourly (row 2026-12-24 14:05): signed any plan 653 | current plan 500 | deferred re-sign 23 (kv 3, qc 14, s81 6) | retired-plan 130 (head 1, kv 23, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 51 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 7 (cores 1, types 6) · by owner: S81-INT-R3 7
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.6h) · owner S81-INT-R3
- [ ] STALE.KV 49 (cores 3, types 46) · by owner: OPUS-FIX-KV-HGI-R6 16, OPUS-FIX-KV-PV-R7 13, KV-WAITBIND-R1 8, OPUS-FIX-KV-HUB-R6 3, unowned 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1094.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (328.6h) · owner KIT-WAVE-1
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (298.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (259.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (188.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3682 commits / missing none
- TOOLS-LAG qwen_kvsys 3682 commits / missing none
- TOOLS-LAG s81 3682 commits / missing none
- TOOLS-LAG s81_head 16 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 14:05 | tolera L146.99/112 units0 free194G | loved- L147.16/96 units32 free543G | outgoi L113.34/96 units33 free321G | renewe L78.58/96 units25 free190G | civil- L92.23/96 units38 free537G | mighty L175.05/96 units44 free282G | exact- L83.01/96 units25 free277G | helped L159.62/112 units36 free181G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    14:30:30 up 61 days, 10:10, 260 users,  load average: 163.08, 157.39, 154.30

## ot-run status
    ot-run status: localhost admits 73 GB (avail 311, reserve 0, fresh 0, peak 82.6) load 163/112 run 29 threads 1002/112 root 91% scratch 179 GB
    epyc7 admits 0 GB (avail 108, reserve 0, fresh 24, peak 37.8) load 156/96 waiters 3:205 GB oldest 0.2 h run 33 threads 1145/96 root 65% scratch 506 GB
    epyc8 admits 132 GB (avail 278, reserve 0, fresh 0, peak 410.9) load 148/96 waiters 2:158 GB oldest 0.0 h run 39 threads 441/96 root 73% scratch 295 GB
    epyc9 admits 129 GB (avail 273, reserve 0, fresh 0, peak 117.2) load 99/96 run 25 threads 444/96 root 66% scratch 157 GB
    epyc10 admits 15 GB (avail 98, reserve 0, fresh 0, peak 95.7) load 93/96 waiters 1:72 GB oldest 0.1 h run 36 threads 414/96 root 66% scratch 541 GB
    epyc13 admits 56 GB (avail 250, reserve 90, fresh 0, peak 56.1) load 148/96 run 32 threads 517/96 root 61% scratch 281 GB
    epyc14 admits 79 GB (avail 196, reserve 0, fresh 0, peak 183.2) load 94/96 run 25 threads 668/96 root 66% scratch 352 GB
    intel3 admits 37 GB (avail 132, reserve 0, fresh 0, peak 0) load 163/112 waiters 2:80 GB oldest 0.1 h run 39 threads 974/112 root 69% scratch 167 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 14:28:00 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 14:28:00 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-24 14:28:32 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 3682 commits / missing none
    2026-12-24 14:28:32 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 3682 commits / missing none
    2026-12-24 14:28:32 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 16 commits / missing none
    2026-12-24 14:28:32 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 3682 commits / missing none

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-24 14:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6357 min, rt/current 0329247e6d14: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 14:15 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1006757-1798143794 on outgoing-giraffe: rc=1 after 6769 s, ended 22:15:57 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco1.log: HEARTBE
- 2026-12-24 14:15 PST SMELL [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 kit-class(es): hd_lep0N 5_1_grt [GRT] epyc8: overflow 2022 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_g2/gen/hd_lep0N/smell_review/5_1_grt-1224-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are
- 2026-12-24 14:16 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_trial_t5Z sdc_lint [SILENT] intel3: log silent 1.0 h (> 1 h); render intel3:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t5Z/gen/dsdv_slice_c1x_C__t5/smell_review/sdc_lint-1224-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running a
- 2026-12-24 14:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): c9cb8372f676 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ove
- 2026-12-24 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 14:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-24 14:17 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224142103/gen/slw_su_c__cl92142dac/smell_review/4_1_cts-1224-1415
- 2026-12-24 14:17 PST DIED [QC-TRIM-4] ot-run oth-ubuntu-1709596-1798149818 on tolerant-swine: rc=137 after 841 s, ended 14:17:36, log /srv/opentallas-scratch2/claude/QC-TRIM-4/b4an/probe3.log, cmd: --mem 24 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/b4an -- docker run --rm -u 1000:1 | class=OOM cause=OT-RUN-EVIDENCE ./probe3.log: ot-run: localhost admits 67 GB 
- 2026-12-24 14:17 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1505438-1798150665 on renewed-glider: rc=1 after 16 s, ended 22:17:57, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix/scan.log, cmd: --mem 16 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix -- python3 -I /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./scan.log: FSTART_DEPTH_SCAN typ
- 2026-12-24 14:18 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-1510445 on renewed-glider: rc=78 after 2 s, ended 22:18:04, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix/fix.log, cmd: --mem 16 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix -- python3 -I /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-24 14:18 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-3856131-1798147295 on mighty-parakeet: rc=2 after 3398 s, ended 22:18:04, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_street_stn__8e43bc66/run_kit.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_street_stn__8e43bc66/street_stn__8e43bc66 -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_ro
- 2026-12-24 14:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-24 14:18 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild5/gen/slw_fe_v1__cl95cd1d0c/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-24 14:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 14:20 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C5/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 14:20 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 22:20Z: MemAvailable 191 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 14:20 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/t9ext_rl/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 14:21 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-2069430-1798147340 on loved-redfish: rc=1 after 3537 s, ended 22:21:02, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry8.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry8.log: KeyError: 'req_xy' | eviden
- 2026-12-24 14:21 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG5/glue/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-24 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 226 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 158, 'NO-DATA': 36, 'KEEP': 17, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000] 
- 2026-12-24 14:23 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 8cbbaa38b594 != hub 0329247e6d14. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 14:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 14:26 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3200142-1798148325 on outgoing-giraffe: rc=1 after 2855 s, ended 22:26:02, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r15t7c/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r15t7c -- sg ubuntu -c env PYTHOND | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-24 14:26 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1542): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 14:26 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3201691-1798151178 on civil-redfish: rc=1 after 21 s, ended 22:26:33, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof/probe_api.py.ot, cmd: --mem 20 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=ot-run: io pressure full avg60: ep
- 2026-12-24 14:27 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-193062-1798151214 on loved-redfish: rc=1 after 13 s, ended 22:26:59, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/worker_test/route_t14_9_a1.log, cmd: --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/worker_test --hosts epyc7 -- python3 -B /srv/opentallas-scratc | class=SETUP cause=OT-RUN-EVIDENCE ./route_t14_9_a1.log
- 2026-12-24 14:27 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1295260-1798144576 on outgoing-giraffe: rc=3 after 6680 s, ended 22:27:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb8/rb.log, cmd: --mem 66 --threads 8 --disk 12 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb8 -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED obstr

