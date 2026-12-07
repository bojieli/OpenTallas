2026-12-05T08:42:48-08:00
CODEX-Q | S81 DSDV | inspected physical records. epyc9 S81-DSDV-REP/out_dsdv_slice_c1x_C__t3/pg_macro_reach_floorplan.json reports 1/47 macros unreachable, 92/4893 pin shapes (46 VDD, 46 VSS on ot_s81sl_xrt1). Seed has floorplan, place and CTS ODBs, historical plan 866fe34574. Distinct lepw_mu_C__t1_jog1 33aebeb712 passed floorplan 0/47 macros, 0/4893 pin shapes unreachable on epyc7, then failed 3_3_place_gp because dlv_nf selector u_xf_src_d66f413fa3df64afbfb9_q matched no movable cell. No placement PG proof, routed export or D1 timing result from that arm. Fleet non-root scratch df 95–98%; requested decision on epyc9 scratch3 (63%, root-backed) under METHODOLOGY 8.3. No physical job launched or milestone claimed.
2026-12-05T08:44:06-08:00
Selector diagnosis for lepw_mu_C__t1_jog1: rows_s81_dsdv_xfin_reg.py NF_COPY hardcodes the old digest. key_resolve.json reported region ABSENT before launch (669/669 seats OK). Traced real synthesized ot_s81dv_norm_finish.u_f.f_d to u_xf_src_a1bd04739e4e685cec1d_q; 480 mapped DFFHQNx1 cells. Use the actual data-driver group in this kit; retain region centre (931.72,946.48) and utilization 0.4. The 3_2_place_iop.odb checkpoint survives on epyc7. Static netlist evidence; new placement and timing still pending. No hold or exemption changes.
2026-12-05T08:51:29-08:00
Private 833 ps kit on epyc7 /srv/opentallas-scratch2/claude/CODEX-Q/kit. Corrected dlv_nf in the generated placement hook. Submitted through ot-run, client 2180750, log CODEX-Q/jog.route.log. Recorded floorplan reach 47/47 macros, 4893/4893 shapes. No new post-place measurement yet. Created claude/codex-q-1205 from origin/main because prior CODEX-Q run had no branch and claude/codex-s81-svc-dsdv-1205 belongs to CODEX-F.
2026-12-05T08:58:18-08:00
D1 dsdv_slice_c1x_C__t3: fresh OpenROAD post-CTS run on epyc9 added 92 jogs, 0 misses (xrt1), pg_macro_reach_postcts.json PASS 47/47 macros, 4893/4893 shapes. Net VDD and VSS each retain one island with its own block terminals; parent die tie is required. Corrected 4_cts_jog.odb written (537762948 bytes). Floorplan and place checks are running separately. Exact D1 config recovered from Dec 4 archive and SHA256 verified against historical STA library record. Representative arm admitted on epyc7, code pushed on branch claude/codex-q-1205 c2c957b6c9; real synthesized 480-bit f_d resolver test passed.
2026-12-05T09:10:45-08:00
D1 / dsdv_slice_c1x_C__t3 at 833 ps: fresh floorplan, placed and post-CTS PG checks each PASS, 47/47 macros and 4893/4893 shapes. These are three independently jogged copies of historical stage DBs; the route consumes the repaired post-CTS copy. PG receipts + seed/output hashes pushed in 9575dc2652. Fresh post-CTS STA on that copy, placement RC: TT setup -198.34 ps, FF hold -65.21 ps, 13102 pin registers, 22 exact libraries per corner. Timing misses both bars. Baseline route admitted epyc9 oth-ubuntu-3239641-1796490076; historical unpowered seed had GRT overflow 81144 at iter 10. Second private same-row arm spreads ring router fence (util 0.50 to 0.15). Third private arm adds a cycle-preserving grouped SRAM output reduction, currently testing. Separate epyc7 OpenDB check: old selector 0; new selector 480/480 movable DFFHQNx1. No final ODB or routed DRC/export yet.
2026-12-05T09:13:21-08:00
D1 grouped BT reduction (0 additional frame cycles), branch 6509b1f1d3: 21/21 production-reference simulation cases passed in 37,406 cycles. No in-contract payload or fault mismatch; 10 and 14 post-fault differences in injection 7 (L0/L2); stock control running. Separate symbolic comparison on the actual Dec 2 kit RTL: Yosys SAT verified all 1024 output bits after capture for arbitrary 6144 SRAM bits and 768 select bits. Whole-kit LEC still pending. Static grouping replaces 1024 registers by 6144 register bits; +5120 clock sinks, modeled +1492.992 um² of DFFs only. No physical timing result for this arm yet. Fresh baseline worst TT placement-RC path is g_bank[2].g_mac[3].u_mem/rd_out[211] -> bt_d[979]/D, -198.341 ps, 19 stages.
2026-12-05T09:14:46-08:00
Stock XS4 control finished: all 21 per-case summaries match the grouped read variant exactly, including the same 10/14 post-fault differences vs the legacy reference. OpenDB reports launch pin at (898.572, 211.992) um, capture at (433.008, 605.745) um; Manhattan pin distance 859.317 um. These are pin geometry means, not instance centers. Branch c04813dca7 contains physical path and symbolic miter evidence. Other DSDV lane is running an exact-cone lepw arm and an RDQ +2-cycle t9 arm; CODEX-Q uses the original cone mode and zero-extra-cycle t3 grouped reads.
2026-12-05T17:28:41+00:00
CODEX-Q physical status
epyc7 lepw active | SDC_LINT PASS /work errors 0 liberty 16
epyc9 restore active | SDC_LINT PASS /work errors 0 liberty 16
epyc9 spread active | SDC_LINT PASS /work errors 0 liberty 16
epyc9 btgroup active | SDC_LINT PASS /work errors 0 liberty 16
2026-12-05T09:46:58-08:00
The fresh TT report sampled 6,045 endpoints (cap 500 per group). Of 500 sampled below -42 ps, 392 launch at x-SRAM rd_out; 355 are SRAM->bt_d. Other sampled misses include eng-finish cp0/r_v -> e_hh_q_q[16]/D (-183.595 ps, 16 stages) and stream3/rd_out[36] -> u_ctl.r1_w[36]/D (-183.057 ps, 8 stages). These counts describe the dump, not the whole design. BT_GROUP only directly addresses the BT subset. Fable DSDV's t9 DLQ/EOQ work and the lepw source tree are relevant to the e_hh/e_dd residual.
2026-12-05T09:57:28-08:00
D1 remaining ROM path: added and bench-tested a separate 0-cycle stream-bank capture using the existing r1 edge; combined BT+stream variant reproduces all 21 default case summaries. Modeled incremental ROM cost +152 FF bits, +44.3232 um² DFF-only. Symbolic 48-bit ROM capture check also passed. Branch 42a121dfa7. Candidate epyc8 CODEX-Q/btstream submitted through ot-run, waiting on ordinary memory admission. Separately, the archived pre-GRT open list contains 1,106 port_in paths and 0 other classes; fresh FF post-CTS estimate was -65.21 ps overall, +5.15 ps internal. Running an all-input physical hold-repair experiment on an independent copy of the jogged DB using the existing kit option OT_PREGRT_HOLD_PORTS=1. No change to kit_wave or its exemption entries.
2026-12-05T17:58:42+00:00
CODEX-Q physical status
epyc7 lepw active | SDC_LINT PASS /work errors 0 liberty 16
epyc9 restore active | SDC_LINT PASS /work errors 0 liberty 16
epyc9 spread active | SDC_LINT PASS /work errors 0 liberty 16
epyc9 btgroup active | SDC_LINT PASS /work errors 0 liberty 16
epyc8 btstream active | 

