# Die detailed route (full die, and windows for the GRT-vs-DRT error bar)

## Full die

```
python3 tools/die_region_drt/region_drt.py full --grt <die GRT dir: combo.tcl + combo.v> --kit <die kit> --out <run> \
    [--threads 64 --mem 256 --drt-iters 64]
ot-run --priority die --mem 256 --threads 64 --dir <run> --stage <grt> --stage <kit> -- bash <run>/run.sh
```

`run.sh` re-runs the die GRT script (signal M4-M7 + die clock M8-M9, with the die clock rule below) up to `write_guides`, saves the checkpoint, restores
the platform pin tracks, detail-routes the whole die and writes `result.json` (flow_done, DRC by class, iteration trace,
nets without wire, errors), `routed.odb/def/spef`.  Re-run `region_drt.py report --dir <run>` at any time.

## Violation classification (`drc_classify.py`)

```
python3 -I tools/die_region_drt/drc_classify.py --run <run> [--out DIR] [--report RPT]
```

Read-only, plain python (no OpenROAD; reads only the abstracts it hits).  Works on a running route: the full-die
`drt.tcl` writes `drt_drc.rpt-<N>.rpt` every `-drc_report_iter_step` (5) iterations and `drt_drc.rpt` at the end, so
nothing is classifiable before iteration 5; the iteration trace comes from `drt.log` at any time.  Per violation:
type@layer, source (net-net / net-self / net-instOBS / net-clockcell / net-pin / net-dieOBS), die clock net / cell,
inside a block / at its face / in a channel (with the block type), touching a cut-out abstract window (M1-M7 markers),
touching an abutted pair of block pins (and whether that is a feedthrough).  `drc_class.tsv` (one row per violation),
`drc_class.json` (classes ranked by count with top locations, 20 um hot bins, block types).

## Tiles (`tiles.py`): the die route as independent jobs

```
python3 tiles.py plan  --ckpt <run>/ck/ckpt_grt.odb --out T --jobs 16 --mem 128      # one openroad container
python3 tiles.py route --dir T --jobs J --threads 8 --mem 32 [--shard K/N]            # one container per tile
python3 tiles.py merge --dir T && python3 tiles.py report --dir T
```

Run each step through `ot-run`.  `plan` loads the checkpoint once, assigns every tile-seam crossing once from the whole
die (per net a tree of tiles along its global-route guides that reaches every pin tile; per tree edge one track on the
seam, free of die obstructions and block shapes on both sides) and cuts every tile in forked children.  Both tiles of a
seam get that terminal.  `merge` replays the tile wires into the die database, joins each terminal pair with one wire and
checks every net whose pins lie in routed tiles for opens, and all different-net metal within 1 um of a merged seam for
spacing.  `--shard` splits the tile list over hosts (copy `T` with its `t*/region.odb`).

Proof (HEAD v2 kit, 2 x 2 tiles of 600 um, 2026-12-01): 4,846 of 49,925 nets cross a seam of the 774 busy tiles, 5,002
terminals, 0 crossings without a track; plan + 4 cuts 70 s; 373 of 373 nets in the 4 tiles connected through 10 seam
wires, 0 seam spacing violations; 3 tiles DRC 0, one marker in the fourth (M5 to a block obstruction, cause open).
NOT shown: a full-die run, its merge time and disk (tile databases about 70 MB each), and a full-rule check of the
merged die.

`drt::check_drc` is not used: on databases with ruled (non-default width) wires it reports hundreds of Min Step per
0.36 mm2 that the router does not (HEAD windows: 402-890 with the clock rule, 0 without it); the one examined marker
sits where a default-width wire would meet the wide via, while the database wire is at rule width.  Router DRC counts of
ruled routes are therefore not independently confirmed.

## Sign-off geometry check and the min-feature fill

`die_deck.py run --odb <routed.odb> --out DIR [--fill]`: the platform KLayout deck (`asap7.lydrc`, the deck of the block
merged-GDS sign-off) cut to M4-M9 / V3-V8, on the wires, vias and block pins of a routed database.

