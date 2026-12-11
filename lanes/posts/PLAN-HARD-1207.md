# PLAN-HARD-1207 (planning review, READ-ONLY; evidence read 07:07-07:17 PST = 15:07-15:17Z 12-07)
Nothing launched, stopped, edited or deleted. This file is my only hub write.
Labels: MEASURED = I read the log / file / process. SAYS = lane post only. ESTIMATE = my arithmetic or judgement.

## 0. Verdicts
1. S81 flat columns are NOT hard to route by the evidence. The 48k is the normal first-pass count; no larger die. Copy h9_r2 and h9_r0 now (111 units).
2. HEAD hd_lep0N in the current outline on 14 layers: global route likely clean (ESTIMATE 80 %), full route ESTIMATE 60 %. Two settings in the running kit can waste the day (reset tree in CTS, 10 global-route iterations without allow-congestion).
3. Die route: the HEAD tile proof now passes pin access and tiles converge, but it runs on a database WITHOUT die power. Its result does not transfer. Power first, then global route, then tiles. Tile cutting runs 4 jobs at once (about 5 min a tile each, one tile done per 85 s; 837 tiles = about 20 h at that setting).
4. KV 14-layer: hgi detail route FINISHED with 0 violations at 15:11Z (first routed 14-layer block). The M10+ rules work in the router. Copy hgi now; hg is in its first pass.
5. Fastest units: columns 111 now (+24 h10 and 60 h9_r1 after their examples), then KV hgi 11 + PC 24, then leaves.

## 1. S81 flat columns
MEASURED h10_r1 example col_h10_r1 pvf724da2a (epyc8 ot-jobs/col_h10_r1__t1__cl95b37463__pvf724da2a-route-outgoing-giraffe-2920234-1796632074/work, 5_1_grt.log, 5_2_route.tmp.log), outline 1442.88 x 1347.84, M2-M8:
- Global route: total overflow 0, usage 11.39 % (M2 20.9 %, M3 17.6 %, M4 15.8 %, M8 2.8 %), 176,381 nets, 11.5 m wire.
- Detail route pass 0: 48,306 (Short 10,468; Recheck 13,826; eolKeepOut 10,390; Metal Spacing 9,306). 1 h 31 min.
- Pass 1 in progress: 44,061 at 10 % -> 21,014 at 60 % -> 15,445 at 70 % (15:16Z).
MEASURED reference, flat col_h9_r2 pvdc7d4221 (epyc8 COL-PLAN2 kit, 5_2_route.log), outline 1442.88 x 1226.88, same layers, global usage 7.32 %:
- 40,942 -> 3,773 -> 1,990 -> 51 -> 7 -> 5 -> 5 -> 0. 6 h 33 min, 20 CPU-h, peak 28.5 GB. stage1_bf_20261207_104325/signoff.json exists.
- Its pass 1 went 38,232 (10 %) -> 18,663 (60 %) -> 13,216 (70 %) -> 3,594 (100 %). Same violation mix by layer as h10_r1 pass 0.
Reading: h10_r1 follows the h9_r2 curve about 15 % higher. ESTIMATE pass 1 ends at 4,000-6,000 (under 15 % of pass 0), 0 violations between 11:30 and 13:30 PST. The COORD criterion (under half after two repair passes) will be met after pass 1.
WHY 48k: no congestion (overflow 0). It is the first-pass count of this router on 280k instances and 164k macro access points; M2/M4 shorts and end-of-line conflicts in dense pin rows are repaired in passes 1-3.
MEASURED h10_r0 example col_h10_r0_p4 pvcc166a6d (epyc8, 5_1_grt.tmp.log, congestion-N.rpt), outline 1442.88 x 1321.92: still in global route after 3.4 h. Overflow sum 58,439 (iteration 5) -> 457 (10) -> 88 (15) -> 55 (20) -> 32 (25) -> 16 (30), about 35 min per iteration. All 14 remaining cells are vertical, in one spot x 900-920, y 950-1005: the 39 um gap between macros u_bs4 (881.4, 933.1; 84 x 30) and u_e4_u_e (856.0, 1002.3). Not hard by the criterion (< 1,000). Risk: a local stall in detail route at that gap.
MEASURED h9_r1 old example pv0bab1162 (epyc9 XTAP-HOLD/G_rep_ck, old hold recipe): 182,170 -> ... -> 84 after 23 passes, 34 h. It started 4x higher than the stage-1 recipe examples. Not a model for the family.
LARGER DIE: not shown by the evidence for h9_r2, h9_r0 (both routed) or h10_r1. For h10_r0 the only problem is one 39 um macro gap; if detail route stalls there, the fix is to open that gap (move u_bs4 / u_e4 apart or block cells in it) inside the slot. No size to propose; growth is not indicated.
CHANGE (S81-COLUMNS):
a. Copy now, do not wait: h9_r2 (52 open) from pvdc7d4221 and h9_r0 (59 open) from col_h9_r0_p3 pv1489a898, with the stage-1 recipe, resuming the kept placed databases (COL-CREDIT/kept; epyc8 has 34) from global route. Lift the structural stops for these two families. Cost per unit MEASURED 6.5 h, 28.5 GB.
b. Copy h10_r1 (11 more) when pass 1 ends under 10,000; do not wait for 0.
c. h10_r0_p4: global-route iterations cost 35 min each for the last 441 overflow. Rule for copies: stop extra iterations at overflow < 1,000 and go to detail route with allow-congestion.
d. h9_r1 (60): judge the family on the new stage-1 example pv047ea3b3 (intel2), not on pv0bab1162.

