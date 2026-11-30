# S81 global-routing overflow review (Fable, 2026-11-29 23:10 PST)

Read-only review. Sources: `~/coord/lanes/TYPE-STATUS.tsv` (22:32 cut), BLOCKERS.tsv, CLASSES.tsv, posts S81-INT-R3 / S81-INT-R3-T31 / BLK-S81-NOROUTE / GRT-TRIAGE-0920 / FLOW-GRT-RESID, and the GRT logs, congestion reports and layout_review images of 41 kit directories on epyc2/7/8/9/10, intel1, intel2.
BLK-S81-GRTOVF had no post on the hub when I read it (posts/ has no such file), so there was nothing of its to build on.

## Headline

**Most of the "47 types stopped on GRT overflow" are not stopped by global routing on the live plan.** Of the 52 S81 rows with cause OVERFLOW:

| Evidence | Rows | What it really is |
|---|---|---|
| Live plan c085 (or 11-29 sealed job) | 7 | Residual 1-113 overflow, accepted by the FLOW-GRT-RESID gate; kits continue to repair and detailed route |
| Superseded plans (7073a 11-13, 3fa87 11-18, 2245 11-21, 18a 11-22, 891 11-25) | 37 col + 4 leaf + 4 dsdv | Old measurement; the same families now measure 1-113 on the live plan (col) or have no live-plan GRT at all (leaf, dsdv) |

So the real GRT work is small: one flow change, one status-tool change, and three design fixes (leaf vp channels, kv_leaf bottom strip, dsdv slices). Outline growth is needed in none of them except possibly kv_leaf (+17 um south, and a macro lift does the same job).

A second point affects how every number below is read: the overflow in TYPE-STATUS is the per-layer total of the "Final congestion report" table, while the RESID gate counts congestion.rpt. They differ by up to 4 orders of magnitude on the same run (col_h9_r1 pv047ea3b3: table 26,909, of which M6 25,574; report 3). The table excess is almost always on M6/M8 horizontal. My reading is that the report is 2-D overflow and the table is overflow after layer assignment, but I did not confirm this in the router source.

## Groups, ranked by types

### G1. Col families measured on superseded plans: 37 rows

Types: col_h9_r1 cl49d7a23e (16 rows at 26,909 + pv5ffbfb8b on 7073a; 5 rows at 11.6-11.8k on 3fa87; pva2370bfd 246 on 18a; pv2f96c04f 8,360 and pvb2dac3cf 8,814 on 891), col_h9_r1 clf32cde8d pv63f488e9 (1,830), col_h10_r1 cl95b37463 (4 rows 42-44k on 7073a; pv6a7ae122 3,040 and pva3a8bfd1 2,660 on 18a), col_h9_r0_p5 pvc6e5797f (117,612) and pv5c8f2166 (2,986), col_h9_r2 clc9ad8f7e pvf079625b (160) and pvcf44b14c (GRT-0183, overflow 0), col_h10_r0_p1 pvb095fa2f (overflow 1, GRT-0232 inside repair_design).

Measured cause, by plan:
- **7073a (11-13/14):** usage 10-12%, overflow almost entirely M6 horizontal (25.5k of 26.9k; 40.5k of 44.6k); report shows 3 gcells. col_h10_r1 report puts the 2-D part on the bottom edge x600-900, y0-100, lpad_frame_int_i nets, 45% in zero-capacity gcells.
- **3fa87 (11-18):** M6 5.1-6.2k + M8 5.1-5.7k; 2-D only 179-259, all in one tile x700-760, y1212-1226 (frame_int_o top-face cluster).
- **891 (11-25):** col_h9_r1 8.3-8.8k spread over all layers, all in x675-800, y1150-1226, max gcell 192-200%: frame_int_o station flops (`frame_int_o*_is*_q`, `u_ist_frame_int_o*`) piled under the top-face pin cluster between the two e8 porous views.
- **c085 (live):** the same family ends at 16-25 (see G2). The station pile was fixed by the plan, not by the router.

