# COORD snapshot 2026-12-22 12:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 24d8adf46f5a

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- QC-DRC-CLASS agent ? last post 2026-12-22 12:14 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 12:13 RESULT
- HEAD-DRC-FIX agent ? last post 2026-12-22 12:11 DIED
- QC-MARKS-SLW agent ? last post 2026-12-22 12:11 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 12:10 DIED
- QC-RESET-PINS agent ? last post 2026-12-22 12:08 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 12:07 STATE
- SIGN-QC-REST agent ? last post 2026-12-22 12:06 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 12:05 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 12:03 DIED
- QC-MARKS-SLE agent ? last post 2026-12-22 12:03 DIED
- SMELL-WATCH agent ? last post 2026-12-22 12:01 RENDER
- S81-GROWTH-PLAN agent ? last post 2026-12-22 12:01 DIED
- M11-SVC-HI agent ? last post 2026-12-22 11:59 DIED
- PIN-GAP agent ? last post 2026-12-22 11:59 DIED
- SIGN-HEAD agent ? last post 2026-12-22 11:58 DIED
- QC-REBUILD agent ? last post 2026-12-22 11:58 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 11:57 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 11:57 ALERT
- HEAD-REBUILD agent ? last post 2026-12-22 11:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 11:52 STATE
- DIE-KV agent ? last post 2026-12-22 11:52 DIED
- FLEET-FIX agent ? last post 2026-12-22 11:49 KEEP-SWEEP
- SIGN-S81-1222 agent ? last post 2026-12-22 11:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 11:43 STATUS
- S81-DSDV-DEAD agent ? last post 2026-12-22 11:39 DIED
- AUTO-CLEAN agent ? last post 2026-12-22 11:39 INFO
- SIGN-S81 agent ? last post 2026-12-22 11:35 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 11:18 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-22 11:15 STATE
- HEAD-LEP0N agent ? last post 2026-12-22 11:14 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 11:13 DIED
- DIE-QC2 agent ? last post 2026-12-22 11:11 DIED
- QC-START agent ? last post 2026-12-22 11:11 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 11:06 ALERT
- DIE-HEAD agent ? last post 2026-12-22 11:06 DIED
- PR-REVIEW-3 agent ? last post 2026-12-22 11:02 FOLLOW-UPS
- PHY-BRIDGE agent ? last post 2026-12-22 10:54 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 10:15 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 10:15 ALARM
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 12:15 PST)
count_hourly (row 2026-12-22 12:05): signed any plan 641 | current plan 501 | deferred re-sign 19 (head 1, kv 3, qc 10, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 15 (cbn_q00__cldbcda913, +14) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 53 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (278.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (278.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (278.4h) · owner S81-INT-R3
- [ ] STALE.KV 48 (cores 0, types 48) · by owner: OPUS-FIX-KV-HGI-R6 14, OPUS-FIX-KV-PV-R7 14, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1043.8h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (277h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (248.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (209.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (138.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2467 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 3011 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 12:05 | tolera L12.92/112 units0 free266G | loved- L140.79/96 units43 free817G | outgoi L88.17/96 units25 free240G | renewe L171.65/96 units50 free156G | civil- L77.72/96 units28 free66G | mighty L144.08/96 units33 free301G | exact- L66.15/96 units17 free45G | helped L130.66/112 units35 free164G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    12:15:21 up 59 days,  7:55, 200 users,  load average: 15.81, 14.26, 13.96

## ot-run status
    ot-run status: localhost admits 809 GB (avail 938, reserve 0, fresh 0, peak 0) load 16/112 run 3 threads 19/112 root 80% scratch 269 GB
    epyc7 admits 125 GB (avail 239, reserve 0, fresh 0, peak 825.3) load 129/96 waiters 42:1490 GB oldest 0.2 h run 41 threads 690/96 root 41% scratch 788 GB
    epyc8 admits 401 GB (avail 584, reserve 0, fresh 0, peak 203.3) load 119/96 waiters 11:587 GB oldest 0.2 h run 31 threads 548/96 root 68% scratch 206 GB
    epyc9 admits 83 GB (avail 203, reserve 0, fresh 0, peak 281.6) load 162/96 waiters 3:70 GB oldest 0.1 h run 53 threads 565/96 root 69% scratch 283 GB
    epyc10 REFUSED (scratch disk /srv/opentallas-scratch has 44 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc13 admits 172 GB (avail 339, reserve 0, fresh 0, peak 789.6) load 115/96 run 32 threads 467/96 root 68% scratch 300 GB
    epyc14 REFUSED (scratch disk /srv/opentallas-scratch has 31 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    intel3 admits 105 GB (avail 237, reserve 0, fresh 0, peak 340.1) load 100/112 run 36 threads 410/112 root 8% scratch 149 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 86 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_b: 11:50 --disk 8 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 86 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_a: 11:20 --disk 8 GB; epyc14: scratch disk /srv/opentallas-scratch 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 12:15:07 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-22 12:15:07 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-22 12:15:09 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-22 12:15:16 PST AUTOPILOT: KIT-WAVE ORPHAN epyc10 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-22 12:15:16 PST AUTOPILOT: KIT-WAVE ORPHAN epyc14 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-22 12:15:22 PST AUTOPILOT: KIT-WAVE GEN-DISK-LOW work_root epyc14: s81_head=32<40 GB free<needed (root-fs lane: root_floor_gb + root_gen_room_gb; scratch lane: gen_disk_min_gb; not a gen host 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 11:50 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-1176523-1797969017 on outgoing-giraffe: rc=1 after 8 s, ended 19:50:22, log none, cmd: --mem 40 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/cea -- python3 -I /srv/opentallas-scratch2/claude/QC- | class=SETUP cause=died after 8 s with no log: the command failed at start (rc 1)
- 2026-12-22 11:51 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1194664-1797969053 on outgoing-giraffe: rc=1 after 25 s, ended 19:51:16, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-22 11:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 11:52 PST: 154 running jobs, PROGRESSING 137, PLATEAU 3, SLOW 8, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-22 11:52 PST DIED [DIE-KV] ot-run oth-ubuntu-3246944-1797968546 on renewed-glider: rc=1 after 626 s, ended 19:52:48, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12t.run, cmd: --mem 44 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash kit_c12t.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./c12t/kit.log: closed type without clock.view_taps: kv3_hgi_v8; the plan fi
- 2026-12-22 11:53 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3325644-1797967792 on loved-redfish: rc=1 after 1402 s, ended 19:53:07, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk/so_ctl.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/armB_blk --mem 15 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_ctl.log: - drc: 
- 2026-12-22 11:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 46a50bb96679 != hub be3cbb03f38d. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 11:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ddfb9f54584d != hub cd41fdef4fc2 ; epyc8: rt/current ddfb9f54584d != hub cd41fdef4fc2
- 2026-12-22 11:53 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-222874-1797940662 on mighty-parakeet: rc=137 after 28543 s, ended 19:53:19 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t5/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t5/gen  | class=OOM cause=SIGKILL (rc 137), memory limit | ev
- 2026-12-22 11:53 PST DIED [QC-RESET-PINS] ot-run otrun-loved-redfish-3925624 on loved-redfish: rc=1 after 610 s, ended 19:53:18, log none, cmd: --mem 40 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/cea -- python3 -I /srv/opentallas-scratch2/claude/QC- | class=NO-LOG cause=rc 1 after 610 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 11:54 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1295192-1797969288 on outgoing-giraffe: rc=1 after 14 s, ended 19:54:59, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa1.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa1.log: [ERROR DRT-0511] 
- 2026-12-22 11:56 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_kv3_pc__cl254f2e73__r8b421e514: FAILED: setup: step failed: incremental route failed (ins/route.log) (558 setup ends, 2445 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -506.74, "setup_ends_below_gate": 558, "internal_hold_wns_ps": -82.96, "internal_hold_ends": 2445, "port_hold_ends_parent"
- 2026-12-22 11:56 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1327082-1797969378 on outgoing-giraffe: rc=1 after 27 s, ended 19:56:42, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-22 11:57 PST DIED [SIGN-QC-SLW] ot-run otrun-outgoing-giraffe-1349432 on outgoing-giraffe: rc=78 after 2 s, ended 19:57:08, log /tmp/c9f_dp_ot.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c9f_dp --mem 40 --threads 8 -- bash -c bash /srv/opentallas-scratch2/claude/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c9f_dp/
- 2026-12-22 11:57 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1302175-1797969307 on outgoing-giraffe: rc=1 after 134 s, ended 19:57:19, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa1.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa1.log: [ERROR DRT-0073]
- 2026-12-22 11:57 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1352438-1797969429 on outgoing-giraffe: rc=127 after 5 s, ended 19:57:11, log /tmp/pr8_ot.out, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl92142dac/pr --mem 40 --threads 4 -- bash /tmp/prrun.sh | class=SETUP cause=bash: /tmp/prrun.sh: No such file or directory
- 2026-12-22 11:57 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-4099229-1797968807 on loved-redfish: rc=1 after 668 s, ended 19:57:36, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5s3/post.otrun, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 64 --threads 4 -- b | class=NO-PATTERN cause=rc 1 after 668 s; the log holds only ot-run l
- 2026-12-22 11:57 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-KV on epyc14 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 11:57 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1294602-1797969288 on outgoing-giraffe: rc=1 after 182 s, ended 19:57:47, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOMCAP=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | ev
- 2026-12-22 11:58 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1019942-1797969475 on civil-redfish: rc=1 after 16 s, ended 19:58:07, log /srv/opentallas-scratch2/claude/QC-REBUILD/fwr/imp.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/fwr --mem 24 --threads 4 -- docker run --rm -u 1000:1000 -v /srv/opentallas- | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./imp.log: [ERROR ODB-0421] DEF parser r
- 2026-12-22 11:58 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3112570-1797968261 on renewed-glider: rc=1 after 1243 s, ended 19:58:18 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_n_ctl/so.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_n_ctl --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT R
- 2026-12-22 11:59 PST DIED [PIN-GAP] ot-run oth-ubuntu-1401441-1797969521 on outgoing-giraffe: rc=139 after 23 s, ended 19:59:02, log none, cmd: --mem 24 --threads 1 --disk 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PIN-GAP/q/w_rw -- docker run --rm --network none --memory  | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-22 11:59 PST DIED [PIN-GAP] ot-run otrun-loved-redfish-112203 on loved-redfish: rc=1 after 459 s, ended 19:59:14, log none, cmd: --mem 24 --threads 1 --disk 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/PIN-GAP/q/w_REAL -- docker run --rm --network none --memor | class=NO-LOG cause=rc 1 after 459 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 11:59 PST DIED [SIGN-QC-REST] ot-run otrun-outgoing-giraffe-1422281 on outgoing-giraffe: rc=78 after 2 s, ended 19:59:24, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197/pass/dp.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197 --mem 28 --threads 8 -- bash /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 11:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3495838 on renewed-glider: rc=78 after 612 s, ended 19:59:39, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t4att -- sg ubuntu -c env | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scrat
- 2026-12-22 11:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3495839 on renewed-glider: rc=78 after 612 s, ended 19:59:39, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t3 -- sg ubuntu -c env PY | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch 
- 2026-12-22 11:59 PST DIED [M11-SVC-HI] ot-run otrun-renewed-glider-3495840 on renewed-glider: rc=78 after 612 s, ended 19:59:39, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11bind/bindG_b5_t1 -- sg ubuntu -c env PY | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc9: scratch 
- 2026-12-22 11:59 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1362629-1797969448 on outgoing-giraffe: rc=1 after 148 s, ended 19:59:53, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa2.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa2.log: [ERROR DRT-0073]
- 2026-12-22 12:00 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1429723-1797969574 on outgoing-giraffe: rc=3 after 30 s, ended 20:00:01, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197/pass/rb.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scra | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pass/rb.log: RO
- 2026-12-22 12:00 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1439324-1797969590 on outgoing-giraffe: rc=1 after 33 s, ended 20:00:20, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-22 12:00 PST SMELL [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 kit-class(es): dsdv_slice_lepe_nh_mus_C__t1 sdc_lint [SILENT] epyc9: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 48 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets
- 2026-12-22 12:01 PST DIED [SIGN-QC-REST] ot-run otrun-outgoing-giraffe-1498177 on outgoing-giraffe: rc=78 after 3 s, ended 20:01:24, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11/pass/dp.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11 --mem 28 --threads 8 -- bash /srv/opentallas-scratch2/claude/SIGN-K | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-22 12:01 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-416981-1797969541 on loved-redfish: rc=1 after 164 s, ended 20:01:26, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5s3/post2.otrun, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 48 --threads 4 -- b | class=NO-PATTERN cause=rc 1 after 164 s; the log holds only ot-run l
- 2026-12-22 12:01 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: closure-svc-lo-m11-P-T6-M11 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/armP_t6/kit/gen/svc_lo_dsdv_svc_rs__t6/vis_review/place-gp-1222-1200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own F
- 2026-12-22 12:01 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1512623-1797969696 on outgoing-giraffe: rc=3 after 9 s, ended 20:01:43, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11/pass/rb.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q11 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./pass/rb.log: ROUTE_BIND REFU
- 2026-12-22 12:02 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1443906-1797969597 on outgoing-giraffe: rc=1 after 150 s, ended 20:02:24, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pa3.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pa3.log: [ERROR DRT-0073]
- 2026-12-22 12:03 PST DIED [QC-MARKS-SLE] ot-run otrun-outgoing-giraffe-1579210 on outgoing-giraffe: rc=78 after 2 s, ended 20:03:19, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/qfd_qc_su_lane_w_l3/base.drc.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/qfd_qc_su_lane_w_l3 --mem 40 --threads 8 -- env OT_LANE=QC-MARKS-SLE OT_DP= | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 12:03 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-159242-1797967459 on civil-redfish: rc=6 after 2374 s, ended 20:03:50, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69/so.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_st_a_v1__cl989804f6__cl18eece69 --mem 80 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log:
- 2026-12-22 12:03 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1412093-1797969538 on outgoing-giraffe: rc=139 after 300 s, ended 20:03:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/su_c_tapq/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/su_c_tapq --mem 80 --threads 8 -- docker run --rm --name sle_sutapq -v /srv/ | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./run.log: 11# ord
- 2026-12-22 12:04 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1599902-1797969830 on outgoing-giraffe: rc=1 after 40 s, ended 20:04:26, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10 --mem 32 --threads 8 -- env OT_LANE=QC-DRC-CLASS p | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-22 12:05 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-1558083-1797969764 on outgoing-giraffe: rc=1 after 175 s, ended 20:05:36, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa/pe_new.log, cmd: --mem 48 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pa -- docker run --rm -v /srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pe_new.log: [ERROR DRT
- 2026-12-22 12:06 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1661298-1797969958 on outgoing-giraffe: rc=1 after 8 s, ended 20:06:03, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/arm_a/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/arm_a --mem 32 --threads 8 -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./
- 2026-12-22 12:06 PST DIED [QC-MARKS-SLW] ot-run otrun-civil-redfish-1248537 on civil-redfish: rc=78 after 3 s, ended 20:06:07, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc0__cl4f54b7a3__pvde134a90/run.out, cmd: --mem 56 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc0__cl4f54b7a3__pvde134a90 -- /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP miss
- 2026-12-22 12:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1668153-1797969966 on outgoing-giraffe: rc=1 after 10 s, ended 20:06:13, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl49ae4555/ks.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl49ae4555 --mem 24 --threads 8 -- python3 -I /srv/opentallas-scra | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ks.log: subproce
- 2026-12-22 12:06 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1581742-1797969799 on outgoing-giraffe: rc=1 after 204 s, ended 20:06:40, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl2/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl2 --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOMCAP=0 pytho | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | e
- 2026-12-22 12:06 PST DIED [QC-MARKS-SLW] ot-run otrun-civil-redfish-1268083 on civil-redfish: rc=78 after 3 s, ended 20:06:52, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc0__cl1bc59e1c/run.out, cmd: --mem 56 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc0__cl1bc59e1c -- /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /s
- 2026-12-22 12:07 PST DIED [QC-MARKS-SLW] ot-run otrun-civil-redfish-1276808 on civil-redfish: rc=78 after 3 s, ended 20:07:11, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc2__cla3497502__cldc737267/run.out, cmd: --mem 56 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc2__cla3497502__cldc737267 -- /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP miss
- 2026-12-22 12:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14: rt/current be3cbb03f38d != hub 2b16f2b158e0. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 12:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current 46a50bb96679 != hub be3cbb03f38d
- 2026-12-22 12:08 PST DIED [QC-MARKS-SLW] ot-run otrun-civil-redfish-1300257 on civil-redfish: rc=78 after 4 s, ended 20:08:00, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc0__cl4f54b7a3__pvd0aa3ddc/run.out, cmd: --mem 56 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc0__cl4f54b7a3__pvd0aa3ddc -- /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP miss
- 2026-12-22 12:08 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1686517-1797970002 on outgoing-giraffe: rc=1 after 113 s, ended 20:08:32, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl3/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/he_epc_ctl3 --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOMCAP=0 pytho | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./so.log: ValueError: bou
- 2026-12-22 12:08 PST DIED [QC-RESET-PINS] ot-run otrun-loved-redfish-831017 on loved-redfish: rc=1 after 35 s, ended 20:08:23, log none, cmd: --mem 8 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/cea -- bash /srv/opentallas-scratch2/claude/QC-RESET-P | class=NO-LOG cause=rc 1 after 35 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 12:08 PST DIED [QC-RESET-PINS] ot-run otrun-loved-redfish-618201 on loved-redfish: rc=1 after 301 s, ended 20:08:27, log none, cmd: --mem 8 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/cea -- bash /srv/opentallas-scratch2/claude/QC-RESET-P | class=NO-LOG cause=rc 1 after 301 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 12:10 PST DIED [QC-MARKS-SLW] ot-run otrun-outgoing-giraffe-1801087 on outgoing-giraffe: rc=78 after 3 s, ended 20:10:28, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_sc_v1__cl63e5a7a2/run.out, cmd: --mem 56 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_sc_v1__cl63e5a7a2 -- /srv/opentallas-scratch2/clau | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-22 12:10 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-16476-1797968970 on mighty-parakeet: rc=1 after 1270 s, ended 20:10:36, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k4b.otrun.log, cmd: --priority die --mem 58 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentalla | class=DESIGN-FAIL cause=OT_RESET_ON_TOP reset_nets=1187 m8
- 2026-12-22 12:10 PST DIED [QC-MARKS-SLW] ot-run otrun-outgoing-giraffe-1821075 on outgoing-giraffe: rc=78 after 4 s, ended 20:10:58, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f/run.out, cmd: --mem 56 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f -- /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SE
- 2026-12-22 12:11 PST DIED [QC-MARKS-SLW] ot-run otrun-outgoing-giraffe-1823035 on outgoing-giraffe: rc=78 after 4 s, ended 20:11:01, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v1__cle6023ec2/run.out, cmd: --mem 56 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_st_b_v1__cle6023ec2 -- /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 12:11 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1620084-1797969868 on outgoing-giraffe: rc=1 after 421 s, ended 20:11:25, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/elemA_ctl3/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/elemA_ctl3 --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOMCAP=0 python | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | ev
- 2026-12-22 12:13 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1779575-1797970186 on outgoing-giraffe: rc=1 after 199 s, ended 20:13:01, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/arm_a/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/arm_a --mem 32 --threads 8 -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE 
- 2026-12-22 12:13 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 4846 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 5.21, "setup_ends_below_gate": 0, "internal_hold_wn
- 2026-12-22 12:14 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-1902738-1797970409 on outgoing-giraffe: rc=1 after 43 s, ended 20:14:08, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/arm_b/r1/v/drc_truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/rip/sta_cland_w515_s_s10/arm_b --mem 32 --threads 8 -- env OT_LANE=QC-DRC-C | class=DESIGN-FAIL cause=OT-RUN-EVIDENC

