# ECO-SHORT (2026-12-05) clock-vs-data shorts under a recorded DRC 0: root cause, fix, full scan

## Problems found
1. ROOT CAUSE of c72dabec9742 (source reading + two ECO logs; not replayed in a router run): OpenROAD DRT 6cb3f2b704 re-routes FIXED nets in its
   NEARDRC iterations and never writes them back. FlexDRWorker::initRipUpNetsFromMarkers (RipUpMode::NEARDRC = iterations 23,30,37,44,51,58)
   clears the route of every net near a marker and route_queue_main re-routes it; neither tests isFixed (the DRC-mode path does: canRipup).
   io::Writer::updateDbConn skips FIXED nets. From iteration 23 on the router's clock geometry is not the database's; its "Number of violations"
   (drt::detailed_route_num_drvs, -output_drc) describes the router's copy.
   Witness 1, c72dabec9742 eco2.log: Short 5 from iteration 4 to 21; iteration 23 (first NEARDRC) -> 0 after 1 s, M2 wire -9 um, M4 +6 um, +15 vias;
   OT_CLK_FREEZE eco2_drt OK (DB clock wires unchanged); all 6 data nets are ECO-ripped nets.
   Witness 2, S81 slice_station__t50__cl39451317 6735901c006f eco2.log: 5 violations (1 Short) through iteration 21, 0 at iteration 23; its signed DEF
   holds the short. The other 4 markers of that run were not shorts: this scan does not see them, they are probably also still in the DB (not measured).
   The sign-off 0 was this session's own router count (refreshed 5_2_route.json + router receipt), not a stale seed number.
2. 12 signed records hold real different-net metal overlaps (list below); 11 are frozen-clock ECO outputs (ECO2 6, eco_loop 4, codex-qc-ecow3 1).
3. Second cause, KV qkd_hr_cdc_ch fdeaf2c192ba (10-30): 5,591 sites (ODB scan 5,537), data wires on FIXED clock wires on M2-M5; drt::check_drc on the
   same ODB: 113 markers, 0 Short. Its 731 clock nets are also listed in SPECIALNETS; likely DRT does not read the regular wire of a special net
   (not proven by me).
4. odb_short_scan database mode failed on designs with hard macros (dbBox.getBox Python overload): fixed @9563499c74b. It reported FAILED, never 0.

## Fix on main
@3716d3687c6 + @9563499c74b: clk_freeze.tcl ot_drt_fixed_end_iter (detailed_route ends at iteration 22 when the block has FIXED-wired nets) in
eco2_session.tcl, physloop eco_reroute.tcl, post_route_drv/eco_drt_pre.tcl (ORFS DETAILED_ROUTE_END_ITERATION); tools/die_plan/odb_short_scan.py
(net/net and net/hard-macro overlap on database geometry, all layers, DEF-text mode); eco2.py scans the 5_2_route.odb its session wrote: a hit is
NOT_ROUTED_CLEAN, a scan that did not run is reported and never read as zero. Tests: test_odb_short_scan.py (negative control = the record's first
pair at its real coordinates), test_eco2.py; 40 pass. NOT covered: capskew_eco_route.tcl, fwd_reconnect_eco.tcl, hold_eco_internal_route.tcl and
gen_phys die DRT call detailed_route directly and have no guard; the OpenROAD source itself is not patched.