Fix: none in design. These rows need a live-plan result: launch the representative or credit by template. BLK-S81-NOROUTE already does this for the ROUTE-NOT-LAUNCHED template members and is forcing col_h10_r1 pvce76611c and col_h10_r2 pv418d3dc0; the same treatment applies here.
Expected result: rows move to RUNNING / template-credited; the OVERFLOW count drops by about 37.
Cheap check: for each row, look for a c085 item of the same `cl` hash and read its `OT_GRT_RESID` line in run_route.log.
Effort/risk: low. Risk is only that col_h10_r1 and col_h9_r2 siblings have not all been measured on c085 (one col_h10_r1 sibling, cld01bb4ae, has; see G2).

### G2. Col kits on the live plan with accepted residual: 7 rows

Types: col_h9_r1 cl49d7a23e pv1c15776f / pv36da905c / pv3a0a8b60, col_h9_r1 clf32cde8d pv387d6579 / pvd9381c1d, col_h9_r0_p5 pvb22875c0, col_h10_r1 cld01bb4ae.

Measured:
- col_h9_r1 (5 kits): usage 10.8-11.0%, table total 16-25 (M5/M7 vertical), report 1-12 gcells at x747-865, y1126-1204. Nets are `u_ist_frame_int_o*` station nets; several gcells have capacity 0 or 3. In the image this is the channel between u_e8 and the e8e porous view under the top-face port cluster.
- col_h9_r0_p5 pvb22875c0: usage 15.6%, table 415, report 113 at x1389-1418, y1083-1121; `u_cland_xo_i*/u_ring.dch[].u_dsel` logic. The render flags a lump of 57,973 instances in 12,900 um2 there (mean density 0.66).
- col_h10_r1 cld01bb4ae: usage 11.8%, table 1,996 (M6 938, M8 550, M5 327), report 18-32 at x632-699, y110-114; lpad_frame_int_i nets.

All seven print `OT_GRT_RESID ... total overflow N <= 500 ... finishing GRT with -allow_congestion` and carry on. They are listed as OVERFLOW only because 5_1_grt.log holds the first attempt's GRT-0116.

Two things to fix, both flow:
1. **The residual retry repeats the whole global route.** First attempt: 50 congestion iterations, 5.0-5.6 h, fails at ~20. Then RESID re-runs from scratch with -allow_congestion (seen at iteration 19-24 of 50 hours later). That is about 5 h of wasted wall time per col kit. Run the first attempt with -allow_congestion and apply the RESID test (<=500, concentrated) to its result; fail only above the limit.
2. **TYPE-STATUS should read the RESID line** and stop classing accepted kits as OVERFLOW; it should also show report (2-D) and table (per-layer) totals separately.

Expected result: 7 rows leave OVERFLOW today; about 5 h less per col kit.
Cheap check: one col_h9_r1 kit resumed from 4_cts with the single-pass setting; compare the final overflow with the two-pass run (should be equal within noise).
Effort/risk: low effort (one tcl branch in global_route.tcl wrapper, one parser). Risk: residual overflow becomes DRT violations. Not yet proven either way: no c085 col kit I read had reached detailed route. cld01bb4ae with 1,996 on M5/M6/M8 is the one to watch.

### G3. Leaf form, u_vp guide-stage buses in macro channels: 8 types

Types: ot_s81sl_leaf t7, t17, t50 (the low-usage class), t12 (running), t39, t54, t36, t75.

Measured:
- t7 / t17 / t50 (c085, T31 indicative GRT, 10 iterations, pre-CTS): 3,035 / 2,650 / 1,998 at 6.2-7.7% usage. 75-85% of the overflow is in gcells with capacity 5-14 where open gcells have 25-30+; that is the channels between the u_vp ROM cores (`u_vp_g_ln_*_u_l`, `u_vp_u_b0/b1`). Hot 25-um tiles: t7 (400,650) holds 217 of 296; t17 (1150,750), (300,750), (1075,675); t50 (375,850), (300,825). Nets: `g_u_vp_g_ln_*_u_cst_hi_gd_s_*_u_src_*_q` buses.
- t12 (c085, kit GRT with OT_TOOLPLACE, 50 iterations): 616 (M6 298, M8 275), usage 10.4%, report 60 at x330-400, y721-777, same cst_hi_gd nets. So the full kit GRT cuts the indicative number about 4x but leaves the same spot, just over the 500 RESID limit.
- t39 (dc92, 11-21): table 4,612 (M8 3,399, M6 1,196) at 8.1%, report 19 at x1004-1038, y470-527, cst_hi_gd nets.
- t54 (891): 6,000 at 6.7%; x537-641, y319-383; cst_hi_gd plus lpad_leafdn.
- t36 (891): 41,072 at 8.0%, vertical-dominant, x226-430, y509-998: the west macro column, visibly the narrow gaps between stacked cores.
- t75 (18a): 230,261 at 15.0%; x900-1100, y300-500, cells packed between the vp cores (349k nets). This one is a demand problem, not a channel residue.

