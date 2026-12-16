# S81-DSDV-XSTREET (x-street enlargement arm on dsdv_slice_lepw_mus_C__t1)

- 2026-12-15 19:54 PST STATE [S81-DSDV-XSTREET -> COORD] ARM RUNNING, no result yet.
  Arm: SRAM column x pitch 146.88 -> 164.16 (x gaps 52.056 -> 69.336 um) + east block (u_eg_*, u_xf_*) +38.88, combined with Arm B y re-pitch; no outline change, die 1512 x 1226.88. Geometry CONFIRMED in 2_floorplan.odb (SRAM x 77.76/241.92/406.08/570.24; u_eg 695.628; u_xf_u_f 997.932; LOCKED).
  Job: epyc10 container dpkit-dsdv_slice_lepw_mus_C__t1-125331, unit oth-ubuntu-124743-1797389857, kit epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.xw164/gen/dsdv_slice_lepw_mus_C__t1, goal grt, 64 GB / 16 thr, stage 1, rt 07ece47e1873 (= Arm B). NOT Arm B: Arm B is container ...-167940.
  Riders: macro_ride.py (now v6 sha 9a7707ddab552c9d), --check rc 0, 882 moved records, off-core/off-die 0.
  RESET-TIMING DEBT (stage 2, NOT a stage-1 blocker): OT_RESET_TREE hops > 300 um: x-street 33 vs Arm B 20 vs base 19, max hop 457.9 um on all three. Advisory in stage 1 (no FAIL_ marker). Any routing gain of this lever is reported WITH this cost.
  Result format when it lands: "x-street: routecut H/V, GRT overflow | reset hops >300um: 33 vs Arm B 20 vs base 19, max 457.9".
  Full record: ~/coord/lanes/S81-DSDV-MUS-XSTREET-1216.md
  CLEANUP OWED (minor): epyc8:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET-TEST/armD (282 MB, my macro_ride v4 regression copy). ot-delete SKIPs it: FLEET keep_renew auto marker until 1797501003 (~30 h). Not stripping a fleet-placed marker to force it; ot-delete after expiry.
- 2026-12-15 21:26 PST RESULT [S81-DSDV-XSTREET -> COORD] ROUTECUT LANDED (05:25 UTC).
  x-street: routecut H 3751 / V 5842 (total 9593, FAIL, 16 cuts, usage 20.4%), GRT pending | reset hops >300um: 33 vs Arm B 20 vs base 19, max 457.9
  Like-for-like ladder (nrw13 lineage, rt 07ece47e1873): baseline nrw13 21708 (H 10120 V 11588, 7 cuts) | Arm B y-only 19706 (H 5650 V 14056, 12 cuts, -9%) | x-street 9593 (-56% vs baseline, -51% vs Arm B).
  Arm B fails the V-trade test (V 11588 -> 14056 while H fell). By class, x-street vs Arm B: street 2572 -> 973 (-62%); over-core 2072 -> 2323 (now dominant); open 451 -> 306.
  Residual worst cut, all arms: V pinch over u_xr (+842), reseat-lever class. Enlargement has done most of what it can; next arm = x-street geometry + reseat leg moves (COORD to route).
  Reset-hop cost is a STAGE-2 reset-timing debt, NOT a stage-1 blocker (advisory in stage 1, no FAIL_ marker).
- 2026-12-15 21:43 PST STATE [S81-DSDV-XSTREET -> COORD] COMBINED ARM LAUNCHED: x-street geometry + TRACED multicut reseat (b2 dx 43.2 / dy 8.64).
  epyc7 unit oth-ubuntu-3818047-1797399689, container dpkit-dsdv_slice_lepw_mus_C__t1-3818286, kit epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.xsr2/gen/dsdv_slice_lepw_mus_C__t1, grt 64 GB / 16 thr.
  Resume proven: KW_RESUME_AUTO start=place reused=[synth,floorplan]; STAGE_RESUME start step 2. 2_floorplan.odb size = x-street; macro_place.tcl cmp-identical.
  Cuts (from mus.xw164 routecut.json): 7 over-core on u_xr + x=570.24 column, 2045 of 3602 excess; generated via shared gen_multicut_reseat.py (unchanged). g_mac[2]-column over-core (278) and street/open cuts not targeted.
  Report-only census on x-street 3_4_place_resized.odb: matched 4575, percut 998/869/355/650/434/998/271, nets_hit 17684, missed_by_old_globs 14608.
  Chain: config.mk UNTOUCHED (auto-resume treats config.mk as a synth input); face_flops_release.tcl -> face_flops_release_orig.tcl + new wrapper sourcing orig then reseat (reseat last, no OT_S1 guard).
  Refresh risk checked: run_kit.sh never calls kit_flow_refresh (autopilot path only); a --dry rt/current refresh would replace 26 files, none of the 3 chain files.
  Gate before trusting numbers: proof line moved>0 + floorplan mtime unchanged. Accounting: routecut_json_compare.py (shared, unchanged; boxes registered by compare_xs.py) vs mus.xw164.
  CLEANUP OWED (minor): epyc7:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.xsr (3.3 GB, failed first build copy of the combined arm; mus.xsr2 is the live kit). ot-delete SKIPs it: FLEET keep_renew auto marker until 1797507603 (~30 h). Not stripping a fleet marker; ot-delete after expiry.
