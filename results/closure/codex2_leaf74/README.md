# S81 t74 geometry and replay

Run the following commands against the private source plan and RTL. OUT is a lane-owned scratch directory. Each command writes the full plan for normal kit generation and a small JSON report with the selected type, movements, bit counts and input provenance. The native row adds zero cycles and requests report-only stage balance for that type.

```sh
python3 tools/die_plan/leaf_b0gap.py "$KIT/kit_plan.json" "$OUT/t74.json" "$OUT/t74_report.json" --type t74 --kit "$KIT" --root "$SOURCE"
python3 tools/die_plan/leaf_b0gap.py "$KIT/kit_plan.json" "$OUT/t10.json" "$OUT/t10_report.json" --type t10 --bound-rtl "$BIND/rtl/s81p_ot_s81sl_leaf__t10.sv" --root "$SOURCE"
```

The first invocation imports measured macro movements and south-face flop-site intent and reruns native per-type legalization. The second derives the macro court and packed stages from the target leaf's topology, its own generated face pins and its VS data/control/valid connections. Explicit independently traced VS input indices may be supplied with `--vs-bits FILE.json` for RTL whose aliases the parser cannot prove. Reports for both commands are included. Their physical results are static. The exact six-file court2-to-b0gap kit replay and its input and output hashes are in `kit_replay.json`. Route metrics belong to the exact kit and ODB.

## Measured pre-placement intent and legal repairs

```sh
python3 tools/die_plan/leaf_b0gap.py "$KIT/kit_plan.json" "$OUT/drawn.json" "$OUT/drawn-report.json" --type t74 --kit "$KIT" --as-drawn --root "$SOURCE"
```

This diagnostic overlays the measured native soft banks, feedthrough stages, relays, collector windows and clock pins on the generated row. It writes the diagnostic plan and returns status 2 if physical checks fail. The measured placement hook deferred obstructed soft flops to the nearest legal site. Source-plan checks reject several original requests.

To reproduce the repaired candidate, use the same OpenROAD build used for the kit and run `dump_placed.tcl` twice under a non-root admitted container. Set `ODB_INPUT` to the measured `2_1_floorplan.odb` or `5_1_grt_pre_hat.odb` and `PLACED_TSV` to the respective persistent output file. Run the generator and checker using those files.

```sh
python3 tools/die_plan/leaf_b0gap.py "$KIT/kit_plan.json" "$OUT/repaired.json" "$OUT/repaired-report.json" --type t74 --kit "$KIT" --root "$SOURCE" --initial-masters "$OUT/floorplan.tsv" --repair-with "$OUT/placed.tsv"
OT_REPO_ROOT="$SOURCE" python3 results/closure/codex2_leaf74/compare_row.py "$OUT/repaired.json" "$KIT" "$SOURCE" "$OUT/geometry.json"
```

The repair reserves unobstructed measured sites and joins original flop names to the pre-HAT database. It reconstructs the placement hook's Tcl dictionary ordering and edge-permutation using original master widths. Where the realized location conflicts with a reserved planned footprint, it selects a legal nearby site and records the count. It retains the native clock generator, restores compatible measured pin locations, and places representative stations toward measured bank centroids subject to row reach and obstacles. These changes require independent routing to establish timing and DRC for this candidate.

The repaired t74 row changes 730 of 14,995 requested soft sites and 189 of 13,788 requested feedthrough sites. Of those 919 changes, 736 land exactly on the measured pre-HAT flop coordinate and 183 use a nearby planned location. None of its macro coordinates, face bit sites, relay calls or collector windows differ at 0.0001 µm precision. The original repaired candidate (SHA-256 prefix `971dd534`) differed at seven clock pins. The current generator restores the three added inputs and core input accepted by the native grid and halo rules. The pre-receipt t74 row (SHA-256 prefix `49e3b7c5`) emits the measured positions for 126 of 129 pins. The remaining `clk_t2` belongs to the inferred grid and the measured locations of `clk_t78` and `clk_t95` violate the added-tap halo. `matched-geometry.json` lists each difference. The exact LPADRST t10 bind reproduces the earlier generic row byte-for-byte. The as-drawn projection matches all 129 declared clock coordinates but native pin emission first rejects clk_t30 for halo or spacing.

