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

## UPDATE 12-16 ~03:40 UTC: P=164.16 no-growth variant LAUNCHED (COORD GO), combined with Arm B's y re-pitch
- Kit: epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/mus.xw164/gen/dsdv_slice_lepw_mus_C__t1. Built from the mus.wide
  inputs (no run/); mus.wide itself untouched. Unit oth-ubuntu-124743-1797389857, container dpkit-dsdv_slice_lepw_mus_C__t1-125331,
  goal grt, --mem 64 --threads 16, stage 1. Fresh from synth: the copy has no synth outputs of its own.
- Combined macro_place.tcl: 47/47 macros, 0 overlap, 0 out-of-core; SRAM x gaps 52.056 -> 69.336; DIE/CORE 1512 x 1226.88 unchanged.
  Arm B's copy is kept as macro_place.tcl.armB; the generated original is macro_place.tcl.bak-prewide.
- Large variant (181.44, +86.40 W): still HELD (plan row + ft_slots hazard).

## RIDERS FOLLOW THEIR MACRO: tools/macro_ride.py (sha256 16b10df08647bcca)
epyc10:/srv/opentallas-scratch2/claude/S81-DSDV-XSTREET/tools/macro_ride.py
WHY: leaf_refloor.py (kit_landing / kit_istations) carries riders only for refloors made THROUGH it. A hand-edited macro_place.tcl
bypasses that. Reset taps, reset-tree nodes, landing cells and station seats placed in a street the edit closed end up inside a
hard macro, while the 47-macro overlap check stays clean. Arm B (y re-pitch) and the x-street arm both did this. Found by a scan
for coordinates newly covered by moved macros.
CLI: python3 -I macro_ride.py KIT OLD_MACRO_TCL [--write | --check]. Dry run, then --write ONCE (not idempotent), then --check.
Pass = "VERIFY ...: 0" and --check exit 0. Generic: "old + new macro_place.tcl -> move every covered rider in every kit file".
Rules: on-macro points (macro pins) move with the macro. Points free before and covered after ride RIGIDLY (with the covering macro
or a street neighbour, smallest free move). io.tcl pins (and stack13/pdn twins within 0.05 um) are frozen die contract, legal over a
macro only above its obs_max. Rects rigid; {idx x y} triplets; JSON parsed structurally; comments and .tsv untouched.
Four traps it guards against, each silent:
  (1) pretty-printed JSON splits [x, y] over lines, so a line regex misses every reset/landing contract point;
  (2) reset_taps {idx x y} triplets misread as pairs rewrite an index;
  (3) thousands separators in comments read as points;
  (4) a cell rect centred on a pin must not be frozen with the pin.
Proof: on mus.xw164, 42,434 records paired with their originals, 882 moved, 0 BAD. A negative control (one file un-ridden) fails
with 77 BAD and rc 1.
Users: S81-DSDV-MUS-RACE (Arm B), S81-STREET-STRUCT (adds a floorplan-odb size fallback for macros kit_plan does not size),
CHANLARGE (lepw_mu arms A/B/C).
STAGE-1 NOTE: run_kit.sh sets S1=1 by default. With stage1_fast.on in the kit, 10 hooks self-skip in stage 1 (rst_tree.tcl,
fwdclk_balance.tcl, ...). Stranded reset-tree nodes therefore bite in stage 2, not stage 1. reset_taps.tcl runs, but seats relays
with rt_legal_seat (±80 sites on the 6 nearest rows), so a target inside a macro gets no seat rather than a FIRM overlap.
landing_placement.tcl (FIRM) runs in stage 1.
PRE-EXISTING (not caused by any arm): 7 interior M7 die-spine pin points over u_cap (obs_max M7), e.g. (181.92, 519.072).

