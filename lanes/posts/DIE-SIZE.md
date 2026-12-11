# DIE-SIZE (planning analysis; no routes, no plan written). Owner: "yes, work out the new die sizes for S81, QC and HEAD"
- 2026-12-07 00:35 PST RESULT [DIE-SIZE -> COORD]

Labels: MEASURED = read from a plan file or a log; COMPUTED = offline apply (die_frame_stretch output, or the compaction model below); ESTIMATE = no measurement behind the recipe.
Reticle field = 26 x 33 mm (858.0 mm2). "Working" = GRT final overflow < 1000 or a finished route. Caveat: GRT < 1000 has not guaranteed a converging detailed route (QC cl19 1294 -> DRT 482,850; S81 leaf t60 GRT 24 -> DRT ~99,916).

## Answer
| die | current (MEASURED, plan) | minimum case | pessimistic case | confidence | main driver | 26x33 fit |
|---|---|---|---|---|---|---|
| S81 | 33.03 x 25.98 mm, 858.2 mm2 | 34.40 x 27.21 mm, 935.8 mm2 (x1.09) COMPUTED; bracket 33.03 x 25.98 (no growth) to 47.74 x 28.49 (x1.58) | 64.82 x 44.93 mm, 2912 mm2 (x3.39) COMPUTED | low: only 2 of ~10 families have a measured working recipe | dsdv slices sharing one row in x; then the leaf die-frame stretch in y | current is 0.03 mm over 33; minimum 2 fields; pessimistic 4 fields |
| QC | 31.22 x 25.64 mm, 800.5 mm2 | no widened arm has a GRT number: bracket 31.22 x 25.64 (no growth) to 36.19 x 26.57, 961.6 mm2 (x1.20) COMPUTED | 50.50 x 28.56 mm, 1442 mm2 (x1.80); 51.91 x 32.28 (x2.09) if coll_core and cbn cldb also grow COMPUTED | low | 12 su_c blocks in one row: each +0.41 mm (a100) or +1.61 mm (a300) of width | fits today; a100 arm no (36.2 > 33); pessimistic 2 fields |
| HEAD | 17.71 x 17.74 mm, 314.2 mm2 | no working recipe: bracket 17.71 x 17.74 (split, no growth) to 17.72 x 17.74 (+103.68 um arm) COMPUTED | 19.56 x 17.74 mm, 347.0 mm2 (x1.10) COMPUTED; 20.42 x 17.74 if the R piece doubles in width (ESTIMATE) | medium for size (one type, 1.5 mm2), low for the recipe | hd_lep0N H piece width | fits in every case (<= 0.42 of the field) |
| KV | 11.40 x 27.04 mm, 308.4 mm2 | 15.06 x 49.85 mm, 750.9 mm2 (x2.43) COMPUTED (hg x4+M9, hgi xy x2+M9, pv Y x3+M9); plan tool hg-only: 14.01 x 49.89 (MEASURED, apply_2.json, not a passing plan) | 21.43 x 80.96 mm, 1735 mm2 (x5.63) COMPUTED, recipes ESTIMATE (hg x8 with M8 still overflows 5273) | medium for hg/pv/hgi (stripped-PG GRT only), none for hub/pve/23 pc | hg row height 1521 -> 2946 um in the rows shared with hgi, pc, pv | fits today; minimum does not (49.9 > 33; 2 fields, aspect 3.3) |

So: HEAD needs no meaningful growth. QC and S81 need none ON THE EVIDENCE SO FAR for most of their area; the growth is forced by a few types that sit many-in-a-row. No widened real kit on S81, QC or HEAD has yet produced a GRT or DRC number, so "aggressive spacing" is not yet shown to be necessary or sufficient there. M9 is the only measured lever that works without growth (S81 svc t4).