Cause: guide-stage source registers sit on one side of a ROM core channel and their buses (thousands of bits) cross channels that keep only 5-14 horizontal tracks per gcell.

Fix (floorplan/placement, in the leaf form generator, one row for the family; hard cores move, none re-shaped):
- Seat each `cst_hi_gd` / `cst_ho_gd` guide-stage register group in a band on the pin side of the ROM core it feeds, so the bus does not cross a core-to-core channel.
- Where two vp cores face each other across the hot channel, open it. From the capacity numbers the channel needs roughly 2x the tracks, so about one more channel width; I could not read the present widths (no core sizes extracted), so the um value must come from the form generator. Start with +10.8 um (40 rows) on the hot channel and re-measure.
- No router setting helps: t12 shows 50 iterations stall at the same spot.

Types unblocked by this alone: none today, because all leaf types are also held on C-LPAD-RESET-LONG-PATH. It removes the GRT cause on 8 and should be folded into the leaf form E row rather than run as its own cut.
Expected result: t7/t17/t50/t12/t39/t54 at 0 or under the RESID limit. t36 and t75 need the re-measure on the live plan first (their evidence is 4-7 days old, TT -548 / -266 on those plans).
Cheap check: T31's `grtm.sh` (place DB + GRT only, 19-27 min each on epyc7) on t7, t12 and t36 after the row; pass = report total <= 500 and no tile above 100.
Effort/risk: medium (generator row + family replay). Risk: moving the guide registers lengthens the guide-stage path; check place-stage setup in the same probe.

### G4. dsdv slices, saturated west half: 4 types

Types: dsdv_slice_c1x_C t5 (1,214,530), t9 (222,971), dsdv_slice_lepw_mu_C t1 (116,500), dsdv_slice_iq_C t1 (3,042,458).

Measured (891 / 18a plans, no live-plan run): 514-659k routed nets, usage 20-29% (every layer 15-37%), overflow on all layers and in 41-66 tiles, report truncated at 20,000 violations. Renders: local density 1.00-1.04, lumps of 72-75k instances in 23-26k um2, max gcell 125-1143%. Images show the logic and cores packed into the west 55-60% of the tile, the east side nearly empty. TT setup -619 to -6,998 ps at the same time. Net names in the worst tiles are mostly anonymous logic plus `u_xg.u_s.mrd`, `u_ist_leafdn_o*`, `u_cland_xring_i*`.

Cause: flat logic volume placed at high local density in half the outline; not blockage (zero-capacity share 5-24%).

Fix: placement/floorplan first, split if that fails.
- Spread: use the empty east side (region boxes from connectivity for the `u_xg` slices and station bands), per-region density cap about 0.45, routability-driven global placement on for these types (T31 notes sparse mode runs with routability off).
- If the live-plan probe still shows more than about 50k: split the slice (c1x and iq are above 500k nets, over the 400k cell cap rule) or add a pipeline stage on the `mrd` read buses; cycles are pre-approved.
- No outline growth: about 40% of the tile is unused.

Types unblocked: 4 (all currently held UNSURE or STRUCT-STOP).
Expected result: lepw_mu and c1x t9 into the low thousands; c1x t5 and iq likely still need the split.
Cheap check: place + GRT-only probe on the live plan for each of the 4 (about 30-60 min each at this size); nothing recent exists.
Effort/risk: high. This is the only group where the overflow is a true capacity problem.

### G5. ot_s81sl_kv_leaf t3, bottom-edge pin strip: 1 type (kv_leaf t1-t5 if they share the seat)

Measured (c085, TOOL-TAPASSIGN run 11-29): 4,567 at 9.75% usage, table and report agree, 80% horizontal on all four horizontal layers; 97% in x300-600, y0-100. Nets: `ft*_o[]`, `ft*_i[]` ports, `u_ft_ft*_o_*` stations, `u_hdly_ft*_i` hold chains. macro_place.tcl seats `u_u_ve_u_m` at (337.09, 8.68) and `u_u_ve_u_s` at (544.45, 8.68): two cores 8.7 um above the bottom face, directly over the ft port run. The image shows HOT marks on the bottom edge under exactly those two cores.

