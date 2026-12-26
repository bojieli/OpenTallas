# COORD snapshot 2026-12-25 19:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d20fd530f36b

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 31 live
- QC-REBUILD-A agent ? last post 2026-12-25 19:14 DIED
- hub-coord agent ? last post 2026-12-25 19:12 DIED
- S81-SLICE agent ? last post 2026-12-25 19:11 DIED
- C3X-LEPE agent ? last post 2026-12-25 19:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 19:07 STATE
- S81-LEAF-LIBS agent ? last post 2026-12-25 19:07 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 19:06 STATUS
- PVSO agent ? last post 2026-12-25 19:06 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 19:05 DIED
- SVC-RTL agent ? last post 2026-12-25 19:05 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 19:04 DIED
- FLEET-FIX agent ? last post 2026-12-25 19:01 FLEET-FIX
- SMELL-WATCH agent ? last post 2026-12-25 19:00 RENDER
- AUTO-CLEAN agent ? last post 2026-12-25 19:00 ALERT
- HEAD-REBUILD agent ? last post 2026-12-25 18:56 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 18:55 DIED
- S81-LEAF agent ? last post 2026-12-25 18:55 DIED
- S81-LEAF-REBUILD agent ? last post 2026-12-25 18:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 18:52 STATE
- QC-REBUILD-B agent ? last post 2026-12-25 18:51 DIED
- SVC-LO-A agent ? last post 2026-12-25 18:50 DIED
- WS-DISK agent ? last post 2026-12-25 18:49 FLEET-FIX
- S81-LEAF-SIGN agent ? last post 2026-12-25 18:46 DIED
- SVC-LO-B agent ? last post 2026-12-25 18:45 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 18:45 STATE
- KV-PV-REBUILD agent ? last post 2026-12-25 18:42 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-25 18:38 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 18:34 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 18:17 HOURLY
- VIEW-CANARY agent ? last post 2026-12-25 18:17 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-25 17:05 ALERT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 19:15 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 151 (col_h10_r1__t1__cl95b37463__pv0713a75a, +150) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 305 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 224 (cores 0, types 224) · by owner: S81-INT-R3 224
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (357.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (357.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (357.4h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv1619ecc6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p1__t1__pv697f40c9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pvec137455 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv35382794 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvb22875c0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc93af856 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvebe696ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r1__t1__clf32cde8d__pvee46d7b8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv982ec12c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9a22736e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3f647ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type gunit__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t27 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner S81-INT-R3
- [ ] STALE.QC 8 (cores 1, types 7) · by owner: QC-PUB 3, QC-PLAN 2, UNCOUNTED-SIGNED 2, QC-R3-SCCLK 1
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner QC-PUB
  - type cbx_q10__cl89936551 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner QC-PUB
  - type cbx_q10__cl94a12200_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (6.8h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 79 (cores 1, types 78) · by owner: OPUS-FIX-KV-PV-R7 27, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1122.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (357.4h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (357.4h) · owner KIT-WAVE-1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (356h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (327.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (217.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4451 commits / missing none
- TOOLS-LAG qwen_kvsys 4451 commits / missing none
- TOOLS-LAG s81 4451 commits / missing none
- TOOLS-LAG s81_head 20 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 19:05 | tolera L21.67/112 units0 free126G | loved- L65.93/96 units8 free83G | outgoi L63.00/96 units15 free92G | renewe L108.38/96 units19 free162G | civil- L61.96/96 units23 free137G | mighty L177.02/96 units32 free144G | exact- L73.44/96 units35 free170G | helped L141.10/112 units21 free120G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  406G   39G  92% /
    19:15:21 up 62 days, 14:55, 205 users,  load average: 46.78, 39.77, 33.55

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 121 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 197 GB (avail 395, reserve 110.9, fresh 0, peak 38.1) load 115/96 run 10 threads 157/96 root 80% scratch 75 GB DRAINING (75 of 150 GB, new job dirs
    epyc8 admits 281 GB (avail 507, reserve 0, fresh 0, peak 365.1) load 80/96 run 22 threads 356/96 root 74% scratch 90 GB
    epyc9 admits 214 GB (avail 404, reserve 0, fresh 0, peak 664.7) load 271/96 waiters 2:80 GB oldest 0.0 h run 43 threads 683/96 root 79% scratch 157 GB
    epyc10 admits 297 GB (avail 452, reserve 0, fresh 0, peak 294.1) load 75/96 run 32 threads 393/96 root 65% scratch 162 GB
    epyc13 admits 213 GB (avail 373, reserve 30, fresh 0, peak 81.1) load 128/96 run 28 threads 257/96 root 74% scratch 141 GB DRAINING (141 of 150 GB, new job dirs
    epyc14 admits 306 GB (avail 471, reserve 0, fresh 0, peak 301.6) load 82/96 run 32 threads 674/96 root 71% scratch 160 GB
    intel3 admits 411 GB (avail 497, reserve 0, fresh 0, peak 241.9) load 76/112 run 24 threads 313/112 root 72% scratch 119 GB DRAINING (119 of 150 GB, new job dir
    next 16-thread 32 GB job -> epyc10

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 19:13:47 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-25 19:13:59 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc10 31 type(s): unit kw-bprobe-670e96a450-54839 started
    2026-12-25 19:13:59 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5089 (every 3, rt tools:d0262f): last measurement reused
    2026-12-25 19:14:55 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 44.0s (after 0 launch(es))
    2026-12-25 19:14:56 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 19:15:08 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 357.4 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 357.4 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 18:41 PST DIED [SVC-RTL] ot-run otrun-ubuntu-1837957 on ubuntu: rc=78 after 2 s, ended 18:41:39, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/n3t.res, cmd: --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts intel3 -- bash /dev/shm/SVC-RTL/h1/sel10.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: intel3 DRAINING (129 of 150 GB scratch f
- 2026-12-25 18:42 PST DIED [KV-PV-REBUILD] ot-run otrun-loved-redfish-3839970 on loved-redfish: rc=78 after 3 s, ended 02:41:59, log none, cmd: --mem 16 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvsrc_1225 -- bash -c PYTHONDONTWRITEBYTECODE=1 pytho | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvsrc_1225/pv_sources_k
- 2026-12-25 18:42 PST DIED [hub-coord] ot-run oth-ubuntu-1722064-1798252924 on tolerant-swine: rc=1 after 19 s, ended 18:42:20, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/near_clac.log, cmd: --mem 16 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/mem --hosts intel2 -- env OT_LANE=S81-COL docker run --rm - | class=TOOL-TRACEBACK cause=TypeError: d
- 2026-12-25 18:42 PST DIED [QC-REBUILD-B] ot-run otrun-ubuntu-1846032 on ubuntu: rc=1 after 23 s, ended 18:42:54, log none, cmd: --mem 19 --threads 6 --hosts epyc10 -- bash /srv/opentallas-scratch2/claude/private/QC-REBUILD-B-coll/t3/syn7.sh | class=NO-LOG cause=rc 1 after 23 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 18:43 PST DIED [SVC-LO-A] ot-run otrun-tolerant-swine-1816358 on tolerant-swine: rc=78 after 1 s, ended 18:43:37, log none, cmd: --hosts intel2 --strict-host --mem 12 --threads 2 --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /tmp/svcloA_o4chk.sh /srv/ope | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (130 of 140 GB scratch free); a draining host tak
- 2026-12-25 18:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 638 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 18:45 PST DIED [SVC-LO-B] ot-run oth-ubuntu-3057217-1798252996 on civil-redfish: rc=1 after 138 s, ended 02:45:31, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t2_a27.log, cmd: --mem 32 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env O=/dev/shm/SVC-LO-B/a27 BOX=1  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t2_a27.log: FileExistsError: [Errno 
- 2026-12-25 18:45 PST RENDER [SMELL-WATCH -> QC-REBUILD-B; cc COORD] 1 checkpoint render(s) started: qcrb-gl PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-REBUILD-B/suc/r2_slw_su_c__cl19bb38ef/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1225-1845PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-25 18:46 PST SMELL [SMELL-WATCH -> QC-REBUILD-B; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: slw_su_c__cl19bb38ef PLACE-GP: WNS -744.0 ps, TNS -20778, 54 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/QC-REBUILD-B/suc/r2_slw_su_c__cl19bb38ef/gen/slw_su_c__cl19bb38ef/vis_review/place-gp-1225-1845PST. Early trigger: start the structural fix now; the 
- 2026-12-25 18:46 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-3220444-1798253199 on mighty-parakeet: rc=1 after 19 s, ended 02:46:52 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/post/t15/pass2.run.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/eco/post/t15 --mem 75 --threads 16 -- bash /srv/opentallas- | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./pass2.r
- 2026-12-25 18:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 108 containers {'NO-PROGRESS': 1, 'YOUNG': 59, 'NO-DATA': 39, 'KEEP': 4, 'PROGRESS': 5}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 kvleaf-lt net [NO-PROGRESS: no new non-iteration log line for 16.7 h] REPORT-ONLY: lane-own kit (K
- 2026-12-25 18:47 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-1179304-1798253205 on tolerant-swine: rc=2 after 33 s, ended 18:47:13, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/t5.log, cmd: --mem 100 --threads 16 --disk 1 --hosts epyc9 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/clk -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=FAIL_KIT f"pass die_trial --plan-root / ot_clk inputs
- 2026-12-25 18:47 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1982): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-10219
- 2026-12-25 18:49 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T02:45:01Z. Grew most since the last run: /tmp/release-tree-plan.1826577.7471n_hj +4045MB; /tmp/academic-clock-path-1203 +2682MB; /tmp/pr2_810 +2614MB; /tmp/kvpvr_deferpr +2033MB; /tmp/kvbr +1995MB; /tmp/hgiwide_work +1913MB; /tmp/ops-1217-recovery +1911MB; /tmp/wallreview1217 +1762MB
- 2026-12-25 18:49 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-1243056-1798253320 on tolerant-swine: rc=2 after 44 s, ended 18:49:16, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/t5.log, cmd: --mem 100 --threads 16 --disk 1 --hosts epyc9 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/clk -- bash /srv/opentallas-sc | class=SETUP cause=FAIL_KIT TAP_ON_PIN ok: 0 taps of closed types on their view p
- 2026-12-25 18:50 PST DIED [SVC-LO-A] ot-run oth-ubuntu-3750917-1798253391 on mighty-parakeet: rc=1 after 34 s, ended 02:50:20, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/run_p_r16t4r/paths_t4.log, cmd: --mem 60 --threads 4 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/run_p_r16t4r  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./paths_t
- 2026-12-25 18:51 PST DIED [QC-REBUILD-B] ot-run otrun-ubuntu-1906437 on ubuntu: rc=78 after 4 s, ended 18:51:19, log none, cmd: --mem 70 --threads 16 --hosts epyc9 -- bash /dev/shm/QC-REBUILD-B-coll-sim/q.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (143 of 150 GB scratch free); a draining host takes n
- 2026-12-25 18:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 18:52 PST: 117 running jobs, PROGRESSING 112, PLATEAU 0, SLOW 1, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 18:52 PST DIED [S81-LEAF-REBUILD] ot-run otrun-loved-redfish-146924 on loved-redfish: rc=78 after 5 s, ended 02:52:50, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/geo/cm_all.log, cmd: --mem 20 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/geo -- bash /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/ope
- 2026-12-25 18:53 PST DIED [S81-LEAF-REBUILD] ot-run otrun-renewed-glider-1360647 on renewed-glider: rc=78 after 2 s, ended 02:53:00, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/geo/cm_all.log, cmd: --mem 20 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/geo -- bash /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/
- 2026-12-25 18:53 PST DIED [S81-SLICE] ot-run oth-ubuntu-3844452-1798253418 on mighty-parakeet: rc=1 after 176 s, ended 02:53:09, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smr/otrun16.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smr -- bash /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT EQUI
- 2026-12-25 18:53 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3317639-1798253249 on civil-redfish: rc=143 after 380 s, ended 02:53:46, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/b29/reh5.log, cmd: --mem 20 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/b29 -- bash /srv/opentallas-scratch2/c | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence
- 2026-12-25 18:55 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-1325487-1798253495 on tolerant-swine: rc=2 after 222 s, ended 18:55:11, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/clkrun/t5.log, cmd: --mem 100 --threads 16 --disk 1 --hosts epyc9 --priority die --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/clk -- bash /srv/opentallas-sc | class=TOOL-TRACEBACK cause=FAIL_KIT f"DEPTH / region map / feed are planned for
- 2026-12-25 18:55 PST DIED [S81-LEAF] ot-run oth-ubuntu-3761107-1798252796 on loved-redfish: rc=143 after 914 s, ended 02:55:07, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/sch/sch.log, cmd: --mem 16 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/sch -- python3 -B sch.py p36.json r t5 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 18:55 PST DIED [S81-LEAF] ot-run otrun-loved-redfish-246306 on loved-redfish: rc=78 after 2 s, ended 02:55:07, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/sch/sch3_2.log, cmd: --mem 16 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/sch/x2 -- python3 -B ../sch3.py ../p36 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (80 
- 2026-12-25 18:55 PST DIED [S81-LEAF] ot-run otrun-loved-redfish-246303 on loved-redfish: rc=78 after 2 s, ended 02:55:07, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/sch/sch3_1.log, cmd: --mem 16 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/sch/x1 -- python3 -B ../sch3.py ../p36 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (80 
- 2026-12-25 18:55 PST DIED [S81-SLICE] ot-run oth-ubuntu-3845067-1798253418 on mighty-parakeet: rc=1 after 312 s, ended 02:55:25, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smc/otrun16.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smc -- bash /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC NOT EQUI
- 2026-12-25 18:56 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-102910-1798253501 on loved-redfish: rc=137 after 308 s, ended 02:56:44 env=wave+15, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_9g/route_run.log, cmd: --mem 64 --threads 24 --disk 25 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_9g -- env OT_STAGE=2 | class=OOM cause=SIGKILL (rc 137), memory limit | ev
- 2026-12-25 18:56 PST DIED [SVC-RTL] ot-run otrun-ubuntu-1951449 on ubuntu: rc=78 after 2 s, ended 18:56:34, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e8s2.res, cmd: --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc8 -- bash /dev/shm/SVC-RTL/h1x/pws2.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (88 of 90 GB scratch free
- 2026-12-25 18:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 18:58 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1491361-1798253879 on renewed-glider: rc=2 after 49 s, ended 02:58:43, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind1/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind1 -- env PYTHONDONTWRITEBYTEC | class=DESIGN-FAIL cause=bind: LIST COLLECTOR-ROW coll_ucie: plan and clo
- 2026-12-25 19:00 PST DIED [C3X-LEPE] ot-run oth-ubuntu-469562-1798253996 on ubuntu: rc=1 after 20 s, ended 19:00:01, log none, cmd: --mem 12 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/C3X-O -- bash /srv/opentallas-scratch2/claude/C3X-O/tspr/run.sh -k  | class=NO-LOG cause=rc 1 after 20 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 19:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 653 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 19:00 PST DIED [C3X-LEPE] ot-run oth-ubuntu-508898-1798254031 on ubuntu: rc=1 after 21 s, ended 19:00:39, log none, cmd: --mem 12 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/C3X-O -- bash /srv/opentallas-scratch2/claude/C3X-O/tspr/run.sh -k  | class=NO-LOG cause=rc 1 after 21 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 19:00 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1570174-1798253996 on renewed-glider: rc=2 after 57 s, ended 03:00:48, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind1/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind1 -- env PYTHONDONTWRITEBYTEC | class=DESIGN-FAIL cause=bind: STOP ELAB_OLD source ot_qfd_collective_sta
- 2026-12-25 19:00 PST RENDER [SMELL-WATCH -> IQ-LEPW-KV512; cc COORD] 1 checkpoint render(s) started: iqlk-cm29-c30_iqself PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/IQ-LEPW-KV512/kitb_iq2h/work/gen/dsdv_slice_iq_C__t1/vis_review/place-gp-1225-1900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (
- 2026-12-25 19:00 PST DIED [hub-coord] ot-run oth-ubuntu-1494368-1798253652 on tolerant-swine: rc=6 after 414 s, ended 19:00:56, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/op_pvc93af856.log, cmd: --mem 64 --threads 16 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc14 -- env OT_STAGE=2 OT_HEAVY_STAGE=2 O | class=DESIGN-FAIL cause=hold_eco_i
- 2026-12-25 19:01 PST DIED [SVC-RTL] ot-run otrun-ubuntu-1999030 on ubuntu: rc=78 after 4 s, ended 19:01:46, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e10s.res, cmd: --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc10 -- bash /dev/shm/SVC-RTL/h1/pws10.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (144 of 150 GB scratch 
- 2026-12-25 19:01 PST DIED [SVC-RTL] ot-run otrun-ubuntu-1999031 on ubuntu: rc=78 after 4 s, ended 19:01:46, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e10f.res, cmd: --mem 30 --threads 16 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc10 -- bash /dev/shm/SVC-RTL/h1/selform.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (144 of 150 GB scrat
- 2026-12-25 19:01 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 03:01Z: MemAvailable 542 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 19:02 PST DIED [hub-coord] ot-run oth-ubuntu-1302952-1798253424 on tolerant-swine: rc=10 after 762 s, ended 19:02:57, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/six_pv082a7609_s2.log, cmd: --mem 16 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc14 -- env OT_LANE=S81-COL bash /srv/open | class=SETUP cause=command cou
- 2026-12-25 19:03 PST DIED [SVC-RTL] ot-run otrun-ubuntu-2019186 on ubuntu: rc=78 after 4 s, ended 19:03:20, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e9t.res, cmd: --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc9 -- bash /dev/shm/SVC-RTL/h1/sel10b.sh | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run exists on none 
- 2026-12-25 19:03 PST DIED [SVC-RTL] ot-run otrun-ubuntu-2019185 on ubuntu: rc=78 after 4 s, ended 19:03:20, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e9s.res, cmd: --mem 16 --threads 8 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc9 -- bash /dev/shm/SVC-RTL/h1/pws10.sh | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run exists on none o
- 2026-12-25 19:03 PST DIED [SVC-RTL] ot-run otrun-ubuntu-2020428 on ubuntu: rc=78 after 4 s, ended 19:03:28, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e9f.res, cmd: --mem 30 --threads 16 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run --hosts epyc9 -- bash /dev/shm/SVC-RTL/h1/selform.sh | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1run exists on non
- 2026-12-25 19:04 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-4138423-1798254006 on civil-redfish: rc=2 after 289 s, ended 03:04:50, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/gap/e2_g.otrun, cmd: --mem 16 --threads 16 --disk 10 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/gap -- bash run_gap20_dhq.sh /srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./e2_g/make.log: [ERROR RSZ-0060] 
- 2026-12-25 19:05 PST DIED [IQ-LEPW-KV512] ot-run otrun-civil-redfish-256838 on civil-redfish: rc=78 after 0 s, ended 03:05:14, log none, cmd: --mem 24 --threads 1 --hosts epyc10 --strict-host --dir /dev/shm/IQ-LEPW-KV512/syn_kv -- docker run --rm --name iqlk-syn-syn_kv --memory 24g | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/IQ-LEPW-KV512/syn_kv is under /dev/shm, a RAM filesystem (its records spend memory and 
- 2026-12-25 19:05 PST DIED [SVC-RTL] ot-run otrun-civil-redfish-268876 on civil-redfish: rc=78 after 2 s, ended 03:05:30, log none, cmd: --mem 90 --threads 24 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL -- bash root/rtl/dsrom_sys/s81_dv/svc_rs/te | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/SVC-RTL/root/rtl/dsrom_sys/s81_dv/svc_rs/test/run_svc_lo
- 2026-12-25 19:05 PST DIED [PVSO] ot-run oth-ubuntu-1724968-1798254296 on renewed-glider: rc=1 after 66 s, ended 03:05:57, log /srv/opentallas-scratch2/claude/PVSO/bind29_rehearsal/t2_rs/prep.log, cmd: --mem 6 --threads 1 --hosts renewed-glider --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/PVSO/bind29_rehearsal/t2_rs -- bas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./prep.log: plan and proof lack dif
- 2026-12-25 19:06 PST DIED [PVSO] ot-run oth-ubuntu-1724985-1798254296 on renewed-glider: rc=1 after 78 s, ended 03:06:09, log /srv/opentallas-scratch2/claude/PVSO/bind29_rehearsal/t2/prep.log, cmd: --mem 6 --threads 1 --hosts renewed-glider --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/PVSO/bind29_rehearsal/t2 -- bash / | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./prep.log: plan and proof lack differ
- 2026-12-25 19:06 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 19:07 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1826437-1798254423 on renewed-glider: rc=11 after 12 s, ended 03:07:10, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap5/ot_s81ph_hq_pk2_pk.grt.log, cmd: --mem 16 --threads 8 --disk 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap5/ot_s81ph_hq_pk2_pk -- bas | class=DESIGN-FAIL cause=LEC_ASYNC proof inputs differ o
- 2026-12-25 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 19:08 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1710952-1798254268 on renewed-glider: rc=2 after 219 s, ended 03:08:03, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind2/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind2 -- env PYTHONDONTWRITEBYTEC | class=DESIGN-FAIL cause=4cfa", "/srv/opentallas-scratch2/claude/QC-REBU
- 2026-12-25 19:09 PST DIED [S81-SLICE] ot-run oth-ubuntu-1899076-1798254319 on mighty-parakeet: rc=2 after 257 s, ended 03:09:30, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smr/otrun16.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smr -- bash /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC UNPROVEN
- 2026-12-25 19:10 PST DIED [C3X-LEPE] ot-run otrun-ubuntu-2100212 on ubuntu: rc=78 after 11 s, ended 19:10:34, log none, cmd: --mem 32 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/C3X-O -- bash /srv/opentallas-scratch2/claude/C3X-O/d6/d6sta.sh /sr | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/C3X-O/d6/l30m
- 2026-12-25 19:11 PST DIED [S81-SLICE] ot-run oth-ubuntu-1899083-1798254319 on mighty-parakeet: rc=2 after 398 s, ended 03:11:51, log /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smc/otrun16.log, cmd: --mem 16 --threads 4 --hosts mighty-parakeet --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/parm/ot_s81_su_smc -- bash /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./lec.log: LEC UNPROVEN
- 2026-12-25 19:11 PST DIED [hub-coord] ot-run oth-ubuntu-1525258-1798253634 on tolerant-swine: rc=10 after 1087 s, ended 19:11:59, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/six_pv1619ecc6_s2.log, cmd: --mem 16 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w --hosts intel3 -- env OT_LANE=S81-COL bash /srv/opentalla | class=SETUP cause=command co
- 2026-12-25 19:12 PST DIED [hub-coord] ot-run oth-ubuntu-1542424-1798253641 on tolerant-swine: rc=10 after 1091 s, ended 19:12:10, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/six_pv152ea348_s2.log, cmd: --mem 16 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w --hosts intel3 -- env OT_LANE=S81-COL bash /srv/opentalla | class=SETUP cause=command co
- 2026-12-25 19:12 PST DIED [hub-coord] ot-run oth-ubuntu-1526724-1798253636 on tolerant-swine: rc=10 after 1111 s, ended 19:12:24, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/six_pvec137455_s2.log, cmd: --mem 16 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w --hosts intel3 -- env OT_LANE=S81-COL bash /srv/opentalla | class=SETUP cause=command co
- 2026-12-25 19:14 PST DIED [QC-REBUILD-A] ot-run oth-ubuntu-1941786-1798254597 on renewed-glider: rc=2 after 281 s, ended 03:14:33, log /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind2/bind.log, cmd: --plan-job bind --mem 48 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD/ucie/bind2 -- env PYTHONDONTWRITEBYTEC | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: plan_gate_pre 

