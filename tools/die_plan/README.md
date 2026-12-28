# tools/die_plan — plan-first die tooling (TOPDOWN-PLAN, owner-approved 2026-10-23)

One `die_plan.json` per die, at `physical/die_plan/<die>/die_plan.json`, is the single source of truth. The G0 checker
and every generator (partition wrapper RTL, partition physical spec, latency table, die assembly) read only this file.

- `schema.py`: the schema (`SCHEMA`), the `Plan` loader and helpers, and `validate()` (structure + references).
- `die_plan.schema.json`: the JSON schema (draft 2020-12), written from `schema.SCHEMA` (`schema.py dump-schema`).
- `examples/tiny_plan.json`: a 4-partition example (forward lane through 2 ft slots, return lane, neighbour chain, die IO).

```
python3 tools/die_plan/schema.py validate physical/die_plan/<die>/die_plan.json     # exit 1 on error
python3 -m pytest -q tools/die_plan/
```

## Conventions (binding for every tool)

- Units are um and ps. The die frame has its origin at the die's lower-left corner.
- A partition instance has `origin_um`, the lower-left corner of its placed bbox, and `orient` (R0, MX, MY or R180).
  Every coordinate inside `partition_types` is in the type frame (R0, origin at the lower-left corner).
- **Die lattice**: put origins and outlines on `die.grid_um` (default 8.64 = lcm of row 0.27, site 0.054, the M2-M9
  pitches and the PG pitches). The pin layers M4-M9 use symmetric tracks (offset = pitch / 2; the generated kits write
  them in `make_tracks.tcl`). Together these put every pin of a type on a die track in all four orients R0, MX, MY and
  R180, at any lattice origin. Mirrored and shifted copies are therefore ONE type with one hardened view.
- **Pins on the type (recommended for replicated types)**: a bus can declare `face`, `window_um`, `layers` and `order`
  in the TYPE frame, and an ft slot can declare `in_window_um`, `out_window_um`, `layers` and `order`.
  - A port with no geometry takes it from its src type, or else its dst type. The pins are computed in that type's frame
    and transformed per instance (`Plan.port_pins`), so every instance carries the identical pin table.
  - When both sides declare geometry, it must agree in the die frame (validate).
  - The other side's instances must also map those pins onto one table (G0 abutment). A mirrored neighbour usually needs
    the mirrored partner type, or windows that are symmetric with the opposite order.
  - Example: `examples/tiny_plan_typegeo.json`.
- **Port**: one signal bundle between two partitions, on one shared face.
  - `face` is the source partition's face in the die frame. When the source is `@die`, it is the destination's face on
    the die edge.
  - `window_um` = [lo, hi] along the face in die coordinates: y for E/W faces, x for N/S faces.
  - `layers` holds 1 or 2 layers, which must run in the right direction: H (M4/M6) for E/W faces, V (M5/M7) for N/S.
    Partition pins stay at or below `layer_budget.partition_signal_max` (M7); the G0 checker enforces that limit, and
    a pin on M8/M9 is always an ERROR (`m89_signals`, see R3 below).
  - `pin_positions(port)` computes the exact pins. Bit i goes on `layers[i % n]`, and the bits are spread evenly over
    the window on whole tracks. Both partitions use the same function, so their pins coincide by construction.
  - **R2** (ruling 9.10, 2026-10-24): every PARTITION port is registered on both sides, a boundary flop at the source
    pin and one at the destination pin. Tiles inside one partition may connect directly (no pin register) when that
    connection is timed in the partition's own sign-off.
- **Bus**: a declared partition interface (`partition_types.*.buses`, dir in/out, width, and the `leaf` inst.port it
  binds to). Each bus of every instance is bound by exactly one port. An unbound bus is an error, because tie-offs are
  not allowed. A fan-out is several explicit out buses.
- **ft slot**: `ft_slots[]` of a type. Slot `S` defines bus `S_i` (in, on `in_face`) and bus `S_o` (out, on
  `out_face`), with `stations` registers between them (default 1). Each register holds reset-less data plus one reset
  epoch bit. `regs_um` optionally pins the station sites, in the type frame. A partition larger than one hop carries
  more stations. An instance with an unused slot fails as unbound, so a different slot population is a different type.
- **Lane**: an ordered list of ports. Consecutive ports meet inside one partition, at `S_i` -> `S_o` of one slot. The
  lane starts at a functional out bus and ends at a functional in bus. Every port belongs to exactly one lane, and a
  neighbour link is a 1-port lane.
- **Latency** of a lane is the register stages it adds between the source leaf and the destination leaf:
  `out boundary flop + sum(stations of the crossed slots) + in boundary flop + fixed_cycles` (a die-IO end has no partition flop). `Plan.lane_latency()` is the only formula. The table in
  `latency.lanes` is generated, and G0 checks that it is complete and equal to the formula. `param` names the SV/compiler
  parameter.
- **Clock**: there is one root per partition, at the type's `clock.tap_um` on a die layer (M8/M9). Insertion at the
  boundary flops is `clock.insertion_ps` +/- `insertion_tol_ps` (250 +/- 40), and neighbour skew is <= 80 ps.
  `face_xing` = `budgeted` means abutted faces are timed as ordinary synchronous hops under that budget.
  `forwarded_landing` means a forwarded clock plus a landing at every abutted face.