## Plans of record used (MEASURED)
| die | file (kit-wave plan, sha12) | die.outline_um |
|---|---|---|
| S81 | intel2:/srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203.json (33aebeb712b4) | 33030.72 x 25980.48 |
| QC | epyc8:/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205/physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002t.json (7180415f8a94) | 31216.32 x 25643.52 |
| HEAD | epyc8:/srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130/physical/die_plan/s81_head/prep/NF15f/prep_r18w14a_int_1130/source_plan.json (24ed59fea755) | 17712.0 x 17737.92 |
| KV | intel2:/srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_REFLOOR-KV.json (5974a7f6a577) | 11404.8 x 27043.2 |
Source of the plan paths: hub ~/.local/state/fleet-viz/release_tree_plan_cache.json (wave_plan_path / wave_plan_sha).

## Method
1. Real tool output where it exists (COMPUTED by die_frame_stretch, read from its report or plan):
   - S81 leaf selection (75 partitions), gap 100 um: 33030.72 x 25980.48 -> 38214.72 x 34948.8 (323 types changed). Gap 200: 44858.88 x 46586.88. Gap 1000: 99239.04 x 140184.0. intel2 STRETCH/proof/g{100,200,1000}/report.json "die_outline_um" (copies: evidence/DIE-SIZE/stretch_proof/). The known 38214 x 34949 figure is confirmed. All three are --provisional (reset post-step errors 1 / 3 / 61); none is a bound plan.
   - S81 svc gap 300 um ("x4"): 38335.68 x 28615.68; intel2 WIDEN-BIND/svc_x4r/plan.json die.outline_um (scoped bind of 4 svc types PASS, no GRT).
   - KV pv Y x3: 11404.8 x 45843.84 (PV-WIDEN/m9/st_pv_y3.out). KV hg x4: 14014.08 x 49887.36 (HG-WIDEN-PLAN/z4k/work/apply_2.json, gate NOT-READY).
2. Everything else: compaction model evidence/DIE-SIZE/die_grow.py. Partitions = rectangles from the plan; a type grows; plan order and plan gaps are kept in x and y; one longest-path pass per axis; a neighbour in the same row/column is pushed, so shared rows and abutted tiles propagate. It is not a sum of areas.
   Calibration against the tool: S81 gap 100/200/1000 x exact, y +1.2 / +2.2 / +4.1 %; S81 svc gap 300 exact in x and y; KV pv Y x3 exact; KV hg x4 x -4.0 % (the tool adds a 432 um strip row), y -0.1 %. (calib.out, scen_*.out)
3. Not modelled: station/relay insertion after a stretch, die PG / clock M9 reservation, pad ring changes, port re-alignment across abutted faces (the model leaves slack where the tool would stretch a passive neighbour: same die size).

