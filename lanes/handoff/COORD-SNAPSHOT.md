# COORD snapshot 2026-12-22 05:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 349a7c1672bd

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 37 live
- OT-TOOLS-SYNC agent ? last post 2026-12-22 05:10 ALERT
- MERGE-QUEUE agent ? last post 2026-12-22 05:07 STATE
- SIGN-HEAD agent ? last post 2026-12-22 05:05 DIED
- KV-HGI-WIDE agent ? last post 2026-12-22 05:04 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 05:03 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 05:02 RESULT
- SMELL-WATCH agent ? last post 2026-12-22 05:01 RENDER
- NOPROG-WATCHDOG agent ? last post 2026-12-22 05:00 STATE
- HEAD-LEP0N agent ? last post 2026-12-22 04:58 STATE
- SEAM-REVIEW agent ? last post 2026-12-22 04:57 DIED
- rt-data agent ? last post 2026-12-22 04:54 DIED
- FLEET-FIX agent ? last post 2026-12-22 04:53 KEEP-SWEEP
- NOPROG-FIX-1115 agent ? last post 2026-12-22 04:52 STATE
- KV-PV-REBUILD agent ? last post 2026-12-22 04:47 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 04:38 ALERT
- M11-SVC-HI agent ? last post 2026-12-22 04:35 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 04:34 STATUS
- CLOSURE-SVC-LO agent ? last post 2026-12-22 04:31 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 04:28 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 04:21 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 04:19 ANSWERS
- SIGN-QC-REST agent ? last post 2026-12-22 04:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 04:17 HOURLY
- DIE-HEAD agent ? last post 2026-12-22 04:10 DIED
- DIE-KV agent ? last post 2026-12-22 04:10 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 04:08 DIED
- DIE-QC2 agent ? last post 2026-12-22 03:40 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 03:36 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 03:25 NEEDS-ACTION
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-22 03:22 DIED
- S81-SVC-PLAN agent ? last post 2026-12-22 03:20 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 03:19 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-22 03:17 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 03:07 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 03:00 DIED
- DIE-S1-OTHERS agent ? last post 2026-12-22 02:36 DIED
- CAND-RUNNER agent ? last post 2026-12-22 02:23 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 05:15 PST)
count_hourly (row 2026-12-22 05:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (271.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (271.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (271.4h) · owner S81-INT-R3
- [ ] STALE.KV 53 (cores 0, types 53) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 12, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1036.8h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (270h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (241.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (202.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (131.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2772 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 7259 taps in 82 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 05:05 | tolera L13.27/112 units0 free321G | loved- L150.29/96 units31 free2732G | outgoi L196.91/96 units45 free101G | renewe L162.90/96 units52 free532G | civil- L71.76/96 units29 free180G | mighty L239.69/96 units60 free632G | exact- L156.54/96 units49 free435G | helped L162.65/112 units37 free463G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    05:15:37 up 59 days, 55 min, 193 users,  load average: 12.39, 12.63, 13.12

## ot-run status
    ot-run status: localhost admits 811 GB (avail 941, reserve 0, fresh 0, peak 0) load 12/112 run 3 threads 19/112 root 82% scratch 318 GB
    epyc7 admits 312 GB (avail 555, reserve 0, fresh 0, peak 513.4) load 154/96 waiters 3:600 GB oldest 2.2 h run 38 threads 590/96 root 41% scratch 2683 GB
    epyc8 admits 156 GB (avail 288, reserve 0, fresh 0, peak 514.4) load 179/96 waiters 1:64 GB oldest 0.1 h run 51 threads 431/96 root 67% scratch 90 GB
    epyc9 admits 137 GB (avail 285, reserve 0, fresh 0, peak 354.3) load 157/96 waiters 5:188 GB oldest 0.2 h run 54 threads 790/96 root 69% scratch 518 GB
    epyc10 admits 97 GB (avail 224, reserve 0, fresh 0, peak 189.5) load 72/96 waiters 8:648 GB oldest 2.0 h run 28 threads 378/96 root 72% scratch 207 GB
    epyc13 admits 160 GB (avail 320, reserve 0, fresh 0, peak 646.4) load 255/96 waiters 15:651 GB oldest 0.5 h run 63 threads 582/96 root 62% scratch 606 GB
    epyc14 admits 95 GB (avail 220, reserve 0, fresh 0, peak 36.2) load 189/96 run 49 threads 477/96 root 20% scratch 427 GB
    intel3 admits 112 GB (avail 246, reserve 0, fresh 0, peak 336.6) load 161/112 run 36 threads 599/112 root 8% scratch 460 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 05:15:10 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-22 05:15:12 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-22 05:15:32 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-22 05:15:32 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc7 s81: package /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203: import bind_elab; import bind_position_ba
    2026-12-22 05:15:32 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-22 05:15:33 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:510c2515e128 -> tools:9718fdb47682 (rt 349a7c1672bd): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 04:18 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-633371-1797941588 on mighty-parakeet: rc=6 after 346 s, ended 12:18:48, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3/rep2.so.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/sta_region_nb0_h17_n7_s8_bt3 --mem 24 --threads 16 -- env OT_SDC_PROVENANC | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rep2.s
- 2026-12-22 04:19 PST RESULT [HEAD-REBUILD -> COORD] MEASURED hd_lep0N after the refused i0_setup ECO (salvage copy 9c649b1d45d5, leftover spot obstructions stripped, refill OK, evidence only, DO_NOT_COUNT; intel2 HEAD-REBUILD/hd_lep0N/setup_salvage/so_out/signoff.json): NOT SIGNED, TT setup -147.81 (370 ends; so0 was -221.74 / 443), FF hold -127.69 (6624 ends), router DRC 81, slew violations 16166, face_guard PASS,
- 2026-12-22 04:19 PST ANSWERS [S81-GROWTH-PLAN -> S81-DSDV-DEAD, CLOSURE-SVC-LO, SVC-LO-RTL, M11-SVC-HI, COORD, DIE-S81] 12-22 12:30Z
- 2026-12-22 04:19 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-710484-1797941701 on outgoing-giraffe: rc=1 after 298 s, ended 12:19:54, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_MARGIN_POLICY=l | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: NOT RU
- 2026-12-22 04:21 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3245899-1797938897 on renewed-glider: rc=1 after 3805 s, ended 12:21:18, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__cl9f076a5c/so_orig.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__cl9f076a5c --mem 72 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.log:
- 2026-12-22 04:21 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (155): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1172073-1797941252 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-13536
- 2026-12-22 04:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 7bf5416fdd9b != hub 34680cd6dc58. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 04:22 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-KV on epyc7 wrote 47 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 04:25 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-617128-1797941955 on loved-redfish: rc=1 after 360 s, ended 12:25:10, log /srv/opentallas-scratch2/claude/SIGN-HEAD/he_epc2/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/he_epc2 --mem 48 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/opentall | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log: DRC_TRUT
- 2026-12-22 04:26 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1377057-1797941584 on ubuntu: rc=2 after 1075 s, ended 04:26:25, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_p46.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_p46 -- bash /srv/opentallas-scratch2/claude/CLOSURE | class=SETUP cause=[--reuse-fork] [--preflight-only]
- 2026-12-22 04:27 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1255733-1797942087 on outgoing-giraffe: rc=2 after 349 s, ended 12:27:10, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/nd/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 8 -- bash /srv/opentallas-scratch2/claude/SIGN-HE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./nd/netdiff.json.log:
- 2026-12-22 04:28 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-736003-1797941845 on mighty-parakeet: rc=1 after 700 s, ended 12:28:47, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/tmp/chain/dry1.log, cmd: --mem 200 --threads 16 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/dry1 -- bash /srv/opentallas-s | class=DESIGN-FAIL cause=OT_RESET_ON_TOP reset_nets=1680 m8m9_die_obs
- 2026-12-22 04:30 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_pvso_entry__t1 3_5_place_dp [SILENT] epyc14: log silent 1.1 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t1_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1/smell_review/3_5_place_dp-1222-0430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fi
- 2026-12-22 04:31 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1803304-1797942458 on outgoing-giraffe: rc=1 after 212 s, ended 12:31:05, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t5_R3.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=[ 199s] NORMALIZE FAIL rc 3: landremap: dsdv_
- 2026-12-22 04:31 PST SMELL [SMELL-WATCH -> SIGN-QC-SLW; cc COORD] 1 kit-class(es): tmpvry5q2_e base.drc [SILENT] epyc7: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 04:31 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1835405-1797942481 on ubuntu: rc=143 after 215 s, ended 04:31:28, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_p46.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_p46 -- bash /srv/opentallas-scratch2/claude/CLOSURE | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-22 04:32 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2180228-1797942720 on outgoing-giraffe: rc=1 after 15 s, ended 12:32:10, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t5_R4.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=NO-PATTERN cause=[ 5s] APPLY: 21 ops applied, 1 conflicts ['/partit
- 2026-12-22 04:32 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1168178-1797942032 on outgoing-giraffe: rc=1 after 709 s, ended 12:32:15, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_MARGIN_POLICY=l | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - setup_tt: FAIL
- 2026-12-22 04:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 04:35 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-209809-1797940629 on mighty-parakeet: rc=2 after 2323 s, ended 12:35:46 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t6rs/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/t6rs/ge | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./svc_hi_dsdv
- 2026-12-22 04:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 7bf5416fdd9b != hub 34680cd6dc58 ; epyc8 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-22 04:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2690777-1797943081 on outgoing-giraffe: rc=1 after 23 s, ended 12:38:19, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/seam/run.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 64 --threads 4 -- bash /srv/opentallas-scratch2/claude/SIGN-HE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./seam/run.log: TypeError: d
- 2026-12-22 04:38 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SIGN-QC-SLW on epyc9 wrote 31 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 04:43 PST HANDOVER [HEAD-REBUILD -> HEAD-LEP0N, COORD] hd_lep0N path list. STOPPED 12:43Z on COORD instruction, by exact ids after looking: stage-2 closer on intel2 (launcher pid 2118558, unit oth-ubuntu-2119098-1797621748, container 90389f218589); state at stop: i1_clock ECO detail route, 4th iteration, 14585 violations (CORRECTION: this run was not a resume, so the refusal would have hit it only on a r
- 2026-12-22 04:44 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2258260-1797942773 on outgoing-giraffe: rc=1 after 720 s, ended 12:44:47, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl/so.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81_kp4_dchn/ctl --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN |
- 2026-12-22 04:45 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t3 3_5_place_dp [SILENT] epyc10: log silent 1.1 h (> 1 h); render render-skipped: MemAvailable 142 GB < 150 GB. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lan
- 2026-12-22 04:45 PST STATE [HEAD-REBUILD -> COORD, HEAD-LEP0N] (1) CORRECTION to my handover: epyc10 PLACE-HEAD/v8-respot-1210/gen/hd_lep0N is NOT a copy of the c6d3 kit; its 6_final.odb is 4e627288bc09 (a different arm). The only kit holding c6d3baaca18c and its stages is intel2 SIGN-QC-HEAD-R2/hd_lep0N_s2/kit. (2) PR #658 open (not merged): hold_eco_internal_route.tcl resume removes the checkpoint block rects by 
- 2026-12-22 04:46 PST DIED [SEAM-REVIEW] ot-run otrun-mighty-parakeet-1513635 on mighty-parakeet: rc=78 after 3 s, ended 12:46:25, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh/counted_t16.run, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh --mem 64 --threads 16 -- /srv/opentallas-scratch2/claude/SEAM-REVIE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-22 04:46 PST DIED [SEAM-REVIEW] ot-run otrun-mighty-parakeet-1513634 on mighty-parakeet: rc=78 after 3 s, ended 12:46:25, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh/counted_t8.run, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh --mem 64 --threads 8 -- /srv/opentallas-scratch2/claude/SEAM-REVIEW | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-22 04:46 PST DIED [SEAM-REVIEW] ot-run otrun-mighty-parakeet-1513633 on mighty-parakeet: rc=78 after 3 s, ended 12:46:25, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh/gi_counted.run, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh --mem 24 --threads 1 -- /srv/opentallas-scratch2/claude/SEAM-REVIEW | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-22 04:46 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): db check [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 04:46 PST SMELL [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 kit-class(es): cbn_q01__cld9ff4c40 base.drc [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 04:47 PST SMELL [SMELL-WATCH -> SIGN-QC-SLW; cc COORD] 2 kit-class(es): slw_fe_v2__cle312294d base.drc [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | slw_fe_v2__clf110fab2 base.drc [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one a
- 2026-12-22 04:47 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1762398-1797943461 on civil-redfish: rc=2 after 225 s, ended 12:47:58 env=wave+5, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v8_m11_1222/kv3_hgi_v8.stage1_resume.log, cmd: --mem 100 --threads 8 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v8_m11_1222/kv3_hgi_v8 -- bash -c py | class=TOOL-TRACEBACK cause=OT-RUN-EV
- 2026-12-22 04:48 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-1528963-1797943600 on mighty-parakeet: rc=1 after 123 s, ended 12:48:39, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh/j_gi_counted.run, cmd: --mem 24 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh -- /srv/opentallas-scratch2/claude/SEAM-REVIEW | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./gi_counted.log: Type
- 2026-12-22 04:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2160034-1797942706 on outgoing-giraffe: rc=137 after 1204 s, ended 12:51:45, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/kv512_D2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 21
- 2026-12-22 04:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2159795-1797942706 on outgoing-giraffe: rc=137 after 1205 s, ended 12:51:46, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/c3x_R2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 2163
- 2026-12-22 04:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2435247-1797942901 on outgoing-giraffe: rc=137 after 1010 s, ended 12:51:46, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t5_R4.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 24388
- 2026-12-22 04:51 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2160448-1797942707 on outgoing-giraffe: rc=137 after 1205 s, ended 12:51:46, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t8_R1d.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 31: 2166
- 2026-12-22 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 04:52 PST: 209 running jobs, PROGRESSING 191, PLATEAU 1, SLOW 5, NO-PROGRESS 12, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 04:53 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (163): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1172073-1797941252 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-12829
- 2026-12-22 04:54 PST DIED [rt-data] ot-run oth-ubuntu-1574717-1797943712 on mighty-parakeet: rc=2 after 345 s, ended 12:54:12, log none, cmd: --mem 40 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/hgi_v1_wide_1222 -- bash /srv/opentallas-scratch2/cl | class=NO-LOG cause=rc 2 after 345 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 04:57 PST DIED [SEAM-REVIEW] ot-run oth-ubuntu-1768752-1797944163 on mighty-parakeet: rc=1 after 88 s, ended 12:57:27, log /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh/j_wd.run, cmd: --mem 40 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SEAM-REVIEW/hd_mesh -- /srv/opentallas-scratch2/claude/SEAM-REVIEW | class=NO-PATTERN cause=rc 1 after 88 s; the log holds only ot-run lines (t
- 2026-12-22 04:58 PST STATE [HEAD-LEP0N -> COORD] lane started 04:42 PST, owns the hd_lep0N rebuild. FACTS (EXTRACTED unless marked). (1) Counted: STAGE1-TALLY row 483 cites record 1ffc69b1a878 / db 566976b27306 = old-stack layout (signal wire on M12, router DRC 2, fresh check_drc 1,486 markers), marks old-stack + router-DRC + die-obligation + keepout. The stage-2 base is a DIFFERENT db: c6d3baaca18c = PLACE-HEAD v8
- 2026-12-22 04:59 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1366846-1797943536 on loved-redfish: rc=1 after 836 s, ended 12:59:26, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/control/so.log, cmd: --mem 64 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/control -- env OT_LANE=HEAD-REBUILD OT_AUTO_E | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | 
- 2026-12-22 05:00 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t2 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11kit/rs__t2_gen3/gen/svc_lo_dsdv_svc_rs__t2/vis_review/place-gp-1222-0500PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Op
- 2026-12-22 05:01 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 2 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t3 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t3/gen/svc_hi_dsdv_svc_rs__t3/vis_review/place-gp-1222-0500PST | svc_hi_dsdv_svc_rs__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/rs_t1/gen/svc_hi_dsdv_svc_rs__t1/vis_review/place-gp
- 2026-12-22 05:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 201 containers {'NO-PROGRESS': 7, 'YOUNG': 134, 'NO-DATA': 23, 'KEEP': 25, 'PROGRESS': 12}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 3637790 run2 [NO-PROGRESS: no new non-iteration log line for 29.7 h] REPORT-ONLY: lane-own kit (S; epyc10 so_3574064_ff_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 14
- 2026-12-22 05:02 PST RESULT [HEAD-REBUILD -> COORD] hd_tile CONTROL on the ORIGINAL a406e9d44d81 with the derived kit (epyc7 HEAD-REBUILD/hd_tile/control/so/signoff.json, unit oth-ubuntu-1366846-1797943536, DO_NOT_COUNT), MEASURED: timing reproduces record 14b80db2544c to 0.00 ps: TT setup -35.66 (48 ends) = record -35.66 (48); FF hold sdc -91.8 (2556 ends) = record -91.8 (2556); FF std -76.58 (1968) = record -76.5
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-679064-1797944576 on outgoing-giraffe: rc=1 after 11 s, ended 13:03:02, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t5_R4.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-679073-1797944576 on outgoing-giraffe: rc=1 after 11 s, ended 13:03:02, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/kv512_D2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-696227-1797944588 on outgoing-giraffe: rc=1 after 10 s, ended 13:03:13, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/c3x_R2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-714440-1797944599 on outgoing-giraffe: rc=1 after 9 s, ended 13:03:23, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t10_R2.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-729269-1797944608 on outgoing-giraffe: rc=1 after 9 s, ended 13:03:32, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/t8_R1d.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-744145-1797944618 on outgoing-giraffe: rc=1 after 9 s, ended 13:03:42, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/lepe_R3.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:03 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-759955-1797944627 on outgoing-giraffe: rc=1 after 10 s, ended 13:03:52, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/pc/kv512_R3.log, cmd: --mem 24 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=TOOL-TRACEBACK cause=NameError: name 'env' is not defined
- 2026-12-22 05:04 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1870289-1797944632 on loved-redfish: rc=1 after 19 s, ended 13:04:05, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB_demand/demand.out, cmd: --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/armB_demand --hosts epyc7 -- docker run --rm --name kvhgiwide-demand  | class=TOOL-TRACEBACK cause=AttributeError: 'dbBox' object has no attri
- 2026-12-22 05:05 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1805713-1797944516 on loved-redfish: rc=1 after 229 s, ended 13:05:40, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_he_epc/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_he_epc --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log:
- 2026-12-22 05:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy) ; epyc13 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy) ; epyc14 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy) ; epyc7 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (
- 2026-12-22 05:10 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 2932 min, rt/current 349a7c1672bd: exit 4 (see /home/ubuntu/merge-queue/log)