`region_drt.fill_min_edges` (`min_edge.py`; applied by `tiles.py merge`) patches the 8-24 nm steps left where the
router stacks NDR vias on different tracks (VIA78 on the M7 track, VIA89 on the M9 track): deck M8.L.1.  Patches only,
routes unchanged.  HEAD rule windows: M8.L.1 13 / 6 / 3 -> 0 with 14 / 6 / 3 patches, no other class changed.

## BEOL SCREEN deck (`beol_screen_deck.py`; SCREEN evidence only)

`beol_screen_deck.py --src asap7.lydrc --out asap7_beol_screen.lydrc` copies the platform deck without its front-end
sections (WELL FIN GATE ACTIVE GCUT NSELECT/PSELECT SDT LISD LIG, their construction layers) and V9. Every M1-M9 /
V0-V8 section is kept verbatim. The front-end rules are the ones that stall for more than 45 h on a whole-chip merged
GDS. The cut fails closed (exit 2) when a section marker moved or a dropped statement touches a metal / via rule or layer.

- **Not a sign-off deck.** Its report is never a merged deck pass, and it cannot make a count or a MERGED-DRC PASS row
  without an owner ruling.
- **Not screened:** V9 / PAD.
- **Platform defects kept:** e.g. the wrong-axis V5.M6 / V7.M8 AUX.2 rules.

`beol_screen_control.sh OUTDIR [IMAGE]` is a seeded positive control. It runs in docker and is not part of CI.

Known platform-deck gap (applies to both decks): M1-M3 S.1 discards any marker that touches an edge under 36 nm
(`with_length(0..36.nm)`). The end edges of 18 nm minimum-width bars always touch it. So two 18 nm M3 bars 8 nm apart
give no M3 marker at all: no S.1, and S.2-S.6 do not fire either. A clean M1-M3 S.1 from either deck is therefore weak
evidence.

## M8 / M9 deck corrections (HEAD-NDR 2026-12-05; reviewed by CODEX-DECKREV, fixed by HEAD-DECKFIX the same day)

Checked against the ASAP7 DRM (`asap7_pdk_r1p7/docs/asap7_drm_201207a.pdf`, 3.18, Tables 3.18.1 / 3.18.2 and Fig.
3.18.1).  `die_deck.py` runs four forms of the deck on the same metal and writes them side by side in `die_deck.json`
(`counts`, `side_by_side`):

| mode (report file) | M8 / M9 W.2-W.4 | M8 / M9 S.4-S.8 | status |
|---|---|---|---|
| `platform` (`platform.lyrdb`) | platform | platform | unmodified rules (no V5 / V7 AUX.2 fix either) |
| `wband` (`wband.lyrdb`) | DRM length bands | platform | CONFIRMED corrections only: the headline (`markers`, `total`) |
| `full` (`die.lyrdb`) | DRM length bands | by shape width | UNDECIDED reading of S.4-S.8; never claim zero on this alone |
| `edge` (`edge.lyrdb`) | DRM length bands | between facing edges | literal reading of the table prose (diagnostic) |

`clean_only_under_undecided_reading` is true when `full` is empty and the headline is not.

- `M8/M9.W.2-W.4` (confirmed): the DRM asks width >= 60 / 80 / 120 nm for length 400-1200 / 1200-1800 / >= 1800 nm.  The
  platform code tests `with_length(0..400)`, `(400..1200)`, `(1200..1800)`: one band short of its own messages; short
  40 nm metal is flagged and nothing >= 1800 nm is checked for 120 nm.  Boundary test: L = 399 / 400 / 401,
  1199 / 1200 / 1201, 1799 / 1800 / 1801 nm on M8 and M9.
