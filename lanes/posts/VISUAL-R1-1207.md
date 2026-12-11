# VISUAL-R1 2026-12-07: independent layout review of failing / struggling types

Owner order (verbatim): "if any obviously bad physical design, fix the physical design right now. including increasing channel width, moving register banks, re-arranging the cores in the layout, etc" and "if there are multiple defects, fix all of them in parallel".
Method: read-only dump of the placed/GRT database of each representative (macros, pins per macro side, cell/flop density, script-fixed cells, PG, obstructions) plus the GRT congestion report, plotted and looked at. Every number below is measured from those databases unless marked otherwise.
Images and per-design number files: localhost /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/viz/out/<tag>/ (not on the hub). Each owner received its part by message.

## Common finding (all dies)
Blocks are 2.5-7% utilised in the free area, with 66-91% of the free area empty, and GRT usage is 7-14%. Where routing fails, the overflow sits in 1-4 spots of 50-100 um at a macro corner or in a channel. The cause is local arrangement, never lack of area. Adding layers helps over-macro crossings only.

## 1. S81 slice leaves (owner S81-BLOCKS a3a7689c2f17ea06d)
Rendered: t3 t7 t9 t11 t14 t24 t46 t53 t55 t56 t66 t73 t75, kv_leaf t3, routed t42 (reference). All 64 leaves use the same 27 macros (601k um2, 31-34% of die); the arrangement differs per type.
- D1 vn_a/vn_b pin face to hcpost lane array channel too narrow and full of flops. t9: vn_a east face x=1108, y 398-562, 819 M4 pins; lanes at x=1180 (72 um; t66 45, t56 41, t73 and kv t3 54); flop column x 1140-1155 at density 0.9-1.0; overflow H 3,285 V 14,113 at corners (1108,562) (1108,398) (1180,481) (1180,509) and in the 28 um lane slot y 481-509. t56 34.5k at x 1041-1134, y 650-784. t66 x 1116-1176, y 560-735. FIX: channel >= 150 um, lane slots >= 60 um, flop column >= 20 um off the face at <= 50% density. Types seen: t9 t66 t73 t56 kv_leaf t3.
- D2 SRAM 512x128 ringed by fixed register rows 2 um from its long edges, flop pile on the pin end, 10-14 um from another macro. t11: SRAM x 358-527, y 777-806; V overflow 20,750 at x 327-438, y 760-808. t3: 15k at x 958-978, y 529-549. FIX: >= 60 um clear at pin ends, >= 30 um on long sides, registers fanned in front of the pin ends (>= 150 um spread, <= 40% density). Ring is in every leaf.
- D3 macro channels of 6.5-17 um with 194-2,143 pins facing. ve_m|ve_s 8.64 um / 773 pins: t3 t11 t46 t55 t56 t66 t75. vs|ve_m 17.28 um / 2,143: t11 t46. Others: t9 t7 t53 t14 t73. Routed t42 has none under 43 um. FIX: placer rule, >= 60 um where a pin face looks in, >= 30 um otherwise.
- D4 script-fixed L-shaped bank 2 um from ve_m corner (t66: x 310-350, y 1020-1200; hot bin 349 at (354-359, 1106-1111)). FIX: banks >= 50 um from macros.
- D5 cell clumps at density 0.85-1.1 beside pin faces (PLACE_DENSITY 0.25 on a 3-5% block). FIX: partial blockage (0.3-0.4) in a 15-20 um band along pin faces and corners; leaf target density about 0.10.
- D6 one vertical layer over macros (macros block M1-M5; M6 13.1% PG, M7 6.6% PG, M8 2,272-2,512 reservation strips = 7.4% of area, 29% of M8 capacity in GRT). t55: V 12,179, 89% over macros at x 438-521, y 655-711. FIX: M9 for signals, drop M8 strips in the 14-layer stack.
- D7 classifier: t46 (34.1k overflow) and t56 (37.0k) are classed NOT-CONGESTED; 59 of 103 evidence dirs carry that class. Not evidence of a good floorplan.
Status: owner replied D1/D3/D5/D6 are going into its widened rebuilds.

## 2. S81 serdes (relayed by S81-BLOCKS to S81-SERDES a53d69741a0968865)
Rendered t3, t13; all serdes share 5 macros. Die 2886 x 1227 um, 88-91% of free area empty.
- S1 decoder SRAMs 36 um from kp4_dchn, pin faces boxed in: t13 u_cmem east face x=1264 (825 pins) vs dchn x=1300 (320 pins); overflow H 14,041 in x 1289-1327, y 798-895. FIX: SRAMs >= 150 um from dchn or below it, registers in front of pin ends.
- S2 dchn flop bank a 40 um band (x 1300-1700, y 850-890) on the north pin face. FIX: spread >= 150 um in y, >= 20 um off the face.
- S3 pma_rxm|pma_txm 10.8-11.9 um apart with 1,091 pins facing; pma_txm north face 0-27 um from the die edge. No overflow measured; detail-route risk. FIX: 60 um both.
- S4 M8 strips 18-19% of the die.

## 3. S81 svc and dsdv_C: NOT INSPECTED
Their job directories were swept between inventory and render. No claim made. Owners per S81-BLOCKS: S81-SVC a1ee72400499d04f0, S81-DSDV a5e943007d09d9101; asked to hold one placed database each.

