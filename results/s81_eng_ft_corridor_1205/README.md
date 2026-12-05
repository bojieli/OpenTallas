# S81 eng__t1 feed-through placement experiment

Transplanting only the FT0 register sites into the previously placed FT0spread kit produces a negative physical result. On FT0 stage 4 to 5, all 1,368 payload paths exceed a 405 µm comparison length, up from zero. Their worst pin-to-pin lower bound increases from 326.294 to 762.352 µm. The comparison length is the plan's station-hop reference. Measured intermediate pin locations include the existing buffers and inverters. An individual wire segment and a buffered station-to-station path have different lengths.

| Placed arm | Register sites moved | Whole-design HPWL (µm) | FT0 paths over 405 µm | FT1 paths over 405 µm | Static M8 overflow H / V |
|---|---:|---:|---:|---:|---:|
| Control | 0 | 7,187,880.7 | 345 | 0 | 300 / 267 |
| FT0 | 4,107 | 8,506,828.7 | 5,348 | 0 | 4,286 / 1,462 |
| FT1 | 2,242 | 7,242,426.3 | 345 | 0 | 162 / 258 |
| Both | 6,349 | 8,561,374.4 | 5,348 | 0 | 573 / 730 |

The four arms start from the same 284,236-instance database. Each arm runs detailed placement, including the control. All passed OpenROAD check_placement. The experiment transplants the bit-site coordinates only. It retains the source netlist, including pre-existing repair cells. It does not test the complete gated plan or global placement from synthesis. For FT1 alone, the longest traced FT1 path increases from 348.795 to 392.353 µm. The next experiment is a fresh global placement of the FT1 row with the FT0 stages and their buffer chains placed together, followed by native global routing against the same control.

The input paths and hashes, image identity, candidate database hashes, worst-bit witnesses and routecut reports are in measurements.json. Complete databases and logs are on epyc7 under /srv/opentallas-scratch3/claude/CODEX-K/kit. Native GRT, extracted timing, detailed routing, both final DRC counts, merged DRC, equivalence and routed export were outside this placement experiment.

## Reproduction

Use the pinned full-size 3_place.odb and rows.json from the receipt. For each arm, select the row operations ending in /ft_slots/{0,1}/bit_sites_um/{stage_index} for the requested slots. Write one row per site in ARM.tsv with the slot index, stage_index+1, payload bit index (or -1 for the final epoch site), x and y. Use an empty TSV for the control. Set ARM to the arm name and run move.tcl with OpenROAD. Run pathlegs.py with the same ARM in OpenROAD Python mode. It traces matching adjacent payload bits through unary buffers and inverters and sums the minimum Manhattan gaps between pin bounding boxes, omitting internal cell distance. The four measurements cover all 20,152 payload paths in each placement. For the congestion estimate, run routecut.py on each legalized database with --max-layer M8. The routecut totals are static estimates. HPWL and pin separations are measured placement geometry.
