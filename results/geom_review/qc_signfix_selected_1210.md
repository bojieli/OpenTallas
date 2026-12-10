# December 10 QC sign-off geometry review

## slw_st_a_v2__clf4365a62 historical timing pilot

PASS-COND for the exact 19bbd2323c4e register-path study. Viewed the floorplan, density and path overlays at 04:07 PST under Intel3 `SIGN-QC-HEAD/slw-st-a-v2-internal-witness-1210/review`. The 622.1 × 1,339.2 µm box has 14 hard macros. Local density and access concentrate near the eastern SRAM pins and the inter-SRAM channel. The exact extracted FF rerun recovered the −25.84 ps register path behind the boundary path. The active die keepout obligation remains open.

## coll_core exact two-arm diagnosis

FAIL for incremental sign-off closure. Viewed the genuine GRT path and density overlays for the plan-outline arm at E8 `QC-SIGNFIX/coll_core_1208082820/gen/coll_core/vis_review/grt-1209-0445PST/paths_zoom.png` and the widened arm at E10 `QC-SIGNFIX/coll_core_1208121502/gen/coll_core/vis_review/grt-1209-0145PST/paths_zoom.png`. Both show dense crossing groups at the western fringe and narrow channels between central macro rows. The widened view retains those path clusters.

The plan-outline 272454ab8731 final ORFS path has −475.02 ps from reset relay 19 to relay 20. The final data leg through `u_rrl_20/net204352` has fanout 42 and 591.01 ps wire delay at the capture. The widened 8e88ad4c88be final ORFS path has −431.18 ps from the collective `warm[1]` flop to the northwest fold-slice `g_xf[0].u_fs/red_in`. The last leg has 141.66 ps wire delay after multiple distributed buffers. The two arms need different branch-local placement or logic changes. Both router DRC counts are zero. The existing widened Stage 2 waiter has no timing receipt yet.

## cbx_q10__cl94a12200_h v2f selected for closure

Viewed E13 SIGN-QC-HEAD/cbx94-v2f-9d2b4-selected-1210/review/{floorplan,density}.png. PASS-COND for extracted TT/FF on exact 9d2b491cabd4a2142c092d35388f59f193b6b207c09b92e9dd85e1ec30a8d134. Viewed final floorplan and density at 04:35 PST. Four hard macros form two columns in a 1235.5 by 2592.0 um box. The central north-south channel and midline crossover stay open, with modest local pin loading. Highest visible standard-cell density is at the north-west and two south edge seats, away from the narrow midline crossover. Exact inherited bay readback has zero hits in 217 sites. This review covers native timing of the existing route.

## cbf_q01_s2 register-rebuilt geometry selected for closure

Viewed Intel3 SIGN-QC-HEAD/cbf-q01-f3f45-selected-1210/review/{floorplan,density}.png. PASS-COND for extracted TT and FF on exact f3f45e00ecac9e0866b917a09bad96072fdf84601b0150b2f7dab69b8d582927. Viewed final floorplan and density at 04:48 PST. Four NK hard macros in a 1,235.5 by 2,540.2 um box leave a straight central lane and a narrower east-west crossover. Local cell density rises at the upper-right corner, east crossover mouth, and lower-left edge. The central channel remains relatively open. Exact Stage 1 has router DRC zero and short scan PASS. The native measurement covers the existing route. Separate die-bay and equivalence gates still require their normal evidence.

## CBX94 native FF-aware GRT from preserved CTS

Viewed E13 SIGN-QC-HEAD/cbx94-v2f-9d2b4-selected-1210/cts-macroff-review/{floorplan,density}.png. PASS-COND for one FF-aware GRT-only arm from preserved CTS d9d4c91e6721a8941df153252957e8654937fc5109e57ba32c5657eccc407a00. Viewed the exact floorplan and density at 04:58 PST. Original four-macro placement, open central vertical lane and narrower horizontal crossover are intact. Highest standard-cell density is localized to the north-west and two south edges, and the central channel has available placement space. Exact downstream v2f DRC0 setup is -19.01 ps. Native FF has 5,798 internal hold violations, concentrated around compensated hard-child boundaries in both directions. Stage 1 intentionally skipped hard-macro FF pre-GRT repair. The new arm invokes the kit's stock native FF-aware recipe with original macro Liberty and SDC, stops after global route, and requires inspection of the new path, density and overflow before any detailed route.

## CBF Q01 native FF-aware GRT from exact registered CTS

Viewed Intel3 SIGN-QC-HEAD/cbf-q01-native-ff-grt-1210/review/{floorplan,density}.png. PASS-COND for GRT-only native FF repair from preserved registered CTS e7d00583b7c0defb93e3bb1eeadba34f0c9fc8e192ee2ead48dea19016bcc5d8. Viewed floorplan and density at 05:20 PST. Four NK macros preserve the 1,235.5 by 2,540.2 um outline, straight central lane, and narrow cross lane. Localized density is near the north-east edge, eastern crossover and south-west edge. Native baseline f3f45e00ecac measures TT +11.46 ps and 4,956 internal FF hold misses at -85.59 ps, with 3,460 endpoints in the hard-core tap and input banks. The corrected preparation preserves the exact registered CTS and starts at GRT. Review its new timing paths, density and overflow before any DRT.