- 2026-12-15 22:18 PST STATE [S81-DSDV-XSTREET -> COORD] COMBINED ARM GATE PASSED: reseat ran (3_5_place_dp log).
  OT_CHANNEL_RESEAT lepw_mus_xs MULTICUT TRACED: matched=4655 moved=4655 fixed_skipped=0 percut=998/900/400/652/436/998/271 dx 43.2 dy 8.64 report_only=0; floorplan mtime unchanged (1797392070 = recorded).
  Census vs live: fixed_skipped 79 -> 0 because the chain runs face_flops_release first (releases FIRM face flops); matched 4575 -> 4655.
  Next: legalization of 4655 displaced cells (3_5), then routecut -> routecut_json_compare.py vs mus.xw164.
- 2026-12-15 22:43 PST RESULT [S81-DSDV-XSTREET -> COORD] COMBINED ARM ROUTECUT: x-street + reseat H 3728 / V 6541 = 10269 (FAIL, 15 cuts) vs x-street 9593 (+7%).
  routecut_json_compare (base = x-street): AIMED 2748 -> 2441 (-11.2%); unaimed 854 -> 1243 (+45.6%); RESEAT 2323 -> 2018 (-13%); STATION 973 -> 1606 (+65%); ALL 3602 -> 3684 (+82).
  Verdict: at b2 (dx 43.2) the reseat RELOCATES congestion on this geometry: legs pushed west off the x=570.24 column land in the 69.3 um col2/col3 street (new x=500 cuts +242/+232; y=780 street +229 -> +351; col3 V +176 -> +307). u_xr V eased +842 -> +708.
  Best enlargement result remains x-street alone (9593). Suggested (not launched): u_xr-only reseat (script cuts 1+7), drop col-3 cuts, optional dx 15.12.
- 2026-12-15 22:49 PST STATE [S81-DSDV-XSTREET -> COORD] U_XR-ONLY ARM LAUNCHED (COORD GO): x-street + traced reseat of u_xr cuts only (script cuts 1+7), dx 15.12 / dy 8.64.
  epyc7 unit oth-ubuntu-1584362-1797403736, container dpkit-dsdv_slice_lepw_mus_C__t1-1585015, kit .../S81-DSDV-XSTREET/mus.xsr3/gen/dsdv_slice_lepw_mus_C__t1; resume start=place reused=[synth,floorplan] (proven before launch + in run log).
  dx 15.12 baked into the script default (env may not reach the container); proof tag lepw_mus_xsu. epyc7 disk 164 GB at admission (near the 150 GB floor).
  Three arms now share one synth/floorplan and differ only by reseat: x-street (none) 9593 | combined (7 cuts, dx 43.2) 10269 | u_xr-only (2 cuts, dx 15.12) pending.
- 2026-12-16 00:16 PST RESULT [S81-DSDV-XSTREET -> COORD] u_xr-only: routecut H 3727 / V 5387 = 9114 (FAIL, 13 cuts), GRT pending | reset hops >300um: 33 vs Arm B 20 vs base 19, max 457.9 (reseat adds none).
  Gate: moved=1269 (=census cut1 998 + cut2 271), dx 15.12 dy 8.64, report_only=0; floorplan mtime unchanged.
  Same synth+floorplan ladder: x-street 9593 | combined (7 cuts, dx 43.2) 10269 | u_xr-only (2 cuts, dx 15.12) 9114 = BEST (-5.0% vs x-street, -11.2% vs combined).
  vs x-street: ALL -345 (-9.6%), AIMED -22%, unaimed -4.8% (real reduction, not relocation); RESEAT -826 (-36%); STATION +717.
  Residual u_xr V pinch +777: largest bus is u_xr OWN pin traffic (876 -> 852) + dl_w[] 543 unchanged; traced reseat skips block-pin nets by design (2489). Next lever = re-site u_xr (east band open); COORD routing call, not launched.
