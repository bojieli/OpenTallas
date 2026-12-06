# S81 DSDV closure recipe

All types retain the 833 ps clock. This recipe uses the FormG2g census and the existing private kits. It is a per-type build and qualification procedure. Each type needs its own measurements and physical artifacts.

| Types | Start from | First repair to evaluate |
| --- | --- | --- |
| `dsdv_slice_lepe_nh_mus_LP__t1` | NH native detail route on epyc13, with both landing-macro `ck_k` access shapes narrowed onto track | Apply geometry-matched timing substitutions only where exact-route TT or internal FF require them. |
| `dsdv_slice_lepe_mu_LP__t2`, `dsdv_slice_lepw_mu_LP__t2`, `dsdv_slice_lepw_mus_LP__t2` | Each type's most recent compatible routed checkpoint, or native GRT checkpoint with complete guides | Resolve pin-access defects against the actual child pin-purpose geometry. Tailor TT/FF fixes to the extracted paths for that type. |
| `dsdv_slice_lepw_mu_C__t1`, `dsdv_slice_lepw_mus_C__t1`, `dsdv_slice_lepe_mu_C__t1`, `dsdv_slice_lepe_nh_mus_C__t1` | Per-type powered rebuild. Use the private lepw_mu_C PG bring-up as the first C reference. | Replay the macro PG jog. Bring the xg ring-router region to the actual macro pin face and preserve each configured region through the balancer. Check the stream ROM to control paths and half-cycle ring paths on extracted RC. |
| `dsdv_slice_c1x_C__t1/t3/t4/t5/t6/t7/t8/t9/t10`, `dsdv_slice_c3x_C__t1`, `dsdv_slice_iq_C__t1`, `dsdv_slice_kv512_C__t1` | Per-type powered rebuild. Use c1x_C t9 D1/D2 for the SRAM-read and stream-ROM path classes. | Compare the D2 ROM reseat to D1 with routing and RCX. For a remaining stream ROM to controller miss, stage ROM output and carry selects, config, go and gather across the same additional edge. Price the new edge in the static calendar and verify the original capture order with frame and mutant benches. |

## Build and qualify each type

1. Seal the exact bound RTL, tool and container revision, macro views, SDC, and current tap-to-endpoint map. On C kits, confirm the PG jog applies to each intended macro and run macro reach/power checks after PDN and against the routed database. Carry the region freeze fix from `25bdd4138c7`. The lepw_mu_C region's old hashed instance name failed on another bind, and the exact-cone center mode failed its floating-point area comparison. The fixed-region replay used actual names and explicit boxes. DSDV-PG measured its stronger CODEX-Q-derived control with only xg_ring_router fenced. Treat delivery fences as a per-type trial. DSDV-PG's pg3 and pg4 compare a fence reaching the macro top and a fence also covering the east-face pin strip. Their larger pre-route setup targets are repair inputs for a routed test.
2. For D1-style builds, check the generated kit and synthesized netlist for the SRAM-read stages, delivery stages, exponent stages and reset stages. The D1 c1x_C t9 kit used a pinned RTL source tree because editing only the bind launch tree silently missed the XS4 closure file. SVC2 measured 12,528 RDQ flops in that kit and verified the +2-edge frame displacement on one phase. Preserve the matching calendar consumer when that option is enabled.
3. Route the actual powered kit from native guides. Read the terminal `detailedroute__route__drc_errors` field from its `5_2_route.json`. Require zero. If a macro access shape is blocking, prove the revised track intersects the signed child pin and leaves the remaining geometry intact before restarting DRT. The NH edit was specific to the two landing macros in that kit.
4. Extract the routed database with the pinned RCX model. Measure the actual propagated TT and FF endpoint paths and regenerate keyed tap rows on that exact database. Use TT setup threshold -42 ps or better and internal FF hold at least 0 ps. Report the excluded input-start paths separately for the parent. When replacing a Vt master, verify LEF pin and OBS geometry, instance pose, signal and supply binding, and full exported route equality. Generate and verify fresh SPEF for each candidate.
5. Run fresh `drt::check_drc`, all-layer signal/PG short scan, and merged DRC against filled GDS for every logic child. Report the fresh DRC count and require zero short pairs. Allow an empty layout only for identified ROM, generated SRAM, or PHY/PMA masters. Track new merged markers against the appropriate parent and child baselines.
6. Export the routed ODB, DEF, netlist, SDC, SPEF, layout and timing views with hashes, per-corner tap rows, PG receipt, router JSON, fresh DRC and short-scan receipts, merged verdict, and equivalence status. Check evidence for the same route and type before posting a sign-off.