Fix (floorplan): lift the two cores by 17.28 um (strip 8.7 -> 26 um, 3x the tracks), or, if the seat above is fixed, grow the outline 17.28 um south and keep the cores. Keep the ft stations and hold chains in the strip.
Types unblocked: 1 measured; also held on the leaf LPAD class. Whether t1/t2/t4/t5 share the 8.68-um seat is not checked.
Expected result: 0 overflow in the strip.
Cheap check: grep the 8.676 seat in the other kv_leaf macro_place.tcl files; then one place + GRT-only probe (about 25 min).
Effort/risk: low. Risk: the cores' own pin legs get 17 um longer.

### G6. bk_sel t2, channel under the core row: 1 type

Measured (891 run 11-26): table 251 at 6.3% usage, report 110 gcells in a strip y292-390 across x1613-2403 (outline 4328.64 x 1226.88), 20% zero-capacity; `u_core.u_sel.u_stn_s.g_r.r` station registers and `sel_vo_n`. The class row quotes 5,097 (M3 1,787, M5 1,103, M7 988) from another run that I did not open.
A replay named `bk_sel__t2_chan` by S81-COLUMN was live on epyc7 at 22:32, so a channel fix is already in flight; nothing to add. At 251 the kit passes the RESID limit as is. The same run stopped on RSZ-0060 (max buffer count) and TT -111.7, which is the real blocker on that evidence.

## Ranking

| Rank | Group | Rows | Fix type | Effort | Unblocks now |
|---|---|---|---|---|---|
| 1 | G1 col, stale evidence | 37 | relaunch representative / template credit | low | yes, as rows get live results |
| 2 | G3 leaf vp channels | 8 | placement + channel in form generator | medium | no (LPAD hold) |
| 3 | G2 col live residual | 7 | flow: single-pass GRT, status parser | low | yes |
| 4 | G4 dsdv slices | 4 | spread, then split / pipeline | high | after probe |
| 5 | G5 kv_leaf t3 | 1 (+4?) | lift 2 cores 17.28 um | low | no (LPAD hold) |
| 6 | G6 bk_sel t2 | 1 | in flight (S81-COLUMN) | - | - |

Recommended order of work: G2 flow change first (cheapest, saves about 5 h on every col kit), G1 relaunch in parallel, then the G3 + G5 rows into the leaf form row, G4 probes in parallel.

## Not verified

- BLK-S81-GRTOVF's work: no post existed.
- The 2-D versus per-layer reading of the two overflow numbers; and whether the M6/M8 excess (seen on t7, t12, t39, cld01bb4ae and all 7073a/3fa87 col rows) comes from the PG capacity cuts (pg_pair_cap, pg_track_truth, gcell sliver cut of 44k gcells) or from layer assignment. Check: one GRT on a col kit with pg_pair_cap off, compare M6/M8 only.
- That residual-accepted col kits finish detailed route clean: none had reached it.
- Template membership per row: the plan marks col types `type_template: true` but I did not resolve which representative covers which row; G1 relies on BLK-S81-NOROUTE's statement and on the family trend.
- Live-plan GRT for t36, t39, t54, t75 and all four dsdv slices: none exists, the numbers are 4-8 days old.
- Channel widths between the vp cores (no core sizes read), so the G3 um figure is a starting value, not a measurement.
- bk_sel t2's 5,097 run and the in-flight channel replay result.
- kv_leaf t1/t2/t4/t5 seats.
- Images viewed: col_h9_r1 pv36da905c (congestion, layout), leaf t36, leaf t75, kv_leaf t3, dsdv c1x t5, dsdv iq t1, bk_sel t2. Downloaded but not viewed: col_h9_r0_p5, col_h10_r1 cld01bb4ae, leaf t39, lepw_mu, col_h9_r1 on 891.

Evidence copies (read-only pulls): `/tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/gather.jsonl` (per-kit layer tables, report bins, net prefixes), `/tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/grt/img/` (images; files named cbn_*, hc2_*, slectl_* there belong to another reviewer).
