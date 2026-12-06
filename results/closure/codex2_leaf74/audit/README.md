# Private t74 post-route audit

The two candidate kits use the same leaf, bound macro views and 833 ps constraint. Stage this directory as `$LANE/evidence` on the candidate host. The default kit is `$LANE/pre_hat/gen/ot_s81sl_leaf__t74`. Set `KIT=$LANE/margin45/gen/ot_s81sl_leaf__t74` for the margin candidate. Supply the kit, its routed 5_2 ODB and router JSON, and the private `$LANE/core-pack` with verified GDS, core receipts, core and witness maps. The external tools, released source paths, digests, and Docker image identity are in `sources.json`. The exact all-layer scan is a single staged file from the recorded runtime release.

```bash
cp "$RUNTIME/tools/physloop/actions/short_scan.py" "$LANE/evidence/short_scan.py"
python3 "$LANE/evidence/verify_inputs.py" "$KIT"
```

Run each heavy stage separately through fleet admission. In a shell on the candidate host, with the lane, kit and host set, a finish launch takes this form.

```bash
ot-run --hosts "$HOST" --mem 64 --threads 12 --dir "$LANE" -- env KIT="$KIT" THREADS=12 bash "$LANE/evidence/job.sh" finish
```

| Stage | Inputs and retained evidence |
| --- | --- |
| finish | Consumes `5_2_route.odb` and records native fill, final ODB, DEF, SPEF, SDC and netlist. The standard partition IR sidecar remains deferred. |
| timing | Uses the final ODB/SPEF, kit SDC, corner-specific libraries and native policy. Writes a complete TT/FF record and routed ETMs. A timing miss returns a nonzero status with the evidence retained. Automatic publication is disabled. |
| fresh | Records the exact router JSON scalar alongside a fresh detailed-router check on the final ODB. |
| short | Runs the source-pinned net-against-net scan for routed signals, vias and supplies across all layers. |
| abstract | Exports a routed LEF, applies the M8 grant, and records whether the exact-geometry replacement succeeded or the kit blanket fallback was used. |
| merged | Runs the pinned BEOL deck on merged and baseline windows, with each logic master filled. Retains merged GDS, marker records and a distinct owner-status receipt for empty SRAMs. Witness maps link available core pins to signed ODB geometry. |
| export | Hardlinks a digest-bound private export from the measured ODB/DEF/SDC/SPEF/netlist, TT/FF timing models, LEF, checks and source records. Set `TIMING_DIR`, `FRESH_DIR`, `SHORT_DIR` and `ABSTRACT_DIR` to the matching stages' printed `EVIDENCE_OUTPUT` directories. |

Each stage creates a fresh output directory on durable scratch. Subsequent stages use the finished candidate. The empty-memory inventory and supplemental per-marker table keep the native tool verdict and classifications intact. A geometry pass with empty SRAMs is recorded separately from the unresolved SRAM policy.

## SRAM control

B3's 49/51 floorplan supplies a routed measurement control. It had 27 macro instances. Its merged stream named neither of the two top-level SRAM instances and returned invalid rectangles for both. The independent reconstruction reads their names, placement coordinates and orientations from the routed DEF and dimensions from the bound LEFs. All 27 parent rectangles agreed with direct OpenDB measurements. Four digest-verified child ODBs placed five further SRAMs inside VN_A, VN_B, VQ and VSW. The B3 control contains no measured merged marker file.

`control/summary.json` holds the seven named physical footprints. `control/odb-reference.json` records the independent ODB reference. `control/marker_fixture.json` records fourteen synthetic overlap and edge-touch cases on those measured geometries. The orientation fixture validated all eight DEF orientations against actual OpenDB pin geometry. It corrected FE/FW handedness after the B3 run. B3 uses S and FS for all seven footprints. Both versions are fingerprinted in `sources.json`.

```bash
python3 -B footprints/orient/verify.py
python3 -B footprints/check_marker_fixture.py control/summary.json "$OUT/marker_fixture.json"
```

To regenerate the orientation measurements, mount `footprints/orient` read-only at `/fixture` and a private writable output directory at `/out` in the pinned non-root container. Run `openroad -threads 1 -no_init -exit /fixture/smoke.tcl` and compare `/out/pins.tsv` to the retained table. The admitted B3 control used `footprints/child_job.py` on epyc9 and `footprints/b3.sh` on epyc10. Both exact unit names are recorded in `sources.json`.