SVC2's lepw_mu_C balancer repair measured **ESTIMATE** TT -97.57 ps at legal placement with ideal clock. D1 c1x_C t9 measured **ESTIMATE** TT -271.09 ps at placement with ideal clock and had a stream ROM to controller worst path. Neither number supports sign-off or a decision on the D2 reseat. The 16 C types still require powered route certificates.

DSDV-PG independently measured floorplan macro PG reach on lepw_mu_C t1, c1x_C t9 and c1x_C t3. The first two each passed with 47/47 macros and 4,893/4,893 supply pin shapes. That result establishes the jog procedure for these three layouts. The other 13 C types need their own kit measurements. Whole-database supply binding needs its own census even after macro reach passes. The native NH route had 1,490 open standard-cell supply terminals alongside its 29/29 macro reach pass.

DSDV-PG's lepw_mu_C control measured **ESTIMATE** TT -79.36 ps after CTS repair with placement RC. All 16 endpoints below -42 ps belonged to the half-cycle ring-router interface in that check. Its repair experiments should reach detail route and RCX before the region or margin change is lifted to another type.

## NH clock landing evidence

The zero-router-DRC NH native route used a 24 nm parent M5 clock wire and a matching narrowed LEF abstract for the landing macro. Each original child GDS still had a 48 nm `ck_k` boundary pin box, which created two M5.AUX.3 markers at each of the two placed landing interfaces. The standalone width extension removed the bends in local replay and introduced V4.M5.AUX.2 and M5.S.1 markers.

The private child repair matches the existing 24 nm child route and the parent abstract by narrowing the one `ck_k` M5 pin rectangle. It preserved the whole routed child DEF outside that rectangle. Independent child RCX produced identical SPEF except for the date. The regenerated child GDS removed the four seam bends and two inherited child V4.M5.AUX.2 markers across the paired local clips, with zero added markers. Use the repaired child layout and its exact view together in the full merged check.

## C-type power precheck split

DSDV-PG's static FormG2g precheck identified seven C types whose mirrored xr core fails the current power jog check. They are c1x_C t4, t6 and t10, plus kv512_C t1, lepe_mu_C t1, c3x_C t1 and iq_C t1. Qualify the orientation-aware macro jog on an exact MX kit before lifting it across those seven. A c1x_C t4 sweep of ten y positions retained the MX failure. R0 made those seven pass the static jog check, but rotating xr also changes the required pin faces and needs its own floorplan and route review.

The other nine C types carry R0 xr and passed the static precheck only with the floorplan-jog assumption. Require measured floorplan and final PG per kit. DSDV-PG owns the MX-jog qualification and the lepw_mu_C timing experiments.

## Signed reference

NH `dsdv_slice_lepe_nh_mus_LP__t1` passed the 833 ps race checks. Exact own-route RCX, propagated clock measurements and the full FF internal census gave **EXTRACTED** TT setup -37.73 ps and internal FF 0 violations (0.00 ps nonnegative census floor). Native 5_2 router DRC is zero on the preserved route, the fresh final checker reported 1,135 markers with zero Short markers, and the independent final all-layer scan found zero shorts over 167,909,791 shapes. Full merged DRC passed with four filled logic instances and zero new hard-core, parent or unchecked markers. The signed manifest names the routed artifacts and exact fingerprints. Equivalence is PENDING.