## S81 (858.2 mm2; 474 units, 132 at stage 1)
Area not at stage 1: 686.8 of 808.3 mm2 of partitions (col_h9 310.6, leaf 138.3, svc 70.3, col_h10 47.0, serdes 46.0, dsdv 36.2, kv_leaf 17.1).
| family (types not s1) | least growth with measured evidence | evidence | used in minimum | used in pessimistic |
|---|---|---|---|---|
| svc (24) | ZERO with M9: t4 unchanged 604.8 x 2747.52, GRT 157035 (M8) -> 617 (M9, real kit). Confirmed. DRT not finished; M9 grant not in the die plan; only t4 measured | epyc8 ATTEND/svc_t4_m9/kit/.../5_1_grt.log "Total 225254220 27312673 12.13% 8 / 4 / 617" | 0 | gap 300 um plan (tool) |
| col_h9 / col_h10 (198) | ZERO: 28 of 29 types with a GRT table are < 1000 on the plan outline; h9_r2 pv6a2b031b and pva8c07948 GRT 0, DRC 0. Blocker was family hold / bind wait, not routability. Risk: DRT 40k-339k on some | epyc8 CODEX3-COLHOLD/gapped; s81_evidence.tsv | 0 | 0 (passive stretch only) |
| leaf + kv_leaf (79) | NO working growth recipe. On the current outline: t74 routed DRC 0 (b0gap placement), t70 GRT 901, t60 GRT 24 (DRT not converging); t14 5865, t53 2627, t11 10538, t3 12995. Opening 100 um streets without re-place: t14 5865 -> 6150, t70 901 -> 1063 (no gain: confirmed). M9 / pad / spread arms have no GRT yet | STRETCH.md 20:30-21:00 (logs swept); epyc9 LEAF-VP/b0gap 5_2_route.json | 0 (ESTIMATE: as t74) | die-frame gap 100 um (tool) |
| dsdv slices (20) | lepw_mu_C only: x1 M8 153405; x2 per side M8 1505; x2 per side + M9 0; x3.16 per side M8 0. x1 + M9 NOT measured. PG-stripped discriminator, not a kit | intel2 S81-WIDEN/grt/lepw/{s1m8,s2m8,s2m9,s316m8,s316m9}/grt.log | lepw x2 per side + M9 | all 20 x3.16 per side |
| serdes (10) | no growth recipe measured; t3 GRT 62 DRC 0 and t1 GRT 541 on the current outline; t12 GRT 2392, DRT rising | s81_evidence.tsv | 0 | x2 per side (ESTIMATE) |
| bk_sel, eng, gunit | bk_sel GRT 3732 current outline; nothing measured widened (x4/x10 kits failed at gen) | S81-WIDEN.md 23:54 | 0 | x2 per side (ESTIMATE) |
Die sizes (COMPUTED, scen_s81.out):
| case | die um | mm2 | fields |
|---|---|---|---|
| no growth (M9 everywhere it is needed; unproven for dsdv, leaf) | 33030.72 x 25980.48 | 858.2 | 1 if 30.72 um is trimmed |
| MINIMUM: lepw x2/side + M9, rest 0 | 34395.84 x 27207.36 | 935.8 | 2 |
| if all 20 dsdv need x2/side + M9 (INFERRED from one type) | 47736.00 x 28486.08 | 1359.8 | 2 |
| same area for dsdv but grown in HEIGHT only (x1 wide, x4 tall; ESTIMATE shape) | 33030.72 x 33497.28 | 1106.4 | 4 (both sides over 26 mm) |
| leaf gap 100 alone (tool) | 38214.72 x 34948.8 | 1335.6 | 4 |
| svc gap 300 alone (tool) | 38335.68 x 28615.68 | 1097.0 | 2 |
| leaf gap 100 + svc gap 300 | 42284.16 x 37998.72 | 1606.7 | 4 |
| PESSIMISTIC: leaf gap 100 + svc gap 300 + dsdv x3.16/side + serdes/bk_sel/eng/gunit x2/side | 64823.54 x 44928.07 | 2912.4 | 4 |
| beyond: leaf gap 200 instead of 100, svc at t4 ratio everywhere | 75444.48 x 58953.23 | 4447.7 | 6 |
What dominates: (1) x: nine dsdv_slice_c1x plus lepw/lepe slices lie in ONE row of the slice band, so a per-side scale adds 5.9 mm (x2) or 12.8 mm (x3.16) of width for 36 mm2 of logic; (2) y: the leaf die-frame stretch cuts every middle type and the column wings (+8.6 mm at gap 100), for a change that showed no overflow gain.
What shrinks it: M9 over the block (the only measured zero-growth fix; measure dsdv x1 + M9, it is the missing arm); grow dsdv in height only (+7.5 mm y instead of +14.7 mm x) or re-fold the nine c1x slices into two rows; do NOT apply the leaf die-frame stretch until a re-placed leaf shows a gain; split the worst leaf types rather than stretch all 75.