- **Reset** (OWNER RESET RULE 2026-10-24 + OWNER DECISION 13, `reset.release: "wavefront"`, tool `reset_tree.py`):
  ONE root 2-flop synchroniser per DIE (in the partition at the die `rst_n` pin; its async input is the only reset false
  path), then a NEIGHBOUR WAVEFRONT: every partition registers its incoming reset (`arst_n` -> `u_rst_in`, a synchronous
  pin register at the type's IN pin) and re-drives registered `rst_o_<k>` outs to its neighbours; inside, an equal-depth
  relay tree (`ot_dp_rrelay u_rrl_<k>`, hops <= `reset.relay_um` 405 um) reaches every clock tap and every `rst_o`.
  Pins are uniform per type; the die top only wires `rst_o_<k>` -> neighbour `arst_n` (<= `reset.hop_um`). Release
  cycles differ per partition and are PUBLISHED (`reset_tree.py offsets`); the schedule starts with an explicit start
  broadcast after reset; only control state is reset. No recovery waivers. (`"pipelined"` = the superseded equal-depth
  die tree, G0 WARN.)
  Legacy `release: "counted"`: one async-assert / sync-deassert synchroniser per partition (per tap for a tap grid);
  G0 warns that it does not meet the rule. Data and ft flops have no reset (`data_reset` is const false), and each
  station carries one epoch bit (`epoch_bit` is const true).
- **R3 layers and reach** (METHODOLOGY 5.1, rulings 9.3 / 9.4, 2026-10-24; supersedes the 10-22 M9-for-signals record
  and the COORD 10-23 750-um station spacing):
  - ALL signal routing -- partition pins, ft slots and die-top nets -- is on <= M7. M8/M9 carry only the die clock
    spine, the die reset and PG (`layer_budget.die_use` = clock_spine / reset / pg). There is no over-the-top ft: an
    ft bit crosses a partition on its own M4-M7 ft tracks (`ft_track_frac`).
  - The one-cycle signal hop is the 405-um M4-M7 figure (`reach.py`: measured 452.5, owner local plan 405).
    `die.reach_um` is capped at 405 (G0 WARN above it); the M8/M9 rows of the reach table (1001 / 1013 um) are clock /
    reset relay references only.
  - ft stations at most `budgets.ft_station_max_um` apart, default and ceiling 405 um (a plan value above 405 is an
    ERROR); repeaters every <= 450 um inside a hop.
  - G0 ERROR `m89_signals`: `die_use` `ft_reserved`, M8/M9 in `ft_route_layers`, a lane's `route_layers`, a port /
    bus / spare slot / ft slot / signal channel layer, a type's `face_layers`, an M8/M9 `ft_budget` entry, or
    `partition_signal_max` above M7.
- **Budgets**, with these defaults:
  - `face_pins_per_um` 6 on `face_pin_layers` 2, also measured over any `face_window_um` 10 um window;
  - `pin_track_max` 0.6;
  - `cut_ratio_max` 0.6, swept every `cut_step_um` 250 um;
  - `ft_station_max_um` 405 (R3; a ceiling);
  - `pin_reg_p90_um` 30 (the G3 gate).

## die_plan.json fields

| key | content |
|---|---|
| `schema` | `"opentallas.die_plan.v1"` |
| `die` | `name`, `label`, `tech`, `outline_um` [W,H], `channels[]` {rect_um, reason} (die-level gaps; anything else uncovered is a G0 warning), `period_ps`, `reach_um` (405: the M4-M7 signal hop; larger values are capped and WARNed), `rep_um` (450), `grid_um`, `rows`, `layers[]` (name, dir H/V, pitch_um, offset_um; ASAP7 default), `layer_budget` (`partition_signal_max` M7, `die_layers` [M8,M9], `die_use` [clock_spine, reset, pg], `cut_avail` (legacy, ignored: M8/M9 carry no signals), `ft_route_layers` (<= M7)), `pg` (`partition_pg_max`, `grid[]` layer/width/pitch/offset/nets, continuous across abutment) |
| `partition_types` | `{type: {module, outline_um, hard, kit, buses[], ft_slots[], clock{tap_um, layer, insertion_ps, insertion_tol_ps}, reset{tap_um, sync_stages}, contents[]{inst, module, status reuse/rework/new, kit, geom_pass, origin_um, outline_um}, channels[]{rect_um, reason}, ft_track_frac}}`. A replicated type is listed once. |
| `partitions` | `[{name, type, origin_um, orient}]` |
| `ports` | `[{id, src{part,bus}, dst{part,bus}, width, kind data/ctl/clock/reset, face, layers, window_um, order lsb_low/lsb_high}]` |
| `lanes` | `[{id, ports[], fixed_cycles, reach_um (override, e.g. half-cycle; can only lower 405), route_layers (<= M7), param}]` |
| `clock` | `source`, `insertion_ps`, `insertion_tol_ps`, `neighbour_skew_ps`, `face_xing`, `spine{layers, root_um, topology}` |
| `reset` | `source`, `sync_stages`, `data_reset` (false), `epoch_bit` (true), `release` ("pipelined" = owner reset rule; "counted" legacy), `relay_um` (405), `part_depth` (K), `regions[]{name, parts, root_um}` |
| `latency` | `{lanes: {lane: {cycles, stations, faces, fixed, param}}}` (generated) |
| `budgets` | see above |

`validate()` checks the structure and the references:
- unique names;
- known types, partitions and buses;
- bus direction and width on both port ends;
- layer direction matches the face;
- every bus bound exactly once;
- lane continuity through ft slots;
- each port in exactly one lane;
- latency keys are known lanes.

The geometric and budget checks are G0 (`check.py`).

## G0 check and G1 render (`check.py`, `render.py`)

```
python3 tools/die_plan/check.py PLAN.json [--out DIR] [--png] [--strict]   # exit 1 on any ERROR; writes DIR/g0_report.json, DIR/die_plan.png
```

The checks are listed in the `check.py` docstring:
- schema;
- geometry and grid;
- abutment (faces coincide, pins on track in both frames, no shared tracks, identical pin tables across a replicated
  type);
- layers <= M7, and no signal on M8/M9 (`m89_signals`, R3);
- face density (<= 6 pins/um over any 10-um window, <= 2 layers, pin/track <= 0.6);
- cut sweep every 250 um, as full line and as per-partition segment. Capacity counts the partition ft layers M4-M7
  times `ft_track_frac` (default 0.25); the die layers add no signal capacity (R3). The M8/M9-only ratio is still
  reported, in the research-sweep form, as information;
- hops <= reach (405 um, R3) and ft stations <= `ft_station_max_um` (405) apart;
- latency table complete and equal;
- a clock tap and a reset synchronizer per partition type;
- leaf bindings;
- `leaf_output_via[]` {leaf, pin, via, in, out} on a partition type (opt-in, `leaf_output_via.py`): output bit `pin` of `leaf` enters `via`.`in`, and all
  readers get `via`.`out` instead (a status bit crossing clocks in the block that owns both); `bind_verify` then demands exactly that source.
- `leaf_input_copies[]` {leaf, pin, in, copies} on a partition type (opt-in, `leaf_input_copies.py`): input bit `pin` of `leaf` drives many loads; the added port
  `in` gets `copies` kept copies of its in-boundary register (same d bit, same clock, 0 added cycles); `bind_verify` demands the source and stages of `pin` at each.
  Seat a copy in `relay_sites` by its instance name `u_lic<i>_<k>`: names depend on the flow; read the placement log (`OT_RELAY_SITES placed N flops FIRM (plan keys unmatched: M of T)`, M must be 0).
- `leaf_reset_from[]` {load, pin, source, port} on a partition type (opt-in, `leaf_reset_from.py`): the reset pin of leaf `load` is driven by the output `port` of
  leaf `source` in the same partition instead of the partition reset; `bind_verify` then demands exactly that source.
- hard cores (COORD 10-23 CORE-KS): a type over 400k cells needs `hard_cores[]`; core pins on the plan tracks after
  `track_offset_um` and the orient (M2/M3 skipped in mirrored die frames). Cell estimates come from `cells.py`
  (`type.cells`, `contents[].cells`, or evidence files in the plan dir: `cells_est.json`, `plan_notes.json`
  cells_per_type, `l1_cores_v3*.json`, `inputs/cells_evidence.json`, `cells/*.stat`; or `--cells-evidence FILE`);
  `python3 tools/die_plan/cells.py PLAN.json` lists the types over 400k without cores;
- core faces (`core_faces`, PLAN-TOOL4): every hard-core port sits on a core face that faces its partner (partition
  face via `buses[].leaf` / `contents[].bind` `bus:`, or another core / placed leaf via `net:` binds or the
  `core_conns.json` sidecar `{type: {core: {port: ["bus:B" | "core:C" | "leaf:L" | "face:N"]}}}`). ERROR when the
  mean best cosine (pin face normal vs direction from the core centre to a partner) is < -0.1, WARN up to 0; the
  message names the face to re-pin to. Cores with no known connectivity are WARNed as unchecked;
- completeness (`complete`, COORD 10-23): a missing field is an ERROR, counted per field in `summary.complete`:
  cells, `track_offset_um` on every hard core, a clock method (`tap_um` / `taps` / `tap_mode`), the die
  `clock.common_latency_ps` (R4 owner rule: the one target every partition balances its face flops to; also the
  vclk latency), type `insertion_ps` equal to it, a reset sync, face-flop pin geometry, and `internal_stations[]` for
  every estimated internal reg-reg connection over `ft_station_max_um` (R3-INTERNAL).

G0C (COORD 10-23): the `hard_cores`, `core_faces` and `complete` findings are ERRORs only with
`check.py --completeness`; plain G0 reports them as WARN `[G0C] ...`. `summary.g0c` lists findings per partition type
(`g3_eligible` = types with none and no die-level gap).

Clock mesh continuity (COORD PATH-S81-PD12 ruling A, 2026-10-27, all dies): `die_clock_mesh.py combo` emits a VIA89 at
every M8 x M9 mesh strap crossing BY DEFAULT (`--no-mesh-vias` = diagnostic only). `check.py --clock-build DIR` (repeatable)
is a plain G0 ERROR (G0 and G0C) unless the mesh in DIR is one connected net: `meta.mesh_vias` >= the crossing count of every
region (macro-clipped straps counted as combo emits them) and, when routed, `OT_MESH_VIAS` >= that count in every
`combo_<corner>.log`. The same check (`die_clock_mesh.mesh_via_findings`) refuses `die_sta_related.py --mesh-signoff` and
BLOCKs `die_clock_mesh.py report`; `die_clock_mesh.py meshvias DIR` runs it alone (exit 1 on a finding).

Cross-die G0C rules (PLAN-TOOL5, COORD DIE-PLAN VISUAL REVIEW 10-23 (a)-(e); `die_io.py`, `reach.py`, `xdie.py`; all
ERROR only under `--completeness`, counts in `summary.xdie_counts`):
- `die_io_plan` (a): every IO-class content (SerDes, UCIe, HBM PHY; catalog `die_io.CLASSES`, module regex -> off-die
  signals + bump pitch, ASSUMED class counts) has a `die.io` window of its `iface` over it, within
  `budgets.io_edge_max_um` (200) of a die edge, with `signals <= sites`; one window carries the host link (`host: true`
  or `iface: host`). `python3 tools/die_plan/die_io.py plan PLAN --out PLANDIR/die_io.json` (or `--inplace`) proposes
  them (footprint = the PHY content's outline, host = the link PHY nearest the host logic: CONFIRM). check.py reads
  `PLANDIR/die_io.json` when the plan has no `die.io`.
- `cut_lines` (b): bits per cut at every partition face line (abutted port bits + ft routes crossing it) against the
  partition pin layers (M4-M7) x `pin_track_max` (no M8/M9 signal tracks, R3). The 250-um sweep (`cuts`) never lands on a face,
  so it never counted abutted neighbour links (most lanes on S81 / KV / HBM).
- `reach` (c): one per-layer measured reach table for all dies (`reach.py`, source results/arch/die_reach_m89_1022.json:
  M4-M7 452.5 measured -> 405 owner local plan; M8 1001.2 / M9 1012.8 are clock / reset references, never a signal
  reach). A hop routes on `lane.route_layers`, else `layer_budget.ft_route_layers`, else M4-M7, always restricted to
  M4-M7 (R3; `ft_reserved` no longer routes hops over the top); ERROR when hop > `budgets.reach_margin` (0.9) x the min
  reach of those layers (364.5 um). `die.reach_um` only WARNs.
- `face_tracks` (d): per partition face, every 10-um window: pins / usable (PG-free) tracks of the face's allowed pin
  layers (type `face_layers`, else M4..`partition_signal_max` in the face direction; an M8/M9 face layer adds no track)
  <= `pin_track_max` (0.6), all layers together and per layer.
- `ft_budget` (e): per type, ft bits through the partition on its own layers (E-W slots on M4/M6, N-S on M5/M7,
  turning slots on both) <= usable tracks across the type x `type.ft_budget[L]` (default the type's `ft_track_frac`,
  0.25). No over-the-top M8/M9 ft (R3).

R4 (owner clock rule, COORD 10-23 19:55; gate SUPERSEDED by owner decision 5, 2026-10-24): `OT_TAP_CHECK` (tree
insertion) and `OT_CLOCK_TAPS` (sinks per tap) only WARN. The clock gate is the RELATED launch/capture flop-pair skew
with CPPR <= 80 ps at TT and FF (seam and intra-partition pairs) plus propagated-clock STA closing TT setup / FF hold
(60/25 ps); face-flop spread is an INFO column.  Local tap trees: balanced to the common latency within
`clock.local_window_ps` (20) by tap_balance.tcl (step `clock.local_tol_ps`, 10).
Tap method (CP1 r8 RULING, COORD 10-23 21:26): every partition gets a GRID of clock taps at `budgets.tap_pitch_um`
(default 400 um, or type `clock.tap_pitch_um`), every sink on its nearest tap, trees balanced to the common latency.
`clock.tap_mode` `grid+sinks` (alias `sinks`) only ADDS sink-anchored taps (taps.py) for face-register clusters after
the grid taps; they never replace the grid.  Kit SDC seam-hold padding: min input delay = -`clock.insertion_tol_ps`.

A synthetic 24x24-partition plan (22k ports, 960 lanes) checks in about 5 s, including the render.

The render (G1, for GEOM-REVIEW) shows:
- partitions coloured by type, with names and orients;
- port windows;
- lanes, with width as line weight;
- stations (dots), clock taps (stars) and the spine root;
- channels (hatched);
- G0 errors in red.

## Generators (`gen.py`)

```
python3 tools/die_plan/gen.py latency PLAN.json [--inplace] [--out DIR]
```

This writes `latency.lanes` back into the plan (with `--inplace`), `<die>_lat_pkg.sv` (one `localparam int` per lane,
named by `lane.param` or `LAT_<ID>`) and `<die>_latency.json` (the compiler's input, which carries the plan digest).
A die-IO lane counts 1 cycle: the boundary flop of its partition end.

## Reset wavefront (`reset_tree.py`, lane RESET, OWNER RESET RULE 2026-10-24 + DECISION 13)

One tool for every die (replaces the per-tap `u_rsync_t<i>` synchronisers, KV-G3's per-partition tree, S81's
`ot_dp_rpipe` chains and the superseded equal-depth `pipelined` die tree).

```
python3 tools/die_plan/reset_tree.py offsets PLAN.json [--out J]   # per-partition release cycles (compiler, benches)
python3 tools/die_plan/reset_tree.py all  PLAN.json        # G0 rule check (also run by check.py: summary.reset)
python3 tools/die_plan/reset_tree.py type PLAN.json TYPE   # one type: entry, depth K, relays, outs, release after pin
python3 tools/die_plan/reset_tree.py render PLAN.json TYPE [--png F]   # review picture of the type's tree
python3 tools/die_plan/kit_rsync.py PLAN.json TYPE KIT_RTL_DIR [--release wavefront]   # bound kit -> tree + rst_o
```
(any form takes `--release wavefront` to price a plan that has not switched yet)

- Switch a plan: `"reset": {..., "release": "wavefront"}` (optional `relay_um`, `hop_um`, `in_sites {type: [x, y]}`,
  `root_part`; hard types `partition_types[T].reset.depth` / `tap_um`). G0 checks every type's tree (hops <= relay_um,
  equal depth inside the type) and that every partition's IN pin has a parent `rst_o` within `hop_um` (errors list the
  long hops: move the IN pin -- hard types: `reset.tap_um` on the face toward a soft neighbour).
- Generated kits (`gen.py rtl` + `gen.py phys`): the wrapper gets `u_rst_in` (or `u_rst_root` in the root's type),
  `u_rrl_<k>` and `assign rst_o_<k> = ...`; `io.tcl` / mock LEF place `arst_n` at the IN site and `rst_o_<k>` (OUTPUT)
  at their face sites; `reset_tree.tcl` places every relay FIRM and prints `OT_RESET_TREE ... PASS|FAIL`; sdc_lint
  budgets `rst_o_<k>` like a data output. The die top wires parent `rst_o_<k>` -> child `arst_n`.
- Bound kits (`bind.py kit-rtl`): run `kit_rsync.py` before `gen.py phys --kit-rtl`; it replaces `u_rst_sync` (or
  old per-tap / tree lines), adds `output wire rst_o_<k>` to the bound module and the port-only wrapper (+ the
  `.rst_o_<k>(rst_o_<k>)` connection) and writes `reset_tree.tcl`.
- Release: root partition `sync_stages + K_root`, child `release(parent) + entry + K` (entry 1, or `sync_stages` in the
  root's type); simulated in `test_reset_wavefront.py`. Boot benches hold the die reset >= `max_release` clocks.
- `face_keep.tcl` keeps the reset relays through ORFS eliminate_dead_logic (a tap with no RTL load still gets its relay).

## G2 probes (`g2.py`, redefined by COORD on 10-23)

```
python3 tools/die_plan/g2.py all  PLAN.json --out DIR [--worst 5] [--adjust 0.5] --run   # -> DIR/g2_report.json
python3 tools/die_plan/g2.py die  PLAN.json --out DIR --run
python3 tools/die_plan/g2.py part PLAN.json --out DIR (--types a,b | --worst 5) --run
```

When partitions abut, the die has no signal route of its own, so G2 has two parts.

**(a) Die probe.** This covers the die-level nets only: the clock spine (spine root to every partition's clock tap) and
the reset spine (root to every reset tap), routed on the die layers.
- The partitions block M1-M7. Areas listed in `die.channels` stay open.
- `die.pg.grid` stripes are M8/M9 obstructions.
- It reports GRT overflow per layer, wirelength, and root-to-tap reach (max and p90).

**(b) Partition FT probes.** These run once per partition TYPE, on the N worst types by G0 (worst cut-segment ratio,
then face pin density).
- The partition gets its exact outline and pins (the kit `io.tcl` and `make_tracks.tcl`).
- Each pin bit gets a flop beside its pin.
- Each ft bit gets its station flops: data plus the epoch bit, at `regs_um` or spread evenly along the in-to-out route.
- Leaf blockages come from `contents[].origin_um/outline_um`, as obstructions M1..`obs_max` (default M5) plus placement
  blockages.
- Then it runs detailed placement, GRT on M2..M7 with `--adjust` capacity left to the partition's own logic, and DRT
  pin access.
- It reports overflow, wirelength and no-access counts.

PASS means every probe finished, total overflow is 0, and no pin is without access.

Probes are read-only diagnostics, run directly in docker with `--memory` equal to `--memory-swap`. Memory is set by
`--mem`: 64 GB by default for the die probe, 32 GB for a partition probe. The S81 frame-sized fa probe peaked at 33 GB
(GRT about 4 min), so run it with `--mem 48` on a host that keeps at least 64 GB free.

## G0 census coverage (`census_cov.py`, mandatory from COORD 10-23 06:45)

Every plan declares `census`. It is either `[{rows, map, note}]` (paths relative to the plan) or `{"none": reason}`.
`none` is only for synthetic or proof plans, and it raises a WARN. Leaving `census` out is an ERROR.

**`rows`** is an FT census (`tools/die_feedthrough` census JSON `groups[]`, or the `<die>_lanes.tsv`). Each row has
`src, src_bus, dst, dst_bus, kind, bits`.

**`map`** is a JSON file with these keys:
- `parts`: instance to partition (exact names);
- `rules`: `[[regex, partition|group]]`;
- `groups`: a group to partition list, used when a census block is re-derived as several partitions;
- `collapse`: pass-through regexes, such as `^ld_` landing cells;
- `exempt`: `[{match, kind: clock|reset, replaced_by, reason}]`.

G0 checks:
1. Unmapped instance is an ERROR.
2. For each directed partition pair, planned lane bits (data width; an ft lane counts once) must be at least the
   as-built bits. Otherwise the shortfall is reported as `dropped` (ERROR).
3. Reset or clock rows count as dropped unless an explicit `exempt` entry lists them. Exempt totals appear in the
   summary.
4. A group spanning several partitions gets a WARN: the traffic inside it needs a finer census.

## TYPE-DEDUP (`dedup.py`, `gen.py dedup`; opt-in, writes a copy)

```
python3 tools/die_plan/dedup.py analyze  PLAN.json [--fix-order] [--out report.json]
python3 tools/die_plan/gen.py   dedup    PLAN.json --out-plan COPY/die_plan.json [--fix-order] [--only canon,..]
python3 tools/die_plan/dedup.py variants PLAN.json [--rtl BOUND_RTL_DIR]     # bound modules per plan type (kit count)
```

Merges near-duplicate partition types only when the merge is exact: the same netlist key (outline, bus interface with
leaf binds, ft slots, contents with params, hard-core modules) and, per instance, an orient under which every port keeps
its die pins and the instance's type-frame pin table equals the canonical type's. `--fix-order` also accepts members
that match up to the bit order of some ports (same faces and tracks) and re-solves port / type orders die-wide as
parity constraints; the provenance lists the re-ordered ports and the other types whose pin tables change (their kits
regenerate). A bound-RTL gate (default `PLANDIR/bind/bound_r8/rtl`) keeps a member whose bound netlist differs (R8
pads, narrowed ports) as its own type. Members that differ only in contents params are reported STRAP candidates, and
members that differ in ft-slot population FT-POP families; neither is merged (no tie-offs: a strap is a planned lane
from a configuration register, an unused slot is an unbound bus). Ports, lanes, latency and census are never changed;
`verify()` re-checks that, and the output must pass G0 (`check.py`) like any plan. Results: `results/type_dedup/`.

## Whole-die CI (`die_ci.py`, lane DIE-CI, owner-approved 2026-10-24)

```
python3 tools/die_plan/die_ci.py run [--mode commit|nightly] [--g2 auto|all|none] [--views-root DIR]   # -> results/die_ci/<date>_<sha12>/
python3 tools/die_plan/die_ci.py margins --derive --out tools/die_plan/die_ci_margins.json            # liberty-derived margin numbers
```

One entry point re-runs the whole-die prototype of every plan (s81, s81_head, qwen_compute, qwen_kvsys, hbm; hbm_arch B2
once on main) on one sha: G0 + G0C (one `check.py --completeness`), cross-die (PLAN-TOOL5 in-die rules + `xdie_io.py`
on the rack tables), G2 (`g2.py` die + 5 worst types; CARRIED in commit mode when the plan and G2 tools are unchanged),
census + latency consistency (the `<die>_latency.json` carrying the current plan digest equals `Plan.lane_latency()`),
and die STA through DIE-STA's `die_sta.py` (ILM) on a sub-top of the partitions registered in `die_ci_views.json`,
with stand-in budgets (kit SDC contract composition, else the R2 face-flop estimate) for every other seam.
Per die: `<die>.json` + `<die>.md` (gate status, counts, worst seam slack, deltas vs the previous run); `SUMMARY.md`.

Margins (`die_ci_margins.json`, derivations inside) are added ON TOP of the AGENTS.md policy and reported next to the
policy slack: crosstalk per seam (|MCF-1| x R_eff x Cc over 2 x pin_reg_p90; OpenSTA has no SI), IR drop (PDNSim when a
die PDN database exists, else 5 % VDD stated -> late cell derate via the alpha-power law), flat OCV
(`set_timing_derate`). `check_margins` refuses any value that would relax the policy. Until the owner rules on the margin values, the die STA gate is
the policy slack (TT setup / FF hold, 60/25 ps); the margined slack is an INFO column.

Schedule (localhost systemd user timers, `systemd/`): `die-ci-commit.timer` hourly runs `die_ci_cron.sh commit` when main
moved with changes under tools/die_plan or physical/die_plan; `die-ci-nightly.timer` 02:30 Pacific runs the full set.
The runner picks a scratch2 host with `ot-run --pick`, runs there via `ot-run`, copies the run back to
/srv/opentallas-scratch/claude/die-ci/results, commits the JSON/MD to branch `claude/die-ci-results`, and keeps the
`DIE-CI LATEST:` line of ~/coord/HANDOFF.md current.

Optional FT bit sites: a slot may declare `bit_sites_um` as internal stages j=1..stations-1, each containing width+1 cell lower-left x/y coordinates (payload bits then epoch), and `bit_site_cell_um` as the allocated width/height envelope. The physical generator emits exact sites; the hook requires real row/site alignment, row orientation, core bounds and master dimensions. Slots without this declaration keep their existing placement. Validate actual macro/cell overlap and paired-bit reach in the placed ODB before routing; coordinates alone do not establish those gates.

## Sign-off scope (ruling 9.13, 2026-10-24)

Only die-plan kits are signable: kits generated from a die plan (`gen.py phys` / `gen_phys.py`), with the die-plan SDC
vocabulary (`sdc_lint.json`) and the IO virtual-clock overlay that `signoff.py` applies. Legacy `physical/ref_tile`
kits cannot be SIGNED (no `sdc_lint` vocabulary, no IO vclk overlay); they are re-kitted in die-plan form (G3) before
sign-off, never signed as they are.

## Die clock (`die_clock.py`, lane CLOCK, owner decision 5 2026-10-24)

    die_clock.py run PLAN --out DIR [--leaf-um 1000] [--rep-um 450] [--pad sta|level] [--core-early off|pad]
    die_clock.py render DIR --plan PLAN            # tree, keep-outs, tap arrivals, red = hops > 400 um (4W NDR)

The die-level clock from the plan's spine root to EVERY partition clock tap (schema.tap_grid + early core taps), on
M8/M9 with a 2W2S NDR (4W on hops > 400 um), BUFx24 only:
- trunk root -> die centre; binary H-tree bisection (one axis and one leg layer per level).  The top 4 levels may move
  a split +-25 % onto a partition edge when that cuts less related-pair weight (seam launch/capture taps by bits,
  neighbouring taps of a partition): seam neighbours stay on one branch.  Nodes slide along their incoming leg to the
  least-blocked crossing for their outgoing legs (die channels between hard cores).
- one cut count per level (escalated until every legalised segment <= 1.15 rep_um), no buffer on a hard core / PHY
  macro / outside the die, pruned branches end in a dummy first stage, every leaf drives the same number of tap
  drivers (dummies), one equal-stage last-mile chain per tap: EVERY root -> tap path has the same cells and fan-outs.
- `--pad sta` (default): wires keep their geometry and an STA loop (OpenSTA on the exact ladder RC, mean of TT/FF)
  adds wire pads (serpentine) on the faster branch at every node and on each tap's chain, spread over the leg's
  segments.  `--pad level`: every segment of a level / chain index padded to the longest (exact by construction, but
  2-5x the wire on macro-dense dies).
- outputs: ctree.v (module die_ctree: root -> t_<inst>__<port>), ctree.spef, tree.json, place.json, pads.json,
  clock_report.json (insertion, tap skew, slew, related pair skew per seam / intra-partition tap pair, CPPR from the
  lowest common node, OCV 3/5 % on the uncommon path as INFO) and die_sta.py spine files spine_<C>.json
  (`die_sta.py run --spine-branch spine_{c}.json`, or the netlist itself with `--spine-tree DIR`).
- `meta.taps_on_keepout` lists plan taps sitting on a PHY / hard core (a plan defect for the die lane).

## Die STA (`die_sta.py`, G4 seam timing; lane DIE-STA 10-24)

```
python3 tools/die_plan/die_sta.py extract --odb KIT/run/results/asap7/*/base/5_route.odb --out PARTS/<type>   # RCX
python3 tools/die_plan/die_sta.py top  --plan PLAN.json --out DIE/die_top.v [--views VIEWS]   # = die_top_struct.v
python3 tools/die_plan/die_sta.py run  --top DIE/die_top.v --parts PARTS --out OUT [--mode ilm|flat|etm]
        [--corner TT --corner FF] [--spine-branch DIE/spine_branch.json | --spine-tree CTREE_DIR]
        [--die-spef DIE/6_final.spef] [--crpr-pairs 200] [--intra-pairs 200] [--no-stitch] [--threads N]
python3 tools/die_plan/die_sta.py compare OUT_FLAT/die_sta.json OUT_ILM/die_sta.json --tol 2
python3 tools/die_plan/die_sta.py replica --netlist P/6_final.v --spef P/6_final.spef --n N --out DIR   # capacity
```

`PARTS/<x>/6_final.v|.spef` per partition (found by the module name in the netlist; `6_final.sdc` names the clock
ports).  Seams are found from the die top (every internal net from a partition output to another partition's input)
and reported per `src->dst/bus`: worst slack, path count, violating endpoints, TNS, launch/capture clock arrival.
Constraints follow AGENTS.md: one clock on die `clk`, propagated through each partition's own routed tree, 60 ps setup /
25 ps hold uncertainty, CPPR on (`sta_crpr_enabled 1`).  Gate (owner, BRIEFING decision 5, 2026-10-24): setup at TT
and hold at FF >= 0 (the default `--corner TT --corner FF`) AND related launch/capture pair skew with CPPR credit
<= 80 ps at TT and FF, seam pairs and intra-partition pairs.  `verdict`: `setup_<c>`, `hold_<c>`, `pairskew_<c>`
(worst |skew| with CPPR), `pairskew_<c>_over` (pairs over 80 ps before credit: conservative), `pairskew_<c>_pairs`,
`ffspread_<c>_info` (max-min face-flop spread per partition, INFO only, no longer a gate), `status` PASS / FAIL /
NOT RUN.  SS may be run for information and never gates.
Related pairs: every seam bit's launch registers (fan-in startpoints of the source pin) x capture registers (fan-out
endpoints of the destination pin), all combinations; skew = capture - launch clock arrival at the CK pins (pin
arrival properties, no per-bit search; hold side late capture - early launch, + hurts hold; setup side early capture
- late launch, - hurts setup).  CPPR credit (`check_crpr` of the launch->capture path) is searched for the
`--crpr-pairs` worst pairs (each seam group's worst hold- and setup-side pair).  Per corner `pairskew[group]` (n,
max/min raw and `_cppr`, worst pairs, p99 |skew|, over) and the summary `pair_skew`.  Intra-partition pairs (flat
mode, `--intra-pairs K`): the K worst internal setup and hold paths of every partition instance, skew = capture -
launch arrival -/+ CPPR -> `intra[inst][max|min]` (worst, pair, p99, over); ILM drops internal paths (not timed),
a stand-in partition has 0 pairs.
Die spine: ideal by default (taps at the plan's common latency), `--spine-branch` (CP2 H-tree branch offsets as
source latency on every tap pin), `--spine-tree DIR` (DIR/ctree.v, module `die_ctree` with input `root` and one output
`t_<inst>__<port>` per partition clock tap, + DIR/ctree.spef from die_clock.py: instantiated as `u_dieclk`, die clk ->
root, each tap pin -> its output, one clock on clk, so CPPR sees the real common path; a tap without an output is an
error), or the routed die SPEF.  All current plans (s81, qwen_compute, qwen_kvsys, hbm) have no channel ports, so
every seam wire is a zero-length abutment; channel seams need the routed die SPEF.

SPEF stitch (lane CLOCK 10-24).  OpenSTA (2.6.0 and the fleet be771a0) keys a parasitic network on the top net it
reaches from the driver pin, while `read_spef -path <inst>` leaves a partition's port nets on the partition-internal
net: every net crossing a partition port (clock tap nets, both halves of every seam) lost its routed RC in the die
run.  Tiny proof (two instances of a 4-cell partition, port-net RC 1.5 k + 1.5 k on the tap, 0.8 k + 0.8 k / 1 k + 1 k
on the seam halves, TT): tap-wire delay 16.7 ps -> 0.0, flop CK arrival 49.6 -> 18.2 ps, seam slack 140.3 ->
190.5 ps (50 ps optimistic) against the flattened netlist + SPEF; identical on both binaries.  Now each partition
(and die_ctree) SPEF is split once per module into `OUT/stitch/<module>.core.spef` (no port nets, read with `-path`)
and every top net joining partition ports is written as ONE network in `OUT/stitch/stitch.spef` (port-net segments
with the instance path prefixed, the partition `*P` nodes as junction nodes, plus the die-level segment of
`--die-spef`, whose remaining nets go to `die.core.spef`), read last without `-path`.  Coupling caps are grounded on
the local node (read_spef default).  Port nets joining two top nets (partition feedthroughs) or unconnected ports stay
in the core SPEF (`stitch.skipped_multi_top`).  Stitched == flattened to < 0.01 ps (test_die_sta.py, flat and ilm,
with and without die tree / die segment).  `--no-stitch` restores the old reads.

Modes:
- **ilm** (default, continuous die check): each partition is replaced by its interface logic model, extracted from
  the routed netlist: fan-out of every non-clock input to the first register, fan-in of every output back to the
  launching registers, the clock network of those registers, and every other cell on a kept net as a side load (that
  pin only), so kept nets keep their exact RC and pin load; the SPEF is filtered to the kept nets.  Corner independent
  (one abstract per type, cached in `OUT/ilm/<module>`).  Internal reg-to-reg paths are not timed (that is the kit's
  own signoff).
- **flat** (signoff): routed netlists + per-instance `read_spef -path`, stitched under the die top.
- **etm**: OpenSTA `write_timing_model` per type and corner.  NOT a verdict: OpenSTA be771a0 writes clock->output arcs
  from the max arrival only (`MakeTimingModel::min_max_`), so ETM hold is optimistic.  KV pair e5e6: ETM vs flat
  -82 ps setup / +73 ps hold.

Validation (KV pair e5e6, routed kv3_io_cor_v1 | kv3_io_ft_v1, 4 seam groups, TT / FF / SS): ilm == flat to
0.000 ps on every seam slack and face-flop spread, ilm 2x faster than flat.  (That pair: TT setup +93.7 ps, FF hold
+231.0 ps, spread TT 24.8 / FF 20.1 ps: PASS.)

Flat capacity (OpenSTA be771a0, `replica` of routed kv3_io_cor_v1, 16 threads; results/die_sta/capacity/SUMMARY.json):
linear from N=8 to N=512 (73.4M instances, 172.8 GB, 5817 s; ~2.4 KB per instance).  Split: 2.4 KB per logic cell,
0.9 KB per tapcell (no timing: strip), 3.9 KB per net of parasitics (1.1 KB with `--reduce` = read_spef -reduce, seam
slacks unchanged to 0.000 ps on KV e5e6).  The serial SPEF reader dominates time (~7 MB/s; -reduce halves it again).
Full die (400 x 400k logic cells): ~970 GB with full parasitics = NOT feasible on a 1 TB host; ~540 GB with
`--reduce` = feasible, ~19 h per corner (one process per corner, TT and FF on two hosts).  The continuous G4 check is
`ilm` (seam-exact); flat `--reduce` is the signoff run.

### Master-plan and infrastructure-site analysis

`python3 tools/die_plan/die_infra.py master-plan PLAN --out OUT` and
`python3 tools/die_plan/die_infra.py sites PLAN --out OUT` provide the shared
static planning reports for METHODOLOGY 12.7–12.9. The first command writes the
traffic census, road/bay/entry-pin model, gate report, render and **unfrozen**
partition/core slice data; the second reports infrastructure-site sufficiency.
Missing clock geometry or worst-case regional IR remains NOT RUN and prevents
a passing aggregate verdict. No production kit generator is changed by this
analysis-only integration. The slice consumer, pushed-down cell implementation
and experimental core clock predictor remain on their development branches.

These are plan models, not routed/signoff views. The current road model groups
traffic at declared bank/port centroids; exact indexed-bit routing and epoch
accounting are being integrated separately. Analytic clock insertion uses its
recorded calibration and does not qualify a replacement clock tree. Review the
actual bit geometry, independently check reported numbers, and complete the
real-clock die STA/GRT gates before freeze. New production routes still require
matching per-die canary coverage for the source bytes they use.

## Parent-tile local clock trunk (`parent_trunk_dme.py`, `parent_trunk_insert.tcl`; OPT-IN, DIE-QC-15)
Upstream of the DIE-QC-14 lane planner (results/die_qc14_1028/a0trunk/trunk2.py; COORD 11:16: no release kit from a
lane-local planner). Plans ONE trunk from a parent tile entry (ICG site) to every glue-cluster root and hard-child clock
pin: greedy zero-skew DME of CKINVDCx16 stages, even parity by construction, balance by WIRE LENGTH (bridge
elongation, repeaters at the corners, stages only in parity pairs, no pad stacks), legs priced on legalised geometry with
the measured stage table `parent_trunk_stage_table_ckinvdcx16.json`, child pins at the 12.3 contract (`--child-ins`).
`corr` re-balances the SAME topology from measured (routed) arrivals (plan iteration, not an ECO). `tcl` writes the
ICG/TI/TS lists that `parent_trunk_insert.tcl` inserts + legalises on the placed parent db. Child pin offsets
(`--pin-offset MODULE=dx,dy`) need an orientation (geometry `orient` or `--orient-rule X`), else the plan fails closed.
Nothing calls these by default; every other tool is unchanged. Output is byte-identical to trunk2.py for the same inputs
(A0 nk q0 -> q4 chain CHECKED; `test_parent_trunk_dme.py`).
OPT-IN (DIE-QC-17) `plan --topology bipart`: balanced top-down bipartition topology in place of greedy nearest-pair
merging (which can leave a far singleton for the root merge; A0 nl a0cl1 carried 1051 of 2043 um elongation). Variants
(root split children|glue vs geometric, cut by count or by estimated latency balance, first-cut axis, root-merge pull
toward the entry `--bipart-pull`) are embedded with the same wire-length merges; the one with the smallest plan-model
OCV-INCLUSIVE spread (approved clock AOCV table `--aocv-table`, hold convention, CPPR at the pair's LCA) wins and the
whole variant table is recorded in the plan summary. `ocv PLAN ARR_TT ARR_FF` gives the same OCV-inclusive spread on
measured (routed) arrivals, the trunk acceptance number (<= 60, ROUTED + OCV). `--topology greedy` stays the default
and is byte-identical (A0 nl q0 cmp CHECKED).
OPT-IN (QC-A0-KITS-9) `plan --ungated-split`: geometry clusters flagged `"ungated": true` (input-face registers, enable
state, reset landing) form the UNGATED face branch; every other cluster and every hard child form the GATED branch behind
ONE ICG (QC-PG-4 tile-root structure, OWNER option c). Each branch is planned as before (greedy or bipart), the ICG is a
node at the gated root (+ `--icg-offset`, its delay charged to that branch only) and the ROOT merge balances face vs gated
latency by wire length. The root leg starts at the tile entry on the clock port net (tcl `ROOT_NET`/`ICG_IN`);
`parent_trunk_insert.tcl` maps ROOT_NET to CLK_NET and, with `ICG_INST`, reuses the RTL ICG (its GCLK net = gated root,
RTL ENA/SE kept) instead of creating a tied one; `OT_PT_NO_IO=1` skips read_db/write_db for an in-flow caller. ocv and
corr walk the ICG node; eco refuses split plans (fail closed). Without the flag nothing changes (DIE-QC-18 nk s0 regenerated
byte-identical, CHECKED); a geometry with ungated clusters and no flag fails closed.

## Equivalence after a post-route netlist edit (mandatory for sign-off candidates; LEC-NEW, owner 2026-12-06)

Applies to every candidate whose routed database was edited after the route: eco2 / eco_loop sessions, capskew or
serdes-arm ECOs, hold pads, clock retaps, hand edits, and the `output_net_identity` rewrite of `6_final.*`. Run both
checks after the finish step and before export, through ot-run, on the exact `6_final.odb` / `6_final.v` that is signed:

1. Structural: `eco_struct_equiv_run.sh SEED.odb KIT/.../6_final.odb KIT/eco_struct_equiv` (SEED = the routed database
   the edit started from). Buffers, inverter pairs, ties, resizes, net renames and retaps inside one buffer tree pass;
   anything else is listed. Exit 0 EQUIVALENT, 4 DIFFERENT_DECLARED (latch bypass, added register rank: check the
   listed pins against the declared change and its lag-consumer spec, never against golden), 1 DIFFERENT.
2. Formal: `lec.py KIT --netlist KIT/.../6_final.v --out KIT/lec_routed` (kit RTL vs final netlist). auto_export reads
   `KIT/lec_routed*/lec.json`; its `netlist_sha256` must be the exported `6_final.v`.

Record: `KIT/EQUIVALENCE_PENDING.json` `equivalence` = PASS (formal EQUIVALENT, or structural EQUIVALENT against a seed
that is itself proved) | DEFECT (undeclared difference) | PENDING (not run, or a declared cycle change whose consumers
are not yet updated), with the two result paths. The count does not gate on it (owner 11-29 / 12-05); a DEFECT is a
known defect on that record. Keep the seed database until the structural check has run: without it only the formal
check is possible (cbn_q11__cl49ae4555 eco49, 12-06).
Known formal-model limits (12-06, KV ec3): a falling-edge flop in front of a rising-edge flop on the same clock is read
by lec.py as a full register (model it as a wire to compare); a core clock pin moved to a per-core clock port by
`clock_taps.tcl` differs from kit RTL by name.

## Real-block die check (`die_real_block_check.py`; HEAD-BLOCKRAIL 2026-12-07)

Checks a stitched die database against the real routed block databases, never the abstracts. Schema
`opentallas.die_real_block_check.v1`.

    DIE_ODB=die.odb MANIFEST=manifest.json OUT=check.json [RESERVE_DIR=dir] [RULE=strict|m1only] [MASTERS=a,b] \
        openroad -no_init -python -exit die_real_block_check.py
    python3 die_real_block_check.py merge check.json part1.json part2.json      # combine MASTERS= parts

- `manifest.json`: `{"masters": {"<die master>": {"odb": "/path/6_final.odb", "sha256": "<hex>"}}}`.
- `RESERVE_DIR`: `reserve_<master>.tsv` with an `instance` column; only FILLER/DECAP instances may be listed.
- `RULE`: default `strict` (block signal M1, M2 or M3 over a die cell body fails); `m1only` fails on M1 only and counts
  M2/M3 in `cell_detail`.
- Read `verdict` from the JSON: `openroad` exits 0 for a completed FAIL; `merge` exits 1 on FAIL.
- Fails closed, per master (`fail` counts): no real database or sha mismatch, outline or signal-pin mismatch, die supply
  via landing on the wrong / no / only part of same-net block metal, an instance without a landing, a die cell over an
  unreserved block instance or block signal metal, a bad cell rail, a bad reserve list, die metal on another block net.
  Die level: standard cells outside every block, no supply vias, masters not checked.
- Not checked: spacing and width rules (positive-area overlap only), cut layers, die cell metal against die routing,
  block routing obstructions, RTL identity. `die_shape_on_other_block_net_first_source` records only the first block shape
  found per die shape. "Same net" for a die signal shape means a block net whose pin on that instance is connected to
  that die net.
- Cost (HEAD die, one thread): die read and shape extraction about 300 s per process; large blocks need up to about 48 GB.


### Repositioning a blocked M7 core clock pin

For an early core clock in a soft partition, the nearest track clear of the power
grid can put the M7 pin over metal in its own macro. To request a different
track, supply one `clock.core_tap_resite` object in the partition type. This
example uses the KV hub C abstract and type coordinates in µm.

```json
{
  "port": "clk_c2",
  "inst": "u_bound.u_ahub",
  "pin": "ck[1]",
  "lef_sha256": "096f2bd047b8924d3f1e79ada4cd5ec76ecceb566b5c5793a7aea08a649008c4",
  "from_xy_um": [405.6, 1118.88],
  "x_um": 405.472
}
```

For multiple moves, supply a nonempty array of these objects. Each port
and each instance and pin pair must be unique. The generator checks spacing
between the final positions of the moved pins and all other clock and reset
taps. For each move it checks the original M5 pin, bound physical instance, selected
LEF and old M7 overlap. It keeps the same y coordinate and requires a
power-grid-safe x coordinate within 2 µm of both the tap and its original
snapped location. The moved pin must clear M7 metal by at least one track
pitch. A different staged LEF or macro grid snap stops generation. The
option changes no LEF metal or clock budget and grants no layout exception.
Regenerate both partition and parent views and check routing, timing and
DRC before using the new pin in an assembly.