- `M8/M9.S.4-S.8` (undecided).  For width: Fig. 3.18.1(b) labels the selecting dimension W1; read as edge lengths, S.1
  (40 nm, both edges >= 80 nm) and S.2 (43 nm) can never bind because S.5-S.8 ask more of the same pairs; and the PDK
  tech LEF `SPACINGTABLE` of M8 / M9 is width-indexed (0.5 um only for width >= 0.5 um AND parallel run >= 1.8 um, 1 um
  for width >= 1 um AND that run).  Against: the table prose says "edges", and in the same figure W1 / W2 label the
  explicitly edge-qualified S.1-S.3 (on every drawn shape that dimension is both the shorter side, "width" by section
  1.2.2 note 9, and the facing edge).  The DRM says these rules "will be revised".  The LEF table does not support the
  unconditional (run-length independent) DRM categories under either reading.
- `full` thresholds: the first form (48b70abbd42) selected with `sized(-(T/2-1))` and fired 1 nm early on all five
  rules (width T-1 selected).  `ot_wide` now removes width T-1 and keeps width T; boundary test at T-1 / T / T+1 with
  gap T-1 (and gap T clean) for T = 60 / 80 / 120 / 500 / 1000 nm.  Markers of lower categories are cumulative (a wide
  shape closer than 60 nm is reported by every rule it breaks).
- Tip to tip (600 x 60 nm wires end to end, 100 nm apart): legal under both DRM readings (facing edges 60 nm,
  shape width 60 nm; S.4 asks 60 nm).  The platform form reports M8.S.7 because `polygons.interacting(long edges)`
  also takes a gap marker that only touches a long SIDE edge.  This is a platform deck artefact: `platform` and `wband`
  keep it (their S rules are unmodified), `edge` and `full` do not report it.  On the w120 region 32 of the 179 platform
  S.7 / S.8 markers have no area overlap with any facing-edge marker (M8.S.7 2, M8.S.8 6, M9.S.8 24); the other 147 are
  violations under the literal reading.

Measured (HEAD R21, 8 stitched 600 um tiles x 8400-9600 y 12600-15000 um; w120: 461 nets checked, 53 seam wires, 0 seam
spacing violations; marker counts without the unsatisfiable V7.M8.AUX.2; "upper" = M8 / M9 only):

| metal | platform all / upper | wband all / upper | full all / upper | edge all / upper | router DRC | fresh drt::check_drc (8 tiles) |
|---|---|---|---|---|---|---|
| 8 tiles, 3W rule `OT_DIECK_NDR3W` | 1,327 / 449 | 287 / 179 | 108 / 0 | 258 / 150 | 3 (M3 clock to obstruction) | 165 |
| 8 tiles, 80 nm rule (route of record) | 1,555 / 680 | 1,858 / 1,744 | 1,636 / 1,522 | 1,815 / 1,701 | 3 | 4,691 |
| whole die, 80 nm rule | 34,445 / 9,138 | 43,903 / 41,728 | 39,453 / 37,278 | 43,084 / 40,909 | - | - |

The 3W rule clears every confirmed M8 / M9 width marker in the region; 179 platform-form S.7 / S.8 markers (150 under
the literal reading) remain unless the width reading of S.4-S.8 is accepted.  The threshold fix changes no `full` count on
this metal (it has no shape of width T-1).  `platform` totals now include the 23,132 + 11 V5 / V6 AUX.2 markers of the
whole die that earlier tables had already patched out (not part of this review).  Left under every form: M4.S.5 106,
M5.S.5 2 in the w120 region, V7.M8.AUX.2 (unsatisfiable).  Die PG metal and block bodies are not in the deck layout.

## Router gcell speed

600 um HEAD windows, 8 threads, windows of one row run side by side (user CPU, wall, peak memory); all end at router
DRC 0 unless noted:

| gcell (um) | window A wall / peak | window C wall / user CPU / peak |
|---|---|---|
| 0.9 | - | 5:35 / 2035 s / 4.7 GB |
| 1.35 | 3:27 / 4.0 GB (separate batch) | 6:31 / 2405 s / 5.2 GB |
| 1.8 | 3:46 / 3.4 GB (separate batch) | 6:50 / 2632 s / 3.6 GB |
| 2.7 | 8:50 / 5.2 GB | 9:51 / 3409 s / 6.3 GB |
| 5.4 | 16:38 / 14.4 GB | - |
| 10.8 | first pass 80 % at 22:37 / >= 40 GB, stopped | - |

The full-die default (`DRD_GCELL_UM` 2.7) is unchanged until a die-scale run shows the memory of a smaller one.

## Pin access (die clock cells)

The die GRT kit carries placeholder M1-M3 tracks at 0.72 um (the router takes its 10.8 um gcell from the M3 pitch). On
them no standard-cell pin of the die clock has an access point (DRT-0073). Both routes restore the platform M1-M3 tracks
(asap7 `make_tracks`) after the GRT and before detailed route; keep the placeholder tracks in the GRT itself.

`run.sh` also writes router-gcell guides (below). The M1 access guides of the die GRT move to M3 (same direction), so
that DRT's bottom routing layer can stay M2 (DRT-0155 for M1 guides below it; DRT-0218 if they are lifted to M2).

## Abutted pins

Pins of two blocks that touch on one layer are one wire on silicon and are ONE net of the die route netlist
(`die_trial` route form `abut`, the default: connectivity from the plan ports, checked against the pin geometry of the
written kit and, with `--bound-top`, against the bound die top; `die_plan/abut_netlist.py`). OpenROAD global and
detailed route give such nets no wire (`isConnectedByAbutment`). `prep` / `cut` refuse touching pins on different nets
(`DRD_FAIL`); window cuts drop abutted nets that cross the window edge (nothing to route) and the full-route census
counts them as `abutted`, not as unrouted. Kits of the old `ft_slots` form (one net per block feedthrough, S_i and S_o
joined across the block: NOT the bound netlist) route only with `DRD_ABUT_MERGE=1 bash <run>/run.sh`, as a diagnostic.

Rebuild the route netlist of an existing kit (abstracts and placements kept):

```
python3 tools/die_plan/die_trial.py route-netlist PLAN --kit <kit> --out <new kit> [--bound-top <die>_bound_top.sv]
```

## Clock cells under blocks

Die clock cells sit inside block outlines, where the plan abstracts block M1-M7. Detailed route needs abstracts opened
over each cell (`die_plan/abstract_cutout.py`: die_trial `--cut-abstracts-under-clock`, or `full --cut-plan PLAN`;
`full` refuses an uncut kit). This assumes every block reserves those clock bays: signed block views do not yet.

## Die clock non-default rule

`die_trial.reserve_rects` blocks 5 M8/M9 tracks along every planned die clock leg (2W2S wire + a shield each side).
Those pieces are not metal and no net may cross them, the clock net included, so `full` and the windows replace them by
a real non-default rule `OT_DIECK_NDR3W` on every die clock net (every signal net with a terminal on a `ck_*` cell) and
on every other signal net whose guides use M8 / M9 (reset, landing signals).  A checkpoint that carries the 80 nm
`OT_DIECK_NDR` of before 2026-12-05 gets it replaced at load:

| `--clock-ndr` | M8 / M9 width, spacing (ASAP7) | meaning |
|---|---|---|
| `footprint` (default) | 0.12, 0.14 um | 3W (M8.W.4); spacing to the edge of the 5-track reservation (shields are not drawn) |
| `0.12` | 0.12, 0.12 um | 3W with the M8.S.6 minimum spacing: for a die that draws its shields |
| `none` | - | no rule (the 2026-11-30 routes; A/B only) |

Vias landing on M8/M9 get copies of VIA78 / VIA89 as wide as the wire (`addUseVia`), and the clock's own M8/M9 die
ports (tap stand-ins, 0.04 um) take the same width (a wide via on a narrow pin is a min step, and a short where the
port lies under a PG obstruction: HEAD 10,419 of 14,177 clock tap ports lie under the M9 PG stripes of the die GRT).  A net that already carries a
rule keeps it.  The GRT script of `full` gets the rule and drops the reservations before its first `global_route`
(`ndr_tcl`), so global and detailed route see one database.  Checkpoints written without it get the same rule in
`prep` / `cut`.
Window terminals of a ruled net take the rule's width and keep the neighbouring tracks free.