## 4. S81 columns (owner S81-COLUMNS affd94c22186a5ed6)
Rendered h10_r0_p4 flat (epyc8, 4_cts, M2-M8). h9_r0_p3 NOT inspected (swept). GRT overflow 56 only.
- C1 bf16_half abutted to bf_col3_c at 0.00 um with 936 pins on the touching faces, x=968.7 and x=328.4, y 561.6-656.6; nets of those pins are 17-30 um long, bf16_half blocks M1-M5. FIX: 30 um channel on both seams, or prove exact abutment pairs.
- C2 flop strips at density 0.9-1.19 in ~10 um bands on rom_elem south pin faces (y ~1000 and ~215). FIX: 30-40 um bands, <= 50%.
- C3 east strip x 1130-1440: ~30 small macros, 43-56 um gaps with 1,100-1,700 facing pins. Widen to 80-100 um if detail route stalls there.
- C4 M8 strips 7.4%, M6 PG 12.7%.
Affected: h10_r0 family; likely the same macro set in h9/h10 r0 p1-p6 (not checked).

## 5. KV (owner KV a19d824c451218062; PC now KV-PC a21a151fce7d17dd6)
- PV kv3_pv_v12e (14 layers, GRT overflow 9): P1 landing macros 8.3-14.5 um from pin faces (cland_w523 at x 752-837, y 536-590: 2,185 pins into 8.84 um below, 1,576 above; cland_w259 at (52,233) 8.27 um / 1,921; cland_w257_ew 12.1 um / 1,292). FIX: >= 40 um, open the pair-row gap 77 -> 150 um. P2 join_t 25.9 um under a pv_pair face, 2,687 pins. FIX: >= 80 um around joins. P3 pdram SRAMs 10.8 um apart. P4 233 bins over 0.85 density.
- PC kv3_pc: no obviously bad arrangement. Overflow 252 on one pcc west face (x 664-674, y 1085-1130). pcf|pcc channel 34.56 um / 597 pins, fully blockaged in the head quadrant (x 153-188, y 248-515). M8 strips 14.8%.
- hub Ei/Wo (3_place, no overflow yet): Ei two cland_w1119 23.8 um apart / 2,287 pins (x 175, y 199-343); Wo SRAM pin ends 13.2 um apart / 819 pins (398.6,127). FIX: 60 um / 40 um.
- hg (routed): landing macros 8.2-8.6 um from head_eighth faces, 1,106-1,112 pins. Routed anyway on 14 layers; not a blocker.
- hgi v6-v8: not rendered in time. Lead from GRT logs only: v7 M7 capacity 24.2M vs 35.0M on v3 (-31%), M6 19.5M vs 21.8M. Find what blocks M7.

## 6. QC sle_ctl (owner QC af4ed81a0c4568ef1)
- Q1 all overflow (H 1,198 V 1,352) in x 396-452, y 408-433 = south-east corner of u_u_tap (x 142.6-445.0, y 414.7-544.3; 2,634 M5 pins south, 460 M4 pins east, both to the corner). FIX: 25 um blockage at the corner, 20 um partial blockage on both faces, south loads spread under the full 302 um face, east loads east.
- Q2 M8 strips 19.2% of the die (highest seen).

## 7. HEAD hd_lep0N (owner HEAD-BLOCK a4dd31d5df15af168)
Geometry only (no congestion report beside the database).
- H1 32x128 SRAMs pin end to pin end at 2.4-3.5 um, 397 pins facing: (850.0,596.2) (904.2,550.8) (676.5,589.7) (849.4,550.8) (339.6,667.5). FIX: >= 40 um or stack vertically.
- H2 512x128 SRAM 14.0 um under the upper lep_pair south face (x 690.7-860, y 832.7-846.7; 1,116 pins). FIX: >= 60 um.
- H3 35 SRAMs + 53,881 fixed cells + all east-west traffic in a 335 um band (y 510-845). FIX: band about 600 um, move edge-facing SRAM groups to the side channels.
- H4 fixed banks on the east edge within reach of the lep_pair east face (x=925): keep >= 20 um off.

## Side effects of this review (reported to FLEET acc4ad528c9cdbb20)
Four empty root-owned directory chains were created under ot-jobs when my render container mounted result paths of jobs that had just been swept (epyc8: svc_hi_dsdv_svc_rs__t2_att-...-1796660661, col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-...-1796666809; intel2: svc_hi_dsdv_svc_rs__t4_att-...-1796675779, dsdv_slice_c1x_C__t10-...-1796641184). I cannot remove them without sudo. Runner fixed. One runaway `find /srv` of mine ran ~1 minute on epyc9 and was stopped. Render scratch is in ~/tmp/visual-r1 on intel2, epyc7, epyc8, epyc9, epyc13, epyc14.

## Corrections after owner replies (17:35 PST)
- Limit of the "pins facing" numbers in this whole report: they are the totals of connected pins on the two macro sides that bound a gap, not the pins inside the overlapping span. They are an upper bound. Where the pins sit away from the overlap, the gap is harmless.
- H2 WITHDRAWN on that ground (HEAD-BLOCK): the lep_pair pin spans are x 149-546 (upper south face) and x 525-922 (lower north face); the 512x128 SRAM at x 691-860 is not under the upper pins, and SRAMs block only M1-M4 while those pins are M5/M7.
- H3 not taken by HEAD-BLOCK: it states the block cannot grow (no die room) and about 220 fixed die clock tap pins ring the macros. Whether the HEAD die may grow for this band is a COORD / DIE-ASSEMBLY decision (owner rule 4 allows growth); not checked by me.
- H1 and H4 accepted by HEAD-BLOCK (small SRAMs respread to >= 40 um between pin ends; 20 um pair-edge keep-out).
- The overflow locations and amounts in sections 1, 2 and 6 come from the GRT reports and do not depend on the pin-count limit. D3, S3, C1, C3, P1, P2 and the hub/hg items rest on side totals and should be checked against real pin spans before a channel is widened for them alone.