## SLE control parent and corrected control leaf, 06:02 PST

I opened the exact retained E7 GRT floorplan, density and 100-path overlay for `ATTEND/slectl_plan2/gen/sle_ctl__cla4f6f12f`, GRT database `806124512e4ac0bce6b075ef92c9cd0d7e56823fd76a5d621cdfda17c722cc83`, at `vis_review/grt-1209-2215PST`. The fixed control leaf occupies (514.092, 336.972) to (859.692, 596.172) µm. Its southern edge and east-side escape are dense; the center channel to the tap macro on the left remains open. The red setup paths concentrate south of the control leaf, and the longest cluster from inside the control instance depends on the old child model. Min paths collect on the south-central strip and west landing blocks. The stored estimate uses 24 TT libraries and propagated GRT parasitics. Worst sampled min slack is −212.742 ps in that TT overlay.

The corrected native child `fe429fda1699305060d54bdd818816705b6da92d4a5567e2fed4d9797b487e2b` has the same outline, all 4,898 signal and clock pin shapes, and the same obstruction boxes. Its M5 VDD/VSS rails are both shifted by −1.08 µm, with shorter end spans. The current parent snapshot does not fit the replacement. Native audit of the exact pairing found 9,540 old M5 via enclosures with no child underlay, 3,923 foreign overlaps on M5 supply, and 4,800 parent M6 bottoms that require their own parent-strap witness. The original parent remains explicitly held and its inherited DRT continues. The replacement and a scoped M5–M6 via rebind are maintained in the independent E7 `SIGN-QC-HEAD/sle-ctl-rebind-fe429-1210` directory.

This is a geometry inspection of the retained GRT checkpoint. Require exact final routed slot, parent short/PG and native DRC inspection before carrying the replacement through final timing or release.

## CBX94 native FF repaired GRT, 06:18 PST

I opened the exact E13 floorplan, density, congestion and path overlay for `cbx_q10__cl94a12200_h`, GRT ODB `3568b0f7b0e6860071308cba52d7d90696c97160b6727cc10a5e8da5137a7b8f`. The three review paths are `SIGN-QC-HEAD/cbx94-native-ff-grt-1210/grt_review`, the same kit's `run/layout_review/grt`, and its exact `5_1_grt.log`. All four macro slots are unchanged. The center north seam at x≈679 µm beside u_t31 and the south edge below u_t30 show concentrated transverse traffic, with smaller west-edge hotspots. Most of the large center corridors retain spare tracks. Native routing reports zero overflow on M2–M9. The congestion heat map has 5,162 of 3.33 million outside-macro cells above 90 percent and 1,726 at capacity. The worst south pin window is 37.4 percent of nominal M7 tracks. No long two-pin path directly crosses a macro.

The actual checkpoint's approximate TT visual overlay places setup near the northwest and southwest edge strips, and hold across the two central macro seams. It loaded ten libraries for geometry. Its WNS clipped at zero and 50.665 ps minimum are overlay-only readings. The exact main flow loaded the native FF macro inventory, reduced sampled internal violations to zero with 36.76 ps reserve at the bounded GRT repair point, and wrote the finished checkpoint with all 690,408 PG terminals bound.

Pass conditional for a detailed-route replay of this exact checkpoint after the same-kit full TT/FF GRT policy completes. Preserve the reviewed GRT solution and RC settings. Track the north central seam and bottom rows on the actual detail router and use extracted TT/FF only after viewing the final layout.

## CBX94 setup-repaired GRT, 06:37 PST

The full 15-library gate rejected using `3568b0f7b0e6` directly for timing closure. Its TT estimate was −83.67 ps. All 24 endpoints below −42 ps were from the east tile's `u_st.tap_d` family. Thirteen came from segment 1 run and ten from segment 2 run. The qualified GRT FF internal lower bound on that source was +36.76 ps.

On an isolated copy, the bounded TT setup step improved WNS to +1.19 ps and TNS to 0.00, with fifteen added cells, zero detailed-placement overlaps, and 1.6 µm maximum displacement. The bound candidate is `29db54be4776e769570e16dbd09f0b372011b4f1aa4c234495c9a5512e950da5`. Its 690,438 PG terminals are bound. I opened its actual floorplan, density and paths from E13 `SIGN-QC-HEAD/cbx94-native-ff-grt-1210/setup_trial/verified/grt_review`. The macro channels remain open; the same small north-central and bottom-strip clusters deserve checking during detail route. Pass conditional for detailed-route replay if the independent same-Liberty stock TT and FF internal GRT checks on this exact bound database support it.
