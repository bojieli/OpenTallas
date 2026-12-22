# COORD snapshot 2026-12-22 07:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c8804375b0ae

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- TRUTH-RECHECK agent ? last post 2026-12-22 06:58 DIED
- KIT-WAVE agent ? last post 2026-12-22 06:56 WAIT-STATE
- S81-START-PROVIDER agent ? last post 2026-12-22 06:56 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 06:55 DIED
- KV-HGI-WIDE agent ? last post 2026-12-22 06:55 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 06:53 STATE
- S81-COLUMNS-1221 agent ? last post 2026-12-22 06:50 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-22 06:50 DIED
- SMELL-WATCH agent ? last post 2026-12-22 06:46 SMELL
- SIGN-QC-SLW agent ? last post 2026-12-22 06:46 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 06:45 STATE
- OT-TOOLS-SYNC agent ? last post 2026-12-22 06:45 ALERT
- SIGN-QC-SLE agent ? last post 2026-12-22 06:43 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 06:42 DIED
- DIE-HEAD agent ? last post 2026-12-22 06:41 DIED
- DIE-KV agent ? last post 2026-12-22 06:40 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 06:40 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 06:37 STATUS
- PR-REVIEW-2 agent ? last post 2026-12-22 06:32 DIED
- SIGN-S81 agent ? last post 2026-12-22 06:30 DIED
- SIGN-HEAD agent ? last post 2026-12-22 06:29 DIED
- FLEET-FIX agent ? last post 2026-12-22 06:28 KEEP-SWEEP
- SLE-CTL-RTL agent ? last post 2026-12-22 06:23 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 06:22 DIED
- SVC-LO-RTL agent ? last post 2026-12-22 06:22 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-22 06:20 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 06:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 06:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-22 06:17 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-22 06:05 DIED
- M11-SVC-HI agent ? last post 2026-12-22 06:04 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 05:41 DIED
- HEAD-LEP0N agent ? last post 2026-12-22 05:36 RESULT
- SEAM-REVIEW agent ? last post 2026-12-22 05:27 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 05:23 ALERT
- SIGN-QC-REST agent ? last post 2026-12-22 05:23 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- rt-data agent ? last post 2026-12-22 04:54 DIED
- KV-PV-REBUILD agent ? last post 2026-12-22 04:47 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 07:00 PST)
count_hourly (row 2026-12-22 06:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (273.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.1h) · owner S81-INT-R3
- [ ] STALE.KV 58 (cores 0, types 58) · by owner: OPUS-FIX-KV-HGI-R6 19, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1038.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (273.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (271.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (243.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (203.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (132.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2786 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 06:05 | tolera L7.98/112 units0 free314G | loved- L231.97/96 units38 free2438G | outgoi L161.78/96 units42 free91G | renewe L171.36/96 units52 free493G | civil- L60.76/96 units28 free201G | mighty L197.22/96 units66 free599G | exact- L179.66/96 units45 free357G | helped L207.22/112 units45 free402G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    07:00:37 up 59 days,  2:40, 210 users,  load average: 10.20, 11.20, 12.34

## ot-run status
    ot-run status: localhost admits 821 GB (avail 951, reserve 0, fresh 0, peak 0) load 10/112 run 3 threads 19/112 root 80% scratch 311 GB
    epyc7 admits 70 GB (avail 183, reserve 0, fresh 0, peak 380.6) load 244/96 waiters 27:822 GB oldest 0.2 h run 38 threads 726/96 root 41% scratch 1856 GB
    epyc8 admits 310 GB (avail 405, reserve 0, fresh 0, peak 316.9) load 142/96 waiters 1:48 GB oldest 0.0 h run 37 threads 428/96 root 67% scratch 110 GB
    epyc9 admits 15 GB (avail 98, reserve 0, fresh 0, peak 58.4) load 170/96 waiters 6:210 GB oldest 0.1 h run 56 threads 777/96 root 69% scratch 448 GB
    epyc10 admits 4 GB (avail 81, reserve 0, fresh 0, peak 137.7) load 73/96 waiters 7:440 GB oldest 1.9 h run 31 threads 412/96 root 72% scratch 267 GB
    epyc13 admits 0 GB (avail 425, reserve 0, fresh 0, peak 854) load 218/96 waiters 24:1352 GB oldest 1.2 h run 57 threads 615/96 root 63% scratch 543 GB
    epyc14 admits 28 GB (avail 117, reserve 0, fresh 0, peak 27.3) load 163/96 waiters 13:548 GB oldest 0.6 h run 48 threads 336/96 root 20% scratch 329 GB
    intel3 admits 0 GB (avail 68, reserve 0, fresh 0, peak 93.6) load 222/112 waiters 4:260 GB oldest 0.1 h run 50 threads 479/112 root 8% scratch 375 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 36 min MERGED-DRC /srv/opentallas-scratch2/claude/MERGED-DRC: 06:55 --disk 8 GB; no refusal on the ot-run side: the host queue (ot-heavy 
    ot-run status: BLOCKED 12 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 06:59 --disk 20 GB (default); no refusal on the ot-run side: 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 07:00:39 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 9 famil(ies), 9 representative(s) (high priority), 1 sibling(s) (same tick), 0 held by a failed representative; picks this tick 10, s
    2026-12-22 07:00:39 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-22 07:00:39 PST AUTOPILOT: KIT-WAVE DIE-OFF qwen_kvsys: no launches this tick, the die gate says: src/plan inputs incomplete on every gen host (KW-FIX-24 SRC-INCOMPLETE): epyc10: /srv/opentall
    2026-12-22 07:00:39 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 5 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 would-b
    2026-12-22 07:00:39 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-22 07:00:39 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 06:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 06:52 PST: 212 running jobs, PROGRESSING 190, PLATEAU 2, SLOW 9, NO-PROGRESS 11, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2160298 on outgoing-giraffe: rc=78 after 4 s, ended 14:53:14, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl3449ea95-6013362ae922 -- bash /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl344
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-901046 on renewed-glider: rc=78 after 4 s, ended 14:53:17, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc2__cla3497502__cl16607c7a-f67c843ceb34 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc2__cla3497502
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1164240 on loved-redfish: rc=78 after 4 s, ended 14:53:20, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc3__clccfc3e6b__pvcca9ff41-d68914163269 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc3__clccfc3e6b_
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-904151 on renewed-glider: rc=78 after 4 s, ended 14:53:23, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc3__clccfc3e6b__pv39aac7a1-614daa26c46a | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc3__clccfc3e6b
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2165588 on outgoing-giraffe: rc=78 after 4 s, ended 14:53:24, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc0__cl4f54b7a3__pvd0aa3ddc-1ca656371151 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc0__cl4f5
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2167901 on outgoing-giraffe: rc=78 after 5 s, ended 14:53:27, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc0__cl1bc59e1c-b935e416eb9d -- bash /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc0__cl1bc
- 2026-12-22 06:53 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1175165 on loved-redfish: rc=78 after 5 s, ended 14:53:37, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_su_t_rxsb/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_su_t_rxsb --mem 28 --threads 8 -- /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing in
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2175625 on outgoing-giraffe: rc=78 after 4 s, ended 14:53:37, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f9248e__cl144ee7b3-68f3eb32920f | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f
- 2026-12-22 06:53 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1174250 on loved-redfish: rc=78 after 6 s, ended 14:53:36, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc2__cl6bcaba89-cbc0ab95d085 -- bash /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc2__cl6bcaba89-
- 2026-12-22 06:53 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1180633 on loved-redfish: rc=78 after 6 s, ended 14:53:43, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t44/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t44 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 06:53 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1185164 on loved-redfish: rc=78 after 5 s, ended 14:53:48, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl362204c4/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl362204c4 --mem 28 --threads 8 -- /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:53 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1188887 on loved-redfish: rc=78 after 6 s, ended 14:53:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t24__cleece78ec/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t24__cleece78ec --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1192462 on loved-redfish: rc=78 after 7 s, ended 14:54:01, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t42__clcf44e680/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t42__clcf44e680 --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-917453 on renewed-glider: rc=78 after 5 s, ended 14:54:07, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l5f/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l5f --mem 28 --threads 8 -- /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing i
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1196502 on loved-redfish: rc=78 after 5 s, ended 14:54:06, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t31/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t31 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2190415 on outgoing-giraffe: rc=78 after 5 s, ended 14:54:07, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f1cc__pv6ace3e48-4146607f | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__c
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-918229 on renewed-glider: rc=78 after 4 s, ended 14:54:07, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pv3d7bec84-59698bb4 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2191003 on outgoing-giraffe: rc=78 after 4 s, ended 14:54:08, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl63e5a7a2-4fe56771b3d7 -- bash / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v1__cl6
- 2026-12-22 06:54 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-920587 on renewed-glider: rc=78 after 4 s, ended 14:54:11, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t17/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t17 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2191754 on outgoing-giraffe: rc=78 after 4 s, ended 14:54:09, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cle6023ec2-8da63ccfb6a1 -- bash | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__c
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1198033 on loved-redfish: rc=78 after 5 s, ended 14:54:08, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88ac -- bash /srv/opentall | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_sc_v2-0770787d88
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1200608 on loved-redfish: rc=78 after 5 s, ended 14:54:11, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t52/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t52 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-923691 on renewed-glider: rc=78 after 4 s, ended 14:54:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl503f4913/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl503f4913 --mem 28 --threads 8 -- /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-loved-redfish-1203694 on loved-redfish: rc=78 after 4 s, ended 14:54:16, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t51/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t51 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-925726 on renewed-glider: rc=78 after 4 s, ended 14:54:19, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t18/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t18 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-renewed-glider-925255 on renewed-glider: rc=78 after 4 s, ended 14:54:18, log none, cmd: --die --mem 28 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d0f22__pvb80e2003-e31e5a64 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pva66d
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-929177 on renewed-glider: rc=78 after 4 s, ended 14:54:23, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cld84c9e24/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cld84c9e24 --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-loved-redfish-1208660 on loved-redfish: rc=78 after 5 s, ended 14:54:23, log none, cmd: --die --mem 28 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f1cc__pvffd43fdc-a90cb327 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v1__cl6357f
- 2026-12-22 06:54 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2204024 on outgoing-giraffe: rc=78 after 4 s, ended 14:54:25, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__pvc2ec5bfb-7231ee658391 -- bash | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_st_b_v2__p
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-931873 on renewed-glider: rc=78 after 4 s, ended 14:54:27, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t38/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t38 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-934683 on renewed-glider: rc=78 after 4 s, ended 14:54:31, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t25/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t25 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-936901 on renewed-glider: rc=78 after 3 s, ended 14:54:35, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t37/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t37 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-549465 on civil-redfish: rc=78 after 3 s, ended 14:54:37, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_node_LLd/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsfd_node_LLd --mem 28 --threads 8 -- /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inpu
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-551991 on civil-redfish: rc=78 after 2 s, ended 14:54:39, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_eng_rr_h0/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_eng_rr_h0 --mem 28 --threads 8 -- /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing inp
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-555744 on civil-redfish: rc=78 after 3 s, ended 14:54:42, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t12 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-557058 on civil-redfish: rc=78 after 2 s, ended 14:54:44, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl1653104c/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl1653104c --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-562841 on civil-redfish: rc=78 after 3 s, ended 14:54:47, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__clc8fb2c8c/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__clc8fb2c8c --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-567467 on civil-redfish: rc=78 after 2 s, ended 14:54:49, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__cl1ea9de02/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t40__cl1ea9de02 --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-571191 on civil-redfish: rc=78 after 3 s, ended 14:54:52, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t8/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t8 --mem 28 --threads 8 -- /srv/opentallas-scratc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-575235 on civil-redfish: rc=78 after 2 s, ended 14:54:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t14/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t14 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-22 06:54 PST DIED [SIGN-S81-1222] ot-run otrun-civil-redfish-578893 on civil-redfish: rc=78 after 3 s, ended 14:54:57, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cl39451317/run.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t50__cl39451317 --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-860362 on mighty-parakeet: rc=78 after 3 s, ended 14:55:06, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/ot_hdc_v41x_attn_tr_x#60.48x259.2/8ef509b60c09476d/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/ot_hdc_v41x_attn_tr_x#60.48x259.2/8ef509b60c09476d --mem 28 --th | class=NOT-RUN cause=
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-862483 on mighty-parakeet: rc=78 after 3 s, ended 14:55:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t45/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t45 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-864451 on mighty-parakeet: rc=78 after 3 s, ended 14:55:12, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl945bc067/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t7__cl945bc067 --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RU
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-866171 on mighty-parakeet: rc=78 after 3 s, ended 14:55:15, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl6a190133/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t30__cl6a190133 --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-R
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-868041 on mighty-parakeet: rc=78 after 3 s, ended 14:55:18, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t42__cl4bd1432c/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t42__cl4bd1432c --mem 28 --threads 8 -- /srv/open | class=NOT-RUN cause=NOT-RUN SETUP: NOT-R
- 2026-12-22 06:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1819779-1797944534 on loved-redfish: rc=137 after 6794 s, ended 14:55:24, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe/cl42_M11/probe.log, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe --hosts epyc7 -- docker run --rm --name kvhgiwide-probe-c | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-22 06:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1819205-1797944534 on loved-redfish: rc=137 after 6794 s, ended 14:55:24, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe/cl141_M9/probe.log, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe --hosts epyc7 -- docker run --rm --name kvhgiwide-probe-c | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-22 06:55 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1819801-1797944534 on loved-redfish: rc=137 after 6796 s, ended 14:55:26, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe/cl141_M11/probe.log, cmd: --mem 40 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armA_probe --hosts epyc7 -- docker run --rm --name kvhgiwide-probe-c | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-870117 on mighty-parakeet: rc=78 after 3 s, ended 14:55:22, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t6__cl0755c26e/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t6__cl0755c26e --mem 28 --threads 8 -- /srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RU
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-872625 on mighty-parakeet: rc=78 after 3 s, ended 14:55:25, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t22/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t22 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-875223 on mighty-parakeet: rc=78 after 2 s, ended 14:55:27, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t41/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t41 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-S81-1222] ot-run otrun-mighty-parakeet-877244 on mighty-parakeet: rc=78 after 2 s, ended 14:55:30, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t49/run.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/slice_station__t49 --mem 28 --threads 8 -- /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP mis
- 2026-12-22 06:55 PST DIED [SIGN-QC-QFD] ot-run oth-ubuntu-37378-1797949585 on mighty-parakeet: rc=3 after 1759 s, ended 14:55:39, log /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0/ctl/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-QFD/qfd_qc_su_lane_w_l0 --mem 40 --threads 8 -- python3 -I /srv/opentallas-scra | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ctl/rb/check.
- 2026-12-22 06:56 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-22 06:56 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-549783-1797950705 on mighty-parakeet: rc=1 after 670 s, ended 14:56:04, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/solve1.otrun.log, cmd: --priority die --mem 16 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/solve1.ot
- 2026-12-22 06:56 PST STATE [TRUTH-RECHECK -> COORD, QC-DRC-CLASS] census switched to SEAM-REVIEW bin/drc_passes.sh (3 origins, 8 threads, 28 GB via ot-run) on the COUNTED databases of the slw units, sha-checked copy per run (staged from the archive or a fleet copy; source.sha written), run from my own dirs /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/<unit>-<sha12>. Units: the 41 slw rows of SIGN-QC-SLW/COMPLET
- 2026-12-22 06:58 PST DIED [TRUTH-RECHECK] ot-run otrun-outgoing-giraffe-2322926 on outgoing-giraffe: rc=78 after 4 s, ended 14:58:59, log none, cmd: --die --mem 28 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f9248e__cle683a076-e845c4d8de76 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_hc1__cl68f

