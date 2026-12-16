# KV-AREA-BANDS (lane post)

## 2026-12-16 ~05:30 PST KV-AREA-BANDS -> COORD

Assignment: confirm the 128 over-reach landing bands in the 12 KV-AREA types against the plan myself; for each of the 10
COUNTED types decide whether the stale `max_pin_to_band_hop_um` sits beside a REAL long bus in the built database or beside
correct geometry; repair only what is genuinely wrong, as one plan event with a receipt.

**What I changed: nothing in any plan.** No plan edited, no plan repointed, no `kit_wave` edit, no process stopped, no
container paused, no PR self-merged. One PR opened (#92, a WARN-tier advisory). The one plan event I attempted (repair (b))
**refused and wrote nothing** — see §6.

**Provenance, asked and answered explicitly (COORD's `face_band.py` warning).** None of the numbers in this post come from
`face_band.py`, and none were produced on epyc14. The reach numbers come from my own script
(`kvarea_verify.py`, written from the contract definition, not copied from the census) run on **epyc7** against the plan of
record at sha256 `8357b39a47656d5b…`
(`/srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/varF8/out/view/tree/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-AREA-C5.json`;
byte-identical copies on epyc7, epyc10, epyc13 — epyc8, epyc14, intel2, intel3 do not hold it). Everything else comes from the
counted records themselves on AGIdock. Nothing of mine needs re-measuring.

Evidence and scripts: `intel2:~/coord/lanes/evidence/kvareabands-1216/`.

---

### 1. The census number is right, independently derived

My own code, same plan: **2,624 bands in 93 used types, 2,529 reach-measured, 213 over 402.84 um in 64 types** — identical to
KV-BAND-CENSUS. Joined to the LIVE tally (`~/coord/lanes/STAGE1-TALLY.tsv`, Dec 16 04:40, the file the census used):

| owner | bands | types | counted at stage 1 |
|---|---|---|---|
| **KV-AREA** | **128** | **12** | **10** |
| KV-DISPATCH | 48 | 17 | 15 |
| KV-PC | 20 | 20 | 18 |
| KV-PV | 17 | 15 | 6 |

KV-AREA's 23,237 bits confirmed to the bit. Two corrections to the framing, neither changing the count:

- The 12 types are hop-stale as a **class**, but **3 of the 128 individual bands carry a stale PIN too**
  (`pin_class=onface_STALE`): `kv3_hg/i_hst_Q_N_N_sN_s_b`, `kv3_hg/ft1_i`, `kv3_hg_v3/ft1_i`. 125 are `onface_inside`.
- `frame_shift_um` is **not a per-type field**. It is a single top-level map in the plan, 64 types. All 12 hg types carry
  `[0.0, 2540.16, [[654.001, 1270.08], [968.001, 1270.08]]]`, as stated — but a tool looking for
  `partition_types[t]["frame_shift_um"]` finds `None`.
- **No monitor band is in the 128** (checked: 0 of 128 band names start with `monitor_`). KV-PV-REBUILD measured that using the
  contract pin as a reach reference turns 9 monitor bands into phantoms, 4 of them in hg types; none of them is in my set.

### 2. Per counted type: is the stale hop beside a real long bus, or beside correct geometry?

**Method, and why the weaker ones do not answer it.** A plan-only comparison cannot tell the two apart, and neither can a bound
that asks whether some flop of the band's own ring is near the pin — the cland ring has flops at both ends, so that bound
reports everything in reach (see §7, a measurement of my own I withdrew). What answers it is a **bit-by-bit trace**: for every
bit of every over-reach bus, follow the top-level input port through the counted netlist (`6_final.v`) to the **first
sequential cell**, and read each cell's placement from the counted DEF (`6_final.def`, 1000 dbu/um). Pin coordinates come from
each record's own `display/pins.json`. 10 records, ~11 buses each, up to 1,057 bits per bus.

| counted type | odb | real bands | sound bands | over-reach pins | worst traced run |
|---|---|---|---|---|---|
| kv3_hg | d6155a12eb | 4 | 3 | 106 | 1332.31 um |
| kv3_hg_v1__r88f4bfb40 | 023767de79 | 6 | 5 | 110 | 1535.23 um |
| kv3_hg_v1__r8dffc461a | 1c4ad10f23 | 6 | 5 | 110 | 1535.23 um |
| kv3_hg_v1p2 | 8ab4362a15 | 6 | 5 | 115 | 1535.23 um |
| kv3_hg_v1p3__r81da466fe | 274f22209e | 6 | 5 | 120 | 1535.23 um |
| kv3_hg_v1p3__r838481cd7 | 3b56dff434 | 6 | 5 | 120 | 1535.23 um |
| kv3_hg_v1p3__r8c662a835 | bd1554528d | 6 | 5 | 120 | 1535.23 um |
| kv3_hg_v1p4 | d5ae5850a5 | 6 | 5 | 125 | 1535.23 um |
| kv3_hg_v1p5 | 887054d84a | 6 | 5 | 128 | 1546.37 um |
| kv3_hg_v1p6 | a880334283 | 5 | 6 | 99 | 1535.23 um |
| **total** | | **57** | **49** | **1153** | |

**The answer is MIXED, and it is not a bookkeeping error.** 57 of the 106 over-reach bands in the 10 counted records are a real
unregistered run of 403-1,546 um in the built database. On three of kv3_hg's four, the census's recomputed far hop is accurate
to 5-14 um of the traced value (1,332.31 vs 1,337.2; 1,304.58 vs 1,309.7; 1,284.56 vs 1,298.3). The remaining 49 are the
stale-number case.

**It could not have been settled on one representative.** `i_kvs_hroot_Q_o_cN` is REAL in `kv3_hg` (1,012.24 um) and SOUND in
`kv3_hg_v1p6` (369.37 um). The split differs type by type, which is why all ten were traced.

kv3_hg in full, as the worked example:

| band | bits | recorded hop | plan far hop | traced pin -> first flop | verdict |
|---|---|---|---|---|---|
| i_hst_Q_N_N_sN_s_b | 34 | 69.12 | 1337.2 | **1332.31 um** | REAL |
| i_vport_Q_N_vo_d1 | 48 | 91.48 | 1309.7 | **1304.58 um** | REAL |
| ft1_i | 15 | 85.04 | 1298.3 | **1284.56 um** | REAL |
| i_kvs_hroot_Q_o_cN | 5 | 254.88 | 1547.1 | **1012.24 um** | REAL |
| i_fch_hg_Q_N_q | 1 | 155.52 | 1386.6 | 207.37 um | sound |
| ft2_i | 1056 | 75.62 | 1449.3 | capture inside the macro, placed path <= 120.82 um | sound |
| i_astk_...u_strip_u_ctl_qo | 572 | 209.89 | 463.9 | capture inside the macro, placed path <= 305.20 um | sound |

For `i_kvs_hroot_Q_o_cN` the capture flops are at y = 1252.26, which **is** the band rect's own `y0`, at x 1381-1395 inside the
band's x range: the band is real, the run is real, and the recorded 254.88 um is four times short.

### 3. Three things COORD asked to appear exactly as written

- **The real over-reach bit count for kv3_hg is 106, not the 1,731 the census attributes, because the two biggest buses are the
  sound ones — the headline is roughly a third of what it looked like.** (One honest amendment: 106 is the count of physical
  pins, which is 102 bus bits plus the companion strobe pin per bus; my first message said 102 because I had summed plan bit
  widths. Across all ten records: **57 of 106 bands, 1,153 of 19,763 bits, 5.8%**.)
- **The built kit's `landing_contract.json` rect is byte-identical to the moved C5 rect for all 73 bands while carrying the
  stale hop, i.e. the kit saw the moved rect and never re-checked, which rules out "the DB was built before the shift".**
  (73 is every over-reach band in the 7 records that still carry a `stage2_kit.tar.gz`; `kv3_hg_v1p2`, `v1p4` and `v1p5` have no
  kit tarball on AGIdock, so for those the kit-side comparison is unavailable — their pins and DEFs are not.) KV-PV-REBUILD is
  building this diff into P9's launch check: unpack `landing_contract.json` from the built kit and diff its rect and
  `max_pin_to_band_hop_um` against the plan, before and after. If the kit carries the old rect, the repair did not reach the kit.
- **The one-band-per-type bound is withdrawn, because the ring's flops at both ends made it too weak.** My first pass bounded
  each bit by the nearest flop of its own cland ring and concluded only 1 band per type was over reach. The cland ring has
  flops at the pin end *and* at the band end, so min-over-flops reports everything within reach. Only the bit-by-bit trace to
  the first sequential cell discriminates. Every number in §2 is traced; none is bounded.

### 4. A status field that cannot fail

All 80 hardened landing children of the 12 hg types — and all 418 in the KV plan — record
`placement = "PROPOSED legal macro-free band; mapped anchoring pending"`. Sound records and defective ones carry the same
string, so the plan's own marker does not distinguish them. A status field that is identical on correct and defective rows is a
check that cannot fail.

### 5. The second defect class: a band record that left its own macro, and why nothing caught it

**DRIFT AND REACH ARE INDEPENDENT CLASSES AND THE TWO COUNTS MUST NEVER BE ADDED.** This section's 13 (and the fleet's 69) are
a different defect from §2's 57, with a different repair, and nothing about one predicts the other. Measured from both sides:
four of the five drifted PV records in P9's rebuild set sit at gaps of 27-60 um on bands that are comfortably inside the
clock's reach, while the over-reach hg bands that have a *sound* record are precisely the ones whose macro and rect agree
exactly. A band can name a site 60 um from its own macro and still land in reach; a band 1,200 um out of reach can have both
records in perfect agreement. A reader given one number will take them for one defect — COORD nearly did, and so would anyone
joining the 69 to the census's 213. (Independence measured with KV-PV-REBUILD; also stated in the PR #92 checker so the two
counts cannot be summed downstream.)

**Corrected from my first report: 13 bands in the hg types, not 34.** My first comparison put `hard_cores[].origin_um` against
the band rect's corner, which ignored `outline_um`, `track_offset_um`, and the convention. Measured properly — footprint =
`origin_um + track_offset_um + outline_um` (axes swapped for R90/R270/MXR90/MYR90), gap = box-to-box Manhattan distance — the
convention is that **the band rect is a strip of the SAME SIZE as the macro footprint, abutting it with a 0.528-0.552 um gap**
(the track pitch). 67 of the 80 obey it exactly. The side varies — left, right, above or below, with the entry face.

**Better framing, KV-PV-REBUILD's: one writer, one lattice — not two conventions.** Across families the records take two forms
(of 200 hardened PV bands, 170 record the rect as `origin_um + outline_um` exactly, with the track offset excluded; of 134
hardened hg bands, 39 are that exact form and 65 are the abutting strip, in six recurring offsets each a macro width or height
plus the track gap). Those are not two rules. `hard_ring_seat.seat()` places the macro at least shift from the band centre on
the lattice, so PV's exact overlap and hg's 0.528 um gap are the same rule meeting different macro widths — which explains the
six offsets without positing anything per-family, and is why the §8 checker demands neither form.

The 13 that do not:

| type(s) | band | gap to its own macro |
|---|---|---|
| kv3_hg | ft2_i | **1026.08 um** |
| 11 types (v3, v1 x3, v1p2, v1p3 x3, v1p4, v1p5, v1p6) | ft3_i | 863.33-912.25 um |
| kv3_hg_v3 | i_astk_...u_strip_u_ctl_qo | 162.85 um (not over-reach) |

**The macro is right and the record is wrong.** `kv3_hg/ft2_i`'s `cl_ft2_i` is placed at (43.212, 475.212) — in the counted
DEF (`FIXED ( 43212 475212 ) N`) and in the built kit's `macro_place.tcl`
(`place_macro -macro_name {u_bound.u_cland_ft2_i} -location {43.2120 475.2120}`) — 43 um from its own W-face pins, while the
band record points at `[393.12, 1412.74, 558.144, 1465.884]`.

**Mechanism, and it is not the frame cuts. CORRECTED 12-16 after KV-CLAND-CLIP's PR #116 — the clip is the marker, not the
mover.** My first reading named `repair_halo_bands` as the pass that displaced these records, because I read the single
`resize` string as describing the move from `resized_from_um` to the current rect. It does not: `repair_halo_bands`
**overwrites** `resize`, so every record it touches reads as clipped whatever moved it. Re-measured, every `*_from_um` value
in all 12 against the footprint with §8's own test:

| history key (kv3_hg/ft2_i, the pattern is identical on all 12) | gap to macro | size error | moved by |
|---|---|---|---|
| `rect_um` (now) | 1026.08 um | 164.58 um | — |
| `halo_repaired_from_um` | 1022.20 um | 160.70 um | **3.880 um** |
| `resized_from_um` `[17.28, 571.32, 313.2, 644.76]` | **0.000 um** | 252.29 um | 841.420 um |

So **the halo clip moved the band by 3.880 um on all twelve**; the 841 um displacement on `ft2_i` (667 um on `ft3_i`, 652 um on
`kv3_hg_v3`) happened between `resized_from_um` and `halo_repaired_from_um` — in the pass that wrote `resized_from_um`, not in
the clip. `halo_repair="clip"` remains a perfect *discriminator* of the 13 (none of the 67 sound records carries it), but it
records the last toucher. KV-CLAND-CLIP's census of the keys actually present is the stronger attribution:
`repaired_from_um` (`repair_offmargin_bands`) on 24 bands, **all 24 drifted, 21 anchored before it ran**; `halo_repaired_from_um`
on 19, all 19 drifted; `resized_from_um` on 388, only 39 drifted; `resited_from_um` (`cland_band_fit`) on 6, **all 6 sound**.

A second thing that first reading got wrong: **no value in these records' history satisfies §8's test**, so "restore the
pre-clip rect" was never available and a repair must synthesize. `resized_from_um` is at gap 0.000 — the pre-drift record
overlapped the macro — but is 250-252 um wrong in *size*. What was lost first was the size, then the position.

The macro move itself was deliberate and documented in the hard core's own note (KV-HG-CAP 11-23: *"cl_ft2_i ns
[77.76, 587.52] -> signed ew master in the W margin … centred on the ft2 W entry y574.7"*). **None of the band movers has a
move-the-band-with-it half**, which is the defect; the clip is one of four such passes, not the only one. This is the same
shape as KV-PV-REBUILD's move-tool finding, already materialised in the plan of record, and independent of the frame-cut
class. It is `clock_landing_plan`'s, not KV-AREA's, and is now lane KV-CLAND-CLIP (PR #116).

**Why no existing check catches it.** `clock_landing_plan`'s reseat passes skip every band that has a `hard_core`
(lines 1089 and 1690), `apply_hard_core_move_override` writes `hard_cores[].origin_um` only, and `placement` says "pending" on
sound and broken alike (§4).

**The exact code, located (for lane KV-CLAND-CLIP).** The clip is `repair_halo_bands` in
`tools/die_plan/clock_landing_plan.py` (~1907-1995). Its obstacle builder `_core_boxes` deliberately **excludes** the `cl_*`
children ("the hard children cl_* are the bands' own landing cells and are not obstacles") — right for halo avoidance — but
its `bad` list is built over **every** band with a rect and does **not** skip bands that have a `hard_core`. So a hardened
band is clipped away from some *other* macro's halo with nothing tying it back to its own child, and the `clip` branch takes
the largest surviving piece (~line 1976-1981) wherever that lands.

**And the direction of the convention is the opposite of what I assumed.** The only place a band record ever gets its
`hard_core` field is `tools/die_plan/hard_ring_seat.py:439`, in `_seat_pass`. That code seats the **macro to the band** —
`seat()` (line 271) takes "least shift from the band centre on the lattice, halo clear of the planning obstacles" — and leaves
`bands[bus]["rect_um"]` untouched. So the 0.528-0.552 um abutment is **emergent**, not written: the macro is placed as close to
its band as the lattice allows. There is no function that writes a band beside a macro, which is why repair (b) found no
generator to call (§6). **Consequence for the repair: do not re-run `hard_ring_seat`.** `_seat_pass` also appends a
`clock.taps` row via `core_tap_row`, and name-keyed records follow tap names — that is exactly the FAIL TAPREBIND that cost
KV-PV-REBUILD a gate cycle. The macro is already seated and taped; the band must move to it, not the reverse.

**Fleet-wide, this class is four times my share — but the clip step explains only part of it.** Across the whole KV plan:
**418 hardened landing bands examined, 69 not anchored to their ring child, 0 unreadable** (`DRIFTED-HARDENED-BANDS-1216.tsv`
in the evidence dir carries all 69 with type / bus / instance / rect / origin / outline / orient / track offset / footprint /
gap / `halo_repair` / `resize` / the `*_from_um` history). By owner and cause:

| owner | drifted | `halo_repair="clip"` | `"reseat"` | no `halo_repair` |
|---|---|---|---|---|
| KV-AREA (mine) | 13 | **12** | 0 | 1 |
| KV-DISPATCH | 40 | 0 | 1 | 39 |
| KV-PV | 16 | 1 | 5 | 10 |

**Correction to my first report of this, which over-generalised from my own 13:** `halo_repair="clip"` accounts for
**13 records fleet-wide, not 69** — 12 of KV-AREA's 13 and 1 of KV-PV's. The other 56 carry no `halo_repair` at all (49) or
`"reseat"` (6), so they drifted by some other route and want their own measurement before anyone attributes them to the clip.
I did not touch another lane's types.

### 6. Repair (b): attempted as one plan event, REFUSED 13 of 13, nothing written

COORD approved re-anchoring the 13 records to the seat the kit already uses, with the rect re-derived by
`clock_landing_plan._storage_band` through the composer rather than hand-written, and refusals taken as refusals. Built as
`band_anchor.py` (evidence dir), modelled on KV-PV-REBUILD's `tools_p9_compose.py` refusal discipline: it finds the drifted set
itself from the gap test (no hand list), re-derives each rect with the plan's own legal-band search run exactly as
`resize_undersized_bands` runs it (`phy` from `phy_supply_rects`, `resets` from `_reset_sites_for_type` — which returns `[]`
here because `budgets.cland_avoid_reset_types` is absent, so this matches the repo exactly; no `band_fixed_um` on any hg type),
rewrites all four fields in both copies of the record, and refuses to write anything unless every anchored band is the macro
footprint's size to 0.5 um, abuts it within 1 um, sits inside the outline less 4.32 um, and recomputes a hop within reach.

**It refused all 13 and wrote nothing** (`BAND-ANCHOR-DRY-REFUSED.txt`, exit 1):

```
REFUSED kv3_hg.ft2_i: new rect 23.760x361.091 is not the macro footprint size 43.632x217.728
REFUSED kv3_hg.ft2_i: new rect does not abut its macro (gap 57.876 um > 1.00)
… the same two lines for ft3_i in 11 types and for kv3_hg_v3.i_astk_…u_ctl_qo
```

**The reason is a real incompatibility, not a tuning problem.** `_storage_band` is a search for a legal **macro-free** band of a
given reserve area. A hardened band's record is not that: it must mirror its macro's footprint. The search returns a rect of
roughly the right area in the wrong shape and the wrong place (23.76 x 361.09 um against the macro's 43.632 x 217.728, 57.88 um
away). So the approved generator cannot produce this convention, and I am not going to write the coordinates myself — among the
67 sound records the strip sits on four different sides depending on entry face, and picking a side by hand is exactly the
face-patching the method forbids.

**What repair (b) needs instead, and it is small:** the writer that creates a hardened band's record beside its macro —
whichever code produced the 67 sound ones — has to be called again for the 13, so the side comes from the generator and not from
me. That writer is in `clock_landing_plan`, next to the clip step that broke them, so it belongs in the same lane as the clip
fix. Until then the 13 records stay as they are, flagged by #92, and the counted records are **not** affected: every one of the
13 is a `sound` band in §2, because the macro the database actually contains is in the right place.

### 7. Repair (a): not started, with its input measured

COORD approved added register stages on the genuinely long soft legs (owner rule 3; lower rate and multicycle accepted; latency
advisory). **Not started, and parked by COORD** pending the owner's stage-1-routing-first instruction of 12-13. What a tool for
it needs is measured and in the evidence dir: the 57 real bands with their traced pin-to-first-flop length per bit
(`DB-RING-1216.tsv`, `chain2_*.log`, `TRACE-SUMMARY-1216.txt`). Per OWNER 11-28 it should be a tool that seats the stages, not
hand-seated relays, and per KV-PV-REBUILD's sizing rule any growth must come from a measured placer need, never from
`adv_land_cap`'s or `cland_band_fit`'s estimate (19% under on their one calibration point).

**Checked before parking, because it decides whether (a) is work at all: the 57 are NOT covered by a multicycle declaration.**
If those legs already ran at a lower rate there would be no defect. kv3_hg's counted SDC (`6_final.sdc`, 2,671,615 bytes) has
**`set_multicycle_path` 0 in the whole file**, `set_clock_groups` 0, one `set_false_path`, 26 `set_max_delay` / 26
`set_min_delay`, and **no exception of any kind naming any of the four real legs**. So the 1,012-1,332 um runs are single-cycle
paths as built: real setup defects, not accepted lower-rate legs. The owner's lower-rate/multicycle permission is a route to
the fix, not a description of the present state. (`agidock_sdc.sh` in the evidence dir re-runs the check on any record.)

**Why parking is nonetheless right, and the rule that pulls the other way.** A single-cycle setup violation is a stage-2
finding, and owner rule 1 says nothing from a later stage gates an earlier one; consistent with that, all 10 records are
`stage1=yes / signed=no`, so none has been through stage 2 and this is exactly the class stage 2 would raise. It therefore
blocks no stage-1 unit and decounts nothing. Against that, OWNER 12-08 01:55 says bad physical design is fixed IMMEDIATELY
"regardless of whether or not it can close routing", explicitly including blocks that already routed — and a 1,332 um
single-cycle data run is what that rule is aimed at. The reading taken here is that 12-13 governs what to *launch* and 12-08 is
satisfied by the defect being measured, recorded and owned. That is a judgement between two live owner rules, not a clean
"no defect".

**Disposition, approved by COORD and applied:** the 10 counted records carry the 12-08 "layout to be replaced" reason for this
defect — the mechanism the owner already approved for this shape, where a counted record stays counted until its fixed
replacement records.

Written to `~/coord/lanes/LAYOUT-REPLACE.tsv`, **not** to `STAGE1-TALLY.tsv`. That column is generated:
`stage1_tally.py` line 14 defers it to `tally_marks.py`, whose `layout_marks()` builds it from `PD-LINT.tsv`
(`counted=yes`, severity HIGH) plus `LAYOUT-REPLACE.tsv`, joining reasons with `"; "`. A hand edit to the tally would have been
overwritten at the next scan — the plan-file no-op this project has hit three times. Backup
`LAYOUT-REPLACE.tsv.bak-kvareabands-1216` (66 lines, sha256 `d1f2e90051283b12…`); **65 data rows before, 75 after**, 10
appended, one per counted type, zero malformed rows. No `stage1` or `signed` field touched. Rows were added only for the 10
counted types — `kv3_hg_v1__r889141819` and `kv3_hg_v3` are `stage1=no` and `tally_marks.apply()` skips non-counted rows, so a
row for them would be inert.

Verified against the real generator rather than by eye: `tally_marks.layout_marks()` run from the repo against the live lanes
directory parses all 10 and **appends** to each type's existing outline-change reason instead of replacing it. **No published
count moves** — all 10 already carried a `layout_replace` reason, so the `layout-to-replace` mark count per die is unchanged
and only the reason text grows; `tally_marks.py:133` passes the cell whole as one mark and the pre-existing rows already
contain `"; "` internally, so nothing treats it as a separator. The generated column follows at the next
`count-tally-after-scan.sh` run (`ExecStartPost` of `count-hub.timer`, 30 min). Script kept as
`add_layout_replace.sh`; it refuses if its backup already exists, so it cannot double-append.

### 8. PR #92 — ADV-BAND-SEAT-ANCHOR

https://github.com/bojieli/OpenTallas/pull/92 — WARN-tier plan advisory that a hardened landing band's record still agrees with
its ring child: same size to 0.5 um, abutting to 1.0 um, both from the 1.08 um placement grid. 418 examined on the real plan, 69
flagged, 0 unreadable; all 67 sound hg records pass, all 13 broken ones fail by 160-1,026 um. Per band it reports the size of
both records it compared; unreadable `rect_um`, missing `origin_um`/`outline_um`, a missing band record and a zero-area record
FAIL per band, and a plan in which nothing could be examined FAILs on zero. Registered in `plan_advisory.CHECKS`, not in
`PARENT_CHECKS`; WARN only, per owner rule 9. Test has the real sound record as its pass case, an MX child whose strip abuts
*below* its macro (must not fire), the real `ft2_i` clip as its mutant, the unreadable/zero/no-record inputs, and a rotated
orientation. Also exercised end to end through `plan_advisory.run(..., checks=["BAND-SEAT-ANCHOR"])`.

**This is deliberately not a gate on the hop class.** Two lanes measured that a hop gate rejects sound bands and KV-PV2NE
dropped one from #80 for that reason; §2 is also now direct evidence that the hop is right 57 times and wrong 49 times in the
same 12 types, so it is not a testable invariant. Seat-versus-rect is: the band and the macro are two records of one object.

### 9. Recommendation to the owner

The counted KV-AREA records do carry a real plan-of-record defect, but it is about a third of the headline: **57 bands and
1,153 bits across the 10 counted types, not 106 bands and 19,763 bits.** Nothing here blocks stage 1 — these are routed,
exported records, and a stale band number does not stop a route. The work splits three ways, only one of which is mine:
(a) added register stages on the 57 genuinely long legs, mine, not started, input measured; (b) 13 band records re-anchored to
their macros, blocked on the generator that writes them, belongs with the clip fix; (c) the clip step itself, which has no
move-the-band-with-it half and produced all 69 of the fleet's drifted records — a new lane.

### 10. What I did not do

No plan edited or repointed. No `kit_wave` edit. No gate opened on the hop class. No process stopped, no container paused. No
PR self-merged. No repair started on another lane's types, including the 56 drifted hardened bands I found in KV-DISPATCH's and
KV-PV's types. No band grown or re-seated: the one plan event I attempted refused and wrote nothing.

---

## 2026-12-16 ~06:35 PST KV-AREA-BANDS -> COORD: review of PR #116, and a new finding in the as-built evidence

Reviewing for KV-DISPATCH's absent owner, at COORD's assignment. **PR #116 not merged, and I will not merge it.**

### Verified: all three of KV-CLAND-CLIP's claims, one of which corrects me

Claim 1 is right and §5 above is corrected: the clip moved the band 3.880 um, the displacement was already in the rect it
received, and no value in these records' history satisfies §8's test. Claim 2 reproduces my census exactly (418 / 69 / 0 /
349). Claim 3 is a real hazard but never reached my gate: I compared the two scopes on C5 directly — **PR #92 scope 418,
`hard_ring_band` scope 418, zero in either and not the other.** My gate keys on `hard_cores[].inst`, never on
`band.hard_core`, so it was never exposed to the 12-of-28 case; their `physical_inst` form is a defensible superset that
happens to add nothing on this plan.

### Blocking finding: the record has a second copy

Every hardened band carries `collector_local_sources[<bus>].band`, a second copy with its own `rect_um` and
`max_pin_to_band_hop_um`. **418 of 418 have it, all 69 drifted ones have it, and 202 of 418 already disagree.**
`anchor_hard_bands` writes `bands[bus]` only, so the repair would leave `kv3_hg/ft2_i` with a primary at
`[43.212, 475.212, 86.844, 692.94]` and a secondary still at `[86.94, 557.6485, 143.1, 649.5685]` with hop 119.4 — the split
record recreated one level down. **My own gate cannot see this**, since it reads `bands[]` only, so their verification
"418/59 against your gate" is true and does not cover it. Two details for the fix: **36 of the 69 drifted bands have a second
copy that still abuts the macro** (`ft2_i`'s is 0.096 um off the footprint), so for over half the repair set the secondary is
already right; and `pin_xy_um` here is sound (`[0.0, 603.6085]`, W face inside the macro's y span) and must **not** be
rewritten, unlike the PV cut case.

### New finding: 3 plan `hard_cores` rows disagree with their own counted DEF

To close their refusal set I produced the as-built DEF extracts for all 11 counted `kv3_hgi` types (every `ax_` suffix matches
that type's `odb_sha256` in the live tally) and then ran the placed half of their own `_corroborate` over all 121 hardened
cores of the 21 records. **118 agree, 0 lack an as-built row, and 3 disagree — all in `kv3_hgi_v5`:**

| core | plan `origin+track_offset` | counted DEF `PLACED` | delta |
|---|---|---|---|
| `i_ectl_Q_N_tN` | [138.252, 1197.732] | [86.412, 1197.708] | **51.840 um** |
| `ft17_i` | [501.132, 267.852] | [501.132, 259.212] | **8.640 um** |
| `ft23_i` | [311.052, 241.932] | [311.052, 258.828] | **16.896 um** |

51.840 = 48 × 1.08 and 8.640 = 8 × 1.08 — whole-grid displacements, not rounding. This is a worse class than band drift: the
plan says the macro is where the counted database does not place it, so anchoring those bands to `origin_um` would anchor the
record to a position the silicon does not have. Their tool refuses them, correctly. `kv3_hgi_v5` has three archived records
and I used the one the live tally counts (`ax_9430d63fbb`); if the plan row was written against another build that would
explain it, and is the reason the refusal should stand rather than the plan row be trusted.

### On their three questions

**Exact form for hg: yes**, and on measured grounds rather than deference — the abutting strip is emergent lattice spacing, my
gate accepts both, and the records' own history points at *on* the macro, not a width beside it (`resized_from_um` at gap
0.000, the secondary copy at 0.096 um). Asked that they also report the bound that no repaired band's recomputed hop exceeds
402.84, since the hop is derived from the band box. **Refusal set:** the hgi half can close (extracts delivered, in
`evidence/kvareabands-1216/asbuilt-cland/`), and `kv3_hg_v1__r889141819` / `kv3_hg_v3` should **stay refused** — `stage1=no`,
no `odb_sha256`, no archived record, so no as-built placed point exists anywhere; accepting the plan row alone there would
spend the rule on the two records where nothing downstream depends on the answer. **`cland_band_fit` guard:** no collision
with #92 (different files, mine reports and theirs repairs).

**Verdict: design right, discipline better than mine in two places (`_corroborate`'s separate-files rule, and removing a
post-write assertion that survived every mutation). Blocked only on the second copy.**

---

## 2026-12-16 ~07:05 PST update: #92 reads both copies, and kv3_hgi_v5 answered

**PR #92 extended (commits `975bd541947`, `a457faa22f0`; 14 tests).** The gate now reads the second copy of every band
record. On the C5 plan of record: **418 examined; 69 not anchored; 201 whose `collector_local_sources` copy is not
anchored; 202 whose two copies disagree with each other; 0 unreadable; 203 recording a different
`max_pin_to_band_hop_um` between the copies.** Four tiers, separate and overlapping (60 bands are in all three finding
tiers at once), and the summary says in terms not to add them.

**Why it had to change: my own gate was the acceptance evidence for a repair it was structurally blind to.** 137 of the
418 have a perfectly sound primary beside a second copy pointing at geometry its macro does not have; they passed #92
before and would have passed forever. Findings on records that carry repair provenance are now tagged
`on-a-record-that-claims-repair` and counted apart — generically, so no repair tool is named and the next one is
checked against its own claim too. **`pin_xy_um` is sound on every drifted hg band and must not be rewritten**; that
now sits in capitals in the module header.

**kv3_hgi_v5 — the plan row agrees with the two UNCOUNTED builds and disagrees with the COUNTED one, on all three
cores.** Full package: `evidence/kvareabands-1216/KV3-HGI-V5-COUNT-QUESTION.md`. The counted build is internally
consistent (its own `macro_place.tcl` places all three `-exact` where its DEF has them), so the plan row and the
counted database are each self-consistent and describe different geometry. That is a count question, now COORD's.
Side-finding that settled a separate ruling: a kit's `macro_place.tcl` is **not** an echo of the current plan — it is a
build-time snapshot that can contradict the plan now, which is what makes it a real corroborating witness.

**A third defect class, visible only from here.** `ft17_i` and `ft23_i` in kv3_hgi_v5 are *sound* bands whose
`hard_cores` row disagrees with the counted DEF. Neither #92 nor #116 can see it: both compare a band to its plan row,
and neither compares the plan row to silicon.

**Handover accepted, with a correction.** The 9 over-reach rows from PR #116 are this lane's class, reported not
refused. But they are **not** additions to §2's 57: those 57 are runs traced bit-by-bit to the first sequential cell in
a counted database, while the 9 are plan-side far-corner hops to a macro box. The netlist is the direct evidence —
for kv3_hg's `u_ctl_qo` not one of its 573 bits has a flop outside the macro, placed path ≤ 305.20 um. **57 and 9 must
not be summed.**

---

## 2026-12-16 ~07:40 PST update: the kv3_hgi_v5 rebase refused, twice

COORD ruled that the counted database stands and the plan row is the defect, approved routing the rebase through
`apply_hard_core_move_override --stable-tap-names` plus a composer rather than a hand edit, and asked for a dry run and
the diff. **The dry run refused. Nothing was written, and I recommend withdrawing the rebase.**

**Run 1, the literal targets from the counted DEF:** `offset (-51.84, -0.024) is not on the 0.054 x 0.27 site grid`.
Grid check on all three cores: `i_ectl_Q_N_tN` dx = exactly −960 × 0.054 (legal) but dy = −0.0889 of a y step;
`ft17_i` dy = exactly −32 × 0.27 (legal); `ft23_i` dy = 62.5778 steps (not legal). **The 0.024 um in y is not a
displacement at all** — it is 2 × the 0.012 um track offset, and the same 0.024 appears on `i_ectl_Q_N_tN` in every hgi
type (hgi, v1 ×2, v2 ×2, v3, v4, v6, v7, v8). A systematic plan-vs-DEF artifact, not a v5 defect. So v5's genuine
finding on that core is the x of **−51.840 um** alone.

**Run 2, the grid-legal subset: refused with eight plan points inside the new footprint** (+0.5 um halo) —
`clock.edge_clocks[27].tap_um`, `collector_local_sources[27].pin_xy_um` and `.xy_um`,
`collector_tree.relays[261].xy`, `landing_contract.pins[54]` and `[55]`, `internal_stations[16].from_um`,
`reset.consumer_sites_um[77]`.

**What that means, stated carefully.** The region the counted database places that macro in is, in *today's* plan,
occupied by eight other planned objects. This is not an overlap inside the counted database — that build had its own
plan. It is that **the plan's neighbourhood for this core is internally consistent at origin 138.252 and the counted
build's is internally consistent at 86.412, and one object cannot be moved from one world into the other.** The drift
is not three numbers; it is two self-consistent floorplans for that corner of the type.

So the edit COORD approved is no longer "twelve fields that must move together" — it is twelve fields plus eight
planned objects that would each need re-planning, which is a re-plan of a neighbourhood rather than a paperwork
correction, and a different decision. PR #116's refusal of all three v5 cores stands; nothing is repaired; the count
does not move. The open question for whoever owns the type is which of the two floorplans the counted record
implements, and whether its tap, reset-consumer and collector-relay sites are where *its* plan put them — a lineage
question, not a band question.

**The refusal is the standing rule working.** COORD's rule after the last exchange — *any multi-field edit to a plan of
record goes through a tool with a refusal path, never a text editor, however few the fields look* — is exactly what
caught this. A hand edit of three numbers would have put a landing macro on top of a tap, a reset consumer site and
six other planned objects, and nothing would have said so.

**Also delivered this hour:** as-built DEF extracts now cover hg, hgi, hub and PV — 30 counted records, 81 MB, in
`evidence/kvareabands-1216/asbuilt-cland/`, which closed 12 of KV-CLAND-CLIP's refusals and is the paid-for input for
the plan-row-vs-silicon check COORD has routed. `kv3_hub_Wo` came back NO-DEF (archive dir present, no `6_final.def`);
the extractor prints that and skips rather than emitting an empty file that would read as "no macros placed". The six
types with `stage1=no` and no `odb_sha256` cannot be closed by any scan and were not scanned.