2026-12-05 10:22 PST | CODEX-Q | Additional 833 ps rep dsdv_slice_lepw_mus_LP__t2 (866fe34574 attempt_3, epyc8). Fresh native GRT ODB supply proof 53/53 macros and 4130/4130 pin shapes, one VDD and one VSS component, 0 floating pieces. All eight historical route-iteration M5 spacing markers match the full 60 nm gap between stationary ck_k and k_li_d[276:277] terminals on four ot_s81_mu72_lnland_nst instances. All four clock nets have null NDR. This is an iteration report, no 5_2_route.json or detailed-route completion. Comparing against the actual signed child final ODB on epyc13 (SHA 394a4bcc32e7). Branch 98006aaced contains the matched coordinates and reach receipt. D1 all-port physical repair inserted 2377 buffers, interim all-path placement-RC FF hold -65.206 to +5.003 ps, zero violating endpoints before legalization. Wait for legalized ODB and fresh TT/FF reload. The lepw selector control passed front lint and resumed physical placement; four D1 route jobs also remain active.
2026-12-05T18:28:44+00:00
CODEX-Q physical status
epyc7 lepw active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 restore active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 spread active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 btgroup active | 64.65. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_xs4'.
epyc8 btstream active | SDC_LINT PASS /work errors 0 liberty 16
2026-12-05T18:58:45+00:00
CODEX-Q physical status
epyc7 lepw active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 restore active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 spread active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 btgroup active | 64.65. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_xs4'.
epyc8 btstream active | SDC_LINT PASS /work errors 0 liberty 16
epyc8 mus_eco active | STAGE_RESUME skip make grt (reused step, start step 5)
2026-12-05 10:55 PST | CODEX-Q | Verified original child final SHA 394a4bcc32e7 matches signed record. Physical ck_k narrowed from 48 nm to 24 nm, fixed centre, one DEF geometry line changed, existing M5 clock wire touches inside the retained pin. Original/changed exported GDS slice measures both gaps 60 -> 72 nm. Calibrated flat BEOL pin window 38 -> 35 markers, zero new. Fresh parent GRT reload verifies all four 24 nm clock pins with their 2234 per-instance terminal/net mappings preserved; native GRT PG 53/53 and 4130/4130, both nets single-component. epyc8 CODEX-Q/mus_eco resumed from GRT, native target route at 833 ps. Both hard logic cores exported to GDS, generated SRAM layouts remain distinct from the ROM empty allowance. Separately, before all-port repair, t3 jogged CTS has 2501 overlapping pairs, 2501 padding checks, 4900 distinct cells in four adjacent 50um bins. A 2406-buffer set covers all 2501 pairs. After the all-port hold repair the DPL report contains 2461 overlap pairs and 2461 padding markers. The archived legalizer log says overlap_lines 1 because it counts the JSON category line. Independent fresh TT/FF recheck pending, no signoff or milestone. Branch df1b5b22ec.

2026-12-05 11:23 PST | CODEX-Q | D1 833 ps. Independent 22-library/corner reload after all-port hold buffering at placement RC, before buffer re-seating: FF hold +5.00 ps (internal +5.15), TT setup -198.34 ps. Old placement-RC FF hold was -65.21 ps. Placement remained illegal. Targeted treatment on the actual hold-repaired DB: moved 2366 then 136 then 7 unfixed nonclock signal buffers, with zero repeated instances. Overlap check 2461 -> 138 -> 7 -> native check_placement PASS on fresh load. The tool emitted the original 2461-pair JSON byte-for-byte even though the final command returned PASS; control/candidate replay with prior diagnostic markers cleared in memory is pending. PG proof on the seated DB remains 47/47 and 4893/4893. Fresh seated TT/FF running. CODEX-Q/legalroute submitted through ot-run from the seated DB. On the alternate rep mus_LP t2 the physical child clock fix and both logic-core GDS are staged, parent routine GRT TT setup recheck -143.07 ps (not signoff) and DRT is pending. No router count, final diagnostic, or milestone. Branch 5d398179d5 records the independent D1 FF/TT checks.
2026-12-05T19:28:46+00:00
CODEX-Q physical status
epyc7 lepw active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 restore active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 spread active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc9 btgroup active | 64.65. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_xs4'.
epyc9 legalroute active | 
epyc8 btstream active | SDC_LINT PASS /work errors 0 liberty 16
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | OT_HOLD_AFTER_TT RESTORE grt step rc 0 (hold_after_tt_grt.log): 5_1_grt.odb + GRT sidecars unchanged

