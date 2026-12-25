# COORD snapshot 2026-12-25 00:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 404d7b2f8425

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 18 live
- OT-TOOLS-SYNC agent ? last post 2026-12-25 00:44 ALERT
- private agent ? last post 2026-12-25 00:43 DIED
- S81-LEAF agent ? last post 2026-12-25 00:41 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- SVC-LO-C agent ? last post 2026-12-25 00:37 DIED
- SMELL-WATCH agent ? last post 2026-12-25 00:36 SMELL
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 00:36 STATUS
- KV-HGI-WIDE agent ? last post 2026-12-25 00:35 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- FLEET-FIX agent ? last post 2026-12-25 00:27 KEEP-SWEEP
- MERGE-QUEUE agent ? last post 2026-12-25 00:23 STATE
- SVC-LO-B agent ? last post 2026-12-25 00:22 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 00:17 HOURLY
- KV-PC-ROWS agent ? last post 2026-12-25 00:13 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 00:07 STATE
- KV-HUBS agent ? last post 2026-12-25 00:06 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 00:45 PST)
count_hourly (row 2026-12-25 00:31): signed any plan 659 | current plan 502 | deferred re-sign 22 (kv 4, qc 12, s81 6) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 66 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (338.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.9h) · owner S81-INT-R3
- [ ] STALE.KV 61 (cores 2, types 59) · by owner: OPUS-FIX-KV-PV-R7 20, OPUS-FIX-KV-HGI-R6 15, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, KV-CORES 1, KV-AREA 1, OPUS-FIX-KV-HUB-R6 1, KIT-WAVE-1 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.9h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (337.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (309h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KIT-WAVE-1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (198.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3912 commits / missing none
- TOOLS-LAG qwen_kvsys 3912 commits / missing none
- TOOLS-LAG s81 3912 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 00:05 | tolera L210.94/112 units0 free109G | loved- L118.25/96 units34 free113G | outgoi L186.54/96 units33 free110G | renewe L178.57/96 units40 free171G | civil- L139.07/96 units23 free105G | mighty L180.06/96 units25 free69G | exact- L151.91/96 units37 free101G | helped L190.32/112 units39 free82G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    00:45:32 up 61 days, 20:25, 287 users,  load average: 276.03, 295.91, 308.07

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 91 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 18 GB (avail 459, reserve 357, fresh 0, peak 35.8) load 181/96 waiters 6:424 GB oldest 0.1 h run 41 threads 396/96 root 69% scratch 362 GB
    epyc8 admits 81 GB (avail 199, reserve 0, fresh 0, peak 417) load 191/96 waiters 3:113 GB oldest 0.1 h run 42 threads 428/96 root 73% scratch 140 GB
    epyc9 admits 189 GB (avail 365, reserve 0, fresh 0, peak 400.1) load 137/96 waiters 3:271 GB oldest 0.1 h run 39 threads 388/96 root 67% scratch 114 GB DRAINING
    epyc10 admits 241 GB (avail 400, reserve 0, fresh 0, peak 121.9) load 55/96 run 24 threads 263/96 root 65% scratch 169 GB
    epyc13 REFUSED (scratch disk /srv/opentallas-scratch has 48 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_F
    epyc14 admits 207 GB (avail 393, reserve 0, fresh 0, peak 401.9) load 193/96 waiters 3:112 GB oldest 0.0 h run 53 threads 382/96 root 67% scratch 214 GB
    intel3 admits 501 GB (avail 566, reserve 0, fresh 0, peak 404.9) load 138/112 run 16 threads 703/112 root 70% scratch 78 GB DRAINING (78 of 90 GB, new job dirs 
    next 16-thread 32 GB job -> epyc10
    ot-run status: BLOCKED 41 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__cl99efd374__pv1619ecc6: 00:45 --disk 40 GB; no refusal
    ot-run status: BLOCKED 36 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv36da905c: 00:40 --disk 40 GB; no refusal 
    ot-run status: BLOCKED 23 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r1__t1__cl49d7a23e__pv58f6356d: 00:43 --disk 12 GB; no refusal 
    ot-run status: BLOCKED 22 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf731e6ec: 00:43 --disk 12 GB; no refusal on the ot

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 00:43:11 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 3 famil(ies), 3 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 5 would-b
    2026-12-25 00:43:11 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-25 00:43:11 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-25 00:43:44 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 
    2026-12-25 00:43:57 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S
    2026-12-25 00:43:58 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t8: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 23:49 PST DIED [private] ot-run oth-ubuntu-3561881-1798184802 on outgoing-giraffe: rc=2 after 200 s, ended 07:49:55, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/sub_f1316359.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/j_f1316359 --mem 72  | class=NO-PATTERN cause=ot-run: io pressure fu
- 2026-12-24 23:51 PST DIED [C1X-B] ot-run oth-ubuntu-3725115-1798185054 on outgoing-giraffe: rc=1 after 31 s, ended 07:51:20, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9c.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecting value:
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-3223848-1798185068 on renewed-glider: rc=1 after 9 s, ended 07:51:12, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try -- env PYTHONDONTWRITEBYTE | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root /sr
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-2333678-1798183113 on renewed-glider: rc=1 after 1966 s, ended 07:51:13, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_s1h.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash sbind3.sh /srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sysc_s1h.run.log: bind: plan_gate_p
- 2026-12-24 23:52 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_LP__t2-3500810  MB-upper;
- 2026-12-24 23:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 23:52 PST: 232 running jobs, PROGRESSING 224, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 23:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749. Any live fix must l
- 2026-12-24 23:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749
- 2026-12-24 23:55 PST DIED [PVSO] ot-run oth-ubuntu-3858017-1798185260 on outgoing-giraffe: rc=1 after 48 s, ended 07:55:01, log /srv/opentallas-scratch2/claude/PVSO/t2_rs/den/cuts.log, cmd: --mem 24 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/PVSO/t2_rs/den -- docker run --rm --network none --me | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cuts.log: AttributeError: module 'odb' h
- 2026-12-24 23:55 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1933): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 23:59 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_phy_bridge__eng: PASS: extracted TT setup 148.36 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 151.06, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -160.4, "internal_hold_ends": 1770, "port_hold_ends_parent": 1204, "passed": false} | final {"tt_wns_ps": 148.36, "setup_ends_below_gat
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1976950 on tolerant-swine: rc=78 after 4 s, ended 23:59:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t68.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1984062 on tolerant-swine: rc=78 after 4 s, ended 23:59:48, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t13.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-25 00:00 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-3363748-1798185304 on renewed-glider: rc=1 after 306 s, ended 08:00:04, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen2.log, cmd: --hosts epyc9 --strict-host --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen2 -- env PYTHONDONTWRITEBYTECOD | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root 
- 2026-12-25 00:01 PST SMELL [SMELL-WATCH -> QC-PIPE-RTL; cc COORD] 1 kit-class(es): glue s2close.queue [SILENT] epyc13: log silent 1.0 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 68 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-o
- 2026-12-25 00:01 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-3523257 on renewed-glider: rc=78 after 6 s, ended 08:01:13, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3 -- bash -c OT_PLAN_ROOT=/srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-s
- 2026-12-25 00:01 PST DIED [SVC-LO-C] ot-run oth-ubuntu-2687129-1798183545 on loved-redfish: rc=1 after 2174 s, ended 08:01:51, log /srv/opentallas-scratch2/claude/SVC-LO-C/rsw/bind3/bind.log, cmd: --mem 54 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-C/rsw/bind3 -- sg ubuntu -c env PYTHONDONTWRIT | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log: EMIT svc_lo_dsdv_svc_rs_w__t
- 2026-12-25 00:03 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3560518-1798185759 on renewed-glider: rc=1 after 54 s, ended 08:03:26, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br3 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain.log: StopIteration; job log tail
- 2026-12-25 00:06 PST DIED [KV-HUBS] ot-run oth-ubuntu-3657106-1798185983 on renewed-glider: rc=1 after 18 s, ended 08:06:34, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen3.log, cmd: --hosts epyc9 --strict-host --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen3 -- env PYTHONDONTWRITEBYTECOD | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: run_mu833.sh img_ne
- 2026-12-25 00:07 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2674655-1798185608 on civil-redfish: rc=127 after 433 s, ended 08:07:16, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t3_a2.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- bash /srv/opentallas-scratch2/clau | class=SETUP cause=OT-RUN-EVIDENCE ./t3_a2.log: /srv/opentallas-scratch2/claude/S
- 2026-12-25 00:07 PST DIED [C1X-B] ot-run oth-ubuntu-3897944-1798185312 on outgoing-giraffe: rc=1 after 743 s, ended 08:07:29, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9d.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=STAMP FAIL validate | evidence=./stamp_c1xb9d/va
- 2026-12-25 00:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 00:09 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 2d7f359551e3 != hub 872ea253745a. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 00:09 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749
- 2026-12-25 00:10 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2346851-1798185105 on civil-redfish: rc=1 after 1147 s, ended 08:10:46, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/stamp_t5_s5.log, cmd: --mem 30 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5 -- bash /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=LANDING-ROW-SYNC selected 1 stale 1 errors 0 | evidenc
- 2026-12-25 00:13 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3630949-1798185922 on renewed-glider: rc=4 after 461 s, ended 08:12:56, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4/chain.log, cmd: --mem 24 --threads 2 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br4 -- bash /srv/opentallas-scratch2/claude/PHY-BRIDG | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./chain.log: FileNotFoundErr
- 2026-12-25 00:13 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-3455957-1798184453 on loved-redfish: rc=1 after 1936 s, ended 08:13:02, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/p1c.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree -- bash /srv/opentallas-scratch2/claude/KV-PC-ROWS/chain.sh PCR | class=DESIGN-FAIL cause=BIND_RC 1
- 2026-12-25 00:16 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpyr29w7nu check [SILENT] epyc14: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:16 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 08:16Z: MemAvailable 533 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 00:17 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): out check [SILENT] epyc9: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 00:17 PST SMELL [SMELL-WATCH -> KV-SIGN; cc COORD] 1 kit-class(es): dt check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:18 PST DIED [S81-LEAF] ot-run otrun-outgoing-giraffe-448422 on outgoing-giraffe: rc=78 after 6 s, ended 08:18:32, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls --mem 12 --threads 8 -- python3 /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls/o
- 2026-12-25 00:20 PST RENDER [SMELL-WATCH -> SIGN-S81-1222; cc COORD] 1 checkpoint render(s) started: serdes__t1 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/SIGN-S81-1222/rebuild/serdes__t1__clfe1f0815/gen/serdes__t1__clfe1f0815/vis_review/place-gp-1225-0015PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus
- 2026-12-25 00:22 PST DIED [SVC-LO-B] ot-run otrun-civil-redfish-3626938 on civil-redfish: rc=78 after 4 s, ended 08:22:31, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/stj_t5_t24.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5 -- bash /srv/opentallas-scratch2/claude/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-12-25 00:23 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 2d7f359551e3 != hub 872ea253745a
- 2026-12-25 00:23 PST DIED [private] ot-run otrun-loved-redfish-1112306 on loved-redfish: rc=78 after 9 s, ended 08:23:46, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/open
- 2026-12-25 00:25 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6967 min, rt/current ea4eeb1262a3: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 00:27 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1946): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-25 00:30 PST DIED [private] ot-run oth-ubuntu-1199552-1798187138 on loved-redfish: rc=4 after 267 s, ended 08:29:56, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:32 PST SMELL [SMELL-WATCH -> KV-BRIDGE-PC; cc COORD] 1 kit-class(es): kwb_pc_ES_3__2 4_1_cts [CTS] epyc7: post-CTS hold -96 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/kwb_pc_ES_3__2/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 00:33 PST DIED [private] ot-run oth-ubuntu-1423848-1798187440 on loved-redfish: rc=4 after 150 s, ended 08:33:02, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:33 PST DIED [KV-HG] ot-run oth-ubuntu-2841328-1798184256 on renewed-glider: rc=1 after 3355 s, ended 08:33:24, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_io_ft_v1.r2.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HG/bind -- bash hgbind.sh /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kv3_io_ft_v1.r2.run.log: bind: p
- 2026-12-25 00:33 PST SMELL [SMELL-WATCH -> PVSO; cc COORD] 1 kit-class(es): t2_rs truth [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 00:34 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2207004-1798172405 on outgoing-giraffe: rc=1 after 15240 s, ended 08:34:01, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/localfix/kv3_pv_v1/base.drc.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/localfix/kv3_pv_v1 --mem 64 --threads 8 -- env OT_LANE=KV-PV-REBUILD OT_DR | class=TOOL-TRACEBACK cause=no cause line | evidence
- 2026-12-25 00:34 PST DIED [KV-HG] ot-run oth-ubuntu-2840563-1798184255 on renewed-glider: rc=1 after 3422 s, ended 08:34:30, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_io_ft.r2.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HG/bind -- bash hgbind.sh /srv/opentallas-scratch2 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kv3_io_ft.r2.run.log: bind: plan_ga
- 2026-12-25 00:35 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1568379-1798187628 on loved-redfish: rc=1 after 79 s, ended 08:34:57, log /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/swap_dry2.log, cmd: --mem 60 --threads 8 --hosts epyc7 -- bash /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/swap_blocks.sh kit_dry2 in/plan.json ../gate/tal | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log: 17981876
- 2026-12-25 00:35 PST DIED [KV-HGI-WIDE] ot-run otrun-mighty-parakeet-2945520 on mighty-parakeet: rc=78 after 5 s, ended 08:35:44, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/tapsolve/pcbatch.log, cmd: --hosts epyc13 --strict-host --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/tapsolve -- bash -c bash pcbatch.sh < li | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scratch disk 
- 2026-12-25 00:35 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 00:36 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 00:36 PST DIED [private] ot-run oth-ubuntu-1580300-1798187644 on loved-redfish: rc=4 after 154 s, ended 08:36:22, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:36 PST SMELL [SMELL-WATCH -> QC-KRUN-2; cc COORD] 2 kit-class(es): pack shorts [SILENT] intel2: log silent 1.4 h (> 1 h); render no-odb-yet | lefs shorts [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h ru
- 2026-12-25 00:36 PST DIED [private] ot-run otrun-outgoing-giraffe-1072826 on outgoing-giraffe: rc=78 after 4 s, ended 08:36:46, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5fe/submit.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5fe/j --mem 44 --threads 8 --max-wait 14400  | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claud
- 2026-12-25 00:37 PST DIED [SVC-LO-C] ot-run oth-ubuntu-591042-1798187823 on renewed-glider: rc=1 after 14 s, ended 08:37:10, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/tree_eng/t.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/tree_eng --mem 12 --threads 2 -- docker run --rm --network none --user 100 | class=TOOL-TRACEBACK cause=Error: t.tcl, 13 Invalid method. Must be one of: con
- 2026-12-25 00:39 PST DIED [KV-TIME-SIGN] ot-run oth-ubuntu-770002-1798165617 on ubuntu: rc=3 after 22359 s, ended 00:39:32, log /srv/opentallas-scratch2/claude/KV-TIME-SIGN/logs/close_hroot2.log, cmd: --mem 100 --threads 16 --hosts intel3 --dir /srv/opentallas-scratch2/claude/KV-TIME-SIGN -- bash /srv/opentallas-scratch2/claude/KV-TIME-SIG | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./units/kv3_hroot/close_022702.log
- 2026-12-25 00:40 PST DIED [S81-LEAF] ot-run oth-ubuntu-665020-1798187061 on outgoing-giraffe: rc=1 after 948 s, ended 08:40:01, log none, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/ls --mem 10 --threads 4 -- bash -c cd /srv/opentallas-scrat | class=NO-LOG cause=rc 1 after 948 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./s/BASE.log
- 2026-12-25 00:41 PST DIED [private] ot-run oth-ubuntu-1815407-1798187901 on loved-redfish: rc=4 after 168 s, ended 08:41:02, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/nk_r5/P1/j --mem 44 --threads 24 --max-wait 7200 | class=NO-PATTERN cause=CHAIN_END
- 2026-12-25 00:41 PST DIED [S81-LEAF] ot-run oth-ubuntu-4164258-1798187753 on civil-redfish: rc=2 after 349 s, ended 08:41:38 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grtc/regrt_ot_s81sl_leaf__t30.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/grtc/ot_s81sl_leaf__t30 --stage /srv/opentallas-scratch2/claude/S81 | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt
- 2026-12-25 00:43 PST DIED [private] ot-run oth-ubuntu-808638-1798182672 on mighty-parakeet: rc=1 after 5551 s, ended 08:43:39, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue_vt3/submit.out, cmd: --hosts epyc13 --strict-host --max-wait 21600 --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue_vt3 --mem 84 --threads 8 -- bash  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | e
- 2026-12-25 00:44 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays f9e6f537a417: RuntimeError: /srv/opentallas-scratch2/claude/rt: 98 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)