For a separately materialized kit, run `python3 compare_kit_tcl.py MEASURED_KIT GENERATED_KIT REPORT.json` in this directory. The report reads the actual Tcl call tables in both kits and records their file hashes. The originating LPADRST bind and its reset receipts were verified on epyc13, where their recorded original input paths resolve. Their per-type hashes and validation counts are in `original-host-bind-identity.json`.

The original court2-to-b0gap kit edit moved two macros, five clock pins, all 1,192 south input-bank sites, 549 of 1,338 south output-bank sites, twelve collector windows and two relay sites. All 14,995 native soft sites, 13,788 feedthrough bit sites, eight feedthrough station records and 6,568 other pins were inherited from court2. Those inherited sites explain why b0gap requested some placements across its moved macros. The archived Tcl comparison is in `court2-to-b0gap-tcl.json`.


## Captured native reset identity

The t74 landing collector graph has 501 relays. The original bound RTL implements a separate 695-relay native reset graph. Physical PRE of the earlier row reported one GENDRY error when `gen phys` tried to reconcile the collector snapshot against a newly solved native tree. `pre-repaired.json` records that failure on the 971dd534 row.

The generator now stores the complete native graph and its bound RTL SHA-256 in `clock.landing_contract.bound_native_reset`, alongside the independently checked collector tree. Gen checks exact graph and source RTL identity against the captured reset receipt before accepting this representation. Legacy rows still use their existing reset identity checks. The receipt comes from the measured kit's `rtl/bound_reset.json` or the target bound RTL's adjacent `.reset_tree.json`. Supply `--bound-reset RECEIPT` for a separately stored receipt.

The receipt-pinned t74 and t10 complete-plan SHA-256 prefixes are `575e5311` and `c8f87b3f`. Physical placements match the preceding t74 measured-pin row. All plan outputs and source receipts are kept on lane scratch; this branch carries the generator, static differences and hashes.

## Emitting a source-bound physical kit

Set TYPE to the full type name, PLAN to the generated full plan, ASBUILT to the original as-built manifest, and BIND to its verified native bind output. SOURCE is the corresponding repository snapshot. RTL and PHYS are fresh lane-owned output directories. The original source paths recorded by the native bind must resolve on the generation host. Run the three commands inside the admitted job.

```sh
python3 -I tools/die_plan/bind.py kit-rtl "$PLAN" --asbuilt "$ASBUILT" --out "$BIND" --type "$TYPE" --kit "$RTL" --src-tree "$SOURCE"
python3 -I tools/die_plan/kit_topology.py prepare-stations "$PLAN" "$TYPE" "$RTL" --asbuilt "$ASBUILT"
LANDING=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["clock_landing_table"])' "$ASBUILT")
OT_REPO_ROOT="$SOURCE" python3 -I tools/die_plan/gen.py phys "$PLAN" --types "$TYPE" --out "$PHYS" --rtl-root "$SOURCE" --trial --clock-landing "$SOURCE/$LANDING" --kit-rtl "$TYPE=$RTL/kit_rtl.f"
```

The station preparation command emits the native-bank and bus placement Tcl and records the implemented register stages in `kit_topology.json`. A bare bind followed directly by physical generation emits relay sites alone for this source. Run the placement comparison against `$PHYS/$TYPE` after all three commands finish.

For t74, all 51 emitted RTL files match the measured kit byte-for-byte. Source preparation confirmed both two-stage bus chains. The six-file physical placement comparison found the same 730 native-bank, 189 feedthrough-bit and three clock-pin differences reported by the plan comparison. All other compared calls and pin shapes match. The 833 ps clock and report-only stage-balance setting appear in the emitted kit. See `materialized-t74-receipt.json` and `materialized-t74-geometry.json`.

The optional post-hold GRT repair and the input hashes verified on both route hosts are in [margin45](margin45/README.md).

The generic t10 invocation produced a 43-file native-bound kit with 956 reset relays, 959 hierarchy paths and both planned two-stage bus chains. Its source census passed, its emitted SDC sets 833 ps, and its stage balancer reports only. See `materialized-t10-receipt.json`.

The initial PRE run on the receipt-pinned t74 source passed GENDRY. DERIVEDNAME misclassified 235 references inside the 695-relay native graph as external references to the landing collector graph, and SEATMATCH stopped at an absent optional bind-provenance file. The original findings are preserved in `pre-receipt-pinned.json`. The updated checker distinguishes native graph definitions from external references, while physical generation verifies every native edge and path against the source RTL. SEATMATCH now continues to the remaining provenance records when an optional file is absent.
