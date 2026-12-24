# COORD snapshot 2026-12-24 12:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: ebd5accbd577

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 45 live
- HEAD-DRC-FIX agent ? last post 2026-12-24 12:29 DIED
- SIGN-KV2 agent ? last post 2026-12-24 12:29 DIED
- FLEET-FIX agent ? last post 2026-12-24 12:25 FLEET-FIX
- RS-T6-ROWS agent ? last post 2026-12-24 12:24 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 12:22 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 12:21 STATUS
- SMELL-WATCH agent ? last post 2026-12-24 12:19 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-24 12:17 HOURLY
- QC-RESET-PINS agent ? last post 2026-12-24 12:13 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 12:10 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 12:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 12:09 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 12:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 12:07 STATE
- DIE-HEAD-PIPE agent ? last post 2026-12-24 12:07 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 12:06 RESULT
- QC-REBUILD agent ? last post 2026-12-24 12:00 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 11:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 11:52 STATE
- CLOSURE-SVC-LO agent ? last post 2026-12-24 11:49 DIED
- QC-SLW-PROOF agent ? last post 2026-12-24 11:43 DIED
- private agent ? last post 2026-12-24 11:40 DIED
- M11-SVC-HI agent ? last post 2026-12-24 11:31 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 11:26 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 11:23 ALERT
- SIGN-HEAD agent ? last post 2026-12-24 11:13 DIED
- WS-DISK agent ? last post 2026-12-24 11:12 FLEET-FIX
- MERGE-QUEUE agent ? last post 2026-12-24 11:07 STATE
- qwen_compute agent ? last post 2026-12-24 11:03 KIT-WAVE
- REPEAT-STOP agent ? last post 2026-12-24 10:58 NEEDS-ACTION
- S81-DSDV-DEAD agent ? last post 2026-12-24 10:51 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 10:47 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 10:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 10:45 STATE
- PHY-BRIDGE agent ? last post 2026-12-24 10:42 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 10:41 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-24 10:34 RESOLVED
- S81-DSDV-LIVE agent ? last post 2026-12-24 10:29 DIED
- hub-coord agent ? last post 2026-12-24 10:26 DIED
- SIGN-QC-REST agent ? last post 2026-12-24 10:25 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-24 10:11 DIED
- DIE-QC2 agent ? last post 2026-12-24 09:54 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 09:50 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 09:38 DIED
- TOOLFIX agent ? last post 2026-12-24 09:38 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 12:30 PST)
count_hourly (row 2026-12-24 12:05): signed any plan 649 | current plan 499 | deferred re-sign 24 (kv 3, qc 15, s81 6) | retired-plan 126 (head 1, kv 19, qc 75, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (slw_stm_v1__cle34a73c3, +1) · signed record held from the count (C-MDRC-LOGI
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 57 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 1, types 9) · by owner: S81-INT-R3 10
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (326.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (326.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (326.6h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 1, types 0) · by owner: QC-PLAN 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
- [ ] STALE.KV 51 (cores 2, types 49) · by owner: KV-WAITBIND-R1 15, OPUS-FIX-KV-PV-R7 15, OPUS-FIX-KV-HGI-R6 8, OPUS-FIX-KV-HUB-R6 3, unowned 3, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1092.1h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (326.6h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (325.2h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (296.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (257.4h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (186.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3623 commits / missing none
- TOOLS-LAG qwen_kvsys 3623 commits / missing none
- TOOLS-LAG s81 3623 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 12:05 | tolera L164.72/112 units0 free212G | loved- L118.27/96 units32 free690G | outgoi L93.46/96 units34 free284G | renewe L113.44/96 units32 free327G | civil- L94.05/96 units41 free609G | mighty L154.04/96 units50 free389G | exact- L168.98/96 units30 free386G | helped L152.40/112 units40 free261G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    12:30:45 up 61 days,  8:10, 249 users,  load average: 182.85, 178.45, 168.87

## ot-run status
    ot-run status: localhost admits 0 GB (avail 187, reserve 0, fresh 0, peak 298) load 183/112 run 33 threads 997/112 root 91% scratch 171 GB
    epyc7 admits 19 GB (avail 195, reserve 91.2, fresh 0, peak 36.3) load 123/96 waiters 1:40 GB oldest 0.0 h run 42 threads 847/96 root 65% scratch 630 GB
    epyc8 admits 191 GB (avail 369, reserve 0, fresh 0, peak 229.4) load 79/96 run 31 threads 346/96 root 73% scratch 237 GB
    epyc9 admits 23 GB (avail 178, reserve 0, fresh 0, peak 243.8) load 130/96 waiters 1:48 GB oldest 0.0 h run 33 threads 453/96 root 66% scratch 260 GB
    epyc10 admits 112 GB (avail 248, reserve 0, fresh 0, peak 376) load 109/96 run 43 threads 414/96 root 66% scratch 583 GB
    epyc13 admits 0 GB (avail 307, reserve 61.7, fresh 0, peak 85.7) load 169/96 run 51 threads 711/96 root 61% scratch 361 GB
    epyc14 admits 84 GB (avail 204, reserve 0, fresh 0, peak 178.4) load 115/96 run 29 threads 688/96 root 66% scratch 351 GB
    intel3 admits 84 GB (avail 204, reserve 0, fresh 0, peak 159.3) load 130/112 run 37 threads 934/112 root 69% scratch 236 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 12:27:36 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 12:27:36 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 12:27:40 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 12:28:19 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 12:28:19 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 12:28:55 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 11:52 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3936407-1798141930 on tolerant-swine: rc=3 after 45 s, ended 11:52:48, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl66b71008/rb.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl66b71008/rb --mem 64 --threads 8 -- pytho | class=NO-PATTERN cause=ROUTE_BIND REFUSE
- 2026-12-24 11:53 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-538656-1798139522 on mighty-parakeet: rc=1 after 2485 s, ended 19:53:23, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_su_l0_cl1e_SLW/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_su_l0_cl1e_SLW/run --mem 38 --threads 8 --max-wait 21600 - | class=NO-PATTERN cause=ot-run: io pressure full avg60: ep
- 2026-12-24 11:53 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1632001-1798141960 on mighty-parakeet: rc=1 after 76 s, ended 19:53:48 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco1.log: ot-heavy: 
- 2026-12-24 11:53 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3096811-1798141915 on loved-redfish: rc=3 after 127 s, ended 19:53:56, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d/rb.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t24__cl64811a5d/rb --mem 64 --threads 8 -- python | class=NO-PATTERN cause=ROUTE_BIND REFUSE
- 2026-12-24 11:54 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 19:54Z: MemAvailable 204 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 11:54 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3853205-1798141811 on tolerant-swine: rc=1 after 249 s, ended 11:54:15, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1574_e_s26_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_w1574_e_s26_rtG -- env OT_AUTO_EXPOR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: 
- 2026-12-24 11:54 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-3918571-1798141687 on outgoing-giraffe: rc=3 after 1635 s, ended 19:54:47, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t46.otrun, cmd: --mem 40 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 G
- 2026-12-24 11:55 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3847648-1798141806 on tolerant-swine: rc=1 after 327 s, ended 11:55:28, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sta_region_nb0_h17_n7_s8_bt3_rtG/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sta_region_nb0_h17_n7_s8_bt3_rtG --  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-24 11:55 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3424327-1798141252 on tolerant-swine: rc=1 after 907 s, ended 11:55:54, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/qfd_dv_s5_red2_leaf/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/qfd_dv_s5_red2_leaf -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:
- 2026-12-24 11:57 PST DIED [QC-REBUILD] ot-run oth-ubuntu-8745-1798142255 on tolerant-swine: rc=4 after 9 s, ended 11:57:39 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./eco1.log: RESULT 4 REFUSED
- 2026-12-24 11:58 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-2620072-1798138159 on outgoing-giraffe: rc=1 after 4183 s, ended 19:58:58, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_slw_sc_v1_cl645_GOLDEN_SIGNOFF_PENDING/run/submit.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/g5_slw_sc_v1_cl645_GOLDEN_SIGNOFF_PENDING/run --mem 38 --threa | class=NO-PATTERN cause=ot-run: 
- 2026-12-24 12:00 PST DIED [QC-REBUILD] ot-run oth-ubuntu-136924-1798142405 on tolerant-swine: rc=1 after 13 s, ended 12:00:13, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/sta_tt/sta.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/sta_tt --mem 40 --threads 4 -- docker run --rm --network none --u | class=TOOL-TRACEBACK cause=Error: s.tcl, 95 error renaming "/out/libr
- 2026-12-24 12:00 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1693327-1798139726 on renewed-glider: rc=1 after 2714 s, ended 20:00:35, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t31/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/resign/tp/slice_station__t31 --mem 32 --threads 8 -- env OT_AUTO_EXPORT=0  | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=
- 2026-12-24 12:01 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 3 kit-class(es): sle_fe_v1__cl1cbb7497-de23161be2b9 run [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | sle_fe_v1__cl8210183c-5d973208ec9e run [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | slw_sc_v1__cl64543eaf__cl5e017c6f-d756502a5b4a run [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (
- 2026-12-24 12:01 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t4 sdc_lint [SILENT] epyc8: log silent 1.1 h (> 1 h); render epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C3/gen/dsdv_slice_c1x_C__t4/smell_review/sdc_lint-1224-1200PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running an
- 2026-12-24 12:02 PST SMELL [SMELL-WATCH -> S81-GROWTH-PLAN; cc COORD] 1 kit-class(es): dsdv_slice_c3x_C__t1 gen_lint_yosys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:02 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3218805-1798142526 on tolerant-swine: rc=1 after 67 s, ended 12:02:44, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt/route_t1_12.log, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt -- python3 -B /srv/opentallas-scratch2/claude/rt/94f | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Err
- 2026-12-24 12:02 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3219310-1798142526 on tolerant-swine: rc=1 after 75 s, ended 12:02:46, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt/route_t0_27.log, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt -- python3 -B /srv/opentallas-scratch2/claude/rt/94f | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Err
- 2026-12-24 12:02 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3207493-1798142503 on loved-redfish: rc=1 after 77 s, ended 20:02:49, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt/route_t0_2.log, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt -- python3 -B /srv/opentallas-scratch2/claude/rt/94f | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errno
- 2026-12-24 12:02 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3211521-1798142514 on loved-redfish: rc=1 after 69 s, ended 20:02:53, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt/route_t5_18.log, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt -- python3 -B /srv/opentallas-scratch2/claude/rt/94f | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errn
- 2026-12-24 12:02 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-3453868-1798142522 on loved-redfish: rc=1 after 56 s, ended 20:02:44, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry3.log, cmd: --mem 200 --threads 16 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry3.log: ValueError: landing route tar
- 2026-12-24 12:02 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 checkpoint render(s) started: kv3_pv_v3e PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3e/c5_v3e_pvwd/gen/kv3_pv_v3e/vis_review/place-gp-1224-1200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-24 12:03 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3423361-1798141251 on tolerant-swine: rc=1 after 1367 s, ended 12:03:33, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/qfd_qc_su_lane_w_l4/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/qfd_qc_su_lane_w_l4 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc
- 2026-12-24 12:03 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild3/gen/slw_fe_v1__cl95cd1d0c/vis_review/place-gp-1224-1200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launc
- 2026-12-24 12:04 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v5e PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v5e/c5_v5e_pvwd/gen/kv3_pv_v5e/vis_review/place-gp-1224-1200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-24 12:04 PST FLEET-FIX [FLEET-FIX -> COORD] 20:04Z epyc9 scratch2 free 330.5 GB (+11.5 GB/h since watch start); epyc8 scratch2 free 284 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 12:04 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-94135-1798142363 on tolerant-swine: rc=1 after 322 s, ended 12:04:41, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sta_region_nb0_h17_n7_s8_bt3/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/libs7/so_sta_region_nb0_h17_n7_s8_bt3 -- env  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.l
- 2026-12-24 12:05 PST DIED [SIGN-KV2] ot-run oth-ubuntu-294376-1798142584 on tolerant-swine: rc=1 after 160 s, ended 12:05:38, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q3/run6.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q3 --hosts intel2 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run6.log: - drc: 
- 2026-12-24 12:06 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_kv3_bb_phy_WS_3__2: PASS: extracted TT setup 77.17 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 77.17, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 3, "passed": true} | final {"tt_wns_ps": 77.17, "setup_ends_below_gate": 0, "in
- 2026-12-24 12:06 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-200444-1798142471 on tolerant-swine: rc=1 after 338 s, ended 12:06:44, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/h17_e46b3d1cbc8f/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/h17_e46b3d1cbc8f -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT
- 2026-12-24 12:06 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-200947-1798142471 on tolerant-swine: rc=1 after 350 s, ended 12:06:56, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/h17_1841a0b61abd/run.log, cmd: --mem 30 --threads 4 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/rtcmp/h17_1841a0b61abd -- env OT_AUTO_EXPORT= | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc: NOT
- 2026-12-24 12:07 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3364546-1798142790 on loved-redfish: rc=1 after 339 s, ended 20:07:18, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt/route_t2_1.log, cmd: --mem 30 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/sample_rt -- python3 -B /srv/opentallas-scratch2/claude/rt/94f | class=RUNTIME-INPUT-MISSING cause=FileNotFoundError: [Errn
- 2026-12-24 12:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 12:08 PST DIED [QC-TRIM-4] ot-run otrun-tolerant-swine-569895 on tolerant-swine: rc=78 after 4 s, ended 12:08:40, log /srv/opentallas-scratch2/claude/QC-TRIM-4/g95wd/run.log, cmd: --mem 16 --threads 2 --disk 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/g95wd -- bash /srv/opentallas-scratch2/claude/S | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scrat
- 2026-12-24 12:08 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 20:08Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 12:09 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3545087-1798142681 on loved-redfish: rc=3 after 282 s, ended 20:09:16, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf3/slice_station__t25/rb.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/pf3/slice_station__t25/rb --mem 72 --threads 8 -- python3 -I /srv/opentall | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom d638287211d3
- 2026-12-24 12:09 PST DIED [S81-DIE-KIT] ot-run otrun-outgoing-giraffe-346210 on outgoing-giraffe: rc=78 after 5 s, ended 20:09:42, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/svc_hi_dsdv_svc_rs__t4.otrun, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 12:09 PST DIED [S81-DIE-KIT] ot-run otrun-renewed-glider-2768083 on renewed-glider: rc=78 after 5 s, ended 20:09:46, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/ot_s81sl_leaf__t73.otrun, cmd: --mem 17 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /
- 2026-12-24 12:09 PST DIED [S81-DIE-KIT] ot-run otrun-civil-redfish-3453752 on civil-redfish: rc=78 after 5 s, ended 20:09:49, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t7__cl945bc067.otrun, cmd: --mem 17 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-24 12:10 PST DIED [svc_lo_helper_rows] ot-run oth-ubuntu-2751920-1798141676 on civil-redfish: rc=1 after 1357 s, ended 20:10:20, log /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6bind/bind_z13t6a/bind.log, cmd: --mem 70 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/svc_lo_helper_rows/t6bind/bind_z13t6a -- sg ubuntu -c env PYTHONDO | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind
- 2026-12-24 12:10 PST DIED [SIGN-KV2] ot-run oth-ubuntu-285968-1798142576 on tolerant-swine: rc=1 after 456 s, ended 12:10:25, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1/run6.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q1 --hosts intel2 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run6.log: - drc: 
- 2026-12-24 12:10 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3589388-1798142751 on loved-redfish: rc=3 after 286 s, ended 20:10:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb/rb.log, cmd: --mem 80 --threads 8 --disk 12 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb -- python3 -I /srv/openta | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED oom bbef4a6
- 2026-12-24 12:13 PST DIED [QC-RESET-PINS] ot-run oth-ubuntu-2133740-1798143137 on mighty-parakeet: rc=3 after 93 s, ended 20:13:43, log /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/rbnew/go.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-RESET-PINS/slw1/rbnew --mem 80 --threads 8 -- env OT_LANE=QC-RESET-PIN | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./go.log: ROUTE_BIND REFUSED o
- 2026-12-24 12:14 PST DIED [SIGN-KV2] ot-run oth-ubuntu-1900619-1798142595 on mighty-parakeet: rc=1 after 697 s, ended 20:14:46, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2/run6.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_ectlk_q2 --hosts epyc13 -- python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run6.log: - drc
- 2026-12-24 12:15 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 12:15 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpzbnlozr9 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:16 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 12:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): p2 regrid2 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-24 12:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 12:17 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t6 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t6_blk/gen/svc_hi_dsdv_svc_rs__t6/vis_review/place-gp-1224-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revie
- 2026-12-24 12:18 PST RENDER [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_pv_v7 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v7/c5_v7_pvwd/gen/kv3_pv_v7/vis_review/place-gp-1224-1215PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus rev
- 2026-12-24 12:19 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1471): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 12:19 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_su_c PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224142103/gen/slw_su_c__cl92142dac/vis_review/place-gp-1224-1215PST (floorplan.png, density.png
- 2026-12-24 12:21 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 12:22 PST DIED [S81-DIE-KIT] ot-run otrun-outgoing-giraffe-928864 on outgoing-giraffe: rc=78 after 4 s, ended 20:22:24, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/svc_hi_dsdv_svc_rs__t4.otrun, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing 
- 2026-12-24 12:22 PST DIED [S81-DIE-KIT] ot-run otrun-mighty-parakeet-2437097 on mighty-parakeet: rc=78 after 4 s, ended 20:22:50, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/log/slice_station__t50__cld84c9e24.otrun, cmd: --mem 24 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- /srv/opentallas-scratch2/claude/S81-DIE-KIT/kitjob_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP m
- 2026-12-24 12:24 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-3256345-1798142597 on civil-redfish: rc=1 after 1266 s, ended 20:24:08, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_rs_r14sf/bind.log, cmd: --mem 64 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/bind_t6_rs_r14sf -- sg ubuntu -c env PY | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError
- 2026-12-24 12:25 PST FLEET-FIX [FLEET-FIX -> COORD] 20:25Z epyc9 scratch2 free 279.6 GB (+9.4 GB/h since watch start); epyc8 scratch2 free 249 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 12:29 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1537670-1798141798 on mighty-parakeet: rc=137 after 2359 s, ended 20:29:11, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK2/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/qkd_kvs_pcc_BK2 --mem 20 --threads 8 -- docker run --rm --network none --m | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: elapsed 
- 2026-12-24 12:29 PST DIED [SIGN-KV2] ot-run oth-ubuntu-784884-1798143160 on tolerant-swine: rc=1 after 1034 s, ended 12:29:50, log /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_BK/run.log, cmd: --mem 38 --threads 8 --dir /srv/opentallas-scratch2/claude/SIGN-KV2/golden1224/fresh/qkd_kvs_pcc_BK --hosts intel2 -- python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: - drc:

