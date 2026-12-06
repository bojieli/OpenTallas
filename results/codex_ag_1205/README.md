# Empty cells in archived merged-DRC PASS records

The ledger snapshot identifies each result by its original TSV line number, routed ODB SHA-256 and sign-off record SHA-256. Repeated ODBs remain separate rows. The ledger file has SHA-256 `0a984255c592be101fb86733b61342013fffb0c03df06980eda73fbc8b9f7107`. It contains 118 PASS rows representing 116 routed ODBs across QC, HEAD, KV and S81.

[Per-row coverage](pass-coverage.tsv) lists distinct empty master names. [Hierarchy](hierarchy.json) records parent-to-child paths, instance multiplicities where resolvable, source identifiers, archived bindings and gaps. An empty array means the inventory found no such masters. An unresolved row has coverage `UNKNOWN`. Categories only describe empty block cells. Timing, geometrical rule violations and equivalence are separate measurements.

| Die | Non-ROM empty | ROM only | No empty | PASS rows |
|---|---:|---:|---:|---:|
| QC | 68 | 0 | 17 | 85 |
| HEAD | 9 | 11 | 0 | 20 |
| S81 | 2 | 0 | 0 | 2 |
| KV | 0 | 0 | 11 | 11 |
| Total | 79 | 11 | 28 | 118 |

Of the 79 affected rows, eight have matched stream metadata, 54 have matched run and placement evidence, and 17 are static reconstructions. Across all 118 rows those basis counts are 15, 73 and 30 respectively. [Coverage TSV SHA-256](pass-coverage.tsv) is `e8e4614057be434c4c0f3acebc60c384964c4aab8a377a50123b6f6e1c5d9ea6`.

## Reading the evidence

- **Matched stream metadata** ties the archived PASS to its routed parent, compares the stream metadata against the historical input binding, and uses its filled/empty master list and each filled core's stream sidecar.
- **Matched run and placed masters** ties an archived PASS and its chosen hard-core build to the signed routed parent. Where a stream sidecar is absent, the nested inventory comes from the selected routed core's placed block masters.
- **Static reconstruction** uses placed masters from the signed parent and surviving same-name candidate cores. The hierarchy includes the candidate identifiers. Disagreement about child master names leaves the row unresolved. Matching surviving candidates cannot prove which bytes a retired run streamed.
- Only complete generated ROM master names matching `ot_rom_[0-9]+x[0-9]+_m[0-9]+` receive the ROM allowance. A logic wrapper with ROM children remains a separate physical master. The inventory counts the reachable empty wrapper at the point where its geometry ends.

The native KLayout walk of the CBF Q01 macro stream independently measured 76 empty logic instances across four tiles. The walk counted 32 rawfault cells, four nodes and 40 romleaf wrappers. See [walk and output](cbf-stream/).

## First affected family

The archived S81 decoder binds a 64×546 two-clock SRAM and a 32×546 single-clock SRAM. The source generator produced seven files per macro, including the signal and supply interfaces, behavioral model and three timing libraries. It produced zero GDS files. Both generated LEFs are byte-identical to the checked-in sources. The bound row-20 abstract geometry also matches, including 1,656 and 1,653 pins respectively. See [hashes and native geometry](regenerated-views.json).

The [replacement feasibility experiment](replacement-sram/) implements each complete memory with a masked register file. Simulation compared every output bit against the generated behavioral model for 575 two-clock and 543 single-clock checks. ORFS mapped both candidates against ASAP7 RVT TT at 833 ps. The 64-row candidate maps to 227,709 cells occupying 27,447.695640 µm², versus an archived 178.632 × 81 µm outline (14,469.192 µm²). The 32-row candidate maps to 115,615 cells occupying 13,892.378040 µm², versus an archived 177.768 × 81 µm outline (14,399.208 µm²). The native floorplan reports 97% utilization. These are experimental implementations. Neither synthesis nor abstract equality establishes the historical SRAM interior.

A second 64-row candidate uses held write inputs, decoded level-sensitive storage and a registered read output. Synthesis at 833 ps mapped 112,261 cells totaling 15,115.260960 µm². OpenROAD removed 16,419 buffers and measured 13,918 µm² of remaining cells. Thus only the first 64-row candidate is ruled out by its cell area. See [the mapping report](replacement-sram/latch64/ot_sram_1r1w2c_64x546_m1/work/reports/asap7/ot_sram_1r1w2c_64x546_m1/base/synth_stat.txt) and [buffer removal](replacement-sram/latch64/debuffer.log).

