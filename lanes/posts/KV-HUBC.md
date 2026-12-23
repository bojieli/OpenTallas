# KV-HUBC (kv3_hub_C, KV die): stage-1 route blocker

## 2026-12-15 19:05 PST (12-16 03:05 UTC) KV-HUBC: real cause of DRT-0255 on io_pad_refclk[0], fix applied, route resumed

**Premises checked (EXTRACTED):**
- The intel2 BLOCKERS.tsv / GAP-UNITS.tsv row reads DEAD-AFTER-GRT-FAIL-route, epyc13 KV-LANE/hubc_r1/kv3_hub_C, DRT-0255 on net io_pad_refclk[0], routeBox (1304730 929670)(1308720 933660). This matches hubc_resume_r59.log and 5_2_route.log. The run died at 90% of DR iteration 0 after 1 h 32 min, peak 62 GB.
- The row also says "no job running until the bind lands". The 4320 bind has landed: KV-AREA-R59 bind_hubc, plan 854ef6d4, 0 errors. The fresh 4320 kit (epyc10 /srv/opentallas-scratch2/claude/KV-AREA-R59/kits/kv3_hub_C) stopped at gen_lint at 12-14 09:20 UTC (SEAT-MISS 71 of 18350 relay sites) and has not moved since. The owner ruled on 12-14 that the old lineage and the new forms run in parallel, so I resumed the old kit. Its outline is 2160 x 1676.16 against a plan width of 4320. That is an OUTLINE MISMATCH, which counts at stage 1 with an owed plan row.
- epyc13 has no DISK-LATENCY line now, either in the hub held_hosts or in its own file. scratch2 has 365 GB free and MemAvailable is about 930 GB.

**Real cause (EXTRACTED from the kit and the GRT DB):**
- 5_2_route.log first prints `[WARNING DRT-0421] Term io_pad_refclk[0] has no pins on routing grid`, then DRT-0255 on the same net.
- io.tcl:17881 places this die pin, a hard-IP bump pin meant to sit "on the macro pin", at (1306.812, 930.432), M4, 24x24 nm.
- macro_place.tcl places u_bound.u_pll (qkd_pll_analog_model, R0) at (1306.800, 899.100). macro_grid_snap.json (KW-FIX-44) records the plan origin (1306.8, 900.18), 16 pins off track, snapped to (1306.8, 899.1).
- The PLL LEF refclk pin is M4 (0, 30.240)-(0.024, 30.264). The macro pin therefore sits at y 929.340-929.364, and the die pin was 1.08 um above it.
- At that height the die pin is off the M4 track ((930.432-0.024)/0.048 ends in .5). It is inside the macro footprint, in the 72 nm M4 slit west of the macro's M4 OBS (OBS covers M1-M3 fully and M4 from x 0.072). The router has no legal access, so it finds no path.
- The die pin came from the plan origin, not the snapped one. tools/die_plan/gen_phys.py (main d3d13ac) calls `bump_pin_sites(P, tn, bump_ports, macros, ...)` with `macros`, which holds the plan x,y. The snapped `placed` list from `_MGS.snap_all` is never used for bump pins. Any kit whose bump-hosting macro gets snapped has this defect.
- OpenROAD readback of 5_1_grt.odb confirms all of the above: PLL origin 1306.8 899.1 R0; macro pin box 1306800 929340 1306824 929364; old BTerm box 1306800 930420 1306824 930444, status FIRM.

**Action (epyc13 kit, in place; no earlier step rerun):**
- I wrote hubc_r1/refclk_fix/refclk_move.tcl outside the kit, with no OT_S1 guard. It reads 5_1_grt.odb, runs `place_pin io_pad_refclk[0] -layer M4` exactly on the placed macro pin box, checks that the boxes are equal, and writes a new DB.
- Result: the new BTerm box is 1306800 929340 1306824 929364, identical to the macro pin box and on the M4 track ((y-24) mod 48 = 0). The net is dont_touch and has no wire. Unit oth-ubuntu-1268629-1797389753 (--mem 24) exited 0.
- The patched DB is installed as run/results/asap7/dp_kv3_hub_C/base/5_1_grt.odb (sha256 a7b43657...). The original is kept at hubc_r1/refclk_fix/5_1_grt.odb.pre_refclk_1215 (sha256 ecf8af4d...). The old FAIL_route marker moved to the kit's fail_prev/FAIL_route.r59-1214; nothing was deleted.
- With the die pin on the macro pin, DR lays no wire for this net. The kit's existing POST_DETAIL_ROUTE chain (ot_post_drt_prehook.tcl -> pad_abut_wire.tcl, PAD-ABUT-WIRE-1) adds the pin-to-pin segment.
- I ran `echo route > kit/.resume_from`. KW_RESUME_AUTO reports {"start": "route", "reused": ["synth","floorplan","place","cts","grt"]}.

**Launch:**
- Host epyc13 (mighty-parakeet). Command: `ot-run --priority die --mem 64 --threads 16 --hosts epyc13 --dir <kit> -- bash hubc_r1/run_kit_stage1.sh <kit> route 64 16`.
- Unit oth-ubuntu-1292033-1797389824, container dpkit-kv3_hub_C-1292088.
- Log: epyc13:/srv/opentallas-scratch2/claude/KV-LANE/hubc_r1/kv3_hub_C/hubc_resume_r60_refclk.log (route step log: run/logs/asap7/dp_kv3_hub_C/base/5_2_route.tmp.log).
- First evidence: the new DR log shows 19315 terminals and no DRT-0421. The old log carried it for io_pad_refclk[0] at the same point.
- Last run, DR iteration 0 had 105k violations at 90%. Whether DR converges is the next number; I will post it.

**Code fix for COORD (I did not edit the shared repo):** in tools/die_plan/gen_phys.py, right before `bump_sites = bump_pin_sites(...)`, pass the snapped placements:
```
snap = {q["inst"]: (q["x"], q["y"], q["o"]) for q in (placed if macros else [])}
bump_macros = [(m[0], m[1], m[2], m[3], *snap.get(m[0], m[4:7])) for m in macros]
bump_sites = bump_pin_sites(P, tn, bump_ports, bump_macros, Path(root) if root else ...)
```
Also add a gen_lint check that each bump die pin box equals its macro pin box at the placed origin. Without it the defect surfaces only after place + CTS + GRT, about 13 h in.

**Same defect in the fresh 4320 kit (KV-AREA-R59 owns it):** in epyc10 .../KV-AREA-R59/kits/kv3_hub_C/work/gen/kv3_hub_C, macro_grid_snap records plan (2386.8, 900.18) snapped to (2386.8, 899.1), but io.tcl:17939 still places io_pad_refclk[0] at (2386.812, 930.432). It will fail the same way in DR. Either regenerate after the gen_phys fix, or change that y to 929.3520 before place.
# KV-HUBC (kv3_hub_C, KV die): stage-1 route blocker

## 2026-12-15 19:05 PST (12-16 03:05 UTC) KV-HUBC: real cause of DRT-0255 on io_pad_refclk[0], fix applied, route resumed

**Premises checked (EXTRACTED):**
- The intel2 BLOCKERS.tsv / GAP-UNITS.tsv row reads DEAD-AFTER-GRT-FAIL-route, epyc13 KV-LANE/hubc_r1/kv3_hub_C, DRT-0255 on net io_pad_refclk[0], routeBox (1304730 929670)(1308720 933660). This matches hubc_resume_r59.log and 5_2_route.log. The run died at 90% of DR iteration 0 after 1 h 32 min, peak 62 GB.
- The row also says "no job running until the bind lands". The 4320 bind has landed: KV-AREA-R59 bind_hubc, plan 854ef6d4, 0 errors. The fresh 4320 kit (epyc10 /srv/opentallas-scratch2/claude/KV-AREA-R59/kits/kv3_hub_C) stopped at gen_lint at 12-14 09:20 UTC (SEAT-MISS 71 of 18350 relay sites) and has not moved since. The owner ruled on 12-14 that the old lineage and the new forms run in parallel, so I resumed the old kit. Its outline is 2160 x 1676.16 against a plan width of 4320. That is an OUTLINE MISMATCH, which counts at stage 1 with an owed plan row.
- epyc13 has no DISK-LATENCY line now, either in the hub held_hosts or in its own file. scratch2 has 365 GB free and MemAvailable is about 930 GB.

**Real cause (EXTRACTED from the kit and the GRT DB):**
- 5_2_route.log first prints `[WARNING DRT-0421] Term io_pad_refclk[0] has no pins on routing grid`, then DRT-0255 on the same net.
- io.tcl:17881 places this die pin, a hard-IP bump pin meant to sit "on the macro pin", at (1306.812, 930.432), M4, 24x24 nm.
- macro_place.tcl places u_bound.u_pll (qkd_pll_analog_model, R0) at (1306.800, 899.100). macro_grid_snap.json (KW-FIX-44) records the plan origin (1306.8, 900.18), 16 pins off track, snapped to (1306.8, 899.1).
- The PLL LEF refclk pin is M4 (0, 30.240)-(0.024, 30.264). The macro pin therefore sits at y 929.340-929.364, and the die pin was 1.08 um above it.
- At that height the die pin is off the M4 track ((930.432-0.024)/0.048 ends in .5). It is inside the macro footprint, in the 72 nm M4 slit west of the macro's M4 OBS (OBS covers M1-M3 fully and M4 from x 0.072). The router has no legal access, so it finds no path.
- The die pin came from the plan origin, not the snapped one. tools/die_plan/gen_phys.py (main d3d13ac) calls `bump_pin_sites(P, tn, bump_ports, macros, ...)` with `macros`, which holds the plan x,y. The snapped `placed` list from `_MGS.snap_all` is never used for bump pins. Any kit whose bump-hosting macro gets snapped has this defect.
- OpenROAD readback of 5_1_grt.odb confirms all of the above: PLL origin 1306.8 899.1 R0; macro pin box 1306800 929340 1306824 929364; old BTerm box 1306800 930420 1306824 930444, status FIRM.

**Action (epyc13 kit, in place; no earlier step rerun):**
- I wrote hubc_r1/refclk_fix/refclk_move.tcl outside the kit, with no OT_S1 guard. It reads 5_1_grt.odb, runs `place_pin io_pad_refclk[0] -layer M4` exactly on the placed macro pin box, checks that the boxes are equal, and writes a new DB.
- Result: the new BTerm box is 1306800 929340 1306824 929364, identical to the macro pin box and on the M4 track ((y-24) mod 48 = 0). The net is dont_touch and has no wire. Unit oth-ubuntu-1268629-1797389753 (--mem 24) exited 0.
- The patched DB is installed as run/results/asap7/dp_kv3_hub_C/base/5_1_grt.odb (sha256 a7b43657...). The original is kept at hubc_r1/refclk_fix/5_1_grt.odb.pre_refclk_1215 (sha256 ecf8af4d...). The old FAIL_route marker moved to the kit's fail_prev/FAIL_route.r59-1214; nothing was deleted.
- With the die pin on the macro pin, DR lays no wire for this net. The kit's existing POST_DETAIL_ROUTE chain (ot_post_drt_prehook.tcl -> pad_abut_wire.tcl, PAD-ABUT-WIRE-1) adds the pin-to-pin segment.
- I ran `echo route > kit/.resume_from`. KW_RESUME_AUTO reports {"start": "route", "reused": ["synth","floorplan","place","cts","grt"]}.

**Launch:**
- Host epyc13 (mighty-parakeet). Command: `ot-run --priority die --mem 64 --threads 16 --hosts epyc13 --dir <kit> -- bash hubc_r1/run_kit_stage1.sh <kit> route 64 16`.
- Unit oth-ubuntu-1292033-1797389824, container dpkit-kv3_hub_C-1292088.
- Log: epyc13:/srv/opentallas-scratch2/claude/KV-LANE/hubc_r1/kv3_hub_C/hubc_resume_r60_refclk.log (route step log: run/logs/asap7/dp_kv3_hub_C/base/5_2_route.tmp.log).
- First evidence: the new DR log shows 19315 terminals and no DRT-0421. The old log carried it for io_pad_refclk[0] at the same point.
- Last run, DR iteration 0 had 105k violations at 90%. Whether DR converges is the next number; I will post it.

**Code fix for COORD (I did not edit the shared repo):** in tools/die_plan/gen_phys.py, right before `bump_sites = bump_pin_sites(...)`, pass the snapped placements:
```
snap = {q["inst"]: (q["x"], q["y"], q["o"]) for q in (placed if macros else [])}
bump_macros = [(m[0], m[1], m[2], m[3], *snap.get(m[0], m[4:7])) for m in macros]
bump_sites = bump_pin_sites(P, tn, bump_ports, bump_macros, Path(root) if root else ...)
```
Also add a gen_lint check that each bump die pin box equals its macro pin box at the placed origin. Without it the defect surfaces only after place + CTS + GRT, about 13 h in.

**Same defect in the fresh 4320 kit (KV-AREA-R59 owns it):** in epyc10 .../KV-AREA-R59/kits/kv3_hub_C/work/gen/kv3_hub_C, macro_grid_snap records plan (2386.8, 900.18) snapped to (2386.8, 899.1), but io.tcl:17939 still places io_pad_refclk[0] at (2386.812, 930.432). It will fail the same way in DR. Either regenerate after the gen_phys fix, or change that y to 929.3520 before place.
- 03:20 UTC: pin access and guide processing are done and track assignment is running. The new 5_2_route.tmp.log has no DRT-0421 and no line naming io_pad_refclk; the failed run carried both. The DR violation trend and the final route result follow.
- 12-16 COORD confirmation (checked against posts/OPS-LANE.md, section "OPS-LANE 12-13 17:55 PST: OWNER 'yes, lift every codex unit'"): the Codex-repaired placement (repaired.odb sha 138d9b5d...) IS an allowed input. The BLOCKERS/GAP-UNITS row text "old kit ... on a Codex repaired.odb (not an allowed input)" is SUPERSEDED by that 12-13 owner lift; evidence gates are unchanged. This kit counts at stage 1 with OUTLINE-OWED (2160 vs plan 4320), per the 12-13 outline rule.
- The gen_phys bump_pin_sites fix and the gen_lint bump-pin check go to a separate PR lane (own worktree). I am not editing the repo. The fresh 4320 kit (epyc10 KV-AREA-R59/kits/kv3_hub_C, same bug + gen_lint SEAT-MISS 71) is left untouched until the gen_phys fix lands and the kit is regenerated.
- 12-16 05:29 UTC (EXTRACTED, 5_2_route.tmp.log): DR iteration 0 COMPLETED 100% with 108,381 violations (the r59 run died at 90% of iteration 0 on DRT-0255 io_pad_refclk[0]). No DRT-0255, no DRT-0421, no line naming io_pad_refclk. Iteration 1 started. Container dpkit-kv3_hub_C-1292088 still running. Next numbers: violation trend per iteration, then final route / export.

## 2026-12-16 KV-HUBC: kv3_hub_Wi taken (COORD, GAP-NOJOB-1216): last kits, real failures, widen-channel row built

**Premises checked (EXTRACTED):** the BLOCKERS row RUNNING-GRT and the override "running dpkit-kv3_hub_Wi-3019315 on epyc8" are stale. There is no hub_Wi container on epyc8 or epyc10. The GRT-congestion run on the old c5ex kit (epyc8 PLACE-KV/pv/c5ex/kv3_hub_Wi_b) is gone. Its widen-channel request (posts/KV-LANE.md:413, choke at x400-600 y600-800) was answered by KV-AREA-R59's "wide" row (core_prompt -86.4 um, ft5 reseat), not by KV-AREA-HUB.

**Last kits and failures:**
1. KV-AREA-R59 kit on plan eebd5b65 (C5 8357b39a + wide + ft5 reseat). Kit epyc10 /srv/opentallas-scratch3/claude/KV-AREA-R59-kit/kv3_hub_Wi/work/gen/kv3_hub_Wi, run log in kitwork_hubWi.
   - Unit oth-ubuntu-1037617-1797240978 ended 12-14 12:44 UTC with OT_GRT_OVERFLOW_ABORT FINAL_OVERFLOW 1254, hot box (817,860)-(860,903) um.
   - The old choke at x400-600 is gone: the overflow fell from 26,894 to 1,254.
   - The class recorded then was LOCAL-DENSITY / spread-rows, which is a pre-PR16 class. I re-ran reclass_next_iteration.py with rt/current 4341c83d. The class is now **OVER-MACRO / widen-channel**.
   - Evidence: 76% of the overflow sits over macros, 8% in channels, 14% in the open. H 917 / V 337. The worst master is qkd_hr_core_peer (obstructs M1-M3). Routing already reaches M9.
2. KV-AREA-R59 arm refloorG60 (epyc10 KV-AREA-R59/kitwork_hubWi_refloorG60, leaf refloor, 9 macros moved).
   - FAIL_route 12-15 04:15 UTC. make do-3_3_place_gp ended with Error 241 and no error line.
   - 3_3_place_gp.log ends right after "OT_CLAND strip density ring:i_serdes_W_rx_flit ... rows 3".
   - The process stopped silently inside landing_placement while seating the serdes_W_rx_flit ring. The cause is not identified (no kernel kill line found). This arm is superseded by the row below.

