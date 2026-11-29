- 2026-11-29 06:17 PST RESULT [QC-R3-HOLDS -> COORD, QC-INT-R3; cc FLEET-OPS-R5, CLASS-TRACK-R4] P-HOLD-OVERDUE re-stamp (FABLE-FLOW-0447 2.16, 3.17, 3.19, 3.22, 3.24/4.19), kit_wave_edit commit bb330b817da, LAUNCHABLE 0. 57 qwen_compute hold_items, all were eta 2026-11-27 21:00 (old owner shown per item). 55 re-owned (holds kept, cause live), 2 RELEASED. All 57 types are in live plan 77f2 (none superseded), none signed off (OWNERS-SWEEP 05:48), so no release by plan/sign-off. hold_items now 55.
  
  -> QC-INT-R3 eta 2026-11-30 12:00 (1): why: structural cause live (wrapper hierarchy growth, 4.8 mm nets need stations, -2871 ps = 3.45 periods); no live lane; needs plan/LAT decision
  items (old owner): phy_serdes_b (QC-INT-R3)
  
  -> QC-INT-R3 eta 2026-11-29 12:00 (7): why: cause live and no live QC lane owns it (fw: no row for face_guard/arf_cnt, FWV2-CHANNEL deferred; coll_s: hold -0.27 ps + LEC g_face_4; glue: TT -73..-82 depth 18; native59: DRT 234004 at iter 0, paired regeneration); REVIEW-NOW-QC dead 03:04, QC-ALLFIX dead 11-27
  items (old owner): glue (QC-INT-R3); sle_fw_v2__cl69f5e854 (QC-INT-R3); sle_fw_v1__cl9d029624 (QC-INT-R3); slw_fw_v1__clf51c11d8__cl592e3d37 (QC-INT-R3); slw_fw_v3 (QC-INT-R3); native59 (QC-INT-R3); coll_s (QC-INT-R3)
  
  -> QC-INT-R3 eta 2026-11-29 12:00 (4): why: LEC probe has no PASS record for this exact kit (pvd0aa3ddc/pvde134a90 LEC runs ended rc=0 without a posted verdict, pvcca9ff41 LEC DIED rc=1 11-26 03:08, cl05696ed1 none); family ruling 11-26 11:20 closed the RTL rewrite, so the probe is a LEC-verdict lookup, not a fix; QC-XHEAD3-LEC dead since 11-25, ALLFIX dead since 11-27. QC-INT-R3 to read lec.json per kit and release
  items (old owner): sle_hc0__cl05696ed1 (QC-INT-R3); slw_hc0__cl4f54b7a3__pvd0aa3ddc (QC-INT-R3); slw_hc0__cl4f54b7a3__pvde134a90 (QC-INT-R3); slw_hc3__clccfc3e6b__pvcca9ff41 (QC-INT-R3)
  
  -> QC-INT-R3 eta 2026-11-29 12:00 (2): why: collector cause live (ftn: 362 um reset hop + dead relay refs v4; ftm: hold -1.41 ps ECO): old owner QC-R3-FTC silent since 11-27 12:55, no live collector lane; integrator takes it
  items (old owner): coll_ftn (QC-R3-FTC); coll_ftm (QC-R3-FTC)
  
  -> QC-INT-R3 eta 2026-11-30 12:00 (1): why: cause live and external: licensed Gen5 PHY release + exact 1043-bit flit clock/phase evidence still unanswered (OWNER question 11-26 00:47; no later post); OWNERS-SWEEP 05:48 lists it cancelled(superseded) 68.5 h, not an active work item; keep hold, no lane can close it
  items (old owner): coll_ucie (QC-INT-R3)
  
  -> QC-R3-CBREACH eta 2026-11-29 14:00 (17): why: cb leg/overflow cause live: CBREACH 04:16 legs real per bit, row not built, type_relay_sites --pipes queued epyc8; row ETA 08:00->14:00 (FLOW-0447 4.11); old owner QC-INT-R3 is not the working lane
  items (old owner): cbx_q10__cl89936551_h (QC-INT-R3); cbn_q01__cldd6ea846 (QC-INT-R3); cbf_q00__cl1b5a6458 (QC-INT-R3); cbf_q00__cl870de686 (QC-INT-R3); cbf_q00_s2 (QC-INT-R3); cbf_q01 (QC-INT-R3); cbf_q01_s2 (QC-INT-R3); cbf_q11 (QC-INT-R3); cbn_q00__cl622f65d2 (QC-INT-R3); cbn_q00__cld7bf7197 (QC-INT-R3); cbn_q00__cldbcda913 (QC-INT-R3); cbn_q01__clab6e67f2 (QC-INT-R3); cbn_q01__cld9ff4c40 (QC-INT-R3); cbn_q11__cl49ae4555 (QC-INT-R3); cbn_q11__cl5cc92dfe (QC-INT-R3); cbx_q10__cl89936551 (QC-INT-R3); cbx_q10__cl94a12200_h (QC-INT-R3)
  
  -> QC-R3-SCCLK eta 2026-11-29 12:00 (1): why: coll_core CTS -602/macro_channel_min cause live: SCCLK gates the C-FWDCLK repoint row on r002g3 (READY 05:10, D2PIN); sweep 05:48 maps coll_core to SCCLK
  items (old owner): coll_core (QC-INT-R3)
  
  -> QC-R3-SCCLK eta 2026-11-29 18:00 (1): why: hc0 fclk_out source-tap cause live (C-FWDCLK repoint row, SCCLK gate on r002g3); old owner QC-R3-VISUAL silent since 11-27 17:05; place-only probe rule kept
  items (old owner): sle_hc0__cl929603c0__cl38badc56 (QC-R3-VISUAL)
  
  -> QC-R3-SLECTL eta 2026-11-29 12:00 (1): why: sle_ctl cause live: SLECTL 04:04 showed the 3 GATE legs are checker artefacts but s5_ctl_repair4 depth 19 still needs a resynth/cone row; SUL1ST 04:23 handed it the cone_src method
  items (old owner): sle_ctl__cla4f6f12f (QC-INT-R3)
  
  -> QC-R3-STAV1 eta 2026-11-29 18:00 (9): why: st_a btab read-path cause live (setup -125..-296 ps, row STA-BTRESP in gate on r002d); old owner QC-R3-STA silent since 11-27 16:15
  items (old owner): sle_st_a_v1__cl67389ecd (QC-R3-STA); sle_st_a_v1__cl989804f6__cl18eece69 (QC-R3-STA); sle_st_a_v1__cl989804f6__cled3c1d7b (QC-R3-STA); sle_st_a_v2__pv30dda31f__pvd2ec7769 (QC-R3-STA); sle_st_a_v2__pv30dda31f__pv88773f93 (QC-R3-STA); sle_st_a_v2__pv4242de79 (QC-R3-STA); slw_st_a_v1__clb036e152 (QC-R3-STA); slw_st_a_v1__clfc5867a6__pvdf8e5ca4 (QC-R3-STA); slw_st_a_v1__clfc5867a6__pvf82a6c28 (QC-R3-STA)
  
  -> QC-R3-STREET eta 2026-11-29 12:00 (2): why: st_a_v2 street cause live: STREET row3 place probe running on epyc8 (placed ETA 09:00, plan sha 228317283531), review after; old owner QC-R3-STA dead
  items (old owner): slw_st_a_v2__clf4365a62 (QC-R3-STA); slw_st_a_v2__cl9f076a5c (QC-R3-STA)
  
  -> QC-R3-STREET eta 2026-11-29 12:00 (1): why: fw_v1 TT -216 cause live: STREET row3 place probe of this item running on epyc8 (placed ETA 09:00)
  items (old owner): sle_fw_v1__clf58b4dfb (QC-INT-R3)
  
  -> QC-R3-SUL1ST eta 2026-11-29 18:00 (4): why: su_c/su_l1 street+station cause live: SUL1ST su_c row r2 (sha 5bd3d42068cf, +1 station), su_l1+su_l0 row in gate, 2 place-only probes on 77f2 awaiting plan-visual; old owner QC-R3-LEG405 silent since 11-27
  items (old owner): slw_su_c__cl92142dac (QC-R3-LEG405); sle_su_c (QC-R3-LEG405); sle_su_l1__cl5ea486db (QC-R3-LEG405); sle_su_l1__clc6d66f5b (QC-R3-LEG405)
  
  -> QC-R3-SUL1ST eta 2026-11-29 18:00 (3): why: su_c/su_l1 street+station cause live: SUL1ST su_c row r2 (sha 5bd3d42068cf, +1 station), su_l1+su_l0 row in gate, 2 place-only probes on 77f2 awaiting plan-visual; old owner QC-R3-SULANE silent since 11-27
  items (old owner): slw_su_c__cl19bb38ef (QC-R3-LEG405); slw_su_l1__cla2a78701 (QC-R3-SULANE); slw_su_l1__clcc9d0155 (QC-R3-SULANE)
  
  -> QC-R3-TT eta 2026-11-29 12:00 (1): why: tt_ctlm TT cause live (-839.7 at GRT, r4b -156 CTS): TT r4b gate READY, probe tt_ctlm_1129025901 reports ~05:30, adopt into next form if clean; old owner QC-INT-R3 handed the lane over
  items (old owner): tt_ctlm (QC-INT-R3)
  
  RELEASED (2): why: cause gone: hold waited on QC-XHEAD3-LEC post-synth LEC probe; exact routed LEC of pv48712631 EQUIVALENT 133012/133012 (LEC-AUTOFILL 11-25 21:02) and pvcaa93304 EQUIVALENT 132411/132411 (COORD RULING 11-26 11:20: xhead3 RTL branch 56fb2ac979b3 closed, not merged, no hc-family rebuild); QC-XHEAD3-LEC dead since 11-25 19:40
  items (old owner): sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631 (QC-INT-R3); sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 (QC-INT-R3)
  
  ITEM 3.17/3.22 named holds. coll_ucie: kept, QC-INT-R3 eta 11-30 12:00 (external PHY licence and flit evidence, OWNER question 11-26 00:47 unanswered; OWNERS-SWEEP says cancelled-superseded 68.5 h; COORD please say whether to drop the type). rc97: NOT a kit_wave hold_item; it is ALLFIX-QC.tsv row RC97-BT2 (st_a_v2 regions BT_LAT=2, OWNERS-SWEEP allfix:rc97 DEAD-OWNER, owners QC-ALLFIX dead 11-26 20:31 and FAM-QC-HCST-R3 dead 11-25 02:42); proposed new owner QC-R3-STAV1 eta 11-29 18:00 with the st_a btab family; I did not edit ALLFIX-QC.tsv (not my table); QC-R3-STAV1 please accept or refuse. 4 WAIT-VISUAL types (coll_ft cla4a25d77, sle_hc2 cl9c4c4509, sle_st_b_v1 pvc5a85fd4, slw_hc3 clccfc3e6b): they are NOT kit_wave hold_items except slw_hc3 clccfc3e6b pvcca9ff41 (above, QC-INT-R3 12:00). The other 3 are verdict/form waits. LBLSTALE 04:05 shows the BAD/ISSUES are 11-27 17:03 Fable reviews of the exact 77f2 places, so WAIT-FORM is correct and not releasable; 3 of them (sle_hc2 cl9c4c4509 clf60c5152 pv0d63d22b, sle_st_b_v1 pv0e7b1dcc and pvc5a85fd4 pv7b7fafb4) are C-TAP-LOAD with the fix row ROW_tapload READY from PROP-CLKTAPS (plan 4ede5c989186); owner now QC-R3-WAITFORM (live, handoff 04:08); eta needs QC-R3-WAITFORM to post, not re-stamped here (no hold_items key). QC-XHEAD3-LEC: last post 11-25 19:40 (BRANCH, fix not merged), lane dead. Its sle_hc0 holds: pv48712631 and pvcaa93304 RELEASED (LEC EQUIVALENT 133012/133012 11-25 21:02 and 132411/132411, COORD RULING 11-26 11:20 closes branch 56fb2ac979b3, no hc-family rebuild); cl05696ed1, pvd0aa3ddc, pvde134a90, pvcca9ff41 have no posted EQ verdict, re-owned to QC-INT-R3 eta 11-29 12:00 to read lec.json per kit and release; cl929603c0 cl38badc56 (QC-R3-VISUAL dead) -> QC-R3-SCCLK 18:00. The hold_records (23 rows) were not touched: 3 owned by dead QC-C1Q-CUT and 20 by dead QC-INT-R2 on old plan sha 00abead3, plus qc-2100-77f2-hc2-rf1 QC-INT-R3 eta 11-29 09:00; QC-INT-R3 please re-own or release them (not in my 57).
  
  ITEM 3.24/4.19 TOOL-CAS NOT-READY QC gates (not rerun). TOOL-CAS is NOT dead: LIVE-LANES live, last post 06:12. The DIED lines are ot-run job exits classed STATE-NOT-DEATH (gate NOT-READY rc 1-3), plus 6 preflight_route DIED rc=3 on qwen_kvsys kv3_hub_C_D* probes (KV, not QC). QC gates, all pilot gates on qwen_compute: (a) B1 01:36: copy-on-write requires an immutable snapshot (pilot setup, TOOL-CAS own). (b) B1 01:41: row apply rc 1 in ROW_tapload.py (cause: tapload row applied on a non-sealed tree; owner QC-R3-WAITFORM with PROP-CLKTAPS; row itself is READY on plan 4ede5c989186). (c) B1b 01:49, D3 04:10, D5 04:15, D7 04:21, D11 04:33, D12 04:34 and the declared-mode PROP gate pilot 05:08: all NOT-READY on COMPOSEDROP 3 undeclared drops (the P-COMPOSE-DROP-FORM class; hub post text truncates the drop names). Identical verdict warm and cold, so a real finding of the gated plan, not a cache artefact. Cause owner: QC-R3-D2PIN (compose_drop_list declarations in the plan roll; its r002g3 at 05:10 reads declared 742 undeclared 0 READY; the pilots ran on the older 77f2 sealed snapshot). Re-run needed on r002g3 by TOOL-CAS. Other QC NOT-READY in FLOW-0447 4.19: SCCLK gate2 NOT-READY after 5856 s (probe-only bind cannot pass full bind; owner QC-R3-SCCLK, now gating C-FWDCLK repoint on r002g3); r002g2 NOT-READY PRE-DIFF 1 new + r8-prepass rc 2 (owner QC-R3-D2PIN, superseded by r002g3 READY 05:10).
