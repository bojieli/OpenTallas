# COORD snapshot 2026-12-25 23:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: af268124d431

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- KV-PV-REBUILD agent ? last post 2026-12-25 23:29 DIED
- SVC-RTL agent ? last post 2026-12-25 23:29 DIED
- FLEET-FIX agent ? last post 2026-12-25 23:28 KEEP-SWEEP
- S81-GUNIT-SCAN agent ? last post 2026-12-25 23:28 DIED
- S81-GUNIT agent ? last post 2026-12-25 23:24 DIED
- TOOLFIX-O agent ? last post 2026-12-25 23:24 DIED
- TOOLFIX agent ? last post 2026-12-25 23:22 DIED
- S81-CAPC5R agent ? last post 2026-12-25 23:21 DIED
- hub-coord agent ? last post 2026-12-25 23:20 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 23:19 DIED
- SVC-LO-A agent ? last post 2026-12-25 23:19 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 23:18 DIED
- SMELL-WATCH agent ? last post 2026-12-25 23:17 RENDER
- CBC-RULES-1119 agent ? last post 2026-12-25 23:17 HOURLY
- S81-LEAF-TIMING agent ? last post 2026-12-25 23:15 DIED
- AUTO-CLEAN agent ? last post 2026-12-25 23:15 ALERT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 23:14 STATUS
- HEAD-REBUILD agent ? last post 2026-12-25 23:13 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 23:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 23:07 STATE
- S81-LEAF agent ? last post 2026-12-25 23:04 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 23:00 ALERT
- S81-LEAF-LIBS agent ? last post 2026-12-25 22:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 22:52 STATE
- KVLEAF agent ? last post 2026-12-25 22:45 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 22:44 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 22:39 STATE
- C1X-A agent ? last post 2026-12-25 22:38 DIED
- S81-SLICE agent ? last post 2026-12-25 22:33 DIED
- QC-REBUILD-A agent ? last post 2026-12-25 22:19 DIED
- SVC-HI agent ? last post 2026-12-25 22:09 DIED
- WS-DISK agent ? last post 2026-12-25 22:08 FLEET-FIX
- QC-REBUILD-B agent ? last post 2026-12-25 22:03 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 21:38 ALARM
- KV-HUB-HGI agent ? last post 2026-12-25 21:30 DIED
- KV-PC-LDPR agent ? last post 2026-12-25 20:52 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 20:30 STATE
- S81-LEAF-REBUILD agent ? last post 2026-12-25 20:30 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 23:30 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 294 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 216 (cores 0, types 216) · by owner: S81-INT-R3 216
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (361.6h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (361.6h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (361.6h) · owner S81-INT-R3
  - type bk_sel__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r0_p4__t1__pvcc166a6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv1a6ec9c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv74ebbc00 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv799da6f8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pv86f5e3b9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pva3a8bfd1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r1__t1__cl95b37463__pvce76611c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv0c1de895 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv16277ca6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl1f5d6c2a__pvcd889288 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv4c1f67ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv7a8a5452 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h10_r2__t1__cl99efd374__pv9ae398c2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p1__t1__pv697f40c9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv622a6f97 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pva2793873 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl0cd90c0e__pv13474472 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv70731479 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv35382794 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pv5c8f2166 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvb22875c0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc1b82625 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvc6e5797f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p5__t1__pvee6f8140 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv6398a5b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv7808008f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8241ebb8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv87853a7e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv8d617470 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pv9da72aa7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvb38a9d6c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvbdbd69f2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvde240d6d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r0_p6__t1__pvea45abf3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv047ea3b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0a45e191 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv0bab1162 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11c696bc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv11dcdcd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv15cef3f7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2cabd9a9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv2f96c04f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv3a0a8b60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv461b5256 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv47efee8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49636389 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv49f0ba38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4bd36c74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv4ef1b59c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv534ef85e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5bdf9f51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv62bca836 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv70f04488 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv7466df46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv87d52780 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8aaf8508 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv8ea75ee5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9a5bd576 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pv9c5966b7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pva7e46565 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvac06e607 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvadb6c679 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvafa6f454 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvb2dac3cf · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvbb600efe · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc22584f3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc25aad1b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvc382fb14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve273b259 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pve3f8a86c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvebe696ff · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__cl49d7a23e__pvfed9fee6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r1__t1__clf32cde8d__pvee46d7b8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv6a2b031b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pv982ec12c · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clb8d86cd5__pvf0595d0f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv45d0c698 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clc9ad8f7e__pvfef7c177 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv06a1adf6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv09b9967e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv31e47bd5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv37074264 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv467913cc · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv6827937d · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv7a260fc0 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv8b5a5980 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9a22736e · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pv9e92407b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb11188eb · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3258867 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb3f647ea · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvb7e88dd2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd2454d1a · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvd60e699f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pve0bffaf8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type col_h9_r2__t1__clce45cab5__pvfb42a1ad · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_c1x_C__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_c3x_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_iq_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_lepe_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_lepe_nh_mus_LP__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_C__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mu_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type dsdv_slice_lepw_mus_LP__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type eng__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_kv_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t10 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t17 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t22 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t23 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl2456157b · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t24__cl81374cd8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t26 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t28 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t29 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t30 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t31 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t32 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t33 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t34 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t35 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t37 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t38 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t39 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) row ot_s81sl_leaf__t40__cl86ea32b3__sid5S · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__cl86ea32b3__sid5S · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t40__clf8bbdae1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t41 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t42 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t43 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t45 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t46 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t47 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t50 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t51 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t52 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl501e5681 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t54__cl706d9749 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t55 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t56 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t57 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t58 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t60 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t61 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t62 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t65 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t66 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t67 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t68 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t69 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t70 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t71 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t72 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t73 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t74 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t8 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type ot_s81sl_leaf__t9 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t12 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t13 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t14 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t15__cla2127225 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t15__cla3d02796 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t16 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t1__clb45db5be · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t1__clfe1f0815 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type serdes__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t2 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t4 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t5 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t6 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
  - type svc_lo_dsdv_svc_rs__t7 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner S81-INT-R3
- [ ] STALE.QC 8 (cores 1, types 7) · by owner: QC-PLAN 2, QC-R3-SCCLK 2, QC-PUB 2, UNCOUNTED-SIGNED 2
  - core qfd_tile_nk_a0c · no kit-wave row · owner QC-PLAN
  - type slw_sc_v1__cl64543eaf__cl5e017c6f · ROUTED stage2 @ 2026-12-22 12:29 (83h) · owner QC-R3-SCCLK
  - type cbx_q10__cl89936551 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner QC-PUB
  - type cbx_q10__cl94a12200_h · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner QC-PUB
  - type coll_core · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner QC-R3-SCCLK
  - type sle_su_l1__cl5ea486db · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner UNCOUNTED-SIGNED
  - type slw_stm_v1__cle34a73c3 · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner QC-PLAN
  - type slw_su_l0__cl1a1c1f8f · LINT-ADVISORY prelint LINT @ 2026-12-25 12:30 (11h) · owner UNCOUNTED-SIGNED
- [ ] STALE.KV 76 (cores 1, types 75) · by owner: OPUS-FIX-KV-PV-R7 25, OPUS-FIX-KV-HGI-R6 23, KV-WAITBIND-R1 15, OPUS-FIX-KV-HUB-R6 4, unowned 3, KIT-WAVE-1 2, KV-ALLFIX 2, FAM-KV-HROOT-R1 1, FAM-KV-IOPC-R4 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1127.1h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (361.6h) · owner OPUS-FIX-KV-HUB-R6
  - core qkd_ahub · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (361.6h) · owner KIT-WAVE-1
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (331.7h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-ALLFIX
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (221.4h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4615 commits / missing none
- TOOLS-LAG qwen_kvsys 4615 commits / missing none
- TOOLS-LAG s81 4615 commits / missing none
- TOOLS-LAG s81_head 34 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 23:05 | tolera L58.44/112 units0 free97G | loved- L74.98/96 units18 free116G | outgoi L182.91/96 units23 free105G | renewe L86.70/96 units35 free152G | civil- L145.89/96 units59 free325G | mighty L156.94/96 units54 free371G | exact- L78.22/96 units41 free91G | helped L102.77/112 units34 free177G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  407G   38G  92% /
    23:30:44 up 62 days, 19:10, 207 users,  load average: 207.47, 181.32, 125.20

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 92 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 admits 167 GB (avail 308, reserve 72.6, fresh 0, peak 19.8) load 132/96 run 33 threads 413/96 root 79% scratch 221 GB
    epyc8 admits 38 GB (avail 133, reserve 0, fresh 0, peak 264.7) load 209/96 run 27 threads 392/96 root 74% scratch 102 GB
    epyc9 admits 276 GB (avail 443, reserve 0, fresh 0, peak 96.7) load 113/96 run 33 threads 504/96 root 79% scratch 146 GB DRAINING (146 of 150 GB, new job dirs r
    epyc10 admits 29 GB (avail 119, reserve 0, fresh 0, peak 472.2) load 161/96 waiters 35:666 GB oldest 0.2 h run 48 threads 545/96 root 65% scratch 290 GB
    epyc13 admits 60 GB (avail 298, reserve 131.7, fresh 0, peak 58.2) load 236/96 run 63 threads 788/96 root 77% scratch 434 GB
    epyc14 admits 270 GB (avail 415, reserve 0, fresh 0, peak 58.6) load 72/96 run 24 threads 749/96 root 71% scratch 85 GB DRAINING (85 of 90 GB, new job dirs refu
    intel3 admits 185 GB (avail 360, reserve 0, fresh 0, peak 202.5) load 162/112 waiters 4:56 GB oldest 0.0 h run 42 threads 883/112 root 72% scratch 154 GB
    next 16-thread 32 GB job -> epyc7

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 23:29:03 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc10 670e96a4501da576: ERROR FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bin
    2026-12-25 23:29:03 PST AUTOPILOT: KIT-WAVE bind preflight qwen_kvsys UNKNOWN (fail closed, rows not launched): FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/R
    2026-12-25 23:29:05 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 5134 (every 3, rt tools:73151c): last measurement reused
    2026-12-25 23:30:19 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 52.8s (after 0 launch(es))
    2026-12-25 23:30:20 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-25 23:30:38 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 361.6 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 361.6 h, FLAGGED

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 23:03 PST DIED [IQ-LEPW-KV512] ot-run otrun-loved-redfish-1384563 on loved-redfish: rc=78 after 3 s, ended 07:03:56, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/t291f/l6_kv512.log, cmd: --mem 16 --threads 2 --hosts epyc7 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/t291f -- bash /srv/opent | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 
- 2026-12-25 23:04 PST DIED [TOOLFIX] ot-run otrun-tolerant-swine-3018891 on tolerant-swine: rc=78 after 1 s, ended 23:04:01, log none, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 9 --threads 1 -- docker run --rm --network none --us | class=NOT-RUN cause=NOT-RUN every requested host is draining: localhost DRAINING (96 of 140 GB scratch free); a draining host take
- 2026-12-25 23:04 PST DIED [S81-LEAF] ot-run otrun-civil-redfish-3373866 on civil-redfish: rc=78 after 5 s, ended 07:04:13, log /srv/opentallas-scratch2/claude/S81-LEAF/prune1/run.t15.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF/prune1 --mem 30 --threads 2 -- bash /srv/opentallas-scratch2/cla | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-25 23:05 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-2115184-1798266318 on mighty-parakeet: rc=1 after 2421 s, ended 07:05:31, log /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/log/hr_kvq.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/kvq --mem 8 --threads 8 -- env OT_LANE=S81-LEAF- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./routes/kvq/layout_dump.lo
- 2026-12-25 23:05 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1432446 on loved-redfish: rc=78 after 5 s, ended 07:05:39, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 20 --threads 1 -- docker run --rm --network none --me | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (132 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:05 PST DIED [S81-CAPC5R] ot-run otrun-ubuntu-4022847 on ubuntu: rc=78 after 10 s, ended 23:05:47, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/trial_grt.log, cmd: --mem 16 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-CAPC5R/ot_s81sl_capc5r_trial2 -- env OT_LEC_RESET_CYCLES=6 OT | class=NOT-RUN cause=NOT-RUN HELD (LAYER-DEFAULT 12-17): the kit would route with effective 
- 2026-12-25 23:05 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1436636 on loved-redfish: rc=78 after 3 s, ended 07:05:49, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER --mem 20 --threads 1 -- docker run --rm --network none --me | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (133 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:06 PST DIED [S81-CAPC5R] ot-run otrun-ubuntu-4028293 on ubuntu: rc=78 after 0 s, ended 23:06:08, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/bl_epyc8.log, cmd: --mem 14 --threads 2 --hosts epyc8 --dir /dev/shm/S81-CAPC5R-blk -- bash -c cd /dev/shm/S81-CAPC5R-blk; python3 -B bl.py out l.tsv lefs 1 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-CAPC5R-blk is under /dev/shm, a RAM filesystem (i
- 2026-12-25 23:06 PST DIED [S81-CAPC5R] ot-run otrun-ubuntu-4028295 on ubuntu: rc=78 after 0 s, ended 23:06:08, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/bl_epyc10.log, cmd: --mem 14 --threads 2 --hosts epyc10 --dir /dev/shm/S81-CAPC5R-blk -- bash -c cd /dev/shm/S81-CAPC5R-blk; python3 -B bl.py out l.tsv lefs 1 | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-CAPC5R-blk is under /dev/shm, a RAM filesystem 
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1474866 on loved-redfish: rc=78 after 4 s, ended 07:06:59, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 14 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (139 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1475863 on loved-redfish: rc=78 after 3 s, ended 07:07:02, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 14 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (139 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1477455 on loved-redfish: rc=78 after 2 s, ended 07:07:04, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 14 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (138 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1479912 on loved-redfish: rc=78 after 2 s, ended 07:07:07, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 12 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (138 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1482376 on loved-redfish: rc=78 after 2 s, ended 07:07:09, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 12 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (138 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1482992 on loved-redfish: rc=78 after 2 s, ended 07:07:12, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 12 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (138 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1484313 on loved-redfish: rc=78 after 2 s, ended 07:07:14, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 12 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (138 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST DIED [TOOLFIX] ot-run otrun-loved-redfish-1485492 on loved-redfish: rc=78 after 2 s, ended 07:07:16, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/blk --mem 12 --threads 1 -- docker run --rm --network none  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (148 of 150 GB scratch free); a draining host takes n
- 2026-12-25 23:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 23:08 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-3776930-1798268901 on mighty-parakeet: rc=5 after 27 s, ended 07:08:39, log /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/log/hr_kvq.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/kvq --mem 14 --threads 8 -- env OT_LANE=S81-LEAF | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./failed1/hr_kvq.log: ot-run:
- 2026-12-25 23:09 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-1339410 on renewed-glider: rc=78 after 2 s, ended 07:09:33, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q/n/wp.txt, cmd: --mem 24 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q -- env CN=TT bash /srv/opentallas | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAININ
- 2026-12-25 23:09 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-1339407 on renewed-glider: rc=78 after 2 s, ended 07:09:33, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q/n/calTT.txt, cmd: --mem 24 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q -- env CN=TT bash /srv/opentallas | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAI
- 2026-12-25 23:09 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-1339408 on renewed-glider: rc=78 after 2 s, ended 07:09:33, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q/n/calFF.txt, cmd: --mem 24 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q -- env CN=FF bash /srv/opentallas | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAI
- 2026-12-25 23:09 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-1339409 on renewed-glider: rc=78 after 2 s, ended 07:09:33, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q/n/tap.txt, cmd: --mem 24 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hw_n/q -- env CN=TT bash /srv/opentallas | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINI
- 2026-12-25 23:09 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-50246-1798263103 on mighty-parakeet: rc=1 after 5882 s, ended 07:09:36, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/m13in/dry13b.otrun, cmd: --mem 60 --threads 16 --disk 14 --priority die --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD/row9kit/dry13 -- bash /srv/open | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit.log: KeyError: 'req_xy'
- 2026-12-25 23:10 PST DIED [IQ-LEPW-KV512] ot-run otrun-renewed-glider-1372254 on renewed-glider: rc=78 after 2 s, ended 07:10:23, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29x/t291f/l6_kv512.log, cmd: --mem 16 --threads 2 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29x/t291f -- bash /srv/open | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-25 23:10 PST DIED [IQ-LEPW-KV512] ot-run otrun-renewed-glider-1372253 on renewed-glider: rc=78 after 2 s, ended 07:10:23, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29x/t291f/l6_iq.log, cmd: --mem 16 --threads 2 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29x/t291f -- bash /srv/open | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 
- 2026-12-25 23:11 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-3839924-1798269004 on mighty-parakeet: rc=1 after 68 s, ended 07:11:02, log /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/log/hr_kvq.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/kvq --mem 14 --threads 8 -- env OT_LANE=S81-LEAF | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./routes/kvq/layout_dump.log:
- 2026-12-25 23:11 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1424457-1798269092 on renewed-glider: rc=1 after 31 s, ended 07:11:58, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb/land.log, cmd: --mem 34 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb -- docker run --rm --ne | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of ar
- 2026-12-25 23:12 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1444471-1798269132 on renewed-glider: rc=1 after 30 s, ended 07:12:39, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb/land.log, cmd: --mem 34 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb -- docker run --rm --ne | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of ar
- 2026-12-25 23:13 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1467706-1798269176 on renewed-glider: rc=1 after 28 s, ended 07:13:19, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb/land.log, cmd: --mem 34 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/lep0N_so/fix/odb -- docker run --rm --ne | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./land.log: Attribute
- 2026-12-25 23:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 23:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] intel2: the cleanup timer has not completed a pass for 908 min (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on intel2
- 2026-12-25 23:15 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-3878005-1798262557 on mighty-parakeet: rc=1 after 6789 s, ended 07:15:39, log /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/log/hr_ikw.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/hard/pnr/ikw --mem 8 --threads 8 -- env OT_LANE=S81-LEAF- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./routes/ikw/layout_dump.lo
- 2026-12-25 23:15 PST DIED [hub-coord] ot-run oth-ubuntu-1785034-1798269344 on tolerant-swine: rc=139 after 19 s, ended 23:15:49, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/drop3_pvc6e5797f.log, cmd: --mem 12 --threads 2 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc7 -- env OT_LANE=S81-COL bash /srv/opent | class=CRASH-SEGV cause=SIGSEGV
- 2026-12-25 23:15 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): mgd deck_pin [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 23:16 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1182087-1798268649 on renewed-glider: rc=143 after 749 s, ended 07:16:33, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/irgb/rst1.log, cmd: --mem 8 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/irgb -- bash /srv/opentallas-scratch2/claude/S81-SLI | class=CANCEL cause=OT-RUN-EVIDENCE ./rst1.log: Terminated grep -q -
- 2026-12-25 23:16 PST SMELL [SMELL-WATCH -> DRC-FIX; cc COORD] 1 kit-class(es): slice_station__t50 lb_997_997 [SILENT] epyc13: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 23:17 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: xs4rtl_embpd_k PLACE-GP on intel3: intel3:/dev/shm/XS4-RTL/embpd6/vis_review/place-gp-1225-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no central queue; lanes/VIS-QUEUE.tsv is a lo
- 2026-12-25 23:17 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1718281-1798269239 on loved-redfish: rc=143 after 242 s, ended 07:17:54, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/irgb7/rst1.log, cmd: --mem 24 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/irgb7 -- bash /srv/opentallas-scratch2/claude/S81- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | ki
- 2026-12-25 23:17 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-REBUILD, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 1248998 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_9g/gen/hd_lep0N/vis_review/place-gp-1225-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-25 23:18 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3531242-1798268540 on mighty-parakeet: rc=1 after 979 s, ended 07:18:30, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind5_sel.log, cmd: --plan-job bind --mem 24 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind --disk 2 -- env OT_LANE=DIE | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNAME slw_su
- 2026-12-25 23:18 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3531142-1798268540 on mighty-parakeet: rc=1 after 1001 s, ended 07:18:52, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind/bind5_def.log, cmd: --plan-job bind --mem 24 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/txdpbind --disk 2 -- env OT_LANE=DIE | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNAME slw_s
- 2026-12-25 23:19 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1865807-1798269484 on loved-redfish: rc=143 after 94 s, ended 07:19:30, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/irgb7/rst2.log, cmd: --mem 24 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/irgb7 -- bash /srv/opentallas-scratch2/claude/S81- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | kil
- 2026-12-25 23:19 PST DIED [SVC-LO-A] ot-run oth-ubuntu-1693460-1798269574 on renewed-glider: rc=127 after 8 s, ended 07:19:37, log none, cmd: --mem 12 --threads 4 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/SVC-LO-A/o4_t6 -- bash /tmp/chk_w6t7.sh /s | class=SETUP cause=command could not start (rc 127)
- 2026-12-25 23:20 PST DIED [hub-coord] ot-run oth-ubuntu-1831186-1798269411 on tolerant-swine: rc=1 after 235 s, ended 23:20:32, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/drop3_pv40e9fb5a.log, cmd: --mem 12 --threads 2 --disk 3 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/ck_job --hosts epyc7 -- env OT_LANE=S81-COL bash /srv/opent | class=TOOL-TRACEBACK cause=Type
- 2026-12-25 23:21 PST DIED [S81-CAPC5R] ot-run otrun-ubuntu-4164122 on ubuntu: rc=78 after 6 s, ended 23:21:17, log /home/ubuntu/COORD-work/OPUS-1225/S81-LEAF/ring/fixv.log, cmd: --mem 8 --threads 1 --hosts epyc14 --dir /srv/opentallas-scratch2/claude/S81-CAPC5R/blk -- python3 -B /srv/opentallas-scratch2/claude/S81-CA | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc14 DRAINING (87 of 90 GB scratc
- 2026-12-25 23:22 PST DIED [TOOLFIX] ot-run oth-ubuntu-2005810-1798269726 on loved-redfish: rc=1 after 13 s, ended 07:22:11, log /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/pads/list_r3.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-HELPER/pads --mem 60 --threads 1 -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./list_r3.log: LIST_END 1; job log tai
- 2026-12-25 23:24 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1643986-1798269475 on renewed-glider: rc=1 after 371 s, ended 07:24:03, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0D_1225/v/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/e0D_1225 --mem 43 --threads 8 -- env OT_LANE=KV-PV python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./v/drc_truth.log: DRC
- 2026-12-25 23:24 PST DIED [TOOLFIX-O] ot-run oth-ubuntu-1054644-1798269677 on outgoing-giraffe: rc=143 after 188 s, ended 07:24:18, log /srv/opentallas-scratch2/claude/TOOLFIX-O/pad/launch.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/pad --mem 26 --threads 8 -- bash /srv/opentallas-scratch2/claude | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./
- 2026-12-25 23:24 PST DIED [TOOLFIX-O] ot-run oth-ubuntu-1089299-1798269712 on outgoing-giraffe: rc=143 after 152 s, ended 07:24:19, log /srv/opentallas-scratch2/claude/TOOLFIX-O/pad/launch2.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/pad --mem 26 --threads 8 -- bash /srv/opentallas-scratch2/claude | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=.
- 2026-12-25 23:24 PST DIED [TOOLFIX-O] ot-run otrun-outgoing-giraffe-1160259 on outgoing-giraffe: rc=78 after 74 s, ended 07:24:23, log /srv/opentallas-scratch2/claude/TOOLFIX-O/pad/launch3.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/pad --mem 26 --threads 8 -- bash /srv/opentallas-scratch2/claude | class=NOT-RUN cause=NOT-RUN on epyc8: ot-heavy exit 143 (ot-run status 143) 
- 2026-12-25 23:24 PST DIED [S81-GUNIT] ot-run oth-ubuntu-186137-1798269777 on mighty-parakeet: rc=1 after 96 s, ended 07:24:27, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/t29d/kit/spec/preflight.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/t29d/kit --hosts epyc13 --disk 2 -- bash -c [ -f /srv/opentallas-s | class=PREFLIGHT-FAIL cause=- pwr_precheck: PWR-PRECHECK U
- 2026-12-25 23:27 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-3965186-1798269557 on civil-redfish: rc=143 after 519 s, ended 07:27:47, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/gfast_ov26/run.log, cmd: --mem 40 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/gfast_ov26 -- bash /srv/opentallas-scratch2/c | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-25 23:28 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-462805-1798264783 on civil-redfish: rc=143 after 5312 s, ended 07:28:11, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/el6o/run.log, cmd: --mem 72 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/el6o -- bash /srv/opentallas-scratch2/claude/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | 
- 2026-12-25 23:28 PST DIED [S81-GUNIT-SCAN] ot-run oth-ubuntu-3730802-1798269151 on civil-redfish: rc=143 after 954 s, ended 07:28:15, log /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/dry_r2c/run.log, cmd: --mem 20 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GUNIT-SCAN/t291f/dry_r2c -- bash /srv/opentallas-scratch2/clau | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 23:28 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2005407-1798270066 on renewed-glider: rc=2 after 56 s, ended 07:28:36, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gencmp_DO_NOT_COUNT/ge_cf0209011334.log, cmd: --mem 20 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gencmp_DO_NOT_COUNT/kit_cf0209011334_DO_NOT_COUNT --  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gokit4.
- 2026-12-25 23:28 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2078): oth-ubuntu-1001534-1798104913 oth-ubuntu-1002427-1798265543 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-1007534-1798265550 oth-ubuntu-1011163-1798221598 oth-ubuntu-101402-1798122770 oth-ubuntu-1014884-1798265563 oth-ubuntu-10159
- 2026-12-25 23:29 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2006285-1798270068 on renewed-glider: rc=2 after 125 s, ended 07:29:47, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gencmp_DO_NOT_COUNT/ge_cf85c925fbcd.log, cmd: --mem 20 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/gencmp_DO_NOT_COUNT/kit_cf85c925fbcd_DO_NOT_COUNT --  | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./gokit4
- 2026-12-25 23:29 PST DIED [SVC-RTL] ot-run otrun-ubuntu-29786 on ubuntu: rc=78 after 5 s, ended 23:29:50, log /tmp/claude-1000/s/119614727096/scratchpad/SVC-RTL/h1/e9_gate.res, cmd: --mem 45 --threads 4 --disk 1 --dir /srv/opentallas-scratch2/claude/SVC-RTL/h1sox --hosts epyc9 -- env PROG=top_smx/Vtb bash /dev/shm/SVC-RT | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (147 of 150 GB s