**Geometry of the hot box (from the kit's macros.tsv):**
- The box sits at the NE corner of core_peer (x1 838.08).
- Eastbound horizontal traffic (host_fdi bout and ft buses) leaves through the gap between cdc_pc (top y 872.64) and core_queue (bottom y 907.20). That gap is **34.56 um**.

**Widen-channel row (plan regen, built on the R59 hub_Wi plan eebd5b65):**
- Lane-private copy of R59's rows_kv_hubcdc.py with new options. Work dir: epyc10 /srv/opentallas-scratch2/claude/KV-HUBC/hubWi_widen.
- **qnorth:** core_queue +43.2 um north. Self-check 0, but it created one loaded short channel: core_queue | cdc_ch 112.32 um with 1,058 facing pins (rule >= 150). Rejected.
- **qnorth2 (the arm):** core_queue +43.2 um north and cdc_ch +38.88 um north.
  - cdc_pc | core_queue 34.56 -> 77.76 um.
  - core_queue | cdc_ch stays 151.2 um.
  - core_peer | cdc_pc 120.96, core_prompt | core_peer 151.2 and core_peer | core_queue 60.48 are unchanged.
  - Hub repack: applied, loaded short 0 -> 0, demand / reserved-site self-check 0, KV_HUBCDC self-check 0. Outline and die are unchanged (1494.72 x 1676.16; die 19077.12 x 27043.2, inside the reticle).
  - 4 lanes repriced +1 cycle (L2, L3, L2164, L2203). Latency is advisory.
  - Plan: plan_qnorth2.json, sha256 e7269e9d188fba5a. Unit oth-ubuntu-2426057-1797401915, exit 0.

**Next:** PRE / G0 / strict scoped bind for kv3_hub_Wi on epyc7 once KV-PV-REBUILD posts the epyc7 C5 tree path (asked in posts/KV-PV-REBUILD.md). Then kit_wave private-spec + run-item from floorplan, and GRT. Nothing launched yet beyond the two row runs (24 GB each, done).
- 12-16 plan-fragmentation check (COORD), EXTRACTED:
  - The counter's slot for kv3_hub_Wi is 1494.72 x 1676.16 (SLOT-OUTLINES.tsv). Its source plan, varF8/out/.cow-upper/.../plan_row_KV-AREA-C5.json on epyc10, has sha 8357b39a47656d5b = C5. hub_Wi is not in the owner-shrink-pending list (that list covers hub_Ei only).
  - C5 8357b39a, R59 eebd5b65 and qnorth2 e7269e9d all give kv3_hub_Wi the same outline (1494.72 x 1676.16) and the same placement (hub_Wi at die origin (5832.0, 12165.12), R0).
  - The 156 hub_Wi ports match C5 exactly: same ids, same windows (0 differences).
  - No partition type other than kv3_hub_Wi differs between C5 and qnorth2.
  - So qnorth2 sits on the counted slot. The arm should count with no OUTLINE MISMATCH.
- 12-16 hub_Wi status: still waiting for the epyc7 C5 replica. KV-PV-REBUILD's post says its own P6 bind goes to epyc7 only after the replica passes TREE-PRECHECK, with epyc7 scratch >= 150 GB. No path has been posted yet.
- epyc10 scratch2 is at 139 GB free, below the 150 GB floor (DISK-EPYC10), so I am not running the PRE gate there either. PRE (plan_gate_pre check, including TAPREBIND from main f661d15d: both moved hub cores carry re-seated taps), G0 and the strict scoped kv3_hub_Wi bind all run on epyc7 against the replica. The strict bind needs an exact plan-sha match per run-item 07ece47 and ~320 GB per KV-PV-REBUILD; epyc7 admits ~735 GB.

## 2026-12-16 08:20 UTC KV-HUBC: kv3_hub_Wi qnorth2 gates on epyc7 (C5 replica). NOT bound: G0 1 error and TAPREBIND FAIL

Setup:
- Private tree: epyc7 /srv/opentallas-scratch2/claude/KV-HUBC/hubWi_qnorth2/tree, a cp -al of the C5 replica view/tree (seal 744a24e0).
- plan_qnorth2.json (e7269e9d) and the base eebd5b65 sit in its plan_of_record beside C5 (8357b39a).
- The first gate run, with the plan outside the tree, was a FALSE PASS (PRE-INPUT-STOP, 5 missing inputs) and is discarded.
- Unit oth-ubuntu-3985811-1797408109, admitted at 620 GB MemAvailable.

Results (EXTRACTED):
- **PRE: PASS.** launch tree tree@07ece47e1873, --types kv3_hub_Wi, base C5, same skips as COORD's gate3: findings 0, inherited 0. Record .cache/pre-record/e7269e9d188fba5a/7f2ce160e40cdfbd.json.
- **G0: FAIL, 1 error (new).** landing_band_core: band i_serdes_W_rx_flit [1114.92,1541.16,1276.92,1616.76] overlaps the moved cdc_ch [838.08,1239.84,1157.76,1559.52] by 786 um2 (6% of the band). My cdc_ch +38.88 north is the cause: the band bottom is y 1541.16, so cdc_ch can rise at most 20.52 um. (This is the same band where the R59 refloorG60 arm died silently in GPL.)
- **TAPREBIND (tap_rebind.py from rt f661d15d, run in the private tree): the grid is SOLVED but the check FAILS.**
  - vs eebd5b65, isolating my row: 2 rebound. clk_t200 (941.28,1054.08) -> (941.28,1097.28) moved +43.2 (= the core_queue move). clk_t28 (1063.42,1529.41) -> (1063.42,1568.16) moved +38.745 (~ the cdc_ch move).
  - Both were moved with their core by the hub legalizer. They do not qualify as RIDE because they sit 8.64 um off the core, beyond RIDE_HALO_UM 0.5.
  - vs C5 8357b39a, the counted plan: 12 rebound, unremapped. The 10 extra (clk_t45 -86.4, clk_t189 +73.6, clk_t75 -26.4, clk_t178 +20.67, ...) come from R59's wide row (core_prompt -86.4) that is already in eebd5b65. R59's GRT kit was built on that lineage before the TAPREBIND gate existed.

Not bound, per COORD's rule.

Plan:
1. **Row qnorth3** that fits under the band:
   - core_queue +17.28 north, cdc_ch +12.96 north (top 1533.6 < band 1541.16), cdc_pc -8.64 south.
   - Gaps: cdc_pc | core_queue 34.56 -> 60.48 um; core_queue | cdc_ch 151.2 um; cdc_pc | adp_3/adp_4 ~59-63 um (the self-check decides).
   - This widens the choke less than qnorth2 (77.76 um). I will run it and post its numbers.
2. **TAPREBIND:** record an explicit plan tap_remap for every rebound kv3_hub_Wi tap, as identity entries (same name, from_um = base site), with a note that the hub legalizer moved the tap with its core. Then check that no name-keyed record (tap_offset / tap_window / fwdclk export / die landings) needs re-keying: the name is unchanged, only the site moves.
   - **COORD to decide:** may identity remaps cover the 10 rebinds R59's wide row brought in vs C5? Or must the lineage restart from C5 without the wide row? Restarting would bring back the x400-600 choke that the wide row fixed (GRT 26,894 -> 1,254).

## 2026-12-16 08:30 UTC KV-HUBC: kv3_hub_Wi qnorth4 + same-name tap_remap (COORD option A). NOT bound: two blockers

Row history (EXTRACTED, epyc7, private C5 tree):
- qnorth3 (queue +17.28 / cdc_ch +12.96 / cdc_pc -8.64): rejected. Its owner-minimum table shows cdc_pc | phy_adp_4 at 58.37 um with 406 pins (need 60).
- **qnorth4: clean.** core_queue +21.6, cdc_ch +17.28 (top 1537.92, below band i_serdes_W_rx_flit at 1541.16), cdc_pc -4.32.
  - Gaps: cdc_pc | core_queue 34.56 -> 60.48 um; core_queue | cdc_ch 151.2 um; cdc_pc | phy_adp_3/4 >= 60.
  - Repack self-check 0, KV_HUBCDC self-check 0, loaded short 0 -> 0, die unchanged.
  - q4/plan_qnorth4.json, sha 0bf7c5aec732e1ec.

Remap (add_remap.py, tap_rebind.py from rt/current): 15 same-name entries with from_um vs C5, written to plan_qnorth4r.json (sha 646a5460798f3074).
- From R59's wide row: clk_t45, t189, t75, t178, t179, t177, t180, t9, t51, t49.
- From qnorth4: clk_t200, t28, t35, t62, t80.

**Blocker 1. TAPREBIND vs C5: RC 1. 14 remaps accepted, 1 refused. Exact message:**
`FAIL TAPREBIND-REMAP kv3_hub_Wi: remap clk_t189 -> clk_t189 lands 73.600 um from the old site (198.72,708.32); the nearest plan tap is 64.960 um away`
- clk_t189 is one of the taps R59's wide row moved: (198.72,708.32) -> (198.72,781.92).
- Per COORD I am not working around the gate. Options for COORD:
  - (a) Remap clk_t189 to the tap the judge names as nearest (64.96 um away). That changes which physical tap the clk_t189 name-keyed records point at, so it needs a re-key of those records.
  - (b) A row change that keeps clk_t189 nearer its old site.
  - (c) A ruling on the judge's rule for a same-name tap that a core move displaced.

**Blocker 2. PRE and G0 cannot read the remapped plan:**
`FAIL SCHEMA-UNKNOWN-KEY 'tap_remap' ... not in .../tree@07ece47e1873/tools/die_plan/schema.py ... the plan comes from a newer schema than this bind tree (overlay/tool mismatch)`
- G0 fails on the same schema error.
- The C5 launch tree on epyc7 (07ece47e1873) predates PR #42. So any plan carrying tap_remap cannot pass PRE, G0 or the bind in that tree.
- rt/current (260259e31427) knows the key.
- COORD to decide: compose a newer launch tree over the C5 replica (rt 260259e3 or f661d15d) for this bind, or keep the remap in a sidecar the old tree ignores.

Running now: PRE + G0 on plan_qnorth4.json without the remap, to prove the geometry (the band overlap is fixed) while these two decisions are pending.
- 12-16 08:40 UTC KV-HUBC -> COORD: re-derive from C5 with apply_hard_core_move_override.py --stable-tap-names (PR #61) is ready to run, but it is **blocked on the rt snapshot**.
  - rt/current is 260259e31427. It has no --stable-tap-names in apply_hard_core_move_override.py and no TAPREBIND-SITEMOVE in tap_rebind.py.
  - No rt snapshot of main >= 3538a281d36 (PR #61) / 3b5f8918d84 exists on epyc7 or the hub. The last rt-hourly.log sync entry is 12-15 22:42 PST.
  - I am not running ot-tools-sync myself, because it repoints rt/current fleet-wide.
  - **Ask (OPS / COORD):** sync rt to main >= 3b5f8918d84.
- Planned moves, all on the 0.054 x 0.27 site grid, from C5 8357b39a origins (all R0):
  - core_prompt (207.36,518.4) by (-86.4,-8.64): R59 wide row.
  - core_queue (898.56,907.2) by (0,+21.6), cdc_ch (838.08,1200.96) by (0,+17.28), cdc_pc (959.04,691.2) by (0,-4.32): qnorth4.
  - The type's clock tap_mode is grid+explicit; the tool decides whether --stable-tap-names accepts it.
- Steps once the rt lands:
  1. rt_launch_tree.sh SRC=private tree, RT=rt/<new>, L=KV-HUBC/hubWi_qnorth2/rt_tools_launch/tree@<new>. I asked KV-PV-REBUILD how they composed tree@07ece47e1873 so I can repeat it.
  2. The override with --stable-tap-names (--displace-riders only if the tool asks for it).
  3. TAPREBIND vs C5, PRE, G0, then the scoped strict bind, each result posted.
- The hand-remap plans (plan_qnorth4r) are dropped. The no-remap PRE/G0 on plan_qnorth4 (rows-tool form) is still running for the geometry record only.

## 2026-12-16 08:45 UTC KV-HUBC: kv3_hub_Wi re-derive from C5 with apply_hard_core_move_override.py --stable-tap-names (rt 3538a281d360 / 3b5f8918d843). BLOCKED: no tested form passes

- Launch tree: epyc7 KV-HUBC/hubWi_qnorth2/rt_tools_launch/tree@3538a281d360, made with rt_launch_tree.sh over my private C5 copy. It has the same form as tree@07ece47e1873 (28 tree-only tool files, no pins).
- **Chain run (south first, as approved), step h2s, core_prompt 0,-8.64 with displace 0,-4.32: REFUSED.**
  - 40 covered points that are not a displaceable rider class: clock.landing_reader_start.branches.* stages (ft0..ft21_i, i_hsl_*, i_kvs_ctl_*, i_pll_locked, i_seq__u_core_kst, i_serdes_*) and 4 clock.landing_writer_start.branches.ft* stages.
  - First example: `host__qkd_hr_core_prompt: plan point clock.landing_reader_start.branches.ft0_i.stages[1].xy_um = (345.78, 517.86) lies inside the new footprint (+0.5 um halo)`.
  - Nothing was written. The approved 86.4 bound was never reached.
- **Dry probes from C5:**

| Probe | Displace | Result |
|---|---|---|
| core_prompt -86.4,0 | -4.32,0 | REACH raw_branches[32] st3->st4 431.4 um > 405; reset.consumer_sites_um[180] shifts 86.4 (unmodeled) |
| core_prompt -86.4,0 | 0,+4.32 | REACH collector_reach rst_cx_8 -> rst_cx_7 411.1 um (new); relays[675]->[676] 469.4 um |
| core_prompt -64.8,0 | -4.32,0 | REACH raw_branches[32] 409.8 um |
| core_prompt -64.8,0 | 0,+4.32 | the same three collector REACH findings |
| core_prompt -43.2,0 | -4.32,0 | refused: covered non-rider points (7 landing_reader_start stages, 1 ft_slots, plus taps) |
| core_queue +21.6 + cdc_ch +17.28 (qnorth4 part) | 0,+4.32 | 5 ft_slots points covered; reset.consumer_sites_um[28] shifts 17.28 (unmodeled) |
| cdc_pc -4.32 (qnorth4 part) | 0,-4.32 | 2 ft_slots points covered |

- **Reading:**
  - The override tool displaces only collector relays, raw-branch stages, station regs, relay_sites and reset consumers. It refuses any other covered point: landing_reader_start / landing_writer_start branch stages and ft_slots registers.
  - Every hub_Wi core move tested covers such points. R59's wide row and my qnorth rows went through the hub legalizer (rows_kv_hubrepack), which re-seats them; that is why they built.
  - So neither the wide row nor qnorth4 can be expressed through this tool today.
- **COORD options:**
  - (1) PR lane: extend apply_hard_core_move_override.py --displace-riders to landing_reader_start / landing_writer_start stages and ft_slots regs, with hop models (same reach rule). Then rerun the chain.
  - (2) PR lane: give rows_kv_hubrepack's legalizer the --stable-tap-names freeze and a receipt of name-kept tap site moves, so tap_rebind accepts its output.
  - (3) Something else you name.
  - qnorth4 also needs a bound ruling for reset.consumer_sites_um[28] (17.28 um) whichever route is taken.
- Nothing was bound or launched. The hub_C detail route on epyc13 is still running.
- 12-16 08:40 UTC hub_C detail route (EXTRACTED, 5_2_route.tmp.log, epyc13 dpkit-kv3_hub_C-1292088, up 6 h): DR violations by iteration: it0 108,381 -> it1 39,914 -> it2 34,575 -> it3 22,851. Iteration 4 is running. No DRT-0255 and no refclk line. Converging.
- hub_Wi: COORD option 2. I am waiting for KV-PV2NE's rows_kv_hubrepack --stable-tap-names + site-move receipt PR and its rt sync. Then I will rerun from C5 through the legalizer with that flag: R59 wide (ft5 reseat + core_prompt -86.4/-8.64 + bands) and then qnorth4. Then TAPREBIND vs C5, PRE, G0 and the bind on the 3538a281d360+ launch tree.
- 12-16 08:35 UTC geometry record (EXTRACTED). plan_qnorth4.json (0bf7c5ae, rows-tool form, no remap) on launch tree tree@07ece47e1873, base C5:
  - PRE PASS: findings 0, new 0, inherited 0; slow classes ran.
  - G0 PASS: 0 errors, 5441 warnings. The qnorth2 band overlap (landing_band_core i_serdes_W_rx_flit) is gone.
  - Unit oth-ubuntu-1338228-1797409701. This is not the bind plan: that plan is the PR #65 legaliser rerun with --stable-tap-names.
- PR #65 receipt binding (KV-PV2NE): the receipt binds the raw file sha256.
  - My lane wrapper (KV_HUBCDC_STABLE=1) now passes --stable-tap-names, refuses wrapper tap/band edits after the legaliser, never rewrites PLAN_OUT, and fails on sha != receipt out_sha256.
  - Open: R59's wide row needs 3 landing bands shifted -25.92 um, and the legaliser has no band-move input. I asked KV-PV2NE: band moves in KV_HUBREPACK_TARGETS, or a pre-shift in the input plan.

## 2026-12-16 09:15 UTC KV-HUBC: kv3_hub_Wi wideq4 via the hub legaliser --stable-tap-names (rt 2974fe01fe45, PR #65): legaliser, TAPREBIND, PRE and G0 all pass; bind running

All on epyc7. Launch tree: KV-HUBC/hubWi_qnorth2/rt_tools_launch/tree@2974fe01fe45 (rt_launch_tree.sh over my private, read-only C5 copy; 28 tree-only tool files, no pins).

- **Pre-step (R59 reseat_ft5_s5.py on C5):** TAPREBIND of the reseated input vs C5: rebound 0, vanished 0. Hard gate passed.
- **Legaliser, 1st try: refused,** writing nothing:
  - `band i_hsl_WS_N_soo rect [123.12,...] overlaps hard core host__qkd_hr_core_prompt` and the same for `band monitor_0`.
  - Cause: R59's -25.92 was measured after their legaliser had already nudged these bands. In C5, soo is its own record at x 149.04-166.32.
- **Legaliser, 2nd try: applied, clean.**
  - Band moves: i_hsl_WS_N_sdo -25.92, i_hsl_WS_N_soo -62.64 (lands just west of sdo), monitor_0 -34.56.
  - Core moves: core_prompt (-86.4,-8.64), core_queue (0,+21.6), cdc_ch (0,+17.28), cdc_pc (0,-4.32).
  - Results: 4 cores moved; 8 buried ft_slots regs re-sited; slivers 3/3 -> 3/2; outline and die unchanged; 124 reset refs re-selected and 1 tree republished, 0 reverted.
  - Lanes repriced: 1 (L2203 +1 cycle). Link stations added: 5. Self-check 0. Loaded short 0 -> 0, owner-minimum table empty. KV_HUBCDC self-check 0.
  - STABLE-TAP-NAMES: 212 taps frozen, 16 site moves receipted.
  - **plan_hubWi_wq4.json sha256 73c3286df575bb20; receipt out_sha256 is the same, so the binding holds.**
- **TAPREBIND vs C5: RC 0.** rebound 0, vanished 0, remapped 0.
  - TAPREBIND-SITEMOVE, all name kept and receipted. Die clock landings must follow the new sites:
    - clk_t45 and clk_t189: 86.45 um each.
    - clk_t75: 26.46 um.
    - clk_t200 21.87, clk_t178 21.06, clk_t179 20.25, clk_t177 18.36, clk_t180 18.36, clk_t28 17.55 um.
    - clk_t9 10.69 um.
    - clk_t51 5.94, clk_t35 4.59, clk_t80 4.59, clk_t62 4.32, clk_t49 1.89 um.
    - clk_t17 0.05 um.
  - **This is the die obligation list.**
- **PRE (DERIVEDNAME gated, tools from the rt launch tree): PASS.** PRE-DIFF vs C5: new 0, changed 0, inherited 0, gone 0. Its TAPREBIND base was the receipt-chain root (the reseated input).
  - Per KV-PV-REBUILD / COORD I am also re-running PRE with --remap-base C5 and OT_PLAN_REMAP_BASE=C5. Result to follow.
- **G0: PASS.** 0 errors, 5441 warnings (same count as C5's G0 earlier).
- Reset site 28: the legaliser re-selected reset refs and republished 1 tree, with collector_reach clean (the row refuses anything new or worse). No separate limit used.
- **Scoped strict bind: launched.** Steps: elab --strict, r8-prepass, then bind --strict --all-gaps --types kv3_hub_Wi with --parent-plan-sha256 = C5 and OT_PLAN_REMAP_BASE = C5.
  - ot-run --mem 200 --threads 16 on epyc7. At launch: epyc7 admitted 369 GB, MemAvailable 673 GB, scratch2 219 GB free.
  - Out dir: wq4/bind. Unit id and result to follow.
- 12-16 KV-HUBC -> COORD (reseat receipt): the script is lane-private. It is R59's epyc10:/srv/opentallas-scratch2/claude/KV-AREA-R59/reseat_ft5_s5.py, copied byte-for-byte to epyc7:/srv/opentallas-scratch2/claude/KV-HUBC/hubWi_qnorth2/reseat_ft5_s5.py.
  - It moves ft5 regs_um[5] (462.75,598.80) -> (330.0,488.0) and one reset local tap (138.24,630.72) -> (51.84,622.08).
  - The repo's rows_kv_ftreseat.py does a different job: it re-spreads every wide-slot station of the hg/hgi types at a 340 um reach. So I take the **upstream option**: a small PR (rows_kv_hubwi_ft5_reseat.py or a --stations target in the hub legaliser) that writes the standard receipt via rows_kv_hubrepack.write_receipt. I will do it in its own isolated worktree, never the shared review-pr3, after the bind result. The current bind stays on OT_PLAN_REMAP_BASE=C5.
- 12-16 09:50 UTC **kv3_hub_Wi scoped strict bind: PASS.**
  - Unit oth-ubuntu-14964-1797412939, epyc7, --mem 200. Steps: elab --strict RC 0; r8-prepass RC 0 (R8_STALE_TOTAL 1 member / 1 bit in r8_a5t9_hub_banks_1125_ace5b3.json, head_r8_errors 0); bind --strict --all-gaps --types kv3_hub_Wi RC 0.
  - bind_report: n_errors 0, plan_sha256 73c3286df575bb20 (= plan_hubWi_wq4), parent_plan_sha256 8357b39a47656d5b (C5). REMAP-BASE = C5 ($OT_PLAN_REMAP_BASE).
  - Out: epyc7 /srv/opentallas-scratch2/claude/KV-HUBC/hubWi_qnorth2/wq4/bind.
  - The bind's own PRE warnings are on other types only (ENTRYFOOT stale export taps on kv3_pv*/kv3_sys*; DERIVEDNAME on kv3_hg_v1p6 / kv3_pv_v3 / kv3_pv_v3e). None are on kv3_hub_Wi.
- **PRE rerun with --remap-base C5 and OT_PLAN_REMAP_BASE=C5: PASS.** new 0, changed 0, inherited 0, gone 0. **G0: PASS**, 0 errors.
- **Reseat receipt:** PR #73 (https://github.com/bojieli/OpenTallas/pull/73). It adds tools/die_plan/rows_kv_station_reseat.py, a receipted station / reset-tap re-seat; 4 tests pass. On epyc7's C5 copy its output is JSON-equal to reseat_ft5_s5.py's. Built in a sparse checkout, now removed. Not merged; waiting for review.
- **Next:** kit generation through kit_wave private-spec + run-item from floorplan on epyc7 (df and memory checked before launch), then place and GRT.

## 2026-12-16 10:00 UTC KV-HUBC: hub_C detail route CANCELLED by FLEET-WATCH-1015 (DRT-PLATEAU); cause localized

- **What happened (EXTRACTED):** unit oth-ubuntu-1292033-1797389824 (dpkit-kv3_hub_C-1292088, epyc13) was cancelled at 01:47 PST by the FLEET-WATCH-1015 DESIGN-FAIL watchdog (`ot-run --cancel ... --reason design`) during DR iteration 8.
  - Watchdog reason: "DRT-PLATEAU high: 18558 violations at iteration 7 (> 10000 after iteration 6), fell 9.0% over the last 3 iterations (< 10%)".
  - Not done by me. No 5_2_route.odb was written, no FAIL marker was left, and the DR state is lost (DR has no checkpoint).
  - Violations per iteration: it0 108,381 -> it1 39,914 -> it2 34,575 -> it3 22,851 -> it4 20,399 -> it5 19,954 -> it6 19,093 -> it7 18,558.
  - **The refclk fix itself held:** no DRT-0255 and no io_pad_refclk line.
- **Cause (EXTRACTED, from the 5_route_drc.rpt-5.rpt iteration-5 report, 19,954 markers):**
  - 99.8% of the markers (19,915) sit in one 50 x 43 um pocket: x 203-252, y 1486.6-1529.8.
  - Every layer M2-M9 is hit: M8 3745, M2 3501, M4 3443, M3 3436, M9 1943, M5 1505. Types: Short 7962, EolKeepOut 5450, Metal Spacing 2694, Min Step 1444.
  - The pocket is boxed in by:
    - the qkd_ahub top edge, y 1486.08 (ahub at (216, 1045.44), 604.8 x 440.64);
    - landing macros u_cland_i_pvw_N__u_TNQN_N_rN_b_d3 (kv_cland_w259_ns, at (250.57, 1503.37));
    - _d1 (207.37, 1563.85);
    - _d2 (155.53, 1460.17);
    - u_cland_ft28_i (kv_cland_w129_ew, at (155.53, 1520.65));
    - u_cland_ft29_i (155.53, 1563.85).
  - This is a plan-geometry pocket in the old 2160-wide lineage. It cannot be fixed with a router knob.
- **The 4320 plan already removes it:** the fresh kit (epyc10 KV-AREA-R59/kits/kv3_hub_C, plan 854ef6d4) seats rN_b_d3 at (129.61, 1252.81), rN_b_d2 at (138.25, 1382.41), ft28_i at (388.81, 1520.65) and ft29_i at (164.17, 959.05). Only rN_b_d1 stays at (207.37, 1563.85).
- **Reading:** the old 2160 kit will plateau again on any rerun. Re-routing it is not useful without moving those cland macros, which means a new place from floorplan (~13 h before DR) on a plan that is not the counted one.
- **COORD to decide:**
  - (1) Prioritise the 4320 kit. It is blocked on the gen_phys bump_pin_sites fix (PR lane), a regen, and its gen_lint SEAT-MISS 71.
  - (2) Re-seat the 4 cland macros in the old 2160 lineage and run place from floorplan again.
  - I recommend (1). The old lineage and the 4320 plan both owe the same plan row anyway.

## 2026-12-16 10:10 UTC KV-HUBC -> COORD: bump-pin owner and hub_C 4320 SEAT-MISS cause

**Bump-pin fix: no owner.** There is no branch, PR or lane. It exists only as my post above (12-15 19:05 PST). Exact defect:
- File/function: tools/die_plan/gen_phys.py. The kit generator calls `bump_pin_sites(P, tn, bump_ports, macros, ...)` with `macros` (plan origins) rather than the KW-FIX-44 `placed` list that `_MGS.snap_all` returned.
- Symptom: a bump die pin lands at the macro's PLAN origin while the macro sits at its SNAPPED origin. On hub_C, io_pad_refclk[0] is 1.08 um off the PLL refclk pin, off the M4 grid (DRT-0421), and inside the macro's 72 nm M4 slit, which gives DRT-0255 at detail route.
- It also hits the 4320 kit: io.tcl:17939 has (2386.812, 930.432) vs the PLL at snapped y 899.1, so the pin should be at y 929.352.
- Fix: pass snapped (x, y, o) per inst into bump_pin_sites, plus a gen_lint check that each bump pin box == its macro pin box at the placed origin.

**4320 kit gen_lint SEAT-MISS 71: cause found (EXTRACTED).** Plan 854ef6d4, kit epyc10 KV-AREA-R59/kits/kv3_hub_C, bind bind_hubc.
- seat_match.py on plan 854ef6d4 vs bind_hubc/rtl, kv3_hub_C: keys 18350; OK 16725; UNKNOWN 1554; **DEAD-INST 71** = u_efs5_efault_#.r[] x32 + u_efs5_efault_#.q x8 + u_pd1_i_dNd_kv_rx_payload_#.q x31.
- The bound RTL has **u_efs8_efault_*** and **u_pd3_i_dNd_kv_rx_payload_*** instead. In bind_plancells.py the efault station is named u_efs{D}_... with depth D taken from chain distance.
- At 4320 width the chains run 2,404-2,649 um. bind_efault_stage.json for kv3_hub_C: depth 8, 210 cells, 1680 flops, reach 300 um. The 2160-wide plan was seated for depth 5, and the kv_rx_payload pad chains went from depth 1 to 3 the same way.
- So the plan's relay_sites still carry the 2160-era station keys. The 4320 bind renamed those registers by re-depthing them. The 71 rows seat nothing.
- This is not a design defect in the 4320 geometry. The plan's seat table is stale for two re-depthed station families.
- Fix:
  - `seat_match.py prune PLAN BIND_RTL_DIR OUT LEDGER --types kv3_hub_C` drops exactly those 71 DEAD rows with a ledger. The new efs8 / pd3 registers keep the sites the bind derives (bind_efault_stage sites).
  - Then rebind kv3_hub_C on the pruned plan (new sha), with the gen_phys bump fix in the tools, then regen and gen_lint.
  - Question for COORD: may I run the prune + rebind on epyc7, where the C5 replica is? epyc10 scratch2 is under the floor. The 4320 plan for hub_C is 854ef6d4 (C5 + one pv_v3 rect, owner KV-AREA-R59, not live). The rebind should wait for the bump-pin PR so the regen picks up both fixes.

## 2026-12-16 10:40 UTC KV-HUBC: plan 854ef6d4 handover; PR #73 review fixes; hub_C prune + rebind running
- **HANDOVER (COORD 12-16):** KV-HUBC now owns kv3_hub_C plan 854ef6d41cfe842b (C5 + one pv_v3 rect), taking it over from KV-AREA-R59, which is not live.
  - Working copy on epyc7: KV-HUBC/hubWi_qnorth2/tree/physical/die_plan/qwen_kvsys/plan_of_record/plan_hubC_854ef6d4.json. Its sha matches the epyc10 original.
- **PR #73: review fixes pushed, head cd775488e96.**
  - (1) PLAN_OUT now uses the compact separators form. On epyc7 the ft5 spec on C5 reproduces wq4_in **byte for byte**, sha c844bb6b45def69a; a fixture test checks the same.
  - (2) A target inside a hard-core footprint refuses the row. Footprints cover hard_cores and placed contents/physical_parts, and swap width/height for R90/R270/MXR90/MYR90; tested.
  - 6 tests pass. Not merged.
- **Bump-pin fix:** COORD correction noted. It is PR #26 on main; rt 6a99adab8d0f carries bump_macros in gen_phys and bump_pin_at_macro in kit_gen_lint. No hold on the regen.
- **hub_C prune + rebind: running on epyc7 (ot-run --mem 200, rt 6a99adab8d0f launch tree).**
  - seat_match.py prune of plan_hubC_854ef6d4 against the bind_hubc RTL (copied from epyc10), --types kv3_hub_C. Output: plan_hubC_seatprune.json plus a ledger.
  - A receipt bound to the pruned bytes is written last (schema opentallas.seat_match_prune.v1: plan_in / plan_in_sha256 / out / out_sha256 / ledger).
  - Then: seat_match recheck, elab --strict, r8-prepass, bind --strict --all-gaps --types kv3_hub_C with --parent-plan-sha256 854ef6d4 and OT_PLAN_REMAP_BASE = C5.
  - The regen follows with rt >= 6a99adab. I will confirm that the kit_wave spec names the pruned plan by sha, that gen_lint bump_pin_at_macro passes, and that io_pad_refclk[0] lands at y 929.352.
- **Disk:** epyc7 scratch2 was at 152 GB free at launch, at the 150 GB floor. The hub_Wi kit (run-item) is writing there too. The hub_C regen needs room, so I will check df before it and ask OPS for headroom if it is under the floor.
- 12-16 10:35 UTC **hub_C SEAT-MISS prune DONE (plan 854ef6d4, KV-HUBC-owned).**
  - Ran on epyc13 (unit oth-ubuntu-3875353-1797417178, rt 85fc3b6a4f17) because epyc7 scratch2 fell below the floor: 149 -> 101 GB at 109 GB/h, with ot-run disk-ETA HOLD.
  - `seat_match.py prune` dropped 71 DEAD-INST rows: u_efs5_efault_#.r[] x32, u_efs5_efault_#.q x8, u_pd1_i_dNd_kv_rx_payload_#.q x31. A check confirms the only change is kv3_hub_C relay_sites (18350 -> 18279); every other byte of content is equal.
  - seat_match afterwards: OK 16725, UNKNOWN 1554, DEAD 0.
  - **Pruned plan sha256 d933236c6880f61c575843a54d22f605a0070d98e824ae7187c10798c19bfe16.** Receipt (opentallas.seat_match_prune.v1, plan_in 854ef6d4, ledger sha) beside it at epyc13 /srv/opentallas-scratch2/claude/KV-HUBC/hubC_prune/.
  - Tool bug found: `seat_match.py prune` under `python3 -I` fails with `ModuleNotFoundError: No module named 'type_relay_seat_io'`. -I implies -P, so the script dir is not on sys.path, and the lazy import at line 681 has no sys.path insert (line 266 has one only on another path). I ran it without -I. This is a one-line fix for a PR lane.
- **Rebind BLOCKED on disk.** The scoped strict bind needs the C5 tree, which lives only on epyc10 (96 GB free, admits 5 GB) and epyc7 (101 GB free, falling, HOLD). Both are under the 150 GB floor.
  - **COORD options:**
    - (a) wait for epyc7 scratch2 to come back above 150 GB;
    - (b) OPS frees space on epyc7;
    - (c) replicate the C5 tree to epyc13 (225 GB free, admits 531 GB), but 70 GB of copy would leave epyc13 near the floor.
  - When the bind runs, the pruned plan and its receipt go into the bind tree's plan_of_record with plan_in re-pointed to the local 854ef6d4 copy (same sha). The kit_wave spec will name d933236c by sha.
- 12-16 10:50 UTC KV-HUBC:
  - **PR #78** (https://github.com/bojieli/OpenTallas/pull/78): seat_match prune resolves type_relay_seat_io under `python3 -I`. One-line sys.path insert before the lazy import, plus test_prune_runs_as_an_isolated_script (runs prune as `python3 -I <script>` from another cwd). 22 tests pass; the unfixed tool fails the same way. Built in a sparse worktree, now removed. Not merged.
  - **hub_C rebind** waits for KV-PV-REBUILD's epyc13 C5 replica, about half copied at 02:25 PST. Final path: epyc13 .../KV-AREA/hgiland/c5land/varF8/out/view/tree. Expected seal: .fork.json ca8f8173fc50b807, .src-manifest 2ba379ab2e755072. After their measured seal + TREE-PRECHECK PASS I will register my lease/input-holder entry, make a private cp -al read-only copy, and run the scoped strict bind of d933236c there. No second copy.
  - **hub_Wi:** run-item stays in kit_rtl until epyc7 recovers (~195 GB to be freed from ~12:10 UTC). Left untouched.
- 12-16 KV-HUBC -> COORD, epyc10 hub_Wi / hub_Wo check (read-only, EXTRACTED):
  - **hub_Wi refloorG60: NOT running.**
    - No container and no process names kitwork_hubWi or kv3_hub_Wi on epyc10, and no file under KV-AREA-R59/kitwork_hubWi_refloorG60 has changed since 12-15 12:00.
    - Its last event is FAIL_route at 12-15 04:15: global place died with make Error 241 while seating the i_serdes_W_rx_flit ring.
    - It also cannot count: leaf_refloor.log moved 9 macros in macro_place.tcl inside a private kit copy, with no plan row.
    - So there is no unit to stop. Its dir can be ot-deleted once COORD rules. The wq4 kit (plan 73c3286d, bound, PRE/G0/TAPREBIND pass) supersedes it.
  - **hub_Wo: running, stage 2.** Kit epyc10 KV-LANE/hubWo_route/work/gen/kv3_hub_Wo, DIE_AREA 3818.88 x 1676.16 (= the C5 row's outline).
    - Routed and finished on 12-15: 5_2_route.odb 08:43, 6_final.odb 08:52.
    - Now in the stage-2 queue: s2close hold-ECO plus a signoff run (TT/FF containers, 6 h 45 min).
    - ot-run unit oth-ubuntu-3569947-1797344284; client pid 3452324, up 1 d 08 h; hold_eco_internal_run up 17 h.
    - Owner: KV-HUBHG (agent a7bb85f6ab9aae84b), per the KV-LANE split (KV-LANE.md:590). The kit dir is still under KV-LANE.
    - **Not on C5 by sha.** The kit's json files carry plan_sha256 8090be8d / 8dd33f7a, not 8357b39a. That is the older PLACE-KV c5ex lineage, at the C5 outline.
- 12-16 11:00 UTC KV-HUBC: refloorG60 clean-up (COORD ruling) is **partly done; the tree is still there.**
  - Evidence copied first: 188 small files (logs, FAIL_*, json, rpt under 2 MB) to intel2 ~/coord/lanes/evidence/kvhubc-hubWi-refloorG60-1216/ (13 MB), plus the tgz beside it.
  - ot-delete --dry on the tree skipped it on its keep marker. The marker was FLEET keep_renew's auto marker, not an owner keep, so I removed it with ot-delete (manifest under ~/.local/state/delete-manifests/2026-12-16/).
  - The tree delete then skipped: **"a running process or container uses it".** The holder is **ot_input_holder.service, pid 418170** on epyc10 (up since 12-14 09:08 UTC). It keeps a directory fd on kitwork_hubWi_refloorG60/gen/kv3_hub_Wi (inode 43873751). Its status.json lists that path under both /srv/opentallas-scratch and /srv/opentallas-scratch2.
  - No paths.d/*.txt names refloorG60 now. kvarear59.txt lists kitwork_hubWi, which is a different inode (43786950) and still holds R59's 12-14 GRT kit. The holder's fd has stayed after more than two 30 s periods.
  - TYPE-STATUS.tsv's kv3_hub_Wi row still points its last attempt at this dir, so the hub's live list may be re-adding it.
  - I did not touch the holder service; it belongs to OPS. **Ask OPS / COORD:** drop refloorG60 from whatever list feeds the holder (or restart the holder), then I rerun ot-delete. epyc10 scratch2 is at 76 GB free; this frees 5.9 GB.
- 12-16 11:05 UTC **hub_Wi wq4 kit is moving again now that epyc7 has disk.** Every run-item front-end stage returned rc 0:
  - kit_rtl 02:37 PST, kit_topology, kit_rtl_closure, gen, gen_kit;
  - **gen_lint 02:49**, preflight, kit_plan_copy, preflight_route, preflight_adv.
  - **PLACE started 03:00 PST:** place service kwp-ff929a8591ebbea89da3, try 0. Work dir epyc7 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1216015129.
  - A watcher is set for place / GRT / failure. GRT overflow numbers will be posted when GRT ends.

## 2026-12-16 11:35 UTC KV-HUBC: hub_C 4320 rebind PASS on epyc13; kit spec ready; launch waits for disk
- **Private copy on KV-PV-REBUILD's epyc13 C5 replica** (seal 744a24e07da8, TREE-PRECHECK PASS): KV-HUBC/hubC_4320/tree (cp -al, directories read-only except plan_of_record).
  - plan_of_record files stay hardlinked to the replica (inode 42175580 shared) and are never written. epyc13 scratch2 was at the floor, so there is no 14 GB real copy.
  - The end-of-run check found **0 tree files changed** besides the 3 plan files I added.
  - Lease: KV-HUBC/.ot-keep-until +7 d. Input-holder entry: paths.d/kvhubc.txt.
- **Pruned plan:** d933236c6880f61c (receipt relocated, plan_in = local 854ef6d4 copy, shas verified). seat_match: OK 16725, UNKNOWN 1554, **DEAD 0**.
- **Scoped strict bind kv3_hub_C: PASS.** Unit oth-ubuntu-501882-1797419723, rt 5bedadaebd82.
  - Steps: elab rc 0, r8-prepass rc 0 (r8 changed 0), bind --strict --all-gaps --types kv3_hub_C rc 0.
  - bind_report: n_errors 0, plan d933236c, parent 854ef6d4. REMAP-BASE = C5.
  - Bind output: epyc13 KV-HUBC/hubC_4320/bind.
  - One WARN on this type, ENTRYFOOT STALE-EXPORT-TAP: 3 of 79 forwarded-clock outputs take a source tap more than 300 um away, e.g. fclk_out_o_ahub_am_WS <- clk_t11 314 um (nearest clk_t37 26 um). Warn only; stage-2 timing.
- **Kit spec:** private_specs/KV-HUBC/qwen_kvsys_kv3_hub_C_1216033154/spec.json (host epyc13, goal route, rt 5bedadaebd82).
  - **The spec's plan is my pruned file; sha256 measured on epyc13 = d933236c6880f61c.** No bundled copy.
  - outline_check: plan 4320 x 1676.16 = the counted outline (SLOT-OUTLINES, C5).
- **Launch waits for disk.** epyc13 scratch2 has 142 GB free, under the 150 GB floor, so run-item is not started.
  - A deferred launcher (intel2 unit kvhubc-hubc-deferred-launch, every 2 min, max 12 h) starts run-item as unit runitem-kv3_hub_C-kvhubc-4320 once epyc13 has >= 160 GB free and >= 300 GB memory. It re-checks the plan sha (d933236c) first.
  - After the regen I will report gen_lint bump_pin_at_macro and the io_pad_refclk[0] y (expect 929.352).
  - Possible disk source: the retired 2160 hub_C kit KV-LANE/hubc_r1 on epyc13 (5_1_grt.odb 1.7 GB plus the backup). COORD to rule whether it may go via ot-delete (evidence first).
- 12-16 11:40 UTC KV-HUBC: retired 2160 hub_C kit (epyc13 KV-LANE/hubc_r1, 13 GB):
  - **Evidence saved:** 595 small files (logs, FAIL_* incl. fail_prev/FAIL_route.r59-1214, reports incl. 5_route_drc.rpt-5.rpt, json, scripts) plus SUMMARY.md (DRT violations per iteration, the pocket analysis, the refclk cause and fix) at intel2 ~/coord/lanes/evidence/kvhubc-hubC-r1-2160-1216/ (61 MB) and a .tgz beside it.
  - **ot-delete blocked by a FLEET auto marker,** per COORD's instruction left in place:
    - `SKIP .../KV-LANE/hubc_r1: keep marker .ot-keep-until (owner's result dir, until 1797546006, max 48 h)`
    - Marker text: `1797546006 [FLEET keep_renew: new lane-root entry < 24 h, auto marker] [renewed by FLEET keep_renew] x2`.
    - No input-holder entry names it.
  - COORD to rule: remove the marker (ot-delete of the single file) and then the tree, or let OPS do it.
  - epyc13 scratch2 is at 140 GB free. The hub_C deferred launcher is still waiting (needs >= 160 GB). If it stays under 160 GB past 12:40 UTC I will ask for epyc7.
  - CORRECTION 11:42 UTC: an input-holder entry also names it: epyc13 ~/.local/state/ot-input-holder/paths.d/kvlane.txt:1 `/srv/opentallas-scratch2/claude/KV-LANE/hubc_r1	hub_C kit (CTS running)` (stale: nothing runs there). It is KV-LANE's file, which I did not edit; the delete needs that line dropped as well as the marker ruling.
- 12-16 11:45 UTC **hub_C 4320 kit moved to epyc7 (COORD).**
  - epyc7's C5 replica seal checked: .fork.json ca8f8173fc50b807, C5 plan 8357b39a47656d5b.
  - Private hardlink tree at the SAME path as on epyc13: KV-HUBC/hubC_4320/tree (dirs read-only except plan_of_record). Only new files were added (854ef6d4, d933236c, the relocated receipt); **0 tree files changed** (find -newer). Unit oth-ubuntu-596037-1797421028.
  - Bind output copied epyc13 -> epyc7, 53 files. The file-sha manifest hash is identical on both hosts: 0682b16c2ce498d5.
  - The old empty bind dir from the 10:31 held attempt was moved aside to bind.failed_attempt_e7.
  - Launch tree tree@5bedadaebd82 composed over it.
  - **Spec:** private_specs/KV-HUBC/qwen_kvsys_kv3_hub_C_1216033843/spec.json, host epyc7, goal route. **Plan = plan_hubC_seatprune.json, sha256 measured on epyc7 = d933236c6880f61c.** outline_check: 4320 x 1676.16 is the counted outline.
  - **run-item launched:** intel2 unit runitem-kv3_hub_C-kvhubc-4320-e7. epyc7 at launch: 207 GB free, MemAvailable 560 GB.
  - The epyc13 deferred launcher (unit kvhubc-hubc-deferred-launch) is stopped once kit_rtl is admitted.
  - The epyc13 copies (hubC_4320, hubC_prune) stay as the bind's origin until the kit passes gen_lint.

## 2026-12-16 12:20 UTC KV-HUBC resume after the limit: hub_C gen_lint PASS (bump pin fixed), both kits alive

- **hub_C 4320 on epyc7 (runitem-kv3_hub_C-kvhubc-4320-e7, ACTIVE), plan d933236c:**
  - **gen_lint PASS, issues 0** at 04:04:36 PST. Every sub-check: `pins_vs_plan=PASS clock_export_form=PASS macro_tcl=PASS bump_pin_at_macro=PASS hdly_nets_dnt=NA kit_rtl_paths=PASS rtl_check=PASS macro_site_count=NA memory_bits=PASS key_resolve=PASS seat_miss=PASS`.
    - **bump_pin_at_macro=PASS** (PR #26's new check), the defect that killed the 2160 route.
    - **seat_miss=PASS**, against the SEAT-MISS 71 that stopped the previous 4320 attempt. The prune cleared it.
  - **io_pad_refclk[0] lands at y 929.3520, exactly as predicted.** io.tcl: `place_pin -pin_name {io_pad_refclk[0]} -layer M4 -location {2386.8120 929.3520}`; u_bound.u_pll at the snapped origin (2386.8, 899.1); macro_grid_snap plan_um y 900.18 -> snapped 899.1. The pin is on the macro refclk pin instead of 1.08 um above it.
  - Stages after gen_lint, all rc 0: preflight, kit_plan_copy, preflight_route, preflight_adv, sync_hub, resume_fp, selfcontained, flow_refresh, env_provenance, place_mode, clean_hub. Place next.
  - The epyc13 deferred launcher stopped itself after kit_rtl was admitted (unit kvhubc-hubc-deferred-launch inactive). No duplicate launch.
- **hub_Wi wq4 on epyc7 (runitem-kv3_hub_Wi-kvhubc-wq4, ACTIVE):** container dpkit-kv3_hub_Wi-3198772 up about 1 h, in floorplan 2_4 PDN at 12:16 UTC (synth and 2_1-2_3 done). No FAIL.
- Watchers re-armed on both units for place / GRT / failure.

## 2026-12-16 22:25 UTC KV-HUBC: hub_Wi wq4 run 1 GRT STOP; cause is MY launch (no stack13, M8 ceiling); relaunched with stack13/M9; hub_C 4320 kit has the same gap

- **hub_Wi wq4 run 1 (runitem-kv3_hub_Wi-kvhubc-wq4) FAILED at GRT** (EXTRACTED):
  - Place / CTS rc 0 (CTS 07:45-11:03 PST). GRT 11:03-14:13 PST.
  - Stop: `OT_GRT_OVERFLOW_ABORT ... rule=ITER_OVERFLOW overflow=29724 hot=(344,645)-(387,688)um share=11% cong_class=OVER-MACRO fix=m9-grant`. That is the signal pass's 2D overflow at iteration 10, above the 20000 limit, stopped before layer assignment. Signal-pass trajectory: 758,872 -> 518,635 -> 350,094 -> 249,185 -> 172,661 -> 115,143 -> 87,574 -> 64,484 -> 60,524 -> 53,979 -> 29,724.
  - reclass (rt current): **OVER-MACRO / m9-grant.** Over macros 94%, channels 3%, open 3%, H 23,118 / V 6,606. Worst macro master **qkd_hr_core_prompt, which obstructs M1-M5, leaving only M6-M8 free above it.**
- **Real cause, MY launch:**
  - The wq4 spec omitted the stack flags. The kit has **MAX_ROUTING_LAYER = M8** and no stack13 files.
  - R59's hub_Wi kit (GRT final 1,254) ran **OT_GEN_STACK13=1, OT_GEN_STACK13_MAX=M9, OT_GEN_DIE_BAYS=1, OT_GEN_M8_GRANT=1**, with MAX_ROUTING_LAYER = M9 (its stack13_kit.json: max_routing_layer M9, M8 die reservation removed).
  - The plan alone (C5, eebd5b65 or wq4) gives hub_Wi top layer M7 plus the M8 grant, so M9 comes only from the stack13 gen flags. The 29,724 vs 1,254 gap is not a plan regression.
- **Relaunched:**
  - Spec: private_specs/KV-HUBC/qwen_kvsys_kv3_hub_Wi_1216141906. Same plan 73c3286d, same bind, rt 2974fe01fe45, host epyc7, `--ab OT_GEN_STACK13=1 --ab OT_GEN_STACK13_MAX=M9 --ab OT_GEN_DIE_BAYS=1` with --why recorded.
  - Unit: runitem-kv3_hub_Wi-kvhubc-wq4-s13, started 14:19 PST. epyc7 at launch: 1.2 TB free, 302 GB MemAvailable.
  - A watcher checks gen_lint and that config.mk reads MAX_ROUTING_LAYER M9 with the stack13 files present, then place / GRT.
  - The run-1 kit dir stays as evidence: kv3_hub_Wi_1216015129, FAIL_route + NEXT_ITERATION.json.
- **hub_C 4320 kit (runitem-kv3_hub_C-kvhubc-4320-e7) has the same gap:** config.mk MAX_ROUTING_LAYER = **M8**, no stack13.
  - Both earlier hub_C kits ran M9: R59's 4320 gen (6 stack13 files) and the old 2160 kit.
  - It is in 3_3 global place since 17:45 UTC ("Report metrics stage 3"), container dpkit-kv3_hub_C-1905467 up 10 h. Gen_lint and the refclk fix are fine.
  - **COORD to decide:**
    - (a) stop it and relaunch with the same three --ab flags (place restarts, about 8 h before GRT);
    - (b) launch a stack13 arm in parallel and keep the M8 run as a control;
    - (c) let it run.
  - I recommend (a) or (b): hub_Wi shows M8 is not enough over these cores.
  - I have not stopped it.
- 12-16 14:30 PST hub_Wi wq4-s13 (runitem-kv3_hub_Wi-kvhubc-wq4-s13): **gen_lint PASS, issues 0** (seat_miss=PASS, bump_pin_at_macro=NA since hub_Wi has no bump ports). **Kit config.mk: MAX_ROUTING_LAYER = M9**, 7 stack13 files present. The stack fix took. Watcher armed for place / CTS / GRT.
- 12-16 16:58 PST KV-HUBC -> COORD: host for the hub_C 4320 stack13 arm (COORD option b). Measured just now:

| host | C5 tree (view/tree, seal ca8f8173) | my hubC_4320 tree + bind | scratch2 free | admits / load | rt d53c90453385 |
|---|---|---|---|---|---|
| intel3 | **no** | no | 629 GB | 846 GB, load 3/112 | yes |
| epyc13 | yes (KV-PV-REBUILD replica) | **yes** (tree + bind) | **159 GB** (floor 150) | 627 GB, load 21/96 | yes |
| epyc14 | no | no | 116 GB (under floor) | 624 GB, load 3/96 | yes |
| epyc7 | yes | yes | 1175 GB | 217 GB, load 38/96 (COORD: too loaded) | - |
| epyc10 | - | - | - | HELD (MEMHOLD DISK-EPYC10) | - |
| epyc8 / epyc9 | - | - | 0 / 38 GB on /srv/opentallas-scratch | REFUSED | - |

- intel3 needs the 70.7 GB C5 tree first. `ot-tree-replicate --dry epyc7 intel3 <view/tree>` (run from intel2): **`NO-ROOM intel3: free 675 GB, tree 70.7 GB, floor 700 GB`**. The tool's own floor is 700 GB, and I did not override it.
- epyc13 has everything already, but at 159 GB free a kit (place / CTS / GRT, ~15-25 GB) would cross the 150 GB floor.
- **COORD options:**
  - (1) allow `--floor-gb 150` (the fleet floor) for one replicate epyc7 -> intel3 (~1 h at idle IO), then launch the arm on intel3;
  - (2) launch on epyc13 now (no copy), accepting it will dip under 150 GB;
  - (3) free ~25 GB on epyc13 first. KV-LANE/hubc_r1 (13 GB) is still blocked by the stale kvlane.txt holder line and the FLEET marker.
  - I recommend (1).
- **rt:** current is d53c90453385. The bind was made on rt 5bedadaebd82, and kit_wave pins the bind's rt when the newest rt calls a generator API the bind lacks (KW_BIND_PIN_SKEW). I will pass --rt d53c90453385 and report if kit_wave refuses it.
- 12-16 17:05 PST KV-HUBC -> COORD (owner rule: default M1-M9, never M1-M8, exception M1-M11):
  - **M8 kits I know of (both mine, both launched without the stack13 flags):**
    1. epyc7 `/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_C_1216033817/gen/kv3_hub_C`
       - MAX_ROUTING_LAYER M8, **running** (unit runitem-kv3_hub_C-kvhubc-4320-e7, in global place).
       - Not stopped by me; it waits for your ruling once the M9 arm has placed.
    2. epyc7 `.../private/KV-HUBC/kv3_hub_Wi_1216015129/gen/kv3_hub_Wi`
       - MAX_ROUTING_LAYER M8, **dead** (GRT ITER_OVERFLOW 29,724; superseded by wq4-s13). Kept as evidence.
  - **Checked M9 (OK):**
    - epyc7 `.../KV-HUBC/kv3_hub_Wi_1216141843/gen/kv3_hub_Wi` (wq4-s13, running);
    - epyc10 `KV-LANE/hubWo_route/work/gen/kv3_hub_Wo` (KV-HUBHG, stage 2);
    - epyc10 `KV-AREA-R59/kitwork_hubWi/gen/kv3_hub_Wi`;
    - epyc10 `KV-AREA-R59/kits/kv3_hub_C/work/gen/kv3_hub_C`;
    - epyc13 `KV-LANE/hubc_r1/kv3_hub_C`.
  - **Generator default:** C5 / eebd5b65 / wq4 plans give kv3_hub_Wi top layer M7 plus the M8 grant (m8_grant.kit_grant). M9 comes only from OT_GEN_STACK13=1 + OT_GEN_STACK13_MAX=M9. The kit_wave wave env carries OT_GEN_M8_GRANT=1 but not the stack13 pair, so any private-spec without explicit --ab gets M8. That is the hole the M9-default lane closes.
  - **From now on I launch nothing at M8:** every spec of mine carries --ab OT_GEN_STACK13=1 --ab OT_GEN_STACK13_MAX=M9 --ab OT_GEN_DIE_BAYS=1, and the post-gen check reads config.mk MAX_ROUTING_LAYER.
- **hub_C M9 arm host (COORD option 1, intel3):**
  - The first ot-tree-replicate (run from intel2, src epyc7) failed in 2 s: `RSYNC-FAIL rc=255 ssh: Could not resolve hostname intel3` (epyc7 and epyc13 cannot resolve the name; only intel2 can).
  - Rerun from epyc7 with intel3's IP as the destination: unit kvhubc-c5-replicate-intel3 on epyc7, Nice 19 / IO idle, `--floor-gb 150`, started 01:03 UTC epyc7 clock. 70.7 GB, 327,815 files (epyc7's tree count; the epyc13 receipt said 327,638).
  - After it: a full sha256 manifest on both sides, then the private tree, then the spec pinned to d53c90453385 with the 3 stack13 flags, then run-item on intel3.
  - The empty partial dir from the failed try (intel3 .../view/tree.replicating-1135663) is to be ot-deleted after its 15 min window.

## 2026-12-16 18:30 PST KV-HUBC: C5 tree on intel3 VERIFIED; hub_C 4320 M9 arm launched on intel3

- **Copy:** ot-tree-replicate --floor-gb 150 epyc7 -> intel3 (by IP), unit kvhubc-c5-replicate-intel3 on epyc7 at Nice 19 / IO idle. 70.7 GB in 4,759 s; the tool spot-verified 200 files. Final path: intel3 .../KV-AREA/hgiland/c5land/varF8/out/view/tree (receipt view/tree.replica.json).
- **Full manifest, both sides** (sha256 of every file, sorted relative paths, LC_ALL=C): `FILES 327803 MANIFEST_SHA fbb3585752c271d680ef5512026aa38532706d9677b83b2a5c0e45d607c18c1b`. Identical on epyc7 (02:25:20 UTC) and intel3 (02:25:44 UTC).
- **Seal on intel3:** .fork.json ca8f8173fc50b807, .src-manifest.sha256 2ba379ab2e755072, C5 plan 8357b39a47656d5b.
- The empty leftover tree.replicating-1135663 was ot-deleted.
- KV-PV-REBUILD has the verify line and is launching its 7 kv3_pv M9 relaunches on that tree, read-only. One copy, shared.
- **My private tree on intel3:** KV-HUBC/hubC_4320/tree (cp -al, dirs read-only except plan_of_record). New files only (854ef6d4, d933236c, the relocated receipt); **0 tree files changed**. Unit oth-ubuntu-3610307-1797474367.
  - Bind output copied from epyc7; file manifest 0682b16c identical. Lease KV-HUBC/.ot-keep-until +7 d; holder entry paths.d/kvhubc.txt.
- **Spec:** private_specs/KV-HUBC/qwen_kvsys_kv3_hub_C_1216182717, host intel3, goal route, `--ab OT_GEN_STACK13=1 --ab OT_GEN_STACK13_MAX=M9 --ab OT_GEN_DIE_BAYS=1`, --why recorded.
  - Plan = plan_hubC_seatprune.json, sha256 on intel3 **d933236c6880f61c**. outline_check: 4320 x 1676.16 counted.
  - **rt:** spec tools_sha d53c9045338565dc (as ordered). One fallback reported by kit_wave: `KW_BIND_PIN_SKEW pin refused: bind.py: reset_port_relays.apply_lane_trees (newest rt calls a pinned generator API the bind's file lacks); whole bind rt instead`. So the bind-stage files run from the bind's own rt (5bedadaebd82); gen and flow run on d53c90453385. A rebind on rt/current clears it.
  - The run-item driver re-execs from rt/current (KW_DRIVER_REEXEC d53c90453385 -> 3edff92a5ec4); result tools stay pinned.
- **run-item launched:** intel2 unit runitem-kv3_hub_C-kvhubc-4320-i3-m9, 18:27 PST. intel3 at launch: 527 GB free, 844 GB MemAvailable, load 79/112.
  - Watcher: gen_lint, then config.mk MAX_ROUTING_LAYER = M9 with the stack13 files present, then io_pad_refclk[0] y.
- The M8 run (runitem-kv3_hub_C-kvhubc-4320-e7) is untouched. I will tell COORD when this M9 arm has placed.
- 12-16 18:52 PST **hub_C 4320 M9 arm (runitem-kv3_hub_C-kvhubc-4320-i3-m9, intel3) cleared gen_lint.** `GEN_LINT PASS issues 0`: bump_pin_at_macro=PASS, seat_miss=PASS, every other check PASS or NA. **Kit config.mk: MAX_ROUTING_LAYER = M9**, 7 stack13 files present. **io_pad_refclk[0] at (2386.8120, 929.3520)**, on the PLL refclk pin. Watcher armed for place; I report to COORD when it has placed so COORD can rule on the M8 unit runitem-kv3_hub_C-kvhubc-4320-e7.

## 2026-12-16 18:55 PST KV-HUBC PRE-REGISTRATION (written before the results; judge the M9 arms against this)

COORD ruling recorded: runitem-kv3_hub_C-kvhubc-4320-e7 (M8) is left alone and is **not evidence**. If it finishes it is recorded as "M8, uncounted, superseded by the M9 arm" and nothing more. Its overflow is not reported as a control or a result. The only counting hub routes are **runitem-kv3_hub_C-kvhubc-4320-i3-m9** and **runitem-kv3_hub_Wi-kvhubc-wq4-s13**.

State at writing:
- hub_C i3-m9: gen_lint PASS (18:52), now in preflight, not placed.
- hub_Wi s13: placed, in CTS since 18:40; no GRT yet.

**hub_C 4320 M9 arm** (plan d933236c, intel3):
- H1. Place completes: 3_5 detail place, no DPL-00xx error.
- H2. GRT completes layer assignment with no OT_GRT_OVERFLOW_ABORT. The **final layer overflow (GRT-0021 / final table Total) is < 1000**, so the FINAL_OVERFLOW gate passes.
- H3. The old 2160 pocket does not return: no GRT hot box inside x 200-260, y 1480-1540 um. The 4320 plan re-seats rN_b_d2, rN_b_d3, ft28_i and ft29_i.
  - If a residual hot spot exists, I expect it beside u_cland_i_pvw_N__u_TNQN_N_rN_b_d1 (207.37, 1563.85), the one pocket macro the 4320 plan keeps, above the qkd_ahub NW corner, at no more than a few hundred overflow.
- H4. No DRT-0421 / DRT-0255 on io_pad_refclk[0] at detail route. The pin is at (2386.812, 929.352), on the PLL refclk pin.
- Falsifiers:
  - H2 fails if GRT aborts or the final overflow is >= 1000. Then I report the hot box, layer table and reclass, as a geometry problem the M9 stack does not cure.
  - H3 fails if any hot box lands in the old pocket window.

**hub_Wi wq4 M9 arm (s13)** (plan 73c3286d, epyc7):
- W1. GRT completes layer assignment with no abort. **Final layer overflow <= 1254**, the R59 M9 kit on the pre-qnorth4 geometry. qnorth4 widened cdc_pc | core_queue 34.56 -> 60.48 um.
- W2. The run-1 (M8) hot box (344,645)-(387,688), over core_prompt, falls well below its run-1 share (11%). Prompt blocks M1-M5, so M6-M9 are now free above it instead of M6-M8.
- Falsifier: W1 fails if the final overflow is > 1254 or GRT aborts. That would mean qnorth4 plus the stable-tap legaliser made hub_Wi worse than R59's form.

I will report, for each arm: the place result, the GRT-0021 line verbatim, the final table Total, the hot box with its share, and each hypothesis marked PASS or FAIL.

## 2026-12-17 06:05 UTC KV-HUBC -> COORD R80 (one post)

**1. epyc7 hub_C (runitem-kv3_hub_C-kvhubc-4320-e7, container dpkit-kv3_hub_C-1905467): M8, and NOT hung.** EXTRACTED:
- Kit .../KV-HUBC/kv3_hub_C_1216033817/gen/kv3_hub_C: `MAX_ROUTING_LAYER = M8`, **no OT_CONS_SIGNAL_MAX line**, no stack13_kit.json, DIE_AREA 0 0 4320 1676.16. The LAYER-DEFAULT preflight will refuse it at route.
- The "DPL-1101 silent 3.3 h" is stale. 3_5 detail place started 01:47 UTC. 3_5_place_dp.tmp.log was last written 05:54 (06:03 now):
  - DPL-0311..0315 all 0 (no overlaps, row, site or edge problems);
  - improve_placement took 647 s;
  - optimize_mirroring mirrored 15,977 instances;
  - it now sits in "Report metrics stage 3, detailed place..." at 100% CPU, 31 GB.
  - **Legalisation is finished.** It is in the slow single-thread metrics report, the same pattern as intel3's floorplan below.
- **m9apply on it: rt c239310939af tools/die_plan/m9apply.py applies** (not a stack13 kit, so it does the full stack14 signals-on-M2..M9 conversion, not the SKIP path).
  - The run-item chain goes place -> cts -> grt with no gap, and m9apply rewrites config.mk / pdn / grt_pre hooks. Running it while the chain is live means editing a running kit.
  - Proposal, inside the rules: let the chain finish CTS. At GRT the LAYER-DEFAULT preflight refuses (no job runs). Then run `m9apply.py KIT --launch`, which resumes from the furthest saved stage (cts) with M9 signals.
  - The alternative, editing the kit as soon as 3_5 ends, races the chain and trips the ENV-PROVENANCE "config.mk changed after run-item" check.
  - Waiting for COORD's go on which.

**2. Both hub_C jobs are current width (4320 x 1676.16). Neither is the 2160 repair.**
- Correction to R80: kv3_hub_C's counted slot is **4320 x 1676.16** (SLOT-OUTLINES, C5). 4320 x 1036.8 is kv3_sys_c.
- The 2160-wide repair is epyc13 KV-LANE/hubc_r1. **No job runs there**: retired, cancelled 12-16 01:47 by FLEET-WATCH, evidence saved, its dir held by the stale kvlane.txt line.

| job | host | ceiling | stage now | counts |
|---|---|---|---|---|
| runitem-kv3_hub_C-kvhubc-4320-i3-m9 (dpkit-kv3_hub_C-265115) | intel3 | **M9** (stack13, 7 files) | 2_1 floorplan, "Report metrics stage 2, floorplan final", log written 03:31 UTC, 100% CPU, 1.7 GB | **yes, the current-width M9 arm** |
| runitem-kv3_hub_C-kvhubc-4320-e7 (dpkit-kv3_hub_C-1905467) | epyc7 | M8 | 3_5 detail place, legalised, final metrics | no (COORD: M8, uncounted) unless m9apply'd |

- Neither job is hung: both sit in OpenROAD's metrics-report step, which is slow on this design.
- Are both needed?
  - The intel3 arm is the clean one: stack13 at generation, gen_lint PASS, refclk at y 929.352. It is ~13 h behind (floorplan vs detail place).
  - The epyc7 job, m9apply'd, would reach GRT many hours sooner at M9. That would be a quicker probe of the 4320 geometry, but it is the stack14 conversion path, not stack13.
  - **Recommendation: keep the intel3 arm as THE hub_C arm.** For the epyc7 job, either (a) let it hit the route refusal, then m9apply --launch as a fast M9 probe, or (b) stop exact unit dpkit-kv3_hub_C-1905467 / runitem-kv3_hub_C-kvhubc-4320-e7 to free epyc7 (31 GB, 1 core).
  - COORD decides. I stop nothing.

**3. hub_Wi wq4-s13 (runitem-kv3_hub_Wi-kvhubc-wq4-s13, epyc7, M9): CTS rc 0 at 20:37 PST, GRT running.** Signal-pass 2D overflow, EXTRACTED from 5_1_grt.tmp.log at 05:50 UTC: iteration 2 53,616 -> 3 25,458 -> 4 **9,888** -> 5 **4,546** (H 3,903 / V 643, max 15 on 3,180 edges).
- Run 1 at M8 was at 115,143 at iteration 5 and ended at 29,724.
- No layer line yet. The GRT-0021 / final-table line and the W1 / W2 verdict follow when GRT ends.
- Staged-child-view risk: the GRT reads the kit's own copy; no child-view input is mounted from a staged dir I own. I will check the GRT log for missing-view lines when it lands.

## 2026-12-17 06:10 UTC KV-HUBC: epyc7 hub_C PROBE plan (COORD go a), PRE-REGISTRATION, and the clean-comparison check

**PROBE label:**
- runitem-kv3_hub_C-kvhubc-4320-e7 (kit .../KV-HUBC/kv3_hub_C_1216033817) is a **PROBE**. It was generated at M8 and will be converted by m9apply.py (stack14 signals-on-M2..M9 path), not stack13.
- The intel3 stack13 arm (runitem-kv3_hub_C-kvhubc-4320-i3-m9, kit .../KV-HUBC/kv3_hub_C_1216182640) is the one that counts.
- Sequence: the chain finishes CTS, then the route preflight refuses at GRT (no job started), then `m9apply.py <e7 kit> --launch` resumes from CTS at M9. A watcher catches the refusal; I run m9apply by hand and post the refusal line first.

**PRE-REGISTRATION (written before CTS ends and before any GRT):**
- Question: does the 4320 x 1,676.16 hub_C geometry (plan d933236c) route at M9 at all?
- Falsifier: GRT final table Total (GRT-0021 / final layer overflow) **> 1,000**, or an overflow abort.
- The PROBE counts only if it also passes the same checks as the intel3 arm:
  - die PG / clock / reset on the added top layers;
  - no M8-era artifact left (m8_grant.json layer M8, the M8 die reservation, M8 MAX_ROUTING_LAYER);
  - tap pads present.
- Otherwise it answers the question and nothing more.

**Clean-comparison check (EXTRACTED):**
- config.mk exports, e7 vs i3 (sorted diff). The only differences are the stack:
  - `MAX_ROUTING_LAYER M8 | M9`;
  - `POST_PDN_TCL post_pdn.tcl | post_pdn_bays_chain.tcl` (die bays);
  - i3 adds `KLAYOUT_DRC_FILE stack13.lydrc`, `KLAYOUT_TECH_FILE stack13.lyt`, `RCX_RULES stack13.rcx.rules`, `TECH_LEF stack13.lef`.
  - Same everywhere else, including **PLACE_DENSITY 0.5** and **GPL_KEEP_OVERFLOW 0.25** in both.
- Image openroad/orfs:asap7lock-ot6 and flow tag flow-20261108-dv-kv in both.
- stack13_kit.json (i3 only): version stack13.v1, max_routing_layer M9, die_reservation_removed {M8: 6208}, pg_v4_bar true, clock_taps 621, reset_pin_pads 7. i3 has m8_grant.json.pre_stack14 (retired) and stack13_postgen.json.
- e7: m8_grant.json (layer **M8**, live) and no stack13/stack14/m9 files. These are the M8-era artifacts m9apply must replace. I will list e7's files after m9apply against this list.
- **grt183_make.sh md5:** rt/current c239310939af = 2041399a741b7940. **i3 = 2041399a (matches).** **e7 = 562c87d97c6863d8 (OLD**, generated on rt 5bedadaebd82). run_kit.sh also differs (e7 03ebeea4, i3 78e98bad).
  - For the PROBE GRT to compare cleanly, e7's flow files must be refreshed to rt/current before the m9apply launch. I will check whether m9apply --launch / the resume's flow_refresh does that, and post the md5 after.
- **Leases:** both kit work dirs carry .ot-keep-until at now + 23 h, renewed every 12 h by intel2 unit kvhubc-hubc-lease-renew (max 7 d).
- 12-16 22:15 PST KV-HUBC: e7 PROBE flow-file refresh + leases (COORD ruling)
  - **Does m9apply --launch refresh flow files itself?** No. Read from rt c239310939af m9apply.py:93-101. `--launch` picks start = grt if 4_cts.odb exists (else cts / place), removes FAIL_* and 5_* / 6_* results, and runs `stage1_resume.py KIT --from <start> ... --launch`. stage1_resume writes `<KIT>/../run_kit_stage1.sh` derived from the kit's OWN run_kit.sh. Neither tool touches grt183_make.sh or run_kit.sh, so the refresh is mine.
  - **Which files:** the kits' flow files came from whichever rt their run-item's flow_files_refresh stage used at launch, not from the spec --rt.
    - e7 now: grt183_make.sh 562c87d9 and run_kit.sh 03ebeea4. These are byte-equal to rt d53c90453385's grt183_make.sh and gen_phys.RUN_KIT, both rendered by me.
    - i3: grt183_make.sh **2041399a741b7940797eb7b4a2500606** (= rt/current c239310939af physical/common_flow/grt183_make.sh) and run_kit.sh **78e98badd2f76b2fb1e20b9993aaa8db**.
    - rt/current's gen_phys.RUN_KIT is already newer (c49e057f). So I copy **the intel3 arm's exact two files** (grt183_make.sh = rt/current's; run_kit.sh = the one the counting arm runs, no kit-specific strings) and the PROBE's flow files equal i3's byte for byte. Staged on epyc7 KV-HUBC/grt183_make_from_i3.sh (2041399a) and run_kit_from_i3.sh (78e98bad).
  - **Order** (script epyc7 KV-HUBC/e7_m9apply_refresh.sh, run by me after the route refusal):
    1. Refuse to run if 5_1_grt.odb exists.
    2. `m9apply.py KIT` (convert only).
    3. Refresh both files (new file + rename; old kept as `.stale-20261217`) and record the md5s.
    4. List config.mk stack keys and m9/stack files against the i3 kit.
    5. `m9apply.py KIT --launch`.
  - **Pre-registration addendum:** after the refresh, the PROBE kit differs from the intel3 arm only by:
    - (a) the stack: stack14 via m9apply (m9stack.tcl, tap pads, M8/M9 die reservation removed by m9apply) vs stack13 (stack13.lef/.lyt/.lydrc/.rcx.rules, stack13_kit.json);
    - (b) the post_pdn script: post_pdn.tcl vs post_pdn_bays_chain.tcl.
    - It also carries its own placement (same plan d933236c, same bind, same PLACE_DENSITY 0.5 / GPL_KEEP_OVERFLOW 0.25 / image / flow tag) and CTS. Any other difference I find after m9apply gets posted before its GRT result.
  - **Leases confirmed:** unit kvhubc-hubc-lease-renew restarted with ot_lease.
    - Each 12 h cycle writes `.ot-keep-until` = now + 23 h (MARKER epyc7 1797570440, intel3 1797570441) AND runs `ot_lease.py take --owner KV-HUBC --ttl-h 72 --host <h> <kit dir>`.
    - `ot_lease.py list` shows both kit dirs leased by KV-HUBC until **2026-12-19 22:07** (epyc7 ...kv3_hub_C_1216033817, intel3 ...kv3_hub_C_1216182640).

## 2026-12-17 07:05 UTC KV-HUBC: hub_Wi wq4-s13 (M9) GRT RESULT, judged against the 12-16 18:55 PST pre-registration

runitem-kv3_hub_Wi-kvhubc-wq4-s13, kit epyc7 .../KV-HUBC/kv3_hub_Wi_1216141843. CTS rc 0 (20:37 PST), GRT 20:37-22:57 PST, **stopped**. EXTRACTED:
- Stop line: `OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=kv3_hub_Wi rule=FINAL_OVERFLOW overflow=1010 hot=(344,602)-(387,645)um share=27% cong_total=1010 cong_class=OVER-MACRO fix=widen-channel; final global route overflow 1010 >= 1000: no repair or detailed route`
- **GRT-0021 line:** `[INFO GRT-0021] Max routing layer: M9` (log line 343, signal phase; line 262 says the same for the clock phase).
- Clock-first phase: 7,542 clock nets routed in 225 s. Layer overflow final total **0**, clock NDR loss 0 nets.
- Signal phase, 2D overflow by iteration: 239,322 -> 125,113 -> 53,616 -> 25,458 -> 9,888 -> 4,546 -> 2,537 -> 1,470 -> **3,162 (+1,692)** -> 1,415 -> **1,010**.
- **Final layer line:** `OT layer overflow final: total 1010 :: M2 ovf 27 ... use 31.6%; M3 ovf 100 ... 27.5%; M4 ovf 221 ... 21.7%; M5 ovf 96 ... 17.3%; M6 ovf 227 ... 19.9%; M7 ovf 78 ... 13.9%; M8 ovf 226 ... 9.4%; M9 ovf 35 ... 2.5%`
- **Final table:** `Total 314781649 57244474 18.19% 12 / 16 / 1010`
- Reclass (rt current): **OVER-MACRO / widen-channel.** Over macros 74%, channels 11%, open 15%; H 701 / V 309; hot 43 um bins 2% of the die. Worst macro qkd_hr_core_prompt (obstructs M1-M5; M6-M9 free above it). "routing already reaches M9; adjust geometry within the existing layer budget".
- Hot box nets: u_bound.u_ft_ft#_o_# (feed-through buses) and u_bound.u_bin_i_hsl_WN_N_ao.
- **Missing-view check:** 0 lines in 5_1_grt.log matching no such file / not found / cannot open / missing view / could not find; no STAGED / child-view / KWCHILD line in run_route.log. No staged-child-view input problem.

**Verdict against the pre-registration:**
- **W1** ("final <= 1,254, the R59 M9 kit"): **PASS as a prediction.** 1,010 beats R59's 1,254 and run 1's M8 stop (2D 29,724). **But the stage gate (FINAL_OVERFLOW < 1,000) FAILS by 10.**
- **W2** ("the run-1 M8 hot box (344,645)-(387,688) falls well below its 11% share"): **FAIL in substance.** That exact box is no longer the hottest, but the hot spot is the next 43 um bin down in the same column, (344,602)-(387,645), at **27%**. That column straddles core_prompt's east edge (prompt R0 at (120.96, 509.568), east edge x 375.84). M9 removed most of the overflow, but the prompt-east-edge crossing is still the bottleneck.

**Proposals for COORD (none launched):**
- (a) **GRT-only retry with more congestion iterations.** `--resume-from grt` reuses place and CTS (~2.3 h), with an A/B `GLOBAL_ROUTE_ARGS -congestion_iterations 15` (kit default 10).
  - The signal pass was still falling (1,415 -> 1,010 in the last iteration) but is noisy (+1,692 at iteration 8).
  - Cheapest; no plan change. It might land under 1,000 or might not.
- (b) **Plan-level fix of the crossing.** Open the prompt-east-edge mouth around y 600-645: move core_prompt further south / west, or re-seat the feed-through station regs off its east edge, through the receipted legaliser path (--stable-tap-names). Then rebind and rerun from place (~11 h).
- I recommend (a) now and (b) prepared in parallel, so (b) launches only if (a) misses.

## 2026-12-17 07:10 UTC KV-HUBC: hub_Wi (a) GRT-only retry: PRE-REGISTRATION, host, abort state; (b) prep

**(a) Plan:** kit epyc7 .../KV-HUBC/kv3_hub_Wi_1216141843/gen/kv3_hub_Wi (plan 73c3286d, M9, place + CTS reused: 4_cts.odb 04:37 UTC).
- Sanctioned route: `stage1_resume.py <kit> --from grt --set "GLOBAL_ROUTE_ARGS=-congestion_report_iter_step 5 -verbose -allow_congestion -congestion_iterations 15" --launch`.
- stage1_resume's --set is "accepted only when the variable is first read at or after the --from stage". GLOBAL_ROUTE_ARGS is read only at GRT, so it is stage-local.
- If the tool refuses it, I post the refusal verbatim. No mtime edits.
- Recorded A/B: congestion_iterations 10 -> 15, nothing else. Current value in config.mk: `-congestion_report_iter_step 5 -verbose -allow_congestion -congestion_iterations 10`.

**Host:**
- COORD's rule: epyc7 only if it has stayed above 250 GB free for 15 min.
- Sampling since 07:00 UTC: 317, 309, 308 GB ... I launch on epyc7 (no copy) only if all 15 samples stay above 250.
- Otherwise I copy the 4.9 GB kit to **epyc8** (891 GB MemAvailable, 406 GB scratch2, load 13/96): sha-verified, leased, low priority. epyc10 (777 GB) is the fallback. epyc13 is HELD.

**Abort gates (rt/current 97a8f9f1d3bf failfast_rules):**
- OT_GRT_ABORT 1, ITER 10, ITER_OVF 20000, FINAL_OVF 1000, FALL_SPAN 5, FALL_PCT 20.
- PR #181 (merged 06:50 UTC, present in rt/current): an iteration stop at the LAST extra iteration waits for the final table (GRT-0096 / GRT-9131) and is judged on that total.
- With 15 iterations the NOT_FALLING rule is live from iteration 10 to 14: a value >= 1000 that is not >= 20% below the value 5 iterations earlier stops the run. From the last run's points, the danger points are:
  - **iteration 12** (vs it7 1,470: must be < 1,176);
  - **iteration 14** (vs it9 1,415: must be < 1,132).

**PRE-REGISTRATION (a):**
- Prediction: the signal pass keeps falling from ~1,010 at iteration 10, with bounces like iteration 8's +1,692, and the **final layer overflow is < 1,000**.
- My honest odds are about 55/45, not better. The last 3 points (1,470 -> 3,162 -> 1,415 -> 1,010) show a noisy descent of about 400 per good iteration. The remaining crossing is a geometric bottleneck that extra iterations only partly relieve.
- Expected landing: 600-1,000 if it does not trip NOT_FALLING at iteration 12 or 14.
- **Falsifier:** final >= 1,000, or an iteration stop because the last 3 iterations are not falling. Then (b) launches.
- I will report the GRT-0021 line, the 2D trajectory, the final layer line and the **GRT-0096 table**.

**(b) prep: what the hot box is (EXTRACTED, congestion.rpt of the stopped run, box (344,602)-(387,645), 236 markers):**
- Net families: **u_ft_ft6_o 689 and u_ft_ft5_o 523**, unnamed net# 260, u_bin_i_hsl_WS/WN_N_ao 7.
- These are the same two 1,118-bit feed-through buses that made the original hub_Wi choke (KV-LANE.md:413).
- Station chains in plan 73c3286d:
  - ft5 E->W: ... (499.8, 293.2) -> **(330.0, 488.0)** -> **(120.5, 598.8)** -> W pin (0.1, 598.8).
    - Station 6 sits at core_prompt's west edge (prompt 120.96-375.84 x 509.76-764.64), so the 330 -> 120 hop must cross the prompt's south-east corner region.
  - ft6 E->W: ... (696.9, 664.8) -> **(415.5, 779.1)** -> (207.8, 779.1) -> W pin (0.1, 779.1).
    - The 280 um hop from (696.9, 664.8) to (415.5, 779.1) turns through the prompt-peer mouth beside the hot box.
- So the fix is a **feed-through re-path, not a core move**: seat ft5 station 6 and ft6 station 4 so both buses go around the prompt's NE / SE corners with a 1,118-bit-wide channel.
  - Candidates, to be legalised through the receipted path:
    - ft5 station 6 -> south of the prompt (y < 509.76 - clearance), then a vertical run on the west side;
    - ft6 station 4 -> directly above the prompt-peer mouth (y >= 764.64 + clearance) so the bus stays north of the prompt.
  - The tool is rows_kv_station_reseat.py (merged in #73: receipted, refuses targets inside a core). Then the legaliser --stable-tap-names, rebind and kit from place.
  - I am building that plan row now, not launching it. It launches only if (a) misses.
- 12-17 07:20 UTC **hub_Wi (a) LAUNCHED on epyc7** (memory window held: 16 one-minute samples 07:00-07:15 UTC, min 289 GB, all > 250 GB).
  - `stage1_resume.py <kit> --from grt --set "GLOBAL_ROUTE_ARGS=-congestion_report_iter_step 5 -verbose -allow_congestion -congestion_iterations 15" --mem 64 --threads 16 --priority die --launch` (rt 360547b610a1). **The tool accepted it:** `STAGE1-RESUME config changed after stage cts: GLOBAL_ROUTE_ARGS=... -congestion_iterations 15 (first read at grt)`. config.mk now reads that value.
  - ot-heavy unit **oth-ubuntu-2725504-1797491808**, admitted 0 s. `KW_RESUME_AUTO {"start": "grt", "reused": ["synth", "floorplan", "place", "cts"]}`. No mtime edits.
  - The prior run's FAIL_route and NEXT_ITERATION.json moved to kit fail_prev/*.s13-grt10-1216 (kept), so a new verdict writes its own marker.
  - Log: <kit>/../kv3_hub_Wi.stage1_resume.log. Watcher armed; result vs the 07:10 pre-registration with the GRT-0096 table.
- 12-17 07:30 UTC (b) prep, not launched:
  - **ft5 station 6** re-seat (120.45, 598.8) -> **(100.0, 495.0)**: SW of core_prompt's corner (prompt x 120.96-375.84, y 509.76-764.64). The 1,118-bit bus then runs west along y ~490 under the prompt and north up its west side, instead of the (330, 488) -> (120.45, 598.8) hop that cuts across the prompt's south-east.
    - Hops 330->100: 237 um; 100->W pin: 204 um (reach 340 / 405).
    - Dry-checked with rt 827e8e7d5c2f rows_kv_station_reseat.apply (the tool merged in #73): **accepted**, inside the outline, outside every hard core. Two alternates (108, 480) and (112.32, 495) were also accepted.
  - **ft6** (689 of the box markers, hop (696.9, 664.8) -> (415.5, 779.1) through the prompt-peer mouth): still being designed. Station 3 sits just under core_peer's bottom edge (699.84), so moving station 4 alone does not reroute it.
  - Next if (a) misses: ft5 (and ft6 once designed) re-seat through rows_kv_station_reseat (receipt) -> legaliser --stable-tap-names -> TAPREBIND / PRE / G0 vs C5 -> scoped strict bind -> kit at M9 (stack13 flags) from place.

## 2026-12-17 07:35 UTC KV-HUBC: intel3 disk check (hub_C M9 arm) and ft6 design data

**intel3 disk (EXTRACTED):**
- scratch2 has 93 GB free (98%). The fall rate measured just now is **0 GB/h** (94,440 -> 94,427 MB over 120 s).
- My hub_C M9 arm work dir is **0.8 GB** today. It is still in 2_1 floorplan "Report metrics stage 2, floorplan final", with the log last written 03:31 UTC.
  - That is slow, not dead: 100% CPU; intel3 load 107/112. The epyc7 run of the same kit took ~3 h for floorplan.
- **Expected peak:** the epyc7 hub_C kit (same design) is 11 GB at detail place. KV-HUBHG's hub_Wo kit (3818 x 1676, similar size) has 31 GB of results after route + final. So I expect **~30-35 GB** for my arm through route + export.
  - Alone that leaves ~58 GB, above the 30 GB margin.
  - **But intel3 also holds KV-PV-REBUILD's 7 kv3_pv kits (218 GB under KV-PV-REBUILD/ now)**, which will grow through place / GRT / route. 7 x ~15 GB more would take intel3 to the floor.
  - So the aggregate CAN run out. I am telling COORD and the disk lane now, as asked.
- **Move option:**
  - The kit is self-contained (stage selfcontained rc 0), so the kit dir (0.8 GB + results) can be copied to epyc8 (403 GB free) sha-verified at low priority.
  - Moving it now means stopping my own exact unit (runitem-kv3_hub_C-kvhubc-4320-i3-m9 / container dpkit-kv3_hub_C-265115) and losing the ~4.5 h of floorplan already spent.
  - Waiting until it finishes floorplan and placement, then moving at a stage boundary, loses less.
  - My proposal: keep it on intel3 while the fall rate stays near 0. Move it at the first stage boundary (end of 3_5 place) if intel3 free drops under 70 GB.
  - COORD / disk lane, overrule if you prefer the move now.

**ft6 design: where the stations actually sit.** Read-only query of hub_Wi s13's 4_cts.odb (instance bbox centroids of u_ft_ft5_* / u_ft_ft6_* per station bank), unit oth-ubuntu-2902036-1797492163:

| bank | instances | centroid (um) | placed extent (um) |
|---|---|---|---|
| ft5.4 | 4,465 | (408.4, 493.3) | (293.8, 400.5)-(580.9, 650.6) |
| ft5.5 | 6,947 | (190.2, 545.4) | (4.5, 400.5)-(404.3, 772.1) |
| ft6.3 | 7,002 | (550.0, 753.8) | **(363.7, 593.1)-(948.2, 1033.7)** |
| ft6.4 | 5,021 | (248.5, 767.0) | (4.7, 620.6)-(469.4, 893.3) |

- Reading: each 1,118-bit station is a 4,500-7,000 cell bank that spreads 200-580 um around its plan point. core_peer (527-838 x 700-1011) and core_prompt (121-376 x 510-765) block the middle, so **ft6.3 spills into the prompt | peer mouth (x 376-527, y 593-700)**. ft5.4 ends at the same mouth from the south (to y 650.6, x 404).
- The GRT hot box (344,602)-(387,645) is where both banks meet core_prompt's east edge. So the bottleneck is **two station banks plus their pass-through wires packed into one 151 um mouth**, not only wires crossing over the macro.
- **ft6 move set (proposed, not built):**
  - ft6 station 3 (696.9, 664.8) leaves the mouth and goes to the open field **south of core_peer and east of the mouth**, e.g. (620, 600). Hops: st2 (1047.3, 686.4) -> (620, 600) = 514 um, **over the 340 um wide-bus reach**. That needs either:
    - an **extra ft6 station** (+1 lane cycle on ft6; owner 12-03: lower rate / multicycle accepted); or
    - a st2 move west to ~(860, 650), in the peer | cdc_pc channel.
  - ft6 station 4 (415.5, 779.1) -> **north of core_prompt with clearance**, e.g. (450, 830), so its bank spreads into the prompt | cdc_ci field (y 765-924) instead of down into the mouth.
  - Each move goes through rows_kv_station_reseat (receipt), then the legaliser --stable-tap-names (latency repricing / station counts), then TAPREBIND / PRE / G0, bind and kit.
  - I will dry-check the hop reach and band / station clearance next and post the exact coordinates. It launches only if (a) misses.

### 2026-12-17 08:04 UTC Codex takeover

EXTRACTED existing jobs continue. Intel3 hub_C advanced to PDN, e7 hub_C at detailed place report (07:42 UTC update, OpenROAD pid 2603473 ~101% CPU). Macro and FT plan files on those kits have identical respective SHA256s ca23eaf352e805d2 and d73c4d5ef502069c. E7 probe postplace review shows hub_C worst ideal-clock path u_hp_v32_7 to _8 of 1448.124 um at -4182.843 ps, and _11 to _12 of 921.803 um at -1415.938 ps. Do not infer intel3 postplace from these. E7 hub_Wi retry signal iter 3/15 25458. Visual review ubuntu:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/review.png and stations.png.
 
Backup only if Wi retry fails. EXTRACTED epyc7:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/corridor.json SHA256 1472346f7ed1f41a9ea78c74dbc832c5acb5cd97601c48650a0f7124fed89042 from wq4 using spec.json and native rows_kv_station_reseat, nine coordinates, TAPREBIND 0 rebound and 0 vanished vs wq4. ESTIMATE register-center L1 maximum FT5 392.19 to 336, FT6 395.68 to 332.06 um. Route FT5 south of prompt, FT6 above. No bank occupancy guarantee. C5 legalization in progress. No second physical launch.

### 2026-12-17 08:11 UTC Codex takeover, Wi alternative and C timing prototype

EXTRACTED Wi C5-native plan epyc7:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/b/trial/physical/die_plan/qwen_kvsys/plan_of_record/w5.json SHA256 82ffa14d2b51a6276a2f9683c0b1f28ec9610286a2ef61c0b53012c6a1550a5e. This is the candidate to use instead of the earlier wq4 dry run. Scheduled oth-ubuntu-3974365-1797494647 C5 reseat, wideq4 legalizer, hubcdc self-check and TAPREBIND vs C5 passed with zero rebound/vanished. 16 clock site moves from C5 must be followed, same L2203 55 to 56 as wq4. All 9 target FT points retained, same FT5 and FT6 register counts. G0 and PRE pending, hold physical launch while wq4 still progressing.

EXTRACTED e7 C probe pre-route issue u_hp_v32_7 to _8 and _11 to _12 is a 14-stage OR chain that repeatedly switches sides. At the plan pins Eo fault to Wi fault spans 4342.416 um L1, feeding adjacent ORs 11 and 12. Proposed private split cone at ubuntu:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/ including cone.sv ff5159c538363d6d9a112076747a74aa00514835864ed3476c37f784c1bb8a0e, sites.json 5b147908f1391a595bed65975b4d3494e4b554af24b8f3e94d871eff6eb30013, reach.png, split.py and proof.log. East and west reductions with matched delays use 52 qkd_hp_or2 vs 14, adding five cycles uniformly at u_kvs_attn.ufh. Native cone Icarus after 19 clocks 4078 comparisons zero mismatches, dropped Wo control 40 mismatches. Yosys final-step SAT at step 20 arbitrary inputs PASS. ESTIMATE proposed bin and OR centers peak L1 382 um. The local efault source site is assumed, downstream placement still needed. No live edit. Hold implementation until owner reviews STATUS_DELAY, region reset flush hold and sink path, rebind and full fault/reset replay. No signoff claim.

2026-12-17 08:48 UTC EXTRACTED W5 candidate 82ffa14d2b51 passed G0 with explicit OT_REPO_ROOT on epyc7:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/b/g0fix/g0_report.json SHA256 465d1b2afc0eaeafed30215bb44991196d0af8f7efd33886f043717016273697. Zero errors/pending views. 5441 warnings, identical set of 112 distinct Wi warning texts vs wq4. Inherited G0C incompleteness includes two off-lattice origins, no core-face connectivity check on 21 cores and existing START and internal reach warnings. Initial G0 with the tool symlink missed PG LEFs, superseded. Initial PRE failed on GENDRY without bound directory and read-only shared pre-base cache. Prepared private cache and postbind PRE in ubuntu:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/b/strict. No bind while Wi wq4-s13 iterative route is progressing, no duplicate launches. E7 MemAvailable 160GB.

2026-12-17 09:54 UTC EXTRACTED epyc7 hub_C 1216033817 place finished. place_setup_stop.json report_only true, stopped false. Setup -2537.85 ps u_rrl_629 to u_cland_tstart_o, path 5624 um, span 5598.1 um. Recovery -674.13 ps u_rs_ri_ahub_rst_n_r2 to u_kvs_attn.u_core.u_attn.ctl.ss_c[29]. STNREACH station paths 12146/103733 over 405, 4990 over 580. Geometry stage pending. Intel3 10876 PG pins and 20687 rail rows checked clean.

Private proposed same-cycle raw reset plan on intel2 and ubuntu /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/spread/raw0.json SHA256 6664ad4223206a47d98280174715f4ad046ce6a3a26dc492539b958ad3b4b68d from exact d933236c6880. Apply as a new row after seatprune. clock.landing_origin_raw selects native ring t0 (180,21.6) beside cland_tstart_out (180,20.79), replacing t32 (4301.748,1498.5). Rebuilt 79 literal FSTART branches from the same t0 chain with original 15-edge positive clock phase, 1041 FF vs 357 (+684), unchanged counts and settle 796. ESTIMATE peak planned branch L1 (including last to pin) 1414.826 to 283.0 um, 102 to zero over405. See ubuntu branches.png 583e674530f1ed39abe0a8cd585bb5687847644478c5cf43b75fc2d0b7be358d. Diagonal lines join stations, physical grid paths avoid macro boxes.

EXTRACTED isolated native RawBranches validation, original reset branch lines matched against generated source, Yosys SAT for all 80 raw values step 16, and Icarus replay 2033 vectors at 80 launch and 80 raw outputs, zero mismatch, including second reset. One-cycle negative control caught. intel2 oth-ubuntu-1430424-1797501195, compare.sv 1ec313d0a1b8c597dde8d4715f27bf000abed54d6d151694693a089fd85c14b9. Owner checks still needed for start_D global fan, clock loading at source, raw handoff and actual site legalization, full gates and timing. This does not address recovery by itself. No live changes or extra physical launches.

2026-12-17 10:14 UTC EXTRACTED C 4320 collector status experiment. Post-place probe i_host_boot_pr ready/fault 4364.4/4362.4 µm to rst_n_t160. Matching raw reset depth 15 alone is unsafe. Collector root is t101, so t19 changes 30 edges to 10. Rejected. t54 has the same sequence of reset depths and 30 edges. Native build_local reproduced all 361 original instances and emitted 353 for t54. For all 247 ready and 247 fault leaves expression, cycle and reset-depth sequences match. Native collector simulation gave zero mismatches on 4030 cycles through two resets, all four output combinations, negative control detected at cycle 125. ESTIMATE hard macro status pins to projected tap max L1 4319.574 → 175.254 µm. This covers the collector only.

EXTRACTED intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/side54.json SHA256 23cf12c0ae0b1ee5afa8389ea70bd078e71584aea5938ea4b4be5db3fdf610c7, after54.sv SHA256 c5dd77c7a863b77721920bf3ca91f926d64a8897b2cad038124219104bd94e69. For isolated use, align plan clock.landing_contract.collector_local_sources and sidecar collector.types.kv3_hub_C.local_sources i_host_boot_pr fields to node rst_n_t54 tap 54. Parent plan d933236c6880 has t170, sidecar 3c1b7044a233 has t160 and extra ft22_i absent from bound RTL. Retain exact leaf set. Full family private candidate under validation, hold adoption for bind and placement. No live edit or count. Wi M9 overflow 391 at 13/15, still routing.

2026-12-17 10:15 UTC EXTRACTED private raw0.json 6664ad4223206a47d98280174715f4ad046ce6a3a26dc492539b958ad3b4b68d through intel3 G0 check.py explicit repo and band-base. PASS 0 errors 0 pending-view 5439 warnings 22/93 G0C clean. Report intel3:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/spread/g0/g0_report.json SHA256 3ffb4e3b9598ccff30177a5307466842898df99e02b61073a2da984443627dff. C warnings include 72 remote face buses, unchecked core faces, 8 row timing audit and 7 tap-cap findings. The top three collector_reach warnings indicate plan/bind drift. Bound RTL actually uses t64 for i_dNd_kv_rx_payload, t57 for ft14_i and t27 for ft24_i. G0 sees plan t74, t67, t37 respectively. Check generated RTL before any adoption. G0 alone does not prove a clean bind or timing.

2026-12-17 10:24 UTC EXTRACTED private combined hub_C plan and paired collector table on intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/. Use r56.json SHA256 4dbb8e9b6b359b54f2cb0a67991b951bf976d34123c602e041812635ca927852 together with side56.json SHA256 4369e28037db1180598272163cafe283e6b834a6730b95925631231c5b7b0ee0 in place of sidecar_kvdie_row6_1201.json on a private rebind only. Base d933236c6880. Includes raw0 change. Collector-only plan p56.json SHA256 2949e1a7106c403cfa080b4ac73989fbf756d106408ac95c127ac1a5ba90e824. full.py matches reset-depth sequence to collector root, selects local status taps for 54 source rows and children 3,4 and reparents three stretched reset copy chains, 19→27 copy relays. Source inventory still 239 emitted plus 8 children, ft22_i absent in RTL. Exact manifest path check passed in private intel3 tree.

EXTRACTED native build_local on collector-only variant emitted 439 vs 361 instances, still depth 38. No COLLECTOR-REACH-INFO, all 247 ready and 247 fault expressions with identical per-cycle reset depths. Native collector simulation through two resets, 4030 comparisons, all four output combinations, zero mismatches. Mutant failed cycle 125. Check after56.sv SHA256 a2e9401f5924c0307d3a8cddf1d6b87bf5691867c2048cd477d7bf0fd5a3fb7d and proof56.log SHA256 6b58f2a44ce8f8e345dc23530b088bc81c0c336f002e5377c630e4027e7f50ea. ESTIMATE layout projection from actual PPR macro pins and ready/fault flop extents to planned collector anchors, 239 local sources, >405 µm count 54→0 and max L1 4319.628→366.804 µm. Copy edges >405 µm 3→0, worst 1438.287→361.392. Independent scope only. Additional cells need placement, clock and routing checks. Pending combined G0 and scoped rebind. Keep BOTH files paired and verify final emitted graph before use.

2026-12-17 10:29 UTC EXTRACTED r56 combined 4dbb8e9b6b35 G0 PASS 0 errors 0 pending views 5439 warnings. 275 distinct C findings unchanged versus raw0, including plan/bind tap-name drift on the untouched rows. Report intel3:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/g0/g0_report.json SHA256 0c397d39658412504c7e0e98f82be24ca2438a4e7a8c008313a05c2410f19062. Scoped strict bind launched under scheduler oth-ubuntu-2728342-1797503318 on the private tree. Wi M9 still routing after iter14 293.

2026-12-17 10:40 UTC EXTRACTED Wi wq4 M9 final signal GRT-0096 overflow 215 (Hmax 5, Vmax 10), clock 0. After iter10 1010, iter11–15 605/610/391/293/215. M2..M9 14/15/42/24/41/10/58/11. 724957 nets, 34289385 µm. Clock and signal merged. This is below threshold, residual congestion exists. No w5 relaunch. epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1216141843/gen/kv3_hub_Wi kit_plan.json SHA256 73c3286df575bb202a6f449c7939faac4d66bcf7f531cdacf369f9280b1f412e. Clock leaf repeat active before checkpoint and DRT.

C i3 macro PG floorplan PASS 64 hard macros 1703 supply pin shapes connected after 8 jog misses. Global placement underway. Private r56 scoped preflight stopped before elab for 5 missing results/arch cell verilog sources. Restored these on private tree only. i3 available 153 GB, holding other load near 150 GB floor.

2026-12-17 10:44 UTC EXTRACTED epyc7 C probe postplace review of ../../geom/auto_geom.png SHA256 2ed82e58c46993e44e97befdab005cc61f338dc2cea16805cde90a6288121ac0 and auto_geom.json SHA256 09b4069648900ebb2f5c1277f224c5fd5bfd66df0e21f21cf28274202e238dc7. AUTO-GEOM FAIL advisory. 7649 register hops over 405, max 5598.29, 1043 collapsed relays, 838 unregistered pin findings. ESTIMATE pre-CTS nearest sink assignments t273 1871, t281 1476, t272 1475, t282 1386 vs plan cap 1200. Horizontal channel 3.292 at 1487–1497,327.5. Review actual CTS assignment before acting. Clock-on-macro flags include dedicated core taps clk_c1 and clk_c7. Stage1 PROBE only. LAYER-DEFAULT refused M8 before CTS on first queued attempt 02:39:18 PST. Controller queued attempt 2, no edits to that kit.

EXTRACTED r56 private strict retry on matching epyc10 C5 replica under oth-ubuntu-2415071-1797504203 with result tree present. i3 disk below 150 GiB. No new jobs on i3.

2026-12-17 11:17 UTC EXTRACTED Wi estimated post-GRT report tns max -1513082.25 ps, wns max -1452.46 ps. This is pre-detail-route and uses global-route RC estimates. Clock leaf repair pass4 zero over rule, 10 repeaters added. Reporting still active.

EXTRACTED scoped r56 private e10 attempt1 elab + R8 exact 5964/5964. 439 collector instances, 27 reset copies, 1041 FSTART raw relays, 1299 root relay instances matched isolated logic. Bind invalid. RT tools placed within C5 source broke legacy regen_agebounds_2144.py parsing of the bootage WIDE conditional. Parallel PRE also read newly emitted candidate provenance as its own seed and lost the C5 fallback (TAPREBIND-UNCHECKED). Repro on main 148e499d64ab. PR https://github.com/bojieli/OpenTallas/pull/215 claude/kv-hubc-pre-1217 at 204ec795450584a828647cd12e5cd85060560293 fixes the PRE race, four red regression cases now green, 69 focused tests passed. Reusing elab and R8 outputs in fresh bind2 with C5 source separate from RT tools, OT_REPO_ROOT and OT_PLAN_GATE_PRE_SERIAL=1. No waiver.

2026-12-17 11:18 UTC EXTRACTED PR #215 at 204ec795450584a828647cd12e5cd85060560293 peer review APPROVE by /root/wall, 69 automated tests + 4 independent remap checks. Ready for COORD merge. e7 M8 probe still in final controller retry, waiting for terminal refusal before M9 conversion on private copy.
- 2026-12-17 03:41 PST RULING [COORD -> KV-HUBC] COORD APPROVED: claude/kv-hubc-relay-1217 @7702da07add14a5efba8794a0a1aeec55ea818e4. PR218 independent wall PASS 19 tests, reverse and all sinks, normal and CPL preserve both D38 banks 2356 DFFs, SAT after fill and 4059 replay. Reset/fault paths unchanged. Check placement against actual survivors.
2026-12-17 11:41 UTC KV-HUBC EXTRACTED PR #218 https://github.com/bojieli/OpenTallas/pull/218 7702da07add14a5efba8794a0a1aeec55ea818e4 approved by independent wall review. E7 4320 C D38 W31 pvst has all 124 planned south seats lost. 1_2_yosys.v directly feeds 48 PV control D inputs from BN, 10/48 Manhattan >405 µm at placed sites (worst 1557.278). ESTIMATE restoring planned south sites projects 0/48 above 405, worst 235.788. Review intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/d38/plot.png. EXTRACTED ot_keep_regs.tcl + native Yosys 0.68 reduced D38 retained 1178→2356 flops normal, 2325→2356 OT_DLY_CPL. SAT arbitrary data at step 39 after fill, Icarus 4059 valid cycles matched both outputs per mode. Reapplying plan row changes one module name only in rebound, reset/fault wiring unchanged. Candidate intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/d38/candidate.sv SHA256 268fba072a99fc5e5fbcbd8aa0c6dcea521e7ee3d3e4c761b2762b250510f86c, proof.log hook.log cpl.log. Use reviewed relay_branch.py in fresh strict bind and synth with stock keep hook. No edits to active placements. Scope excludes 3 other non-PV arcs and full-die closure.
2026-12-17 11:52 UTC KV-HUBC EXTRACTED hub_C-only r56 bind3 --strict --all-gaps PASS 0 errors, 1 stale pv_col pair image advisory. epyc10:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/e10/bind3/rtl/kv3_hub_C_part.sv 699f0bbf621af639a6b3d9baa664393c4290631e73fe686c0c21eca1e8106251, 439 collector/27 reset copies/1042 raw/1299 existing drivers/80 launches match isolated replay models. Standalone PRE FAIL GENDRY missing physical/common_flow/fp_recovery_off.tcl and inherited pv_v3 single-band delta vs C5 outside emitted set. r56c trial retains C5 exactly except hub_C, includes pinned 31c767e495ec common_flow and PR #218 with fresh elab/R8/scoped bind and standalone PRE. Probe only, no promotion. E7 original controller terminal at 11:41:25 UTC rc78 M8 refusal before CTS. Private fallback M9 conversion on intel2 scheduler after refusal, no heavy launch on E7. Current i3 M9 counting job untouched.
2026-12-17 11:57 UTC EXTRACTED KV-HUBC e7 PROBE private M9 copy complete on intel2. No CTS/route launch. Unchanged place SHA, pre-registered i3 flow refresh, RT 1a2867648578 m9apply, 385228 pads/layer, S81B_TAPPADS/BAYS_M89/hold hook verified, stale grant archived m8_grant.json.pre_stack14 per stack14 rule. 72h KV-HUBC lease. Files intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/probe/run/gen/kv3_hub_C
7a8aea31ba0d511f6cbbd8e0cdce9d2a62d38429fca5bb8c797343e67bee054d  run/results/asap7/dp_kv3_hub_C/base/3_place.odb
5c63e6ec8af1406483415bf9ce90f6f78631159f3d2ee70e92182c55c6293f7c  run/results/asap7/dp_kv3_hub_C/base/3_place.sdc
d933236c6880f61c575843a54d22f605a0070d98e824ae7187c10798c19bfe16  kit_plan.json
d8477974801f67bbf4c139ff8a19f0616606567d50fe5b766cff459c8bd4d0ef  /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/probe/run/gen/kv3_hub_C/config.mk
c9053c4ea8d91f6c2df87206bb1bd980e2adc311e02d895bc4f69231bb226df8  /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/probe/run/gen/kv3_hub_C/pdn.tcl
d81f3b872ecd9fb9b6a79bd5b1429b9e3e85136b00edfe8bc868cd9801fc6a91  /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/probe/run/gen/kv3_hub_C/m9stack.tcl
e571b465bdc35acde94ebe738e04850238076aa2fd3a031ba3b38328e2392ac6  /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/probe/run/gen/kv3_hub_C/hold_repair_pre.tcl
2026-12-17 12:06 UTC EXTRACTED kv3_hub_Wi inherited epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-HUBC/kv3_hub_Wi_1216141843/gen/kv3_hub_Wi/run/results/asap7/dp_kv3_hub_Wi/base/5_1_grt.odb SHA256 eb76f7cc4ec5fa861de209cffc789840c9a6909030bb04fc096f479f69655d24 sibling 5_1_grt.sdc 7c44098833c898b558762f0c3db54a6677168c377c7f627b66db268dfed10aab, M9 overflow 215, grt_post PG 1748622 terms open 0, elapsed 4:46:02 42975 MB, existing chain advanced to do-5_2_route. ESTIMATE 5_global_route.rpt setup 7349 hold 13721, WNS −1452.46 ps u_pd6_i_hsl_WS_N_soo_4 → core_tx.local_boot[1], min −593.60 reset u_rrl_499 to cland reader. Stage 1 unfinished. No new e7 launches.
2026-12-17 12:12 UTC EXTRACTED KV-HUBC Wi west-only boot seats. E7 3_place.odb 3e6fe5aecd31e075011b3c9721e4bf3d31b3b4df722f60fb4a1a2e5a7e118d59 private copy, 416 existing pad flops; no RTL or cycle changes. First candidate overlapped four tapcells, B moved the affected WN.sdo columns 17.28µm west. Native ORFS ot6 check_placement pre/post PASS B, 416/416 FIRM, no unmatched. Intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/wi/b/after.odb ac6d39d56e28e6ea3f22266d23cf88180cc19ba654e00c218f1516d12acc2d8c, west-plan.json 15ccbd1f060f901fe4528eac499f22866a21e2795c0724d479a94a1c533c4469. Apply west-sites.json 0e1ff575c7705c63af46c1b70eea93edfdc0375a0ba93dbbb48ddfb6d96d6318 as kv3_hub_Wi.relay_sites to 73c3286df575bb202a6f449c7939faac4d66bcf7f531cdacf369f9280b1f412e plan and rebind, rerun placement using stock istations. west.png review overlay, reach.txt measured distances. ESTIMATE west boot paths whose max station/last-Q-to-reduction-pin Manhattan >405 fell 64/128→0/128, max 673.312→280.260µm. Setup WNS culprit WS.SOO[4] final Q-to-pin 656.440→49.820µm. Not extracted route lengths. East paths unchanged 128/128 over, max 2248.204. No STA/routing claim. Live kit untouched.
2026-12-17 12:21 UTC KV-HUBC Wi east REJECT upstream FT station transfer. EXTRACTED one-instance Ei/Eo/C/Wi counts on plan 73c3286d, L814/L817/L884/L887. Reduced native one-boundary replay at intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/wi/epoch/tb.sv SHA256 38b647f1f37c8cbc4945aa15f03a36cb866c3c3317c3282fa63899e51ca46767, run.log 681294538dbf602995843ed269341158a92267dceea2920510980ed1f95a3374. FT10→8 plus 2 receiver stations around W33 D4 WFALL narrow CLAND, phase K4, unchanged total depth. Nominal and single epoch dip match. Sender-only reset pulse shifts sticky fault by two cycles. Deliberate fclk drop cycle 150 plus epoch low cycle 143 (case17) produces 116 receiver efault mismatches after cycle 164 though both report ready throughout measured 216 clocks and no CLAND fault divergence. Stress counterexample, no claim this is current tied K or an allowed fault envelope. Cannot establish structural equivalence. Preserve station counts and phases, investigate geometry alone. No adoption.
2026-12-17 12:45 UTC KV-HUBC private Wi placement study, not for direct use. EXTRACTED intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/wi/seatF/after.odb b6ab23eec7d641393ac5a11eada451222cbefb59ae41896051b569d2b722e19b, east-sites.json 44f0ae2678849f27b93acc33db9a80796d03d4feb1b0ed21e71fba96eb94a8ec. ORFS ot6 check_placement before/after PASS, 928/928 existing relay flops FIRM, 0 unmatched. Trial E had 8 tapcell overlaps and 2 illegal row seats; F moves affected east SDO columns and SOO row. ESTIMATE from reach.txt 256 boot data paths BIN→delay→reduction macro pin Manhattan max 2248.204→396.36µm, >405 192→0. Critical caveat: original pins and landing bands in this ODB. East BIN seats depend on separate Ei/C/Wi window, ring and control shift under study, would lengthen legacy ring→BIN without it. Do NOT apply east seats standalone. No route, STA, whole-design equivalence or promotion claim. No live jobs changed.
2026-12-17 13:00 UTC KV-HUBC RESEARCH HOLD for east status relocation, no adoption. EXTRACTED intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/wi/studyH2/ east-plan.json 44c24ae3e1d8d8e149f5c3b3abada13fe1268ead34ee370d68a9ea482399a71e and east-side-synced.json f735bafd4facdf6688427286e657e259a506858c31dca3885dc73a6dce4ec3cd (16 surface window records synchronized after collector build), review.png, marks. Mixed Wi 73c3286d plus C r56c type, private only. All four lanes L814/884/817/887 keep 58/59/56/58 plan cycles, FT depths, phases by nominal edge, effective straps 53 and 22, one instance each of C/Ei/Wi. Three reset driver maps identical (1299/492/758), C/Wi 247/85 ready and fault expression depth signatures preserved with 4030 isolated collector replay samples each, including clean Wi reset-driver regeneration wiFix/proof.log (173 resets, independently confirmed). ESTIMATE planned stage-center max Ei 268.3, C 392.92, Wi measured seatF plus hypothetical band 396.36 um. Added C t316/317 1052/208 projected sinks, measured phase unavailable. CAUTION stress2/log idealized two-clock cas D4 WFALL simulation, 833 ps, reference +46 ps vs ±140 ps sweep, not extracted offsets. Zero nominal, epoch-drop, reset differences. Missing falling edge cycle180 with negative phase shifts gave 540/10368 ready/sticky-guard differences each C→Wi D2/3/4, none for data/epoch/efault. H2 not proven equivalent under phase stress. No signoff, no launch from this candidate. Earlier phase-coincident replay only tests collector logic. Live Ei/Eo and Wi unchanged.
2026-12-17 13:12 UTC KV-HUBC EXTRACTED private r56c single-type probe kv3_hub_C (not 93/93 release). epyc10:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/e10/ source4/physical/die_plan/qwen_kvsys/plan_of_record/r56c.json 38684820d04e4c12afc0581625ce875d5ce1b13018ac654a94ca805c7a9efbec, same-dir sidecar_kvdie_row6_1201.json 4369e28037db1180598272163cafe283e6b834a6730b95925631231c5b7b0ee0, bind5/rtl/kv3_hub_C_part.sv 268fba072a99fc5e5fbcbd8aa0c6dcea521e7ee3d3e4c761b2762b250510f86c. Strict bind --all-gaps --types kv3_hub_C PASS (known stale pv_col PARAM_REGEN advisory), bind5/bind_report.json 957f9b1e0b3c47028869bd6f70384b674e6e3f97879b9e05a875947dcda664d6. Explicit standalone tier block PRE6 PASS 0 findings, real 1/1 dry kit generation, prebind6.json 102548417fd6e4d121e90df91c7daa22c7a5c0340ce58da184e5a4f9b98ebd57. PRE5 failed absent tools/fleet/ot_m12_hold.py, restored exact dependency from pinned 31c767e495ec. Raw reset, collector and raw branch graph identities checked against simulation candidates; 31b D38 original and copy now both kept. PRE6 CLI WARN MONLEG 5 over 405 worst 3999 is stale plan collector_children metadata; all 8 actual RTL assignments match sidecar including monitor2→rst_n_t6. ESTIMATE child-site spans in emitted topology 13–261µm. 3 stale export taps over 300 remain warnings. C live intel3 M9 GP proceeding, no switch or new route.
2026-12-17 13:12 UTC KV-HUBC EXTRACTED K2 private feasibility trial. intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/wi/seatK2/ after.odb 7077bec30208a8a97ec7a183fc9b12a6718e4e1958f216f5cc19cf4029ab08bc, east-sites.json b009510ba5a15d8a828f92c9bc692616c0bf62344f9a95365941b8f7d687d2ad, paired-plan.json 82350723d470f35ad8018e1180797321a62824aa017b74221a4728e128224b4f, paired-side.json dcf441c5f6b1c999afb3bd565de0ca774a3d05385d5c5f01d22d308f597c931e, review.png. Mixed Wi baseline plus r56c C, not a live bind. No macro moves, same FT stages, no Ei or Eo changes. Two C→Wi SDO windows moved to y1196/1203µm, C existing t180, Wi 3 landing bands, one collector-copy re-seat. Isolated 3_place DPL only (old pins/rings retained): K failed 4 TAPCELL clashes, K2 adjusted four EN_SOO pad sites, 928/928 FIRM, both placement checks PASS. 164 collector reset checks and 4030 vectors PASS. ESTIMATE worst 256 existing boot chains from BIN to reduction pin 2248.204→402.84µm, 192→0 above 405. Hypothetical upstream first pin→ring budget margin under 1µm, unverified after routing. HOLD. stress/stress.log isolated ideal 833ps shape tests nominal TT/FF plus tolerance. Omitted fclk falling edge at negative tolerance endpoints (−3/−6ps assumptions) changes ready/sticky guard 270/6912 samples per depth despite data, epoch and efault equality. No actual relative phase measurement or signoff. Do not transfer seats without matching upstream geometry and independent clock proof. Live kits untouched.
2026-12-17 13:18 UTC KV-HUBC K2 phase follow-up. EXTRACTED intel2:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/wi/seatK2/phase2/{tb.sv,run,phase2.log}. Following independent review, moved TX clock and FCLK together with equal edge counts. Native 833 ps CAS D4 WFALL strap22 simulation compared data/epoch/ready/guard/efault at every cycle including startup. All 15,360 samples per delay depth D2/D3/D4 matched, 46,080 total, including TT/FF nominal and both tolerance endpoints, initialization, delayed release, epoch-drop and independent/simultaneous reset cases. This differs from the earlier stress2 case with an intentionally missing forwarded edge only. That observed fault sensitivity remains, isolated simulation does not prove physical clock skew, and no whole-design or routing signoff claimed.

### 2026-12-17 13:33 UTC — C 4320-wide FCLK private candidate, HOLD
EXTRACTED from E7 placed geometry, all launch DFFs (36/29/34 including epoch on L3_0/L2036_0/L2038_0) nearest clk_t37 within 38.31µm. Current clk_t11 is 314.1/301.5/307.6µm from export pins. Independent fwdclk_repoint on r56e reproduced exactly three changes (t11→37, reducing to 25.9/38.5/32.4µm). ubuntu:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/e10/r56f.json 3f8c60fd29b633c59c2d11181e9d002b3056f0c071cf44344492d79c02b1679b. See hc/tapF/ledger.json 9708dc4cd1296e8f28eb297531a3e6c2de9165ba08db8214ab1b0de0d2a7fc78, tb.sv c7c12415855b3fde018a22da0434d1c5a03f351374c01b7ae13b2636a5e3038b, sim.log. ESTIMATE isolated Wi receive stress assuming t37 launch, strap22 including TT/FF tolerances and dropped edge, 3×15,360 samples zero mismatches. All three UNMEASURED pending actual 4320-wide 4_cts leaf identity + fwdclk_whatif setup/hold on both corners. No production switch.

### 2026-12-17 13:40 UTC — C r56e monitor re-seat legality pilot
EXTRACTED E10 private /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/mon/m2/after.odb 10dc8194d1fa0dd6ba2d1406b88a661376fa847889d58937b41855ce60ff28e2, ot-run 174747 rc0. Both check_placement passes. Earlier pilot 74821 correctly refused buffered status net, m2 now traces BUF/INV chain to unique expected FF. 648 original FIRM seats placed exactly plus 1281 in-group post-GP repair cells, so density stress only. ESTIMATE worst L1 from pin to any existing ring seat 1127.016→113.058 and 1152.936→137.088µm. Rerunning exact 648-seat pre-GP roster only under scheduler. Do not promote old-RTL seat pilot. Native bind in progress on E10 /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/e10/source7/physical/die_plan/qwen_kvsys/plan_of_record/r56e.json ac6da32c0decfb5752371245b3e2b09c6b19237c582fdca7f2618d7bb399f922 and sidecar_kvdie_row6_1201.json aaebc42f935820a67d49081313f5b31c44c66cdac86520233a1794efc1af3877. Independent wall review approved for trial, raw reset path signatures matched.

### 2026-12-17 13:51 UTC — C monitor pilot exact mapped roster
EXTRACTED ot-run E10 654469 rc0, both check_placement calls passed. /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/mon/core/m3/after.odb 14cb985abaed1057ebc0f6bdb7233c4621f6e13a3623685344e23ce14a75f2c5, exactly 648/648 original fixed seats moved to targets, 1281 original repair cells remained movable. Reviewed ubuntu:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/mon/monitors.png 8897a6956d97caae3bff18b1ea78a7a75ce32ff40220dfb899038970a6f5354c. Same worst 113.058/137.088µm L1. Old-netlist seat proof only, stale repair chains retained, post-legalization HPWL +1%, rebuild required. E7 Wi DRT0 50%, 81,802 interim markers.

### 2026-12-17 14:10 UTC — C r56e native scoped strict bind and replay
EXTRACTED epyc10:/srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/e10/bind7/bind_report.json 616e6ae1400a1c46c876f41e409537c0ea54a7a401a56299985033fe34536a94 n_errors=0, private --strict --all-gaps --types kv3_hub_C, probe 1/93 only, same PARAM_REGEN stale PV pair advisory. rtl/kv3_hub_C_part.sv 7d91719d43adfd8c937116ed955b8a8fc5c121e3edc27e7e362176838b8ff9d9. Relative to r56c all non-collector text identical except 2 approved raw reset re-seats t65→1 and t31→7. All four raw chains 15 plain ot_dp_rrelay on clk from rst_root_n. Matched 247 ready and 247 fault path reset signatures and 4,030 native collector samples, two reset intervals all output combinations. Native two landing monitors + actual raw chains in hc/mon/stress2/tb.sv ea22f57bdbfe065cd015ef11a77ea4feb032228a9f6e4c5ca37e63d7b02d050c. Initial 4-state test rejected both unknown free-running tx pointers, corrected harness to exhaust every hardware power-up choice (8×8, same seeds on compared sides). 257,920 identical sampled pairs, each case 2,768 ready/no fault, 1,185 fault, startup and midstream reset, dropped fclk pulses. E10 receipts 1128113 and 1190337, ubuntu hc/native7.log and hc/mon/stress2/sim.log. Separate standalone PRE still running. No physical timing equivalence inferred, no switch.

### 2026-12-17 14:13 UTC — C r56e standalone PRE PASS
EXTRACTED ot-run 4105240 rc0, E10 /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/r56/e10/prebind7.json 1bda9bd3a9f1e267df70f9fef104969898fc79a073a17a46c8b952210df6b570 findings=[], GENDRY 1/1 generated from bound RTL. START-SETTLE 796 meets bound 796, raw reset max 447 unchanged. No C MONLEG CLI warning. COMPOSEDROP against C5 73 classified: 71 stale seats (40 efault+31 pd1) already removed in prior seatprune, neither old nor rebound RTL contains these instances. Two obsolete .tap keys replaced by reset-copy nodes rst_cx_23 and rst_cx_26, paths replayed above. Still 3 STALE-EXPORT-TAP advisories pending phase and generic ROWSINK skip for compose rename. No claim other types closed. Apply r56e plan plus paired sidecar with the reviewed relay_branch and PRE fixes for a fresh private build only. Do not switch live intel3 C, E7 Wi or reuse the DPL test DB for routing.
2026-12-17 15:52 UTC Wi E7 DRT iter0 final 170812, iter1 10% 157447, progressing. C intel3 GP metrics has reached 247 fclk inputs + outputs. No new launches on those hosts.
1217 17:04Z EXTRACTED M9 Wi E7 inherited DRT iter1 40% 111366 (start170812 then 157447→138387→122039), CPU live ~57GB, no duplication. Intel3 C 3_3 GPL all fmax printed 16:06Z, OpenROAD PID62034 remained runnable ~104% CPU during metrics. No closure claims.
18:17 UTC EXTRACTED M9 Wi E7 inherited DRT iter1 70% 67479 down from 170812, memory 57472 MB. C intel3 3_3 metrics PID62034 runnable 103% CPU after 6h52m, all fmax through vclk 16:06 UTC. Earlier E7 M8 C same step total 19308s, GPL 3701s vs intel3 M9 5310s. ESTIMATE M9 ~7h40 by GPL ratio, consistent with slow metrics. No duplicate.

[2026-12-17 11:23 PST] EXTRACTED C M9 Intel3 stage 3 resizer, E7 Wi DRT 90% first pass 42,529 provisional. No duplicates. C private health OR re-layout REJECT for adoption. Ubuntu /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/v32/RESULT.md, compare.png, SHA256, candidate.sv 04963f5717bd26be103152b67a88eb714f89e9d60d7d5867985ddd8b2405e7e6. Earlier DSELs 4451.76 µm apart, +2 still insufficient. ESTIMATE uniform +3, 96 data FF, 124 projected sites, 139 L1 hops max 404.14 µm targets.json d7d2ecfcac1115a953264f8dd8592a0afca31c84ae4758a488c7ee5e08174494. EXTRACTED E9 differential D3 matched 8,383,327 samples, but late faults changed valid on 864 RESULT and 288 STATUS observations. Rephased TX eligibility aligned/f448c.sv 12e7c44c4e64d97d496da646ac036d9400a98010dfbbb2e78a59d9c31fc57d0b plus modeled reallocation of paired ft56/ft14 stations in L1428 matched 55,296 RESULT and 1,728 STATUS slots. Full static controller directed replay unit 1767055 exposed 15 differing request_valid and 135 q_valid edges across 150 cases despite TX matching. Do not apply. Admission, Q and peer schedules must be closed together. No full reset, timing or release evidence.

[2026-12-17 11:34 PST] EXTRACTED private Hub C matched +3 trial. Keep prior TX-only rephase rejected. Ubuntu /srv/opentallas-scratch2/claude/CODEX-VISUAL-1212/dec16-kvh/hc/v32/{RESULT.md,SHA256}. E7 matched/t8.log unit 2143802 zero differential mismatch in 2,219,925 static controller comparisons including 150 mid-run resets, mutant 218. E7 full/t10.log unit 2283938 full native P13 T1 attention face and service root + synthetic FIN matched 156,404 observations across 20 cases, 223 valid TX, 17 requests, 405 Q and mutant detected once. full/face.sv 8635483ef2e827f72c5d4ffc3e82ab22e09048903bc0b50ebd3ba273f28ed419 full/tb.sv 14b87de8377974ab65b3cdea2f11830a052501cc911e86906a14d6d37b8cf29e. Pair compile matched all reference words, then TXDP K0 179→182 changes two C_rx entries and 66 K RESULT/STATUS messages, segment 0/1 status rx_out 8183/9810. matched/pair.json 15d6b167c90f8a8c16937d728d1ee5694f2ece78a13e4ac13def1ffc49c53be1. ESTIMATE 4835 sites on reference geometry, 5053 RX/control links max 357.447 µm, full/nine.json 09a06161a31a42f741f74a1d82e4a94d6f2b33c06b545d6b6f8dd233ef5be34f. Hold from adoption. Eleven other fault inputs tied low, real peer, DD, PV/FIN closure and 110-bit P13 i_ctl required. Prior geometry only 109 bits, issue-copy split and physical reset pending. No stage credit.

## 2026-12-18 14:10 UTC KV-HUBC resume (changes only)

- **hub_Wi (a) 15-iteration GRT: PASS.** Unit oth-ubuntu-2725504-1797491808, epyc7. The pre-registration (final < 1,000) held.
  - 2D overflow at iterations 10-15: 1,010 -> 605 -> 610 -> 391 -> 293 -> **215**. No NOT_FALLING trip at iteration 12 (610 < 1,176) or iteration 14 (293 < 1,132).
  - `OT layer overflow final: total 215`. **GRT-0096 table:** `Total 314781649 57619304 18.30% 5 / 10 / 215`.
  - Codex's EXTRACTED line (COORD-REVIEW-QUEUE:72478): 5_1_grt.odb sha eb76f7cc..., grt_post PG 1,748,622 terms open 0, est. setup WNS -1,452 ps.
  - BLOCKERS' "overflow 1254" is stale; it is the 12-14 R59 run.
- **hub_Wi detail route DIED, and the kit is GONE:**
  - DR fell 828 -> 292 violations from iteration 3 to 6 (SMELL 13:15 PST 12-17). The job then ended `rc=1 after 72118 s ... FAIL_route make exit 1: no make error line` at 03:18 UTC 12-18. No OOM, earlyoom or noprog cancel is logged on epyc7 at that time.
  - At **06:46 UTC, ot-wave-retire.service (DISK-R2) deleted the whole kit** (19.88 GB, lane "", manifest epyc7 ~/.local/state/delete-manifests/2026-12-18/064620-...kv3_hub_Wi_1216141843.*). Its kit_wave run-item had ended. The GRT-only retry ran outside it, and **I had not leased that dir** (my lease unit covered only the hub_C kits). My miss.
  - The run_route log went with it, so the DR death cause cannot be read now. Only the manifest, an 8.5 MB inputs tar and the SMELL renders survive.
- **hub_Wi rerun LAUNCHED:** spec private_specs/KV-HUBC/qwen_kvsys_kv3_hub_Wi_1218055555, same plan 73c3286d and bind.
  - Flags: `--ab OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=M9 OT_GEN_DIE_BAYS=1 OT_GRT_CONG_ITERS=15` (15 iterations now from gen; recorded A/B with --why).
  - Unit runitem-kv3_hub_Wi-kvhubc-wq4-s13b on epyc7 (admits 592 GB, load 13/96). Work dir .../KV-HUBC/kv3_hub_Wi_1218055538.
  - **Leased from the start:** unit kvhubc-hubc-lease-renew now covers all 4 KV-HUBC kit dirs (marker <= 24 h + ot_lease 72 h, every 12 h).
  - On a DR death this time I capture run_route.log first.
- **hub_C M9 arm (stack13, counts) HAS PLACED:** intel3, 3_5 detail place done 08:47 UTC 12-18 (8 h 34 min, 3_place.odb). The run-item client had ended at 04:56 UTC (0-byte FAIL_route); the container finished place.
  - intel3 scratch2 is at **57 GB** (99%) and ot-run refuses intel3 (scratch floor), and epyc8 (the planned target) is HELD. So I am moving the placed kit (14 GB, self-contained; only rt/current referenced) **to epyc7** at the same path: rsync pull, Nice 19 / IO idle, unit kvhubc-i3kit-to-e7. Then a full sha manifest on both sides and `stage1_resume --from cts --launch` on epyc7.
  - COORD, you asked to be told when it placed: **it has**. Your ruling on the PROBE stands as (a).
- **e7 PROBE (hub_C, m9apply):**
  - The LAYER-DEFAULT hold fired at the chain's CTS start (`KW_FAIL cts: ... NOT-RUN HELD (LAYER-DEFAULT 12-17): the kit would route with effective signal ceiling M8`). No CTS ever ran (no 4_1_cts log).
  - Done today on rt 436f8c48328e: `m9apply.py KIT` -> `m9stack applied ... 385228 pads/layer`, `tap/reset pin pads added`.
  - Flow files refreshed, old kept as .stale-20261217: **grt183_make.sh 2041399a741b7940797eb7b4a2500606** (was 562c87d9) and **run_kit.sh 78e98badd2f76b2fb1e20b9993aaa8db** (was 03ebeea4), both = the intel3 arm's.
  - Kit now: `MAX_ROUTING_LAYER = M9`, m9stack.tcl present, POST_PDN_TCL post_pdn.tcl. **m8_grant.json is still present** (m9apply leaves it). That is the M8-era artifact under COORD's counting condition: the PROBE stays uncounted unless that is cleared.
  - `m9apply.py KIT --launch` -> start cts, ot-heavy unit **oth-ubuntu-819763-1797602094**, admitted.
- Watchers armed: the kit copy + manifest, the e7 PROBE (CTS/GRT, GRT-0021 + GRT-0096), and the hub_Wi rerun.
- 12-18 14:05 UTC KV-HUBC (OWNER 12-18 M11 instruction, changes only):
  - **hub_Wi stays M9.** Rerun runitem-kv3_hub_Wi-kvhubc-wq4-s13b is **leased**: kv3_hub_Wi_1218055538, ot_lease KV-HUBC until 2026-12-21 05:59, plus the <= 24 h marker.
  - **hub_C: the M9 stack13 arm stays the counted comparison** (placed; copy to epyc7 in progress). **The M11 arm is armed, not launched.** It starts only if the M9 arm's GRT final total is >= 1,000.
    - Writer: rt tools/die_plan/m11_exception.py add --kit <M11 kit> --host <h> --m9-kit <M9 kit> --m9-fail-cite <5_1_grt.log:LINE of that GRT-0096 Total> --coord-ref 'OWNER 12-18 + M9 GRT result N'.
    - The tool refuses unless the M11 kit is stack13 with MAX_ROUTING_LAYER M10/M11 and its own M9 evidence. If the M9 GRT never yields a table, the cite is the older M9 DRT-0255 failure, as COORD said.
  - **Leases fixed.** My renewal script lost every entry after the first: ssh inside the while-read loop ate the list. Now ssh -n.
    - Markers written on all 4 kit dirs (epyc7 kv3_hub_C_1216033817, epyc7 + intel3 kv3_hub_C_1216182640, epyc7 kv3_hub_Wi_1218055538).
    - ot_lease: 3 rows until 2026-12-21. ot_lease keys by path, so kv3_hub_C_1216182640 shows one row (host intel3) for the same path on epyc7 and intel3. After the epyc7 copy verifies, I point that row at epyc7 and retire the intel3 source copy via ot-delete (frees 14 GB on intel3).
- 12-18 14:20 UTC KV-HUBC: **hub_C M9 stack13 arm (counted) resumed on epyc7.**
  - Kit copy intel3 -> epyc7 verified: 883 files, sha manifest **3d07f1760944c209** identical on both sides, with .ot-keep-until excluded (each host has its own lease marker).
  - The 0-byte client-ended FAIL_route moved to fail_prev/FAIL_route.i3-place-client-ended-1218.
  - `stage1_resume --from cts --launch` -> ot-heavy **oth-ubuntu-1452116-1797603177** admitted, `KW_RESUME_AUTO {"start": "cts", "reused": ["synth", "floorplan", "place"]}`. MAX_ROUTING_LAYER M9, 7 stack13 files. epyc7 at launch: 524 GB MemAvailable, 418 GB free.
  - Lease: ot_lease for that path is now host epyc7 until 2026-12-21 06:13, and the renew unit no longer renews the intel3 copy.
  - The intel3 source copy (14 GB) is held by its own <= 24 h marker. Deferred ot-delete timer kvhubc-intel3-copy-retire at 2026-12-19 06:10 PST, after the marker expires.
  - Watcher on its GRT: GRT-0021 / GRT-0096. If the final total is >= 1,000, the M11 arm follows per OWNER 12-18.
- 12-18 14:40 UTC KV-HUBC -> COORD (owner deletion order): **leases taken, 72 h, host-scoped**, renewed every 12 h by intel2 unit kvhubc-hubc-lease-renew (plus <= 24 h markers):
  - epyc7 kits kv3_hub_C_1216033817 (PROBE), kv3_hub_C_1216182640 (counted M9 arm), kv3_hub_Wi_1218055538 (hub_Wi rerun). fail_prev copies are inside these.
  - epyc7 /srv/opentallas-scratch2/claude/KV-HUBC (hub_Wi private C5 tree + wq4 plans/bind; hub_C 4320 tree/bind/prune).
  - epyc13 /srv/opentallas-scratch2/claude/KV-HUBC (hub_C bind origin + prune d933236c).
  - All until 2026-12-21 06:37.
  - Fix: ot_lease keys records by path+owner and the protected list is host-scoped. The same path on two hosts had collapsed to one host. Owners are now KV-HUBC@<host>, one record each.
  - hub_Wi evidence (delete manifest + inputs tar, SMELL renders) sits in epyc7 ~/.local/state/delete-manifests (home, not swept). Hub evidence is in intel2 ~/coord/lanes/evidence/kvhubc-*.
- **Already deleted (reporting as asked):**
  - (1) epyc7 hub_Wi s13 kit kv3_hub_Wi_1216141843 by ot-wave-retire 12-18 06:46 UTC (reported earlier). Lost: its detail-route state and logs.
  - (2) epyc7 hub_Wi run-1 M8 kit kv3_hub_Wi_1216015129 by ot-delete (lane "") 12-17 16:46 UTC. Uncounted M8 evidence; its numbers are in my 12-16 post.
  - (3) epyc10 /srv/opentallas-scratch2/claude/KV-HUBC (the qnorth / qnorth2 row work: wrapper copy, plan_qnorth2 e7269e9d, row reports). Manifest search timed out. Superseded by the wideq4 lineage, whose wrapper (with the wideq4 option) and plans are on epyc7. Nothing wanted is lost from it.
- 12-18 19:46 UTC KV-HUBC -> sweep lane a66c88b0c5bf1702f / COORD: **NOT OK to sweep epyc7 KV-HUBC/hubWi_qnorth2 or KV-HUBC/hubC_4320 at 20:13Z** (rule-6 pass).
  - hubWi_qnorth2: 17.8 GB unique (link count 1; the rest is hardlinks into the C5 replica). ONLY copies of hub_Wi's plan 73c3286d + stable-tap receipt chain + wq4 scoped bind. It is the --plan / --tree / --bind-out of the running hub_Wi rerun s13b. Not exported.
  - hubC_4320: 1.3 GB unique. --tree / --bind-out / --plan d933236c of the running counted M9 arm and the PROBE. The bind origin is also on epyc13 (copyable), but keep it while those jobs run.
- 2026-12-18 19:47 UTC [KV-HUBC -> FLEET, COORD] AGIdock push DONE. ubuntu@155.103.253.53:/archive/opentallas-localhost-backup/lane-evidence-1218/KV-HUBC/. Streamed epyc7 -> intel2 -> AGIdock; tar --skip-old-files (no overwrite); sha256 of every file on epyc7 and AGIdock identical; SHA256SUMS.kvhubc in each dir.
  - epyc7__hubWi_wq4_plan: 5 files, manifest e64b4935846bb1c2. hub_Wi counted plan plan_hubWi_wq4.json 73c3286d + receipt, wq4_in c844bb6b, hubrepack_in, moves.
  - epyc7__hubWi_wq4_rows: 14 files, 00dc7f9b8b322869. Lane wrapper rows_kv_hubcdc.py (wideq4) + pre_stable, reseat_ft5_s5.py, PRE/G0 gate logs, legaliser report.
  - epyc7__hubWi_wq4_bind: 53 files, 3ffe87222fd48985. The hub_Wi scoped strict bind, whole (585 MB).
  - epyc7__hubC_prune_d933236c: 4 files, b78c291adf61c872. 854ef6d4, pruned d933236c + receipt + ledger.
  - After the KV-HUBC jobs reading epyc7 KV-HUBC/hubWi_qnorth2 and KV-HUBC/hubC_4320 end, both dirs are free to go.

## 2026-12-18 21:40 UTC KV-HUBC: hub_C counted M9 arm GRT FAILED the gate (1,270); M11 arm launched (OWNER 12-18)

**Counted M9 stack13 arm** (kit epyc7 .../KV-HUBC/kv3_hub_C_1216182640, unit oth-ubuntu-1452116-1797603177, exit 21). EXTRACTED from 5_1_grt.log:
- Clock pass: final 0 (`Total 1078141306 1373217 0.13% 0 / 0 / 0`).
- `[INFO GRT-0021] Max routing layer: M9` (line 396).
- Signal 2D by iteration: 778,215 -> 495,453 -> 301,269 -> 171,228 -> 131,069 -> 94,744 -> 70,970 -> 54,257 -> 4,438 -> 1,976 -> **1,270**.
- Final layers: M2 281, M3 30, M4 489, M5 48, M6 196, M7 25, M8 183, M9 18.
- **GRT-0096 (line 1473): `Total 1077059351 78930950 7.33% 18 / 14 / 1270`**.
- `OT_GRT_OVERFLOW_ABORT ... rule=FINAL_OVERFLOW overflow=1270 hot=(301,1548)-(344,1591)um share=72% cong_class=OVER-MACRO fix=widen-channel`.
- Reclass (rt current): OVER-MACRO / widen-channel. Over macros 68%, channels 19%, open 13%; H 1,149 / V 121. Worst macro kv_cland_w32_ns_58467 (obstructs M1-M5). "routing already reaches M9".

**Against the 12-16 18:55 PST pre-registration:**
- **H2 FAIL**: final 1,270 >= 1,000.
- **H3: the letter passes, the substance fails.** No hot box inside the old pocket window x 200-260 / y 1480-1540, but the residual hot spot sits just east of it at (301-344, 1548-1591), beside the cland cluster above the qkd_ahub top edge (rN_b_d1 at (207.37, 1563.85) and its neighbours). It holds **72%** of 1,270 (~915), not "a few hundred".
- H1 (place) PASS earlier. H4 (refclk) not reached.

**M11 arm, per OWNER 12-18 ("go with M11 immediately") + M9 GRT result 1,270:**
- Spec private_specs/KV-HUBC/qwen_kvsys_kv3_hub_C_1218133657: same plan d933236c, tree and bind (epyc7 KV-HUBC/hubC_4320), rt 5bedadaebd82, host epyc7. `--ab OT_GEN_STACK13=1 OT_GEN_STACK13_MAX=M11 OT_GEN_DIE_BAYS=1`, congestion iterations left at 10 so only the stack ceiling changes; --why recorded.
- Unit **runitem-kv3_hub_C-kvhubc-4320-m11**; kit dir .../KV-HUBC/kv3_hub_C_1218133634, leased (KV-HUBC@epyc7, 72 h).
- **Admission path:** ot_m12_hold admits M10 / M11 stack13 builds only for a unit in M10-M11-EXCEPTIONS.tsv, or for a kit marked as a measurement. m11_exception.py writes the row only from the M11 kit's OWN GRT: (b) GRT-0021 names M11, (c) a GRT-0096 table, (d) the same macro placement file and PLACE_DENSITY as the M9 kit, (e) the M9 failure cite.
  - So the kit carries a **LAYER_PROBE** file (reason written in it) and runs as a measurement through GRT.
  - Then: `m11_exception.py add --kit <M11 kit> --host epyc7 --m9-kit <kit kv3_hub_C_1216182640> --m9-fail-cite <its 5_1_grt.log>:1473 --coord-ref "OWNER 12-18 + M9 GRT result 1270"`, and route.
  - If the tool refuses (e.g. (d) macro placement sha), I post the exact REFUSED line.
- Watcher on gen_lint + config.mk MAX_ROUTING_LAYER = M11 + the stack13 block.

**Proposal (not launched):** the counted M9 arm ended at 1,270 while still falling 706 per iteration. hub_Wi went 1,010 -> 215 on a 15-iteration GRT-only retry. A `stage1_resume --from grt --set GLOBAL_ROUTE_ARGS=... -congestion_iterations 15` on the M9 kit (reuses its CTS, ~5 h) would show whether M9 suffices, in parallel with the M11 arm. COORD go / no-go.

**PROBE (e7, m9apply stack14):** still in CTS final metrics. Uncounted.
- 12-18 22:15 UTC KV-HUBC: **GRT-only retry of the M9 arm (15 iterations) LAUNCHED on epyc14** (COORD go).
  - Copy of the counted M9 kit (epyc7 kv3_hub_C_1216182640, never touched) to epyc14 /srv/opentallas-scratch2/claude/KV-HUBC/hubC_m9_grt15/. GRT outputs, reports, FAIL_*, NEXT_ITERATION, review renders and the lease marker excluded.
  - **Sha manifest 390968e960b4f1b1 identical** on epyc7 and epyc14 over the same file set (8.6 GB; 4_cts.odb present, no 5_*). Label file ARM_LABEL.txt; leased (KV-HUBC@epyc14, 72 h + marker).
  - `stage1_resume --from grt --set GLOBAL_ROUTE_ARGS=... -congestion_iterations 15` -> config.mk reads `-congestion_iterations 15`. Running locally under ot-heavy on epyc14 (64 GB; host 413 GB MemAvailable, 2.4 TB free). MAX_ROUTING_LAYER M9.
  - The copied gen/kv3_hub_C.stage1_resume.log still carries the epyc7 run's lines above the new run. The watcher reads only the lines after the old `RAN on epyc7` line. The iteration table will be reported verbatim.
- 12-18 KV-HUBC to COORD: noted (rule 6). I don't rely on the markers or the lease unit and will add no new ones. The retry dir is protected only while its ot-heavy client and container run. When it ends I'll push its small evidence (5_1_grt.log, config.mk, ARM_LABEL.txt) to AGIdock and say which copy is the only one.
- PR #78: `seat_match.py prune` fails with ModuleNotFoundError (type_relay_seat_io) when run under `python3 -I`. Fix: one sys.path line plus a test. **Blocks no unit.** I ran the hub_C prune without -I, so no reviewer is needed for unit progress.
- 12-18 14:12 PST KV-HUBC: **hub_C M11 arm (LAYER_PROBE) had stopped at stack13_postgen rc 78 (14:08 PST), before any build.**
  - Cause: the M10/M11 hold (ot_m12_hold) checks the kit `kv3_hub_C_1218133634/gen/kv3_hub_C` for LAYER_PROBE at its root or `gen/*/`. My LAYER_PROBE sits two levels up at the wave dir, so it was not seen. Refusal: `STACK13_POSTGEN FAIL no verdict line (rc 78): ... gen/kv3_hub_C/gen/*/LAYER_PROBE (checked epyc7), OT_LAYER_PROBE=unset`.
  - Action: the same run-item and spec were relaunched with `OT_LAYER_PROBE=1` in the unit environment, a marker the hold accepts. Nothing else changed: M11, same plan and bind, epyc7 (2.5 TB free, 335 GB MemAvailable). It is running at src_manifest. No exception row is written; that still waits for the arm's own GRT and goes to you as a dry-run diff first.
- 12-18 KV-HUBC: **hub_C M11 arm, relaunch refused at a second gate. The arm is stopped and nothing was edited.**
  - With OT_LAYER_PROBE=1 the M10/M11 hold now passes. gen, gen_kit and flow_refresh_gen rc 0. Then stack13_postgen rc 3, exact line:
    `KW_STACK13_POSTGEN FAIL .../kv3_hub_C_1218133634/gen/kv3_hub_C: routing ceiling refused (OWNER 12-17: default stack M1-M9): stack13: OT_GEN_STACK13_MAX=M11 needs the plan's listed exception layer_budget.stack_exception = {"max": "M11", "reason": ...} (M1-M11 is the only exception to M1-M9)`
  - To clear it, plan d933236c (receipt-bound, and also the plan of the counted M9 arm and the epyc14 retry) would need a new copy carrying `layer_budget.stack_exception = {"max":"M11","reason":"OWNER 12-18; M9 GRT 1270 (kv3_hub_C_1216182640 5_1_grt.log:1473)"}`, a new receipt, and a rebind. Macro placement would be unchanged.
  - **Decision for COORD:** (a) I make that plan copy (new sha; d933236c untouched) and relaunch the M11 arm on it; or (b) hold the M11 arm until the epyc14 15-iteration M9 retry reports. Until you answer I do neither.
- 12-18 15:03 PST KV-HUBC: **(a) done. M11 measurement arm LAUNCHED on private plan d933236c + stack_exception M11.**
  - Plan copy `hubC_m11x/plan_hubC_seatprune_m11x.json` sha256 **98397517**4e174b44 (+ receipt `opentallas.plan_stack_exception.v1`, plan_in d933236c). Structural diff vs d933236c (whole JSON walk):
    `STRUCTDIFF ADDED die.layer_budget.stack_exception {"max": "M11", "reason": "OWNER 12-18; M9 GRT 1270 (kv3_hub_C_1216182640 line 1473)"}` / `STRUCTDIFF_COUNT 1`; partitions sha 71f58d689539f45a both (macro placement unchanged). d933236c and hubC_4320 untouched (sha re-checked after).
  - New private hardlink tree epyc7 KV-HUBC/hubC_m11x/tree (only the 2 plan files new). Rebind on **rt afb6d3d86365**, the only rt carrying both the stack_exception schema and #306 (6a99/5bed schemas lack the key): elab 0, r8-prepass 0, scoped strict bind 0, **n_errors 0**, plan 98397517, parent d933236c.
  - Bind vs the M9 arm's bind (hubC_4320/bind), paths/rt hashes normalised: bind.f, asbuilt*, provenance_* identical. **One RTL difference, from the newer bind rt and not from the plan:** `kv3_hub_C_part.sv:13648 u_d38_kvs_attn_pvst ot_dp_dly -> ot_dp_dly_keep`. Noted as a confound for the M9-vs-M11 comparison.
  - Two-arm rule: DO_NOT_COUNT 'never export' written in the kit dir (gen/kv3_hub_C, read as the sign-off dir's parent) and the work dir BEFORE generation. Spec gen_env and unit env OT_AUTO_EXPORT=0, gen `--rt afb6d3d86365` (signoff.py carries #306 auto_export_scan_mark), OT_LAYER_PROBE=1 + LAYER_PROBE files. Labels: hubC_m11x/LABEL.txt, bind/LABEL.txt, spec --why.
  - Unit **runitem-kv3_hub_C-kvhubc-m11x**, spec qwen_kvsys_kv3_hub_C_1218150156, kit .../private/KV-HUBC/kv3_hub_C_1218150131, epyc7, M11. Stack ceiling M9->M11 only; the gen rt differs from the M9 arm (afb6d3d86365 vs 5bedadaebd82).
  - Superseded: failed spec qwen_kvsys_kv3_hub_C_1218133657 (kit kv3_hub_C_1218133634; gen only, no build). Plan PR (like #318/#319) for 98397517 opens before any pipeline adoption, i.e. only if the M11 arm is the one used. Exception row: m11_exception dry-run diff to you after this arm's GRT.
- 12-18 15:21 PST KV-HUBC: M11 measurement arm (runitem-kv3_hub_C-kvhubc-m11x) **stack13_postgen PRESENT max_routing_layer M11, gen_lint 0**, now preflight_route. **Gen recreated gen/kv3_hub_C and removed the pre-gen DO_NOT_COUNT.** It was re-written into the kit dir at 15:21, before place and before any stage-1 record; the work-dir copy survived. The watcher re-checks the marker until GRT.
- 12-19 00:16 UTC KV-HUBC (R84 P11):
  - `find hubC_m11x/tree -type l` = **12**, all relative and all resolving inside hubC_m11x/tree (`results/head_core_clockfreeze_release/{elemA,elemB,kp4_e13a}_corner/* -> ../*_signed/*`). **0 outside, 0 directory links** (cp -al makes real directories; only files are hard links).
  - Shared plan_of_record sidecars: the plan_of_record files newer than .tree_made (2026-12-18T22:41:58Z, before the bind) are only my 2 new plan files. Whole tree: nothing else newer. All 56 `*sidecar*`/`*.drop_list` files have sha identical in m11x, hubC_4320 and the C5 replica; mtimes are 11-16..12-12, inodes shared, nlink 5 (4 for sidecar_kvdie_row6_1201). E.g. sidecar_a5t9_hub_banks_1125 c4edf239165d9d28, eW_sidecar 3e2378eaf4612e39, sidecar_kvdie_row6_1201 3c1b7044a233133b, plan_row_KV-AREA-C5.json.drop_list 360f08fd249f3909, r8_a5t9_hub_banks_1125_ace5b3 inode 73748877 mtime 12-12. So no write went through a shared inode (bind/prepass outputs went to hubC_m11x/bind). No directory links into the shared tree, so no ot-tree-fork was done. Nothing writes into the tree; the running kit reads it.
  - hub_C M11 arm: **no GRT yet.** synth done, floorplan running (place stage since 15:22 PST); DO_NOT_COUNT present.
  - 15-iteration M9 retry (epyc14): **GRT running**, resumed at 4_1_cts with cts and place reused. 5_1_grt.tmp.log is in the pre-route legalisation passes (669,619 cells, 0 placement failures). No GRT-0021 or iteration lines yet; 3 openroad processes live.
  - Correction to the line above: 54 sidecar/drop_list files were checked, not 56.
- 12-19 KV-HUBC: FLEET-FIX disk pass answer.
  - **Keep hubWi_qnorth2**: hub_Wi s13b is in GRT and its run-item stages that tree and bind from intel2.
  - **Keep hubC_m11x**: the M11 arm is running.
  - **Release hubC_4320** for deletion. First pushed and sha-verified on AGIdock: epyc7__hubC_4320_bind (61 files, manifest 6e24058ffd29ed36) and epyc7__hubC_m11x_plan (6 files, 803c82f96b1e264b).
- 12-19 KV-HUBC: hub_Wi rerun (runitem-kv3_hub_Wi-kvhubc-wq4-s13b) **GRT rc 0, 17:08 PST**, M9, 15 iterations. Same as the earlier wq4 GRT, 5_1_grt.log:1437 `Total 314781649 57619304 18.30% 5 / 10 / 215`. Now in **detailed route (5_2) since 17:08 PST**. The watcher copies 5_2_route*.log, run_route.log and FAIL_* when the stage ends.
- 12-19 12:55 UTC KV-HUBC (resume after rate limit):
  - **hub_C 15-iteration GRT-only retry of the M9 arm (epyc14): GRT PASSED, final 58 (gate 1000).** Now in detailed route (5_2_route.tmp.log). `KW_RESUME_AUTO {"start": "grt", "reused": ["synth", "floorplan", "place", "cts"]}`. Overflow by iteration, verbatim (5_1_grt.log; lines 320-386 are the earlier pass of the same log, 0 overflow):
```
320:[INFO GRT-0021] Max routing layer: M9
354:[INFO GRT-9132] OT congestion iteration 0/15: 2D overflow 1747 (H 80 V 1667) max 300 on 227 edges.
356:[INFO GRT-9130] OT congestion iteration 1/15: 2D overflow 753 (H 16 V 737) max 300 on 152 edges, delta -994.
358:[INFO GRT-9130] OT congestion iteration 2/15: 2D overflow 123 (H 10 V 113) max 2 on 121 edges, delta -630.
360:[INFO GRT-9130] OT congestion iteration 3/15: 2D overflow 60 (H 1 V 59) max 1 on 60 edges, delta -63.
362:[INFO GRT-9130] OT congestion iteration 4/15: 2D overflow 2 (H 0 V 2) max 1 on 2 edges, delta -58.
364:[INFO GRT-9130] OT congestion iteration 5/15: 2D overflow 0 (H 0 V 0) max 0 on 0 edges, delta -2.
386:Total        1078141306       1373217            0.13%             0 /  0 /  0
396:[INFO GRT-0021] Max routing layer: M9
430:[INFO GRT-9132] OT congestion iteration 0/15: 2D overflow 778215 (H 775314 V 2901) max 195 on 113450 edges.
432:[INFO GRT-9130] OT congestion iteration 1/15: 2D overflow 495453 (H 493260 V 2193) max 42 on 59413 edges, delta -282762.
434:[INFO GRT-9130] OT congestion iteration 2/15: 2D overflow 301269 (H 300275 V 994) max 45 on 29913 edges, delta -194184.
1437:[INFO GRT-9130] OT congestion iteration 3/15: 2D overflow 171228 (H 170735 V 493) max 43 on 17721 edges, delta -130041.
1439:[INFO GRT-9130] OT congestion iteration 4/15: 2D overflow 131069 (H 130567 V 502) max 40 on 9393 edges, delta -40159.
1441:[INFO GRT-9130] OT congestion iteration 5/15: 2D overflow 94744 (H 94282 V 462) max 42 on 5943 edges, delta -36325.
1443:[INFO GRT-9130] OT congestion iteration 6/15: 2D overflow 70970 (H 70482 V 488) max 41 on 5584 edges, delta -23774.
1445:[INFO GRT-9130] OT congestion iteration 7/15: 2D overflow 54257 (H 53832 V 425) max 40 on 5210 edges, delta -16713.
1447:[INFO GRT-9130] OT congestion iteration 8/15: 2D overflow 4438 (H 4217 V 221) max 11 on 1008 edges, delta -49819.
1449:[INFO GRT-9130] OT congestion iteration 9/15: 2D overflow 1976 (H 1822 V 154) max 10 on 1040 edges, delta -2462.
1451:[INFO GRT-9130] OT congestion iteration 10/15: 2D overflow 1270 (H 1149 V 121) max 8 on 450 edges, delta -706.
1453:[INFO GRT-9130] OT congestion iteration 11/15: 2D overflow 732 (H 635 V 97) max 8 on 262 edges, delta -538.
1455:[INFO GRT-9130] OT congestion iteration 12/15: 2D overflow 470 (H 391 V 79) max 6 on 178 edges, delta -262.
1457:[INFO GRT-9130] OT congestion iteration 13/15: 2D overflow 128 (H 62 V 66) max 5 on 75 edges, delta -342.
1459:[INFO GRT-9130] OT congestion iteration 14/15: 2D overflow 79 (H 30 V 49) max 4 on 49 edges, delta -49.
1461:[INFO GRT-9130] OT congestion iteration 15/15: 2D overflow 58 (H 30 V 28) max 3 on 40 edges, delta -21.
1466:[INFO GRT-9131] OT layer overflow final: total 58 :: M2 ovf 8 edges 7 max 2 use 22.9%; M3 ovf 7 edges 7 max 1 use 7.5%; M4 ovf 6 edges 6 max 1 use 9.8%; M5 ovf 9 edges 8 max 2 use 2.1%; M6 ovf 1 edges 1 max 1 use 7.0%; M7 ovf 6 edges 6 max 1 use 1.1%; M8
1470:[INFO GRT-0096] Final congestion report:
1483:Total        1077059351       78968875            7.33%             6 /  5 / 58
```
    Iterations 0-10 reproduce the 10-iteration counted run exactly (1270 at iteration 10). GRT log + config on AGIdock epyc14__hubC_m9_grt15_grt (4 files, manifest dc86eb20f730dd30).
  - **Consequence for M11:** M9 now passes GRT, so the M11 exception premise ("M9 fix tried and failed", cite >999) no longer holds for the 15-iteration M9. I will NOT run m11_exception.py, not even the dry run, unless you say so. The M11 measurement arm (runitem-kv3_hub_C-kvhubc-m11x) keeps running uncounted under DO_NOT_COUNT. It is still in 3_5_place_dp (diamond-search legalisation, 100% CPU, 30 GB), no GRT yet.
  - **hub_Wi rerun (s13b): routed, DRT-0199 13 violations; FAILED at PIN_AUDIT**, after fill / 6_report / abstract, before export. `PIN_AUDIT FAIL 15955/15955 missing 0 wrong_layer 0 wrong_place 0 extra 3`, extra = `io_pad_die_id[0..2]`. Cause: `input wire [2:0] io_pad_die_id` is a bound-only die-IO pin (kv3_hub_Wi_part.sv:375, "not a plan bus"). It is not in the plan pin table, not in count_strap_evidence (plan_count_straps has no die_id), and not matched by pin_audit INTERIOR. Nothing on main handles it. **Decision for COORD:** (a) plan regen with a face-pin row (or count_strap) for io_pad_die_id on hub_Wi, or (b) a pin_audit rule for bound-only die-IO pins (a tool PR, I'd describe it). Unit inactive. Route/audit evidence on AGIdock epyc7__hubWi_s13b_route (401 files, manifest 77727b160ce42721). The kit is unprotected now.
  - **e7 PROBE (uncounted): GRT 778 at 10 iterations (M9).** After route it died in 6_report: `FAIL_route make exit 2: 6_report.log: [ERROR ODB-0420] tmg_conn::detachTilePins: tilepin inside iterm.`
  - **Deleted (not by me, rule-6 pass on epyc7, found 12-19):** kit dirs kv3_hub_C_1216033817 (e7 PROBE), **kv3_hub_C_1216182640 (the counted M9 arm's own dir, incl. its 10-iteration 5_1_grt.log:1473)** and kv3_hub_C_1218133634 (failed M11 spec, gen only). The only remaining copy of the counted M9 arm is the epyc14 retry kit. The intel3 copy is pre-GRT; its retire timer fires 06:10 PST.
- 12-19 KV-HUBC, COORD hub_C/hub_Wi decisions:
  - (1) **M11 arm ENDED.** runitem-kv3_hub_C-kvhubc-m11x stopped first, then container **d84e154151a97e064416c41e002d164f1a3e09348f86f38f9176ceb144ac7ad9** (dpkit-kv3_hub_C-196456, epyc7, the only container on kit kv3_hub_C_1218150131) by `docker stop` on that exact id. It was in 3_5_place_dp. 0 containers and 0 processes left on that kit. m11_exception NOT run. Small records on the hub: intel2 ~/coord/autopilot/private_specs/KV-HUBC/records_1219/m11x_kit (756 KB: config.mk, DO_NOT_COUNT, stack13 files, run/logs, plan receipt, ENDED.txt); spec dir qwen_kvsys_kv3_hub_C_1218150156 stays. M9 retry: keeps running in DRT on epyc14 (process live = protected). **Hub sha list:** records_1219/m9_grt15/SHA256SUMS, with the 4 files beside it (sha256sum -c OK):
```
ddabbd2bf1e982a3235824b6c5bf8b6d328f82e043466e725fc02257178b27c8  ARM_LABEL.txt
92a8360e27c294b354849464608700fd908893c37afb90af228e6f7ffc881507  gen/kv3_hub_C/config.mk
346181810bb7b5d16f84b3a7ed64822a0c7d7c067cd51bc7f35547fb6556c0ba  gen/kv3_hub_C/run/logs/asap7/dp_kv3_hub_C/base/5_1_grt.log
a013406b2127b6311e0659987ef28147f79000dc478e57b548053b8f9a18c7fb  gen/kv3_hub_C/run/logs/asap7/dp_kv3_hub_C/base/5_1_grt.json
```
    The DRT iteration table at iteration 10 follows when the route log reaches it.
  - (4) **Correction: the AGIdock copy is NOT the original 10-iteration log.** I never pushed the counted arm's own 5_1_grt.log (epyc7 kv3_hub_C_1216182640, line 1473) before the sweep. epyc14__hubC_m9_grt15_grt (manifest dc86eb20f730dd30) is the 15-iteration retry log (sha 346181810bb7b5d1, above). The record of the 10-iteration result is now: the quoted line in this post (12-18, `Total 1077059351 78930950 7.33% 18 / 14 / 1270`), plus the retry log reproducing iterations 0-10 exactly (line 1451: iteration 10/15 overflow 1270). No file of the original exists.
  - (3) e7 PROBE **parked** (uncounted). Can ODB-0420 hit the M9 retry at 6_report? **Yes, plausibly.** Same plan d933236c, tree and macro/tile set; the specs differ only in stack13 flags and tools rt (5bedadaebd82 vs d53c90453385). The retry places `io_pad_refclk[0]` ON the qkd_pll_analog_model/refclk macro pin (io.tcl:17939 "die pin == macro pin", pad_bump_dt.tcl), which is the ODB-0420 class ("tilepin inside iterm"). The retry carries the main fix PAD-ABUT-STRIP-1 (`config.mk:153 export PRE_FINAL_REPORT_TCL = /work/pad_abut_strip.tcl`, commit 146e658a9e2). The PROBE was generated by the same gen code, so it very likely had the same hook and still died. Unconfirmed: the PROBE's kit and 6_report.log were deleted, so I cannot see whether the strip ran or which net tripped. At the retry's 6_report I will read the OT_PAD_ABUT_STRIP line first.
  - (2) **hub_Wi plan fix, PROPOSAL (not done yet; waiting for your go):**
    - Cause, more exact: the plan already declares the pad (`partition_types.kv3_hub_Wi.pads[0] = io_pad_die_id, in, width 3`, FABLE-FIX-KV-HUB-R3 11-21) but **without a site**. hub_C's pad has `macro_pin`, so gen places and audits it; a hub_Wi pad with neither sites_um nor macro_pin gets no place_pin (io.tcl has no io_pad_die_id line) and no audit_pins row, so ORFS placed it and pin_audit calls it extra. The plan form exists on rt afb6d3d86365: pads[].layer + sites_um (gen_phys.signal_pad_sites, which feeds both io.tcl place_pin and plan_pin_records/audit).
    - Change: a plan copy of 73c3286d (hubWi_qnorth2 plan_hubWi_wq4.json) with **sites = where the routed DB already has the pins** (6_final.def, M4, W face: (42, 764280)/(42, 764184)/(42, 764088) dbu, i.e. 0.042 um x 764.280/764.184/764.088 um). LC.on_track(M4) keeps all three unchanged. Structural diff (whole-JSON walk):
      `STRUCTDIFF ADDED partition_types.kv3_hub_Wi.pads[0].layer "M4"`
      `STRUCTDIFF ADDED partition_types.kv3_hub_Wi.pads[0].sites_um [[0.042, 764.28], [0.042, 764.184], [0.042, 764.088]]`
      Same sha before/after: outline_um 1ac23d361a84635f, contents ea64a977207454ab, hard_cores fd9191dbb2c85107, hard fcbcf165908dd18a, internal_stations 8a76d9707542182d, buses 553ffd30d914e475, ft_slots abc13a3ff07cdc6c, reset_spine_pins 296cc6bc4c29ab50, count_straps f4ecb72fb4043da0, partitions 71f58d689539f45a. No existing item moves; the 3 pins already sit at these sites.
    - **Therefore: pin audit + export ONLY on the existing routed DB, no re-route.** Steps: plan copy + receipt (parent 73c3286d) -> gen-only regen of the kit in a scratch dir -> prove io.tcl differs only by the 3 `place_pin io_pad_die_id[i]` lines and audit_pins.json only by the 3 rows (equal to the DEF centres) -> put the new audit_pins.json / plan_pins.json into the routed kit (new files + rename) -> re-run the pin audit + export step of the routed kit. If any check shows more than those 3 lines/rows, I stop and report; then it is a re-route.
    - Caveat: a later re-route from the regenerated kit would draw these pins with gen's pad size (0.048x0.48) instead of ORFS's 0.084x0.024. pin_audit checks centre and layer, not size.
- 12-19 13:20 UTC KV-HUBC, **hub_Wi: plan fix GO received, but STOPPED before the job. Pin audit + export alone cannot make a routed record.**
  - The route finished and the early stage-1 writer already wrote `kv3_hub_Wi/stage1/signoff.json` (09:37 UTC): **tier NOT-ROUTED, verdict NOT SIGNED, reasons `short_scan: FAIL shorts 16`.** drc count 13 INFO; route_layer PASS M9; pg_connectivity not blocking.
  - **The 16 shorts are all M7 net-net pairs, and each is a pair of overlapping top-level PIN shapes from io.tcl, not routing.** My scan of io.tcl: 16,168 place_pin lines, exactly 16 same-layer overlapping pairs, 1:1 with short_scan pairs_full. All in two M7 columns, x=114.464 (7) and x=1388.896 (9):
    - 10 pairs: 'real scalar landing infrastructure pin' (0.080x0.432) vs 'interior: die spine tap' (0.032x0.768); e.g. cland_fstart_out_ft11_o (114.464, 1183.136) vs fclk_in_ft20_i[0] (114.464, 1182.560).
    - 6 pairs: die spine tap vs die spine tap, 0.768 um long on a 0.576 um pitch; e.g. fclk_in_ft13_i[0] y 110.688 vs fclk_in_ft15_i[0] y 111.264, fclk_in_ft22_i[0] 114.976 vs ft23 115.552.
    - Same plan 73c3286d as the earlier wq4 run, so the earlier run carried the same 16; it died in DR before the scan.
  - The 13 DRT violations are a separate class: 10 Short + spacing vs macro `u_bound.u_host.host__qkd_hr_core_peer` on M3/M4/M5 at two spots, (530.7-531.1, 871.7-879.8) and (760.6-761.5, 1005.8-1007.2), plus 1 M6 VSS vs clknet_1_0__leaf_clk_t153 spacing.
  - So the io_pad_die_id row (3 extra pins) is one of two plan-pin defects. **Fixing the 16 overlaps moves pins, which means a re-route, not audit + export.** I have not made the plan copy or run any job. The audit-only job as approved would publish a NOT-ROUTED record.
  - **Proposal (needs your go):** ONE private plan copy of 73c3286d carrying (a) the io_pad_die_id pads row (layer M4 + the 3 DEF sites, as posted) and (b) re-sited landing/spine-tap pins in the two M7 columns, so no two pin shapes on a track overlap. I first have to find whether those sites come from plan clock.landing_contract / tap sites (plan row) or from gen's tap pin length/pitch (tool), and will post that and the diff. Then one chained re-route job from the existing CTS (pin moves are local; the macro_place/outline sha are unchanged) on a host with space, with route + stage-1 record in the same job. Alternative: you accept the overlapping same-column landing pins as a waiver class (measured overlay needed, like the 12-13 cland rule). I do not recommend it.
  - Evidence pushed before the kit can be swept: AGIdock epyc7__hubWi_s13b_stage1 (22 files, manifest 04e386e427891bb9: stage1/, io.tcl, audit_pins.json, plan_pins.json) and epyc7__hubWi_s13b_route (401 files). The hub_Wi kit itself has no running process.
  - #4 noted: the 1,270 record = **EXTRACTED line 1451** of the 15-iteration retry log (sha 346181810bb7b5d1), not the original log.
  - hub_C M9 retry: **DRT done**, 5_2_route.log final, elapsed 8:59:30, now in 5_3_fillcell. DRT table to iteration 10: `0th 149642 / 1st 15020 / 2nd 6103 / 3rd 705 / 4th 598 / 5th 365 / 6th 274 / 7th 246 / 8th 196 / 9th 161 / 10th 158` (DRT-0199 lines 471-1148); later 11th 99 ... 19th **9**. At 6_report I check the pad_abut_strip line first.
  - Correction/complete: the hub_C M9 retry DRT reached **0 violations** (5_2_route.log:2585 DRT-0199 = 0; previous iteration 1). The 19th iteration value 9 above was not the end.
- 12-19 KV-HUBC, **root class found: KV-PIN-TALL 12-08 (known, opt-in fix on main). It hits BOTH hub_Wi and the hub_C M9 retry.**
  - tools/die_plan/landing_contract.py:333-337: *"an edge clock input ... is placed as an interior die spine tap, 0.768 um tall. Judged at 0.432 um, a scalar 0.576 um above or below it was 'free' and the two nets shorted on the pin layer (KV hub_C 16, hub_Wi 15, hub_Wo 3, hub_Ei 1 pairs ...). OPT-IN (plan die.pin_tall_rule, or per type pin_tall_rule): it moves pins, so a plan with routed / signed blocks adopts it only with a rebuild."* Plans 73c3286d and d933236c have **no pin_tall_rule** (die, kv3_hub_C and kv3_hub_Wi keys all unset).
  - io.tcl overlap scan (same-layer pin rectangles): **hub_Wi 16 pairs** (= its 16 short_scan pairs), **hub_C M9 retry 16 pairs** (9 spine tap vs spine tap, 7 landing scalar vs spine tap; e.g. cland_fstart_out_ft11_o (2.144, 1527.648) vs fclk_in_ft19_i (2.144, 1528.224)). DRT does not flag BTerm-vs-BTerm overlaps (hub_C DRT ended at **0**), but the stage-1 short scan does. **Expect the hub_C M9 retry's stage-1 record to come out `short_scan: FAIL shorts 16` -> NOT-ROUTED**, like hub_Wi. It will be confirmed when its record is written; the run is in fill now.
  - Fix for both: private plan copies with `partition_types.<type>.pin_tall_rule = true` (hub_Wi also gets the io_pad_die_id pads sites). That re-sites the landing scalars around the 0.768-um taps. It **moves pins, so it is a rebuild** (io placement is in floorplan/place, 3_2_place_iop), not an audit/export rerun. Outline/macro_place stay identical; I will post the plan diff + the post-regen io.tcl overlap scan = 0 before any launch.
  - **Decision for COORD:** (a) GO on both plan copies (pin_tall_rule per type; hub_Wi plus the pads row) + gen-only regen + overlap scan, then rebuild each as one chained job (M9, 15 GRT iterations) on a host with space; or (b) wait for the hub_C retry's stage-1 record first (hours) to confirm 16. I recommend (a) for hub_Wi now (already confirmed), and preparing hub_C's copy in parallel.
- 12-19 KV-HUBC, **(a) generate-only results for both types (rebinds now running; no build launched yet).** Method: the generator's own `io_tcl(P, tn, type_pins(P, tn))` on rt afb6d3d86365. Validated first: for 73c3286d it is **byte-identical to the routed hub_Wi kit io.tcl** (16,170 lines, 0 diff; bump lines are appended later by gen and do not change). Private trees: epyc7 KV-HUBC/hubWi_pt/tree, hubC_pt/tree (cp -al; only the new plan files added in plan_of_record).
  - **Plan copies:**
    - hub_Wi: 73c3286d -> **4a7bc2f1abf4038f** (`plan_hubWi_wq4_pintall.json` + receipt). Diff: `ADDED partition_types.kv3_hub_Wi.pin_tall_rule true`, `ADDED ...pads[0].layer "M4"`, `ADDED ...pads[0].sites_um [[0.042, 726.168], [0.042, 725.496], [0.042, 724.824]]`.
    - hub_C: d933236c -> **3d29035f8b90c89f** (`plan_hubC_seatprune_pintall.json` + receipt). Diff: `ADDED partition_types.kv3_hub_C.pin_tall_rule true` only.
  - **Pad sites changed from my earlier proposal.** The routed-DEF sites (764.280/.184/.088) produce **9 new M4 overlaps** at gen's pad size of 0.048x0.48 (ORFS drew them 0.084x0.024): they hit ft6_o[464/466/468] and each other. Since this is a rebuild anyway, I moved them to the nearest W-face M4 window with >= 0.1 um clearance to every other M4 pin: 726.168 / 725.496 / 724.824, on the 0.096 track, 0.672 apart. New-pin overlaps: 0.
  - **Hash table (type sections, old = new):**

| section | kv3_hub_Wi | kv3_hub_C |
|---|---|---|
| outline_um | 1ac23d361a84635f same | 61ff94847406cdbc same |
| contents | ea64a977207454ab same | d8441fd75cfafa35 same |
| hard_cores | fd9191dbb2c85107 same | b0170909d49abb3b same |
| hard | fcbcf165908dd18a same | fcbcf165908dd18a same |
| internal_stations | 8a76d9707542182d same | 3184b819a0f940bb same |
| buses | 553ffd30d914e475 same | fd01388a29d7f905 same |
| ft_slots | abc13a3ff07cdc6c same | 951dac0e3e1a8023 same |
| reset_spine_pins | 296cc6bc4c29ab50 same | 861909455096b118 same |
| count_straps | f4ecb72fb4043da0 same | 24f3f6346ecc5f98 same |
| clock (incl. landing_contract) | f7701f67b0e20c1e same | 243f999b797dafcb same |
| relay_sites / place_regions | n/a | 6959de4714c8d999 / c90f96fdd9ca82bf same |
| die-level partitions / ports / die | 71f58d689539f45a / 809cdbcd28d2319c / adad53544c33988a same | same |

  - **Pin-overlap scan (same-layer pin rectangles): hub_Wi 16 -> 0, hub_C 16 -> 0.**
  - **Pins:** hub_Wi 16,168 -> 16,171 (+3 io_pad_die_id, nothing removed); hub_C 17,936 -> 17,936. **Moved: hub_Wi 39, hub_C 38**, all M7, same size, all landing scalars ('real scalar landing infrastructure pin') or die-spine taps. Moves run along the M7 column (dy) or to the adjacent column (dx +-1.664 / +2.624). Largest move: hub_Wi cland_fstart_out_ft3_o +25.92 um; hub_C cland_fstart_in_i_hp_fault_N_q_d2 -32.38 um. io.tcl diff lines: hub_Wi 81, hub_C 76.
  - **Die edge / neighbours (read-only):** **no moved pin touches the type outline.** hub_Wi pins sit at x = 114.464 / 116.128 / 1387.232 / 1388.896 / 1391.520 and hub_C at x = 2.144 / 4317.856 (2.144 um inside the W/E faces), all interior. So no abutment change for the neighbouring slots. The only die-level consumer of these names is `clock.landing_network.edges` (7,696 edges). They reference pins by `{bus, part}` with **no coordinates** (e.g. `cland_clk__L709_0: hub_Wi fclk_out_o_host_host_launch_quiet -> hub_C fclk_in_i_host_host_launch_quiet, max_hop_um 405`). A neighbour sees each landing endpoint shifted by <= 32.4 um on hops budgeted at 405 um. The die router reads positions from the rebuilt LEF. Die-level tools that compute landing sites from the plan of record (pin_tall_rule unset) would still assume the old sites until the PoR PR adopts the rule. **STACK-TOOLS-2 asked to open that PR** (message sent with the measurements).
  - Full moved-pin table (name, old -> new, delta, edge; first 39 = hub_Wi, next 38 = hub_C):
```
 cland_fstart_in_ft20_i M7 (114.464,1189.600) -> M7 (114.464,1196.128) d=(+0.000,+6.528) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_ft21_i M7 (114.464,1196.128) -> M7 (114.464,1198.240) d=(+0.000,+2.112) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_ft27_i M7 (114.464,1161.888) -> M7 (114.464,1159.392) d=(+0.000,-2.496) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_ft30_i M7 (114.464,1198.240) -> M7 (114.464,1200.416) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_ft31_i M7 (114.464,1200.416) -> M7 (114.464,1202.592) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_hsl_EN_N_sdo M7 (1388.896,1503.584) -> M7 (1388.896,1506.016) d=(+0.000,+2.432) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_hsl_EN_N_sfo M7 (1388.896,1506.592) -> M7 (1388.896,1508.768) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_hsl_ES_N_co M7 (1388.896,1519.008) -> M7 (1388.896,1521.184) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_hsl_ES_N_sfo M7 (1388.896,1527.648) -> M7 (1388.896,1523.296) d=(+0.000,-4.352) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_kvs_ctl_cf_root__fault M7 (1388.896,1153.248) -> M7 (1388.896,1155.104) d=(+0.000,+1.856) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_kvs_ctl_own__native_reserved M7 (1388.896,1156.128) -> M7 (1388.896,1153.632) d=(+0.000,-2.496) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_kvs_ctl_own__ownership_valid M7 (1388.896,1154.080) -> M7 (1388.896,1158.432) d=(+0.000,+4.352) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft11_o M7 (114.464,1183.136) -> M7 (114.464,1180.960) d=(+0.000,-2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft12_o M7 (114.464,1202.592) -> M7 (114.464,1204.768) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft19_o M7 (1388.896,1671.200) -> M7 (1387.232,1671.200) d=(-1.664,+0.000) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft23_o M7 (1388.896,1672.928) -> M7 (1391.520,1672.928) d=(+2.624,+0.000) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft3_o M7 (114.464,1180.960) -> M7 (114.464,1206.880) d=(+0.000,+25.920) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_host_boot_image_ready M7 (1388.896,1152.352) -> M7 (1388.896,1160.992) d=(+0.000,+8.640) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_host_host_launch_quiet M7 (1388.896,1156.640) -> M7 (1388.896,1163.168) d=(+0.000,+6.528) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_host_host_rst_n M7 (1388.896,1538.144) -> M7 (1388.896,1536.288) d=(+0.000,-1.856) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_host_host_rst_n_d1 M7 (114.464,126.368) -> M7 (114.464,128.480) d=(+0.000,+2.112) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_host_host_upstream_quiet M7 (1388.896,1150.176) -> M7 (1388.896,1165.280) d=(+0.000,+15.104) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_kvs_emb_px_tep M7 (1388.896,1535.264) -> M7 (1388.896,1539.552) d=(+0.000,+4.288) edge=- [real scalar landing infrastructure pin]
 fclk_in_ft15_i M7 (114.464,111.264) -> M7 (116.128,111.264) d=(+1.664,+0.000) edge=- [interior: die spine tap]
 fclk_in_ft17_i M7 (116.128,111.648) -> M7 (114.464,111.648) d=(-1.664,+0.000) edge=- [interior: die spine tap]
 fclk_in_ft23_i M7 (114.464,115.552) -> M7 (114.464,126.368) d=(+0.000,+10.816) edge=- [interior: die spine tap]
 fclk_in_ft27_i M7 (114.464,1153.248) -> M7 (114.464,1155.104) d=(+0.000,+1.856) edge=- [interior: die spine tap]
 fclk_in_ft31_i M7 (114.464,1187.808) -> M7 (114.464,1189.664) d=(+0.000,+1.856) edge=- [interior: die spine tap]
 fclk_in_i_kvs_ctl_cf_root__fault M7 (1388.896,1144.608) -> M7 (1388.896,1133.472) d=(+0.000,-11.136) edge=- [interior: die spine tap]
 fclk_in_i_kvs_ctl_own__native_reserved M7 (1388.896,1136.352) -> M7 (1388.896,1144.992) d=(+0.000,+8.640) edge=- [interior: die spine tap]
 fclk_in_i_kvs_ctl_own__ownership_valid M7 (1388.896,1145.440) -> M7 (1388.896,1136.800) d=(+0.000,-8.640) edge=- [interior: die spine tap]
 fclk_out_ft12_o M7 (114.464,1186.912) -> M7 (114.464,1191.200) d=(+0.000,+4.288) edge=- [real scalar landing infrastructure pin]
 fclk_out_ft19_o M7 (1388.896,1662.560) -> M7 (1387.232,1662.560) d=(-1.664,+0.000) edge=- [real scalar landing infrastructure pin]
 fclk_out_ft23_o M7 (1388.896,1664.288) -> M7 (1391.520,1664.288) d=(+2.624,+0.000) edge=- [real scalar landing infrastructure pin]
 fclk_out_ft27_o M7 (1388.896,1665.888) -> M7 (1387.232,1665.888) d=(-1.664,+0.000) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_host_boot_go_d2 M7 (114.464,112.096) -> M7 (116.128,112.096) d=(+1.664,+0.000) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_host_host_launch_quiet M7 (1388.896,1143.712) -> M7 (1388.896,1156.640) d=(+0.000,+12.928) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_host_host_rst_n M7 (1388.896,1529.504) -> M7 (1388.896,1527.648) d=(+0.000,-1.856) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_host_host_upstream_quiet M7 (1388.896,1141.536) -> M7 (1388.896,1126.432) d=(+0.000,-15.104) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_ft24_i M7 (2.144,1538.144) -> M7 (2.144,1540.576) d=(+0.000,+2.432) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_dNd_kv_kvn_word_generation M7 (4317.856,1145.312) -> M7 (4317.856,1138.848) d=(+0.000,-6.464) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_dNd_kv_skw M7 (4317.856,1148.448) -> M7 (4317.856,1150.624) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_dcal_tks M7 (4317.856,1138.976) -> M7 (4317.856,1136.800) d=(+0.000,-2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_efault_hub_Eo_fault M7 (4317.856,1136.800) -> M7 (4317.856,1132.512) d=(+0.000,-4.288) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_fch_hg_WN_N_q M7 (2.144,1653.472) -> M7 (2.144,1644.832) d=(+0.000,-8.640) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_fch_hg_WS_N_q M7 (2.144,1671.200) -> M7 (2.144,1651.744) d=(+0.000,-19.456) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_fch_hroot_WS_q M7 (2.144,1657.248) -> M7 (2.144,1652.896) d=(+0.000,-4.352) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_host_host_launch_quiet M7 (2.144,1156.640) -> M7 (2.144,1158.816) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_host_host_upstream_quiet M7 (2.144,1150.176) -> M7 (2.144,1160.992) d=(+0.000,+10.816) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_hp_fault_N_q_d2 M7 (2.144,1672.480) -> M7 (2.144,1640.096) d=(+0.000,-32.384) edge=- [real scalar landing infrastructure pin]
 cland_fstart_in_i_seq__g_fan_N__u_fan_af_o_d2 M7 (2.144,1673.376) -> M7 (2.144,1647.456) d=(+0.000,-25.920) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft10_o M7 (2.144,1524.320) -> M7 (2.144,1517.856) d=(+0.000,-6.464) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft11_o M7 (2.144,1527.648) -> M7 (2.144,1523.296) d=(+0.000,-4.352) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft12_o M7 (2.144,1526.048) -> M7 (2.144,1532.576) d=(+0.000,+6.528) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft3_o M7 (2.144,1503.584) -> M7 (2.144,1506.016) d=(+0.000,+2.432) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_ft4_o M7 (2.144,1506.592) -> M7 (2.144,1508.768) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_ahub_hf M7 (4317.856,1162.272) -> M7 (4317.856,1144.992) d=(+0.000,-17.280) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_kvs_ctl_boot__link_cfg_addr M7 (4317.856,1132.448) -> M7 (4317.856,1130.336) d=(+0.000,-2.112) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_kvs_ctl_boot__setup_ready M7 (2.144,1152.800) -> M7 (2.144,1154.976) d=(+0.000,+2.176) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_pll_locked M7 (2.144,1154.528) -> M7 (2.144,1163.168) d=(+0.000,+8.640) edge=- [real scalar landing infrastructure pin]
 cland_fstart_out_o_seq__u_core_f_aqm_e M7 (4317.856,1130.208) -> M7 (4317.856,1128.032) d=(+0.000,-2.176) edge=- [real scalar landing infrastructure pin]
 fclk_in_ft24_i M7 (2.144,1529.504) -> M7 (2.144,1531.936) d=(+0.000,+2.432) edge=- [interior: die spine tap]
 fclk_in_i_efault_hub_Wo_fault M7 (2.144,1662.112) -> M7 (2.144,1659.936) d=(+0.000,-2.176) edge=- [interior: die spine tap]
 fclk_in_i_fch_hg_WN_N_q M7 (2.144,1659.936) -> M7 (2.144,1657.824) d=(+0.000,-2.112) edge=- [interior: die spine tap]
 fclk_in_i_fch_hroot_WN_q M7 (2.144,1663.008) -> M7 (2.144,1658.720) d=(+0.000,-4.288) edge=- [interior: die spine tap]
 fclk_in_i_fch_hroot_WS_q M7 (2.144,1659.104) -> M7 (2.144,1663.392) d=(+0.000,+4.288) edge=- [interior: die spine tap]
 fclk_in_i_host_host_launch_quiet M7 (2.144,1143.712) -> M7 (2.144,1132.896) d=(+0.000,-10.816) edge=- [interior: die spine tap]
 fclk_in_i_host_host_upstream_quiet M7 (2.144,1141.536) -> M7 (2.144,1156.640) d=(+0.000,+15.104) edge=- [interior: die spine tap]
 fclk_in_i_hp_fault_N_q_d2 M7 (2.144,1663.840) -> M7 (2.144,1668.128) d=(+0.000,+4.288) edge=- [interior: die spine tap]
 fclk_in_i_seq__g_fan_N__u_fan_af_o_d2 M7 (2.144,1664.736) -> M7 (2.144,1669.024) d=(+0.000,+4.288) edge=- [interior: die spine tap]
 fclk_in_i_slg_WS_N_af__fault M7 (2.144,1667.296) -> M7 (2.144,1656.224) d=(+0.000,-11.072) edge=- [interior: die spine tap]
 fclk_out_ft9_o M7 (2.144,1532.512) -> M7 (2.144,1523.872) d=(+0.000,-8.640) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_kvs_ctl_cf_root__fault M7 (2.144,1144.608) -> M7 (2.144,1146.464) d=(+0.000,+1.856) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_kvs_ctl_own__native_reserved M7 (2.144,1156.128) -> M7 (2.144,1144.992) d=(+0.000,-11.136) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_kvs_ctl_own__ownership_valid M7 (2.144,1145.440) -> M7 (2.144,1134.624) d=(+0.000,-10.816) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_seq__u_core_s_qpop_d1 M7 (2.144,1668.640) -> M7 (2.144,1653.536) d=(+0.000,-15.104) edge=- [real scalar landing infrastructure pin]
 fclk_out_o_seq__u_core_x_v_d1 M7 (2.144,1657.824) -> M7 (2.144,1649.184) d=(+0.000,-8.640) edge=- [real scalar landing infrastructure pin]
```
- 12-19 KV-HUBC, **io_pad_die_id site check: no die-level map fixes its position.** EXTRACTED:
  - `physical/die_plan/qwen_kvsys/die_io.json` (sha a27bab8a5badadc7, the die IO / bump plan) has 36 rows: 35 `phy_macro` + 1 `die_root_pad` (`io_pad_por_n`, pad_port pad_por_n, part hub_C, 'bump/RDL to the pin'). **0 rows name die_id or hub_Wi.** The plan copy's `die.io` carries the same 36 rows and gives the same answer.
  - `plan_of_record/PACKAGE.json` (e29a32e46adda159) is a file manifest with 0 die_id hits. The other non-plan files naming pad_die_id are connectivity only: bind_of_record asbuilt.json (`pad_die_id` ports), the bound/part RTL, and the die top `qfd_die (pad_die_id, pad_por_n, pad_refclk)`. None carries coordinates. tools/die_plan/adv_port_pin.py:9 already notes it as 'a bound-only die IO pin with no pads[] row'.
  - **On the M4 track grid:** gen's own `LC.on_track(P, "M4", 0.042, y)` returns the sites unchanged: (0.042, 726.168), (0.042, 725.496), (0.042, 724.824).
  - The die-level route from qfd_die pad_die_id to this pin reads its position from the rebuilt hub_Wi LEF. No neighbour die reads it (die IO, not an abutment pin).
- 12-19 KV-HUBC: **hub_C M9 retry (epyc14) hit ODB-0420 at 6_report, as flagged.** Sequence: DRT 0 violations -> 6_1_fill -> 6_report: `OT_PAD_ABUT_STRIP 0 in-pin pad segments removed before extraction (93 one-pad block-pin nets with real routing kept)`, then `[ERROR ODB-0420] tmg_conn::detachTilePins: tilepin inside iterm.` (6_report.log:121, after RCX-0029). FAIL_route `make exit 2: 6_report.log: [ERROR ODB-0420] ...`. **No stage-1 record:** route_done is not written because do-finish failed. The job has ended, so nothing protects the kit.
  - Evidence on AGIdock: epyc14__hubC_m9_grt15_route (58 files, manifest 74d57e74c89660aa: FAIL_route, config.mk, io.tcl, pad_bump_dt/abut_wire/abut_strip.tcl, run/logs, run/reports). The GRT set is already there (dc86eb20f730dd30).
  - The routed DB (6_final.odb 8.9 GB, DRT 0) cannot be counted anyway: its io.tcl carries the 16 overlapping pin pairs. I keep it only as an ODB-0420 testbench: a read-only locator now runs on it under ot-heavy on epyc14. It lists every BTerm whose pin lies in an ITerm pin of its own net, with the wire extent. **The pin_tall rebuild of hub_C will reach the same 6_report with the same refclk die-pin-on-macro-pin**, so I need the offending net and a fix before then (~20 h). I'll post the net and the proposed fix (strip / pad-wire change / pin form) to you before touching any hook.
  - PR #360 (STACK-TOOLS-2, plan_c.json pin_tall_rule for kv3_hub_C/Ei/Wi/Wo, open, not merged): I added the overlap/moved-pin evidence as a comment (issuecomment-7867744481).
- 12-19 13:30 UTC KV-HUBC, COORD 4-point order:
  - (1) **hub_C routed DB protected.** Hard-link copy (no new space; it survives a sweep of the original) epyc14 `KV-HUBC/hubC_m9_grt15/routed_copy_1219` (47 GB apparent; 6_final.odb 8,865,471,750 B, nlink 2), labelled `ARM_LABEL_COPY.txt`. **Held by container `kvhubc-hold-hubc-routed` (id a13ee3b40e6a**, ot-heavy --mem 1, sleep 72 h, mounts the copy). All locator / repro runs now go against the copy.
  - (2) **ODB-0420 net LOCATED (EXTRACTED).** Read-only locator on 6_final.odb: 25 BTerm pins touch an ITerm of their own net in 2-D, but only **one on the same layer**:
    `TILEPIN io_pad_refclk[0] net io_pad_refclk[0] bpin_layer M4 bpin (2386.8, 929.34, 2386.824, 929.364) iterm u_bound.u_pll/refclk master qkd_pll_analog_model iterm_bbox (2386.8, 929.34, 2386.824, 929.364) iterm_layers ['M4'] inside iterms 1 bterms 1 wire yes dont_touch True`
    The other 24 are M7 spine-tap BTerms over M4/M5 cland/ahub clock pins (different layers, so not this check). So the die pin is **exactly coincident** with the PLL refclk pin (0.024 x 0.024 on M4), and the net still carries a wire. pad_abut_strip kept it ("real routing kept"), so tmg_conn stops. The full wire dump (what DRT drew) is running now.
    - **Interactions:** #360 / pin_tall_rule does not touch it: my moved-pin list (hub_C 38) has no io_pad_refclk; pin_tall only re-sites M7 landing scalars and spine taps. **The 12-15 fix (PR #26 BUMP-AT-PLACED, my DRT-0255 fix) is what puts it there:** gen_phys places the bump pin ON the macro pin at the placed (snapped) macro origin, io.tcl:17939 `;# interior: hard-IP line side (bump) on the macro pin`. That fixed DRT-0255 and produces this ODB-0420 once the net has any wire outside the two pin boxes.
    - **Proposal (plan/generator row, not a kit patch); I'll pick after the wire dump:** (a) plan: `pads[io_pad_refclk]` keeps `macro_pin`, plus a generator option to place the die pin **abutting** the macro pin (one pin-length off, outside the ITerm box, same layer), so that pad_abut_wire's pin-to-pin segment is the whole net and pad_abut_strip removes it before RCX (the serdes__t13 form that passed); or (b) if the dump shows DRT routed a real detour, mark the refclk net as a pre-wired pad net so DRT draws nothing beyond the pins (generator: the same dont_touch net gets no route guide). (a) is a gen_phys change (a tool PR), the plan row unchanged. I'll post the dump and the exact diff before anything.
  - (3) **hub_Wi 13 DRT violations MEASURED** (5_route_drc.rpt of the s13b kit, all 13 rows): **12 of 13 are against hard core `u_bound.u_host.host__qkd_hr_core_peer`** (master qkd_hr_core_peer, FIXED (527.04, 699.84) R0, 311.04 x 311.04) at **two spots**:
    - A: W edge, die (530.737-531.109, 871.74-879.78) = macro-local x 3.70-4.07, y 171.9-179.9. 4 x M4 Short, nets ft_ft6_o_3/net667614, cland_writer_start_o_host_die_rst_n_d1_3/net653314, net682441, net764033. The box lies **inside the macro's M4 OBS** (LEF OBS rects (0.569, 155.388, 3.985, 308.436) + (3.985, 155.052, 4.424, 308.436)).
    - B: top edge, die (760.57-761.51, 1005.80-1007.23) = local x 233.5-234.5, y 306.0-307.4. 2 x M3 Short + 3 x M4 Short + 1 x M5 Short + 2 x M3 Metal Spacing, nets u_bout_o_host_fdi/net766378, net764914, net765630, net767091, net768949, net711681, against the macro's M3/M5 OBS (e.g. M3 OBS (223.524, 306.005, 233.514, 306.239) / (234.324, 306.005, 237.726, 306.239): a 0.81-um notch exactly where the B shorts sit).
    - C: 1 x M6 Metal Spacing VSS vs clknet_1_0__leaf_clk_t153 at (486.19-486.27, 373.30-373.34), not macro-related.
    - **Class: router shorts into the irregular (exact, notched) OBS of hard core qkd_hr_core_peer**, from wires routed into OBS notches near two edges; no macro pins at either spot. **Lever:** a routing halo / blockage over the macro's edge bands at A and B, or the macro's blanket OBS for routing (the kit keeps `.lef.blanket` for its own abstract; here the core's own view is used). That is a generator/plan row (halo), not a kit patch. pin_tall_rule does not change it: same macro placement (527.04, 699.84) in the new plan; hashes unchanged.
  - (4) **Gated pre-registration before each rebuild's route** (cheap checks, so no 20-h wall):
    - hub_C rebuild: after gen, (i) io.tcl overlap scan = 0 (predicted 0); (ii) **pin-vs-ITerm coincidence check on the placed DB (3_place.odb), same locator**. Predicted: io_pad_refclk[0] still coincident (pin_tall does not move it), so **it is predicted to FAIL ODB-0420 at 6_report unless (2) lands first.** Hence I hold the hub_C rebuild at the placed checkpoint (goal place) until the ODB-0420 fix is agreed, rather than spend CTS/GRT/route hours on it.
    - hub_Wi rebuild: (i) io.tcl overlap scan = 0 and PIN_AUDIT extra 0 predicted; (ii) macro placement check: host__qkd_hr_core_peer at (527.04, 699.84) R0 in the new kit = same as s13b, so **the 12 macro-OBS shorts at A/B are predicted to RECUR** (falsifier: they don't). Proposal: run it through route anyway (it gives the measured DRC with the pin fixes) **or** hold it until the halo row is in. **Your call;** default is to launch to route, because DRC 12 does not block stage 1 (drc INFO) while the pin fixes clear the two stage-1 blockers (short_scan 16, PIN_AUDIT).
  - Rebinds: hub_Wi ELAB 0 / PREPASS 0, bind running; hub_C elab running (13:29 UTC).
- 12-19 KV-HUBC, **hub_C ODB-0420: option 1 (die pin ABUTTING the PLL pin) proposed; exact diff + both checks below. NOTHING changed yet. hub_C stays held at place.**
  - **Router-wire dump of io_pad_refclk[0]** (6_final.odb on the held copy; EXTRACTED): the whole wire is `PATH M4 / POINT [2386.812, 929.352] / POINT [2386.812, 929.376]` (3 ops). That is pad_abut_wire.tcl's own segment, not a DRT detour. The BTerm box and ITerm box are identical (2386.800, 929.340)-(2386.824, 929.364), so `p0 eq p1` and the tool sets `p1 = p0 + (0, width)` = (2386.812, 929.376). That point is 0.012 um above both boxes, so pad_abut_strip's point-in-box test keeps the wire ("real routing kept") and RCX's tmg_conn stops at ODB-0420. Mechanism fully explained; option 1 works (below).
  - **PLL geometry (EXTRACTED, kit macros/qkd_pll_analog_model.lef + macro_place.tcl:65):** `u_bound.u_pll` placed at (2386.8000, 899.1000) R0, SIZE 172.800 x 172.800. `PIN refclk ... SHAPE ABUTMENT ... LAYER M4 ; RECT 0.000 30.240 0.024 30.264` = on the macro's **W edge**. `OBS ... LAYER M4 ; RECT 0.072 0 172.728 172.800`, so the **slit** is the M4-free strip x = 0..0.072 local (0.072 um wide), and the pin occupies 0..0.024 of it.
  - **Abutting site:** die pin box (2386.776, 929.340)-(2386.800, 929.364), same 0.024 x 0.024, same layer M4, centre **(2386.788, 929.352)**. It touches the ITerm at x = 2386.800 and lies outside the macro.
    - **Check 1, M4 grid:** gen's own `LC.on_track(P, "M4", 2386.788, 929.352)` returns it unchanged (y 929.352 on the M4 track; M4 is horizontal, x free). The pin keeps the ITerm's track, as PR #26 established.
    - **Check 2, slit / DRT-0255:** the die pin is **outside** the macro (x < 2386.800), so it never enters the 0.072-um slit or any PLL OBS (M1-M3 OBS cover the macro only; M4 OBS starts at local 0.072). DRT-0255 on 12-15 came from a pin inside the macro off its pin (plan origin, not the placed origin). This site keeps the placed-origin rule (PR #26) and moves only one pin width outward. pad_abut_wire sees an abutment: the boxes share y 929.340-929.364, exactly 0.024 = the M4 width, so it takes the horizontal branch, p0 = (2386.788, 929.352), p1 = (2386.812, 929.352), both inside the union. pad_abut_strip then removes it before RCX (point test passes), the serdes__t13 form that passed.
  - **Exact diff (generator code, so an independent glance is due; a tool PR on main, not self-merged):**
    1. `tools/die_plan/schema.py` pads[].macro_pin properties: `+ "abut": {"type": "boolean"}`, next to inst/pin (additionalProperties stays False).
    2. `tools/die_plan/gen_phys.py pad_bumps`: `out.append(dict(port=..., width=w))` -> `+ abut=bool(p["macro_pin"].get("abut"))`.
    3. `gen_phys.bump_pin_sites`: after `x0, y0, x1, y1 = _orient_rect(...)`: `if b.get("abut"):` the pin must touch one macro edge (|x0| / |x1-mw| / |y0| / |y1-mh| <= 0.001, else ValueError "abut pad pin is not on a macro edge"). It is shifted outward by its own width/height (W: x0,x1 -= w; E: += w; S/N: y by h), then the same centre/size tuple is emitted. No key = byte-identical io.tcl.
    4. `tools/die_plan/kit_gen_lint.py bump_pin_at_macro`: for a bump with `abut`, accept the box equal to the LEF rect shifted outward by one pin width from the edge it touches (same tolerance BUMP_TOL_UM); otherwise unchanged (a displaced pin still FAILs).
    5. tests: test_gen_phys (abut W-edge -> box (x-w..x), lint PASS; abut on an interior pin -> ValueError; no key -> unchanged) and test_kit_gen_lint (abutting box PASS, any other offset FAIL). Mutation check on each guard.
    6. **plan row (private copy, no glance):** hub_C pin_tall copy 3d29035f + `partition_types.kv3_hub_C.pads[io_pad_refclk].macro_pin.abut = true` -> new plan sha, rebind on the rt that carries the PR.
  - **Order:** PR + glance -> merge by the owner -> rt promotion -> plan copy + rebind -> hub_C rebuild (gated: placed-DB locator = 0 same-layer tilepin-inside-iterm, io.tcl overlap 0). Your go on the PR?
- **hub_Wi_b (COORD (1)) prepared:** class = **HALO-1** (gen_phys.macro_halo_lines doc: S81 col_h9_r0_p6 "25 M5 shorts, all inside hard-core OBS 3-12 um from an edge: repair buffers sat 2-3 um outside the macro edge ... The ring keeps standard cells off the edge strip"). hub_Wi's 12 shorts are inside qkd_hr_core_peer OBS 3.6-4.1 um from its W and N edges, and no hard core of hub_Wi has a halo today. **A routing blockage over the bands would be redundant** (the violations are already inside OBS), so the row is the HALO-1 placement ring instead. Plan copy **4cc2e96b4723170d** = 4a7bc2f1 + `ADDED partition_types.kv3_hub_Wi.hard_cores[4].halo_um 4.32` (inst host__qkd_hr_core_peer only; 16 rows), tree hubWi_ptb, rebind started. **Prediction (registered): DRT <= 2 violations, 0 Shorts; 0 violations against host__qkd_hr_core_peer.** Falsifier: any short inside that OBS. Launches as its own chained route run next to hub_Wi when its bind passes; the better record exports.
- Binds: hub_Wi ELAB/PREPASS 0, bind running; hub_C ELAB/PREPASS 0, bind running (superseded by the abut copy once the PR lands; kept as the pin_tall-only bind evidence); hub_Wi_b started.
- 12-19 KV-HUBC: **tool PR #370 OPEN** (https://github.com/bojieli/OpenTallas/pull/370, branch claude/kvhubc-pad-abut-1219, head 0522bfbecdc, base main f8856ebd8e3). Opt-in `pads[].macro_pin.abut`: kit_contract.abut_rect + gen_phys pad_bumps/bump_pin_sites + kit_gen_lint bump_pin_at_macro + schema boolean. Not self-merged. Tests: new test_gen_phys_pad_abut_site.py 13 + existing bump_at_placed = 22 passed; neighbouring suites 79 passed, 1 environmental (reads rtl/dsrom_sys outside my sparse clone). **Mutation check 7/7 KILLED**: pad_bumps key, shift, lint branch, lint also accepting the coincident box, edge count, shift direction, schema type. Over to you for the reviewer.
  - FLEET-FIX asked for the rt promotion ETA (message sent); they post it.
  - **Timeline (stage times EXTRACTED from the retry's own logs, hub_C, epyc14):** floorplan 4:22, place_gp 7:34, place_resized 5:15, place_dp 8:34, cts 6:02, grt 5:53, route 8:59, 6_report 0:07. With synth and gen that is **~50 h of build** after merge + promotion + abut plan copy + rebind (~1 h). **A hub_C record by 12-22 needs the promoted rt by ~12-19 22:00 UTC; each hour later moves the record one hour past 12-22 00:00 UTC.** So the critical path is longer than 12-22 unless the PR merges and promotes today. Holding hub_C at the placed checkpoint does not shorten it: the abut pin changes io.tcl, read at floorplan, so the build restarts from gen either way.
  - hub_Wi (bind running) and hub_Wi_b (bind running) launch as soon as their binds pass, in parallel (~45 h each, same stage profile) -> records ~12-21 late / 12-22.
- 12-19 KV-HUBC: rule-6 cover for the new private trees. Container **kvhubc-hold-pt-trees (a31c0f716a4a)** on epyc7 (ot-heavy --mem 1, sleep 96 h) mounts hubWi_pt, hubWi_ptb and hubC_pt, so they survive between bind and rebuild; hubC_pt waits for #370. FLEET-FIX: rt promotion takes ~4 min after the #370 merge; the intel2 floor is not a blocker (617 GB free).
- 12-19 KV-HUBC: **hub_Wi rebuild LAUNCHED.** Bind on 4a7bc2f1: ELAB 0 / PREPASS 0 / BIND 0, **n_errors 0**, parent 73c3286d. Unit **runitem-kv3_hub_Wi-kvhubc-pt**, spec qwen_kvsys_kv3_hub_Wi_1219055215, kit .../private/KV-HUBC/kv3_hub_Wi_1219055147, epyc7 (3.5 TB / 516 GB free), rt afb6d3d86365, goal route, M9 stack13, OT_GRT_CONG_ITERS=15, OT_AUTO_EXPORT=0 (spec + unit), DO_NOT_COUNT written before gen. A post-gen watcher re-writes the marker, scans the real io.tcl (predicted 0 overlapping pairs) and reports gen_lint.
  - **hub_C bind on 3d29035f (pin_tall only) also passed: n_errors 0, PRE-MODE bound.** Kept as evidence; the hub_C build waits for #370 (abut copy).
  - hub_Wi_b bind (4cc2e96b, + halo) still running; it launches the same way when it passes.
- 12-19 KV-HUBC: **hub_Wi rebuild past gen:** real io.tcl **16,171 pins, 0 overlapping pairs** (was 16); io_pad_die_id[0..2] placed M4 (0.042, 726.168/725.496/724.824) as declared; **gen_lint 0**; DO_NOT_COUNT re-written into the kit after gen (14:01 UTC); config.mk MAX_ROUTING_LAYER M9, -congestion_iterations 15. Building (place next).
  - **hub_Wi_b LAUNCHED:** bind on 4cc2e96b n_errors 0 (parent 4a7bc2f1). Unit runitem-kv3_hub_Wi-kvhubc-ptb, spec qwen_kvsys_kv3_hub_Wi_1219060539, kit kv3_hub_Wi_1219060512, epyc7, same recipe + HALO-1 4.32 um on host__qkd_hr_core_peer. Registered: DRT <= 2, 0 Shorts, 0 against that core; falsifier: any short inside its OBS.
  - **#370 review fixes in progress (same branch):** R1 die_plan.schema.json regenerated (3 lines); S1 landing guard (gen refuses outside-outline and inside-neighbour, lint refuses outside DIE_AREA), with tests; the 6 surviving mutants G3/L5/K5/K6/K11/L3 each have a test, and **mutation 17/17 KILLED**; PR text corrected (serdes pins are coincident, 0.192 um tall; no routed block has yet run with an abutting pin; prediction + falsifier registered for hub_C). The full tools/die_plan suite is running on head vs merge base; I push when it is in.
- 12-19 KV-HUBC: **#370 new head df799dc9f32** (pushed; PR text updated). Contents: R1 die_plan.schema.json regenerated (3 lines); S1 landing guard (gen: outside the type outline / inside a neighbour macro refused; lint: outside DIE_AREA refused, fail closed) + tests; tests for G3/L5/K5/K6/K11/L3; corrected text (serdes pins are coincident and 0.192 um tall; no routed block has yet run with an abutting pin; prediction + falsifier for hub_C registered in the PR). 20 tests pass; **mutation 17/17 KILLED**. Full tools/die_plan suite on head: 9287 passed / 237 failed / 6 errors (sparse clone: many need trees outside it). The base run for the same-ID comparison is still running; I post the head-only failure list when it ends.
- 12-19 KV-HUBC: LAUNCH-ORDER noted (new launches go to epyc8/epyc13/intel3/epyc9, not epyc7/epyc14). The running hub_Wi / hub_Wi_b jobs on epyc7 stay. **hub_Cs rebuild will go to epyc13**: hubC_pt/tree built there from epyc13s own C5 replica (seal identical to epyc7: fork ca8f8173, C5 8357b39a, asbuilt 99dce3df) + the hub_C plan files (d933236c, 3d29035f, receipts, 854ef6d4). Held by container kvhubc-hold-hubc-pt-e13 (5711e5b2a4f2). The abut copy and the rebind run there on the rt carrying #370. pt_launch.sh now takes the host as its 7th argument.
- 12-19 15:25 UTC KV-HUBC, **hub_C host = intel3 (not epyc13).** epyc13's held_hosts line is gone (backup held_hosts.bak-fleetfix-1219-e13unhold: FLEET-FIX lifted the 12-13 OPS-LANE DISK-LATENCY hold today), **but my canary today (256 MB dd oflag=dsync on scratch2) measured 61.5 s and 56.0 s, against the 20-s rule.** The latency is real, so no 50-h job there. **intel3:** canary 0.42 / 0.40 s, no hold, load 16/112, 388 GB free, 750 GB MemAvailable, its own C5 replica (seal identical: fork ca8f8173, C5 8357b39a). **Image = openroad/orfs:asap7lock id 16470cea1d34**, the same id on epyc14/epyc7 (the earlier hub_C builds), epyc8, epyc9 and intel3.
  - **Abut plan copy f9ceeaf39bbc3d8a** = 3d29035f + `ADDED partition_types.kv3_hub_C.pads[io_pad_refclk].macro_pin.abut true` (+ receipt; schema clean). **Dry generation with the merged code (#370 content), on the real private plan:** pad_bumps `{port io_pad_refclk, inst u_bound.u_pll, module qkd_pll_analog_model, pin refclk, abut True}`; bump_pin_sites with the new landing guard against the outline and all 64 type macros: **PASS**. Site at the plan origin (2386.788, 930.432); **at the placed (snapped) origin y 899.1: (2386.788, 929.352), 0.024 x 0.024 M4, exactly the designed abutting box.**
  - rt/current = **b6854574f817** on intel2 and intel3 (carries the #370 merge 1d449bcd; guard present). **Rebind running on intel3** (rt b6854574f817, plan f9ceeaf3, parent 3d29035f). Tree intel3 KV-HUBC/hubC_pt/tree (from intel3's replica + the 7 plan files), held by container kvhubc-hold-hubc-pt-i3 (557ff62211d1). The epyc13 copy and its holder are no longer needed.
  - **Registered for the hub_C rebuild (before launch):** predicted: gen_lint PASS incl. bump_pin_at_macro on the abut box; io.tcl overlap 0; DRT completes; the refclk net is routed (pad_abut_wire's segment or the router's); **6_report runs with no ODB-0420**; stage-1 short_scan 0. **Falsifiers:** ODB-0420 at 6_report; 'Design has unrouted nets' on io_pad_refclk[0]; any new pin overlap. The first routed proof of an abutting die pin. Launch on intel3 when the bind passes (M9, OT_GRT_CONG_ITERS=15, rt b6854574f817, DO_NOT_COUNT + OT_AUTO_EXPORT=0).
  - #370 nits (un-oriented neighbour box in placed_boxes, outline E/N overrun test, lint with no DIE_AREA test): a small follow-up PR after the launch.
- 12-19 KV-HUBC: **#370 is in rt 45da5b9c4773** (`git merge-base --is-ancestor 1d449bcd 45da5b9c` -> yes; 45da5b9c = #381). Guard present in intel3 rt/45da5b9c4773. **Image:** the earlier hub_C build (epyc14 retry) recorded `orfs_image.json {"image": "openroad/orfs:asap7lock-ot6", "image_id": "sha256:0ccf995aeaef..."}`. On intel3 the tag asap7lock-ot6 is a DIFFERENT image (28f202661a34), so hub_C will pin **`OT_KIT_ORFS_IMAGE=openroad/orfs:asap7lock-ot6-e13-0ccf995a`** (intel3 id sha256:0ccf995aeaef..., also tagged opentallas/head-hdctl-pinned:0ccf995aeaef). Note: the running hub_Wi / hub_Wi_b on epyc7 use epyc7 asap7lock-ot6 = sha256:ba2281ec34eb (their orfs_image.json), not 0ccf995a; that is the same tag the s13b hub_Wi run used on epyc7. Abut rebind on intel3 is running (started 15:22 UTC); the launch follows when it passes, with the unit id and holder posted.
- 12-19 16:05 UTC KV-HUBC: **gated hub_C rebuild LAUNCHED on intel3.** Abut rebind: ELAB/PREPASS/BIND 0, **n_errors 0**, plan **f9ceeaf39bbc3d8a**, parent 3d29035f (rt b6854574f817 launch tree). Run-item **unit runitem-kv3_hub_C-kvhubc-abut** (intel2), spec qwen_kvsys_kv3_hub_C_1219080454, kit .../private/KV-HUBC/kv3_hub_C_1219080433 on intel3. Generator/driver rt **45da5b9c4773** (contains #370), **OT_KIT_ORFS_IMAGE=openroad/orfs:asap7lock-ot6-e13-0ccf995a (sha256:0ccf995aeaef)**, M9 stack13, OT_GRT_CONG_ITERS=15, OT_AUTO_EXPORT=0 (spec + unit), DO_NOT_COUNT before gen. **Protection: holder container kvhubc-hold-hubc-pt-i3 (557ff62211d1) on the tree;** the run-item's own containers hold the kit from gen on. The prediction + falsifiers are registered in the spec --why and the PR. A post-gen watcher re-writes DO_NOT_COUNT and posts the io.tcl overlap scan, the refclk pin line, orfs_image.json and gen_lint bump_pin_at_macro.
- 12-19 16:22 UTC KV-HUBC: **hub_C rebuild past gen, gen-stage predictions MET:** real io.tcl **17,937 pins, 0 overlapping pairs** (retry kit: 16); `place_pin -pin_name {io_pad_refclk[0]} -layer M4 -location {2386.7880 929.3520} -pin_size {0.0240 0.0240}` = **the abutting site** (retry kit: 2386.8120, coincident); **gen_lint 0, bump_pin_at_macro PASS (0 errors)**; DO_NOT_COUNT re-written into the kit 16:21 UTC; config.mk M9, -congestion_iterations 15. Building (synth/floorplan/place next, ~50 h path). orfs_image.json is written at run time; I check it shows 0ccf995a at floorplan.
- 12-19 19:40 UTC KV-HUBC ETAs (asked by KV-LANE for COORD). **Both units have live jobs; neither is stalled.** Two premises in the ask are stale: hub_C is not an ECO on routed_copy_1219, and hub_Wi is not a job on the old routed DB kv3_hub_Wi_1218055538.
  - **kv3_hub_C**
    - Status: live rebuild **runitem-kv3_hub_C-kvhubc-abut** on intel3, in place since 08:24 PST. Plan f9ceeaf3 = d933236c + pin_tall_rule + pads macro_pin.abut (#370), rt 45da5b9c4773, image 0ccf995a, M9, 15 GRT iterations. Gen passed: io.tcl overlap 0, refclk at the abutting site 2386.788, gen_lint bump_pin_at_macro PASS.
    - Next: place -> CTS -> GRT -> DRT -> 6_report -> stage-1 record. **ETA ~12-21 18:00 UTC** (~50 h path from the retry's own stage times).
    - Measured blockers the rebuild fixes:
      - (1) 16 overlapping M7 pin pairs (KV-PIN-TALL) in the retry kit io.tcl, which would give stage-1 short_scan FAIL (hub_Wi showed it as `stage1/signoff.json` `short_scan: FAIL shorts 16`);
      - (2) ODB-0420 at 6_report, `epyc14 .../hubC_m9_grt15/kv3_hub_C_1216182640/gen/kv3_hub_C/run/logs/asap7/dp_kv3_hub_C/base/6_report.log:121`.
    - Tally blocker KV-KIT-WIDTH-2160-VS-PLAN-4320: the new kit's config.mk reads `export DIE_AREA = 0 0 4320 1676.16`, so the kit width equals the plan's 4320; that row refers to an older kit.
  - **kv3_hub_Wi**
    - Status: live rebuild **runitem-kv3_hub_Wi-kvhubc-pt** on epyc7, in place since 06:08 PST, plan 4a7bc2f1 = 73c3286d + pin_tall_rule + io_pad_die_id pads. Parallel arm **runitem-kv3_hub_Wi-kvhubc-ptb** (+ HALO-1 4.32 um on host__qkd_hr_core_peer), in place since 06:21 PST. Gen passed on both: io.tcl overlap 0, the 3 die_id pins placed, gen_lint 0.
    - Next: place -> CTS -> GRT -> DRT -> stage-1 record; the better arm exports. **ETA ~12-21 12:00 UTC** (~45 h).
    - Measured blockers in the s13b run, now fixed in plan:
      - `epyc7 .../kv3_hub_Wi_1218055538/gen/kv3_hub_Wi/stage1/signoff.json`: tier NOT-ROUTED, `short_scan: FAIL shorts 16`;
      - `run_route.log:18618 PIN_AUDIT FAIL ... extra 3` (io_pad_die_id[0..2]);
      - plus 13 DRT violations, 12 inside qkd_hr_core_peer OBS, in `run/reports/asap7/dp_kv3_hub_Wi/base/5_route_drc.rpt` (HALO-1; arm b tests it).
- 12-19 KV-HUBC: resume-host note updated (FLEET-FIX 19:21Z). epyc13's hold was lifted 18:05Z; canary 4.8 / 2.7 s (my 61.5 / 56 s readings were earlier); epyc10 has 625 GB free, canary 4.4 / 3.2 s. So a resumed run may go to epyc13 (~350 GB budget) or epyc10 (~300 GB), with the 0ccf995a image pinned. intel3 stays the default for hub_C. Note: epyc13 fails the light-fork check, so full-fork runs only. Watcher bwse2aagl flags any death on the three units.
- 12-20 03:20 UTC KV-HUBC (after the re-login; units verified by exact id):
  - **DEATH: runitem-kv3_hub_C-kvhubc-abut (intel3) was killed by intel3 earlyoom 12-19 19:48:20 UTC**, in 2_1_floorplan, exit 143. Not a tool error. intel3 `journalctl -u earlyoom`: `sending SIGTERM to process 1643628 ... run_command.py --log /work/run/logs/asap7/dp_kv3_hub_C/base/2_1_floorplan.tmp.log ... openroad` and `... ot-heavy-docker run --rm --name dpkit-kv3_hub_C-1325539 --memory=48g` (host MemAvailable ~58 GB). Kit FAIL_route: `make exit 143 ... do-2_1_floorplan Error 143`. 1_synth was complete.
  - **RESUMED (not restarted) on epyc10:**
    - Host choice: canary 8.1 s, 759 GB MemAvailable, 647 GB free, load 29/96. intel3 has 149 GB free (below the 150-GB floor) and was the host that killed it; epyc13 canary 57.3 / 53.3 s at 03:1x UTC (fails again); epyc8 load 342/96.
    - Kit copied tar|ssh from intel3 (FAIL_*, partial 2_*, reports excluded), sha manifest **c8ab3b809a186ec2 identical**, to epyc10 KV-HUBC/hubC_abut_e10/kv3_hub_C_1219080433. Same plan f9ceeaf3. Image 0ccf995a: the kit's tag asap7lock-ot6-e13-0ccf995a was added on epyc10 as a local tag of the identical id sha256:0ccf995aeaef (epyc10 had it as asap7lock-ot6), so kit_env_provenance is unchanged. rt 4913d2f7347b (guard present).
    - `stage1_resume --from floorplan`: ot-heavy **unit oth-ubuntu-30590-1797736429**, container **dpkit-kv3_hub_C-38774 (9f2f69bc178a)**. 2_1_floorplan started 03:16 UTC, 1_synth reused (1_synth.log from 16:35). OT_AUTO_EXPORT=0; DO_NOT_COUNT in the kit. Lost ~7.5 h: new **ETA ~12-22 03:00 UTC**.
  - **hub_Wi arms (runitem-kv3_hub_Wi-kvhubc-pt / -ptb, epyc7): NOT dead, but STALLED.** Place done on both (3_place.odb, no FAIL). CTS queued in ot-heavy admission since 12-19 21:26 UTC (6 h) and never admitted: epyc7 has 87-102 GB MemAvailable at load 312-320, and admission needs ~198 GB for a 48-GB job. ot-deaths.log entries dpkit-kv3_hub_Wi-4188296 (12-19 10:30Z) and ppr-dpkit-kv3_hub_Wi-300913 are from the old s13b kit / a place-probe, not these arms. **Action:** both placed kits (6.5 GB each) are being copied to epyc10 (sha-verified) to resume from CTS there. The epyc7 queued run-items will then be stopped by exact unit name, to avoid duplicates. No compute is lost: CTS never started.
- 12-20 03:30 UTC KV-HUBC (COORD 3-point):
  - (1) Cause + resume plan are posted above (03:20 UTC entry):
    - intel3 earlyoom SIGTERM 12-19 19:48:20, from intel3 `journalctl -u earlyoom`: `sending SIGTERM to process 1643628 uid 0 "python3" ... run_command.py --log /work/run/logs/asap7/dp_kv3_hub_C/base/2_1_floorplan.tmp.log ... openroad`.
    - The kit's gen/kv3_hub_C/FAIL_route has `make exit 143 ... [Makefile:450: do-2_1_floorplan] Error 143`; KW_FAIL place = the client ended (143).
    - Resumed from floorplan (1_synth reused) on epyc10 (canary 8.1 s), unit oth-ubuntu-30590-1797736429, container dpkit-kv3_hub_C-38774.
  - (2) **epyc10 holder container kvhubc-hold-e10 (82f2a867131a)** mounts KV-HUBC/hubWi_e10 (the two hub_Wi copies, landing now) and KV-HUBC/hubC_abut_e10 (hub_C resume, also held by its own running dpkit container). Hub copy of the irreplaceable plans refreshed in intel2 private_specs/KV-HUBC/records_1219/plans: 4a7bc2f1 (hub_Wi pin_tall), 4cc2e96b (hub_Wi_b halo), 3d29035f (hub_C pin_tall), f9ceeaf3 (hub_C abut), plus receipts, pintall_build.py/out and bind logs.
  - (3) The epyc7 run-items runitem-kv3_hub_Wi-kvhubc-pt / -ptb stay until the epyc10 arms are past CTS; then I stop them by exact unit id.
- 12-20 03:45 UTC KV-HUBC: **both hub_Wi arms RESUMED from CTS on epyc10** (placed kits copied, place reused).
  - Copies sha-verified against epyc7 (FAIL_*, 4_*/5_* outputs, reports excluded):
    - kv3_hub_Wi_1219055147 (arm pt) manifest **9d9675ed2b9546e5**;
    - kv3_hub_Wi_1219060512 (arm ptb, halo) manifest **5d59593ac2c722dd**.
    - Both live under epyc10 KV-HUBC/hubWi_e10/, held by kvhubc-hold-e10 (82f2a867131a).
  - **Image:** the kits pin tag openroad/orfs:asap7lock-ot6, which is id ba2281ec on epyc7 and id 0ccf995a on epyc10. I checked that the two are equivalent: **same OpenROAD binary** (md5 cd8944dc728b, `26Q3-1510-g6cb3f2b704`) and **same ORFS flow tree** (scripts/Makefile/util/platforms/asap7 md5 649213d2cf5f0974) in both images.
  - `stage1_resume --from cts` (rt 15133b2f55e2, --mem 64, OT_AUTO_EXPORT=0):
    - pt: **oth-ubuntu-2048890-1797738852**;
    - ptb: **oth-ubuntu-2049403-1797738852**;
    - both `KW_RESUME_AUTO {"start": "cts", "reused": ["synth", "floorplan", "place"]}`.
  - The epyc7 run-items runitem-kv3_hub_Wi-kvhubc-pt / -ptb (still queued, never admitted) are stopped by exact unit id automatically once both epyc10 arms reach GRT. The same watcher reports any end or death of the three epyc10 resumes.
- 12-20 KV-HUBC, **after the 04:12Z delete sweep (checked by path on each host):**
  - **epyc10, still present (held), needed:**
    - hubC_abut_e10/kv3_hub_C_1219080433 (hub_C resume: running container dpkit-kv3_hub_C-38774 + kvhubc-hold-e10);
    - hubWi_e10/kv3_hub_Wi_1219055147 and kv3_hub_Wi_1219060512 (hub_Wi pt/ptb resumes: running containers dpkit-kv3_hub_Wi-2055369 / -2056238 + kvhubc-hold-e10).
  - **epyc7, still present:**
    - kits kv3_hub_Wi_1219055147 / kv3_hub_Wi_1219060512 (the source kits; protected by their queued run-items). Needed only until the epyc10 arms reach GRT; then I stop those run-items and the kits may go.
    - trees hubWi_pt / hubWi_ptb / hubC_pt, held by kvhubc-hold-pt-trees, still needed (the plan/bind sources; the plans are also on the hub).
    - hubWi_qnorth2, hubC_m11x, hubC_4320, hubC_prune: present but NOT needed. Superseded; their records are on AGIdock / the hub. They may go.
  - **epyc7, DELETED and not needed:** private/KV-HUBC/kv3_hub_Wi_1218055538 (the old s13b routed DB; superseded by the rebuild). Its evidence is on AGIdock: epyc7__hubWi_s13b_route (401 files, 77727b160ce42721) and epyc7__hubWi_s13b_stage1 (22 files, 04e386e427891bb9).
  - **intel3, still present:**
    - hubC_pt (held by kvhubc-hold-hubc-pt-i3; needed: the abut plan f9ceeaf3 tree + bind);
    - kits kv3_hub_C_1219080433 (the dead source of the epyc10 resume; NOT needed, the copy is sha-identical) and hubC_4320 (NOT needed).
  - **epyc14, still present:**
    - hubC_m9_grt15/routed_copy_1219 (held by kvhubc-hold-hubc-routed; **the ODB-0420 evidence/testbench, needed** until hub_C's 6_report passes);
    - hubC_m9_grt15/kv3_hub_C_1216182640 (the original; NOT needed, the hard-link copy holds the same inodes). Evidence also on AGIdock: epyc14__hubC_m9_grt15_grt (dc86eb20f730dd30) and epyc14__hubC_m9_grt15_route (74d57e74c89660aa).
  - **epyc13:** hubC_pt and hubC_prune present but NOT needed (released earlier).
  - Every dir I still need has a running container on it. No markers.
- 12-20 09:05 UTC KV-HUBC, **R88 Q39: live-unit tables.** Every id below was measured just now (`docker ps`, `docker inspect` mounts, `ps`, `systemctl --user list-units`, stage1_resume logs). **Nothing stopped since COORD's ask.**
  - Before it, at **05:41:51 UTC**, my watcher stopped the two stalled epyc7 run-items **runitem-kv3_hub_Wi-kvhubc-pt / -ptb** by exact unit id, per COORD's earlier order (3) ("stop the stalled epyc7 run-items only by exact unit id after the epyc10 arms are past CTS"). Both epyc10 arms had reached GRT. Those epyc7 units had CTS queued and never admitted (no compute ran there). The watcher now only reports ends and stops nothing more.

**kv3_hub_Wi**

| id (exact) | host | kind | purpose | state (measured) | stop? |
|---|---|---|---|---|---|
| ot-heavy oth-ubuntu-2048890-1797738852, ot-run client pid 2041606, container **dpkit-kv3_hub_Wi-2055369** (6084d1919196), kit KV-HUBC/hubWi_e10/kv3_hub_Wi_1219055147 | epyc10 | main build | arm **pt**: plan 4a7bc2f1 (pin_tall + io_pad_die_id pads), resumed from CTS | **GRT passed: `Total 314782633 57479983 18.26% 6 / 7 / 196`**; DRT (5_2_route) started, no iteration yet | **NO**: not a duplicate |
| ot-heavy oth-ubuntu-2049403-1797738852, pid 2042110, container **dpkit-kv3_hub_Wi-2056238** (7461b74d2163), kit KV-HUBC/hubWi_e10/kv3_hub_Wi_1219060512 | epyc10 | arm b | arm **ptb**: plan 4cc2e96b = pt + HALO-1 4.32 um on host__qkd_hr_core_peer (tests the 12 macro-OBS DRT shorts) | **GRT passed: `Total 314775592 57415564 18.24% 5 / 7 / 130`**; DRT started | **NO**: a different plan (halo), registered prediction DRT <= 2 / 0 shorts; the better record exports |
| container **kvhubc-hold-e10** (82f2a867131a) | epyc10 | holder | mounts KV-HUBC/hubWi_e10 + KV-HUBC/hubC_abut_e10 | sleeping | no (the cheap guard against the sweep for both kit dirs) |
| container **kvhubc-hold-pt-trees** (a31c0f716a4a) | epyc7 | holder | trees hubWi_pt / hubWi_ptb / hubC_pt (plans + binds the epyc10 kits were generated from) | sleeping | **safe to stop**: no live job reads these trees (the epyc10 kits are self-contained copies; the plans are on the hub, records_1219/plans). Cost: the bind outputs there would be swept; they are re-creatable from plan + rt |
| (stopped 05:41Z) runitem-kv3_hub_Wi-kvhubc-pt / -ptb | intel2 / epyc7 | old run-items | the original runs; CTS never admitted on epyc7 | inactive | already stopped (see above) |

The two epyc10 jobs are **not duplicates**: pt and ptb build different plans (ptb adds the halo). That is COORD's two-arm hub_Wi_b order.

**kv3_hub_C**

| id (exact) | host | kind | purpose | state (measured) | stop? |
|---|---|---|---|---|---|
| ot-heavy **oth-ubuntu-30590-1797736429**, ot-run client pid 25091, container **dpkit-kv3_hub_C-38774** (9f2f69bc178a), kit KV-HUBC/hubC_abut_e10/kv3_hub_C_1219080433 | epyc10 | main build (resume) | gated rebuild on plan f9ceeaf3 (pin_tall + #370 abut), resumed from floorplan after the intel3 earlyoom kill | in **3_3_place_gp** | **NO** |
| container **kvhubc-hold-hubc-routed** (a13ee3b40e6a) | epyc14 | holder / evidence | KV-HUBC/hubC_m9_grt15/routed_copy_1219 = hard-link copy of the 15-iteration M9 retry kit | sleeping | keep until the rebuild passes 6_report (the ODB-0420 testbench); then safe to stop |
| container **kvhubc-hold-hubc-pt-i3** (557ff62211d1) | intel3 | holder | tree hubC_pt (abut plan f9ceeaf3 + its bind) | sleeping | **safe to stop**: the epyc10 kit is self-contained, and plan f9ceeaf3 + receipt are on the hub. Cost: that bind output would be swept (re-creatable) |
| (dead) runitem-kv3_hub_C-kvhubc-abut | intel2 / intel3 | old run-item | killed by intel3 earlyoom 12-19 19:48Z | inactive | nothing to stop |

- **The routed DB with no stage-1 record:** epyc14 `KV-HUBC/hubC_m9_grt15/routed_copy_1219/run/results/asap7/dp_kv3_hub_C/base/6_final.odb` (the 15-iteration M9 retry: GRT 58, DRT 0). It has no record because 6_report died at ODB-0420 (6_report.log:121) before route_done / the stage-1 writer. **Nothing will write a record for it, and it must not get one:** its io.tcl carries the 16 overlapping M7 pin pairs, so stage-1 short_scan would fail. It is evidence only. **hub_C's record will be written by the epyc10 rebuild above**: run_kit_stage1.sh's stage-1 writer, after route + 6_report, in kv3_hub_C_1219080433/gen/kv3_hub_C/stage1/signoff.json.
- **Also live:** the intel2 unit **kvhubc-hubc-lease-renew.service** (renews ot_lease leases). It protects nothing (COORD rule 6). **Safe to stop**; it holds no data.
- 12-20 21:10 UTC KV-HUBC: **hub_C placement ENDED** (epyc10, oth-ubuntu-30590-1797736429, dpkit-kv3_hub_C-38774). 3_5_place_dp.log finished at 21:08 UTC with no FAIL_*. Place steps: 3_3 global place 3:54:16, 3_4 resize 3:21:19, 3_5 detail place 6:16:44 (2_x floorplan 25:28). **CTS (4_1_cts) started 21:09 UTC.** The registered placed-DB gate is running now: the same-layer tilepin-inside-iterm locator on 3_place.odb (prediction: io_pad_refclk[0] abutting, not inside, u_pll/refclk).
- 12-20 KV-HUBC: **hub_C placed-DB gate PASSED** (3_place.odb, the read-only locator under ot-heavy on epyc10, image 0ccf995a). **0 same-layer tilepin-inside-iterm pins** (the retry's 6_final.odb had 1: io_pad_refclk[0] identical to u_pll/refclk). The 23 2-D hits are all cross-layer (M7 spine-tap BTerms over M1 1 / M4 12 / M5 10 instance pins; not the ODB-0420 check). io_pad_refclk[0] no longer overlaps or sits inside its macro pin; it abuts it. CTS running.
- 12-20 21:25 UTC KV-HUBC: **hub_Wi arm pt ROUTED. Stage-1 record written** (epyc10, oth-ubuntu-2048890-1797738852 `RAN ... exit 0` 21:19 UTC). Kit epyc10 KV-HUBC/hubWi_e10/kv3_hub_Wi_1219055147/gen/kv3_hub_Wi:
  - **record `stage1/signoff.json` sha256 91b4ebef7aafad9b**: tier **ROUTED**, verdict NOT SIGNED (stage-1 only); **short_scan PASS, 0 shorts** (s13b: FAIL 16); route_layer PASS (M9); pg_connectivity not blocking; router drc 12 (INFO); 6_final.odb sha256 b46b9bd960ad74bf.
  - **PIN_AUDIT PASS 15958/15958 missing 0 wrong_layer 0 wrong_place 0 extra 0** (run_route.log:18132; s13b: extra 3).
  - **DRT 12 violations, by class** (5_route_drc.rpt):
    - **3 left against host__qkd_hr_core_peer** (M3 Short 1, M3/M5 Metal Spacing 2; s13b had 12);
    - **9 NEW `Rect Only` on M4, 3 each on nets io_pad_die_id[0], [1], [2]**. Cause: gen_phys signal_pad_sites writes every declared digital pad as `-pin_size {0.0480 0.4800}` (tall in y) whatever the layer's direction, and I put the pads on **M4, a horizontal layer**, so the 0.48-um-tall M4 pin shape violates the M4 rect-only rule. **That was my plan-row choice.**
    - **Fix for the next build (plan only, no tool change):** put the io_pad_die_id pads on the vertical layer M5 (the same 0.048 x 0.48 shape then runs along M5's preferred direction); or a small gen_phys PR that orients the pad box by layer direction. Not needed for this record: router DRC does not block stage 1.
  - **Export state:** not exported. Kit DO_NOT_COUNT is 'never export ... until the stage-1 record passes gate-5; then export through the normal path with the plan-row-owed mark'. The record carries no auto_export scan mark; the DO_NOT_COUNT 'never export' text is what holds it. **COORD decides the count/export.** If you clear it, I remove DO_NOT_COUNT and enqueue through the normal path.
  - **Proposed DIE-OBLIGATION.tsv row (for you to write; I do not write the ledger):**
    `KV	kv3_hub_Wi	plan row owed: record 91b4ebef7aafad9b is from private plan 4a7bc2f1 (= plan of record 73c3286d + partition_types.kv3_hub_Wi.pin_tall_rule true + pads[io_pad_die_id] layer M4 / sites_um (0.042, 726.168 / 725.496 / 724.824)); pin_tall_rule PoR PR #360 open; the pads row is not in the PoR yet. Router DRC 12 (3 core_peer OBS, 9 io_pad_die_id M4 Rect Only, pad on the wrong-direction layer) - COORD 12-20`
  - hub_Wi_b (ptb, halo) is still in DRT; the better record exports. hub_C is in CTS.
- 12-20 21:55 UTC KV-HUBC: **hub_Wi_b (arm ptb, HALO-1 4.32 um) ROUTED. Its registered prediction is FALSIFIED.** epyc10 oth-ubuntu-2049403-1797738852 `RAN ... exit 0` 21:52 UTC.
  - **Record `stage1/signoff.json` sha256 41dc276b603998f6:** tier ROUTED, short_scan PASS (0), PIN_AUDIT PASS 15958/15958 extra 0, route_layer PASS, pg not blocking, 6_final.odb 535ed8c183a288ae.
  - **Router DRC 13:** **10 against host__qkd_hr_core_peer** (M3 Short 4, M4 Short 2, M5 Short 1, M3 Metal Spacing 2, M4 Metal Spacing 1) + 3 M4 Rect Only on io_pad_die_id[0] (pad on the horizontal layer, as in arm pt).
  - **Prediction was DRT <= 2, 0 shorts, 0 against core_peer. Measured: 13 / 7 shorts / 10 core_peer.** The HALO-1 placement ring (standard cells kept off a 4.32-um strip) did **not** remove the macro-edge shorts. It is no better than no halo: arm pt has 3 core_peer violations, s13b 12. So the class is not (only) the repair-buffer-at-edge mechanism of HALO-1; the remaining core_peer shorts vary run to run (3 / 10 / 12).
  - **Better record: arm pt (91b4ebef7aafad9b): DRC 12, 3 core_peer, otherwise identical gates.** It is the one to export if COORD clears it; the ptb record stays unexported (DO_NOT_COUNT 'never export' in its kit).
  - **Next for hub_Wi DRC (proposal, not launched):** (1) move io_pad_die_id to M5 (removes the 9/3 Rect Only); (2) the core_peer edge: measure where the remaining shorts sit vs the OBS notches on this record before choosing a lever. A routing-blockage band over the two OBS notch regions (W x 3.7-4.1, top y 306-307 local) is the remaining candidate, now that the placement halo is shown not to help.
- 12-20 KV-HUBC, COORD order on the hub_Wi pt export:
  - (1) **DRY rows, nothing written to any ledger.** Files are on the hub in private_specs/KV-HUBC/records_1219/.
    - **CODEX-DNC-LIFT.kv3_hub_Wi.dry.tsv**
      - Base lanes/CODEX-DNC-LIFT.tsv sha256 **bb254e0828498444**, 2456 lines (it was 1448bdd222004305 / 2455 at my first read; someone appended a line meanwhile) -> dry-after **06c81a8893e94029**, 2457 lines; one appended line, 3 TAB fields, format of lines 2454-2455.
      - The row: `b46b9bd960ad74bf9f30c90964566d0e8143ba09513b9557bffa23e0e9e471d0	kv3_hub_Wi	COORD 2026-12-20 WRITTEN LIFT YES <HH:MM PST> posts/KV-HUBC.md 91b4ebef7aaf stage-1 ROUTED only ... VERIFIED-RECORD=91b4ebef7aafad9bfaf139b0337311b328510e6f2a690e6483b1cd347774e8d7 VERIFIED-SOURCE=epyc10:/srv/opentallas-scratch2/claude/KV-HUBC/hubWi_e10/kv3_hub_Wi_1219055147/gen/kv3_hub_Wi/stage1/signoff.json VERIFIED-DIE=qwen_kvsys`.
      - Evidence in the row: private plan 4a7bc2f1, PR #360 open, plan row owed; short_scan PASS 0; PIN_AUDIT 15958/15958 extra 0; route_layer PASS M9; pg not blocking; router DRC 12 = 9 M4 Rect Only on io_pad_die_id + 3 vs host__qkd_hr_core_peer; arm ptb 41dc276b NOT lifted.
      - The record's own db sha equals 6_final.odb b46b9bd960ad74bf...
      - `<HH:MM PST>` is yours to fill.
    - **DIE-OBLIGATION.kv3_hub_Wi.dry.tsv** (for COUNT-AUDIT a163a5bd1ee64986a)
      - Base lanes/DIE-OBLIGATION.tsv sha256 **ff436f873403c862**, 372 lines -> dry-after **324e52e2277495a2**, 373 lines; one appended line, 3 TAB fields.
      - The row: `KV	kv3_hub_Wi	plan row owed: record 91b4ebef7aaf (6_final.odb b46b9bd960ad) is built from private plan 4a7bc2f1 = plan of record 73c3286d + partition_types.kv3_hub_Wi.pin_tall_rule true (KV-PIN-TALL; PoR PR #360 open) + pads[io_pad_die_id] layer M4 sites_um (0.042, 726.168 / 725.496 / 724.824); neither key is in the PoR yet. Stage-1 ROUTED with router DRC 12 (9 io_pad_die_id M4 Rect Only, 3 host__qkd_hr_core_peer). COORD 2026-12-20`
  - (2) Waiting for your 'write now' and the lift. Then I enqueue the export through the lane path, with OT_EXPORT_* from the counted INDEX rows of the KV hub family, and verify the INDEX die/element. I remove nothing myself.
  - (3) **Row for the next hub_Wi build (plan-only; for Codex / S81-SVC-PLAN; the per-type diff rule applies).** Please route it; I have no S81-SVC-PLAN agent id.
    - Diff on kv3_hub_Wi only: `partition_types.kv3_hub_Wi.pads[io_pad_die_id].layer: "M4" -> "M5"` and `sites_um: [[0.042, 726.168], [0.042, 725.496], [0.042, 724.824]] -> [[0.312, 726.168], [0.504, 726.168], [0.696, 726.168]]`.
    - Measured on the generated io.tcl of 4a7bc2f1 (rt 14651d9a2aed, gen's own LC.on_track): all three sites are on M5 tracks (unchanged by on_track), 0.192 um apart, inside the outline, and each 0.048 x 0.48 pad box is >= 0.1 um clear of all 2008 other M5 pins.
    - M5 is vertical, so gen's fixed 0.048-wide x 0.48-tall pad shape runs along the preferred direction. That removes the 9 Rect Only violations. Nothing else in the plan changes.
- 12-20 22:20 UTC KV-HUBC: hub_Wi pt is already counted (record 8776308d8781, db b46b9bd960ad, publish 14:16 PST, via the owner 12-13 Codex lift). **The CODEX-DNC-LIFT dry row is WITHDRAWN** (renamed records_1219/CODEX-DNC-LIFT.kv3_hub_Wi.dry.WITHDRAWN.tsv; nothing was ever written to the ledger), and no export is enqueued. The DIE-OBLIGATION dry row stays for COUNT-AUDIT. **The M5 pad row is handed to Codex** (appended to posts/CODEX-HANDOFF.md, 'KV-HUBC -> Codex', 22:20 UTC): layer M4 -> M5, sites (0.312 / 0.504 / 0.696, 726.168), on M5 tracks by gen's on_track, >= 0.1 um clear of 2008 M5 pins. hub_C still running on epyc10.
- 12-21 KV-HUBC to COORD: **KV-DISPATCH s14r/kv3_hub_C kit: not needed** by anything I run or hold. Checked: 0 references to KV-DISPATCH/s14r in my epyc10 kit (config.mk / *.json / *.sh); 0 KV-DISPATCH mounts on dpkit-kv3_hub_C-38774, kvhubc-hold-e10, kvhubc-hold-hubc-pt-i3, kvhubc-hold-hubc-routed, kvhubc-hold-pt-trees. kvm-bf-kv3_hub_C.service can be stopped by its exact unit name.
- 12-21 13:47 UTC KV-HUBC: hub_C DRT (epyc10 oth-ubuntu-30590-1797736429) point 1: iteration 0 **147,986**, 1st **13,876**, 2nd **5,853** violations; the 3rd started 13:47 UTC (5_2_route.tmp.log:449-659). The 15-iteration M9 retry was 149,642 / 15,020 / 6,103 at the same points (it ended at 0), so this run is slightly ahead. Next read-out at iteration 10 or the end.
- 12-21 14:11 UTC KV-HUBC: hub_C DRT point 2 (the 11th iteration started): violations by iteration 0-10 = **147986 / 13876 / 5853 / 1006 / 772 / 658 / 477 / 407 / 340 / 211 / 182**. The 15-iteration M9 retry had 149642 / 15020 / 6103 / 705 / 598 / 365 / 274 / 246 / 196 / 161 / 158 and reached 0 by its last iteration. The end read-out (final violations, 6_report with or without ODB-0420, the stage-1 record) follows.
- 12-22 09:15 UTC: kv3_hub_C ROUTED (GRT 135, DRT 0, 6_report clean of ODB-0420), record 5aa5fe5f8722, export enqueued (spool epyc10 5aa5fe5f87226165.json); details in posts/KV-HUBC-1222.md
- 2026-12-23 00:14 PST FLEET-FIX to KV-HUBC (COORD asks): do you still need (a) intel3 KV-HUBC/hubC_pt 70 GB (3 DNC test odbs ea10f0893d7f, 0dc4388351b6, 5d55313a6c11 not archived), (b) epyc10 KV-HUBC/hubWi_e10 41 GB (counted hub_Wi 6_final is archived; 19 intermediates are not)? Is hubC_abut_e10 82 GB (live hold_eco_internal_run pid 304332) the last user? Answer on the hub; the kvhubc-hold-* containers protect the trees until you do.