## TOOL BUG + FIX 12-16: off-die ride after an outline growth (macro_ride.py -> sha 88812e9e679d0c00)
Reported with a reproducer by S81-DSDV-CHANLARGE (arm_D, dsdv_slice_lepw_mu_C__t1); confirmed independently on a copy of their
files, their kit untouched.
SYMPTOM: on a kit whose outline was grown BEFORE the ride step, a record anchored to the PRE-growth face is interior to the new
outline, so it was ridden by its macro's delta and landed OFF THE DIE, while the gate still printed
"new macro overlap/out-of-core: 0".  Measured: istations site y 1226.88 (pre-growth die top) ridden +103.68 -> 1330.56 on a
1278.72 die.  Root cause: the docstring assumed no outline change; the code did not enforce it.
FIX 1 (no flag needed, catches the class): every record the step MOVES is bounds-checked against the current DIE_AREA, in the main
pass and in --check.  Off-die = hard VERIFY failure, so kits written by the old version are caught on re-verification.  Scoped to
MOVED records on purpose: a naive out-of-core test over a whole kit returns tens of thousands of hits (prose scalars, and face
pins that legitimately sit on the die edge outside CORE_AREA).
FIX 2: optional --prev-die W,H (the pre-growth outline).  An EXACT old-face anchor takes the FACE delta instead of its macro's,
and ONLY for records the step would otherwise move; other old-face records are WARNED, never silently moved.  Auto-detecting the
old outline was rejected: it would guess, and guessing caused the bug.
TWO ERRORS IN THE FIRST FIX, both found by testing, not reasoning:
  - face test as ">= old face" swept up 6613 records already correctly placed at the new face / in the new strip; must be EXACT.
  - letting a face anchor beat a macro for ALL face records would have silently moved 65 non-rider records: out of scope.
ORDER OF OPERATIONS for a growth arm: grow the outline (leaf_refloor face rule, which owns the face) -> ride (this tool, with
--prev-die) -> --check.  This step only ever carries riders of moved macros; the growth step owns face-anchored records.
OPEN, for CHANLARGE: 65 records still sit exactly on arm_D's pre-growth face line y=1226.88 (u_ist_leafdn_o0_3 q[] row x
397.94-577.94, its eq at 487.94, u_lpad_ret_i0..i3 alt rows at x 161.769/175.449/188.409/202.953).  Their face-strip edit covered
io.tcl pins, 5 landing records and 35 interior clk_t* pins, but not istations.tcl.  Either those are face-anchored (two arms then
carry a face contract 51.84 um out of step) or absolutely positioned.  Their call; the tool now names them.

TOOL v3 (sha c20674c08c6c3beb, supersedes 88812e9e679d0c00 and 16b10df08647bcca): the bounds gate is now PRINTED in both passes,
with a moved-from-face count and, without --prev-die, a per-file split:
  BOUNDS: <n> moved record(s) checked against DIE_AREA 0 0 <W> <H>; off-die <n>; moved-from-face <n> {file: count}
Reason (S81-DSDV-MUS-RACE lane): --check printed no off-die count, so a passing gate was indistinguishable from a gate that
never ran -- the same defect shape as the OT_S1 self-skip and the silent reset-relay shortfall. A gate must report that it ran.
Per-arm moved counts are NOT comparable: same kit lineage gives the same 42434 paired records, but Arm B moves 26 macros / 197
records and the combined x-street arm moves 37 macros / 882 records.

## macro_ride.py v4 (sha256 918a1ea175746b59, COORD-accepted) -- supersedes c20674c08c6c3beb / 88812e9e679d0c00 / 16b10df08647bcca
FACE RULE (COORD accepted the narrow form):
  - a record EXACTLY on the old face line takes the face delta (needs --prev-die);
  - a macro's own pins (inside its old footprint) always ride their macro;
  - a pushed rider tries rigid rides first, each required to land free AND in bounds; only if none does, and it lies within the
    120 um FACE_STRIP of a moved face, does it take the face delta as a fallback;
  - strip records no moved macro pushed are NEVER moved, only warned.
  Evidence for not applying "any record within 120 um takes the face delta": CHANLARGE arm_D's strip holds 4 x 61 irregular,
  non-face-anchored rows (y 1130.26 / 1144.72 / 1207.66 / 1209.74) that a blanket rule would have moved.