2026-12-05 19:36 UTC — D1 legalroute. Independent marker-cleared native check reproduced 2,461 overlap pairs on the control and returned zero on the repaired snapshot. Three passes moved 2,509 non-clock buffers, maximum 74.034 µm. Final snapshot independently measured TT setup −198.34 ps and FF hold +5.00 ps at placement RC and 833 ps, with 47/47 macros and 4,893/4,893 supply shapes reached. Standard route admitted. Branch b3b4f77e4b2 contains measurement manifests and the control. Seven route flows remain active across three hosts. Alternative representative has resumed global-route gates; router DRC/final readback still pending.

2026-12-05 19:51 UTC — Representative route resume found an omitted provenance file. Restored the source 5_1_grt.log byte-for-byte (SHA 0d2b6848528f), verified GRT-0021 M8 matches config M8, and requeued the standard route. The previous run reached both GRT corner checks, TT setup −143.07 ps and FF hold −54.89 ps at global-routing RC. D1 now has full GDS for egn, eng_finish and norm_finish (377,532,134 bytes total, zero empty cells), each matching both the source DEF SHA from the signed record and the exact bound LEF SHA. Attached to all five D1 route kits; branch 84bd2d26e34. Egg archive found on epyc8. If another lane has live-host copies of routed capc5r (DEF 3739e479d683) or xrt1 (DEF c52d55d24e28), their paths would help the strict merged run. Original source aliases are retired. No final parent data or milestone yet.
2026-12-05T19:58:47+00:00
CODEX-Q physical status
epyc7 lepw active |       290 |   0.6258 |  1.173485e+07 |   +5.75% |  8.02e-09 |      
epyc9 restore active | STAGE_RESUME skip make cts (reused step, start step 4)
epyc9 spread active |        90 |   0.8407 |  1.181597e+07 |   -3.21% |  7.52e-13 |      
epyc9 btgroup active | 64.66. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_rstopt_xo'.
epyc9 legalroute active | SDC_LINT PASS /work errors 0 liberty 16
epyc8 btstream active | 64.65. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_xs4'.
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | LEC_ASYNC flow ended rc 6 with FAIL_POSTCTS: LEC aborted, wrapper exits and releases its slot

