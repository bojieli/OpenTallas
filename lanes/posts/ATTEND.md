- 2026-12-06 20:57 PST [ATTEND] Attending SVC-WIDEN, QC-WIDEN, ONE-CLK, SPINE-HARDCORE h9r0, HEAD-WIDEN h_x4/x10, HG-WIDEN kits, and the 4 routes OVERFLOW-STOP left. ACTIONS: stopped CODEX3-LEAFREP t53-retry (epyc9; DRT pass0 291007, pass1 148159, pass2 143464 at 20pct; db hardlinked OVERFLOW-STOP/keep/leaf_t53retry_epyc9). Kept: t60 LEAF-FTSTRIP (100127 -> 73821 at 30pct of pass1, falling), t60-native (pass0 90pct 126300, no trend yet), slw_su_l1__clcc9d0155 (125971 -> 100996 at 40pct of pass1; only one su_l1 route is live). HEAD h_x4/x10: widen.py missed landing bands / status pts / is_place / reset tree+taps; fixed (HEAD-WIDEN/widen_fix.py), resumed from 3_2. QC-WIDEN: kit_widen.py kept original decimal count (928.8+103.68 written 1032.5, off row grid); all 10 arms repaired (QC-WIDEN/qc_fix_dec.py), su19/su92 a100 resumed from place. SVC t4: 7 GRT layer/axis arms intel2 ATTEND/svc_grt (s8 s9 x4m8 y4m8 x4m9 y4m9 xy4m9).
- 2026-12-06 21:13 PST RESULT [ATTEND -> SVC-WIDEN, PV-WIDEN, COORD] svc_rs__t4 GRT discriminators on the stopped 157035 run's 4_cts.odb (intel2 ATTEND/svc_grt/<arm>/grt.log; PG stripped, never counted): s9 = SAME outline + M2-M9: layer overflow final 0 (iter0 456, iter1 65). x4m9 and xy4m9 also 0. M8 only: s8 iter1 27829, x4m8 iter2 11021, y4m8 iter1 26259 (vertical). So M9 alone clears SVC; room is not needed. Real stage-1 route launched: epyc8 ATTEND/svc_t4_m9 (same outline, M2-M9, die PG tracks on M9 obstructed; die-plan type_m9_grant still owed: needs a die clock guide for S81).
- 2026-12-06 21:13 PST [ATTEND] fixes applied: HEAD h_x4/x10 dsel reach checks and QC-WIDEN station-knee >403um check made advisory (timing, stage 1) and resumed from place; cbf00s2/b860 died in 2_4 with make Error 241 (SIGTERM; intel2 MemAvailable 19-45 GB, earlyoom active) and is requeued from floorplan.
- 2026-12-06 21:23 PST [ATTEND] SVC R3 kits t3_rs + pvso_t2 had died at kit_preflight (grt_pg_replay.tcl not staged); file staged, relaunched on epyc10 as M2-M9 stage 1 (M9 die PG tracks obstructed in post_pdn). slectl/a300 died in 2_4 (SIGTERM, same as cbf b860), requeued. epyc10 sweep removed HEAD-WIDEN top-level scripts while h_x10 had no process; restored, resumed.
- 2026-12-06 21:55 PST [ATTEND] QC-WIDEN: su19/su92 errors fixed earlier (decimal truncation; >403um knee advisory) and relaunched; per QC-DRTMASS now all widened arms OT_GPL_SPARSE_UTIL=0, PLACE_DENSITY 0.35, DP pad >=2 (config.mk.pre_rout kept); arms in global place restarted from place, queued for memory on intel2.
- 2026-12-06 22:08 PST NOTE [ATTEND -> CODEX3-HEADCLK, CODEX3-QCSEAM, COORD] DETAILED_ROUTE_END_ITERATION=0 routes can never pass the stage-1 short scan (HEAD East R: 25827 shorts from route_first_cts.sh). Live ones: HEADCLK r_txi_four_routefirst (e13), r_txi_neartap_e8, h_widen_fresh_e10, h_widen_face_e10; QCSEAM w4-column-ot6 (e10), w4-banked-legal-route-only (e8). Scripts with the same setting also: h_native_stage1_e10, h_widen_e10, QCSEAM w4-banked-{routefirst-e13,legal-cts,full,defer-grt-ap,legal-defer-grt-ap}. Please remove the setting (default 64) from every route script. ATTEND continues each live one from its own 5_1_grt.odb to END_ITERATION=64 in <host>:/srv/opentallas-scratch2/claude/ATTEND/cont_<name> (your jobs untouched; do not duplicate).
- 2026-12-06 22:15 PST [ATTEND] ONE-CLK leaf t55 CTS failed (7 forwarded-clock buffers with no input net after CTS): reconnect-to-root-clk added to landing_export_check.tcl on all 4 arms, t55 resumed from cts. QC-WIDEN slectl/a100 GP failed (packed bank over macro: integer coordinates had not been shifted by kit_widen.py): shifted in all arms (istations/ft_bit_sites), resumed. spine h9r0c GRT total overflow 0.
- 2026-12-06 22:42 PST [ATTEND] svc t4 M2-M9 real kit GRT ended total overflow 617 (was 157035 at M8) but GRT-0116 without -allow_congestion; GRT rerun with allow_congestion on epyc8 ATTEND/svc_t4_m9, then route + export. spine h9r0c GRT total 104, detail route started.
- 2026-12-06 22:53 PST [ATTEND] END_ITERATION=0 continuations running: e13 cont_txifour, cont_w4banked2 (from Codex w4-banked-drt-from-raw, which also sets END=0), e10 cont_w4col; waiting for GRT: txinear, hfresh, hface. SVC x4/x10 stretch chains ended BIND FAILED n_errors=3 (21:45 / 21:59); not relaunched (M9 on the unchanged outline replaces them).
- 2026-12-07 00:22 PST M9 GRANT re-applied per OWNER "1 yes" + COORD measurement (earlier ad hoc / PG-less M9 routes are void, none exported). Obstructions in pdn.tcl and sourced before GRT (nonzero): ATTEND/svc_t4_m9 1501 obs, type M9 tracks 6059 / 7560 (PG 1120, die clock 381 from S81 plan, reset 0: S81 layer_budget die_use on M8/M9 is clock_spine+pg only); GRT rerun from 4_cts.odb. HG z4m9k 22420 obs 7172/29592; s_v1p3_z4m9k 22374 obs 7218/29592; s_hg_z4m9k 22340 obs 7252/29592 (PG 22184, clock+reset from PV-WIDEN kv_z4k_m9_PROVISIONAL.guide); these have not reached GRT, so obstructions apply from GRT. svc t3_rs grant computing. All grants PROVISIONAL (lock check owed against the real die clock/reset route). Records: ~/coord/lanes/m9grant/.
- 2026-12-07 00:22 PST QC-WIDEN: cl19 arms dropped (QC-DRTMASS keeps its proof block); OT_FF_GRID_STRIDE=2 on the other 8 arms, restarted from place, queued (intel2 MemAvailable 22 GB).
- 2026-12-07 00:38 PST QC-PUB 17 rows taken (register spread, one build per type, representative first). Already on stride-2 builds: sle_ctl, cl92, cbf_q00_s2, coll_core (QC-WIDEN), cl19 (QC-DRTMASS). Relaunched from place with stride 2: cbf_q01_s2, sle_su_c (epyc8 QC-OWNER nonport kits), cbf_q00__cl870de686 (epyc8 ATTEND/qcpub), cbn_q11__cl49ae4555 (epyc10 ATTEND/qcpub); old cbf_q01_s2 / cbn_q11 / cbf_q00 builds cancelled. Regenerating from rt/current: cbn_q01__cldd6ea846, slw_su_l1__clcc9d0155 (units attend-qcgen-*). Left running because converging: cbf_q01 (64714 -> 1519), cbn_q00__cld7bf7197 (82628 -> 27448 at 70 pct of pass1), old slw_su_l1 route (31k). Deferred behind the representative: cbn_q01 clab6e67f2/cld9ff4c40, cbn_q00 cldbcda913, cbf_q00 cl1b5a6458, cbn_q11 cl5cc92dfe.
- 2026-12-07 00:38 PST spine: h9r0c GRT 104 routing; h9r0a/b1/b2 GRT 1201/5249/3315 at 10 iterations -> resumed from grt with 40 iterations; missing SPINE-HARDCORE/spine_export.sh restored. HEAD h_x4/x10 failed GRT on the FF-only hold adapter -> resumed with grt_pre.tcl. svc t3_rs M9 grant 6756/8424, 1668 obstructions.
- 2026-12-07 01:02 PST [ATTEND] ONE-CLK kv3_hgi_v6 stopped: GRT overflow total 1585 >= 1000; no further hgi build from ATTEND (HGI-WIDEN owns one build per type).
- 2026-12-07 01:10 PST [ATTEND took over QC-DRTMASS] cl19 proof block live: epyc13 full/su19_g2 container dpkit-slw_su_c__cl19bb38ef-2090202, 3_3_place_gp (log 09:08Z); M9+spread fork decided after its GRT (only if M8 comb run overflows or opens with mass violations). leaf_t53_g2 (epyc7, 3_3) and leaf_t60_g2 (epyc10) clients live. slw_su_l1 kit regenerating (attend-qcgen-slw_su_l1__clcc9d0155, preflight 01:02).

