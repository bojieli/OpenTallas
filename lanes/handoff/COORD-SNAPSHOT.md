# COORD snapshot 2026-12-24 17:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 93422e4a39ce

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- HEAD-DRC-FIX agent ? last post 2026-12-24 17:14 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 17:12 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 17:12 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 17:12 DIED
- private agent ? last post 2026-12-24 17:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 17:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-24 17:07 STATE
- FLEET-FIX agent ? last post 2026-12-24 17:05 KEEP-SWEEP
- SMELL-WATCH agent ? last post 2026-12-24 17:04 RENDER
- KV-PV-REBUILD agent ? last post 2026-12-24 17:04 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 16:59 ALERT
- S81-COLUMNS-1221 agent ? last post 2026-12-24 16:55 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 16:55 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 16:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 16:52 STATE
- SIGN-QC-REST agent ? last post 2026-12-24 16:48 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 16:47 DIED
- DIE-QC2 agent ? last post 2026-12-24 16:44 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 16:44 DIED
- QC-REBUILD-3 agent ? last post 2026-12-24 16:43 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 16:40 ALERT
- M11-SVC-HI agent ? last post 2026-12-24 16:38 DIED
- SIGN-HEAD agent ? last post 2026-12-24 16:38 DIED
- S81-DIE-KIT agent ? last post 2026-12-24 16:38 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-24 16:36 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 16:32 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-24 16:30 STATE
- SIGN-KV2 agent ? last post 2026-12-24 16:30 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 16:26 STATUS
- UNCOUNTED-SIGNED agent ? last post 2026-12-24 16:25 NEEDS-ACTION
- CBC-RULES-1119 agent ? last post 2026-12-24 16:17 HOURLY
- HEAD-START-SOLVE agent ? last post 2026-12-24 16:10 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 16:08 DIED
- svc_lo_helper_rows agent ? last post 2026-12-24 16:04 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 16:03 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 16:03 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 16:03 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 15:58 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 15:44 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 15:43 DIED
- ROWFACTORY agent ? last post 2026-12-24 15:21 DIED
- VIEW-CANARY agent ? last post 2026-12-24 15:17 ALERT
- QCCHECK agent ? last post 2026-12-24 15:08 DIED
- DIE-KV agent ? last post 2026-12-24 15:07 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 15:02 DIED
- QC-REBUILD agent ? last post 2026-12-24 14:35 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 14:31 DIED
- HEAD-REBUILD agent ? last post 2026-12-24 14:18 DIED
- QC-TRIM-4 agent ? last post 2026-12-24 14:17 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 17:15 PST)
count_hourly (row 2026-12-24 16:01): signed any plan 653 | current plan 501 | deferred re-sign 22 (kv 3, qc 13, s81 6) | retired-plan 130 (head 1, kv 23, qc 75, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 1, types 7) · by owner: S81-INT-R3 8
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.4h) · owner S81-INT-R3
- [ ] STALE.KV 59 (cores 3, types 56) · by owner: OPUS-FIX-KV-PV-R7 17, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 15, unowned 3, OPUS-FIX-KV-HUB-R6 2, FAM-KV-IOPC-R4 2, KIT-WAVE-1 1, KV-CORES 1, KV-AREA 1, FAM-KV-HROOT-R1 1, KV-ALLFIX 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1096.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (331.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (330h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (301.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (191.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3740 commits / missing none
- TOOLS-LAG qwen_kvsys 3740 commits / missing none
- TOOLS-LAG s81 3740 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 17:05 | tolera L136.45/112 units0 free148G | loved- L117.43/96 units34 free294G | outgoi L109.90/96 units26 free202G | renewe L126.63/96 units22 free336G | civil- L139.43/96 units37 free380G | mighty L146.59/96 units35 free211G | exact- L58.92/96 units16 free180G | helped L140.14/112 units36 free176G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    17:15:25 up 61 days, 12:55, 232 users,  load average: 139.19, 134.51, 141.36

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 144 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 148 GB (avail 326, reserve 23.7, fresh 0, peak 106) load 112/96 run 31 threads 414/96 root 62% scratch 273 GB
    epyc8 admits 99 GB (avail 228, reserve 0, fresh 0, peak 338.9) load 100/96 waiters 2:101 GB oldest 0.1 h run 29 threads 378/96 root 72% scratch 188 GB
    epyc9 admits 118 GB (avail 256, reserve 0, fresh 0, peak 147.4) load 103/96 run 23 threads 274/96 root 66% scratch 328 GB
    epyc10 admits 51 GB (avail 153, reserve 0, fresh 0, peak 226.4) load 133/96 waiters 8:182 GB oldest 0.1 h run 35 threads 677/96 root 65% scratch 372 GB
    epyc13 admits 0 GB (avail 353, reserve 68.5, fresh 0, peak 99.5) load 143/96 run 35 threads 621/96 root 60% scratch 204 GB
    epyc14 admits 233 GB (avail 434, reserve 0, fresh 0, peak 171.5) load 56/96 waiters 1:100 GB oldest 0.0 h run 20 threads 824/96 root 66% scratch 163 GB
    intel3 admits 47 GB (avail 147, reserve 0, fresh 0, peak 144.1) load 148/112 run 39 threads 1017/112 root 69% scratch 168 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 17:13:40 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 17:13:43 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 17:14:16 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 17:14:16 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-24 17:14:46 PST AUTOPILOT: KIT-WAVE RETRY-HOST s81/svc_lo_dsdv_svc_rs__t4: the last attempt was killed on intel3; gen host epyc8 -> epyc7 (most free memory)
    2026-12-24 17:15:21 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc7: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 16:31 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3413986-1798156826 on outgoing-giraffe: rc=2 after 1846 s, ended 00:31:07, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/kitk3/bindk3.log, cmd: --mem 48 --threads 4 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3 --hosts epyc8 -- bash /tmp/qi5_bind_innerk3.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kitk3/bindk3.log: bind: pla
- 2026-12-24 16:31 PST SMELL [SMELL-WATCH -> KV-TIME-SIGN; cc COORD] 1 kit-class(es): kv3_hub_Ei route [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 16:32 PST DIED [DIE-HEAD-PIPE] ot-run otrun-renewed-glider-496441 on renewed-glider: rc=78 after 5 s, ended 00:32:05, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_deck/p2.log, cmd: --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_deck --hosts epyc9 -- bash /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-24 16:32 PST DIED [DIE-HEAD-PIPE] ot-run otrun-renewed-glider-496443 on renewed-glider: rc=78 after 5 s, ended 00:32:05, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_deck/p3.log, cmd: --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_deck --hosts epyc9 -- bash /srv/opentallas-scratch2/claud | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-24 16:32 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 2 kit-class(es): kcl run [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet | m deck_pin [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. E
- 2026-12-24 16:33 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1656): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 16:33 PST DIED [S81-DIE-KIT] ot-run otrun-loved-redfish-480709 on loved-redfish: rc=78 after 6 s, ended 00:33:25, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry9a.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch
- 2026-12-24 16:33 PST SMELL [SMELL-WATCH -> QC-REBUILD-2; cc COORD] 1 kit-class(es): cbn_q00__cldbcda913 4_1_cts [CTS] epyc13: post-CTS hold -259 ps (< -50); render epyc13:/srv/opentallas-scratch2/claude/private/QC-REBUILD-2/cbn_q00_orig/gen/cbn_q00__cldbcda913/smell_review/4_1_cts-1224-1630PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep runn
- 2026-12-24 16:33 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): route_binding.f1deb7b404dc352a.check check [SILENT] intel2: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 16:34 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): 6_final.odb check [SILENT] epyc13: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 16:34 PST FLEET-FIX [FLEET-FIX -> COORD] 00:34Z epyc9 scratch2 free 346.1 GB (+10.3 GB/h since watch start); epyc8 scratch2 free 210 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 16:35 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t5 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/e14t5/gen/svc_hi_dsdv_svc_rs__t5/vis_review/place-gp-1224-1630PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-24 16:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 208 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'NO-DATA': 37, 'YOUNG': 150, 'KEEP': 5, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000] 
- 2026-12-24 16:36 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-3137581-1798151638 on tolerant-swine: rc=1 after 7358 s, ended 16:36:32, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_su_l0__cl1a1c1f8f-779aec274dbf/run.log, cmd: --mem 40 --threads 8 --hosts intel2 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slw_su_l0__cl1a1c1f8f-779aec274dbf -- env OT_DRC_TR | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-24 16:37 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-517496-1798151385 on outgoing-giraffe: rc=137 after 7653 s, ended 00:37:10, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-rst/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl42-rst --mem 40 --threads 8 -- docker run --rm --network none --mem | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: elapsed t
- 2026-12-24 16:38 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-2736756-1798155489 on loved-redfish: rc=1 after 3624 s, ended 00:38:14, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry8b.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=no cause line | evidence=./dry8b.log: AN.require(rep) 
- 2026-12-24 16:38 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-659744-1798159087 on loved-redfish: rc=3 after 22 s, ended 00:38:22, log /srv/opentallas-scratch2/claude/SIGN-HEAD/heRB/rb.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/heRB/b --mem 60 --threads 8 -- python3 -I /srv/opentallas-scratch2/claude/rt/9 | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 3bc2808210f1 re-check needs 44 GB: the i
- 2026-12-24 16:38 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-506910-1798120808 on ubuntu: rc=3 after 38343 s, ended 16:38:58, log none, cmd: --mem 92 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t5_att -- env OT_RECHECK_MEM_ | class=CHECKER-RC cause=./stage1/die_bays/check.log: DIE_BAYS_CHECK PASS rule relaxed bays 436 spots NOT-APPLICABLE (no list) expected (fin
- 2026-12-24 16:39 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-264299-1798153292 on tolerant-swine: rc=1 after 5892 s, ended 16:39:38 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t12/D/so.out, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/s2/ot_s81sl_leaf__t12/D --mem 48 --threads 8 -- env OT_AUTO_EXPORT=0 OT_L | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -
- 2026-12-24 16:40 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays dd9cb2f5eddd: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 16:40 PST DIED [QC-IDLE-5] ot-run otrun-outgoing-giraffe-303281 on outgoing-giraffe: rc=78 after 4 s, ended 00:40:54, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/retap/dump.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/retap --mem 24 --threads 4 -- python3 -I tools/die_plan/sink_b | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scrat
- 2026-12-24 16:42 PST DIED [QC-IDLE-5] ot-run otrun-outgoing-giraffe-343595 on outgoing-giraffe: rc=78 after 7 s, ended 00:42:38, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/retap/dump.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/retap --mem 24 --threads 4 -- python3 -I /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-24 16:42 PST DIED [DIE-QC2] ot-run oth-ubuntu-2476452-1798158694 on civil-redfish: rc=143 after 691 s, ended 00:42:58, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4a_m_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 16:43 PST DIED [QC-REBUILD-3] ot-run oth-ubuntu-1520982-1798145118 on outgoing-giraffe: rc=6 after 14244 s, ended 00:42:40 env=wave+13, log /home/ubuntu/coord/autopilot/private_specs/QC-REBUILD-3/qwen_compute_cbf_q01_s2_1224131743/chain_a1.live.log, cmd: --mem 48 --threads 16 --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/q01k2/gen/cbf_q01_s2 --stage /srv/opentallas-scratch2/claude/QC-REB | class=CAN
- 2026-12-24 16:44 PST DIED [QC-IDLE-5] ot-run otrun-outgoing-giraffe-380103 on outgoing-giraffe: rc=78 after 6 s, ended 00:44:23, log /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/retap/dump.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/coll_core_ring3/retap --mem 24 --threads 4 -- bash -c cd /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-24 16:44 PST DIED [DIE-QC2] ot-run oth-ubuntu-2819712-1798159399 on civil-redfish: rc=143 after 87 s, ended 00:44:39, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4a_n_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 16:44 PST DIED [DIE-QC2] ot-run oth-ubuntu-362018-1798159406 on outgoing-giraffe: rc=143 after 85 s, ended 00:44:45, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/s4b_n_bind_out.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4r -- env OT_REPO_ROOT=/srv/opentallas-scratch2/c | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-24 16:45 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 00:45Z: MemAvailable 230 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 16:46 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpcnfs3o_v check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 16:46 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): 6_final.odb check_gaps [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 16:47 PST DIED [COLUMNS-STAGE2] ot-run otrun-mighty-parakeet-117113 on mighty-parakeet: rc=78 after 6 s, ended 00:47:42, log /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/retime/col_h9_r0_p6__t1__pv9da72aa7/so_out/ot-run.log, cmd: --mem 48 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/COLUMNS-STAGE2/retime/col_h9_r0_p6__t1__pv9da72aa7/s | class=NOT-RUN cause=NOT-RUN SETU
- 2026-12-24 16:47 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 checkpoint render(s) started: 2854386 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grt/ot_s81sl_leaf__t15/vis_review/grt-1224-1645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centra
- 2026-12-24 16:48 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3115206-1798156149 on loved-redfish: rc=1 after 3550 s, ended 00:48:08, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbf_q00__cl870de686/so/so.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_so/cbf_q00__cl870de686/so --mem 40 --threads 8 -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - 
- 2026-12-24 16:48 PST RENDER [SMELL-WATCH -> TOOLFIX-packproof; cc COORD] 1 checkpoint render(s) started: kit PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/TOOLFIX-packproof/C/kit/vis_review/place-gp-1224-1645PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central q
- 2026-12-24 16:50 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 00:50Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 16:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 16:52 PST: 207 running jobs, PROGRESSING 191, PLATEAU 4, SLOW 5, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 16:52 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current dd9cb2f5eddd != hub 3fdc390af789. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 16:53 PST DIED [RS-T6-ROWS] ot-run oth-ubuntu-1440148-1798160002 on civil-redfish: rc=10 after 22 s, ended 00:53:41, log /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/place14.log, cmd: --mem 44 --threads 8 --hosts epyc14 --strict-host --dir /srv/opentallas-scratch2/claude/RS-T6-ROWS/b/kit_t6_rs_r15bsg -- bash /srv/opentalla | class=PREFLIGHT-FAIL cause=- macro_pin_track: u_bound.u_u_rsv_u_u_pbuf_mem.g_m[0
- 2026-12-24 16:55 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1003645-1798159708 on renewed-glider: rc=3 after 413 s, ended 00:55:16, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/so5/out50/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/so5/out50 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ot-run.log: 
- 2026-12-24 16:55 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1202219-1798160095 on renewed-glider: rc=1 after 31 s, ended 00:55:20, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dump/ot_s81sl_leaf__t42/obs2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dump/ot_s81sl_leaf__t42 --mem 24 --threads 2 -- sudo docker run --rm --net | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./obs2.log: 
- 2026-12-24 16:55 PST FLEET-FIX [FLEET-FIX -> COORD] 00:55Z epyc9 scratch2 free 335.5 GB (+9.8 GB/h since watch start); epyc8 scratch2 free 207 GB; epyc9 root 153 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 16:59 PST ALERT [FLEET-OPS-R -> COORD] lane quota: SIGN-QC-SLE on epyc14 wrote 43 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-24 17:01 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 4 kit-class(es): rg regrid3 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | rg regrid3 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | chk check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet | rg regrid3 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the vi
- 2026-12-24 17:01 PST SMELL [SMELL-WATCH -> SIGN-QC-SLE; cc COORD] 1 kit-class(es): kit sta [SILENT] epyc13: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 17:02 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N 3_3_place_gp [PLACE] epyc9: timing-driven repair looping: 10 timing-driven passes (> 8); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224160018/gen/hd_lep0N/smell_review/3_3_place
- 2026-12-24 17:03 PST PLATEAU-REPAIR [SMELL-WATCH -> QC-PIPE-RTL, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: glue intel2 oth-ubuntu-1479017-1798128807: DRT plateau at 4 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-24 17:03 PST RENDER [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 2 checkpoint render(s) started: kv3_pv_v7e PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/c5_v7e_v23x/gen/kv3_pv_v7e/vis_review/place-gp-1224-1700PST | kv3_pv_v3e PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3e_sp/c5_v3e_sp/gen/kv3_pv_v3e/vis_review/place-gp-1224-17
- 2026-12-24 17:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3376171-1798149575 on loved-redfish: rc=137 after 11702 s, ended 01:04:15 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/place.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7e_pv_1224/c5_v7e_v23x/gen/kv3_pv_v7e --hosts localhost --stage /s | class=OOM cause=ot-run: BLOCKED 10 min: --disk
- 2026-12-24 17:04 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L14/t9ext_c/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1224-1700PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-24 17:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2365964-1798154868 on loved-redfish: rc=137 after 5801 s, ended 01:04:18 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_pv_1224/place.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v5eW_pv_1224/c5_v5e_v5eW/gen/kv3_pv_v5e --hosts localhost --stage / | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-24 17:04 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3060174-1798156044 on loved-redfish: rc=137 after 5244 s, ended 01:04:27 env=wave+9, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/place.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v7A_pv_1224/c5_v7_v7A/gen/kv3_pv_v7 --hosts epyc7 --stage /srv/open | class=OOM cause=ot-run: BLOCKED 10 min: --disk 
- 2026-12-24 17:05 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1685): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 17:07 PST DIED [private] ot-run oth-ubuntu-3612317-1798157018 on loved-redfish: rc=1 after 3811 s, ended 01:07:02, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q00__cld7bf7197_stepAtest_DO_NOT_COUNT/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q00__cld7bf7197_stepAtest_DO_NO | class=DESIGN-FAIL caus
- 2026-12-24 17:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 17:07 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current dd9cb2f5eddd != hub 3fdc390af789
- 2026-12-24 17:08 PST DIED [private] ot-run oth-ubuntu-1747680-1798157147 on civil-redfish: rc=1 after 3781 s, ended 01:08:43, log /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q01__cld9ff4c40_stepA_DO_NOT_COUNT/submit.out, cmd: --hosts civil-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/SIGN-QC-QFD-OWN/NKLIST/cbn_q01__cld9ff4c40_stepA_DO_NOT_CO | class=DESIGN-FAIL cause=OT
- 2026-12-24 17:12 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-369628-1798159432 on outgoing-giraffe: rc=1 after 2318 s, ended 01:12:23, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_t1band/wchk/ot.log, cmd: --mem 16 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_t1band/wchk -- bash /srv/opentallas-scratch | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./ot.log: ot-run: B
- 2026-12-24 17:12 PST DIED [TOOLFIX-reach] ot-run oth-ubuntu-449292-1798159651 on outgoing-giraffe: rc=1 after 5188 s, ended 01:12:31, log /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc/cmp.log, cmd: --mem 90 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/TOOLFIX-reach/qc -- bash /srv/opentallas-scratch2/claude/TOOLFIX-re | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./cmp.log: KIT_PREFLIGHT: 1 failur
- 2026-12-24 17:12 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-3886930-1798156470 on renewed-glider: rc=1 after 4697 s, ended 01:12:40, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/bind_t7w/bind.log, cmd: --mem 64 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L9/bind_t7w -- sg ubuntu -c env PYTHO | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT dsdv_sli
- 2026-12-24 17:14 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-438171-1798154318 on civil-redfish: rc=137 after 6956 s, ended 01:14:31, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_hc3_pv39_bb62_clk_t97c/r1/route.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_hc3_pv39_bb62_clk_t97c --mem 48 --threads 8 -- docker run --rm --netwo | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: 