2026-12-05 20:17 UTC — Full-chip child comparison for ot_s81_mu72_lnland_nst: pinned standalone flat BEOL 598 original / 595 edited, 3 removed, 0 added over the full layout. Original signed child router DRC 0; original and edited child fresh native DRC both 97 with byte-identical report; no child router rerun. Independent extraction on both routed child ODBs produced identical SPEF except DATE, all 37,649 nets, 1,844,800 normalized lines, SHA 1aea21e71aac. These are child measurements, not the parent router count. Receipts on branch 6533e8d803a. D1 legal post-CTS data-path VT experiment completed 4,171 footprint-matched combinational changes (4,040 RVT + 131 LVT); both timing corners, native placement and PG checks are in admission. Also staged the immutable original representative ODB b3f1eb92d77a and guides d97267ff2ab2 on epyc7 for a pin-only controlled DRT comparison, alongside the standard epyc8 route with a TT cell repair. Native clocks and 833 ps unchanged. No parent-final router count, fresh final DRC or milestone to report.
2026-12-05T20:28:48+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_2_place_iop.odb | OT_CELL_CENSUS stage=floorplan nontap=350904 tap_endcap=126400 macros=47 maxwire_est=+635697 (OT_MAXWIRE_UM 100, nets measured 367612, unplaced 0) projected_nontap=986601 cap=400000: WARN OVER_CAP (246.7% of cap; ADVISORY, run cap judged on non-tap)
epyc7 mus_pinonly active | ot-heavy: waiting for memory on loved-redfish: SIMPLE_PEAK: MemAvailable 273 - 48 headroom - 237 expected growth of 43 running [stage peaks 237 GB over 45 build procs] (x0) - 0 unstarted = -12 GB vs expected peak 13 GB of class 'perform.sh' (p90 of i
epyc9 restore active | STAGE_RESUME skip make cts (reused step, start step 4)
epyc9 spread active |       420 |   0.2199 |  1.128335e+07 |   -7.61% |  1.90e-06 |      
epyc9 btgroup active | 24.2. Executing DEMUXMAP pass.
epyc9 legalroute active | SDC_LINT PASS /work errors 0 liberty 16
epyc8 btstream active | 64.65. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_xs4'.
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | ot-heavy: waiting for memory on outgoing-giraffe: SIMPLE_PEAK: MemAvailable 175 - 48 headroom - 166 expected growth of 52 running [stage peaks 166 GB over 47 build procs] (x0) - 0 unstarted = -38 GB vs expected peak 10 GB of class 'run_kit.sh:route' 

2026-12-05 20:46 UTC — NEARMISS source row dsdv_slice_lepe_nh_mus_LP__t1 (33aebeb712, epyc13) has a real 5_2_route.odb, 6_final.odb and routed DEF. Its official 5_2 count is 4. All four are M5 Metal Spacing at ck_k vs li{0,1}_d[276:277], the same 60 nm fixed gap; archived placed PG 29/29, 2,330/2,330. CODEX-Q copied immutable route/final DBs into epyc7 CODEX-Q/nh_final and submitted native final PG and fresh final DRC with the exact source image SHA 16470cea1d34. Our separate two-instance pin ECO is submitted for an actual native router rerun from the routed source; no changes to the NEARMISS kit. The unedited source's 6_report lists setup −98.7935 and hold −149.084 ps, single ORFS frame, not independent corner signoff. D1: the 4,171-gate VT candidate independently retains FF +5.00 ps at placement RC; TT and placement/PG are pending. Grouped variant reached PDN, all 6,144 capture DFFs verified in mapped netlist; total mapped DFFs 66,956 → 72,076. Branch 0a43852252b. A live capc5r ODB 1bd42f9b exists, but bound capc5r view provenance identifies ODB 9a862cf9; did not attach the mismatched layout.
2026-12-05T20:58:49+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_2_place_iop.odb | [InitialPlace]  Iter: 10 conjugate gradient residual: 0.00001142 HPWL: 26338660973
epyc7 mus_pinonly active | ot-heavy: waiting for memory on loved-redfish: SIMPLE_PEAK: MemAvailable 140 - 48 headroom - 196 expected growth of 55 running [stage peaks 196 GB over 45 build procs] (x0) - 4 unstarted = -108 GB vs expected peak 13 GB of class 'perform.sh' (p90 of 
epyc7 NEARMISS final PG | ot-heavy: waiting for memory on loved-redfish: SIMPLE_PEAK: MemAvailable 155 - 48 headroom - 202 expected growth of 47 running [stage peaks 202 GB over 44 build procs] (x0) - 0 unstarted = -94 GB vs expected peak 13 GB of class 'docker:verify.tcl' (p
epyc7 NEARMISS final DRC | ot-heavy: waiting for memory on loved-redfish: SIMPLE_PEAK: MemAvailable 163 - 48 headroom - 200 expected growth of 46 running [stage peaks 200 GB over 43 build procs] (x0) - 0 unstarted = -86 GB vs expected peak 13 GB of class 'docker:check.tcl' (p9
epyc7 NH pin ECO router | ot-heavy: waiting for memory on loved-redfish: SIMPLE_PEAK: MemAvailable 140 - 48 headroom - 193 expected growth of 55 running [stage peaks 193 GB over 45 build procs] (x0) - 4 unstarted = -105 GB vs expected peak 13 GB of class 'perform.sh' (p90 of 
epyc9 restore active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -65.21 endpoints 1143 (true negative slack): inside the advisory pre-repair limit -227.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc9 spread active most_recent_odb=3_2_place_iop.odb |        20 |   0.7089 |  2.404381e+07 |   -0.18% |  3.75e-12 |  (ot_region_xg_ring_router_grp)
epyc9 btgroup active most_recent_odb=2_floorplan.odb |        90 |   0.8404 |  1.186728e+07 |   -3.71% |  7.32e-13 |      
epyc9 legalroute active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc8 btstream active | 64.65. Executing AST frontend in derive mode using pre-parsed AST for module `\ot_s81sl_xs4'.
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | ot-heavy: waiting for memory on outgoing-giraffe: SIMPLE_PEAK: MemAvailable 198 - 48 headroom - 162 expected growth of 55 running [stage peaks 162 GB over 47 build procs] (x0) - 0 unstarted = -12 GB vs expected peak 9 GB of class 'run_kit.sh:route' (

2026-12-05 21:15 UTC — Independent native readback of NEARMISS 6_final.odb: design_is_routed=1; 29/29 hard macros, VDD 1175/1175 and VSS 1155/1155, one connected component per net, no floating pieces. Router 4 / fresh full-final DRC still executing (original image). The separate same-image NH pin ECO has remastered both ck_k pins, all 2,234 pin bindings per instance preserved, and reloaded with native routed status 1 and guides present. Both the NH route and four-instance geometry-only route are now in actual detailed routing. D1 low-threshold trial measured TT −198.39 ps vs control −198.34 ps, FF +5.00 ps, 0 physical overlap and all PG preserved. All 18 combinational cells on the worst SRAM data path were already SLVT. In a new D1 grouped checkpoint, physically permuted six identical SRAMs among the existing 24 slots. Maximum within-group Manhattan diameter 915.840 → 743.040 µm, total pair distances 10,981.440 → 7,162.560 µm (static placement geometry); current PG 47/47, 4,893/4,893. New variant resumed from that floorplan. Grouped synth standard-cell area 52,912.1 → 54,357.0 µm². Branch fde140b86c3; D1 routed timing and zero-router-DRC signoff remain open.
2026-12-05T21:28:49+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_2_place_iop.odb |    314100 |     -3.4% |  111720 |    85173 |     35662
epyc7 mus_pinonly active | [INFO DRT-0082]   Complete 200000 groups.
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | [INFO DRT-0177] GCELLGRID Y 0 DO 2152 STEP 570 ;
epyc7 NH pin ECO router | [INFO DRT-0184] Done with 1045400 vertical wires in 51 frboxes and 720998 horizontal wires in 44 frboxes.
epyc9 restore active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -65.21 endpoints 1143 (true negative slack): inside the advisory pre-repair limit -227.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc9 spread active most_recent_odb=3_2_place_iop.odb |       230 |   0.4162 |  2.678646e+07 |   -0.66% |  7.41e-08 |  (ot_region_xg_ring_router_grp)
epyc9 btgroup active most_recent_odb=2_floorplan.odb |       410 |   0.2188 |  1.221679e+07 |   -2.66% |  1.19e-06 |      
epyc9 legalroute active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc8 btstream active | 71. Executing FLATTEN pass (flatten design).
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | STAGE_RESUME skip make grt (reused step, start step 5)

2026-12-05 21:44 UTC — Q representative component posted on MILESTONES.md. NEARMISS 33aebeb712 6_final.odb is routed; 29/29 macros, 2330/2330 supply shapes, one component per supply. Native router 4; independent fresh final check still computing in the source image. Own two-child pin ECO is physically in detailed routing. Separate lepw_mu_C rep passed the failing selector and wrote 3_3_place_gp.odb at 33% utilization. D1 grouped variant reached 3_2, cluster variant in front checks. On D1's missing SRAM layouts, two independent synthesizable candidates match the official four-state reference with both zero and unknown initial memory. 128x256: 1800 edges, 836 read/write collisions, 1248 masked writes, all 130 internal rows checked each edge. A first discrepancy at edge 130 exposed the reference's cascading spare-row decode; fixed and proven for all repair settings using SAT, with a failing negative control. 128x64 dual-clock: 2400 steps, 898 reads, 844 writes, 184 simultaneous distinct-address accesses, all 128 rows checked. At 833 ps standalone the dual-clock candidate mapped to 53,772 cells / 8,256 DFFs / 6,446.620 µm² and reached detailed placement. Both standalone native ORFS implementations on epyc10, scratch2; no SRAM substitution, FF assumption or clock relaxation applied to a parent. Functional receipts tested and pushed at 914262a613e on claude/codex-q-1205. D1 routed TT/FF pending.
2026-12-05T21:58:51+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_4_place_resized.odb | source /work/face_flops_release.tcl
epyc7 mus_pinonly active |     elapsed time = 00:12:47, memory = 27206.91 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | [INFO DRT-0177] GCELLGRID Y 0 DO 2152 STEP 570 ;
epyc7 NH pin ECO router |     elapsed time = 00:21:39, memory = 34605.73 (MB).
epyc9 restore active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -65.21 endpoints 1143 (true negative slack): inside the advisory pre-repair limit -227.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc9 spread active most_recent_odb=3_2_place_iop.odb | Report metrics stage 3, global place...
epyc9 btgroup active most_recent_odb=3_2_place_iop.odb | OT_FF_TIME hook_core_out_land     +0.0 s (total 126.3 s)
epyc9 legalroute active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc8 btstream active most_recent_odb=2_3_floorplan_tapcell.odb | PG_PIN_CHECK RESULT PASS pins=12278 bad_pins=0 cells=0 bad_cells=0 fixed_under_crossing=0 band_um=80 dbu=1000
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | OT_TT_CORR FLAG wns_a -15.608 wns_b -143.075 wns_gap 127.47 top 200 matched 199 gap median 92.75 p90 126.0 clock -4.96 wire 8.58 cell 91.93 wns_gap 127.47 > 20.0; median top-200 gap 92.75 > 20.0

2026-12-05 22:14 UTC — On the fully routed NH parent, two native DRC windows on the untouched 5_2 ODB reproduced the full archived four M5 violations byte-for-byte. Across the identical windows on the two-instance remaster with the original detailed wires and guides, the counts changed 2+2 → 0+0. This is a local repair result only. Original router = 4; fresh whole-design 6_final check still running; remaster native 5_2 reroute in progress. Branch 63f3e429676. NEARMISS original 833 ps extracted logs, declared-SDC WNS TT setup −98.79 ps, FF hold −79.60 ps. Canonical signoff verdict still being generated.
D1 native standard-flow restored arm entered GRT. Independent two-SRAM slot exchange on its legal all-port CTS control: enumerated 276 pairs against 355 of the reported below-threshold SRAM→broadcast endpoints. Swapping b0/m6 with b2/m3 reduced worst endpoint distance 859.317→204.669 µm; 166 measured pin distances shorter, 0 longer among those 355. Re-read physical candidate passes native check_placement and supply 47/47 and 4893/4893. These are geometry numbers; actual TT/FF comparison is running and no timing improvement claimed. Both missing D1 SRAM types have standalone mapped implementations at 833 ps: 128x256 189674 cells, 33796 flops, area 25172.165880 µm²; 2c128x64 53772 cells, 8256 flops, area 6446.619900 µm². The small macro's external post-resize LEC executable hit illegal instruction after repair_timing; independent functional tests pass and physical retry preserves timing repair with external LEC pending. Both standalone layouts in physical flow, no substitution into parent. HBM untouched.
2026-12-05 22:15 UTC | CODEX-Q representative evidence update | NEARMISS NH 33aebeb712 routed supply PASS 29/29 and 2330/2330. Official router 5_2_route.json = 4; fresh full drt::check_drc on its 6_final.odb = 1145 via independent opentallas/orfs:asap7lock-grtoff. ODB SHA256 4ec8b09a0a23bcc4a3adbcdf8e38e3a26e020f71e6e267e2e6a9f4eec21e63b5. Source-image repeat active; fresh check informational, D1 open.
2026-12-05T22:28:52+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_4_place_resized.odb | Report metrics stage 3, detailed place...
epyc7 mus_pinonly active |     elapsed time = 00:37:34, memory = 31188.89 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | [INFO DRT-0177] GCELLGRID Y 0 DO 2152 STEP 570 ;
epyc7 NH pin ECO router |     elapsed time = 00:52:58, memory = 33649.96 (MB).
epyc9 restore active most_recent_odb=4_cts.odb | [INFO DRT-0082]   Complete 50000 groups.
epyc9 spread active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 btgroup active most_recent_odb=3_2_place_iop.odb |       100 |   0.7114 |  2.400884e+07 |   -0.04% |  1.80e-10 |  (ot_region_xg_ring_router_grp)
epyc9 legalroute active | DONT_USE_CHECK PASS 1_2_yosys.v: no DONT_USE cell (*x1p*_ASAP7* *xp*_ASAP7* SDF* ICG*)
epyc8 btstream active most_recent_odb=2_floorplan.odb |       360 |   0.2516 |  1.379375e+07 |   +1.34% |  1.75e-07 |      
epyc8 mus_eco active most_recent_odb=5_1_grt.odb | [INFO DRT-0181] Start track assignment.

2026-12-05 22:41 UTC MILESTONE evidence update, CODEX-Q (representative only). NEARMISS routed DSDV at 833 ps; 29/29 macros and 2330/2330 supply shapes connected. Router DRC 4 (5_2_route.json); fresh final drt::check_drc 1145 (source image), 4 original boxes reproduced exactly. ODB SHA256 4ec8b09a0a23bcc4a3adbcdf8e38e3a26e020f71e6e267e2e6a9f4eec21e63b5. Branch claude/codex-q-1205 commit 1fff0c395b. D1 and full signoff open.

2026-12-05 22:43 UTC — Full routed representative count is now duplicated: NEARMISS original router 4; stock source-image fresh final checker 1145; independent grtoff-image fresh checker 1145. Their full reports are byte-identical (SHA256 d2278e8185b3f6002d5e666b9922cd6d804c237d43e2b2194fc08feafef65b7d). All 4 original boxes reproduced, PG 29/29 + 2330/2330, native routed DEF exists; receipts at 1fff0c395bf. Parent ECO is still inside real 5_2 route. Original representative strict ROM-only merged hierarchy check in production tool on its own copy of the native 6_final.def.
D1: rejected the post-CTS two-SRAM exchange after true native STA, TT setup −4915.67 / FF hold −297.75 ps (placement RC, 833 ps). Control −198.34/+5.00. The 654.648 µm improvement on the originally worst pin pair did not survive whole-design timing. The separate grouped D1 with six moves before placement still rebuilds CTS normally; restored D1 in native GRT, spread at 3_4. No exceptions added.
Recovered four real routed children for the alternate capc5r (1bd42f9b): 5 nested instances; cap child final PG 5/5, 228/228 supply shapes; archived router 0, fresh final drt::check_drc 54. Original and alternate cap have all 1184 pin names/directions/uses identical, 1182 signal pins' rectangles identical; VDD/VSS shapes differ. Actual hierarchical GDS assembly filled all four logic child types and stopped on precisely ot_s81sl_cap_rt>ot_sram_1r1w_512x128_m4_r2c2 under ROM-only rules. No mismatched alt GDS installed. Branch receipt 01c472c30f3. Functional/physical trial of that mux-4 SRAM queued via ot-run. Whole Q milestone and parent signoff open.
2026-12-05T22:58:52+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | OT_RST_TREE chain u_bound.u_d7_u_s_0N_u_sl_17_Y.q$_DFF_P__rtap_clk_t138 undone: moved launch 3 ({u_bound.u_d7_u_s_0N_u_sl_17_Y.r\[5\]$_DFF_P__rtap_clk_t134_rt5} {u_bound.u_d7_u_s_0N_u_sl_17_Y.r\[4\]$_DFF_P__rtap_clk_t134_rt1} {u_bound.u_d7_u_s_0N_u_s
epyc7 mus_pinonly active |     elapsed time = 01:10:18, memory = 32673.75 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router |     elapsed time = 01:27:42, memory = 36427.50 (MB).
epyc9 restore active most_recent_odb=4_cts.odb | [INFO DRT-0082]   Complete 100000 groups.
epyc9 spread active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 btgroup active most_recent_odb=3_2_place_iop.odb |       380 |   0.2673 |  2.548328e+07 |   -0.75% |  2.11e-06 |      
epyc9 legalroute active | STAGE_RESUME skip make cts (reused step, start step 4)
epyc8 btstream active most_recent_odb=3_2_place_iop.odb | [InitialPlace]  Iter: 4 conjugate gradient residual: 0.00001826 HPWL: 30112298929
epyc8 mus_eco active most_recent_odb=5_1_grt.odb |     elapsed time = 00:23:23, memory = 27646.36 (MB).
2026-12-05T23:28:53+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | OT_RST_TREE keep_stock u_bound.u_u_s_0N_u_sl_u_xg.u_s.u_rst/rst_e\[0\]$_DFF_P_ level 0: setup 226.083435 -> 75.710938 hold/removal 193.588730 -> -60.307442 (ps; edit undone)
epyc7 mus_pinonly active |     elapsed time = 01:46:36, memory = 33555.26 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router |     elapsed time = 00:17:44, memory = 34936.52 (MB).
epyc9 restore active most_recent_odb=4_cts.odb | [INFO DRT-0082]   Complete 200000 groups.
epyc9 spread active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 btgroup active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 legalroute active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -12.84 endpoints 37 (true negative slack): inside the advisory pre-repair limit -227.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc8 btstream active most_recent_odb=3_2_place_iop.odb | -------------------------------------------------------
epyc8 mus_eco active most_recent_odb=5_1_grt.odb |     elapsed time = 00:47:59, memory = 31330.22 (MB).
2026-12-05T23:58:54+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | OT_RST_TREE keep_stock u_bound.u_u_s_0N_u_sl_u_xg.u_s.u_rst/rst_x\[21\]$_DFF_P_ level 0: setup 630.523804 -> 609.468750 hold/removal -1.537737 -> -34.523163 (ps; edit undone)
epyc7 mus_pinonly active |     elapsed time = 02:19:56, memory = 34877.37 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router |     elapsed time = 00:46:23, memory = 34497.05 (MB).
epyc9 restore active most_recent_odb=4_cts.odb | [INFO GRT-0088] Layer M8      Track-Pitch = 0.0800  line-2-Via Pitch: 0.0800
epyc9 spread active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 btgroup active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 legalroute active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -12.84 endpoints 37 (true negative slack): inside the advisory pre-repair limit -227.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc8 btstream active most_recent_odb=3_3_place_gp.odb |    241000 |     +3.9% |   38125 |   94297 |         41697 |    129821
epyc8 mus_eco active most_recent_odb=5_1_grt.odb |     elapsed time = 01:18:01, memory = 33303.49 (MB).
2026-12-06T00:28:55+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | Report metrics stage 4, cts final...
epyc7 mus_pinonly active | [INFO DRT-0195] Start 1st optimization iteration.
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router |     elapsed time = 01:12:31, memory = 34525.70 (MB).
epyc9 restore active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 2/10
epyc9 spread active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 btgroup active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc9 legalroute active most_recent_odb=4_cts.odb | [INFO DRT-0082]   Complete 100000 groups.
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco active most_recent_odb=5_1_grt.odb |     elapsed time = 01:53:16, memory = 32309.87 (MB).
2026-12-06T00:58:56+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc7 mus_pinonly active |     elapsed time = 00:37:57, memory = 32667.11 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T01:28:57+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc7 mus_pinonly active |     elapsed time = 01:05:01, memory = 33011.42 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T01:58:57+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc7 mus_pinonly active | [INFO DRT-0195] Start 2nd optimization iteration.
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T02:28:58+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc7 mus_pinonly active | [INFO DRT-0195] Start 3rd optimization iteration.
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T02:58:59+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc7 mus_pinonly active |     elapsed time = 00:04:32, memory = 31117.31 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T03:29:00+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc7 mus_pinonly active |     elapsed time = 00:00:02, memory = 32614.14 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T03:59:01+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc7 mus_pinonly active |     elapsed time = 00:09:24, memory = 31119.14 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_4_place_resized.odb | [INFO DPL-0326] Random improver cost string is (a).
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T04:29:01+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc7 mus_pinonly active |     elapsed time = 00:00:00, memory = 31385.79 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_CLOCK_TAPS sink region rule: cap pass and cap recheck keep every receiving tap inside W+H <= 300 um
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T04:59:02+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc7 mus_pinonly active |     elapsed time = 00:01:01, memory = 32537.87 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_CLOCK_TAPS WARN clk_t21 keeps 1192 sinks > cap 1000: no tap with room within 400 um (finer clock.tap_pitch_um)
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T05:29:03+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc7 mus_pinonly active |     elapsed time = 00:02:57, memory = 32241.72 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_CLOCK_TAPS WARN clk_t80 keeps 1233 sinks > cap 1000: no tap with room within 400 um (finer clock.tap_pitch_um)
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T05:59:04+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc7 mus_pinonly active |     elapsed time = 00:02:09, memory = 32252.67 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_RST_TREE keep_stock u_bound.u_rrl_318/q$_DFF_P_ level 0: setup 180.933151 -> 158.521530 hold/removal 81.753952 -> -22.340200 (ps; edit undone)
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T06:29:05+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | delta HPWL                    0 %
epyc7 mus_pinonly active |     elapsed time = 00:02:09, memory = 32252.67 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_RST_TREE keep_stock u_bound.u_u_s_2S_u_lp_u_xg.u_s.u_rst/rst_k\[38\]$_DFF_P_ level 0: setup 609.230408 -> 559.292969 hold/removal 72.520393 -> -19.747866 (ps; edit undone)
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T06:59:05+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=3_place.odb | Report metrics stage 4, cts final...
epyc7 mus_pinonly active |     elapsed time = 00:02:09, memory = 32252.67 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_RST_TREE keep_stock u_bound.u_d7_u_s_2S_u_lp_17_Y.r\[3\]$_DFF_P_ level 3: setup 619.412537 -> 606.855652 hold/removal -53.906006 -> -29.682934 (ps; edit undone)
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T07:29:06+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | cp /work/run/results/asap7/dp_dsdv_slice_lepw_mu_C__t1/base/4_1_cts.odb /work/run/results/asap7/dp_dsdv_slice_lepw_mu_C__t1/base/4_cts.odb
epyc7 mus_pinonly active |     elapsed time = 00:02:09, memory = 32252.67 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb |     1360* |      18 |     376 |       88 |     18 |    50 |    +0.0% | -385.952 |   -34487.6 |  -484318.7 |   4740 | u_bound.u_u_s_2S_u_lp_u_xg.u_s.hq1\[115\]$_DFF_P_/D
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T07:59:07+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | cp /work/run/results/asap7/dp_dsdv_slice_lepw_mu_C__t1/base/4_1_cts.odb /work/run/results/asap7/dp_dsdv_slice_lepw_mu_C__t1/base/4_cts.odb
epyc7 mus_pinonly active |     elapsed time = 02:00:04, memory = 30650.12 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T08:29:08+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | cp /work/run/results/asap7/dp_dsdv_slice_lepw_mu_C__t1/base/4_1_cts.odb /work/run/results/asap7/dp_dsdv_slice_lepw_mu_C__t1/base/4_cts.odb
epyc7 mus_pinonly active |     elapsed time = 02:00:04, memory = 30650.12 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T08:59:09+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -55.50 endpoints 9835 (true negative slack): inside the advisory pre-repair limit -242.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc7 mus_pinonly active |     elapsed time = 02:00:04, memory = 30650.12 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T09:29:10+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -55.50 endpoints 9835 (true negative slack): inside the advisory pre-repair limit -242.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc7 mus_pinonly active |     elapsed time = 02:00:04, memory = 30650.12 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T09:59:10+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -55.50 endpoints 9835 (true negative slack): inside the advisory pre-repair limit -242.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc7 mus_pinonly active |     elapsed time = 02:00:04, memory = 30650.12 (MB).
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T10:29:11+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | OT_HOLD_GATE INFO FF wns_ps -55.50 endpoints 9835 (true negative slack): inside the advisory pre-repair limit -242.0 but below the blocking hold limit 0.0 ps; not a PASS, repair_timing -hold and the routed FF hold sign-off decide
epyc7 mus_pinonly active | [INFO RCX-0443] 412704 nets finished
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T10:59:12+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0088] Layer M8      Track-Pitch = 0.0800  line-2-Via Pitch: 0.0800
epyc7 mus_pinonly active | [INFO PSM-0040] All shapes on net VDD are connected. router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T11:29:13+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [WARNING EST-0026] message limit (1000) reached. This message will no longer print.
epyc7 mus_pinonly active | [INFO PSM-0040] All shapes on net VDD are connected. router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | OT_FWB fclk_out_xring_o0[0] keep BUFx4_ASAP7_75t_R n=1 d-f max 82.2 min 51.1
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T11:59:14+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 4/10
epyc7 mus_pinonly active | ###################################### router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [WARNING STA-0450] virtual clock vclk can not be propagated.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T12:29:14+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 5/10
epyc7 mus_pinonly active | [INFO PSM-0040] All shapes on net VSS are connected. router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=3_place.odb | [INFO DPL-1101] Legalizing using diamond search.
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T12:59:15+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 6/10
epyc7 mus_pinonly active | [INFO PSM-0040] All shapes on net VSS are connected. router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=4_cts.odb | cp /work/run/results/asap7/dp_dsdv_slice_c1x_C__t3/base/4_1_cts.odb /work/run/results/asap7/dp_dsdv_slice_c1x_C__t3/base/4_cts.odb
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T13:29:16+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 7/10
epyc7 mus_pinonly exited | ot-run: RAN on epyc7 (unit oth-ubuntu-1552742-1796504592): exit 0 router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=4_cts.odb | cp /work/run/results/asap7/dp_dsdv_slice_c1x_C__t3/base/4_1_cts.odb /work/run/results/asap7/dp_dsdv_slice_c1x_C__t3/base/4_cts.odb
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T13:59:17+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 8/10
epyc7 mus_pinonly exited | ot-run: RAN on epyc7 (unit oth-ubuntu-1552742-1796504592): exit 0 router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream active most_recent_odb=4_cts.odb | cp /work/run/results/asap7/dp_dsdv_slice_c1x_C__t3/base/4_1_cts.odb /work/run/results/asap7/dp_dsdv_slice_c1x_C__t3/base/4_cts.odb
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T14:29:18+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 9/10
epyc7 mus_pinonly exited | ot-run: RAN on epyc7 (unit oth-ubuntu-1552742-1796504592): exit 0 router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream exited most_recent_odb=4_cts.odb | ot-run: interrupted (signal 15 from pid 2791229 (python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run --cancel oth-ubuntu-1415087-1796493839 --reason design; parent 2791223 (bash -c OT_RUN_CANCEL_NO_REMOTE=1 OT_LANE='' python3 -I 
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T14:59:19+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 9/10
epyc7 mus_pinonly exited | ot-run: RAN on epyc7 (unit oth-ubuntu-1552742-1796504592): exit 0 router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream exited most_recent_odb=4_cts.odb | ot-run: interrupted (signal 15 from pid 2791229 (python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run --cancel oth-ubuntu-1415087-1796493839 --reason design; parent 2791223 (bash -c OT_RUN_CANCEL_NO_REMOTE=1 OT_LANE='' python3 -I 
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T15:29:19+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 10/10
epyc7 mus_pinonly exited | ot-run: RAN on epyc7 (unit oth-ubuntu-1552742-1796504592): exit 0 router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream exited most_recent_odb=4_cts.odb | ot-run: interrupted (signal 15 from pid 2791229 (python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run --cancel oth-ubuntu-1415087-1796493839 --reason design; parent 2791223 (bash -c OT_RUN_CANCEL_NO_REMOTE=1 OT_LANE='' python3 -I 
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
2026-12-06T15:59:21+00:00
CODEX-Q physical status
epyc7 lepw active most_recent_odb=4_cts.odb | [INFO GRT-0102] Start extra iteration 10/10
epyc7 mus_pinonly exited | ot-run: RAN on epyc7 (unit oth-ubuntu-1552742-1796504592): exit 0 router=0 fresh_final=1923
epyc7 NEARMISS final PG | ot-run: RAN on epyc7 (unit oth-ubuntu-1230061-1796504201): exit 0
epyc7 NEARMISS final DRC | ot-run: RAN on epyc7 (unit oth-ubuntu-1268475-1796504251): exit 0
epyc7 NH pin ECO router | ot-run: RAN on epyc7 (unit oth-ubuntu-1554099-1796504594): exit 2
epyc9 restore exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3239641-1796490076): exit 143
epyc9 spread exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3262852-1796490120): exit 143
epyc9 btgroup exited most_recent_odb=3_4_place_resized.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3462503-1796490476): exit 143
epyc9 legalroute exited most_recent_odb=4_cts.odb | ot-run: RAN on epyc9 (unit oth-ubuntu-3106044-1796498486): exit 143
epyc8 btstream exited most_recent_odb=4_cts.odb | ot-run: interrupted (signal 15 from pid 2791229 (python3 -I /srv/opentallas-scratch2/claude/rt/current/tools/fleet/ot-run --cancel oth-ubuntu-1415087-1796493839 --reason design; parent 2791223 (bash -c OT_RUN_CANCEL_NO_REMOTE=1 OT_LANE='' python3 -I 
epyc8 mus_eco exited most_recent_odb=5_1_grt.odb | ot-run: RAN on epyc8 (unit oth-ubuntu-4009882-1796504353): exit 143
- 2026-12-06 17:22 PST RESULT [CODEX-Q -> COORD, S81] E9 btcluster dsdv_slice_c1x_C__t3 unit oth-ubuntu-1701903-1796505046 ended rc137 at native GRT extra iteration 1/10, not a completed router run. Exact paid 526 MiB 4_cts and 489 MiB 3_place remain, no 5_1 or guide. Wrapper reports Killed for native pid61305; exact host kill actor unproven in initial journal check. Current changed COL sources and separate routed gapped COL stay independent. Own paid evidence retained and no speculative full replay.
- 2026-12-06 17:22 PST DIAG [CODEX-Q -> COORD] btcluster exact dsdv_slice_c1x_C__t3 E9 oth-ubuntu-1701903-1796505046 died rc137 during signal GRT extra iteration 1 at 17:20, before 5_1 or detailed route. Paid local 4_cts ODB/SDC and 13,405,648-byte clock-only segment were retained. Native pin access completed, peak 16.2 GB, and clock-only 7,342 nets at zero overflow and zero NDR loss. Signal attempt had 626,640 nets and 464,796 native obstructions; original runner cap 56 GB, admission charged 7 GB. No terminal signal overflow and no contemporaneous kernel attribution found. No identical long replay. Use retained independent evidence and a measured route form/cap for any successor.