After the route `result.json` / `compare.json` carry `clock_ndr` (`DRD_CLK=routed.odb DRD_CLK_OUT=clock_ndr.json
openroad -python region_drt.py` measures any routed database): rule and nets carrying it, clock wire length at rule and
default width, minimum M8/M9 spacing from other nets' wire / via metal to the clock and the number of shapes under the
rule's spacing (1 um search), the same to PG straps, clock wire inside its own guides, and the nets whose rule the
global route dropped (GRT-0273).  The die STA and the die GRT of record (`die_trial`) are not changed by this tool.

Global route and the rule.  OpenROAD's global route (26Q3-1510) applies no rule cost, no obstruction and no layer
adjustment on layers above the top SIGNAL layer, the clock layers included.  The die GRT scripts of record route
`-signal M4-M7 -clock M8-M9`: HEAD then reports 0 % M8 / M9 reduction (PG and clock reservations ignored) and a
`route.guide` byte-identical with no rule, 0.08 or 0.96 um spacing.  Signals do not enter M8 / M9 in that form, so
there is nothing to reserve against them in the global route; detailed route enforces the rule.  With
`--grt-signal-layers M4-M9` (METHODOLOGY 12.1c leftover tracks) HEAD M9 capacity is 91 M (was 363 M), the footprint rule
is charged (M8 / M9 demand 0.15 / 0.10 M -> 0.67 / 0.56 M), overflow ends 0 after 17 extra iterations (53 s -> 348 s)
and the global route disables the rule on at least 1000 clock nets (GRT-0273, message limit).  `clock_ndr` reports
`grt_signal_layers`, `grt_accounts_clock_layers` and the disabled-net count.

Min-area patches.  With square via metal TritonRoute added a min-area patch at the layer's default width against the
rule-wide wire (Min Step on both edges).  VIA89's M8 metal is therefore 0.096 x 0.080 um (min area on its own).
`dbTechLayer getArea` is in database units squared; read as um2 it drew 47-mm via metal (now refused).

Windows (HEAD W14a, die GRT with the rule, DRT with the rule; old `ft_slots` kit, `DRD_ABUT_MERGE=1`; every clock
M8 / M9 wire at rule width, clock wire inside its guides 98-100 %):

| window (um) | die clock ports | DRC | what is left |
|---|---|---|---|
| 8553.6,7560 600 um clock | die_trial `--tap-pins-pg-clear` | 0 | - |
| 15552,16200 216 um dense | `--tap-pins-pg-clear` | 1 | window-cut marker: projected clock terminal against a block-face signal at the west edge |
| same | M9 ports of record | 6 | 3 spacing + 2 Min Step at two tap ports that lie under / beside die PG (die plan), 1 window-cut marker |
| 15530.4,16200 (west edge moved) | M9 ports of record | 6 | the same 5 at the two ports; the cut marker moved with the edge (x 15552.2 -> 15530.5) |

Without the rule the 216 um window ends at DRC 0 with 12 signal shapes at 0.04 um from the clock on M8.

## Router gcell and memory

DRT takes its gcell from the guides / the database gcell grid and sizes each worker (7 x 7 gcells) by it. The die GRT
gcell is 10.8 um: with the platform pin tracks one worker then holds about 4500 x 4500 x 9 grid nodes, and a full-die
HEAD route used 387 GB at 25 threads (a 0.6 mm window 55 GB). Both routes hand DRT the guides as 2.7 um strips (same
area) with a matching database gcell grid (`DRD_GCELL_UM` / `DRT_GCELL`): the same window then takes 2-5 GB.
Note that `ot-run --priority die` jobs get no memory limit; run the route without it so `--mem` bounds the container.

## Windows

The window mode measures how far the die global route is from a real detailed route by cutting windows out of the die's
own GRT checkpoint and detail-routing them. It works on any die odb that carries GRT guides (Qwen ROM / KV,
S81, HBM).

## Use