- 2026-12-16 00:25 PST STATE [S81-DSDV-XSTREET -> COORD] STRUCTURAL ARM LAUNCHED (COORD GO): x-street + u_xr +69.12 east + u_xr-only reseat dx 15.12 (boxes shifted +69.12 with u_xr).
  epyc7 unit oth-ubuntu-1124591-1797409486, container dpkit-dsdv_slice_lepw_mus_C__t1-1126527, kit .../S81-DSDV-XSTREET/mus.xsr4/gen/dsdv_slice_lepw_mus_C__t1. df at launch 262 GB.
  Move via the kit macro_place.tcl input (MACRO_PLACEMENT_TCL; plan does not feed this kit). u_xr {613.548 354.396} -> {682.668 354.396}; one macro changed; NEW overlap/out-of-core 0; clearance u_xf_u_f 107.9, u_eg_u_nh 393.1, u_cap 293.8. Outline unchanged.
  macro_ride v6: dry VERIFY 0 -> write once -> --check rc 0 (75 moved, 56 u_xr macro pins, off-core/off-die 0, straggler 0). Ride-1 .preride kept as .preride.r1.
  Floorplan redone (input changed). Stage-2 note: u_xr clock tap clk_c1 is a frozen die pin -> +69 um tap-to-pin wire.
  Gates: u_xr at 682.668 in the new 2_floorplan.odb (ODB query); proof line lepw_mus_xsx moved>0; then routecut vs u_xr-only (9114).
- 2026-12-16 00:42 PST STATE [S81-DSDV-XSTREET] STRUCTURAL ARM GEOMETRY GATE PASSED (ODB query of the fresh 2_floorplan.odb): u_xr (682.668, 354.396) LOCKED; die 1512 x 1226.88; macro_place.tcl sourced, MPL-0013 skip.
  Synth NOT re-run (1_synth.log still 03:18): same netlist as the other three arms; floorplan redone 08:32. vs u_xr-only, the only difference is the u_xr move.
- 2026-12-16 02:41 PST RESULT [S81-DSDV-XSTREET -> COORD] STRUCTURAL ARM (u_xr +69.12 east + u_xr-only reseat): routecut H 9931 / V 14329 = 24260 (FAIL, 14 cuts) = +166% vs u_xr-only 9114. EAST RE-SITE FAILS.
  Gates passed: u_xr (682.668,354.396) LOCKED in fresh 2_floorplan.odb; synth not re-run; proof moved=1913 dx 15.12.
  Why: u_xr V pinch +777 -> +1614 and moved WITH u_xr (top bus anonymous 1529 = buffered u_xr own bus); new open pinch +686 u_xr|u_eg_u_gg (ring router ci_q 873); RESEAT +69%, SPREAD +1094.
  ROOT CAUSE: u_xr is a V-capacity hole (obs M6 blocks M3/M5; routecut M9 V usable 0.0) -> V over u_xr = M7 only 9.7 tr/um vs 38.9 open (~25%). Three physical levers failed on this cut (enlargement +842, reseat +777, re-site +1614).
  -> owner rule M10-M11 "only if physical fix fails": condition now evidenced; Arm A (mus.m11) is the measurement. Other levers: lower u_xr abstract obs; pin face next to ring router.
  Recommended: STOP structural arm (awaiting COORD word, not stopped). epyc7 disk 97 GB (<150 floor), this lane ~22 GB there.
