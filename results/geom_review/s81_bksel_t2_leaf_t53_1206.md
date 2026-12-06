# S81 bk_sel t2 and leaf t53 checkpoint review, 2026-12-06

## bk_sel__t2

Viewed floorplan.png, density.png and paths_zoom.png from epyc7:/srv/opentallas-scratch2/claude/noprog-review/smell_review/dpkit-bk_sel__t2-849989-4_1_cts-1206-1045PST. The images use 3_place despite carrying the stage 4_1 CTS alert. Five large cores form a staggered row. The central pair of small cores and the lower returns concentrate traffic across the narrow lower channel. The hold overlay draws fast macro-facing lanes and long lower-face paths. The drawing shows clock tap placements and continuous depicted vertical stripe corridors but cannot establish connected PG. No abutment-pin mismatch is visible at this scale.

FAIL for a fresh route of this form. Epyc7 kit bk_sel__t2-route-loved-redfish-566268-1796576474/work logged TT setup -1.44 ps after repair (+40,652 cells) and then FF hold -59.91 ps across 6,839 ends before FF repair. There were 6,277 cross-tap ends (worst -28.85 ps), no same-tap ends, 562 port-out ends (worst -59.91 ps at cland_fstart_out_xtier_o0[0]) and one port-in end. A successor should target the affected cross-tap launch/capture cohorts and locally seat or balance the forwarded output, with the endpoint families checked independently. The inherited run was already executing FF repair.

## ot_s81sl_leaf__t53__clb66fa5cb

Viewed floorplan.png, density.png and paths_zoom.png from epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/LEAF-REG/ot_s81sl_leaf__t53__clb66fa5cb_1206141143/gen/ot_s81sl_leaf__t53__clb66fa5cb/vis_review/place-gp-1206-1030PST. The west ROM wall leaves a narrow north-south run beside both VN macros. Setup flight lines repeatedly cross the same VN_A/VN_B/SRAM junction. Opposite face pins number 13, fanout spread is 1176.8 um, and peak local density is 0.905. The clock row passes through the center of the leaf and the stripes are depicted, but the image cannot establish PG continuity or clock insertion.

FAIL for a fresh route of this form. The worst ideal-clock placement setup estimate is -4831.297 ps. One write-valid register u_u_lf3_u_vp_u_wv.genblk1.g_line.line[38] feeds the hw_d_q group through the same inverter (+2253.829 ps) and per-bit NAND branches (+3063.709 ps on bit 147). Test a physical write-valid fanout split by destination bank and local receiving seats. The existing NPX row affects the NORM output seam and is a separate path. Compare the two changes using the same placement/propagated CTS checkpoints before assigning any benefit.