Verilator passed 576 full-width comparisons for the denser 64-row design. A directed Icarus test failed at the first read with the procedural convenience latch model, whose held value was unknown at startup. The minimized test passed with the official ASAP7 functional latch truth table. The full-width Icarus rerun with that table passed all nine directed checks. Timing notifiers were disabled for this functional comparison. After a second removal of 3,756 post-resize buffers, OpenROAD legally placed the 64-row candidate at 97.0% utilization and measured 13,986 µm² of cells. The 97,499-instance database matches all 1,654 signal rectangles. Actual same-net M4 metal covers all 210 source PG rectangles. The preceding 99.5% utilization placement failed `check_placement`. See [the four-state rerun](replacement-sram/latch64/udp-short/job.log) and [placed pin measurements](replacement-sram/latch64/lean/probe.json).

For the 32-row candidate the first placement attempt used 110.408% effective utilization after the placer's pin-density adjustment. With that adjustment disabled, detailed placement finished. We installed the native interface's 1,651 signal rectangles on the placed instance database and measured a match for all 1,651. Each supply has 105 terminal shapes with different geometry from the original. An OpenDB check of actual same-net M4 special-wire metal covered all 105 original rectangles on each supply. At the original outline, the first three-metal global-route trial reported 107,317 routed nets and 23 units of track overflow after 50 extra iterations. This is a global-routing congestion result. See [the router log](replacement-sram/retry32/fixed-route.log).

The [strict native row 20 replay](strict-family/row20/merged/parent_cells.json) used both regenerated SRAM LEFs, the raw signed parent DEF and the signed decoder-channel DEF. KLayout regenerated and placed the decoder channel, whose GDS sidecar records 1,069 pin shapes converted to drawing geometry and zero empty cells. With an empty allowance, the parent stream builder named both SRAM masters as missing. The native verdict is ERROR before deck measurement. The record supplies no merged DRC marker count.

The [FRONT3 replay](strict-family/front3/merged/parent_cells.json) reused the regenerated channel GDS. The three bound macro views match between the two parents. FRONT3 also stopped on the same two SRAM cells before deck execution.

| Signed routed block at 833 ps | Archived TT setup | Archived FF hold | Router DRC | Fresh final-ODB diagnostic |
|---|---:|---:|---:|---:|
| S81 decoder, row 20 | +14.15 ps | −76.34 ps | 0 | 1,396 |
| S81 decoder FRONT3, row 25 | +11.53 ps | −69.42 ps | 0 | 1,344 |

The hash-verified sign-off record sources row 20's router count to `5_2_route.json`. The raw metrics file was unavailable. For FRONT3, the raw router file and signed record agree. Both internal-only FF hold censuses show 0 ps and both full FF checks record FAIL. The [diagnostic measurements](family-diagnostics.json) include the per-type counts, report hashes and signed-source bindings. The standalone diagnostic has no effect on the router count or on acceptance.

## Reproduction

Run `inventory.py --lane LANE --archive MERGED_DRC --out OUTPUT` under fleet admission. The lane root contains the ledger, the two signed-export manifests from [primary records](primary-records/), staged exported sources under `export/`, and full-digest ODB-only inventories under `instances/`. The archive contains `rec/`, `out/drc/` and `out/cores/`. The lane's additional authenticated station-tail core is under `extra-core/`. Optional `--prepare` caches routed DEF component counts and full uncompressed digests. The classifier validates the DEF COMPONENTS count and includes the remainder of the DEF in the digest. For ODB-only sources, `odb_instances.py` verifies the signed digest before OpenROAD reads the placed block instances. Run `pytest -q results/codex_ag_1205/test_inventory.py` from the worktree to check membership, evidence classification and parser behavior.

For a strict record replay, run `tools/die_plan/merged_drc_record.py --rom-only-empty` with the archived parent ODB/DEF and signed core directory. This opt-in replay keeps generated SRAM and nested logic subject to the missing-layout check. A fresh `drt::check_drc` on each original routed ODB is reported alongside the router sign-off count from `5_2_route.json`. Each measures a different check.