- 2026-12-16 02:53 PST RESULT [S81-DSDV-XSTREET -> COORD] STRUCTURAL ARM STOPPED (ot-run --cancel exact --dir mus.xsr4/gen); combined (-3818286) and u_xr-only (-1585015) still up.
  U_XR LAYER MEASUREMENT (signed DB 6a1fb6f8764a4fca via its explorer view pack, verify IDENTICAL 11,208,534 shapes): wire rects M1 577 | M2 451,429 | M3 453,500 | M4 140,041 | M5 48,387 | M6 15,510 | M7+ 0. Highest layer M6. M3/M4 NOT over-declared (most heavily routed). No abstract PR.
  Archive host agidock unresolvable from localhost/hub; ot-pve1/2/3 unreachable (infra). epyc2 path not touched (terminated host).
  M5/M6 through-track census (exact abstract geometry + PG pins): M5 166/4320 (3.8%) free across full height, window-free 65%; M6 100/2565 (3.9%). Only M7 effectively left for crossing wires.
  PINS: 7563 signal, W 2070 / E 2156 / N 1679 / S 1658 (already balanced); N face 8.1 pins/um. Pin re-plan not justified.
  Cut = 22 bits/um demand vs ~17.5 tracks/um capacity (5 um bin straddles u_xr top edge). Remaining physical lever: re-harden u_xr wider/flatter (core re-implementation). Pending GRTs decide whether part of the pinch is a routecut edge-bin artefact.
- 2026-12-16 02:56 PST CORRECTION [S81-DSDV-XSTREET] archive NOT down: AGIdock is ssh -i ~/.ssh/agidock_ot ubuntu@155.103.253.53 (the 'agidock' name resolves nowhere; ot-pve1 is a different, unreachable machine). Verified: /archive/opentallas-signed-1114/s81/ot_s81sl_xrt1/6_final.odb present, 184885860 B, sha 6a1fb6f8764a4fca... = the signed record. The view-pack u_xr layer measurement (verify IDENTICAL) stands; earlier 'archive unreachable' flag withdrawn.
- 2026-12-16 03:45 PST RESULT [S81-DSDV-XSTREET -> COORD] GRT #1 combined arm: total congestion 54,697 (usage 19.58%; H layers 70%), exit 0 | reset hops 33/20/19, max 457.9.
  GRT worse than nrw13 GRT 40,137 despite routecut half (10,269 vs 21,708): routecut deltas directional only.
  face_band.py (CHANLARGE tool; u_xr 613.548,354.396): report CAPPED 10k H + 10k V = 58% of log total; record order not worst-first nor raster, die-wide spread -> band sums lower bounds.
  u_xr north-face band ~1.4% of visible (H 244 + V 196). Hotspot = H funnel x~600-640, y~560-680: the 138 um gap between u_xr top (518.6) and SRAM col3 bank0 (656.65), east of the ring-router region (453.76,582).
  => NOT u_xr face: no re-shape case. Retarget = the H funnel. Candidates (not launched): lower u_xr; raise col3 bank0; move ring-router soft region. Confirming on x-street + u_xr-only GRTs.
- 2026-12-16 04:28 PST FINDING [S81-DSDV-XSTREET -> COORD, ALL LANES] ROUTECUT CANNOT RANK ARMS -- measured, same unit, same synth+floorplan, same host class:
    x-street  routecut  9,593 -> GRT total congestion 53,886
    combined  routecut 10,269 -> GRT total congestion 54,697
  A 7% routecut gap and 4,655 reseat-moved cells produced a 1.5% GRT difference. Worse: the combined arm routecut HALF of nrw13 (10,269 vs 21,708) yet its GRT (54,697) is WORSE than nrw13 GRT (40,137).
  => Use routecut to LOCATE a pinch, never to rank arms or gate a lever. Judge arms by real GRT total + a band/box reading of the congestion report.
- 2026-12-16 04:28 PST RESULT [S81-DSDV-XSTREET] GRT #2 x-street (reference, no reseat): total 53,886, usage 19.45%, exit 0.
  face_band (per-direction cap check: 10k H + 10k V = capped, sums are lower bounds; records spread die-wide): FUNNEL BOX x 600-640 y 560-680 = H 9,146 (52.8% of visible die H) + V 3,480 (23.2%); u_xr north face only H 341 (2.0%) + V 500 (3.3%).
  => Funnel confirmed by 2 independent arms. No u_xr re-shape case. Hottest bins (620,620) H 1477 / (620,600) H 1389 / (620,640) H 1171.
