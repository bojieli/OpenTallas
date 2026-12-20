# PR-REVIEW-V4NE-P18-1220 -- independent review of c5_v4ne_p18v 3_place.odb (read-only)

VERDICT: APPROVE (release HOLD_ROUTE). No blocking defect. Four non-blocking notes (N1-N4).

Subject: kv3_pv_v4ne, kit c5_v4ne_p18v, epyc10 .../c5_v4ne_p18v/gen/kv3_pv_v4ne/run/results/asap7/dp_kv3_pv_v4ne/base/3_place.odb
- sha256 of my copy = 1516b8265bf2808a9a283aedca247bec17cfb29f815582a08dfb3ed30e1d048c (EXTRACTED; equals the posted sha).
- Comparator: c5_v4ne_p14 3_place.odb (epyc14, control, same image 0ccf995a, GRT 27,593), copy sha e18ba0b8...db0b (copy verified equal to source). Chosen because the lane's own 4_cts measurement of the 12,220-marker failure came from this kit.
- Method: openroad (image openroad/orfs:asap7lock-ot6-e13-0ccf995a) read_db on COPIES under /srv/opentallas-scratch2/claude/rev_v4ne (canary 7 s), via ot-run --mem 24 --threads 4 --hosts epyc10. Nothing launched, HOLD_ROUTE untouched.
- Density metric: std-cell bbox area (incl. taps/fill) assigned by cell centre to 20x20 um windows, x 0-650, y 1360-1520.64 (288 windows). Macro area not subtracted.

## Registered claims
| Claim | Result |
|---|---|
| d1 macro at (449.28, 1423.44) | EXTRACTED: placed lower-left (449.292, 1422.876), MX, LOCKED; bbox 449.292-554.268 x 1422.876-1478.604. This is exactly the generator's macro_place.tcl line (-location 449.2920 1422.8760). Differs from the plan number by (+0.012, -0.564) um; the x offset is the same as the unchanged twin (17.292 vs 17.28). See N1. |
| strip to top edge 41.47 um | EXTRACTED: 42.036 um (1520.64 - 1478.604); old 26.340. +15.696 um, 0.56 um better than claimed. |
| "no longer packed" | EXTRACTED, partly: window density in the strip is low (max 0.426, mean over the 60 R1 windows 0.051), but 6,273 cells still sit above y=1480 in R1 (old 6,824), mostly the u_cland_reader_start_i_vport_W_N_vo_d1_* landing stages tied to the 653 top-face pins. The strip is wider, not empty. See N2. |
| station u_ist_o_vport_W_N_vo_d2_0 at (316.008, 1409.94) below macro row | EXTRACTED (cluster level): the 3,094 instances whose names contain u_ist_o_vport_W_N_vo_d2_0 have centre bbox x 267.3-544.2, y 1201.9-1415.7, centroid (444.4, 1370.8); all below the macro bottom (1422.876), closest 7.1 um under it. Old: y up to 1516.2, centroid (463.2, 1435.0), 3,192 instances. I did not isolate the single station cell, so the exact coordinate is not independently confirmed. |
| twin at (17.28, 1438.56) unchanged | EXTRACTED: placed (17.292, 1438.572) MX, bbox 17.292-122.268 x 1438.572-1494.300, identical to old (top gap 26.340). |
| no new macro or halo overlaps | EXTRACTED: 25 macros, 0 macro-macro bbox overlaps; 0 cells with centre inside any macro bbox in the region scanned (x<650, y>1360); the odb carries no per-instance halos (halo = (none) on all 25); the kit halo is DIE_BAYS_MACRO_HALO_UM 4.0 (die_bays_halo.json), and the smallest macro-macro gap is 21.8 um (pdram_0/pdram_2, same in old), so 4 um halos cannot overlap. d1's nearest macro is 213 um away. The halo check is by that arithmetic, not by an odb halo object. |
| die outline = plan | EXTRACTED: DIE 0 0 2160.0 1520.64, CORE 4.32 4.32 2155.68 1516.32; plan_overlaid.json partition_types.kv3_pv_v4ne.outline_um = [2160.0, 1520.64]; config.mk DIE_AREA identical; old die identical. No growth. |

## Distances (um, EXTRACTED)
d1 (new): top edge 42.036, left 449.292, right 1605.732, bottom 1422.876; to twin 327.0 (x gap); to pvg1_p2 213.3 (y gap), to pvg1_p3 217.5; to pv join g1_j 645.
d1 (old): top edge 26.340, same left/right; bottom 1438.572.
Twin: top edge 26.340, left 17.292 (unchanged). Other macro-macro gaps below 40 um: only the pdram group (21.8-32.2) and cland pvw_d2/d3 22.46, all identical to old.

## Density (20x20 windows, x 0-650, y 1360-1520.64)
| | new p18v | old p14 |
|---|---|---|
| windows above 0.8 | 0 | 0 |
| above 0.6 | 0 | 0 |
| above 0.4 | 2 | 4 |
| max | 0.426 at (540,1500) | 0.523 at (520,1500) |
| R1 (399-570 x 1425-1540, 60 windows) max / mean | 0.426 / 0.051 | 0.523 / 0.068 |
| R1 cell count / area | 7,364 / 1,048 um2 | 9,239 / 1,410 um2 |
| cells in the 20-um-window grid | 42,828 | 44,222 |

The top-edge row (y 1500-1520) holds the maximum in both runs.

## Prediction (ESTIMATE; routing not tested)
M9 GRT 4,000-6,000 with falsifier R1 > 5,000 is plausible, not demonstrated. Placement evidence for: strip +60% wider (26.3 -> 42.0 um); the 3,094-instance station chain left the strip (old reached y 1516, new max y 1415.7); R1 cells -20%, area -26%, peak density -19%; no new hot window anywhere in the band. Evidence against going lower than the prediction: the 653 top-face reader-start stages are still in the strip (6.3k cells) and the twin strip is unchanged at 26.3 um (the lane's 16% share). Unknown: the moved station now sits 7 um below the macro, so the nets that used to cross the macro vertically from the station above may now cross it from below; that is a routing question the placement cannot answer. The old R1 share was about 82% of 12,220 markers; a 4-6k result needs roughly a 75-80% cut in R1, which is a large drop for +15.7 um and one relocated station. I would rate 4-6k as the optimistic half of the plausible range, with 6-10k not surprising (ESTIMATE). Do not read a result between 5,000 and 10,000 as a placement fault.

## Non-blocking notes
- N1 (EXTRACTED): d1 y is 0.564 um below the plan number (1422.876 vs 1423.44), and five other cland macros (pvw__u_TNQN_N_rN_b_d1/d2/d3, astk_E, astk_W) sit 0.96 um higher in y than in p14 (e.g. 17.868 vs 16.908), with no plan change claimed for them. The twin and ft0 did not move. macro_grid_snap.json has no cland entries, so I could not find the cause. Sub-micron, likely a generator rounding difference between p14 and p18 gen pins; the lane should state the cause.
- N2 (EXTRACTED): "no longer packed" should read "wider and less dense", see above.
- N3 (ESTIMATE): the density scan covered only x<650, y>1360; the overlap and cells-in-macro checks cover macros everywhere but the cells-in-macro scan only that region.
- N4 (EXTRACTED): the station coordinate is confirmed only at cluster level (above).

Reviewer: independent read-only lane. Scratch: epyc10 /srv/opentallas-scratch2/claude/rev_v4ne (removed at the end). Requested action for COORD: remove /tmp/kvpvr_resume/c5_v4ne_p18v.HOLD_ROUTE (the lane owns the removal).
