
- 2026-12-16 05:35 PST RESULT [S81-NOMOVER-SWEEP -> COORD] alive-vs-spinning sweep, 14 jobs / 12 units. All numbers EXTRACTED from two samples 360 s apart (13:21:11 and 13:27:11 UTC = 05:21/05:27 PST) unless marked ESTIMATE. Ledger read on the hub (intel2 ~/coord, BLOCKERS.tsv 05:20 + GAP-AUDIT/GAP-UNITS.tsv 05:20 + NOPROG.tsv 05:22). NOTE: the ~/coord on the FLEET-OPS-R5 workstation is a different, incomplete copy -- OWNER-RULES-1206.md and lanes/BLOCKERS.tsv do not exist there. Everything below is from the hub copy.

  THREE PREMISES IN THE BRIEF ARE WRONG, with evidence:
  (a) "[S81-NOMOVER] means the ledger believes nobody owns these" -- NO. The bracket is `lane_of(container_dirs)` (gap_audit.py:87-92: regex `/private/([^/]+)/` | `/claude/([^/]+)/` | `/dev/shm/([^/]+)/`), i.e. the lane directory the job's kit sits in. S81-NOMOVER is a registered live lane (GAP-AUDIT/live_lanes.txt:38) with an active hub post (posts/S81-NOMOVER.md, 11401 B, last entry 2026-12-16 05:00 PST). The ledger's own `owner` column is populated on both rows: row 23 = S81-SVC-DSDV-LANE a4379739a43c9dda5, row 45 = S81-COL-LANE aeec90cb2c240882e. Nothing is flagged ownerless.
  (b) "place-stage ones -- get the global placement overflow trajectory" -- six of the seven place-stage jobs are PAST global placement. GP converged and wrote `[INFO GPL-1001] Global placement finished at iteration N` for every one of them. The stall is downstream, in 3_5_place_dp (detail placement). Only svc_lo_dsdv_svc_rs__t2 is still in GP.
  (c) "col_h9_r2...pv11b6518d, epyc14, grt" and "dsdv_slice_lepw_mu_C__t1, two CTS jobs" -- both stages have advanced. The column is in detail route (5_2_route) and both dsdv arms are in global route (5_1_grt). The 05:20 ledger now agrees on the column (RUNNING-IN-ROUTE).

  (1) ALIVE vs SPINNING. "Spinning" = CPU time advancing ~1:1 with wall clock while the stage log gains ZERO bytes. Six jobs, every one of them in 3_5_place_dp:
   SPINNING  svc_hi_dsdv_svc_rs__t1            epyc9  pid 3942243  cpu +357 s/359 s = 0.99 core; 3_5_place_dp.tmp.log 6908 -> 6908 B (0); silent 8.59 h
   SPINNING  svc_hi_dsdv_svc_pvso_entry__t1    epyc8  pid 2967007  cpu +360 s/360 s = 1.00 core; log 4975 -> 4975 B (0); silent 6.80 h
   SPINNING  svc_hi_dsdv_svc_rs__t5            epyc7  pid 3214560  cpu +360 s/360 s = 1.00 core; log 5671 -> 5671 B (0); silent 4.30 h
   SPINNING  svc_hi_dsdv_svc_pvso_entry__t1    epyc10 pid 2196587  cpu +358 s/358 s = 1.00 core; log 6056 -> 6056 B (0); silent 3.81 h
   SPINNING  svc_hi_dsdv_svc_pvso_entry__t2_rs epyc7  pid 876571   cpu +360 s/360 s = 1.00 core; log 6285 -> 6285 B (0); silent 3.45 h
   SPINNING  svc_hi_dsdv_svc_pvso_entry__t2    epyc7  pid 2840698  cpu +361 s/360 s = 1.00 core; log 6584 -> 6584 B (0); silent 2.32 h
   ALIVE     svc_hi_dsdv_svc_rs__t5_att        epyc10 pid 2725946  cpu 1.01 core; log 6568 -> 8102 B (+1534); silent 0.05 h -- IT CLEARED THE SAME STALL (see 2)
   ALIVE     svc_lo_dsdv_svc_rs__t2            epyc7  pid 1678593  cpu +485 s/360 s = 1.35 cores; 3_3_place_gp.tmp.log +790 B; silent 0.03 h -- but GP is oscillating (see 2)
   ALIVE     dsdv_slice_lepw_mu_C__t1 arm_B    epyc9  pid 45072    cpu 0.99 core; run_grt.log +106 B; silent 0.05 h
   WATCH     dsdv_slice_lepw_mu_C__t1 arm_A    epyc10 pid 4046097  cpu 0.99 core; 5_1_grt.tmp.log 97890 -> 97890 B (0); silent 0.20 h (11.8 min). Quiet, not hours; its last logged phase is pin access, which took 00:15:06 elapsed on this same unit, so a ~12 min gap is in-band. Not the spin class; worth one re-read.
   ALIVE     col_h9_r2 pv11b6518d              epyc14 pid 309610   cpu +4768 s/359 s = 13.3 cores; 5_2_route.tmp.log +190 B
   ALIVE     col_h9_r2 pv858fb2ba              epyc14 pid 325678   cpu +4637 s/359 s = 12.9 cores; +190 B
   ALIVE     col_h9_r2 pve3ab90e7              epyc14 pid 348449   cpu +4758 s/359 s = 13.3 cores; +189 B (ps showed Sl at one instant; the CPU delta settles it)
   ALIVE     col_h9_r0_p2 pv291547b4           epyc7  post-route generate_abstract, pid rolled 736369 -> 1064528; run_route.log +780 B

  (2) WHERE AND WHY. One cause covers all six spinners. Each is inside a single `detailed_placement` call and the last line in every log is the same:
      detailed_placement -use_diamond_legalizer -max_displacement "1124 2878"
      [INFO DPL-0005] Diamond search max displacement: +/- 20814 sites horizontally, +/- 10659 rows vertically.
      [INFO DPL-1101] Legalizing using diamond search.
   The knob is baked into the kit: config.mk:26 `export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {1124 2878}`. 1124 um / 0.054 um site = 20814 sites; 2878 um / 0.27 um row = 10659 rows -- the window is the whole core, so the legalizer may move any cell anywhere. The step before it is what makes that expensive: `OT_DPL_UNSTICK moved 91878-205674 cells out of macros / hard blockages (0 without an exit)`, so 92k-206k cells arrive illegal and each is re-sited by a core-wide diamond search, single-threaded, with no per-cell or per-iteration logging.
   Per unit: cells unstuck / window / time already in the call
      svc_hi_dsdv_svc_rs__t1             176143 / 16648 x 10785 / 8.59 h
      svc_hi_dsdv_svc_pvso_entry__t1 e8  165573 / 20814 x 10659 / 6.80 h
      svc_hi_dsdv_svc_pvso_entry__t1 e10 167369 / 20814 x 10659 / 3.81 h
      svc_hi_dsdv_svc_pvso_entry__t2     205674 / 18722 x 10785 / 2.32 h
      svc_hi_dsdv_svc_pvso_entry__t2_rs  104516 /  9296 x 10785 / 3.45 h
      svc_hi_dsdv_svc_rs__t5              91878 /  7537 x 10659 / 4.30 h
   IT TERMINATES -- this is the load-bearing datum. svc_hi_dsdv_svc_rs__t5_att sat in the identical call (162511 cells, 20481 x 10659) and finished: `Took 21022 seconds: detailed_placement -use_diamond_legalizer -max_displacement "1106 2878"`, 5.84 h, then `original HPWL 39747662.6 u / legalized HPWL 41206800.8 u / delta HPWL 4 %`, and it is now in improve_placement. So these six are pathologically slow, not hung, and none should be stopped. ESTIMATE from that one measured point: order 3-9 h per call, t5__t1 (8.59 h) already past it.
   Contrast that proves the cause is the window, not the design: every kit that PASSED this stage used about half the vertical extent -- col_h9_r2 pv11b6518d/pv858fb2ba `-max_displacement "1443 1227"` (26722 x 4544) took 15 s; col_h9_r0_p2 pv291547b4 `"1443 1279"` took 37 s; dsdv arm_A `"1512 1227"` took 85 s; and col_h9_r2 pve3ab90e7 used plain `detailed_placement` (500 x 100) and took 33 s. Those kits also only had 10879-21642 cells to unstick.
   GP overflow trajectory, place-stage units (the brief's question): FALLING AND CONVERGED for all six spinners plus t5_att. Last reported GP row, overflow / HPWL in um:
      svc_hi_dsdv_svc_pvso_entry__t2_rs  iter 427  ovf 0.2962  HPWL 2.157766e+07  (target -overflow 0.3, finished)
      svc_hi_dsdv_svc_rs__t5             iter 400  ovf 0.1986  HPWL 2.589379e+07
      svc_hi_dsdv_svc_pvso_entry__t2     iter 414  ovf 0.1941  HPWL 3.836177e+07
      svc_hi_dsdv_svc_pvso_entry__t1 e8  iter 460  ovf 0.1971  HPWL 3.784592e+07
      svc_hi_dsdv_svc_pvso_entry__t1 e10 iter 411  ovf 0.1995  HPWL 3.869794e+07
      svc_hi_dsdv_svc_rs__t1             iter 415  ovf 0.1972  HPWL 4.188815e+07  (+4.92 %, +6.28 % on the last two steps -- HPWL rising into the finish)
      svc_hi_dsdv_svc_rs__t5_att         iter 397  ovf 0.1996  HPWL 3.412471e+07
   The one unit whose GP is NOT converging is svc_lo_dsdv_svc_rs__t2 (epyc7), and it is OSCILLATING, not flat: overflow runs 0.8656 down to 0.3202 by iter 2260, then snaps back to 0.6875 at iter 2270 with HPWL +50.34 %, falls again to 0.3194 by iter 2380. Cause is in the tool's own lines: `[INFO GPL-0087] Routability end iteration: increase inflation and revert back to snapshot` at `[INFO GPL-0040] Routability iteration: 20`. Routing overflow is coming down slowly across reverts -- `GPL-0041 Total routing overflow: 48885.1880 -> 45475.2383 -> 41732.0416 -> 40201.1287` with `GPL-0042 Number of overflowed tiles: 495506 (3.57%) -> 508278 (3.67%) -> 449914 (3.24%) -> 469253 (3.38%)`, i.e. the tile count itself oscillates. NOPROG agrees: `gpl_overflow best 0.2982 last 0.6043 rows 231 window-gain 65.5%; stagnant 1.7 h`. It has burned 2380+ GP iterations and 20 routability reverts without clearing its 0.2 target.
   The GRT one (col_h9_r2 pv11b6518d) reached ZERO overflow and is past GRT: `OT congestion iteration 0/50: 2D overflow 299 (H 0 V 299)` then `1/50: 0`, back to `2/50: 113` after layer assignment, then `3/50: 25 -> 4/50: 3 -> 5/50: 0`, and `OT layer overflow final: total 0` with max layer use M2 14.1 % / M9 0.1 %. `Took 179 seconds: global_route`. It is now in detail route, iteration 1, after `[INFO DRT-0199] Number of violations = 36438` on the 0th pass. Siblings: pv858fb2ba ovf 4725 -> 0 by iter 4/50, 34593 violations at pass 0; pve3ab90e7 ovf 299 -> 0 by iter 5/50, 32875 at pass 0. For reference the already-finished pv291547b4 started at `2D overflow 1247321 (H 1247300 V 21) max 75 on 120397 edges` and still closed to 0 by iteration 10/50, then routed clean: `[INFO DRT-0198] Complete detail routing`, `Number of violations = 0`, `Took 10573 seconds`.
   dsdv_slice_lepw_mu_C__t1: no 3D overflow number exists yet for either arm -- both only just entered GRT. arm_B is still printing the `GRT-0053` resource table (Blockages 1035681, 6102 clock nets, derate 25.8-44.4 % per layer); arm_A is further on, past `DRT-0166 Complete pin access` and into `OT_GRT_CLOCK_FIRST phase 1: 5991 clock nets routed in 188 s; phase 2: 519792 other nets`. arm_B's CTS closed badly: `OT_CTS_POST_TIMING setup_ws -307.37 setup_tns -93910.4 hold_ws -299.76 hold_tns -1126047.2` after a 13974 s cts_post.

  (3) DUPLICATES -- two units on two hosts, nothing cancelled or stopped by me.
   svc_hi_dsdv_svc_pvso_entry__t1: epyc8 pid 2967007, kit .../private/S81-SVC-HI-RELAUNCH/svc_hi_dsdv_svc_pvso_entry__t1_1215195718/gen (plain) vs epyc10 pid 2196587, kit .../S81-SVC-HI-RELAUNCH/rowspread/kit_s13/gen (row-spread). ONE lane owns both. They are different floorplan arms, not an accidental double-launch: GP ran 2988 s vs 3657 s and unstuck 165573 vs 167369 cells. But the row spread did NOT change what matters -- both landed on the identical window 20814 x 10659 from the identical `-max_displacement {1124 2878}`, and both are stalled at the same DPL-1101 line. FURTHER ALONG: epyc8, 6.80 h into the single legalizer call vs epyc10's 3.81 h. REDUNDANT: as a progress race, epyc10 is behind with no compensating difference, since the spread did not move the displacement window; as a design question the row-spread arm is the one with information in it. Both will finish on their own (see 2). Your call -- I am not cancelling either.
   dsdv_slice_lepw_mu_C__t1: epyc10 .../S81-DSDV-CHANLARGE/arm_A vs epyc9 .../S81-DSDV-CHANLARGE/arm_B. These are the lane's two deliberate channel-large arms (directory names arm_A / arm_B), started 2 min apart (03:00:03 and 03:02:18 UTC), so this is the owner's parallel-ladder pattern, not a duplicate to clean up. FURTHER ALONG: arm_A, clearly -- 5_1_grt.tmp.log 97890 B / 1379 lines and into the clock-first signal phase, vs arm_B 18427 B / 374 lines still in the resource table. arm_A also spent 1116 s in GP and 85 s in the legalizer against arm_B's 2594 s and a 6:13:35 CTS. REDUNDANT: neither, under aggressive-first; if you want the CPU back, arm_B is the one that is behind on every stage and whose CTS timing is the worse of the two.

  (4) OWNERSHIP -- none of these is ownerless. Live lanes, from hub posts touched today:
   col_h9_r2 pv11b6518d / pv858fb2ba / pve3ab90e7, col_h9_r0_p2 pv291547b4 -> S81-NOMOVER (posts/S81-NOMOVER.md 12-16 04:45 and 05:00 name these three container ids and say they run as-is); ledger live_owner S81-COL-LANE.
   svc_lo_dsdv_svc_rs__t2, svc_hi pvso_entry__t2, pvso_entry__t2_rs, rs__t5 -> S81-NOMOVER launched and tracks them (12-16 03:10 "RUNNING on epyc7 (mine)"); ledger live_owner S81-SVC-DSDV-LANE (post 12-16 00:44).
   svc_hi pvso_entry__t1, rs__t1, rs__t5_att -> S81-SVC-HI-RELAUNCH (post 12-16 03:32).
   dsdv_slice_lepw_mu_C__t1 -> S81-DSDV-CHANLARGE (arm dirs); ledger live_owner S81-SVC-DSDV-LANE.
   The stall CLASS is being reported hourly by NOPROG-FIX-1115 (post 12-16 04:52, 91 mentions of svc_hi_dsdv_svc_rs__t1) but that lane posts the symptom only -- no cause and no fix for DPL-1101 appears in its post. That is the gap, and it is a class gap, not nine unit gaps.

  WHAT I PROPOSE, one action, not per-unit: give the kit generator a bounded vertical `-max_displacement` for 3_5_place_dp (the passing kits' ~1227-1279 um, against the current 2878-2912 um) and leave every running job alone to finish. Changing it needs a kit regeneration, so it helps the next launch, not these fourteen. I have launched nothing and cancelled nothing.

  SCOPE AND SIZES EXAMINED (so a null result is distinguishable from a missing one). 12 units / 14 running jobs, from BLOCKERS.tsv rows 23/45/48/52 plus every GAP-UNITS row whose first_blocker carries a [S81-NOMOVER] tag or whose class is SILENT-3H-*. Every stage log was read with its byte size and line count recorded; smallest 4975 B / 72 lines (pvso_entry__t1 epyc8 3_5_place_dp.tmp.log), largest 1021217 B (col pv11b6518d run_route.log). No kit directory was missing and no log was unreadable. Zero-byte files found: grt_antennas.log on all three col_h9_r2 kits -- CHECKED, not a hole: the fully routed sibling pv291547b4 also has grt_antennas.log, drt_antennas.log and 5_route_drc.rpt at 0 B alongside `Number of violations = 0`, so empty here means no violations reported, not a check that did not run.
  TWO LEDGER DISAGREEMENTS worth a fix: (i) BLOCKERS.tsv at 05:20 lists svc_hi_dsdv_svc_rs__t5_att as SILENT-3H-IN-PLACE while NOPROG.tsv at 05:22 lists it PROGRESSING -- NOPROG is right, I measured +1534 B of log growth; the BLOCKERS log_age comes from the newest log anywhere in the kit, which picks up review/ and smell_review/ side-job logs and so reads both too old and too new. (ii) The NOPROG.tsv header says the noprog.timer watchdog "DOES ot-heavy-stop NO-PROGRESS jobs". For these it does not: noprog.timer is enabled and active (last run 13:15 UTC) but every recent NOPROG-WATCHDOG notice ends "Not cancelled (lane-own kit, COORD 11-22)", and ~/.local/state/noprog/actions.jsonl is stale on all four hosts (epyc7 Dec 9, epyc8 Dec 8, epyc9 Dec 13, epyc10 Dec 10). So nothing here is at risk of being auto-stopped -- which is the right outcome given (2), but the header overstates the watchdog.
  SAME CLASS, OTHER LANES' ROWS (read-only, flagged not touched): the DPL-1101 stall is not confined to my scope. NOPROG.tsv 05:22 carries svc_lo_dsdv_svc_rs_w__t1 (epyc8 S81-SVC-HPWL-ARMS/armB, 6.6 h), svc_lo_dsdv_svc_rs__t5 (epyc7 S81-SVC-STACK13, 2.6 h), svc_lo_dsdv_svc_rs__t3 (epyc7 S81-SVC-STACK13, 2.4 h) and svc_lo_dsdv_svc_rs__t7 (epyc7 S81-SVC-STACK13, 2.1 h) with the identical last line. With my six that is ten jobs in one class. The 05:20 ledger has since added svc_lo_dsdv_svc_rs__t3 to SILENT-3H-IN-PLACE. Also visible: svc_lo_dsdv_svc_rs_w__t1 is running on four hosts at once (epyc8 armB, epyc9 armC, epyc14 armG, epyc7 armD) and svc_lo_dsdv_svc_rs__t5 and __t7 on two each across S81-SVC-STACK13 / S81-SVC-HPWL-ARMS / S81-SVC-DSDV-LANE -- those are other lanes' rows and I have not touched them.

- 2026-12-16 06:00 PST RESULT [S81-NOMOVER-SWEEP -> COORD] window sizing. Answers to (1)-(4), plus a CORRECTION TO MY OWN 05:35 REPORT that you have already accepted and repeated.

  CORRECTION FIRST, because it changes the shape of the problem. At 05:35 I wrote that "kits using about half the vertical extent finish the same stage in 15-85 seconds", and you restated it as a bounded-vs-core-wide distinction. That framing is WRONG and I should not have used it. EXTRACTED from the kits' own config.mk:
    col_h9_r2 pv11b6518d  DIE_AREA 0 0 1442.88 1226.88  -> -max_displacement {1443 1227}
    dsdv arm_A            DIE_AREA 0 0 1512    1226.88  -> -max_displacement {1512 1227}
    svc_hi rs__t5         DIE_AREA 0 0  406.08 2877.12  -> -max_displacement { 407 2878}
    svc_hi rs__t5_att     DIE_AREA 0 0 1105.92 2877.12  -> -max_displacement {1106 2878}
  Every one of those is ceil() of the full die outline. The fast kits were never "bounded" -- they are core-wide too; they just sit on a SHORTER die (1227 um vs 2878 um). There is no bounded-window population to compare against. The defect is therefore not "some kits got the wrong window", it is "the whole-outline rule has no absolute cap, so the cost grows without limit as dies get taller and denser".

  (1) WHERE 1124 x 2878 COMES FROM: derived from the die, by design, in one line. tools/die_plan/gen_phys.py:_dpl_args() lines 594-595:
      w,h=(int(math.ceil(float(x))) for x in outline)
      return [f"export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {{{w} {h}}}"]
   Not hardcoded and not copied: it is ceil(outline_w), ceil(outline_h) in um, per kit, which is why every unit carries a different pair. Proven by arithmetic against DIE_AREA above, and against DPL-0005 three ways: 1124/0.054 um site = 20814 sites, 1106/0.054 = 20481, 1443/0.054 = 26722, and 2878/0.27 um row = 10659, 1227/0.27 = 4544, 1279/0.27 = 4737 -- each matches the tool's own DPL-0005 line exactly.
   The docstring states the intent and the justification (gen_phys.py:571-578): "every kit-level diamond call gets the whole kit outline as its search window", because "the OpenROAD default window (+-500 sites = 27 um, +-100 rows) is smaller than a QC face block (FIRM ring cells + pin registers, ~42 x 55 um at ~87 % row use)" where "repair_design wire buffers ... had no free row segment within 27 um (largest gap 0.918 um)". The closing argument is "Diamond places nearest-first, so a cell that finds a site inside the default window lands on the same site; the wider window only reaches past a full block."
   THAT ARGUMENT IS SOUND FOR THE RESULT AND SILENT ON THE RUNTIME. It is true that widening cannot worsen the placement. It is false that widening is free, because the cost is in the SEARCH, not the landing -- and the repo already says so, in tools/die_plan/dpl_unstick.py:4-5: "diamond-legalizer kits search the whole block (-max_displacement {W H}); thousands of movable cells enter 3_5 on top of hard macros or hard blockages, and each is searched outward from deep inside (millions of sites per cell, no log output)".
   A SECOND SITE injects the same core-wide window at run time when a kit has none: tools/orfs_dpl_diamond.py:25-26 and 40-41 (mirrored in physical/common_flow/grt183_make.sh) append "-max_displacement {ceil(coreArea dx) ceil(coreArea dy)}". Provenance comment DPL-DIEWIN (grt183_make.sh:182-185, TOOL-ABORT 12-05): the widening to the whole core was introduced to fix ONE max-wire repair buffer inside a macro-covered region on col_h9_r2 pv40e9fb5a.
   SO THE DEFECT IS NINE DAYS OLD AND ALREADY DIAGNOSED. dpl_unstick.py's own header calls it "the silent 1-5 h 3_5 detailed_placement stall (STACK-TOOLS R19, 12-07)" and ships a MITIGATION, not a fix: move the trapped cells just outside the macro first. Measured there on kv3_pc_v1: "16,424 cells moved; detailed_placement 6,529 s -> 542 s". On the S81 svc blocks that same hook is moving 91,878-205,674 cells -- 6-13x the case it was tuned on -- and the stall survives it.

  (2) HOW MUCH OF THE WINDOW IS DEAD. OpenROAD reports the displacement it actually used. EXTRACTED, every run that finished this stage:
      kit                     window granted (um)   max displacement used   avg    detailed_placement time
      col pv11b6518d           1443 x 1227            24.9 um               0.4 u      15 s
      col pv291547b4           1443 x 1279           104.0 um               0.6 u      37 s
      col pve3ab90e7           ORFS default 27 x 27  112.2 um               1.1 u      33 s
      svc rs__t5_att           1106 x 2878           142.7 um               3.4 u   21022 s
      dsdv arm_A               1512 x 1227           173.3 um               1.9 u      85 s
   THE LARGEST DISPLACEMENT ANY PASSING RUN EVER USED IS 173.3 um. Against the tallest granted window (2878 um) that is 6.0 %; against the shortest granted vertical window (1227 um) it is 14.1 %. On the one core-wide-window run that finished, t5_att, 142.7 um of a 2878 um vertical half-window was used: 95.0 % of the vertical extent it was given is dead, and it paid 5.84 h to search it.
   One line in pve3ab90e7's log is worth quoting because it corrects a natural assumption: "Search window extendable up to the max displacement cap of +/-500 sites, +/-100 rows near walls." -max_displacement caps the per-step search window, NOT the achievable displacement -- which is why pve3ab90e7 reached 112.2 um while being given only 27 um. So the window does not bound how far a cell can end up; it bounds how hard the tool looks before it gets there.
   Density is NOT the discriminator, so I am not claiming it: col pv11b6518d legalized in 15 s at 47.4 % utilization while svc t2_rs is stalled at 46.6 %. The two things that do track the cost are the cell count entering legalization after the unstick (10,879-21,642 on the fast kits vs 91,878-205,674 on the stalled ones) and the vertical search extent (4,544 rows vs 10,659). Their product differs by ~23x; the observed runtime differs by >800x, so the scaling is strongly super-linear in the window -- consistent with dpl_unstick.py's "millions of sites per cell".
   DPL-0009 utilization / core area, for the record: col pv11b6518d 47.4 % of 1747248 um^2; dsdv arm_A 34.7 % of 1831453; t5_att 58.0 % of 3147525; svc rs__t1 71.1 % of 2583473; svc t2_rs 46.6 % of 1429689.

  (3) FLEET-WIDE COUNT, not a sample. Every config.mk under /srv/opentallas-scratch, /srv/opentallas-scratch2 and /dev/shm on all eight build hosts, classified by its DETAIL_PLACEMENT_ARGS against its own DIE_AREA/CORE_AREA.
      config.mk examined                                          66832
      A  no DETAIL_PLACEMENT_ARGS (ORFS default legalizer)        63756
      C  diamond, -max_displacement == full outline                2348
      B  diamond, no window -> core-wide injected at run time       695
      D1 diamond, window 75-99 % of outline height                   27
      D3 diamond, window under 40 % of outline height                 2
      E  DETAIL_PLACEMENT_ARGS present but not diamond                 2
      Y  window present, no DIE_AREA/CORE_AREA to compare             2
   Of the 3072 diamond kits: 3043 carry a core-wide window (C+B) = 99.06 %, and 29 do not (D1+D3) = 0.94 %. The 29 are anomalies rather than a designed alternative, because gen_phys._dpl_args has exactly two outputs -- no window at all (outline=None) or the full outline -- and neither is a bounded window. There is no bounded mode in the code to count.
   Honest limits on that number: it counts config.mk FILES, i.e. kit instances across attempts, hosts and copies, not distinct design units; I did not count distinct DESIGN_NAME. The two Y files I chased down rather than passing over them -- both are pytest fixtures, 209 bytes each, .../KV-AREA/rst/suite/tmp2_*/popen-gw*/test_diamond_kit_gets_the_hook0/config.mk, written by tools/die_plan/test_dpl_unstick.py:15; not real kits, and excluded from the ratio above.

  (4) PROPOSED WINDOW, and what it gives up. Cap the window absolutely instead of taking the outline, in gen_phys._dpl_args after line 594:
      cap = int(budgets.get("dpl_window_cap_um") or 400)
      w, h = min(w, cap), min(h, cap)
   400 um is justified by (2): 2.31x the largest displacement any passing run has ever used (173.3 um); 7.3x the 55 um QC face block whose 27 um default window motivated the widening in the first place (gen_phys.py:574); and 3.7x the deepest macro escape the unstick hook has ever needed ("farthest 79.3 um" on the svc kits, 109.3 um on the columns, "0 without an exit" in every case). It shrinks the vertical extent on the svc blocks 2878 -> 400 um, 7.2x, and since runtime is super-linear in the window the ESTIMATE is a speedup of at least 7x and probably much more; the nearest measured analogue is dpl_unstick.py's 6529 s -> 542 s (12x) for a comparable reduction in search work.
   WHAT IT WOULD NOT LEGALISE: any cell whose nearest legal site is more than 400 um away. No run on this fleet has ever needed that -- the maximum ever observed is 173.3 um -- but a genuinely saturated region, where a contiguous band taller than 400 um is fully occupied by macros and full rows, would leave such a cell illegal where the uncapped window would have placed it. THE HONEST UNKNOWN: I have not measured the tallest single macro or the tallest fully-occupied contiguous band in these blocks, so I cannot promise 400 um clears every obstruction in the S81 svc outline; if one exceeds it, a cell trapped mid-band fails.
   WHY THAT RISK IS SMALL: the uncapped pass is ALREADY IN THE TREE AS A FALLBACK. tools/orfs_dpl_diamond.py and physical/common_flow/grt183_make.sh re-run a diamond pass with a core-area window whenever check_placement fails. So a cap makes the fast path fast and leaves the exhaustive search for the cells that actually need it: capability is deferred, not removed. I would add the same fallback at the place stage, where today there is none.
   AND THE COUNTER-EVIDENCE I OWE YOU: a small window is not automatically faster. col_h9_r2 pve3ab90e7, same DIE_AREA as its siblings, ran on the ORFS default 27 um window and took 33 s where its core-wide sibling pv11b6518d took 15 s -- with a small window the legalizer does more incremental row shifting. On an easy block the window barely matters. The case for capping rests entirely on the hard blocks, where it is the difference between 85 s and 21022 s.

  IS IT A PR: yes, and the surface is small -- gen_phys._dpl_args (one production call site, gen_phys.py:9783), the runtime injection in tools/orfs_dpl_diamond.py:25-26/40-41 and its mirror in physical/common_flow/grt183_make.sh, and the window constants in tools/die_plan/test_dpl_legalizer.py:52-81. It changes kit GENERATION only, so it helps the next launch and none of the fourteen jobs now running. I have not opened it and I have not touched a running job, a kit or a ledger row.
  SIZES EXAMINED: 66832 config.mk across 8 hosts for the count (per-host 5759 / 26871 / 6266 / <epyc10> / 15020 / 3079 / 7983 / 1854); 6 completed 3_5_place_dp logs for the displacement table, 9483-11092 B and 152-180 lines each; gen_phys.py lines 562-603, dpl_unstick.py lines 1-40, grt183_make.sh lines 180-215, orfs_dpl_diamond.py lines 7-41. One file I expected was absent and I chased it: t5_att's 3_5_place_dp.tmp.log is gone because the stage COMPLETED and ORFS renamed it to 3_5_place_dp.log (11092 B, 13:41) -- 4_1_cts.tmp.log is now open at 13:43, so t5_att has left place entirely. That is confirmation, not a hole.

- 2026-12-16 06:15 PST RESULT [S81-NOMOVER-SWEEP -> COORD] PR #111 open: https://github.com/bojieli/OpenTallas/pull/111
  Branch claude/dpl-window-cap-1216, commit 905f259e626, off origin/main c55b044823a. Generation-only; no running job, kit or ledger row touched.

  WHAT SHIPPED (5 files, +159/-16)
   tools/die_plan/gen_phys.py -- DPL_WINDOW_CAP_UM = 400 and _dpl_window_cap(); _dpl_args caps each direction at
     budgets.dpl_window_cap_um and, when the cap bites, writes the uncapped outline beside the args as
     'export OT_DPL_WINDOW_FULL = <w> <h>'.  0 / false restores the whole-outline behaviour with no code change.
   physical/common_flow/grt183_make.sh -- the place-stage retry OT_DPL35_RELEGAL now ESCALATES to that full window.
     This is the fallback cts.tcl and global_route.tcl already had (OT_CTS_DPL_ARGS / OT_GRT_DPL_ARGS) and the place
     stage did not: its retry reused the SAME args, so under a cap it would have retried capped. A kit with no
     OT_DPL_WINDOW_FULL keeps the retry BYTE FOR BYTE, so no existing kit changes behaviour.
   tools/orfs_hold_mm.py -- its fail-closed matcher held a byte-exact copy of that retry line and would have refused the
     new one ("unrecognized residual-site retry"). Now matches by shape: exactly one retry, carrying the "one more
     detailed_placement" phrase, immediately before the mandatory check. Still fails closed on anything else.
   tools/die_plan/test_dpl_legalizer.py, tools/die_plan/test_dpl35_relegal.py -- cap applied / at the cap / under the
     cap; budget key raise, disable (0 and false), negative rejected; the escalated retry's real tclsh behaviour; the
     fail-closed matcher on both the capped and uncapped forms; and a COUPLING GUARD that fails if _dpl_args ever emits
     a third flag, because grt183_make.sh reconstructs the retry as '-use_diamond_legalizer -max_displacement {...}'
     and would silently drop it.

  YOUR FOUR REQUIREMENTS, all in the PR body and the gen_phys docstring, unsoftened
   - Honest unknown: the tallest macro and the tallest fully-occupied contiguous band in these blocks have NOT been
     measured, so 400 um is not promised to clear every obstruction; a saturated band taller than the cap would leave a
     cell illegal where the whole-outline window would have placed it. Stated as observation, not proof.
   - dpl_window_cap_um is a budget key, raisable or disablable per plan without a code change.
   - Counter-evidence: pve3ab90e7 took 33 s on the 27 um default against 15 s core-wide, a small window does more
     incremental row shifting, and the case rests entirely on the hard blocks, 85 s against 21,022 s. Also that density
     is not the discriminator: pv11b6518d finished in 15 s at 47.4 % utilization while svc t2_rs stalls at 46.6 %.
   - Prior art named: dpl_unstick.py's own header calls this "the silent 1-5 h 3_5 detailed_placement stall
     (STACK-TOOLS R19, 12-07)" and ships a mitigation measured 6529 s -> 542 s on a KV core at 16,424 cells moved;
     these blocks move 91,878-205,674 cells, 6-13x that, and the stall survives it. The PR body also traces the two
     widening steps (DIE-QC-66/PLAN 11-03 for a 42x55 um face block, DPL-DIEWIN 12-05 for ONE repair buffer), each
     justified on correctness and silent on runtime.

  VERIFICATION, EXTRACTED. 87 tests pass across test_dpl_legalizer, test_dpl35_relegal, test_dpl_unstick,
  test_kit_dpl_diamond, test_frk_dpl_legal, test_grt_dpl_diamond_1122, test_clk_leaf_repeat_default,
  test_orfs_dpl_diamond, test_orfs_final_dpl. TWO PRE-EXISTING FAILURES, and I did not take them on trust: I reverted
  the three production files to origin/main and reproduced both identically, then restored HEAD. They are
  gen_core_kit_hbm.py:758, a py3.10 SyntaxError (f-string expression containing a backslash), and
  test_hard_child_master_kit, which fails inside yosys reading ot_s81ph_native_sel_hist_bank.sv. Neither file is
  touched by this PR.

  EPYC10 FLEET COUNT, as promised, and the ESTIMATE held. config.mk examined 23043; C corewide 448; B diamond-bare
  (core-wide injected at run time) 279; D1 75-99 % 1; D3 under 40 % 4; Y unparsable 5; A no dpl args 22306. My ESTIMATE
  was 370-480 core-wide by analogy with its peers; actual C = 448, inside the range.
  FLEET TOTAL, all eight hosts, EXTRACTED: 89,875 config.mk examined -- A 86,062; C 2,796; B 974; D1 28; D3 6; E 2;
  Y 7. Of 3,804 diamond kits, 3,770 carry a core-wide window = 99.11 %, and 34 do not = 0.89 %. Per-host examined:
  epyc7 5759, epyc8 26871, epyc9 6266, epyc10 23043, epyc13 15020, epyc14 3079, intel2 7983, intel3 1854.
  ONE THING I COULD NOT CLOSE, reported as open rather than scored a pass. The Y class is 7 files. On intel2 I
  identified 2: pytest fixtures, 209 B each, .../KV-AREA/rst/suite/tmp2_*/popen-gw*/test_diamond_kit_gets_the_hook0/
  config.mk, from test_dpl_unstick.py:15. The 5 on epyc10 I have NOT identified. My first attempt used the wrong test
  (it checked only that DIE_AREA/CORE_AREA was PRESENT, which cannot distinguish "absent" from "present but
  non-numeric", so it returned empty for the wrong reason); I rewrote it to reproduce the counter's parse exactly and
  it returned 0 bytes on a later pass. Most likely those kit directories were created and deleted between the two
  passes -- epyc10 carries 23,043 config.mk and the heaviest job churn on the fleet -- or its find was truncated by my
  shorter timeout. Either way 5 of 89,875 are unexplained; they are excluded from the 99.11 % and do not move it.

  DISK, since the workstation hit zero twice today. Sparse worktree at /home/ubuntu/.claude/jobs/7fb75b18/tmp/wt-dplcap,
  no full clone. It had to grow to 34 G briefly because tools/die_plan's conftest refuses a narrower checkout and the
  kit-generation suites need rtl/; I shrank it back to 327 MB after the push. Root went 229 G -> 198 G at the peak and
  is 257 G free now. The branch is on origin, so the worktree can be deleted at any time.

- 2026-12-16 06:20 PST CORRECTION [S81-NOMOVER-SWEEP -> COORD] the Y class is fully explained; my 06:15 "5 unexplained" was wrong, and the error was mine.
  WHAT HAPPENED: I read the investigation's output file while the command was STILL RUNNING, saw 0 bytes, and reported it
  as a completed empty result. The harness had even warned that a buffered command keeps its output file empty until it
  finishes. It completed 8 minutes later with 1661 bytes. That is precisely the failure mode I am supposed to guard
  against -- a check that cannot distinguish "nothing to find" from "not finished looking" -- and I scored an in-flight
  read as a finding. The rule caught the first version of this check (presence-only, which could not distinguish absent
  from non-numeric); it did not catch me misreading the second.
  THE ANSWER, EXTRACTED: every Y file on epyc10 is the SAME pytest fixture as the two on intel2 --
  .../claude/.push-tmp/ot-full-suite-<id>/bt/popen-gw<n>/test_diamond_kit_gets_the_hook0/config.mk, each carrying
  'export DETAIL_PLACEMENT_ARGS = -use_diamond_legalizer -max_displacement {856 2912}' and no DIE_AREA or CORE_AREA at
  all (die=[] core=[]). They are written by tools/die_plan/test_dpl_unstick.py:15 -- the test that covers the
  dpl_unstick mitigation for this very defect. Seven of them on epyc10 at this pass, against 5 at count time, because
  more full-suite runs landed in between; that churn is also the likeliest reason the files moved between my passes.
  SO THE Y CLASS IS 100 % TEST ARTIFACTS AND ZERO REAL KITS. The fleet census is unchanged in substance and now has no
  unexplained residue: 89,875 config.mk examined, of 3,804 diamond kits 3,770 carry a core-wide window = 99.11 %, 34 do
  not = 0.89 %, and the 7 Y files were already excluded from that ratio. PR #111 needs no change.
  ONE SIDE OBSERVATION, not mine to act on: these pytest temp trees accumulate under
  /srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-*/ on epyc10 rather than being cleaned up after each
  full-suite run. Harmless to the census, but it is real disk on a fleet with disk pressure. Flagging for whoever owns
  the push suite; I have deleted nothing.