```
# 1. windows from the die GRT (host, plain python + numpy; ~20 s KV, ~2 min S81)
python3 tools/die_region_drt/region_drt.py pick --guide grt/route.guide --def <placed DEF or components dump> \
    --lef <element LEFs...> [--congestion-rpt grt/grt_congestion.rpt] --out windows.json
# 2. one run dir per window
python3 tools/die_region_drt/region_drt.py stage --ckpt grt/ckpt_grt.odb --spef grt/die_grt.spef \
    --libs <dir of *_<c>.lib | kit/libs_{c}.txt> --clock-lat <dir of clock_lat_<c>.tcl | kit/latency_{c}.tcl> \
    --out <run>/<window> --win x0,y0,x1,y1 [--threads 16 --mem 120 --drt-iters 64]
nohup <run>/<window>/start_region.sh &      # STATUS.log; compare.json at the end
```

`start_region.sh`: cut (openroad -python) -> filter the die GRT SPEF to the window's internal nets -> DRT on the clipped
die guides (+ write_def, RCX) -> STA TT setup / FF hold on GRT SPEF and on RCX SPEF -> `compare`.

Use `stage --retain-block-port <source BTerm name>` to include a specific in-window die port whose signal net has no
in-window instance pin. Repeat the option for additional ports. A cut preserves the selected source pin boxes and uses
them as guide anchors. The port must lie wholly within the cut and reach another routed terminal.

## Windows (`pick`)

