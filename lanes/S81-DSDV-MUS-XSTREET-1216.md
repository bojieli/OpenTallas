# S81-DSDV-MUS-XSTREET: x-street widening geometry for dsdv_slice_lepw_mus_C__t1 (HELD, not launched)

Written 2026-12-15 18:36 PST / 2026-12-16 02:36 UTC by the stood-down CHANNEL-ENLARGE lane at COORD request. Nothing launched, no kit built.
Status: HELD by COORD. Trigger = mus_b1/b2 fail to clear the V over-core cuts (1/3/4/5), OR Arm B (mus.wide)
routecut shows the V trade (H falls while V stays >= 10253, its own 51.84-pitch baseline).

## Why this lever
12-14 routecut (epyc9 S81-DSDV-EXEC/mus, run/reports/.../routecut/routecut.txt): FAIL H 3583 V 7148, 7 cuts.
V is 2x H; cuts 1/3/4/5 are V pinches over g_bank[*].g_mac[3].u_mem and u_xr. Arm B is y only (H remedy).
The street the V traffic uses is the x gap between SRAM columns: pitch 146.88, macro 94.824 x 41.064
(ot_sram_1r1w_128x256_m1_r2c2) => x gap 52.056 um. No running arm touches it.

## Source geometry (read-only, epyc9:/srv/opentallas-scratch2/claude/S81-DSDV-EXEC/mus/dsdv_slice_lepw_mus_C__t1)
- DIE_AREA 0 0 1512 1226.88, CORE_AREA 4.32 4.32 1507.68 1222.56; 47 macros in macro_place.tcl.
- SRAM g_mac columns at x = 77.76 + k*146.88 (k=0..3): 77.76 224.64 371.52 518.4; col-3 right edge 613.224.
- East block (in the array y band): u_eg_u_nk 656.748,976.332 (129.6x146.88); u_eg_u_gg 674.028,777.612
  (259.2x155.52); u_eg_u_nh 1244.268,518.412 (129.6x146.88); u_xf cp_0/cp_1/u_f at x 959.052 and cp_2/cp_3
  at x 1235.532 (181.44x190.08).
- Not moved: u_xr 613.548,354.396 (207.36x164.16, below the array), u_cap, the 7 ROMs at y 103.692, the u_em rows.
- Sizes come from kit_plan.json hard_cores/contents outline_um. The checker passes the BASELINE at 0 issues,
  47/47, which validates the size mapping.

## Transform (x only, so it composes with Arm B y re-pitch)
1. SRAM column k -> x = 77.76 + k*P (P on the 4.32 lattice). y unchanged.
2. Rigid east shift dx of {u_eg_u_nk, u_eg_u_gg, u_eg_u_nh, all u_xf} = smallest 4.32 multiple giving
   >= 28 um from SRAM col-3 right edge (ADV SLOT_MIN; warn-only, used here as the street floor).
3. Outline: keep the old east margin (safe form), or grow only to fit (minimum form).

## Variants (full pairwise overlap + in-core check over all 47 macros)
| P | x gap | col-3 right | east dx | far macro edge | W (keep margin) | dW | overlaps / out-of-core |
|---|---|---|---|---|---|---|---|
| 146.88 (base) | 52.056 | 613.224 | 0 | 1416.972 | 1512.00 | 0 | 0 |
| 164.16 | 69.336 | 665.064 | 38.88 | 1455.852 | 1550.88 | 38.88 | 0 |
| 181.44 | 86.616 | 716.904 | 90.72 | 1507.692 | 1598.40 | 86.40 | 0 |
H stays 1226.88 in all variants.
CORRECTION: my earlier figures to COORD ("pitch 180", "slot ~1611.36", "+99.36") were rough and are superseded.
180 is off the 4.32 lattice; the checked numbers are the rows above.

## KEY FINDING 1: P=164.16 needs NO outline change
Far macro edge 1455.852 < core right 1507.68, so it fits the current 1512 x 1226.88 slot. The east margin
shrinks from 90.7 to 51.8 um. With W held at 1512 there is no OUTLINE MISMATCH, no die_plan/gen.py plan row,
and no stranded abutment pins. The plan-row blocker applies only to P=181.44.
The no-growth form is the one to try first. It is a lane-local macro_place.tcl edit, the same class as Arm B.

## KEY FINDING 2: P=181.44 lands 1117 feedthrough bit sites inside a u_xf block
ft_slots[0] holds 2288 bit sites at x 1194.48-1222.56, y 4.32-953.64. They lie between the u_xf column pairs.
- east dx 0 or 38.88: 0 sites inside any moved u_xf block.
- east dx 90.72: 1117 sites inside u_xf cp_0/cp_1. So the ft strip MUST ride +90.72 with the block, to
  x ~1285.2-1313.3. That fits between cp_0/cp_1 right (1231.21) and cp_2/cp_3 left (1326.25), with
  ~54 um west and only ~13 um east clearance. That is tight; re-check against the kit ft_bit_sites.tcl.

## Pins (P=181.44 only, if grown)
io.tcl holds 15308 place_pin lines (the owning lane quoted 15100). E-face (x >= 1500): 2217. N-face
(y >= 1220): 4929. An x-only growth moves only the E-face pins, +dW in x (leaf_refloor.apply_kit io.tcl rule).
The N face is untouched. The E-face move still changes abutment, so it is an owed plan row
(OWNER 12-13: OUTLINE MISMATCH counts at stage 1 with an owed-plan-row mark).

## Build recipe when triggered
- Base kit: whatever wins the y question. If Arm B lands, apply this x transform ON TOP of mus.wide
  macro_place.tcl (it is x only, so the y re-pitch is preserved), and re-run the 47-macro overlap check
  on the combined file first.
- Files: macro_place.tcl (SRAM x + east dx), and for P=181.44 also config.mk DIE_AREA/CORE_AREA,
  io.tcl E-face pins, ft_bit_sites.tcl, plus every east-block rider (istations, landing, reset/clock taps).
  Use the leaf_refloor.apply_kit file list as the checklist (tools/die_plan/leaf_refloor.py:223); its core
  matching is plan-driven and will NOT find these SRAMs (they are contents, not hard_cores).
- TRAP: do NOT edit the plan contents origin_um. The kit macro_place.tcl does not derive from them (plan has
  g_bank[0].g_mac[3] at y 630.732, kit at 656.652; plan is a 3-column stack, kit a 4x6 grid), and
  dsdv_rebuild_kit.py copies macro_place.tcl rather than regenerating it. A plan edit has zero effect.
- TRAP: no tcl fix step with an OT_S1 guard. After the run, grep the stage logs for a skip line and confirm
  the 3_place.odb macro origins actually moved before trusting any routecut number.
- Probe with OT_ROUTECUT=stop (verdict after place, ~2.5 h); continue to GRT only on a clear improvement in V.
