# COORD snapshot 2026-12-20 16:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 14651d9a2aed

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 16 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-20 15:59 STATUS
- AUTO-CLOSE agent ? last post 2026-12-20 15:58 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-20 15:52 STATE
- NOPROG-WATCHDOG agent ? last post 2026-12-20 15:45 STATE
- SMELL-WATCH agent ? last post 2026-12-20 15:45 SMELL
- UNCOUNTED-SIGNED agent ? last post 2026-12-20 15:25 NEEDS-ACTION
- CBC-RULES-1119 agent ? last post 2026-12-20 15:17 HOURLY
- FLOW-CANARY-R2 agent ? last post 2026-12-20 14:16 VERDICT
- KVPVR-RESUME agent ? last post 2026-12-20 14:10 DIED
- AUTO-CLEAN agent ? last post 2026-12-20 13:54 INFO
- CODEX-1220 agent ? last post 2026-12-20 13:50 DIED
- CODEX-S81-COL-S3C-1220 agent ? last post 2026-12-20 13:48 DIED
- PLATEAU-ACT agent ? last post 2026-12-20 13:47 PLATEAU-ACT
- OT-TOOLS-SYNC agent ? last post 2026-12-20 13:32 ALERT
- hub-git-sync agent ? last post 2026-12-20 13:18 FLEET
- VIEW-CANARY agent ? last post 2026-12-20 13:17 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-20 16:00 PST)
count_hourly (row 2026-12-20 15:05): signed any plan 641 | current plan 502 | deferred re-sign 18 (head 1, kv 2, qc 10, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (sle_su_l1__clc6d66f5b, +1)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 68 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 1, types 10) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (234.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (234.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (234.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (234.1h) · owner QC-PLAN
- [ ] STALE.KV 62 (cores 0, types 62) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (999.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (234.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (232.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (204.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (164.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (93.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2600 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 7259 taps in 82 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-20 15:05 | tolera L351.37/112 units0 free484G | loved- L283.36/96 units27 free3430G | outgoi L67.61/96 units32 free213G | renewe L48.78/96 units35 free1487G | civil- L76.60/96 units30 free545G | mighty L68.44/96 units51 free2735G | exact- L12.75/96 units32 free1732G | helped L27.75/112 units20 free307G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    16:00:23 up 57 days, 11:40, 156 users,  load average: 326.01, 328.36, 327.94

## ot-run status
    ot-run status: localhost admits 0 GB (avail 110, reserve 0, fresh 0, peak 117) load 326/112 waiters 2:68 GB oldest 0.9 h run 31 threads 236/112 root 76% scratch
    epyc7 admits 52 GB (avail 155, reserve 0, fresh 0, peak 934.2) load 283/96 waiters 1:48 GB oldest 0.1 h run 27 threads 379/96 root 55% scratch 3436 GB
    epyc8 admits 617 GB (avail 702, reserve 0, fresh 0, peak 362.7) load 22/96 run 24 threads 308/96 root 67% scratch 194 GB
    epyc9 admits 422 GB (avail 722, reserve 0, fresh 0, peak 351.4) load 33/96 run 32 threads 510/96 root 69% scratch 1464 GB
    epyc10 admits 197 GB (avail 378, reserve 0, fresh 0, peak 483.5) load 66/96 run 31 threads 856/96 root 61% scratch 572 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Read the canary AFTER b
    epyc14 admits 501 GB (avail 729, reserve 0, fresh 0, peak 0) load 10/96 run 29 threads 112/96 root 20% scratch 1761 GB
    intel3 admits 494 GB (avail 834, reserve 0, fresh 0, peak 282.8) load 15/112 run 19 threads 334/112 root 8% scratch 304 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 165 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/review: 15:

## KIT-WAVE (autopilot log, last 6)
    2026-12-20 15:59:51 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-20 15:59:53 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-20 16:00:08 PST AUTOPILOT: KIT-WAVE ORPHAN epyc13 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-20 16:00:19 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-20 16:00:19 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc7 s81: package /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203: import bind_elab; import bind_position_ba
    2026-12-20 16:00:19 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-20 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 13:52 PST: 145 running jobs, PROGRESSING 114, PLATEAU 1, SLOW 16, NO-PROGRESS 14, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per
- 2026-12-20 13:54 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 93 GB, top writers 4 h: flow-canary 58 GB, COLUMNS-STAGE2 22 GB, moved 20 GB, SIGNOFF-CENSUS 8 GB, PLACE-S81-LEAF 2 GB | epyc7 freed 14 GB, top writers 4 h: COLUMNS-STAGE2 106 GB, SIGNOFF-CENSUS 8 GB, KV-PV-REBUILD 0 GB, ATTEND 0 GB, AUTO-CLOSE 0 GB | epyc8 freed 58 GB, top writers 4 h: CODEX-HEAD-TERM27657-1220 25 GB, flow-canary
- 2026-12-20 13:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 13:59 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r2__t1__clce45cab5__pv467913cc: FAILED: clock: RESTORE: setup gate passed before and fails now (-57.01); pads: RESTORE: the step's database has 660 shorts (short scan FAIL) (0 setup ends, 5958 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 44.75, "setup_ends_below_gate": 0, "internal_
- 2026-12-20 13:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:00 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v2e s2close.queue [SILENT] epyc7: log silent 1.2 h (> 1 h); render epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v2e_o11c/gen__s2r1/kv3_pv_v2e/smell_review/s2close.queue-1220-1400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are
- 2026-12-20 14:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:10 PST DIED [KVPVR-RESUME] ot-run oth-ubuntu-737875-1797752744 on civil-redfish: rc=21 after 51896 s, ended 22:10:37 env=wave+5, log /tmp/kvpvr_resume/c5_v1n_p18k.route_resume.log, cmd: --mem 136 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_p18k/gen/kv3_pv_v1n -- bash -c bash /srv/ope | class=CANCEL cause=OT-RUN-EVIDENCE ./run_route.log: make: *** [Makefile:603
- 2026-12-20 14:11 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_slice_station__t12: PASS: extracted TT setup 373.32 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 373.32, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 688, "passed": true} | final {"tt_wns_ps": 373.32, "setup_ends_below_gate": 
- 2026-12-20 14:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:15 PST RENDER [SMELL-WATCH -> QC-INT-R3, FLOW-CANARY, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: 2249242 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/flow-canary/runs/qwen_compute_c147f1181_1220_114553_702168/gen/coll_ftm/vis_review/place-gp-1220-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch y
- 2026-12-20 14:16 PST VERDICT [FLOW-CANARY-R2 -> COORD] CANARY s81 @ c147f11817: FAIL vclk_basis,grt_gate,rcx,signoff (/srv/opentallas-scratch2/claude/flow-canary/runs/s81_c147f1181_1220_114553_702168)
- 2026-12-20 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-20 14:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:40 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:45 PST SMELL [SMELL-WATCH -> CODEX-DSDV-1220; cc COORD] 1 kit-class(es): c3x-west 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/CODEX-DSDV-1220/c3x-west/gen/dsdv_slice_c3x_C__t1/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-20 14:46 PST RENDER [SMELL-WATCH -> QC-INT-R3, FLOW-CANARY, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: s2eco-dp_coll_ftm GRT on epyc8: epyc8:/srv/opentallas-scratch2/claude/flow-canary/runs/qwen_compute_c147f1181_1220_114553_702168/gen/coll_ftm/vis_review/grt-1220-1445PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch y
- 2026-12-20 14:49 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r0_p6__t1__pv6398a5b7: PASS: extracted TT setup 32.40 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/kits/col_h9_r0_p6__t1__pv6398a5b7/signoff_stage2_20261209_091510 | first {"tt_wns_ps": 32.68, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -133.57, "internal_hold_ends": 2524, "port_hold_e
- 2026-12-20 14:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 14:52 PST: 133 running jobs, PROGRESSING 99, PLATEAU 0, SLOW 20, NO-PROGRESS 14, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-20 14:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 14:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:05 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_col_h9_r1__t1__cl49d7a23e__pve273b259: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 5136 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -35.22, "setup_ends_below_gate": 0, "internal_hold_wns_
- 2026-12-20 15:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:15 PST SMELL [SMELL-WATCH -> CODEX-DSDV-1220; cc COORD] 1 kit-class(es): t3-grid 5_1_grt [GRT] epyc14: overflow 20402 at iteration 10 (> 1000 at iteration >= 10); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/CODEX-DSDV-1220/t3-grid/gen/dsdv_slice_c1x_C__t3/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-20 15:16 PST SMELL [SMELL-WATCH -> KV-HUBC; cc COORD] 1 kit-class(es): kv3_hub_C 4_1_cts [CTS] epyc10: CTS stage 2.1 h (> 2 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-HUBC/hubC_abut_e10/kv3_hub_C_1219080433/gen/kv3_hub_C/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-20 15:16 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 143 containers {'NO-PROGRESS': 11, 'GRT-LABEL': 2, 'NO-DATA': 26, 'YOUNG': 36, 'KEEP': 52, 'PROGRESS': 16}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROG
- 2026-12-20 15:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-20 15:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r2__t1__cl774acf45__pv858fb2ba signed but not counted for 2.6 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-03 record 351c8633f573: 1741 new markers at hard cores {'M4.S.5': 330, 'M5.S.5': 136, 'SHORT.M4': 839, 'SHORT.M5': 417, 'V4.M5.AUX.2': 3, 'V4.S.1-2); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-20 15:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:30 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_slice_station__t12: PASS: extracted TT setup 398.66 >= -42, internal FF hold >= 0 | timed from /srv/opentallas-scratch2/claude/CODEX-T12-S2-1220/A4/slice_station__t12/signoff | first {"tt_wns_ps": 398.66, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 688, "passed": true} | final {"
- 2026-12-20 15:30 PST SMELL [SMELL-WATCH -> CODEX-267-1220; cc COORD] 1 kit-class(es): bk2 5_2_route [DRT] epyc13: iteration-3 violations 4058 (> 1500); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/CODEX-267-1220/bk2/gen/bk_sel__t2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless on
- 2026-12-20 15:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 136 containers {'NO-PROGRESS': 11, 'GRT-LABEL': 1, 'NO-DATA': 25, 'YOUNG': 35, 'KEEP': 49, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROG
- 2026-12-20 15:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:42 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:45 PST SMELL [SMELL-WATCH -> CODEX-DSDV-1220; cc COORD] 1 kit-class(es): t4-west 5_1_grt [GRT] epyc14: overflow 324959 at iteration 10 (> 1000 at iteration >= 10); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/CODEX-DSDV-1220/t4-west/gen/dsdv_slice_c1x_C__t4/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits kee
- 2026-12-20 15:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 13 flagged of 130 containers {'NO-PROGRESS': 11, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 2, 'NO-DATA': 21, 'YOUNG': 31, 'KEEP': 49, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3
- 2026-12-20 15:49 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_io_ft: PASS: extracted TT setup 264.48 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 263.77, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -58.95, "internal_hold_ends": 405, "port_hold_ends_parent": 1052, "passed": false} | final {"tt_wns_ps": 264.48, "setup_ends_below_gate": 0,
- 2026-12-20 15:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:50 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_col_h9_r2__t1__cl774acf45__pve3ab90e7: FAILED: clock: RESTORE: the step's database is physically worse than its base: router DRC rises 0 -> 1; pads: RESTORE: the step's database is physically worse than its base: router DRC rises 0 -> 1 (0 setup ends, 127 internal hold ends still open) | timed from fresh (no record of this database) | first {"
- 2026-12-20 15:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 15:52 PST: 114 running jobs, PROGRESSING 77, PLATEAU 0, SLOW 23, NO-PROGRESS 14, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-20 15:53 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_coll_ftm: PASS: extracted TT setup 268.07 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 267.88, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -95.51, "internal_hold_ends": 3, "port_hold_ends_parent": 2320, "passed": false} | final {"tt_wns_ps": 268.07, "setup_ends_below_gate": 0, "i
- 2026-12-20 15:54 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_ot_s81sl_leaf__t43: FAILED: clock: RESTORE: no gain: margin -406.75 -> -174.89, failing ends 13589 -> 14607; pads: RESTORE: the step's database is physically worse than its base: router DRC rises 0 -> 6; setup: RESTORE: no gain: margin -406.75 -> -406.75, failing ends 13589 -> 13589 (135 setup ends, 13454 internal hold ends still open) | timed
- 2026-12-20 15:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'
- 2026-12-20 15:58 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_col_h9_r1__t1__cl49d7a23e__pvbb600efe: FAILED: clock: RESTORE: the step's database has 106 shorts (short scan FAIL); pads: RESTORE: the step's database has 481 shorts (short scan FAIL) (0 setup ends, 5080 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 0.61, "setup_ends_below_gate": 0, "inte
- 2026-12-20 15:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T18:08:18+00:00; HEAD: to-run 27, done 29, real 0 17, real>0 8 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 52, real>0 96 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201'

