## PIN-NORM interim (12-05 ~08:40)
Measured (LEFs, SHARED-GATES/mgds/out_clac): all six cores (bf16_half, col3_c, cfg7_seq_bfp, sstn_payload536, sstn_base566, bf_front_roots) already use one core-frame grid: M3 centre 9 mod 36 nm, M4/M5 12 mod 48 nm; every boundary pin touches the edge; port depth 38/84/144/192 nm (clk 480); min distance to a corner 2.2 um. Die tracks are M4/M5 24 mod 48, so the kit fixes the phase by moving macros (track_offset + macro_grid_snap). Live S81 plan frame: only cfg7_seq_bfp in MX has M4 pins half a pitch off (the kit grid snap is expected to move it).
Defect found: BFWING wing boundary pins are on the die grid but NOT across from the col3_c pins they feed (E face: median bus offsets -112..+67 um), so every seam net jogs inside the 7.6 um col3_c-to-edge channel. Building tools/die_plan/pin_norm.py (default off) + private arm epyc9:/home/ubuntu/PIN-NORM/arm.
## PIN-NORM interim 2 (12-05 ~08:45 hub clock)
Correction to interim 1: my first LEF parser skipped alternate pins; counts redone with macro_grid_snap.lef_master (wing col3_c: E 777 M4, W 621, S 64 M5, 96 nm min spacing). Grid/depth/corner figures unchanged.
Tool: tools/die_plan/pin_norm.py + buses[].pin_um + gen phys --pin-norm (default off), commit 15d10196350 (push running). Private tree regen without the option reproduces BFWING a6 io.tcl/pins/macro_place/sdc exactly; with it only boundary pins differ, RTL identical.
BFWING wing: 841/841 boundary pins are seam pins; E median jog 16.464 um (max 111.696) -> 0.000 (max 0.568); S 11.041 -> 0.009.
publish_gate static (epyc9): base FAIL (private mini plan has no latency table: 1 G0 error); norm FAIL 13 G0 errors = 1 latency + 12 faces (aligned E pins inherit core density, 108 pins/10 um = 10.8/um > 6; 11 narrow-port pin_track_max). NOT publishing.
Arms running (epyc10, moved from epyc9 only because the wave env reference record exists there): /srv/opentallas-scratch2/claude/PIN-NORM/arm/{wing = a6 base, n7 = a7 wall abstract} + pin_norm. epyc9 source-tree copy deleted via ot-delete.
## PIN-NORM FINAL (12-05, ~09:45 hub clock)
Pushed main d0d15c7b41c (pin_norm.py + buses[].pin_um + gen phys --pin-norm, default off). Pushed with --no-test (push tool sparse widen timed out 900 s); tests run separately: test_schema+test_pin_norm 24 passed; test_gen*/test_schema* on epyc9 all pass except test_schema_generator_keys (fails the same without my change: abut_g0 die.abut_connected_ok, bind budgets.intra_extra_stages) and test_gen_legacy_plan_default (needs a file absent on the epyc9 overlay; imports clean on hub, no test functions collected).
Arms (epyc10 /srv/opentallas-scratch2/claude/PIN-NORM/arm; synth->route fresh; PINREG pad on as a6/a7):
 arm            router  check_drc  merged(witnessed, ROM empty-allowed)   TT setup  FF hold port/sdc  WL um
 a6 base          1        2       51 (42 M4.S.5, 6 M5.S.5, 3 V4)         +43.1    -330.78/-202.07   39386
 a6+pin_norm      0        1       21 (20 M4.S.5, 1 V4)                   +41.08   -332.21/-202.07   23489
 a7 base (wall)   1        1       40 (36 M4.S.5, 4 M5.S.5)               +39.8    -330.79/-202.14   39455
 a7+pin_norm      0        1       16 (16 M4.S.5)                         +43.4    -332.2/-202.14    23552
Markers east of col3_c (normalised seam): a6 28 -> 4, a7 22 -> 0. The 16 left on a7+pin_norm are all at the bf16_half<->col3_c core-to-core seam (6 at col3_c W edge, 10 in the gutter), which pin_norm does not touch. (COL-BFT no-obstruction control = 122.) NOT SIGNED: FF hold, merged DRC, face_guard FAIL (841/841 boundary pins unregistered; a6/a7 also FAIL).
publish_gate static: FAIL (base: no latency table; norm: +12 G0 faces errors, 108 pins/10 um > 6/um and narrow-port pin_track_max). Nothing published.