## QC (800.5 mm2; 195 units, 183 at stage 1)
| type | least growth with measured evidence | evidence |
|---|---|---|
| slw_su_c cl19 / cl92, sle_su_c (18 instances, 20.6 mm2) | NO working recipe. Base GRT 1294 / 13102 / 6705 (M8). Arms a100 (1641.6 x 1503.36, x1.44) and a300 (2833.92 x 1935.36, x3.19): no GRT yet; cl92 a100 died in placement (DPL-0033). No M9 arm | intel2 QC-WIDEN/su{19,92}/...; epyc8 QC-OWNER/sle_su_c-stage1-nonport-1206 5_1_grt.tmp.log "15 / 17 / 6705" |
| cbf_q00_s2 (1) | NO working recipe. Base GRT 116726. Arms b345 (1952.64 x 3352.32) and b860 (3507.84 x 4907.52): no GRT yet | OVERFLOW-STOP.md 20:15 |
| cbn_q00 cl622 (23 instances) | ZERO: base GRT 347; DRT first pass 77152 at 90 %, running | epyc7 QC-OWNER/cbn_q00__cl622f65d2-stage1-nonport-1206 5_1_grt.log "4 / 3 / 347" |
| coll_core | ZERO: base outline, spread_clear_vb placement, GRT 0 (no DRT). a100 died in placement | epyc9 CODEX2-QCSUC/spread_clear_vb 5_1_grt.log "0 / 0 / 0" |
| cbf_q01_s2 | ZERO: GRT 0, route DRC 2; record held for other defects | epyc8 QC-OWNER/cbf_q01_s2-stage1-nonport-1206 |
| cbn_q00 cldb, cbx_q10 x3 (48 instances, 151 mm2), sle_fe_v2, sle_fw_v3 | no routability evidence either way; blockers are setup timing, held records, child-core short, queue. Counted ZERO; this is the main unknown | qc_head_kv_evidence.tsv |
Die sizes (COMPUTED, scen_qhk.out):
| case | die um | mm2 | fields |
|---|---|---|---|
| no growth (M9 or placement fixes su_c and cbf_q00_s2; unmeasured) | 31216.32 x 25643.52 | 800.5 | 1 |
| cbf_q00_s2 b345 only | 31933.44 x 26464.32 | 845.1 | 2 (26.46 > 26) |
| su_c a100 + cbf_q00_s2 b345 (smallest arms launched) | 36192.96 x 26568.00 | 961.6 | 2 |
| PESSIMISTIC: su_c a300 + cbf_q00_s2 b860 | 50500.80 x 28555.20 | 1442.1 | 2 |
| + coll_core a300 + cbn cldb x1.2/side | 51909.12 x 32279.04 | 1675.6 | 2 |
| + all cbx_q10 x1.2/side (ESTIMATE) | 51909.12 x 33298.56 | 1728.5 | 4 |
| su_c same area grown in HEIGHT only, x1.44 / x3.19 (ESTIMATE shape) | 31216.32 x 26259.38 / 28708.82 | 819.7 / 896.2 | 2 (over 26 by 0.26 / 2.7 mm) |
What dominates: the su row. 12 su_c blocks (6 slw, 6 sle) share one row; widening each by 0.41 mm (a100) or 1.61 mm (a300) adds 4.98 mm or 19.3 mm of die width for 20.6 mm2 of logic.
What shrinks it: try M9 on su_c on the unchanged outline first (not tried); if it must grow, grow in height (the row is 1.40 mm tall: +0.6 mm for x1.44) instead of width; cbf_q00_s2 sits at the west edge and costs 0.7 mm x, 0.8 mm y on its own.

