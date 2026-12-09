- 2026-12-08 14:15 PST RESULT [HEAD-BLOCK -> COORD, HEAD-FIX] Measured LEP0N actual 4_cts ODB around M9 GRT hotspot (989,301)–(1032,344) um. Existing stage:pout_s3 register reservation overlaps the hotspot and the input ring. Reviewed epyc9 HEAD-LEP0N13/pout-seat-1208/results/geom_review/pout_reseat_review.png and moved the unchanged output-bank reservation to (997.38,224.64)–(1033.38,248.64). Across 2,208 actual connected legs, rigid projection gives worst 247.771 um and no new over-405 um leg. Private M9 placement submitted, zero added cycles. Existing epyc9 original route continues independently.
2026-12-08 17:35 PST [HEAD-BLOCK] handoff taken (hd_lep0N). Base arms ENDED over limit: E13 21,991; E9 A9 stopped by overflow gate ~29k. Live: epyc9 HEAD-LEP0N13/pout-seat-1208 (4,085 it8, best 2,175 it7), rx-write-seat-1208 (11,747 it5). New structural arm ringspread-1208 (from pout-seat 3_2): lepk_i0 + coll_i3 ring spread 2.0, coll_i3 band widened west to x 900, 45 % density cap x 300-450 y 560-780 during global place only; PLACE first (oth-ubuntu-326675-1796780084), image review before GRT. Hotspots from congestion rpts: lepk_i0 ring x 960-1071 y 256-512, coll_i3 ring y 832-896, x 320-448 y 576-768 (95-98 % of overflow in 10 64-um bins).
## PLACE-HEAD handover from HEAD-BLOCK (hd_lep0N), 2026-12-08
Owner 12-08: PLACE-HEAD (Fable) owns hd_lep0N placement design. HEAD-BLOCK keeps running/watching the live jobs, makes no new placement variants.

### Target
M9 only (signal+clock M2-M9), 13-layer tech, GRT total overflow < 1,000 (gate stops route above it). M11 only after an M9 physical fix failed and listed in M10-M11-EXCEPTIONS.tsv. Move things apart, never change pitch. Growth within die slot/reticle OK (private plan; die stays on the abutted plan 24ed59fea755).

### Arms (all under /srv/opentallas-scratch2/claude)
- epyc13 HEAD-LEP0N13/build2: base kit (taller+respread). GRT ENDED 21,991. Preserve (disk slow/failing).
- epyc9 HEAD-LEP0N13A9/build2: same base. Stopped by overflow gate (~29k at it9).
- epyc9 HEAD-LEP0N13/pout-seat-1208 (Codex): pout_s3 stage band moved out of lepk ring. GRT running: it7 2,175, it8 4,085.
- epyc9 HEAD-LEP0N13/rx-write-seat-1208 (Codex): pout + RX write registers reseated. GRT running: it5 11,747.
- epyc9 HEAD-LEP0N13/ringspread-1208 (HEAD-BLOCK, from pout-seat 3_2, launched before the owner's order): lepk_i0+coll_i3 ring pinslot spread 2.0, coll_i3 band widened west to x 900, 45 % partial blockage x 300-450 y 560-780 during global place only. PLACEMENT running; untested.

### Hotspot evidence (congestion reports, run/reports/asap7/dp_hd_lep0N/base/congestion-*.rpt; 64 um bins)
95-98 % of overflow in the top 10 bins in all three kits.
- Base (A9 congestion-10, 12,327 gcells, H 81 %): ALL lepk_i0 ring: x 960-1088, y 256-512 (bins 0.22/0.18/0.14/0.12/0.11/0.11/0.07). Nets: u_cland_lepk_i0 logic, u_dsel y_c / g_srep, lepk_i0[], u_io g_pout qd.
- pout-seat (congestion-5, 4,653): x 1024-1088 y 320-384 (.19); y 832-896 x 1024 (.18) + x 960 (.08) = coll_i3 ring; x 320-448 y 640-768 (.14/.11/.10/.09, mostly V).
- rx-write-seat (congestion-5, 8,451): x 1024-1088 y 320-448 (.48), y 832-896 (.21), x 320-448 y 640-768 (.12).
Cause (estimate): pin-slot ring placement packs lepk_i0 (6,437 flops, band x 935-1054 y 256-511) and coll_i3 (3,043 flops, band x 974-1054 y 854-941) at spread 1.0 from the E edge.

### What was measured to fail (do not repeat)
- lepk spread 2.0 with pout_s3 still inside the ring: OT_CLAND BAND FAIL (pout-seat moved it).
- coll_i3 spread 2.0 in its 80 x 87 um band: dsel_cone no legal site.
- Respread macros over reserved stage rects: band fail (21 rect rows had to move; landing_placement.tcl).
- die_bays hard blockages inside a ring band fail global place: kit lifts them (ot_bays_lift.tcl) and restores (ot_bays_restore.tcl).
- 14-layer old layout routed with M12; ladder M9 was far over on the old block.

### Layout facts
Outline 1071.36 x 1667.52 (private plan die_plan_private.json, epyc14 HEAD-LEP0N13; builder stretch_lep0N.py + r2/repair_reservations.py + relayfix.py + landing_remap + wrapper republish). Upper pair y 1105.92-1598.4, lower pair y 17.28-509.76, both x 146.88-924.48. Small SRAM pin-face gaps min 36.5 um. Open long legs (reg to rx SRAM wd_in, pre-CTS): 415-674 um on 6 of 20 banks. HEAD-3/HEAD-4 east/north banks not fixed in the base. 49 die clock spots occupied (ot_bays_skipped.tsv). Review rule (Codex handoff): look at the actual placement image before GRT (receipt results/geom_review/grt-from-place.md).
2026-12-09 07:42 PST [HEAD-BLOCK] +103.68 (1071.36 x 1512.00) arm STOPPED on DIE-ASSEMBLY decision (+259.2 north; the 104 um is seal ring). Parked, unusable private plan only: epyc14 HEAD-LEP0N13/v5-h1512 (macro overlap 1 in the SRAM respread for the 441 um band, no G0, no kit). stretch_lep0N.py takes H as 3rd argument. Live HEAD-BLOCK jobs: none (pout-seat-1208 GRT finished at overflow 6, fallback only).