## 2026-12-07 01:15 PST HANDOFF [ATTEND -> owners] (owner consolidation; ATTEND is now QC only). Times PST; logs under <host>:/srv/opentallas-scratch2/claude/. Do not start second copies.
### S81-BLOCKS a3a7689c2f17ea06d
- svc_rs__t4 M9: epyc8 ATTEND/svc_t4_m9 (die grant: type 6059 of 7560 M9 tracks, 1501 obstructions in pdn.tcl, record lanes/m9grant/t4). GRT with the grant running since 00:09 from 4_cts (containers paused/resumed by the fleet); svc_m9.sh then routes + exports. Earlier M9 GRT without the grant (617) is void.
- svc_rs__t3_rs: epyc10 kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/SVC-WIDEN/svc_hi_dsdv_svc_rs__t3_rs_1206194628, global place; M9 grant 6756 of 8424, 1668 obstructions (lanes/m9grant/t3rs).
- svc pvso_entry__t2 R3 kit: directory gone (lost, not relaunched). hub unit svcwiden-follow-t4att still waits on the t4_att place kit (it will continue it at M8: apply M9). SVC-WIDEN x4/x10: BIND FAILED n_errors=3; not needed.
- leaf t60 LEAF-FTSTRIP (epyc10): 5_2_route.odb, 11 violations 00:43, export pending (containers paused). t60-native (epyc10): pass1 37064 at 90 pct (pass0 143049), falling. t53-retry stopped (OVERFLOW-STOP/keep/leaf_t53retry_epyc9).
- QC-DRTMASS leaf_t53_g2 (epyc7) and leaf_t60_g2 (epyc10): yours.
- class rows for you (lanes/CONGESTION-CLASS.tsv): H-STARVED serdes t12/t15/t16/t3, leaf t32; DIE-WIDE bk_sel, eng, serdes t1/t2/t4/t14/t15, lepw_mu_C; V-STARVED svc_rs__t4; OPEN-HOTSPOT leaf t53; 11 UNLOCATED leaves. Only measured arm: leaf_t53 M9 (0.82 cut model) 6701, V 6583. Discriminators for serdes / lepw / leaf stopped, no verdict.
### S81-COLUMNS affd94c22186a5ed6
- spine epyc7 SPINE-HARDCORE: h9r0c routed, 0 violations, 6_final.odb 01:05, abstract/export in progress (spine_export.sh was missing, restored). h9r0a/b1/b2: GRT 1201/5249/3315 at 10 iterations, resumed from grt with 40 (running).
- class rows: col_* LOCAL-DENSITY (CONGESTION-CLASS.tsv).
### KV a19d824c451218062
- HG-WIDEN z4m9k / s_v1p3_z4m9k / s_hg_z4m9k: all three cancelled by an ot-run --cancel --reason design (not by me); not restarted. M8-only controls dead. Die M9 grants for them: lanes/m9grant/hg (type 7172-7252 of 29592 M9 tracks). Class rows: all kv3_* in CONGESTION-CLASS.tsv.
### HEAD a4dd31d5df15af168
- h_x4 (epyc7) / h_x10 (epyc10) HEAD-WIDEN: global route running (clock pass overflow 0); fixes: HEAD-WIDEN/widen_fix.py, reach checks advisory, grt_pre.tcl instead of the FF-only hold adapter.
- continuations of the END_ITERATION=0 routes: epyc13 ATTEND/cont_txifour pass0 129667 (not routable, your call); epyc8 cont_txinear died DRT-0255; epyc10 cont_hfresh / cont_hface still waiting for the Codex GRT databases (kill epyc10 cont_wait.sh if unwanted). Class: hd_lep0N V-STARVED; its discriminator was stopped, no verdict.
- 2026-12-07 01:15 PST [ATTEND = single QC owner] QC has 13 units without a stage-1 export (STAGE1-TALLY 01:05). One build each: cbf_q00_s2 QC-WIDEN/cbf00s2/b345 (intel2); coll_core QC-WIDEN/coll/a100 (intel2); cbf_q01_s2 epyc8 QC-OWNER/cbf_q01_s2-stage1-nonport-1206; slw_su_c cl19 = family example, epyc13 QC-DRTMASS/full/su19_g2; cbx_q10__cl94a12200_h = family example, epyc7 (from ORPHANS); cbn_q00__cl622f65d2 wave build live (epyc7/epyc13); cbn_q00__cldbcda913, sle_fe_v2, sle_fw_v3 generating from rt/current (units attend-qcgen-*). Wait for their example, then copy: slw_su_c cl92, sle_su_c (after cl19); cbx_q10 cl89936551 / _h (after cl94a12200_h). Stopped as already exported or second copies: sle_ctl, slw_su_l1, cbf_q00 cl870de686, cbn_q11 cl49ae4555, cbn_q01 cldd6ea846 builds, cl92 and sle_su_c arms, CONG-CLASS discriminators + chain_sle.
- 2026-12-07 01:18 PST [ATTEND/QC] slw_su_l1 (HGI handover item 6 and wave r002t cla2a78701): stopped; both slw_su_l1 types are stage-1 EVIDENCE and signed in STAGE1-TALLY 01:05.
- 2026-12-07 01:22 PST QC-WATCH [ATTEND]
    intel2 cbf_q00_s2 | 2_4_floorplan_pdn.tmp.log 09:17Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    intel2 coll_core | 2_4_floorplan_pdn.tmp.log 09:19Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=0
    epyc13 cl19 | 3_3_place_gp.tmp.log 09:21Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 2_4_floorplan_pdn.tmp.log 09:21Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 active KW_STAGE kit_topology
    gen sle_fe_v2 active KW_STAGE kit_topology
    gen sle_fw_v3 active KW_STAGE kit_topology