## HEAD (314.2 mm2; 32 units, 31 at stage 1)
Only hd_lep0N (1071.36 x 1408.32, one instance, 1.5 mm2) is open. HEAD-EAST-SPLIT cuts it into R 855.36 and H 216 wide: no die area. No working recipe: H base GRT 4,662,136; H arms +103.68 um, x4 (864), x10 (2160) have no GRT yet (x4 aborted on a config error); R has a finished route with router DRC 101,945 (25,827 shorts), CUGR congestion ~19.7k.
| case (COMPUTED) | die um | mm2 |
|---|---|---|
| split, no growth | 17712.00 x 17737.92 | 314.2 |
| H +103.68 um | 17720.64 x 17737.92 | 314.3 |
| H x4 | 18264.96 x 17737.92 | 324.0 |
| PESSIMISTIC: H x10 | 19560.96 x 17737.92 | 347.0 |
| H x10 and R x2 wide (ESTIMATE) | 20416.32 x 17737.92 | 362.1 |
The type is in the tile row, so its extra width is added to the die width once. Every case fits one field.

## KV (comparison row)
Minimum-working by family (stripped-PG GRT diagnostics, M9 needed in every one): hg gaps x4 + M9 overflow 4 (2356.99 x 2946.24; x2 17050; x4 M8 7085; x8 M8 5273); pv Y gaps x3 + M9 overflow 0 (1080 x 2695.68); hgi v1 xy x2 + M9 234, v2 no growth + M9 28 / 75, v5 X x4 + M9; pc one type routed on the base outline (GRT 16, DRC 56); hub, pve and 23 pc: nothing measured.
| case | die um | mm2 | label |
|---|---|---|---|
| base | 11404.8 x 27043.2 | 308.4 | MEASURED |
| pv Y x3 only | 11404.8 x 45843.84 | 522.8 | MEASURED (tool) = model |
| hg x4 only | 14014.08 x 49887.36 | 699.1 | MEASURED (tool, not passing); model 13457.66 x 49852.80 |
| MINIMUM hg x4 + hgi xy x2 + pv Y x3 | 15062.98 x 49852.80 | 750.9 | COMPUTED |
| PESSIMISTIC hg x8, hgi xy x4, pv x4, pc/hub x1.41/side | 21429.83 x 80959.53 | 1734.9 | COMPUTED, recipes ESTIMATE |
The known figures (14.0 x 49.9, 11.4 x 45.8, 11.4 x 27.0) are confirmed. hg row height sets y: once hg is 2946 tall, pv Y x3 and hgi fit in the same rows for free; hgi adds 1.6 mm in x. Shrink: hg is the lever (re-fold the hg rows into two columns of the die, or split hg).

## Not done
No route, kit or bind was launched. No die plan was written or changed. dsdv x1 + M9, leaf M9, QC su_c M9 are the missing measurements that decide whether the minimum is "no growth"; they belong to S81-WIDEN, S81-DISPATCH, QC-WIDEN. Station insertion, PG/clock M9 reservation and pad-ring effects are not in any number above.
Evidence: hub ~/coord/lanes/evidence/DIE-SIZE/ (die_grow.py, scen_s81.py/.out, scen_qhk.py/.out, calib.out, slim_<die>.json, s81_evidence.tsv 125 rows, qc_head_kv_evidence.tsv 96 rows, stretch_proof/, logs/).
- 2026-12-07 00:40 PST NOTE [DIE-SIZE] slim.py read QC/HEAD plan copies from intel2 /srv/opentallas-scratch2/claude/DIE-SIZE (removed after use; sha256 7180415f8a94 / 24ed59fea755 matched the epyc8 kw45 snapshots). Lane finished; no watcher left.
- 2026-12-07 00:50 PST NOTE [DIE-SIZE <- QC-DRTMASS, reported by that lane, not re-measured here] the register-grid spread (seats on every other row, flow default main 47d23a820150) asks for NO larger outline: doubling the seat area costs at most 6.9 % of core area (sle_ctl, slw_fe_v2), typically 2-3 %; table ~/coord/lanes/QC-DRTMASS-SEATS.tsv (192 families). Its limit is the 405 um plan reach (rows x2: 1 hop of 405.2 um on cl19 / cl92), not the outline. This supports the no-growth end of the QC su_c bracket but is not a GRT result; sle_ctl keeps real congestion (GRT 181062 with M2/M3 derate) and stays with the widened arm. No die size above changes.
