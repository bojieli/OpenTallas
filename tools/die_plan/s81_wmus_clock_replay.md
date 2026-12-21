# Replay the W MUS collector clock correction

This offline tool replays four DEF wire bodies on the specific routed
`dsdv_slice_lepw_mus_LP__t2` control exported from donor ODB
`bd005888ff30127583653d2de2ca0661d0016a8315e6ba60a653d94e04a6cfc4`.
No generator, router or signoff path invokes it automatically.

The measured M6 jumpers passed within 28 nm of the lower obstruction.
On three clocks the upper jumper also overlapped the right obstruction.
Move the lower jumper down one 64 nm track on all four clocks and the
upper jumper up two tracks on clk_c3, clk_c6 and clk_c9. Keep the M5
and M7 pins fixed. Coordinates use 1000 DEF units per micrometre.

## Inputs and replay

Use a private directory with the donor at `source.odb`. In `views/`, stage
only the five macro LEFs identified by `VIEWS` in the script. This requires
the corrected west collector from PR 267 and the NST landing macro from
PR 562. Other snapshots of the same names will fail the digest check.
Use the measured OpenROAD build 26Q3-1510-g6cb3f2b704 with the matching
ASAP7 platform. Obtain normal resource admission before running native tools.

Export the donor using these Tcl commands in a fresh OpenROAD process.

```tcl
read_db source.odb
write_def control.def
```

Then run the opt-in replay.

```sh
python3 "$REPO/tools/die_plan/s81_wmus_clock_replay.py" \
    --odb source.odb --control control.def --views views --out replay.def
```

The tool checks both full input digests, the five view digests, each input
route body, the bytes outside those four bodies and the complete output.
It publishes a new DEF only if its SHA-256 matches the measured candidate
`12ca8cd66536470663a00cada6642ac0ce6afe547b948ffeaf0a8110cccc51f9`.
Use a fresh output path. A different DEF writer or other input mismatch
requires fresh analysis and cannot inherit this result.

## Native verification

In separate fresh directories and OpenROAD sessions, import each arm with
the same platform LEFs. Copy or link the input DEF as `arm.def` and stage
the same five macro LEFs under `views/`. Set `ASAP7_LEF` to the LEF
directory of the matching ASAP7 platform.

```tcl
set lib $::env(ASAP7_LEF)
read_lef $lib/asap7_tech_1x_201209.lef
foreach v {R L SL} { read_lef $lib/asap7sc7p5t_28_${v}_1x_220121a.lef }
foreach f [lsort [glob views/*.lef]] { read_lef $f }
read_def arm.def
set_routing_layers -signal M2-M9
write_db arm.odb
foreach {clock x} {clk_c0 155148 clk_c3 466188 clk_c6 967308 clk_c9 1278348} {
    set box [list $x 364212 [expr {$x + 3100}] 367712]
    drt::check_drc -box $box -output_file $clock.rpt
}
```

The native trial retained all 3,632,085 components and 300,210 nets. The
four windows together contained nine metal-spacing markers and three
shorts in the control and zero markers with the replayed geometry.
Check the reports themselves and ensure all four windows ran. The original
readback also reached all 4,130 macro supply shapes and verified every wire
and via group on the four clock paths. A successful replay only verifies
the candidate DEF bytes. Fresh full-design DRC, connectivity, equivalence,
extraction and timing remain necessary before release.