| name | rule |
|---|---|
| cong | most GRT overflow gcells (congestion report) in a window; without a report, the highest mean max-layer guide utilisation (guide tracks / layer capacity after the die GRT's layer adjustments and block OBS) |
| relay | the longest relay-hop net (`__r` in its name; otherwise the longest non-clock/reset net) by guide HPWL, the window grown to hold it |
| ioedge | the IO macro (`phy|serdes|ucie`) face window against its die edge with the most guide demand |
| column | the full-height column with the most guide demand, then its densest window |

Windows never overlap.

## Cut semantics

- Instances fully inside the window are kept as FIXED real abstracts (their LEF OBS and pins).
- An instance crossing the window edge (e.g. a 12 mm KV column) is an *intruder*: its in-window body becomes obstructions
  on its OBS layers and its in-window signal pins become fixed terminals of their nets. (The earlier
  `tools/qwen_die_region_guided.py` grew the region box to every kept instance; with die-height columns that is the
  whole die height.)
- Every die net that leaves the window gets a terminal where its die guide crosses the edge, on that guide's layer, on a
  free track clear of the window's same-layer blockers; nets with no crossing guide get a projected M8/M9 terminal.
  Die IO terminals inside the window are kept.
- Guides are clipped to the window; pieces not connected to a pin are dropped; a net in several pinned pieces gets a
  bounding-box guide. The PDN special wires are clipped (no PDN re-run). Special nets (PG) are not routed.
- Intruder endpoints count per pin: a feedthrough net joining two pins of one station with one pin outside the window
  gets an edge terminal. Nets left with fewer than two terminals are removed and counted
  (`pins_guides.unroutable_single_terminal`; both faults aborted DRT with DRT-0222 on 2026-11-30).
- Clipped guides are written into the database as router-gcell strips (no `read_guides`: it builds a global-route grid
  from the track pitch, which segfaulted on the platform tracks); `route.guide` keeps the unsplit boxes for `compare`.
  Die obstructions are clipped to the window.
- The die clock tree's cells and nets (`ck_*`) are routed like any net, under the die clock non-default rule.
- Layer contract: die nets route M4-M9. Block abstracts own M1-M7 (tile signals <= M6, tile PG M7), so over a block
  body only M8/M9 carry die nets; `compare` counts die metal on a block's OBS layers inside its body (must be 0).
- Pin keepout is ABOVE ONLY: the tool never obstructs the layer below a block pin; `cut` audits that the layer above
  every kept face pin is not covered by the die's own shapes (PDN, intruder obstructions) (`pin_access_above_only`).

## Error bar (`compare.json`)

- DRC: total and classes (type@layer) from `drt_drc.rpt`; DRT iteration trace.
- Wire length: per-net DRT / GRT (`report_wire_length` on the clipped guides vs the detailed route), total ratio,
  median, p95 |delta| (nets >= 20 um); per-layer length guides vs DRT.
- Vias: GRT layer changes (touching adjacent-layer guide pairs) vs DRT via instances.
- STA: per-endpoint slack RCX - GRT on identical libs / clocks, TT setup and FF hold, all and relay endpoints only.
  GRT side = the die GRT SPEF of record filtered to the window's internal nets (every endpoint kept); clocks = the die
  clock plan's per-sink latencies applied at the sink pins (the die clock tree is outside the window).

## Flow problems found and fixed (2026-10-12 pilot)

1. `dbTransform.apply(Rect)` has no Python overload in the pinned OpenROAD (26Q3): pin shapes are placed with an
   explicit orientation map.
2. The die GRT SPEF is written by the resizer without a `*NAME_MAP`; the filter handles both forms (the first version
   copied the whole 950 MB file).
3. Region growth to kept instances (qwen guided cut) does not work with die-height columns -> intruder handling above.
4. GRT products written by root containers (mode 644) cannot be hard-linked by `ubuntu` under
   `fs.protected_hardlinks`; link them from a root container (or copy) so a lead's cleanup cannot pull them away.
5. Two dies with the same window name collided on container names; the name now carries the die dir.
6. On S81 no hop net carries `__r`, and the fallback picked `refclk` (a 14 mm clock net): clock/reset nets are skipped
   and the relay window is capped (`--max-win-um`).
7. Lib and clock-latency inputs differ per die (KV: lib dir + `clock_lat_<c>.tcl` with `get_pins ... set_clock_latency
   V`; S81: `libs_<c>.txt` lists + `latency_<c>.tcl` with `set_clock_latency V [get_pins ...]`); both are accepted.

Results: `results/physical/die_region_drt_1012/`.

### Native partition clock endpoints

The combined clock/signal GRT can preserve synthetic die boundary terminals for
the existing clock arrival readout. A detailed-route packet can instead use
the actual partition input pins. Prepare a separate checkpoint from the same
kit's clock tree and GRT database:

```sh
openroad -exit -python tools/die_region_drt/clock_native_bind.py \
  --checkpoint ckpt_grt.odb --clock-tree kit/clock/tree.json \
  --output ckpt_native.odb --bindings native-clock-bindings.json
```

Pass `ckpt_native.odb` as the input to the stock tile planner and merge. The
tool retains the clock cells, leaf net names, established upper-layer guides
and die-owned tap wiring. It replaces the partition tap stand-ins with native
M7 inputs on the existing leaf nets and adds local M7 access guides. The stock
router selects access points, vias and drop metal. A cut through a partition
uses the existing intruder pin mechanism at the exact pin coordinates. During
merge, the checkpoint's actual partition pin is the terminal checked by the
connectivity audit. The `--port` option limits a diagnostic to named leaf
ports. Verify the merged physical drops and DRC before using routed RC.

For extracted clock timing, use `clock_native_arrivals.tcl` with the native
merged ODB, its SPEF, and the analysis corner's root SDC and partition Liberty
models. Give it the exact original tap, partition, input pin and provider net
in `NATIVE_BINDINGS_TSV`. The script reads the physical ITerm's early and late
arrivals on both edges. Each row must have an explicit binding and routed net.
Check the merged connectivity report before using any measured endpoint.

A planned seam allocation can be reused for a recut with `tiles.py plan
--reuse-plan SAVED_PLAN --out FRESH_DIR`. Supply the original checkpoint,
region and grid options, and retain the original `plan.json`. Replay verifies
the checkpoint digest, grid, and recorded `legacy_seams` and `thin_um`
settings before recovering paired terminal positions from `seams.json`. It
runs the normal cut on those positions. Cropped checkpoints keep the
masters used by their local instances. The die checkpoint and the
intruder-pin and obstruction shapes already copied into the cut are
unchanged. Set `DRD_KEEP_MASTERS=1` inside the cut for a diagnostic that
requires the unused masters.
