# HEAD R21 eight-tile die-metal repair

The confirmed die deck counted 287 markers before the repair and zero after re-exporting the edited OpenDB database. The unchanged deck also emitted 1,298 V7.M8.AUX.2 markers in each run. Its established reporting convention lists that category separately. The artifact covers die wiring and exported pin rectangles. It does not include filled logic-block interiors.

Forty-five nets changed upper-metal track assignments. M6 and M7 extensions connect the translated wiring to its original landings. Local metal extensions increased M4/M5 adjacent-track overlap, filled same-net M8/M9 gaps and closed two 11 nm M7 gaps. The candidate retains 495 routed nets, 20,670 via shapes and 284 exported pins. The all-layer short scan found zero inter-net overlaps across 29,101 shapes. Terminal-component counts matched on all 143 edited nets. Seventeen of those nets already had terminals outside the routed region.

The source router reports sum to three and the eight fresh source tile checks sum to 165. The post-route ECO has no matching 5_2_route.json. Timing, equivalence, and filled-hierarchy DRC remain open.

## Reproduction

Use the image digest and source region in result.json. Run the following in an empty durable output directory inside an admitted non-root ORFS container, after sourcing the image environment. Set REPO to the checkout and HEAD_R21_REGION to the read-only source directory containing merged.odb and merged.def.

```sh
export HEAD_R21_REGION
openroad -threads 4 -no_init -python -exit "$REPO/results/physical/head_r21_codex2_headdie_1205/replay.py"
DRD_GDSX=candidate.odb DRD_GDSX_OUT=shapes.txt openroad -threads 4 -no_init -python -exit "$REPO/tools/die_region_drt/die_deck.py"
klayout -b -r "$REPO/tools/die_region_drt/die_deck.py" -rd mode=gds -rd src=shapes.txt -rd dst=candidate.gds
klayout -b -r "$CONFIRMED_WBAND_DECK" -rd in_gds=candidate.gds -rd report_file=wband.lyrdb
SS_DB=candidate.odb SS_OUT=shorts.json openroad -threads 4 -no_init -python -exit "$REPO/tools/physloop/actions/short_scan.py"
```

The two input checksums in replay.py bind the edits to this specific region. edits.json stores coordinates and translations in integer nanometres. DEF and ODB hashes identify the routed output. Compare marker categories when repeating GDS or report generation, since those formats may include timestamps.

An independent run of the committed replay reproduced both database and DEF checksums. The 775-tile full-die reroute uses the same clock, allocator and routing rule. Its seam allocation matches the regional allocation byte for byte. result.json identifies the admitted units and the durable run directory. The source kit contains plan abstracts and records zero closed views. Its obstruction inventory covers 24 of 27 placed types. This vehicle can measure die metal, but filled-hierarchy DRC and TT/FF release timing require the actual logic views.