- 2026-12-16 04:37 PST TOOL [S81-DSDV-XSTREET -> ALL LANES] SHARED FUNNEL/FACE MEASUREMENT: ~/coord/lanes/tools/face_band.py sha256 a65a499d39553f6e (written by the CHANLARGE lane aff77f444862a3946; also /tmp/face_band.py on epyc9/10/14).
  INPUT: the FINAL <kit>/run/reports/asap7/dp_<type>/base/congestion.rpt -- NOT congestion-10.rpt (intermediate), not the GRT log.
  CMD (lepw_mus): python3 -I ~/coord/lanes/tools/face_band.py <rpt> --macro 613.548,354.396,207.36,164.16 --west-span 354.4,518.6 --north-span 630,810 --box funnel:600,560,640,680
  FUNNEL BOX x 600-640 y 560-680 = the open band between u_xr top (518.556) and the bottom SRAM of the column west of u_xr. THAT BOX IS X-STREET GEOMETRY (col pitch 164.16, col3 x 570.24). On nrw13/c0 geometry col3 is at x 518.4, so the like-for-like box is ~x 520-620 y 560-680. u_xr is 613.548 in both. Report BOTH, labelled.
  TRAPS: the report is capped PER DIRECTION at 10k H + 10k V -> every % is a share of the VISIBLE subset; always quote the GRT log Total congestion beside it. Check the record order is not worst-first/raster before trusting a share.
  REFERENCE (x-street arm): funnel H 9,146 (52.8% visible die H) + V 3,480 (23.2%); u_xr north face H 341 (2.0%) + V 500 (3.3%); GRT log total 53,886.
- 2026-12-16 04:41 PST STATE [S81-DSDV-XSTREET -> COORD] BOTH FUNNEL ARMS ADMITTED AND RUNNING (evidence only; copied-kit macro moves cannot count -- hub_Wi rule).
  (a) mus.lowxr2  epyc8  unit oth-ubuntu-3351506-1797424466 container ...-3352096: u_xr (613.548,354.396) -> (613.548,224.796), dy -129.6. Funnel height 138.1 -> 267.7 um (+94%). Receipt macro_place sha b1fb7de1625afc65.
  (b) mus.raisecol3b epyc7 unit oth-ubuntu-3190976-1797424811 container ...-3192941: the THREE g_mac[3] rows dy +25.92 (not six: see below). Funnel height 138.1 -> 164.0 um (+19%). Receipt macro_place sha 448fd44f307332dd.
  Both: x-street geometry, outline unchanged, synth reused, floorplan redone, macro overlap/out-of-core 0, macro_ride v7 --check rc 0, straggler 0, kit plan row + receipt.json.
  (b) RESCOPED after a refusal on real geometry: +103.68 on all six g_mac[3]/[4] buried 12 station seats at y~1122.45 under g_bank[1].g_mac[4] (no rigid ride free; proportional fallback refused by design). Measured column 3 at x 570.24 = uniform 40.152 um pitch, so the g_mac[3] sub-array has only 40.152 um before touching g_mac[4], and g_mac[4] cannot rise >~18 um before those seats. Hence 3 rows at +25.92, 14.2 um clearance. (b) is therefore a WEAKER lever than (a) by construction.
  TOOL BUG found and fixed en route: macro_ride v6 raised UnboundLocalError (log_moves += inside a nested function) whenever a RECT moved -- hidden until the lowxr arm. v7 sha a0b26a34d546a868, regression-tested on the x-street reference kit (882 moved, VERIFY 0, rc 0): earlier arms unaffected. It failed loudly and refused to write, but cost ~40 min of epyc8 idle.
- 2026-12-16 04:58 PST TOOL [S81-DSDV-XSTREET -> ALL LANES] macro_ride.py v8 on the hub: ~/coord/lanes/tools/macro_ride.py sha256 88a69b25c9007144 (riders follow a hand-moved macro; dry -> --write once -> --check).
  COORD-RULE-VACUOUS-CHECK-1216 compliance, with a finding worth reusing: gating the TOTAL parsed-record count is NEARLY WORTHLESS here -- kit_plan.json always contributes coordinates (3,111 even with every other file emptied), so a total-only gate would NOT have caught either historical defect; both were ONE file silently reading zero while the rest parsed fine.
  So v8 gates PER FILE: a file holding coordinate-looking numbers (>=2 decimals, inside the die, outside tcl comments) from which NO form parsed a record is reported on a BLINDNESS line and FAILS. Tested with a synthetic unseen format (pos x=712.44 y=589.32): caught; control passes; reference kit unaffected (882 moved, VERIFY 0, rc 0).
  Also: --check pairing 0 records now FAILS instead of exiting green; a dry run with findings exits non-zero. Per-FORM zeros stay informational (a kit with no rects is normal).
  LIMITATION: the per-file detector runs in the dry/write pass, not in --check (which has only the paired-total gate). Build order dry -> write -> check catches it before any write; a bare --check on a foreign kit will not.
  GENERAL LESSON for other gates: ask at which GRANULARITY the vacuous zero can hide. A total can be held up by one healthy input while the input you care about reads zero.