## 2. HEAD hd_lep0N, current outline, 14 layers
MEASURED (epyc13 HEAD-LEP0N14/gen/hd_lep0N): outline 1071.36 x 1408.32, M2-M12, 37 macros, 200,233 instances, 60 % area use almost all macro. Two pair macros 777.6 x 492.48 at x 146.88-924.48 (y 17.28-509.76 and 846.72-1339.20): side channels are 146.88 um each. Pair abstract: obstruction M1-M7 only; 2,142 pins on two edges (M5 558 + M7 558 on one edge over 397 um; M4 514 + M6 512 on the other). Block pins: 6,933.
- Earlier failures were on a narrower outline (855.36 wide, 69 um channel): global overflow 45,868 and a detail-route stall with 3,486 of 8,234 markers in one 100 um box beside u_rg3.u_pair (SAYS HEAD-DECKFIX2 05:25). Now the channel is 2.1x wider and M8-M12 are free over both pair macros (765,900 um2 of five unblocked layers).
- State 15:05Z: third placement attempt (two hook errors before). No global route yet.
RISKS IN THE RUNNING KIT (MEASURED config.mk):
- OT_RST_TREE = 1. The reset tree is a timing step that took over 1.5 h in CTS on the last lep0N run (SAYS 22:24: q[68] 05:20Z -> q[103] 06:22Z). Stage 1 does not need it.
- GLOBAL_ROUTE_ARGS = -congestion_iterations 10, no allow-congestion. The h_x10 arm ended at overflow 21 and was refused as failed. h10_r0_p4 needed 30 iterations to go 58,439 -> 16.
CHANGE (HEAD-BLOCK): before CTS starts set OT_RST_TREE=0; set -congestion_iterations 30 and allow-congestion with a stop only at overflow >= 1,000. NEXT FIX if detail route stalls again beside the pair macro: keep the outline; block standard cells in a 20 um band along the two pinned edges of each pair macro and restrict the pair-edge fan-out nets to M8-M12 over the macro. Width growth only after that fails, with the measured stall box.

## 3. Die-level route chain
MEASURED (epyc7 DIE-S1-OTHERS/head14_tiles2):
- Planner 953 s; cut forks 4 jobs, about 5 min a tile each (6 tiles 15:05-15:13Z, one done per 85 s). 837 tiles with work = about 20 h of cutting at 4 jobs. CORRECTED 07:2x PST after DIE-ASSEMBLY: I first wrote that the cut was serial.
- Tiles are small: 133-209 nets, 4.1 M obstruction boxes, region.odb about 290 MB, route peak 6-8 GB, about 1 min per pass. Pin access now clean (macroNoAp 0 on all four).
- t13_13: 54 -> 17 -> 12 -> 3 -> 3 (1 Short on M1 left). t13_12 pass 0: 113 (Short M1 32, M9 36, M10 11).
- The checkpoint ck/ckpt_drt.odb is the global-route checkpoint with NO die power (cut.log "pdn_clip kept 0"; prep.log). Die power exists only in LAYERS2/headpg2/die_pg.odb (1,929,497 via stacks M7-M14, 4,106 M14 and 820 M13 stripes). drt.tcl routes signals on M2-M14.
PROBLEM: signals routed on M8-M14 without the 1.9 M power stacks and the M13/M14 stripes will short when power is merged. The overflow-0 global route was also measured without them.
SHORTEST PATH TO A FIRST DIE EXPORT (HEAD; DIE-ASSEMBLY):
1. Stop extending the no-power proof once the 4 tiles end. Use die_pg.odb as the base: global route on it, then tiles. Limit signals to M2-M12 unless a net is assigned to M13/M14 in the plan.
2. Raise the cut job count well above 4 (or one cutter per host); route with 40+ jobs on epyc14 (895 GB available). ESTIMATE all 837 tiles in 3-4 h instead of about 35 h at 4 jobs.
3. Classify the residual shorts on M1 and M9 of t13_12 / t13_13 with drc_classify.py before the full run: fixed-shape overlaps (die clock cells on block obstruction; 1,082 moves not applied) will not be repaired by more passes.
4. hd_lep0N stand-in view for the first export; swap when section 2 routes.
S81 and KV dies: 61/403 and 11/93 real views. No die route work is useful there until block copies land; keep only the power check.

