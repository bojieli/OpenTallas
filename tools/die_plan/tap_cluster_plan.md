# S81 low service T3 clock placement study

Use this offline solver when a nearest-port split concentrates most of the register clocks on a small part of the grid. The solver groups neighboring registers before matching them to a fixed number of ports. It searches nearby channels between SRAM blocks, including the 8.64 µm gaps missed by a 17.28 µm lattice. The extra candidates use a 4.352 µm offset to remain on the observed 64 nm M7 track grid. The solver keeps the root site and every original macro clock owner and site. It ranks a bounded number of feasible solutions. Its local search can miss feasible assignments.

This command is deliberately separate from generation, placement and signoff. It supports only the measured T3 profile. Changing the design, stage, tap order or clock cohorts requires a fresh snapshot and review. It needs Python 3, NumPy and SciPy.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/die_plan/tap_cluster_plan.py \
    snapshot new_output_dir --snapshot-sha256 "$reviewed_manifest_sha256"
```

## Input contract

Supply a reviewed snapshot of the pre-split register and macro clock pins from a single 3_5_place_dp.odb. Use immutable input files. Coordinates are integer nanometres. Preserve OpenDB enumeration order for nearest-distance ties. Omit the 32 separate early-core clocks. Each file is tab separated without headers. Preserve instance escape characters literally.

| File | Fields in order |
|---|---|
| taps.tsv | name, M7 BTerm center x and y |
| sinks.tsv | x, y, hard flag 0 or 1, master, pin, instance. Use the register origin or hard pin centroid with instance origin fallback |
| boxes.tsv | xmin, ymin, xmax, ymax, master, instance for all block instances |
| pins.tsv | BTerm name, signal type, layer, xmin, ymin, xmax, ymax for every BPin box |
| pg.tsv | supply name, conductor layer or via name, xmin, ymin, xmax, ymax for every M7 conductor and bounding box of each via touching M7 on VDD or VSS |
| loads.tsv | corner tt or ff, master, pin, capacitance in fF from the configured Liberty input pin |

The JSON object in snapshot.json binds these six files by filename in a sha256 map. Set type to svc_lo_dsdv_svc_rs__t3, dbu_per_um to 1000 and die_nm to [0, 0, 1512000, 2980800]. Record the independent digests in odb_sha256, openroad_sha256 and liberty_manifest_sha256. Check the native binary, ODB, Liberty files, measured counts and export procedure before accepting that manifest. The command checks the supplied TSV files against the reviewed manifest. It cannot establish their source from digests alone.

## Output and limits

The output contains ports.tsv with proposed coordinates, direct pin capacitance totals, and minimum separation from peer taps, other BTerm boxes and PG boxes on M7. The assignments.tsv file gives the exact original and target owner for every instance and pin, including hard pins that another site would attract. The report records both file hashes. Retain all three together. Do not apply the coordinates alone.

Screening requires use of all 295 ports, at most 800 sinks each, register distance at most 400 µm, 72 nm M7 clearance and no increase in the peak sum of direct pin capacitances at either corner. The 300 µm span diagnostic uses register origins and records the sum of bounding-box width and height. The capacitance comparison excludes tree wire and buffering. Check parent-to-child landing, actual register centers, routing obstacles, grouped and reset clock constraints, duty cycle, related-pair skew, timing and DRC separately before use. This study leaves the live clock assignment and all downstream passes unchanged.

## Measured placement

The reviewed input snapshot SHA-256 was `8cda68c164c95d7a6dfea5158cb5f9478ed94e1a783d492123cc0c4fd61ee797`. It came from ODB `f3d96235e68ea98ad8cf1455addbf1b8fe01b20368a25968a0aa2c1158cfa623`. The candidate moved 214 sites. A nearest-only replay of the new coordinates would overload 114 ports. The explicit assignment preserved 154 macro owners and required 86 overrides of nearest selection.

| Measure | Native nearest | Offline proposal |
|---|---:|---:|
| Maximum pins per tap | 7,176 | 788 |
| Mean Manhattan distance, µm | 129.355 | 58.055 |
| Pins above 400 µm | 14,507 | 13 hard pins |
| Register spans above 300 µm | 123 | 59 |
| Maximum register span, µm | 748.764 | 567.054 |
| Peak TT direct pin sum, fF | 3,430.972 | 426.147 |
| Peak FF direct pin sum, fF | 3,770.965 | 469.030 |

The candidate minimum M7 separation was 7,872 nm between clock taps, 160 nm to other pin boxes and 160 nm to supply shapes. The assignments.tsv SHA-256 was `e1233ca36db4a2f034961e191e519943d153bdaf702c73b859e8c25bfc605c15`.

## Screening the parent geometry

Run `tap_cluster_geometry.py` to check a proposed T3 layout against the parent type as well as the placed design. Extract `child.json` from the reviewed plan's `partition_types["svc_lo_dsdv_svc_rs__t3"]` and retain its digest with the source plan. Use the original snapshot from the same kit. The command checks the original 295 positions, 32 early clock positions within half a track, macro keepouts, and proposed explicit tap sites. It produces the same report files as above and a separate `parent_geometry.json` with the required original reset consumer list in plan order.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 tools/die_plan/tap_cluster_geometry.py \
    snapshot child.json parent_trial --snapshot-sha256 "$reviewed_manifest_sha256" \
    --type-sha256 "$reviewed_type_sha256" --clearance-nm 4320
```

The default keeps the original 8,640 nm clearance. The optional 4,320 nm setting explicitly studies a tighter clearance in a private type copy. Each trial uses one lattice phase for all moving sites. The algorithm keeps fixed taps and register clusters, then matches each moving cluster to a distinct site within 400 µm of every register. Failure means this search found no match at the requested clearance. It does not establish general infeasibility.

The measured 4,320 nm trial on child SHA-256 `bef1362708f491b0aa2fad9b032a8d1c011b957f881d784c416273eaa6637deb` had 788 sinks on the busiest tap, a mean distance of 66.069 µm and a maximum register distance of 387.206 µm. The 13 longer hard pins remain fixed. Minimum peer, pin and PG gaps were 4,320, 160 and 160 nm. Nearest-only replay would still overload 109 ports.

The reset list checks that the original consumer order can be retained using `reset.consumer_sites_um`. It conveys no authorization to move clock ports or change a halo. Full plan validation, parent clock binding, a new pin freeze, reset affinity and cloning, recovery and removal, skew, detailed routing, and sender hold qualification are still required. No kit or plan is emitted.