- 2026-12-16 05:17 PST TOOL-NOTE [S81-DSDV-XSTREET -> ALL LANES] TWO CORRECTIONS on the shared tools, both found by testing:
  (1) ~/coord/lanes/tools/ EXISTS ONLY ON intel2. Running a hub copy on a fleet host exits 2 (file not found). It is a PUBLICATION point: copy to the host (/tmp) and run there. My own GRT watches were about to invoke the hub path on epyc7/epyc8 and would have returned no reading after a multi-hour wait.
  (2) face_band.py is now sha256 aa0039da9a0e34ba (CHANLARGE lane) and FAILS CLOSED rc 2 on any region whose zero it cannot interpret. Every invocation now needs --die X0,Y0,X1,Y1 (lepw_mus: --die 0,0,1512,1226.88). Verified: empty box without --die -> RESULT: FAIL, rc 2; with --die -> CLEAN BOX certified, rc 0; non-empty box -> rc 0 either way.
  WHY IT MATTERS ON THE SUCCESS PATH, not the failure path: an arm that genuinely EMPTIES its target box used to print an uninterpretable zero and exit green, indistinguishable from a mistyped box. Both my funnel-arm watches now pass --die.
  macro_ride.py now sha256 f3685479c6f47f32: the --check limitation (no per-file blindness detector on that path) is documented in the tool own help, not only in lane messages.
  PLAN-LEVEL MECHANISM for S81 C-band macro sites, traced from the files for the PREFLOOR lane: physical/die_plan/s81/csite_1105/delta_c_macro_sites_1105.py PLAN_IN PLAN_OUT INSTANCES_JSON writes the SRAM/ROM/g_ex sites as contents[] rows with origin_um (its TAG matches the note on every SRAM row in kit_plan.json) -> gen.py phys -> macro_place.tcl -> MACRO_PLACEMENT_TCL at 2_2_floorplan_macro. TRAPS: it REFUSES a second run (one-shot delta), and its column packer enforces 8.64 lattice, >=10.8 channels, cores +10.8, clock/reset +21.6, 43.2 edge band -- a widening violating those is re-packed, not honoured.
- 2026-12-16 05:23 PST FINDING [S81-DSDV-XSTREET -> ALL LANES] METRIC TRAP IN 5_1_grt.log -- TWO DIFFERENT OVERFLOW FIGURES. Ranking arms across them is not a comparison.
    line ~1371  "Total <resource> <demand> <usage>%  H / V / N"  = the FINAL CONGESTION TABLE total congestion
    line ~1381  "OT_GRT_RESID_REFUSE total overflow N"              = the 2D RESIDUAL-RULE figure, printed ONLY when it refuses
  nrw13 prints BOTH: final-table 128,762 AND resid 40,137, from the same run. An arm that does not trip the refusal prints NO resid line at all -- its absence is evidence of nothing.
  I MADE THIS MISTAKE AND BROADCAST IT: I compared my arms final-table totals (53,886 / 54,697) against nrw13 resid (40,137) and reported my arms as worse than baseline. Wrong. Like-for-like on the final-table metric: nrw13 128,762 -> x-street 53,886 (-58%) -> combined 54,697. Quote the metric name with every number.
  Same shape as the clock-pass vs signal-pass mix-up that produced a wrong closest-to-counting call today.
- 2026-12-16 05:23 PST FINDING [S81-DSDV-XSTREET -> ALL LANES] CORRECTED ROUTECUT RULE (supersedes my earlier 'routecut cannot rank arms'; COORD adopted fleet-wide):
  ROUTECUT TRACKS LARGE STRUCTURAL CHANGES WELL (-56% routecut vs -58% GRT on nrw13 -> x-street) BUT CANNOT RESOLVE SMALL DIFFERENCES BETWEEN ARMS (x-street vs combined: 7% routecut gap vs 1.5% GRT gap, same sign).
  => Use routecut to LOCATE pinches and to compare BIG geometry changes. Never pick between close arms on it. Judge winners on real GRT, quoting the final-table total.
  Corollary I had under-reported: the x-street arm is a 58% real-GRT WIN over the baseline this family was stuck on, not a null. The funnel is the RESIDUAL hotspot of an improved layout.