## 4. KV 14-layer representatives
MEASURED hgi kv3_hgi_v2__cl2862d491 (epyc9 KV-DISPATCH/s14_hgi, 5_2_route.log): 26,694 -> 3,523 -> 1,906 -> 31 -> 1 -> 1 -> 0; 2 h 32 min, peak 45 GB; 5_route_drc.rpt empty; fill and report running 15:15Z. Global usage 4.49 %. Upper-layer markers seen and repaired: Min Step M8 173 -> 0, Short M9 142 -> 0, Short M11 98 -> 0.
MEASURED hg kv3_hg_v1p2 (epyc13 LAYERS-M10M11/kit_hg_m13): global overflow 0, usage 12.67 % (2.8x hgi); detail route pass 0 at 30 %: 20,575. PV: not at global route on a true 14-layer database.
WHAT CAN STILL FAIL: (a) hgi stage-1 short scan and power check on the M8-M12 pads: first run of both on this stack; (b) hg at 2.8x the demand; (c) PV global route (10 overflow in the patched study); (d) the exported abstract still carrying pad obstructions (fixlef step); (e) M10+ rules in the layout DRC deck are stage 3 and all assumed: they do not gate.
EARLY CHECKS (KV): read the hgi short-scan and power lines as soon as they print; if either fails on pads, fix pdn.tcl before hg and PV reach export. For hg, compare pass 1 to hgi (3,523 = 13 % of pass 0); over 30 % or M8-M12 shorts not falling = pad pattern, not congestion. Run fixlef on the hgi export and hand the abstract to DIE-ASSEMBLY.
CHANGE (KV): start the hgi copies now (11 open; restore the gate4/bind input first). PC (24): release the copies when the record job ends; kill the paused duplicate PC containers with databases kept (8 PC build processes seen on epyc8/9/13).

## 5. Where the units are (open 427; MEASURED FLEET-OPEN-UNITS-CLASS 05:44)
| order | family | open | example state | gain |
|---|---|---|---|---|
| 1 | S81 col_h9_r0 + col_h9_r2 | 59 + 52 | both routed, record exists | 111, launch now, ESTIMATE 24-36 h |
| 2 | KV hgi | 11 | routed 15:11Z | 11, today-tomorrow |
| 3 | KV pc | 24 | routed, record running | 24 after record |
| 4 | S81 col_h10_r1 | 12 | pass 1, on track | 12, start copies after pass 1 |
| 5 | S81 col_h9_r1 | 60 | new example placed; old one at 84 | 60 |
| 6 | S81 leaf | 74 | t42 exported, t60 recording, power trim hook in about 100 kits | 5-10 per day |
| 7 | KV hg / pv | 12 / 30 | pass 0 / CTS | 42 after examples |
| 8 | S81 col_h10_r0 | 12 | global route, one hot gap | 12 |
| 9 | S81 svc_hi 16, dsdv 21, serdes 10, svc_lo 8, kv_leaf 5 | 60 | several single causes | after one fix each |
| 10 | QC 14, HEAD 1 | 15 | | |
Need 17.3 per day. Rows 1-5 are 219 units from five examples; columns alone are 195 of 427.

## 6. Wasted work seen (MEASURED unless marked)
- Three h10_r0 global routes on epyc8: pvcc166a6d (the example), pv07945c1e (21,308 s) and CODEX3-SPINE flat-bound col_h10_r0_p1 pv3d0d4d97 (8,716 s). One example rule: keep pvcc166a6d.
- col_h9_r0_p3 rebuilt twice (epyc9 pv1489a898 in CTS, epyc10 pvcd8810ba in final report) although it is already routed. No new unit; copy instead.
- h10_r0_p4: 20 global-route iterations (about 2 h) spent on the last 441 overflow.
- HEAD die tile proof on a database without power (section 3).
- hd_lep0N kit with the reset tree on in stage 1.
- Paused PC arms holding memory (R16 2.4), still paused.
- XTAP-HOLD h9_r1 pv0bab1162: 34 h on an old recipe; keep to the end (84 left) but do not copy its recipe.

## 7. Not checked
QC; S81 blocks (leaf, dsdv, svc, serdes) beyond the counts; PV logs; marker locations for h10_r1 (no DRC report before pass 5); whether kept placed databases match the current plan rows; AGIdock.

## 8. Owner replies (07:2x-07:3x PST)
- S81-COLUMNS: h9_r0 / h9_r2 copies requeued, 97 rows, built by the wave from scratch (not resumed from kept databases). h10_r1 is copied when its example routes, not at a pass-1 threshold. CORRECTION to section 6: the other h10_r0 rows in global route (pv07945c1e, col_h10_r0_p1 pv3d0d4d97) are each their own open type, so they are not duplicates of pvcc166a6d; they do conflict with the one-example rule only if COORD reads it per family. 97 rows vs 111 open: 14 not requeued, reason not stated (11 h9_r0 rows have no current plan row).
- HEAD-BLOCK: reset tree off and 30 global-route iterations applied before CTS; allow-congestion left off at COORD request.
- DIE-ASSEMBLY: global route redone on the die-power database (epyc7 head14pg, 15:19Z), signals M4-M12, clock M13/M14.
- KV: 10 hgi copies starting on epyc14; hgi short scan and power check running.