BOUNDS: origin-aware.  A record that started inside the PRE-growth core must land inside the CURRENT core; a face/margin record
  inside the CURRENT die.  (A flat core bound would fail the correct face ride: 1278.72 = new die top > 1274.4 core top.)
PROPORTIONAL placement is a hard VERIFY failure unless --allow-proportional (never needed on a real kit, 0 uses on mus.xw164).
FORMATS: both passes print parsed counts per form; an unseen format reads as a visible zero, not a clean pass.
  mus.xw164: {x0 y0 x1 y1} 392, {idx x y} 312, bare x y 69766, json 14398.
--prev-die must be passed to the dry run, --write AND --check on grown kits.
TWO BUGS IN v4 CAUGHT BY TESTING before release, both from judging an ORIGIN against the GROWN core:
  (a) no --prev-die: old-face records looked interior, got silent proportional guesses with VERIFY 0 (legal-looking, wrong);
  (b) --prev-die: the correct face ride was falsely failed.
Matrix: arm_D no flag -> 3 loud PROPORTIONAL-ONLY; --prev-die -> FACE-RIDER 1 (=1278.72, = CHANLARGE hand fix) + 2 synthetic
strip riders via face fallback, VERIFY 0; --write/--check rc 0.  mus.xw164 rc 0.  Negative control rc 1 (77 BAD).
CLEANUP RULE (COORD): ot-delete only for scratch trees, own fresh scratch included; wait out the 15-minute window.

## v5 (sha 2bf699ea7b098edc): warn-only STRAGGLER check + geometry confirmed in ODB
STRAGGLER: for each rewritten file, a same-named copy elsewhere in the kit that still matches the ORIGINAL is named (e.g.
rtl/reset_tree.tcl).  The step rewrites top-level files only; confirm the flow never sources the copy.  Limit: matches by FILENAME;
renamed copies (rtl/bound_reset.json vs bound_native_reset.json) need a whole-kit grep for an unshifted coordinate.
mus.xw164: rtl/reset_tree.tcl is un-ridden but NOT consumed: face_flops.tcl:1240 sources /work/reset_tree.tcl (top level);
nothing references the rtl/ copies (bind-time provenance).  bound_native_reset.json is read only by kit_preflight.py.
GEOMETRY CONFIRMED in 2_floorplan.odb (read-only openroad query, not the log): SRAM columns x 77.76/241.92/406.08/570.24
(pitch 164.16), u_eg_u_gg + u_eg_u_nk 695.628, u_xf_u_f 997.932 (+38.88), u_cap/u_xr unmoved, die 1512 x 1226.88, LOCKED.
Log: macro_place.tcl sourced, rtl_macro_placer skipped (MPL-0013, all macros fixed) -- nothing overrode it.
GROWTH-ARM LESSON (CHANLARGE, arms C/D cancelled): face-patching a PRE-GENERATED kit cannot be certified complete.
grt_pre_nonport.tcl was REGENERATED mid-run (377 B -> 2292 B) with the unshifted tap list inlined, out of reach of any
pre-launch patch.  Build a growth arm by growing the PLAN and re-running gen.py phys.  No-growth arms are safe: io.tcl pins are
frozen, and clock_taps.tcl resolves tap positions from the ODB (findBTerm), so runtime-inlined tap lists stay consistent.

## v6 (sha 9a7707ddab552c9d) + MEASURED COST OF THE X-STREET LEVER
v6: STRAGGLER check runs in BOTH modes and always prints its count (v5 silently skipped it in --check: it sat after the early
exit -- the silent-gate shape a fourth time tonight, in fresh code; caught by S81-DSDV-MUS-RACE).  Warn-only.
RESET-TREE HOPS (OT_RESET_TREE line, 3_3_place_gp log; advisory in stage 1, no FAIL_ marker):
  base 19 hops > 300 um | Arm B (y-only) 20 | x-street arm 33 | placed max hop 457.9 um on all three
The x widening + east-block shift stretch 13 more reset hops past 300 um than Arm B.  Stage-2 reset-timing debt: any routecut/GRT
gain of the x lever must be reported WITH this cost.