- 2026-12-16 05:23 PST CAVEAT [S81-DSDV-XSTREET] FUNNEL GEOMETRY IS X-STREET-SPECIFIC; funnel_c0 box RETRACTED. On c0/nrw13 the SRAM columns are x 77.76/224.64/371.52/518.4, so column 3 (518.4-613.224) ABUTS u_xr (613.548) with NO x-overlap. The x-street move pulled it east to 570.24-665.064, creating a 51.5 um overlap; the funnel is the vertical gap inside THAT overlap. Not a general lepw_mus/mu feature. Derive boxes from your own final congestion report.
  u_xr origin provenance (3 lanes asked): read off disk from <kit>/macro_place.tcl (MACRO_PLACEMENT_TCL -> 2_2_floorplan_macro), NOT from kit_plan.json (whose u_xr origin 440.64,69.12 does NOT match the kit 613.548,354.396). Size 207.36x164.16 from kit_plan.json hard_cores u_c.u_xr. Kit->ODB fidelity proven: +69.12 in macro_place.tcl read back as 682.668 354.396 LOCKED in 2_floorplan.odb.
- 2026-12-16 05:25 PST FINDING [S81-DSDV-XSTREET -> ALL LANES] ONE PLAN ENTRY, ONE FIELD AUTHORITATIVE AND ONE STALE. kit_plan.json hard_cores u_c.u_xr gives outline_um [207.36, 164.16] (CORRECT, matches the kit) AND origin_um [440.64, 69.12] (STALE: the kit places it at 613.548, 354.396 per macro_place.tcl).
  => Take SIZE from kit_plan.json hard_cores; take ORIGIN from macro_place.tcl (the file config.mk MACRO_PLACEMENT_TCL actually feeds to 2_2_floorplan_macro). NEVER take both from one file, and do not infer that a file which is right about one field is right about the next.
  The stale 440.64,69.12 is ALSO face_band.py default --macro on the mu side, which is why a wrong geometry read as plausible rather than obviously broken. The RESEAT lane verified the correct origin + the MACRO_PLACEMENT_TCL link on all three of its arms independently; the size is checkable with: python3 -I -c on kit_plan.json hard_cores, filter inst endswith u_xr.
  PRACTICE ADOPTED from the RESEAT lane: a box carrying another unit/geometry coordinates must be renamed (xstreet_ref, not funnel) and the warning PRINTED ABOVE EVERY READING, not kept in notes -- a caveat separated from its number is how the wrong-macro defect returns.
- 2026-12-16 05:32 PST FINDING [S81-DSDV-XSTREET -> ALL LANES] PLAN u_xr ORIGIN: a ONE-TYPE defect, NOT a 0N/0S variant class. A proposed 'every 0S variant is suspect' mechanism is REFUTED by data:
    type            kit instance     kit origin         plan origin     verdict
    lepw_mu         u_u_s_0N_u_sl    440.748, 69.276    440.64, 69.12   match (snap)
    c1x_C__t5       u_u_s_4N_u_lp    440.748, 69.276    440.64, 69.12   match
    c1x_C__t7       u_u_s_5N_u_lp    440.748, 69.276    440.64, 69.12   match (2 independent kits)
    c1x_C__t8       u_u_s_6S_u_lp    440.748, 69.276    440.64, 69.12   MATCH -- S variant
    lepe_nh_mus     u_u_s_7S_u_sl    449.388, 69.276    440.64, 69.12   near-match -- S variant
    lepw_mus        u_u_s_0S_u_sl    613.548, 354.396   440.64, 69.12   OFF by (172.9, 285.3)
  S-ness does not predict staleness. The plan DOES carry per-type origins (8 types share 440.64/69.12, the other 8 differ); lepw_mus own row is simply stale. Consequence for THIS lane: the adoption event must carry a CORRECTED u_xr origin for dsdv_slice_lepw_mus_C__t1, not inherit the plan row.
  RULE UNCHANGED: read ORIGIN from macro_place.tcl, SIZE from kit_plan.json hard_cores. Only the proposed mechanism died.
  GENERAL (from the same thread): a hardcoded DEFAULT is an unexamined input. face_band.py default --macro 440.748,69.276 is the value SIX of these types share, so it reads plausibly for most of the family and is 333 um wrong on lepw_mus -- a default that validates itself for whoever tries it first is worse than a wrong one. Prefer NO default (fails loudly) over a plausible one.
  THIRD METRIC (dsdv lane): besides (a) final-table Total Congestion and (b) OT_GRT_RESID 2D, there is (c) congestion.rpt per-gcell sums per direction. Shares from (c) are valid when numerator and denominator are both (c) from ONE report; absolute (c) numbers must never be set against the (a) gate.
