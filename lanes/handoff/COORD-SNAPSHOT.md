# COORD snapshot 2026-12-26 00:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c7f4208d5e50

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 0 live

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-26 00:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 151 (col_h10_r1__t1__cl95b37463__pv0713a75a, +150) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 7/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 307 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 226 (cores 0, types 226) · by owner: S81-INT-R3 226
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (362.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.1h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p1__t1__pv697f40c9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv35382794 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvb22875c0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv152ea348 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv1c15776f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvebe696ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r1__t1__clf32cde8d__pvee46d7b8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv982ec12c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9a22736e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3f647ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvf390b1f5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_iq_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_kv512_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type gunit__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t11 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t21 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf4ea6d4b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t44__clf6cf8492 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__cl958451dd · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t53__clb66fa5cb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t75 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner S81-INT-R3
- [ ] STALE.QC 9 (cores 1, types 8) · by owner: QC-PUB 3, QC-PLAN 2, QC-R3-SCCLK 2, UNCOUNTED-SIGNED 2
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (83.5h) · owner QC-R3-SCCLK
  - type cbf_q00__cl870de686 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner QC-PUB
  - type cbx_q10__cl89936551 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner QC-PUB
  - type cbx_q10__cl94a12200_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11.5h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 78 (cores 1, types 77) · by owner: OPUS-FIX-KV-PV-R7 27, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1127.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.1h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (362.1h) · owner KIT-WAVE-1
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (332.2h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4628 commits / missing none
- TOOLS-LAG qwen_kvsys 4628 commits / missing none
- TOOLS-LAG s81 4628 commits / missing none
- TOOLS-LAG s81_head 47 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 23:05 | tolera L58.44/112 units0 free97G | loved- L74.98/96 units18 free116G | outgoi L182.91/96 units23 free105G | renewe L86.70/96 units35 free152G | civil- L145.89/96 units59 free325G | mighty L156.94/96 units54 free371G | exact- L78.22/96 units41 free91G | helped L102.77/112 units34 free177G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    00:00:28 up 62 days, 19:40, 181 users,  load average: 90.31, 94.77, 114.98

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 145 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 331 GB (avail 399, reserve 0, fresh 0, peak 19.4) load 101/96 run 27 threads 377/96 root 79% scratch 209 GB
    epyc8 admits 64 GB (avail 173, reserve 0, fresh 0, peak 260.1) load 107/96 run 23 threads 368/96 root 74% scratch 107 GB
    epyc9 admits 233 GB (avail 415, reserve 0, fresh 0, peak 27.2) load 120/96 run 27 threads 484/96 root 79% scratch 189 GB
    epyc10 admits 31 GB (avail 123, reserve 0, fresh 0, peak 290.3) load 155/96 waiters 2:60 GB oldest 0.1 h run 48 threads 495/96 root 65% scratch 245 GB
    epyc13 admits 120 GB (avail 303, reserve 44, fresh 0, peak 90.6) load 207/96 run 44 threads 1138/96 root 77% scratch 408 GB
    epyc14 admits 278 GB (avail 405, reserve 0, fresh 0, peak 266.6) load 98/96 run 27 threads 767/96 root 71% scratch 179 GB
    intel3 admits 222 GB (avail 416, reserve 0, fresh 0, peak 159.6) load 103/112 run 31 threads 1058/112 root 72% scratch 143 GB DRAINING (143 of 150 GB, new job d
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 23:58:35 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5138 (every 3, rt tools:73151c): last measurement reused
    2026-12-26 00:00:31 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 100.8s (after 0 launch(es))
    2026-12-26 00:00:32 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_compute: 71 hold(s), 0 without owner/eta (HOLD-NO-TERM), 58 overdue: phy_serdes_b [owner QC-PUB] eta 12-03 12:00; coll_s [owner QC-PUB] eta 1
    2026-12-26 00:00:32 PST AUTOPILOT: KIT-WAVE HOLD-TERM qwen_kvsys: 84 hold(s), 48 without owner/eta (HOLD-NO-TERM), 36 overdue: kv3_pc__cl5a95b461__r85c02c25c [owner KV-PC] eta 12-10 12:00; kv3_pc_v1__
    2026-12-26 00:00:32 PST AUTOPILOT: KIT-WAVE HOLD-TERM s81: 195 hold(s), 0 without owner/eta (HOLD-NO-TERM), 195 overdue: svc_hi_dsdv_svc_rs__t4 [owner SVC2] eta 12-06 09:00; dsdv_slice_lepw_mu_C__t1 [
    2026-12-26 00:00:32 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 23:34 PST DIED [COUNT] ot-run otrun-tolerant-swine-817745 on tolerant-swine: rc=78 after 5 s, ended 23:34:29, log /srv/opentallas-scratch2/claude/COUNT/pdump/dsdv_gunit_l1.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/open
- 2026-12-25 23:34 PST DIED [COUNT] ot-run otrun-tolerant-swine-825731 on tolerant-swine: rc=78 after 4 s, ended 23:34:34, log /srv/opentallas-scratch2/claude/COUNT/pdump/dsdv_gunit_l4.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/open
- 2026-12-25 23:34 PST DIED [COUNT] ot-run otrun-tolerant-swine-832378 on tolerant-swine: rc=78 after 5 s, ended 23:34:40, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81dv_eng_finish.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /sr
- 2026-12-25 23:34 PST DIED [COUNT] ot-run otrun-tolerant-swine-838870 on tolerant-swine: rc=78 after 4 s, ended 23:34:45, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81dv_norm_finish.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /s
- 2026-12-25 23:34 PST DIED [COUNT] ot-run otrun-tolerant-swine-844113 on tolerant-swine: rc=78 after 4 s, ended 23:34:50, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81sl_egg.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opent
- 2026-12-25 23:34 PST DIED [COUNT] ot-run otrun-tolerant-swine-850953 on tolerant-swine: rc=78 after 5 s, ended 23:34:56, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81sl_egn.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opent
- 2026-12-25 23:35 PST DIED [COUNT] ot-run otrun-tolerant-swine-857510 on tolerant-swine: rc=78 after 5 s, ended 23:35:02, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81sl_ve_m.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/open
- 2026-12-25 23:35 PST DIED [COUNT] ot-run otrun-tolerant-swine-864154 on tolerant-swine: rc=78 after 5 s, ended 23:35:08, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81sl_ve_s.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/open
- 2026-12-25 23:35 PST DIED [COUNT] ot-run otrun-tolerant-swine-870124 on tolerant-swine: rc=78 after 4 s, ended 23:35:13, log /srv/opentallas-scratch2/claude/COUNT/pdump/ot_s81sl_vsw.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/pdump --mem 20 --threads 1 -- docker run --rm --network none -u 100 | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opent
- 2026-12-25 23:36 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-559990-1798270317 on mighty-parakeet: rc=137 after 251 s, ended 07:36:00, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/dsdv_svc_sx_hrow.a9dd99cb684d/R0_0_above/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/dsdv_svc_sx_hrow.a9d | class=OOM cause=SIGKILL (rc 137)
- 2026-12-25 23:36 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-225085-1798269835 on mighty-parakeet: rc=137 after 756 s, ended 07:36:23, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_hdc_v41x_attn_tr_x_xoff24.5494282f/R0_0_above_g4/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_hdc_v41x_attn_tr_ | class=OOM cause=SIGKI
- 2026-12-25 23:36 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-173690-1798269764 on mighty-parakeet: rc=137 after 839 s, ended 07:36:36, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81_svc_idx_hslice_fp.4b2db3fc/R0_0_above/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81_svc_idx_hslic | class=OOM cause=SIGKILL (rc 
- 2026-12-25 23:36 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-173109-1798269764 on mighty-parakeet: rc=137 after 853 s, ended 07:36:50, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81_svc_idx_hslice_fp.8a012876d484/R0_0_above/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81_svc_idx_hslic | class=OOM cause=SIGKILL 
- 2026-12-25 23:37 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-173092-1798269764 on mighty-parakeet: rc=137 after 890 s, ended 07:37:27, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_hdc_v41x_attn_tr_x_xoff0.3f75d4468ef1/R0_0_above/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_hdc_v41x_attn_tr_ | class=OOM cause=SIGKI
- 2026-12-25 23:38 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-116428-1798269680 on mighty-parakeet: rc=1 after 1038 s, ended 07:38:31, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind6_sel.log, cmd: --mem 32 --threads 5 --disk 3 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind6_sel.log: TXBDONE sel
- 2026-12-25 23:41 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3110552-1798267861 on mighty-parakeet: rc=1 after 3007 s, ended 07:41:00, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/ftree_1225/go2_n30t10bfix_kv3_pv_v3.log, cmd: --mem 20 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/ftree_1225 -- env OT_BIND_RELEASE_SHA=9c6a18bed0a1c7 | class=CHECKER-RC cause=KV_BASE_CHECK PASS {"r
- 2026-12-25 23:41 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-116010-1798269679 on mighty-parakeet: rc=1 after 1196 s, ended 07:41:09, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind6_def.log, cmd: --mem 32 --threads 5 --disk 3 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind6_def.log: TXBDONE def
- 2026-12-25 23:41 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-956799-1798270885 on mighty-parakeet: rc=2 after 85 s, ended 07:41:28, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind7_def.log, cmd: --mem 32 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentallas-scratch2/claude/DIE-HEAD-QC | class=SETUP cause=OT-RUN-EVIDENCE ./bind7_def.log: usage: bind.py [-h
- 2026-12-25 23:41 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-956848-1798270885 on mighty-parakeet: rc=2 after 89 s, ended 07:41:29, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind7_sel.log, cmd: --mem 32 --threads 8 --disk 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind -- bash /srv/opentallas-scratch2/claude/DIE-HEAD-QC | class=SETUP cause=OT-RUN-EVIDENCE ./bind7_sel.log: usage: bind.py [-h
- 2026-12-25 23:43 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1985998-1798270018 on renewed-glider: rc=1 after 1010 s, ended 07:43:42, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0D_1225/d3_new/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0D_1225 --mem 43 --threads 8 -- env OT_LANE=KV-PV OT_DRC_TRUTH_LOAD_BOX=1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./d3_new/run.log: DRC_
- 2026-12-25 23:43 PST DIED [QC-REBUILD-A] ot-run otrun-tolerant-swine-1353828 on tolerant-swine: rc=78 after 1 s, ended 23:43:42, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/QC-REBUILD-A/ucie_map3/map.log, cmd: --mem 8 --hosts intel2 --dir /home/ubuntu/coord/lanes/evidence/QC-REBUILD-A/ucie_map3 -- docker run --rm --user 1000 -v /home/ubuntu/coord/l | class=NOT-RUN cause=NOT-RUN every requested host
- 2026-12-25 23:43 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2499951-1798271000 on renewed-glider: rc=1 after 35 s, ended 07:43:51, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb/ext.log, cmd: --mem 34 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./ext.log: TypeError: 
- 2026-12-25 23:44 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-519938-1798270256 on mighty-parakeet: rc=137 after 799 s, ended 07:44:05, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb56/R0_0_near_g5/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_xrt3.48e6eb | class=OOM cause=SIGKILL (rc 137), mem
- 2026-12-25 23:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 938 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 23:45 PST DIED [SVC-LO-A] ot-run otrun-renewed-glider-2560623 on renewed-glider: rc=78 after 4 s, ended 07:45:15, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6/tree_t6_m3
- 2026-12-25 23:45 PST DIED [SVC-LO-A] ot-run otrun-renewed-glider-2563208 on renewed-glider: rc=78 after 4 s, ended 07:45:17, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6/tree_t4_w9
- 2026-12-25 23:45 PST DIED [hub-coord] ot-run otrun-tolerant-swine-1445138 on tolerant-swine: rc=78 after 10 s, ended 23:45:22, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/pgs.log, cmd: --mem 8 --threads 1 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc7 -- env OT_LANE=S81-COL bash /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SE
- 2026-12-25 23:46 PST RENDER [SMELL-WATCH -> QC-REBUILD-A; cc COORD] 1 checkpoint render(s) started: cbf_q01_s2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-REBUILD-B/k5p_cbf_q01_s2/gen/cbf_q01_s2/vis_review/place-gp-1225-2345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-25 23:46 PST RENDER [SMELL-WATCH -> S81-LEAF-TIMING; cc COORD] 1 checkpoint render(s) started: 4067414 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/ikw/routes/ikw/work/orfs/vis_review/place-gp-1225-2345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x:
- 2026-12-25 23:47 PST DIED [C1X-A] ot-run oth-ubuntu-2187343-1798270071 on loved-redfish: rc=1 after 1175 s, ended 07:47:16, log /srv/opentallas-scratch2/claude/C1X-A/w/xchk/pre.log, cmd: --mem 60 --threads 8 --hosts epyc7 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/C1X-A/w/xchk -- env OT_REPO_ROOT=/srv/open | class=TEST-FAIL cause=WARN GENDRY-SUMMARY 0 changed type(s) generated dry (0 kit-RTL fro
- 2026-12-25 23:47 PST DIED [S81-SLICE] ot-run otrun-tolerant-swine-1574283 on tolerant-swine: rc=78 after 2 s, ended 23:47:16, log none, cmd: --mem 20 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/capsup -- bash go1.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (124 of 140 GB scratch free); a draining host tak
- 2026-12-25 23:47 PST DIED [S81-SLICE] ot-run otrun-tolerant-swine-1593834 on tolerant-swine: rc=78 after 1 s, ended 23:47:34, log none, cmd: --mem 20 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/capsup -- bash go2.sh | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (124 of 140 GB scratch free); a draining host tak
- 2026-12-25 23:47 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_host_w PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_host_w_1225220439/gen/hd_host_w/vis_review/place-gp-1225-2345PST (floorplan.png, density.png, SMELL.txt with 
- 2026-12-25 23:48 PST DIED [IQ-LEPW-KV512] ot-run otrun-civil-redfish-1035019 on civil-redfish: rc=78 after 5 s, ended 07:48:03, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer/run_o1.log, cmd: --mem 4 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer -- bash /srv/opentalla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-25 23:51 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-664962-1798267616 on renewed-glider: rc=1 after 3865 s, ended 07:51:18 env=wave+15, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/so_tf/so.log, cmd: --mem 48 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/gen_so -- env OT_LANE=HEAD-REBU | class=DESIGN-FAIL cause=- hold_ff: FAIL WNS -20.44 ps <
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1209692-1798271508 on ubuntu: rc=127 after 9 s, ended 23:51:51, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n8_a.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=rst1 t2 t3 CM=9g bash /dev/shm/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1210707-1798271508 on ubuntu: rc=127 after 10 s, ended 23:51:52, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n7_b.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=t4 pvso1 pvso2 CM=9g bash /dev/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1210724-1798271508 on ubuntu: rc=127 after 12 s, ended 23:51:54, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n8_b.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=t4 pvso1 pvso2 CM=9g bash /dev/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:51 PST DIED [SVC-RTL] ot-run oth-ubuntu-1210739-1798271509 on ubuntu: rc=127 after 13 s, ended 23:51:55, log /tmp/claude-1000/s/119614727096/scratchpad/h2/run_n7_a.out, cmd: --hosts epyc10 --mem 24 --threads 12 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h2run -- env FPS=rst1 t2 t3 CM=9g bash /dev/shm/ | class=SETUP cause=bash: /dev/shm/SVC-RTL-H2/sx2/k/run5.sh: No such file or directory
- 2026-12-25 23:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 23:52 PST: 221 running jobs, PROGRESSING 216, PLATEAU 0, SLOW 1, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 23:52 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-2803482-1798271157 on loved-redfish: rc=1 after 387 s, ended 07:52:16, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/m6/red.log, cmd: --mem 6 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/m6 -- python3 red.py | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./red.log: RED 12 of 13; job log tail: ./red.log: bridge missing i
- 2026-12-25 23:52 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1386201-1798271544 on mighty-parakeet: rc=137 after 27 s, ended 07:52:39, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.hcn/MX_0_plane_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.h | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-25 23:52 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1386048-1798271544 on mighty-parakeet: rc=137 after 29 s, ended 07:52:41, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.hcn/R0_0_plane_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81c_attn_hcore.h | class=OOM cause=SIGKILL (rc 137), me
- 2026-12-25 23:53 PST DIED [SVC-LO-A] ot-run oth-ubuntu-2585836-1798271154 on renewed-glider: rc=5 after 437 s, ended 07:53:07, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=./tree_t4_w9/start.log: ModuleNotFoundError: No module named 'goal_table' | evidence=./tree_t4_w9/start.lo
- 2026-12-25 23:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 23:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc13 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy) ; epyc13 /usr/local/bin/ot-oom-age differs from main tools/fleet/ot-oom-age (live-only copy)
- 2026-12-25 23:54 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2779326-1798271433 on renewed-glider: rc=1 after 255 s, ended 07:54:43, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/new.log, cmd: --mem 40 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/new -- docker run --rm  | class=DESIGN-FAIL cause=DIE_BAYS_CHECK FAIL METAL rule relaxed b
- 2026-12-25 23:54 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-2779321-1798271433 on renewed-glider: rc=1 after 270 s, ended 07:54:58, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/old.log, cmd: --mem 40 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/r1/bays/old -- docker run --rm  | class=DESIGN-FAIL cause=DIE_BAYS_CHECK FAIL METAL rule relaxed b
- 2026-12-25 23:55 PST DIED [SVC-LO-A] ot-run oth-ubuntu-2585067-1798271152 on renewed-glider: rc=5 after 575 s, ended 07:55:23, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=NO-PATTERN cause=rc 5 after 575 s, no log; job log tail: ./tree_t7_w10/tree.log: TAP-LIMIT-INFO svc_lo_dsdv_svc_rs__t7: explici
- 2026-12-25 23:55 PST DIED [C3X-LEPE] ot-run oth-ubuntu-2706899-1798271326 on renewed-glider: rc=5 after 411 s, ended 07:55:33, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=NO-PATTERN cause=rc 5 after 411 s, no log; job log tail: ./tree_t7_w10/tree.log: TAP-LIMIT-INFO svc_lo_dsdv_svc_rs__t7: explici
- 2026-12-25 23:55 PST DIED [C1X-A] ot-run oth-ubuntu-2689532-1798271311 on renewed-glider: rc=5 after 438 s, ended 07:55:45, log /srv/opentallas-scratch2/claude/C1X-A/rst/t10.log, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'goal_table' | evidence=./t
- 2026-12-25 23:55 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1059155-1798271308 on civil-redfish: rc=4 after 449 s, ended 07:55:50, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer/run_o1.log, cmd: --mem 4 --threads 1 --hosts epyc10 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/treer -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run_o1.log: NOT WRITTEN ['coll
- 2026-12-25 23:55 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 9 GB free (step 10 GB: at 0 every lane stops) at 2026-12-26T07:55:01Z. Grew most since the last run: none above 50 MB since the previous run (or no previous run in the last 30 min). Largest session dirs: /tmp/claude-1000/s/283140731038=90671MB /tmp/claude-1000/s/119614727096=22272MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dc
- 2026-12-25 23:56 PST DIED [C3X-LEPE] ot-run oth-ubuntu-2706786-1798271326 on renewed-glider: rc=5 after 440 s, ended 07:56:02, log none, cmd: --mem 5 --threads 1 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=./c3xl_c3x/start.log: ModuleNotFoundError: No module named 'goal_table' | evidence=./c3xl_c3x/start.log: F
- 2026-12-25 23:57 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-4181283-1798269534 on mighty-parakeet: rc=1 after 2299 s, ended 07:57:03, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/capt_1225/gocap.log, cmd: --mem 26 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/capt_1225 -- env OT_BIND_RELEASE_SHA=9c6a18bed0a1c79 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gocap.log: Maximum resid
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1472612 on mighty-parakeet: rc=78 after 74 s, ended 07:57:07, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/MX_0_plane_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/ | class=SSH-DROP cause=Connection reset by
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1474498 on mighty-parakeet: rc=78 after 60 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_vs.old48/R0_0_plane_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_vs.old48/R0 | class=SSH-DROP cause=Connection reset by 8
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1480025 on mighty-parakeet: rc=78 after 38 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/dsdv_gunit_l1f_ba1.5751f67d/R0_0_near_g7/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/dsdv_gunit_l1f_ba1.5 | class=SSH-DROP cause=Connection r
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1469987 on mighty-parakeet: rc=78 after 91 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/R0_0_near_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/ | class=SSH-DROP cause=Connection reset by 
- 2026-12-25 23:57 PST DIED [S81-LEAF-LIBS] ot-run otrun-mighty-parakeet-1468810 on mighty-parakeet: rc=78 after 99 s, ended 07:57:08, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/R0_0_plane_g6/log, cmd: --mem 14 --threads 12 --disk 1 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/pinwire/ot_s81sl_ve_s.new24/ | class=SSH-DROP cause=Connection reset by