## Scan (DEF geometry: wires with width/extension, via enclosures and cuts, patches, special nets; criterion = positive-area overlap of different nets)
Control c72dabec9742: 23,219,413 shapes, 6 sites, the same 6 boxes as DRC-INTEG's check_drc Short markers, nothing on other layers.
Post-route-edited set DONE: 591 DEF dirs (464 with FIXED-wired nets, 18 ECO path, 109 plain DEF), 0 incomplete parses, 12 with shorts:
| die | element | record | signed | sites | first site (layer, nets, box um) |
|--|--|--|--|--|--|
| QC | sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304 | c72dabec9742 | 12-02 | 6 | M2 clknet_leaf_16_clk_t127 / net107931 (138.667 11.376)-(138.731 11.394) |
| QC | qfd_qc_coll_s_part | a6c92b49457f | 11-29 | 4 | M2 clknet_leaf_26_clk_t1_regs / net13645 (17.275 5.886)-(17.339 5.904) |
| QC | sle_st_a_v1__cl989804f6__cl18eece69 | a5b1f9bde228 | 12-05 | 1 | M2 clknet_leaf_7_clk_t328 / net4128 (337.171 1331.586)-(337.208 1331.604) |
| QC | slw_fw_v1__clf51c11d8__cl592e3d37 | 728e7f445732 | 12-05 | 1 | M2 clknet_leaf_21_clk_t75 / u_bound.u_ist_x_stm_p1_o_2/net240235 (614.875 1304.316)-(614.912 1304.334) |
| QC | slw_hc1__cl68f9248e__cle683a076 | a95b6eada097 | 11-18 | 1 | M2 clknet_leaf_26_clk_t101 / net30225 (309.847 242.802)-(309.893 242.820) |
| QC | slw_st_a_v1__clfc5867a6__pvf82a6c28 | fe703b846518 | 11-30 | 2 | M2 clknet_leaf_19_clk_t337 / net7271 (445.603 1331.406)-(446.099 1331.424) |
| QC | slw_stm_v2__cl1ca9c415 | 5da073942b5a | 11-21 | 1 | M2 clknet_leaf_29_clk_t21 / net277573 (116.050 552.186)-(116.087 552.204) |
| QC | qfd_tile_nl_a0c | 5799265f54a1 | 11-07 | 1 | M6 clknet_leaf_3_ck_de inside VDD stripe (79.221 1065.088)-(79.294 1065.120) |
| KV | qkd_hr_cdc_ch | fdeaf2c192ba | 10-30 | 5591 | M5 _08331_ / clknet_leaf_114_ot_pcq_tap_3_ck (179.004 167.569)-(179.028 168.527) |
| S81 | slice_station__t40__cl1ea9de02 | 0d0648910353 | 11-08 | 1 | M2 clknet_leaf_2_clk_t54 / ft4_o[119] (718.303 6.696)-(718.367 6.714) |
| S81 | slice_station__t42__cl4bd1432c | ecd62e8fa4e5 | 11-06 | 1 | M2 clknet_leaf_7_clk_t3 / net3463 (644.683 5.706)-(644.783 5.724) |
| S81 | slice_station__t50__cl39451317 | 6735901c006f | 12-03 | 1 | M2 clknet_leaf_37_clk_t63 / net2033 (916.807 1643.526)-(916.844 1643.544) |
All sites: rtx-pro /home/ubuntu/ecoshort/hits.tsv and res/*.json. Evidence: DEF geometry for all 12; ODB scan also for fdeaf2c192ba; check_drc boxes for c72dabec9742.
Holds: GATE-HOLES writes them (all 12 sent); ECO-SHORT writes none.
STILL RUNNING: 690 DEF dirs without a post-route-edit signature; 25 ODB-only records and S81 col_h9 f13fab10 (ODB mode with macro shapes, serial copies).
S81 col_h9 f13fab10 (net145045 vs u_u_s13): GATE-HOLES measured 0 nm overlap in the ODB (abutting); my macro-shape run is queued.

## 12:40 PST update
- All other exported records of the 12 hit types scanned: 0 shorts in each (31 records; slw_fw_v1 cl592e3d37 bb15c2c237db and sle_st_a_v1 cl18eece69 0be5e8840ff4 included).
- HOLDS written by ECO-SHORT (COORD order), coord 9aad5928, exports and databases kept: 9 cbx_q10 records that instantiate the shorted core
  qfd_tile_nl_a0c (ODB 68815b07, record 5799265f54a1, M6 clock inside VDD stripe): cbx_q10__cl89936551 7bc1ab657463, 9c80533da34d, ee220f9cf6eb,
  7c856ce9b1a0; cbx_q10__cl94a12200_h 189862f2c084, d429df74dc4a, d6f5adaf7a66, 672c781243ab, eeabfd2efd24.
  Verified per record from its exported DEF: 1 instance (u_bound.u_t30) of master qfd_tile_nl_a0c; 1042 of 1042 connected pins have a route point on the
  pin shape of core DEF 68815b07 as placed (control: core shifted 1 um -> 6 to 14 of 1042). The parent records do not name the child ODB hash; the tie is
  pin geometry + 68815b07 being the only signed build of that core. Their own routing: 0 shorts where scanned (7 of 9 scanned).
  Count effect NOT measured (no count run by me): both types have no other exported record, so cbx_q10__cl89936551 and cbx_q10__cl94a12200_h should
  leave the QC count at the next count row (expected QC types -2).
- Unedited set: 1,126 DEF dirs scanned in total, 248 left, still 12 hits. ODB-only records: 6 of ~30 done (0 shorts), rest blocked on memory admission.

## 13:55 PST update (final state of the scan; counter fixes)
- SCAN COMPLETE for every export dir with a DEF: 1,374 dirs (464 FIXED-wired, 18 ECO-path, 109 plain DEF, 783 without a post-route-edit signature),
  0 incomplete parses, 12 records with real different-net overlaps (table above); 0 hits among the 783 unedited dirs.
  ODB-only records (no DEF in the export): ODB-mode scan done on 12 so far, 0 net/net shorts; the rest queue behind memory admission (serial copies).
- S81 col_h9_r2__t1 pvdc7d4221 f13fab10 (ODB mode, 112,568,245 shapes, 75 hard-macro instances): net/net shorts 0. Net-vs-macro class: 15,146
  overlaps, report-only; the 2,000 listed are all M3 nets against abstract obstructions; the net145045 site was not extracted by me. GATE-HOLES measured that site
  at 0 nm (abutting) in the ODB; not held.
- S81 gapped wing (39.85 um GAPPED form, internal FF hold only) record 7458e2d025a5: short scan of its own DEF 0 (254,504 shapes) and ODB with macro
  shapes 0 / 0 (1,822,009 shapes, 3 macros); in-kit verdict.json PASS, new_hardcore/new_parent/new_unchecked 0/0/0, no empty or missing cell;
  verdict parent DEF 7cfcf60a = DEF rewritten from ODB ee06d5df minus its 392 M8 routing blockages, byte-identical. PASS row added to
  MERGED-DRC.tsv (coord a8bb8496). No hold row touched. The record is not exported yet (hub ledger has only 2c87809913eb for that ODB): no count yet.
- COUNTER (COORD decisions): holds match by record id; geometry holds (C-ROUTE-DRC-REAL, C-CHILD-CORE-SHORT) also by ODB hash; evidence holds never
  by ODB hash: main 6c82d0a162b, hub copies coord c0f23e3f.  Two INDEX rows of one ODB: a ledger unit's directory places only its own record
  (the old code could hold 7458e2d025a5 through 2c87809913eb's directory depending on ledger order): main fe2603f6150, hub copy coord 21c58aee.
  Newly held by the id/ODB match on the hub store (54,872 alias records): 5 copies: slice_station__t40__cl1ea9de02 c3372314464c + e76e9e0441bb
  (ODB a71701b31d3a), slice_station__t42__cl4bd1432c 34adeb869956 (ODB 3c1d5d7450e3), qfd_tile_nl_a0c d760d3e4c96e (ODB 68815b07),
  slw_hc3__clccfc3e6b__pv39aac7a1 5f0a6e959a94 (ot-jobs copy of a LEC-held record, by record id).
- COUNT after the fixes, release-tree cache 13:41 vs 13:10: QC signed types 107 -> 106 (cbx_q10__cl89936551 out; cbx_q10__cl94a12200_h was already
  out at 12:35). S81 48, HEAD 26, KV 10, HBM 4 unchanged. The types of the 5 newly held copies stay counted through other records
  (their other exported records scanned short-free; the LEC-held slw_hc3 type through its epyc8 record).
- Extra hold row: ot-jobs scan copy of cbx_q10__cl89936551 9c80533da34d (coord 73e51dc7).

## 21:10 PST final
- S81 gapped wing 7458e2d025a5 (39.85 um GAPPED, internal FF hold only) landed in the INDEX beside 2c87809913eb (same ODB ee06d5df): counted ONCE, from 7458e2d025a5; 2c87809913eb stays held. Published row 21:05: any 635 -> 636, retired s81 30 -> 31; current-plan S81 types 48 unchanged (the wing is not a current-plan type name).
- ODB-only records: all scanned in ODB mode, 0 net/net shorts (see rtx-pro /home/ubuntu/ecoshort/odbres).
- Open, NOT held (COORD call): KV ot_nhb_zh 281bb3b82bac / qkd_ahub FF-hold pair failure reported by QC-PARENT-ECO (timing, not a short).
- CORRECTION to the line above: ODB-only records are NOT all scanned. 28 of 30 done (0 net/net shorts). Not scanned: qwen_compute coll_ucie__legalrows_1117 record 5d2014c766a5 (443 MB ODB; job waited 50 min on memory admission and was stopped) and qfd_qc_su_lane_w_l1_m44s1/views_v1 (views only, no routed database).