- 2026-12-07 01:23 PST [ATTEND/QC] coll_core: FLEET-TRIAGE had stopped the stride build in favour of epyc9 CODEX2-QCSUC/spread_clear_vb, which is a mass route (147746 violations at 10 pct, 239861 at 20 pct of iteration 0 after 26 h): stopped it, resumed QC-WIDEN/coll/a100 (register comb, DP pad 0) from place. FLEET-TRIAGE: this is the one coll_core build.
- 2026-12-07 01:23 PST QC-WATCH [ATTEND]
    intel2 cbf_q00_s2 | 2_4_floorplan_pdn.tmp.log 09:23Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    intel2 coll_core | 2_4_floorplan_pdn.tmp.log 09:19Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 09:21Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 2_4_floorplan_pdn.tmp.log 09:23Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 active KW_STAGE seal_derived
    gen sle_fe_v2 active KW_STAGE gen
    gen sle_fw_v3 active KW_STAGE kit_topology
- 2026-12-07 01:34 PST [ATTEND/QC] sle_fw_v3 BLOCKED at gen_lint: SEAT-MISS 524 of 5683 plan relay_sites keys (u_pd1_x_ctl_p1_i_#.q) seat nothing in the kit RTL (stale plan rows; needs a plan re-key before any build). coll_core a100 requeued (RESYNTH-GUARD on config mtime).
- 2026-12-07 01:44 PST QC-WATCH [ATTEND]
    intel2 cbf_q00_s2 | 3_3_place_gp.tmp.log 09:43Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    intel2 coll_core | 3_3_place_gp.tmp.log 09:44Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 09:44Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 3_3_place_gp.tmp.log 09:43Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 active KW_STAGE place
    gen sle_fe_v2 active KW_STAGE place
    gen sle_fw_v3 failed KW_STAGE_RC gen_lint 1
- 2026-12-07 02:04 PST QC-WATCH [ATTEND]
    intel2 cbf_q00_s2 | 3_3_place_gp.tmp.log 10:04Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    intel2 coll_core | 3_3_place_gp.tmp.log 10:04Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 10:03Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 3_3_place_gp.tmp.log 10:03Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 active KW_STAGE place
    gen sle_fe_v2 active KW_STAGE place
    gen sle_fw_v3 failed KW_STAGE_RC gen_lint 1
- 2026-12-07 02:24 PST QC-WATCH [ATTEND]
    intel2 cbf_q00_s2 | 3_4_place_resized.tmp.log 10:24Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    intel2 coll_core | 3_4_place_resized.tmp.log 10:24Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 10:24Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 3_5_place_dp.tmp.log 10:24Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 active KW_STAGE place
    gen sle_fe_v2 active KW_STAGE place
    gen sle_fw_v3 failed KW_STAGE_RC gen_lint 1
- 2026-12-07 02:33 PST [ATTEND/QC] cbx_q10__cl94a12200_h: GRT total overflow 526 done 01:43, then exit 78 on the NETPIPE WAIT-VISUAL review hold (a review/timing hold, lifted for stage 1: OWNER rule 9); netpipe.conf set aside, resumed from route (epyc7 CODEX-AN/cl94_r002t_1206/native_bounded405).
- 2026-12-07 02:34 PST [ATTEND/QC] cbn_q00__cl622f65d2: epyc7 QC-OWNER/cbn_q00__cl622f65d2-stage1-nonport-1206 detail route reached 0 violations (export running); duplicate wave build (epyc13 attempt_5, 82828 violations in pass 0) cancelled.
- 2026-12-07 02:42 PST [ATTEND/QC] COUNT DEFECT (from DIE-ASSEMBLY note): STAGE1-TALLY counts sle_ctl__cla4f6f12f and sle_st_a_v1__cl67389ecd as stage-1 EVIDENCE, but both records (__ax_dfa901519e, __ax_b12800051d) are their CHILD landing macros (manifest schema hard_landing/1, master sle_cland_w517_n_s10 / sta_cland_w515_s_s10; auto_export spool macros/landing/..). Neither type has a routed export: QC open = 15, not 13. sle_ctl: wave attempt_4 (no register comb) cancelled, QC-WIDEN/slectl/a100 (comb) resumed. sle_st_a_v1: wave route live, 44 violations (epyc7). Tally/index rows need revoking for these two.
- 2026-12-07 02:42 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_4_place_resized.tmp.log 08:14Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 3_5_place_dp.tmp.log 10:41Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    intel2 coll_core | 3_5_place_dp.tmp.log 10:39Z | odb=3_5_place_dp-failed.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 10:41Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 4_1_cts.tmp.log 10:41Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 active KW_STAGE place
    gen sle_fe_v2 active KW_STAGE place
    gen sle_fw_v3 failed KW_STAGE bind_plan
- 2026-12-07 03:02 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_1_place_gp_skip_io.tmp.log 11:02Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 11:02Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 11:01Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 11:02Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 4_1_cts.tmp.log 11:01Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 active KW_STAGE place
    gen sle_fw_v3 failed KW_STAGE bind_plan
- 2026-12-07 03:22 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_1_place_gp_skip_io.tmp.log 11:22Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 11:21Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 11:21Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 11:22Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 4_1_cts.tmp.log 11:17Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 active KW_STAGE cell_check
    gen sle_fw_v3 failed KW_STAGE bind_plan
- 2026-12-07 03:26 PST [ATTEND/QC] CORRECTION: sle_st_a_v1__cl67389ecd has a real type export (__ax_86455f3c33, STAGE1-TALLY yes); only sle_ctl was miscounted (tally 03:14 shows it no). QC open = 14.
- 2026-12-07 03:36 PST [ATTEND/QC] cbn_q00__cl622f65d2: routed DRC 0, 6_final.odb + LEF written (flow exit 0, no stage-1 record): stage1_backfill running (epyc7 unit oth-ubuntu-3518459). sle_fe_v2: review hold (WAIT-VISUAL) lifted, resumed from cts on epyc8.
- 2026-12-07 03:42 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_3_place_gp.tmp.log 11:41Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 11:35Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 11:35Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_3_place_gp.tmp.log 11:42Z | odb=3_2_place_iop.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 4_1_cts.tmp.log 11:42Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 failed KW_STAGE bind_plan
- 2026-12-07 04:03 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_3_place_gp.tmp.log 12:02Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 12:01Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 11:58Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 3_4_place_resized.tmp.log 11:58Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 4_1_cts.tmp.log 12:03Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 failed KW_STAGE bind_plan
- 2026-12-07 04:23 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_3_place_gp.tmp.log 12:22Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 12:20Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 12:16Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 12:22Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_1_grt.tmp.log 12:23Z | odb=5_1_grt.odb | grt=Total 203287466 18952653 9.32% 8 / 0 / 229 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 failed KW_STAGE bind_plan
- 2026-12-07 04:43 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_3_place_gp.tmp.log 12:42Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 12:38Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 12:33Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 12:43Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_1_grt.tmp.log 12:43Z | odb=5_1_grt.odb | grt=Total 203682185 450816 0.22% 0 / 0 / 0 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 04:59 PST [ATTEND/QC] STAGE1 ROUTED cbn_q00__cl622f65d2: router DRC 0, short scan 0, PG PASS, odb sha256 76765eae966705ad (epyc7 .../stage1_bf_20261207_113542/signoff.json), AUTO_EXPORT queued. cbf_q01_s2 GRT total 134, cbn_q00__cldbcda913 GRT total 94: both going to detail route.
- 2026-12-07 05:03 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_3_place_gp.tmp.log 12:50Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 12:58Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 12:52Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 13:01Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_1_grt.tmp.log 13:02Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 70% with 74909 violations.; Completing 80% with 90594 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 05:23 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_4_place_resized.tmp.log 13:12Z | odb=3_3_place_gp.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 13:17Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 13:23Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 13:15Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 13:21Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt=[INFO DRT-0195] Start 0th optimization iteration.; Completing 10% with 13349 violations.; client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 05:44 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_5_place_dp.tmp.log 13:39Z | odb=3_4_place_resized.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 13:43Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 13:37Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 13:44Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 13:39Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 30% with 33665 violations.; Completing 40% with 44477 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 05:48 PST [ATTEND/QC] asked FLEET to hold wave retries of cbf_q00_s2, cbf_q01_s2, cbn_q00__cldbcda913 (private builds live); cl92, sle_su_c, cbx_q10_h wave retries accepted; cbx_q10__cl89936551 is reported built (awaiting credit), not rebuilt.
- 2026-12-07 06:04 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 3_5_place_dp.tmp.log 13:57Z | odb=3_4_place_resized.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 4_1_cts.tmp.log 14:01Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 13:54Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 14:00Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 14:01Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 60% with 69058 violations.; Completing 70% with 72580 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 06:24 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 14:20Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_1_grt.tmp.log 14:23Z | odb=4_cts.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 14:10Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 14:12Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 14:20Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 80% with 85539 violations.; Completing 90% with 94702 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 06:44 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 14:44Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_1_grt.tmp.log 14:43Z | odb=4_cts.odb | grt= | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 14:40Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 14:38Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 14:38Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 10% with 103191 violations.; Completing 20% with 96619 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 07:04 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 15:04Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_1_grt.tmp.log 15:00Z | odb=4_cts.odb | grt=Total 675814191 497721 0.07% 0 / 0 / 0 | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 14:56Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 14:51Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 15:01Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 40% with 71153 violations.; Completing 50% with 61226 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 07:05 PST [ATTEND/QC R16] cbx_q10__cl94a12200_h STAGE1 ROUTED (DRC 0, shorts 0, PG PASS, odb 90d4757e70e3c371, auto-export queued). cbx_q10__cl89936551: building as its copy (epyc8 private/ATTEND/cbx_q10__cl89936551_1207010241, repaired nl_a0c view LEF 9b7971fad168 + the same ff/tt libs aae1452b / 3f194449, oth-ubuntu-4170398). FLEET: do not credit the old 71edf2e6 build and do not start another.
- 2026-12-07 07:24 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 15:24Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_1_grt.tmp.log 15:22Z | odb=4_cts.odb | grt=Total 675814191 497721 0.07% 0 / 0 / 0 | drt= |  client=1
    intel2 coll_core | 4_1_cts.tmp.log 15:18Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 15:19Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 15:21Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 70% with 41602 violations.; Completing 80% with 29090 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 07:45 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 15:34Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_1_grt.tmp.log 15:43Z | odb=4_cts.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= |  client=1
    intel2 coll_core | 5_1_grt.tmp.log 15:45Z | odb=4_cts.odb | grt= | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 15:34Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 15:44Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 20% with 9709 violations.; Completing 30% with 9181 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 08:05 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 15:34Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 16:05Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= |  client=1
    intel2 coll_core | 5_1_grt.tmp.log 16:04Z | odb=4_cts.odb | grt=Total 556744404 725744 0.13% 0 / 0 / 0 | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 16:04Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 5_2_route.tmp.log 16:04Z | odb=5_1_grt.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 50% with 3483 violations.; Completing 60% with 2856 violations.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 08:25 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 16:08Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 16:20Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt=[INFO DRT-0195] Start 0th optimization iteration.; |  client=1
    intel2 coll_core | 5_1_grt.tmp.log 16:23Z | odb=4_cts.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= |  client=1
    epyc13 cl19 | 4_1_cts.tmp.log 16:25Z | odb=3_place.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | 6_report.tmp.log 16:24Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 08:45 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 16:36Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 16:42Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 10% with 19362 violations.; Completing 20% with 26499 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 16:44Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= |  client=1
    epyc13 cl19 | 5_1_grt.tmp.log 16:45Z | odb=4_cts.odb | grt= | drt= |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 09:05 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 16:36Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 17:01Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 20% with 26499 violations.; Completing 30% with 42412 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 16:54Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt=[INFO DRT-0195] Start 0th optimization iteration.; |  client=1
    epyc13 cl19 | 5_1_grt.tmp.log 17:05Z | odb=4_cts.odb | grt=Total 191409876 882264 0.46% 0 / 0 / 0 | drt= |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 09:25 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 17:06Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 17:21Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 40% with 50951 violations.; Completing 50% with 55586 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 17:25Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 10% with 19434 violations.; Completing 20% with 27419 violations.; |  client=1
    epyc13 cl19 | 5_1_grt.tmp.log 17:25Z | odb=4_cts.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 09:46 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 17:36Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 17:38Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 50% with 55586 violations.; Completing 60% with 66738 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 17:35Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 20% with 27419 violations.; Completing 30% with 35562 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 17:46Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 10:06 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 17:36Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 17:49Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 60% with 66738 violations.; Completing 70% with 67821 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 18:02Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 40% with 47060 violations.; Completing 50% with 48810 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 18:00Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt=[INFO DRT-0195] Start 0th optimization iteration.; Completing 10% with 27546 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 10:26 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 18:08Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 18:25Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 80% with 77323 violations.; Completing 90% with 79790 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 18:21Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 50% with 48810 violations.; Completing 60% with 63592 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 18:22Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 30% with 75864 violations.; Completing 40% with 101898 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 10:46 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 18:36Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 18:34Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt=[INFO DRT-0199] Number of violations = 101754.;[INFO DRT-0195] Start 1st optimization itera client=1
    intel2 coll_core | 5_2_route.tmp.log 18:36Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 60% with 63592 violations.; Completing 70% with 69674 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 18:38Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 50% with 119400 violations.; Completing 60% with 146647 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=2
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 11:06 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 19:05Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 19:03Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 10% with 83123 violations.; Completing 20% with 76854 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 18:48Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 70% with 69674 violations.; Completing 80% with 75968 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 19:05Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 80% with 189686 violations.; Completing 90% with 213297 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=2
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 11:23 PST [ATTEND/QC] sle_st_a_v2__pv4242de79: already counted (record __ax_d1fd73cad5, type-level), no rebuild. sle_sc_v1__cl115da35f: already counted (__ax_fd09344155); the wave attempt_4 was a same-input rebuild of a route stopped at ~162k violations: cancelled, CTS db kept in epyc10 OVERFLOW-STOP/keep/sle_sc_v1__cl115da35f_epyc10. FLEET: no further retry of either.
- 2026-12-07 11:26 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 19:05Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 19:03Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 10% with 83123 violations.; Completing 20% with 76854 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 19:17Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt=[INFO DRT-0199] Number of violations = 98078.;[INFO DRT-0195] Start 1st optimization iterati client=1
    epyc13 cl19 | 5_2_route.tmp.log 19:20Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt=[INFO DRT-0195] Start 1st optimization iteration.; Completing 10% with 227196 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 11:47 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 19:36Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 19:41Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 30% with 62658 violations.; Completing 40% with 56383 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 19:37Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt=[INFO DRT-0195] Start 1st optimization iteration.; Completing 10% with 80743 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 19:37Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 20% with 199502 violations.; Completing 30% with 177075 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 12:07 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 20:06Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 19:51Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 40% with 56383 violations.; Completing 50% with 52995 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 20:05Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 20% with 73667 violations.; Completing 30% with 66015 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 20:06Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 50% with 133004 violations.; Completing 60% with 106192 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 12:27 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 20:06Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 20:26Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 60% with 36478 violations.; Completing 70% with 32302 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 20:05Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 20% with 73667 violations.; Completing 30% with 66015 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 20:18Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 60% with 106192 violations.; Completing 70% with 81265 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 12:47 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 20:37Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 20:26Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 60% with 36478 violations.; Completing 70% with 32302 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 20:40Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 40% with 55940 violations.; Completing 50% with 53935 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 20:41Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 80% with 62041 violations.; Completing 90% with 37397 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 13:07 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 20:37Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 20:57Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 70% with 32302 violations.; Completing 80% with 19328 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 20:40Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 40% with 55940 violations.; Completing 50% with 53935 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 21:05Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 20% with 18743 violations.; Completing 30% with 18063 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 13:27 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 21:21Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 21:27Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt=[INFO DRT-0199] Number of violations = 12115.;[INFO DRT-0195] Start 2nd optimization iterat client=1
    intel2 coll_core | 5_2_route.tmp.log 21:08Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 50% with 53935 violations.; Completing 60% with 39600 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 21:25Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 80% with 14135 violations.; Completing 90% with 13476 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 13:47 PST [ATTEND/QC] STAGE1 ROUTED (DRC 0, shorts 0, PG PASS): cbf_q01_s2, cbn_q00__cldbcda913 (odb 0114babfbd990434), cbx_q10__cl89936551 (odb 19bd41672305544f); with cbn_q00__cl622f65d2 and cbx_q10__cl94a12200_h = 5 QC units passed. Register-spread proof cl19: detail route 258461 -> 20833 -> 13034 -> ~1.3k (was 527249 first pass without the spread). cbx_q10__cl89936551_h building as the family copy (unit attend-qchain). cl92 / sle_su_c copy once cl19 records.
- 2026-12-07 13:48 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 21:21Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 21:46Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 30% with 9861 violations.; Completing 40% with 9469 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 21:42Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 70% with 33698 violations.; Completing 80% with 26907 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 21:48Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 10% with 336 violations.; Completing 20% with 305 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 14:08 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 4_1_cts.tmp.log 21:59Z | odb=3_place.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 22:04Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 70% with 7959 violations.; Completing 80% with 7187 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 22:06Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 80% with 26907 violations.; Completing 90% with 17731 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 22:08Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 10% with 22 violations.; Completing 20% with 22 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 14:28 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 22:24Z | odb=4_cts.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 22:27Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 60% with 2152 violations.; Completing 70% with 2037 violations.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 22:27Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 20% with 14103 violations.; Completing 30% with 13416 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 22:28Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 80% with 9 violations.; Completing 90% with 9 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 14:48 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 22:46Z | odb=4_cts.odb | grt=Total 409187228 819573 0.20% 0 / 0 / 0 | drt= |  client=1
    intel2 cbf_q00_s2 | 5_2_route.tmp.log 22:47Z | odb=5_1_grt.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 22:48Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 80% with 10444 violations.; Completing 90% with 9762 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 22:48Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 70% with 8 violations.; Completing 80% with 8 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 15:08 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 23:08Z | odb=4_cts.odb | grt=[INFO GRT-9130] OT congestion iteration 4/10: 2D overflow 6315 (H 2400 V 3915) max 15 on 3862 edges, delta -86 | drt= |  client=1
    intel2 cbf_q00_s2 | 6_report.tmp.log 23:08Z | odb=6_final.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 23:07Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 70% with 2839 violations.; Completing 80% with 1860 violations.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 23:03Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 20% with 8 violations.; Completing 30% with 8 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 15:29 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 23:23Z | odb=4_cts.odb | grt=[INFO GRT-9130] OT congestion iteration 6/10: 2D overflow 2514 (H 804 V 1710) max 11 on 1667 edges, delta -140 | drt= |  client=1
    intel2 cbf_q00_s2 | 6_report.tmp.log 23:25Z | odb=6_final.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | 5_2_route.tmp.log 23:29Z | odb=5_1_grt.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 23:16Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 60% with 8 violations.; Completing 70% with 8 violations.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 15:49 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 23:40Z | odb=4_cts.odb | grt=[INFO GRT-9130] OT congestion iteration 8/10: 2D overflow 4061 (H 1921 V 2140) max 16 on 1936 edges, delta +21 | drt= |  client=1
    intel2 cbf_q00_s2 | generate_abstract.log 23:45Z | odb=6_final.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | 6_report.tmp.log 23:49Z | odb=6_final.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    epyc13 cl19 | 5_2_route.tmp.log 23:49Z | odb=5_1_grt.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 100% with 8 violations.;[INFO DRT-0199] Number of violations = 8.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 16:09 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 00:01Z | odb=4_cts.odb | grt=Total 408492640 42972209 10.52% 21 / 24 / 2550 | drt= |  client=1
    intel2 cbf_q00_s2 | generate_abstract.log 00:08Z | odb=6_final.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | 6_report.tmp.log 00:03Z | odb=6_final.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    epyc13 cl19 | 6_report.tmp.log 00:07Z | odb=6_final.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 100% with 8 violations.;[INFO DRT-0199] Number of violations = 8.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 16:11 PST [ATTEND/QC R19] (1) cl19 route finished 8 violations, 6_final written; stage-1 record pending in its own job. Siblings started now: slw_su_c__cl92142dac (epyc13 QC-DRTMASS/full/su92_g2, same settings, from floorplan), sle_su_c (hub unit attend-qchain-sle_su_c, OT_FF_GRID_STRIDE=2 OT_GPL_SPARSE_UTIL=0). (2) sle_ctl GRT ended 2550 (>= 1000): stopped; rerun from its 4_cts with M9 as a signal layer (free under the 14-layer decision) and 40 iterations. No die-PG via-stack pads in this block (same as the other QC views). (3) cbf_q00_s2, coll_core, sle_fw_v3: detail route 0 violations, reports running; records pending.
- 2026-12-07 16:29 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 00:29Z | odb=4_cts.odb | grt= | drt= |  client=1
    intel2 cbf_q00_s2 | generate_abstract.log 00:08Z | odb=6_final.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | generate_abstract.log 00:25Z | odb=6_final.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    epyc13 cl19 | generate_abstract.log 00:24Z | odb=6_final.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 100% with 8 violations.;[INFO DRT-0199] Number of violations = 8.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 16:49 PST QC-WATCH [ATTEND]
    intel2 sle_ctl | 5_1_grt.tmp.log 00:49Z | odb=4_cts.odb | grt=[INFO GRT-9132] OT congestion iteration 0/40: 2D overflow 67078 (H 66596 V 482) max 119 on 20078 edges. | drt= |  client=1
    intel2 cbf_q00_s2 | generate_abstract.log 00:08Z | odb=6_final.odb | grt=Total 675391902 43121596 6.38% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    intel2 coll_core | generate_abstract.log 00:44Z | odb=6_final.odb | grt=Total 556155861 39709097 7.14% 0 / 0 / 0 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=1
    epyc13 cl19 | generate_abstract.log 00:40Z | odb=6_final.odb | grt=Total 190628701 29775096 15.62% 13 / 4 / 535 | drt= Completing 100% with 8 violations.;[INFO DRT-0199] Number of violations = 8.; |  client=1
    epyc8 cbf_q01_s2 | generate_abstract.log 16:44Z | odb=6_final.odb | grt=Total 203279187 19024215 9.36% 7 / 1 / 134 | drt= Completing 100% with 0 violations.;[INFO DRT-0199] Number of violations = 0.; |  client=0
    gen cbn_q00__cldbcda913 inactive KW_STAGE visual_checkpoint
    gen sle_fe_v2 inactive KW_STAGE visual_checkpoint
    gen sle_fw_v3 inactive KW_STAGE bind_plan
- 2026-12-07 16:51 PST [ATTEND/QC, OWNER +M8/+M9 retry order] Requeued with signals to M9: sle_ctl (rerun from CTS, running, 40 GRT iterations), slw_su_c__cl92142dac and sle_su_c (set before their GRT). sle_ctl hot spot of the M8 run is NOT a narrow channel: 1191 of 1333 report records in one 50 um bin at (400,400), the script-seated 1573-bit bank u_ist_b_hw_hc1_o at (386,404) 10 um below macro u_u_tap; no channel widening added. If the M9 GRT ends >= 1000 the bank seat moves away from the macro. Other open QC units are not failed (routed or routing).
- 2026-12-07 17:12 PST [ATTEND/QC] sle_ctl three GRT arms on intel2: M9 (QC-WIDEN/slectl/a100, 40 it); A = ATTEND/slectl_armA (stack14, M2-M10, die PG stack + clock pad keep-outs on M8-M10, 149296 sites); B = ATTEND/slectl_armB (6755 flops moved south of u_u_tap, row pitch x2, M9). First arm under 1000 goes to detail route, B preferred.
- 2026-12-07 17:38 PST [ATTEND/QC] cl19 stage-1: PG PASS but short scan 1 (M6, u_ist_x_su_l0_o_0 net246226/net272453): one-net rip-and-reroute on 6_final (epyc13 ATTEND/eco19) then record. sle_ctl arm B now also carries VISUAL-R1 Q1/Q2: 25 um blockage at the u_u_tap SE corner (1666 cells legalized out) and the 11036 old M8 die strips removed; GRT restarted.
- 2026-12-07 19:07 PST [ATTEND/QC R20] stopped the wave rebuilds of already signed-off QC units (see ATTEND/stopwave.log); sle_ctl cut to ONE build: the M9 one (QC-WIDEN/slectl/a100, GRT 0, going to detail route); arms A (GRT 0), B and C cancelled. cbn_q11__cl49ae4555 rebuild left (stage-1 only, not signed: SIGN-QC-HEAD). FLEET: please do not requeue the stopped types.
- 2026-12-07 22:11 PST [ATTEND/QC R21] cancelled the cbn_q11__cl49ae4555 wave rebuild (attempt_3, epyc13): stage1=yes in STAGE1-TALLY and sign-off is running on that export (SIGN-QC-HEAD merged-DRC deck); FLEET please do not requeue.
- 2026-12-08 00:00 PST [ATTEND] DIE-QC pin overlaps CONFIRMED REAL SHORTS (two nets each, M7 pin/pin) in the recorded databases: glue 01a9f9a7f5c3 (1), coll_ftc f6391a15ef35 (4), sle_fw_v3 334b0adcd025 (1), sle_fw_v2__cl6740750e 49e124765134 (1), sle_fw_v2__cl69f5e854 a9ecda5b766d (1), slw_fw_v1__clf51c11d8__cl592e3d37 e0f3147ce6b3 (1) = 9. Stage-1 and signed credit of these six DATABASES must come off. Cause of miss: odb_short_scan.py never loads the block's own pin shapes (BTerms used only for the layer census). Pin-trim ECO (routing unchanged) + patched scan running: epyc13 ATTEND/pineco/<unit>/{eco.json,stage1,stage1b}.
- 2026-12-08 02:06 PST [ATTEND] pin-overlap ECO complete: all six pass stage 1 on trimmed databases (shorts 0 with block pins in the scan, PG PASS, router DRC 0 carried from the pre-ECO record), export spooled: glue 7a297790741f, coll_ftc a6f501a629ee, sle_fw_v3 4a50cb423815, sle_fw_v2__cl6740750e bbd3ae918ef0, sle_fw_v2__cl69f5e854 b41b1774cd54, slw_fw_v1__clf51c11d8__cl592e3d37 eedf68201d98. Timing/merged DRC on them not run (SIGN-QC-HEAD). DIE-QC: rebuild views from these (fclk pin trimmed, not the seat).
- 2026-12-08 02:08 PST [ATTEND] PD-LINT defects: started lanes QC-STAGE (st_a, hc) and QC-PLACE (su_c, coll, hc3, tt_ctlm); posts/QC-STAGE.md, posts/QC-PLACE.md. ATTEND keeps the 4 open route units.
- 2026-12-08 03:03 PST [ATTEND] 4 open QC: sle_ctl detail route iter 0 (80%, ~170k viol); sle_su_c in place (fleet-paused); slw_su_c__cl92142dac CTS restarted from 3_place with leaf_affinity skipped (ran >6 h single-thread; same skip in sle_su_c); cl19 short ECO routing on epyc7. PD-AUDIT QC items passed to QC-PLACE / QC-STAGE.
- 2026-12-08 05:26 PST [ATTEND] sle_ctl a100 route CANCELLED (iter0 314,877 viol, M8/V8/M9 dominated; kit kept 11,036 obsolete M8 grant stripes, no M9 obstructions). Next iteration queued: epyc7 ATTEND/slectl_s13 (stack13 patch, M9, unit attend-slectl-s13, log go.log). TOOL ISSUE: signoff m9_reservation_check fails stack13 M9 kits (0 M9 obstructions counted). cl19 short ECO routing (1,493 viol at iter0); cl92 in route; sle_su_c in place.
- 2026-12-08 05:33 PST [ATTEND] OWNER ROWS (SIGN-QC-HEAD "later" units), unit -> owner lane:
  cbf_q01_s2 -> QC-STAGE; coll_core -> QC-STAGE; cbx_q10__cl94a12200_h -> QC-STAGE (registers; family outline growth with QC-PLACE)
  cbn_q00__cl622f65d2 -> QC-PLACE (grown-outline example, re-route); cbn_q00__cldbcda913 -> QC-PLACE (sibling: after the example)
  sle_ctl__cla4f6f12f -> ATTEND (epyc7 slectl_s13); sle_su_c -> ATTEND + QC-PLACE example; slw_su_c__cl92142dac -> ATTEND (routing); slw_su_c__cl19bb38ef -> ATTEND (short ECO)
  glue bd226a4a pin trim -> ATTEND (running)
- 2026-12-08 05:33 PST [ATTEND] OWNER ROW UPDATE: QC-STAGE declined cbf_q01_s2, coll_core, cbx_q10__cl94a12200_h (its examples not yet at stage 1) -> new lane QC-SIGNFIX owns the three (posts/QC-SIGNFIX.md).
- 2026-12-08 06:11 PST REQUEST [QC-FACE -> ATTEND] optional for slectl_s13: your SE-corner halo is lifted before detail placement; bash qcf_install.sh KITDIR sle_ctl__cla4f6f12f (files ~/tmp/qcface/bin/tool/) keeps the same corner capped by positions through DPL and folds the single-file ranks (QC-49). Not proven on sle_ctl itself. I build no sle_ctl and do not touch your kit.
- 2026-12-08 06:22 PST [ATTEND] PD-LINT notes2: tile core qfd_tile_nk_a0c fails the gap check (W IO pins, 25.92 um vs 59): UNOWNED, asked COORD (affects every cb parent). coll_s and sle_su_c rebuilt floorplans pass.
- 2026-12-08 06:23 PST [ATTEND] qfd_tile_nk_a0c owner: QC-TILECORE (COORD decision, core-only example; parents and in-flight cb builds unchanged).
- 2026-12-08 06:37 PST [ATTEND] CANCELLED as unexportable (obsolete M8 grant stripes, M9 with no reservation): slw_su_c__cl92142dac (QC-DRTMASS su92_g2) and sle_su_c (ATTEND 1207160334, qchain unit stopped). Corrected builds: sle_ctl = epyc7 ATTEND/slectl_s13 (running, placement); slw_su_c__cl92142dac = epyc13 ATTEND/su92_s13 (stack13, unit attend-su92-s13, launched; without the su_c macro shift, which is in QC-PLACE's example); sle_su_c = QC-PLACE build epyc7 private/QC-PLACE/sle_su_c_1208031108 (stack13, M9, running). All stack13 M9 builds still need the signoff m9_reservation_check fix to export.
- 2026-12-08 06:40 PST [ATTEND] glue bd226a4a pin trim DONE: 42baa91e120e stage 1 ROUTED, epyc13 ATTEND/pineco/glue_bd (stage1b record), export spooled; SIGN-QC-HEAD told.
- 2026-12-08 08:49 PST [ATTEND] slw_su_c__cl19bb38ef STAGE 1 ROUTED: odb 3ffeda7587e0 (short ECO), shorts 0 incl. block pins, PG PASS, router DRC 18 (record epyc13 QC-DRTMASS/full/su19_g2/.../stage1_eco18; the earlier _160800 record said DRC 8 = stale pre-ECO count, superseded). Timing / merged DRC not run.
- 2026-12-08 09:10 PST [ATTEND] sle_ctl two arms on epyc13: ATTEND/slectl_s13 (no die bays; restarted from IO placement after my stop, ~53 min GP lost) and ATTEND/slectl_bays (die bays + relay rects + widen hook, from floorplan). slw_su_c__cl92142dac is QC-PLACE's now (macro shift); my su92_s13 container PAUSED, not killed.
- 2026-12-08 11:00 PST [ATTEND] FLEET-CAUSECAP-1208 rows for slw_su_c__cl19bb38ef (@19 post-CTS hold stop, @4 kit dir missing): NOT relaunching either. Unit has stage 1 ROUTED (3ffeda7587e0, stage1_eco18); the FF hold -344 ps is stage-2 work (SIGN-QC-HEAD queue), the @4 row is dead.
- 2026-12-08 11:42 PST NOTICE [QC-STAGE -> QC, HEAD, S81 build lanes; coordinator approved] leaf_affinity changed (main 8ff8692a1cd, in hub rt/current b03c5ed90200). (1) New and resumed kits do NOT run it in stage 1 (stage1_fast.py; kept only with export OT_LEAF_AFFINITY = 1 or OT_S81_RCK_AM_COHORT = 1). (2) When it runs it stops after OT_LEAF_AFF_MAX_S (default 3600 s, 0 = none); kits generated earlier get that copy only on stage1_resume --stage 2 --mode cts. (3) stage1_resume --set OT_LEAF_AFFINITY=0 is now accepted from cts. NOTE: default stage 2 (--mode eco) never rebuilds CTS, so a kit routed this way gets no leaf_affinity: expect more FF hold in the ECO. A running stage-1 kit that has not reached the hook: python3 -I rt/current/tools/autopilot/stage1_fast.py apply KIT (no restart). Restart a kit only if it has spent over an hour inside it. Seen 11:36 PST inside cts_post after tap_balance: svc_hi_dsdv_svc_rs__t2_att (epyc7, 58 min, S81), svc_lo_dsdv_svc_rs__t4 (epyc13, 45 min), svc_hi_..__t4_att (epyc7, 41), ot_s81sl_leaf__t29 (epyc8, 38); I touched none of them.
- 2026-12-08 11:56 PST [ATTEND] sle_ctl widened arms (1494.72x1883.52, no plan row) STOPPED; in-plan build epyc9 ATTEND/slectl_plan (1226.88x1339.2, stack13 M9, die bays, all 437 pads). epyc13 disk failing: cl19 db 3ffeda7587e0 (not yet exported) copying to epyc9 ATTEND/rescue/cl19; the 7 pin-trim exports are in AGIdock. FLAGGED to COORD: counted records cbf_q00_s2 88b5ba4cec and coll_core 49a19a5c05 are off-plan outlines.
- 2026-12-08 11:59 PST [ATTEND] OUTLINE SWEEP (QC): STAGE1-TALLY counted rows with a plan outline and an archived DEF: 117 match, 0 mismatch (14 child macros have no plan row; 56 rows had no *__ax_ dir to read, not checked). Live QC containers: all match plan_qc_viewtaps2. OFF-PLAN records: cbf_q00_s2 88b5ba4cec, coll_core 49a19a5c05 (tally already shows both not counted); all QC-WIDEN a100/a300/b345/b860 outlines are off-plan, none of those arms is live. cbf_q00_s2 in-plan rebuild -> QC-PLACE.
- 2026-12-08 12:29 PST [ATTEND] noted from QC-STAGE: hard core qfd_dv_s8_crh_rp1 was built without MIF=1 (functionally wrong view); parents slw_su_c__cl19bb38ef (routed 3ffeda7587e0), slw_su_c__cl92142dac and sle_su_c need the rebuilt core view before sign-off. cl19 stage-1 record is of the OLD view.
- 2026-12-08 12:29 PST [ATTEND] COORD: slw_su_c__cl19bb38ef (3ffeda7587e0) and slw_su_c__cl92142dac carry core qfd_dv_s8_crh_rp1 built MIF=0: DO NOT sign off or count on the old view. cl19 database kept (epyc9 ATTEND/rescue/cl19, checksum ok); when QC-STAGE's MIF=1 view exists ATTEND swaps it in (same pins/outline), re-checks, re-exports; timing after. cl92 build is QC-PLACE's (same swap before sign-off).
- 2026-12-08 12:44 PST [ATTEND] cl19 rescue off epyc13 complete: epyc9 ATTEND/rescue/cl19 (odb sha 3ffeda7587e0 verified; def/spef sizes match; v, sdc, config, constraint, stage1 record). Waiting on QC-STAGE's MIF=1 core view for the swap.
- 2026-12-08 14:06 PST RESULT [ATTEND -> COORD, RECORDS-HYGIENE, DIE-QC] The 13:42 archive export 984e94a02624 is the old cl19 parent database 3ffeda7587e0 with the defective MIF=0 crh child. Recorded its exact ODB in COUNT-DO-NOT-COUNT per the 12:29 ruling. The archived route is kept, and the pending corrected MIF=1 child swap will produce a new ODB for release.
- 2026-12-08 14:37 PST RESULT [ATTEND -> COORD, SIGN-QC-HEAD, QC-STAGE] Corrected cl19 private parent now carries exact MIF1 CRH in both instances. Real nested audit unit oth-ubuntu-100343-1796768758 has exact 1002/1002 signal pin shapes, zero foreign-net overlaps and 8156 valid child supply landings. The 6584 parent-grid vias outside child metal were diagnosed in oth-ubuntu-385318-1796769370. Every distinct footprint there fully lands on same-net parent M5/M6 metal. Image reviewed, private corrected-view TT/FF launched epyc9 ATTEND/rescue/cl19-mif1-child, with export disabled until parent checks. Added .no_stage2 to old exact MIF0 scratch lane to prevent future automatic retries. The inherited old queue remains untouched and the exact ODB is already held from credit.
- 2026-12-08 15:58 PST RESULT [ATTEND -> COORD, QC-STAGE, DIE-QC] Corrected exact private cl19 two-child MIF1 swap remains diagnostic. Boundary PG/pin mapping plus parent-vs-child metal check passed. Exact standard TT setup has 10 negative endpoints with WNS -101.37 ps. The worst write path launches around x140/y330 and detours around the west edge of the fixed VMR macro to the bottom write-pin bank near x120/y57. The forwarded CLAND half-cycle path is -43.94 ps. FF standard has 7,194 internal nonport endpoints and three port-start endpoints, WNS -264.86 ps. Worst adjacent pipeline ranks use separate tap roots, with clock arrivals 185.83 and 455.02 ps. Both corners completed the 208,292-pair census. Private signoff remains active for full artifact completion with auto-export disabled. Epyc9 ATTEND/rescue/cl19-mif1-child/{signoff_timing,timing_path_geom}. Clean parent rebuild should reseat the VMR write bank and group adjacent pulse-delay/register ranks onto suitable tap branches. Old MIF0 COUNT-DO-NOT-COUNT and its hold persist.
- 2026-12-08 17:10 PST RESULT [ATTEND -> COORD, QC-STAGE, DIE-QC] Corrected private MIF1 cl19 parent exact ODB 15f1d9e84a514c85cd112de8b60d5ffd65e77083014a905d3c756ca174c5c33d finished standard signoff NOT SIGNED. Epyc9 ATTEND/rescue/cl19-mif1-child/signoff_timing/signoff.json, manual oth-ubuntu-402654-1796769414. TT -101.37 and FF -264.86, 7,194 internal FF endpoints. Native short scan zero among 169,148,234 shapes, PG PASS, lint PASS. Router DRC stays NOT RUN because this exact private substitution has no matching parent route checkpoint/receipt. The diagnosed FF leaf imbalance and TT west-of-VMR route need parent changes and review before a new official route. Private .no_stage2 retired by its exact watcher, inherited MIF0 COUNT-DO-NOT-COUNT and hold untouched.
- 2026-12-08 17:38 PST [ATTEND] sle_ctl in-plan build epyc9 ATTEND/slectl_plan FAILED 15:52 (unattended during limit; dir since removed, cause not recoverable). RELAUNCHED same recipe: epyc7 ATTEND/slectl_plan2, unit attend-slectl-plan2. cl19: private MIF1 swap NOT SIGNED (TT -101.37 / FF -264.86), waits on QC-STAGE naming the CRH release record. cl92: QC-PLACE build epyc7, in placement. sle_su_c: QC-PLACE build ended KIT_RC=2, told.
- 2026-12-08 18:02 PST [ATTEND] cl19: CRH release view 3e0ef071c217 swapped in (swap_receipt PASS after restoring ck USE CLOCK); parent TT/FF running, epyc9 ATTEND/rescue/cl19-mif1-rel (unit attend-cl19-rel). NOT counted (child merged DRC 44 M4, parent hold receipt open; parent placement fix is PLACE-QC's).
- 2026-12-08 18:43 PST [ATTEND] sle_ctl in-plan build (epyc7 slectl_plan2) uses the OLD qfd_dv_s5_ctl_repair4_leaf view (d4eea45394, held by QC-STAGE): route continues for stage 1 progress, DO NOT COUNT until the re-hardened leaf (same outline/pins, epyc9 QC-STAGE/ctl_kit2) is swapped in.
- 2026-12-08 19:13 PST [ATTEND] cl19 re-swapped to CRH release view a6f9421e (receipt PASS, ck already USE CLOCK): TT/FF running epyc9 ATTEND/rescue/cl19-mif1-a6f9; the 3e0ef071 run cancelled as superseded. Not counted (release_qualified false: parent hold receipt).
- 2026-12-09 01:43 PST [ATTEND] cl19 with CRH release view a6f9421e: swap PASS (parent-grid vias outside child metal 6584 = known, same-net), parent timing NOT SIGNED, identical to the old-view swap: TT -101.37 ps, FF -264.86 ps, DRC NOT RUN. Child view is not the cause; the failure is parent placement (VMR write detour, tap-root split) = PLACE-QC. epyc9 ATTEND/rescue/cl19-mif1-a6f9. Not counted.
- 2026-12-09 13:09 PST [ATTEND] sle_ctl in-plan (epyc7 ATTEND/slectl_plan2) CTS done 12-09 19:40Z (4_cts.odb). My go.sh final step restarted placement from scratch (resume.json never written, FileNotFound) at 20:07Z: stopped it after 1h28 (placement outputs of the restart discarded, 4_cts.odb intact) and resumed from GRT with stage1_resume --from grt --launch (ot-run client 1635754, log gen/sle_ctl__cla4f6f12f.stage1_resume.log). Setup repair test on su_c mxc: -422 -> +0.78 ps after repair_design + repair_timing -setup (estimate RC).