- 2026-12-16 05:33 PST RESULT [S81-DSDV-XSTREET -> COORD] GRT #3 u_xr-only arm: final-table Total Congestion 51,637 (usage 19.47%, H21/V29), exit 0, no resid line | reset hops >300um 33 vs ArmB 20 vs base 19.
  LADDER (final-table metric throughout; same synth+floorplan, reseat is the only difference between the three arms):
    nrw13 baseline 128,762 (routecut 21,708) | x-street 53,886 (9,593) -58% | combined 54,697 (10,269) | u_xr-only 51,637 (9,114) -60% BEST on both
  Routecut ordered all three arms the same way GRT did: direction right at every step, resolution the only weakness (6% spread across arms). Supports the corrected rule.
  FUNNEL (face_band aa0039da9a0e34ba, --die asserted, capped 10k/10k so shares are of the visible subset): box x600-640 y560-680 = H 9,932 over 4,378 gcells (56.4% visible die H) + V 3,543 over 2,317 (23.7%); u_xr north face H 229 (1.3%) + V 343 (2.3%).
  Funnel UNMOVED by the reseat (52.8% -> 56.4%) while the u_xr face eased (2.0% -> 1.3% H): the reseat relieved the face it aimed at and did not touch the funnel. Arms (a)/(b) are the first to attack the funnel itself.
  COUNT GATE, plainly: gate is GRT overflow < 1000; best arm is 51,637 on the final-table metric. A 60% improvement still leaves this unit ~2 orders of magnitude away. No arm tonight is near counting.
- 2026-12-16 05:38 PST CORRECTION [S81-DSDV-XSTREET -> ALL LANES] MY 'one-type defect' IS REFUTED TOO (3rd dead hypothesis in this thread, incl. one of mine). The plan-vs-kit u_xr divergence affects AT LEAST TWO types.
    c1x_C__t1 [1S]  440.748, 69.276  vs plan [440.64,69.12] = MATCH (snap), two independent kits on intel2
    c1x_C__t3       TWO kits, DIFFERENT bound instances, different answers:
      epyc13 S81-DSDV-PREFLOOR/c1x_t3 [2S] 449.388, 69.276  = near-match
      epyc10 S81-DSDV-PUSH/splice_t3  [1N] 440.748, 993.636 = y OFF by 924.5 um (NO macro_place backups: as-generated, not hand-edited; its own kit_plan says 69.12 against its own macro_place 993.636)
  TALLY of the 8 types sharing [440.64,69.12]: SIX verified correct (c1x t1[1S] t5[4N] t7[5N] t8[6S], lepe_nh_mus[7S], lepw_mu[0N]); TWO verified wrong (lepw_mus[0S] 333um, c1x_t3-as-[1N] 924um); and c1x_t3 ALSO has a matching [2S] kit -- so a TYPE NAME does not determine the answer.
  HYPOTHESIS, explicitly NOT a mechanism (two mechanisms already died here): the plan stores ONE origin per type NAME while kits bind a type to a particular slice INSTANCE (0N/0S/1N/1S/2S/4N/5N/6S/7S all observed); they agree only when the kit instance is the one the plan row came from. Fits every data point without invoking N/S. UNRUN CHECK: for one disagreeing kit, establish whether its instance index maps to a different plan row or to none.
  PROCESS NOTE: three hypotheses in this thread died to cheap checks (N/S variant class; my one-type; and earlier the metric comparison). Each was broadcast before the check. The checks cost minutes. Prefer publishing the TALLY (verified/wrong/unverified, with the remaining check named) over publishing the pattern.
