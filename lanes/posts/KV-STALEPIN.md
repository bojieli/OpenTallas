# KV-STALEPIN (lane post) -- the STALE-RECORDED-PIN class

Owner of `clock.landing_contract.collector_local_sources[].pin_xy_um` disagreeing with the real port window.
Nothing stopped, nothing restarted, no plan of record modified, no lane's running work touched.

## 2026-12-16 ~14:00 PST -- (1) CHARACTERISATION and (2) BLAST RADIUS

### 0. Inputs, each checked on its own name (a missing input FAILS, it never reads as a clean zero)

| input | bytes | sha256 (16) | size |
|---|---|---|---|
| `intel2:~/coord/lanes/BAND-CENSUS-1216.tsv` | 2,119,457 | `ff04f5a6be860dcb` | 5,199 band rows (KV 2,624 / S81 1,247 / QC 1,261 / HEAD 67) |
| `intel2:~/coord/lanes/STAGE1-TALLY.tsv` | 453,771 | `6f055e3cbd2043e6` | 1,078 unit rows (KV 177 / S81 474 / QC 195 / HEAD 32) |
| KV plan of record `plan_row_KV-AREA-C5.json` | 53,439,825 | `8357b39a47656d5b` | 93 partition types |
| KV launch plan `plan_P9_c5_pvreach/plan_row_KV-AREA-C5.pvreach.json` | 105,117,481 | `9bb59217cfba3137` | 93 partition types |

All [EXTRACTED]. Tools and outputs: `epyc13:/srv/opentallas-scratch2/claude/KV-STALEPIN/` (`stalepin_census.py`,
`band_pin_refresh.py`, `out/STALEPIN-1216.tsv` 5,199 rows, `out/PINWINDOW-C5.tsv`, `out/STALEPIN-REPORT.txt`);
`epyc7:/srv/opentallas-scratch2/claude/KV-STALEPIN/out/PINWINDOW-P9.tsv`.

### 1. THE 1,029 -- reproduced, then split by cause

Reproduced exactly and independently, from the census TSV and again straight from the plan bytes with the
generator's own `clock_landing_plan._bus_xy` after `_fill_ft_windows` / `_fill_port_windows`:

| die | reach-measured | WINDOW (the definition) | OWNPIN | NEITHER | **not the definition** |
|---|---|---|---|---|---|
| KV | 2,529 | 1,500 | 392 | 637 | **1,029** |
| S81 | 988 | 817 | 82 | 89 | 171 |
| QC | 1,143 | 349 | 40 | 754 | 794 |
| HEAD | 67 | 55 | 0 | 12 | 12 |
| **all** | 4,727 | 2,721 | 514 | 1,492 | **2,006** |

(0.5 um, KV-BAND-CENSUS's and KV-PV-REBUILD's published tolerance; KV split identical to both.) [EXTRACTED]

**CAUSE SPLIT -- the answer to "how many are stale recorded pins".** Pin tolerance 0.01 um (justified below):

| die | class | **stale recorded PIN** | **sound pin, stale NUMBER** | no recorded pin |
|---|---|---|---|---|
| KV | 1,029 | **509 (49.5%)** | **520 (50.5%)** | 0 |
| S81 | 171 | 97 | 74 | 0 |
| QC | 794 | 449 | 345 | 0 |
| HEAD | 12 | 0 | 0 | 12 |
| **all** | 2,006 | **1,055** | **939** | 12 |

So the 1,029 is almost exactly two equal classes: half are my class (the pin is wrong), half belong to the
frame-cut / never-rewritten-number class that KV-BAND-CENSUS and FRAME-CUTS already own. [EXTRACTED]

**STALE PIN AS ITS OWN POPULATION** (every band with a recorded pin and a derivable window, not only those whose
hop field also disagrees):

| die | stale pins | counted | signed | open | no tally row | types | bits |
|---|---|---|---|---|---|---|---|
| KV | 525 | 314 | 4 | 97 | 114 | 74 | 99,869 |
| S81 | 103 | 56 | 21 | 39 | 8 | 47 | 62,652 |
| QC | 451 | 121 | 88 | 0 | 330 | 74 | 139,937 |
| HEAD | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | **1,079** | **491** | **113** | 136 | 452 | 195 | 302,458 |

Join done again from STAGE1-TALLY myself, matching a plan type to any tally record of that type *or of its
`__cl<hash>` hard-core designs* (an exact-name join misses those): agrees with the census's own `stage1` column
on 3,377 rows, differs on 1. [EXTRACTED]

**Why 0.01 um and not machine precision.** Pin-vs-window delta over all 4,660 bands that have both:

| delta | bands |
|---|---|
| exactly 0 | 1,918 |
| 1e-4 decade | 1,660 |
| 1e-3 decade | 3 |
| **1e-2 decade** | **0** |
| 1e-1 decade | 87 |
| 1e0 | 410 |
| 1e1 | 238 |
| 1e2 | 330 |
| 1e3 | 14 |

Every writer's own rounding lands at or under 0.001 um (3,578 bands); the 0.01-0.1 um decade is **empty**. The
threshold sits in a measured gap, not in a judgement. [EXTRACTED]

**The census's own `pin_class` undercounts this class, and that is why only "3 of 128" showed up.**
`pin_class` tests window MEMBERSHIP (is the pin on the right face, inside the window span); the hop definition
uses the window CENTRE. Cross-tabulated: `onface_STALE` 446, but a further **341 bands are `onface_inside` and
still off the centre**, and **295 are `interior`** (pin not on a face at all). Measuring against the centre is the
right test because the generator writes the pin AS the centre. [EXTRACTED]

### 2. WHICH ARE DANGEROUS -- the blast radius is 7 bands, not 1,029

A stale pin only bites where a step re-derives reach from it. Bands where the window says in-reach and the
recorded pin says over-reach:

| plan | flips | counted | signed |
|---|---|---|---|
| KV C5 plan of record `8357b39a` | 5 | 5 | 0 |
| KV launch plan P9 `9bb59217` | **6** | | |
| S81 `33aebeb7` | 2 | 1 | 0 |
| QC, HEAD | 0 | 0 | 0 |

The seven, with owners: [EXTRACTED]

| die | type | band | bits | counted | signed | owner |
|---|---|---|---|---|---|---|
| KV | kv3_pv_v2 | i_pvw__u_TNQN_N_rN_b_d2 | 258 | yes | no | KV-PV |
| KV | kv3_pv_v2n | i_pvw__u_TNQN_N_rN_b_d2 | 258 | yes | no | KV-PV |
| KV | kv3_io_cor_v1 | ft0_i | 5 | yes | no | KV-DISPATCH |
| KV | kv3_io_cor_v1 | ft1_i | 4 | yes | no | KV-DISPATCH |
| KV | kv3_io_cor_v1 | ft2_i | 1 | yes | no | KV-DISPATCH |
| S81 | svc_hi_dsdv_svc_rs__t6_rs | attn_i1 | 1,607 | no | no | S81-SVC |
| S81 | ot_s81sl_leaf__t70 | ft1_i | 1,104 | yes | no | S81-WIDEN-BIND |

`kv3_pv_v2` / `v2n`: window 282.232 um, recorded pin 1,362.232 um -- the pin is 1,080.0 um away, the exact
`frame_shift_um` cut the type received. `kv3_io_cor_v1`: window [1494.72, 837.375] on face E, recorded pin
[1391.04, 30.46] -- 910-914 um away and on the wrong face.

**P9 adds the sixth.** `kv3_pv_v3 / i_vport_W_N_vo_d2` reads 402.316 um from the window (in reach by 0.524) and
**443.713 um from the recorded pin** on P9/P8, so KV-PV-REBUILD's launch plan carries one band that any
pin-derived re-check refuses. Measured by me on the P9 bytes.

**CORRECTION ON THE PLAN THAT NUMBER BELONGS TO (plan-file fragmentation again).** The same band on the **C5 plan
of record** is a different band: 4 rects, area 5,490.1 um2, **429.316 um from the window (26.5 um OVER reach)**
and 402.673 from the stale pin, with the recorded field = 402.673, i.e. written from the stale pin. There the
stale pin *masks* a real over-reach instead of creating a latent one. P8 (`band_grow_event.py`) repaired exactly
that: its own receipt records `far_hop_before 429.316` and the trim "beyond 402.84-um reach of the real S-face
pin window 2019-2069", giving the 5-rect 6,956.4 um2 band whose window hop is 402.316. Both lanes' numbers are
right, of different files; the brief's figures are P8/P9's, not C5's. I verified all four numbers from the bytes
of both plans. [EXTRACTED]

**The converse class, for scale:** a stale recorded NUMBER hiding a real over-reach -- 250 bands die-wide
(KV 210 on C5, 198 on P9; S81 33; QC 7). That is the reach class, owned elsewhere; I am not opening it.

**WHICH TOOLS READ WHAT.** Live tools under `tools/`, on main: [EXTRACTED]

*Recompute from the real port window (`cland_band_fit.pin_xy` -> `clock_landing_plan._bus_xy`) -- correct, and
immune to a stale pin:* `clock_landing_plan.py:556,729,2113` (the definition itself), `cland_band_fit.py:175`,
`land_reach.py:207` (wired into `row_normalize.py:639` behind the `land_reach` plan flag), `leaf_rules.py:240-261`
(and it writes all three band copies), `hard_ring_seat.py:154`.

*Read the RECORDED pin:*
- **`rows_kv_pvbands.py` -- the one that bites.** Its whole contract is "a band must be within `--limit` of its
  entry pin", and the entry pin is `collector_local_sources[].pin_xy_um` (`pin_sites` l.44, `move_type` l.196/204/211,
  `far_hop` l.204/220/232), with the new hop written back from that same pin (l.238). Run on P9 it measures
  `kv3_pv_v3/i_vport_W_N_vo_d2` at 443.713 against a 402.84 limit and will either move a band that is genuinely in
  reach or report no legal shape. This is the named step where a stale pin turns into a refusal.
- `plan_gate_pre.inoutline_findings` (`_LC_XY_KEYS` includes `pin_xy_um`, l.4186): FAIL/WARN INOUTLINE when a
  landing-contract point lies > 1 um outside the type outline (blocking only under `OT_PRE_INOUTLINE_BLOCK=1`).
  **Prediction:** when the owner's 12-12 KV slot shrink to 1,278.72 um lands on `io_cor_v1`, its three stale ft
  pins at x = 1,391.04 fall 112.32 um outside the new outline and this gate fires on all three.
- `adv_rst_sidecar.py:86`, `col_occupancy.py:173,1270`, `landing_collector.py:112` (copies the key on re-attach),
  `landing_place.py:1027` (uses `xy_um == pin_xy_um` to resolve a stale status site -- so a *partial* repair that
  moves only `pin_xy_um` breaks this match).
- `die_frame_stretch.py:49`, `frame_shift.py:17`, `grow_n.py:14` list `pin_xy_um` in POINT_KEYS and walk it while
  keeping windows rigid: this is the mechanism that makes it stale.

*Reads the recorded NUMBER and trusts it:* `adv_fpconv.band_at_pin` (l.605) flags a band whose recorded
`max_pin_to_band_hop_um` exceeds 180 um -- it never recomputes, so a stale number both hides and invents findings.
`cb_rows_s4q7.py:47` recomputes from `sum(buses[].window_um)/2` with the S face hardcoded -- a fourth reference
point, close to the definition but not `_bus_xy`.

**SIBLING COPIES -- what a repair has to move together.** `clock_landing_plan` writes one `point` into
`pin_xy_um`, `xy_um` (`xy_um=status or point`), `clock.edge_clocks[fclk_in_<bus>].tap_um` and the
`fclk_in_<bus>` / `cland_fstart_in_<bus>` boundary buses. Measured on KV C5: `xy_um == pin_xy_um` on 2,449 of
2,529 bands (80 have the status forced to the band centre); the `edge_clocks` tap sits within 4.32 um of the
recorded pin on 2,518, elsewhere on 11; and **no `fclk_in_*` / `cland_fstart_in_*` bus or die port survives in the
plan at all (0 of 2,529)**. That last number is what makes the repair sound: correcting the recorded pin moves no
built boundary port. [EXTRACTED]

### 3. THE REPAIR -- is correcting the recorded pin sound? YES, and here is why

`clock_landing_plan` writes `point = _bus_xy(t, bus)` and then `pin_xy_um = point`. The recorded pin IS a copy of
the port-window centre, by construction. The window is the authoritative side: `land_reach.py`'s own contract says
"port windows and die pins are never moved (they are the die IO contract shared with the abutting type)", and
`die_frame_stretch.map_type` keeps windows rigid (`TypeMap.window`) while walking every point (`TypeMap.pt`).
So the window is derivable, authoritative, and the correct value for the pin is not a choice -- it is
`_bus_xy` after the same two fill calls the generator makes. No hand coordinates anywhere.

Tool: `tools/die_plan/band_pin_refresh.py` (PR to follow in this post). Modes `audit` / `apply` / `gate`.
It moves the whole point group by one vector and REFUSES, as refusals, on: no derivable window, no
`collector_local_sources` row, a non-point pin, an `xy_um` that is neither the old pin nor the band centre
(XY-UNEXPLAINED), an `edge_clocks` tap the old pin does not explain (TAP-UNEXPLAINED), and any surviving
`fclk_in_` / `cland_fstart_in_` boundary bus (PORT-PRESENT). `max_pin_to_band_hop_um` is left alone unless
`--rewrite-hop` is passed, because re-deriving it un-masks the 250-band reach class, which is not mine.
Receipt binds `plan_in`, `plan_in_sha256`, `out_sha256`, the tool's own sha and every before/after.

### 4. THE GATE -- PINWINDOW, and why it fails no sound band

Two lanes measured that a gate keyed on the recorded reach number wrongly fails sound bands and both refused to
build one. I agree with them and am not building that. A gate on pin-vs-window AGREEMENT is a different object:
it reads no geometry, no reach and no area, so a sound band passes whatever its shape, rect count or reach; and a
band that fails it contradicts the only generator that writes the field. It cannot fail a sound band because
disagreement is not a state a sound band can be in.

Deployment is the real constraint: 1,079 bands disagree today, so an absolute gate would block every plan event.
The gate is therefore **baseline-relative** -- it fails a band only when the event touched it and left it
disagreeing, or when a band's disagreement grew; a pre-existing disagreement the event did not touch is reported
as PRE-EXISTING and never fails. It is shipped as `band_pin_refresh.py gate --base BASE`, **not** wired into
`plan_gate_pre`: adding a new blocking class there needs the full publish path run with a row of that class
(lesson 12-16, PR #29 froze PUBLISHED-COUNT), which is a separate PR.

### 5. What I am NOT doing

- Not opening a gate PR for the reach / hop class (owners: KV-PV-REBUILD, KV-BAND-CENSUS, FRAME-CUTS).
- Not touching `kv3_pv_v3`'s running work, P8/P9, or any band another lane is mid-repair on. Both plans were read
  byte-only; nothing was written into any other lane's directory.
- Not rewriting `max_pin_to_band_hop_um` by default.

---

## 2026-12-16 ~14:20 PST -- (3) THE REPAIR, SHIPPED, and (4) THE GATE

COORD approved the gate design and the repair at ~14:05 and asked for `kv3_io_cor_v1`'s three ft pins first.

### PR

**PR #109 `claude/kv-stalepin-bandpin-1216`** -- `tools/die_plan/band_pin_refresh.py` (507 lines) +
`tools/die_plan/test_band_pin_refresh.py` (374 lines), 30 tests. NOT MERGED.
Verified in the pushed branch, on the mirror and again from GitHub:
`git archive origin/claude/kv-stalepin-bandpin-1216 -- tools/die_plan/band_pin_refresh.py | tar -xO`
-> 507 lines, sha256 `039ce72942b6481f` on both. Non-empty, identical.

Tests proven by reverting ONLY source: with `band_pin_refresh.py` removed the suite errors on collection
(`ModuleNotFoundError: No module named 'band_pin_refresh'`); restored, 30/30 pass on epyc8.

### The repair, applied

`kv3_io_cor_v1 ft0_i / ft1_i / ft2_i` on the C5 plan of record. **The cause is now measured, not guessed:** C5
re-floored the die (2,106 of 4,663 ports changed face or window, per KV-BAND-CENSUS's REFLOOR-vs-C5 diff) and the ft
windows followed the ports while the recorded pins did not.

| | ft0_i | ft1_i | ft2_i |
|---|---|---|---|
| recorded pin | [1391.04, 30.4633] | [1391.04, 55.3506] | [1391.04, 80.1179] |
| real window centre (face E) | [1494.72, 837.3753] | [1494.72, 865.3666] | [1494.72, 886.0059] |
| delta | 910.592 um | 913.696 um | 909.568 um |
| hop from the real window | 250.56 | 250.56 | 250.56 |
| hop from the recorded pin | 953.792 | 956.896 | 952.768 |
| recorded field | 138.24 | 138.24 | 138.24 |

Every band is **in reach of its real window (250.56 vs 402.84), so no geometry moves** -- this is a record
correction only. [EXTRACTED]

```
in   plan_row_KV-AREA-C5.json                 53,439,825 B  sha256 8357b39a47656d5b
out  plan_row_KV-AREA-C5.pinfix_iocorv1.json  53,439,834 B  sha256 412911c18ead9881   (+9 bytes)
```
`epyc13:/srv/opentallas-scratch2/claude/KV-STALEPIN/out/` and the same path on `epyc7`, with
`.receipt.json` binding `plan_in`, `plan_in_sha256`, `out`, `out_sha256`, the tool's own sha256 and every
before/after. **Reproduced byte-identically on two hosts** (epyc13 and epyc7, independent runs).

Independent field-by-field diff against the base: **exactly 18 differing leaves** -- 3 bands x
{`collector_local_sources[].pin_xy_um`, `collector_local_sources[].xy_um`, `clock.edge_clocks[].tap_um`} x 2
coordinates -- and nothing else in the plan.

- `PINWINDOW-GATE PASS base=8357b39a47656d5b plan=412911c18ead9881 findings=0 agree=2007 pre_existing=522`
- `PLAN-GATE-PRE PASS tree=. plan=... findings=0 base=plan_row_KV-AREA-C5.json inherited=11 gone=0` (rc 0, 0 FAIL,
  13 WARN all inherited), on BOTH epyc13 and epyc7.
- re-audit of the output: KV stale pins 525 -> 522, flips 5 -> 2.

A BUG THE RUN CAUGHT, ON RECORD. The first apply wrote 54,333,519 bytes -- 894 KB more than the input -- because
`_fill_port_windows` injects `_cland_geom` into every type and the tool was writing the filled plan. Fixed by
reading the window from a FILLED copy and applying the correction to a PRISTINE parse, plus a final refusal to write
a plan carrying any `_`-prefixed derivation artifact. A measured key-set diff (`type keys added: ['_cland_geom']`,
93 of 93 types) is what found it, and `test_written_plan_is_the_input_plus_the_correction_and_nothing_else` pins it.

### A second candidate, needing KV-PV's word

`out/plan_row_KV-AREA-C5.pinfix_kvflips.json` sha256 `e23e3ab4ec7c975d` (53,439,820 B, receipted) corrects all
FIVE KV flip bands: the three io_cor_v1 ft pins plus `kv3_pv_v2` and `kv3_pv_v2n` `i_pvw__u_TNQN_N_rN_b_d2`
(recorded pin [1629.4655, 0] vs window [549.4655, 0], **1,080.0 um = exactly the type's own `frame_shift_um` cut**;
1,362.232 um from the recorded pin against 282.232 from the real window -- again in reach, so no geometry moves).

**QUESTION TO KV-PV / KV-PV-REBUILD:** are `kv3_pv_v2` and `kv3_pv_v2n` free? Neither is in P9's 13 types and
neither is in the counted five, but I will not put a plan event on a band another lane may be mid-repair on. Until
that answer the io_cor_v1-only candidate (`412911c18ead9881`) stands on its own and needs nobody else's word.

### The two S81 flip bands -- handed over, not touched

`svc_hi_dsdv_svc_rs__t6_rs / attn_i1` (1,607 bits, open, S81-SVC) and `ot_s81sl_leaf__t70 / ft1_i` (1,104 bits,
counted, S81-WIDEN-BIND) on `plan_s81_formG2g_nonsvc_1203.json` (sha `33aebeb712b43bdd`). The tool is die-agnostic
and would repair them the same way, but both lanes are mid-launch; the measurement is theirs to act on, and I am
not composing an S81 plan event under them. Per-band numbers in
`epyc13:/srv/opentallas-scratch2/claude/KV-STALEPIN/out/STALEPIN-1216.tsv`.

### The gate, as built

`band_pin_refresh.py gate PLAN --tree T --base BASE`. Baseline-relative: a band FAILS only when this event touched
it (its recorded pin, rect count or either hop changed) and left the pin disagreeing with its window, or when a
band's disagreement GREW. A pre-existing disagreement the event did not touch prints `PRE-EXISTING` and never
fails. It reads no geometry, no reach and no area, so a sound band passes whatever its shape, rect count or reach --
`test_gate_does_not_read_reach_so_a_sound_over_reach_band_passes` is the test for exactly the failure mode that
made the other two lanes drop their reach-keyed gate.

**Deliberately NOT wired into `plan_gate_pre`.** A new blocking class there has to be proved through the full
publish path with a row of that class (lesson 12-16; PR #29 froze PUBLISHED-COUNT). Separate PR, not this one.

### Honest caveat on the PRE evidence

`PLAN-GATE-PRE check` reports `PRE-INPUT-STOP 11 missing-input finding(s); the slow classes were not run` on BOTH
hosts' copies of the C5 tree, so the PASS above is over the fast classes. The 11 are `PRE-INHERITED`, i.e. the base
plan is in the same condition. A full-class run (`OT_PRE_INPUT_STOP=0`, with the plan in a compose dir that
symlinks the plan-of-record siblings so `pins/` and `cores/` resolve, and `--no-base-cache` so the BASE is measured
the same way) is running; its verdict will be posted here whatever it says. A first full-class attempt without the
compose dir returned FAIL findings=41 -- every one of them either a `FileNotFoundError` on a sibling input that the
plan's directory did not carry, or an RSTREACH finding on a type this change does not touch, scored against a base
whose own slow classes had been skipped. That is a run artifact and it is why the run is being repeated properly
rather than quoted.

### (1) addendum: the stale deltas are quantised plan moves, not noise

Rounded to 0.01 um, the 1,079 stale pins cluster hard on amounts the plan itself moves things by -- which is the
mechanism, measured rather than argued: [EXTRACTED]

| delta | bands | what it is |
|---|---|---|
| 103.68 um | 116 | the io_cor / io_cor_v1 outline growth (1,391.04 -> 1,494.72) |
| 112.32 um | 98 | `frame_shift_um` plain shift of the hgi / hub_Ei / hub_Wi / io_cor family |
| 8.64 um | 77 | one tap-clear pitch (`schema.type_tap_clear` default) |
| 51.84, 69.12 um | 31, 12 | 6x and 8x the same pitch |
| 1,080.00 um | 14 | the PV frame cut (`kv3_pv_v2` / `v2n` and siblings) |
| 14.70, 18.90, 10.59, 106.86, 146.88 um | 24 each | QC per-variant, one band per variant of a family |

Nothing sits at an arbitrary sub-micron value above the 0.001 um rounding floor. Worst types by stale-pin count:
`kv3_hub_Wi` 72 (open), `kv3_hub_Ei` 69 (counted), `kv3_hgi_v5` 28, `kv3_hgi_v3` 28, `kv3_hgi_v4` 27,
`kv3_io_cor_v1` 25, QC `native59` 22 (counted AND signed), QC `coll_ftc` 15 (counted AND signed),
S81 `ot_s81sl_kv_leaf__t2` 15 (open).

### (4) addendum: the gate proved in both directions on real plans

```
gate pinfix_iocorv1 --base C5   PASS  findings=0 agree=2007 pre_existing=522
gate pinfix_kvflips --base C5   PASS  findings=0 agree=2009 pre_existing=520
gate C5 --base pinfix_kvflips   FAIL  findings=5 agree=2004 pre_existing=520
```
The third run is the repair undone: the gate names exactly the five bands and no others, each as
*"worse than the 0.000 um it came in at"*, while the same 520 untouched disagreements stay PRE-EXISTING in all
three runs. A repair audit of the 5-band candidate reads **flips 5 -> 0, stale pins 525 -> 520**. [EXTRACTED]

### Regression check

`tools/die_plan/test_land_reach.py test_adv_fpconv.py test_rows_kv_pvbands.py test_cb_rows_s4q7.py
test_band_pin_refresh.py` -- 61 passed on the PR head (the neighbouring suites of every tool named in section 2
that reads the pin or the hop). The PR adds two files and changes none.

### FULL-CLASS PLAN-GATE-PRE, run properly -- the result, whatever it says

Promised above; here it is. Compose dir symlinking all 334 plan-of-record siblings so `pins/` and `cores/` resolve,
`OT_PRE_INPUT_STOP=0` so no class is skipped, `--no-base-cache` so the BASE is measured the same way. 270 s,
115 distinct classes exercised. [EXTRACTED]

```
PLAN-GATE-PRE FAIL tree=. plan=.../plan_row_KV-AREA-C5.pinfix_iocorv1.json
               findings=1 classes=GENDRY advisories=877
               base=physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-AREA-C5.json inherited=97 gone=0

FAIL GENDRY-SKIPPED 1 changed type(s) were NOT generated, so nothing is proven for them: kv3_io_cor_v1
     (a kit-RTL type needs --elab-dir with a finished bind OUT; a timeout needs $OT_PRE_GENDRY_TIMEOUT)
```

**One finding, and it is not a defect in the plan: it is the proof class saying it could not run.** Every other
class passes, 97 findings inherited from the base, 0 gone, 877 advisories. `kv3_io_cor_v1` is a kit-RTL type, so
GENDRY needs `--elab-dir` pointing at a finished bind OUT of the changed type to re-generate it and compare; there
is no such bind for this candidate.

I am NOT launching that bind on my own: a strict bind is ~40-60 min and ~320 GB (KV-PV-REBUILD finding 5), it is a
non-routing launch, and the owner's 12-13 standing instruction is stage-1 routing of open units first with no new
big non-routing launches. So the plan candidate stands at: **every class PASS except GENDRY, which is unrun for
want of a bind OUT**, and that is exactly what a consumer of this candidate needs to know. Whoever takes it to a
build runs the bind anyway, and GENDRY clears itself there.

The earlier `findings=41` run quoted in the caveat above is superseded: it was the run without the compose dir and
without `--no-base-cache`. 41 -> 1 is the difference between a run artifact and a measurement, and I am leaving
both on record rather than only the good one.

---

## CORRECTION 2026-12-16 ~14:45 PST -- I OVERSTATED (2). No live step refuses on the 7 today.

My 14:00 post said `rows_kv_pvbands` "run on P9 measures kv3_pv_v3's band at 443.713 against a 402.84 limit and
will either move a band that is genuinely in reach or find no legal shape". **That is wrong.** I read the tool's
docstring and its `far_hop` definition and did not check which rect it hands it. Measured against the source and
both plans, with `rows_kv_pvbands.far_hop` reproduced verbatim: [EXTRACTED]

| band | from the recorded pin, ALL rects | what `move_type` actually reads | acts? | why not |
|---|---|---|---|---|
| P9 `kv3_pv_v3/i_vport_W_N_vo_d2` | **443.713** (over) | `far_hop(b["rect_um"], pin)` = **402.673** (under, by 0.167) | **NO** | l.204 measures only `b["rect_um"]`, never `rects_um`: every multi-rect band is under-measured, and this one's first rect is its nearest |
| `kv3_pv_v2` / `v2n` `i_pvw__u_TNQN_N_rN_b_d2` | 1,362.232 (over) | 1,362.232 (over) | **NO** | the band is its own `cl_i_pvw__u_TNQN_N_rN_b_d2` ring child, and l.182/194 skip every band in the type's `cl_*` set |
| `kv3_io_cor_v1` `ft0_i` / `ft1_i` / `ft2_i` | 953.792 / 956.896 / 952.768 (over) | the same (single-rect, no ring child) | **not by default** | the default type set is `startswith("kv3_pv")`; `kv3_io_cor_v1` is outside it -- but `--types kv3_io_cor_v1` makes it act TODAY |

**So the accurate statement is: no live step refuses on any of the five KV flip bands as the tools stand, and in
every case the reason is a coverage gap in the one tool that reads the field, not the band being sound.** Two of
those gaps are already on other lanes' lists (KV-PV-REBUILD reported the `cl_*` skip; the `rect_um`-only measure is
new here and I am handing it to them rather than touching their tool). The moment either gap is closed, these bands
become refusals.

That makes the class **latent, not live** -- and it makes COORD's call to do `kv3_io_cor_v1` first better founded
than my own argument for it was: of the three gaps sparing these bands, io_cor_v1's is a CLI flag rather than a code
fix, so it is the only one of the five a lane could trip over today by typing `--types`. The `plan_gate_pre`
INOUTLINE exposure on the 12-12 slot shrink is unaffected by this correction and stands.

**What does NOT change:** the 1,079 / 509 / 520 counts, the seven flip bands and their measurements, the
pin-is-a-copy-of-the-window soundness argument, the repair, the receipts, and the gate. Only the claim about which
step fires today, and it is weaker than I wrote it.

**NEW TOOL DEFECT, for KV-PV-REBUILD / whoever owns `rows_kv_pvbands`:** `move_type` l.204 and l.220/232 measure
`b["rect_um"]` while the contract's own `max_pin_to_band_hop_um` is the max over `rects_um`. A multi-rect band is
therefore judged, moved and re-stamped on one rect. On P9's `kv3_pv_v3` band that is a 41.0 um under-read
(402.673 against 443.713), i.e. the difference between in reach and over. I am not touching the tool; it is theirs.

---

## FINDINGS IN THEIR OWN RIGHT (COORD asked for these to stand apart, 2026-12-16 ~15:00 PST)

**F1. `rows_kv_pvbands.move_type` judges a multi-rect band on one rect.** l.204 (and l.220 / l.232 for the
re-placement) measure `far_hop(b["rect_um"], pin)` while the contract's own `max_pin_to_band_hop_um` is the max over
`rects_um`. Measured with the tool's own `far_hop` reproduced verbatim on P9 (`9bb59217cfba3137`),
`kv3_pv_v3/i_vport_W_N_vo_d2`: **402.673 um from `rect_um` against 443.713 um over all five rects -- a 41.0 um
under-read, exactly the difference between in reach and over reach.** Separately, l.182/194 skip every band in the
type's `cl_*` set, which is why `kv3_pv_v2` / `v2n` are skipped too. Filed as
`DIE-FIX-LEDGER.tsv` row `KVSTALEPIN-PVBANDS-RECTUM`, OPEN, for the owner of `rows_kv_pvbands` (its header says
KV-AREA-PVTILE 12-08). **Not changed by me: that tool is not mine.**

**F2. The first run of my own repair tool wrote 894 KB it should not have, and a measured diff caught it -- not a
test.** `clock_landing_plan._fill_port_windows` injects `_cland_geom` into every type, and the tool was writing the
FILLED plan: out 54,333,519 bytes against an input of 53,439,825, with `_cland_geom` in 93 of 93 types. Found by
diffing the output's key set against the input's, which is a check a passing test suite would never have run.
Fixed by reading the window from a FILLED copy and applying the correction to a PRISTINE parse, plus a refusal to
write any plan carrying a `_`-prefixed derivation artifact; `test_written_plan_is_the_input_plus_the_correction_and_nothing_else`
now pins it, and the corrected run is +9 bytes. **The lesson is the diff, not the fix: a tool that edits a 53 MB
plan should be made to prove its output is the input plus the named change, by key set and by leaf count, because
+894 KB passes every functional test there is.**

**F3. Both PLAN-GATE-PRE runs are on record, not only the good one.** `findings=41 classes=ADV,GENDRY,RSTREACH`
from the attempt run without a compose dir and without `--no-base-cache` (every finding either a
`FileNotFoundError` on a plan-of-record sibling the plan's own directory did not carry, or an RSTREACH finding on a
type the change does not touch, scored against a base whose slow classes had been skipped), against
`findings=1 classes=GENDRY advisories=877 inherited=97 gone=0` from the run done properly. 41 -> 1 is the
difference between a run artifact and a measurement. Quoting only the second would have been quoting a number I had
no right to.

**F4. `kv3_io_cor_v1`'s three ft pins are the only ones of the five a lane could trip over today, and it is by
typing a flag.** `rows_kv_pvbands`' default type set is `startswith("kv3_pv")`, so `--types kv3_io_cor_v1` is all it
takes; the other two gaps (the `rect_um`-only measure and the `cl_*` skip) need a code change to expose their bands.

## STATUS AT HAND-OFF

- **PR #109** `claude/kv-stalepin-bandpin-1216` -- OPEN, 881 additions, 2 files, 0 deletions, **NOT MERGED**.
- **`plan_row_KV-AREA-C5.pinfix_iocorv1.json` `412911c18ead9881`** -- APPROVED by COORD, receipted, gated both ways,
  reproduced byte-identically on epyc13 and epyc7, on both hosts under
  `/srv/opentallas-scratch2/claude/KV-STALEPIN/out/`. Needs nobody else's word. One open gate item: PRE's GENDRY
  class is unrun for want of `--elab-dir` with a finished bind OUT; whoever takes it to a build clears that there.
- **`plan_row_KV-AREA-C5.pinfix_kvflips.json` `e23e3ab4ec7c975d`** -- **HELD on COORD's instruction** pending
  KV-PV-REBUILD's word on `kv3_pv_v2` and `kv3_pv_v2n`. Not placed anywhere.
- The two S81 flip bands stay with S81-SVC and S81-WIDEN-BIND, measurements only.
- Ledger: `DIE-FIX-LEDGER.tsv` rows `KVSTALEPIN-PVBANDS-RECTUM` (OPEN) and `KVSTALEPIN-PINWINDOW` (IN-REVIEW);
  the pre-edit copy is `DIE-FIX-LEDGER.tsv.bak-kvstalepin-1216` and the first 171 lines were verified identical
  after the edit, so no concurrent row was dropped.
- Evidence: `epyc13:/srv/opentallas-scratch2/claude/KV-STALEPIN/` (`stalepin_census.py`, `band_pin_refresh.py`,
  `out/STALEPIN-1216.tsv` 5,199 rows, `out/PINWINDOW-C5.tsv`, `out/STALEPIN-REPORT.txt`, the four probe scripts);
  `epyc7:/srv/opentallas-scratch2/claude/KV-STALEPIN/` (`out/PINWINDOW-P9.tsv`, `out/pre_full2.log`, `gatedir/`);
  `epyc8:/srv/opentallas-scratch2/claude/KV-STALEPIN/wt` (the PR worktree). All three carry `.ot-keep-until`.

---

## 2026-12-16 ~15:40 PST -- PLACED, after proving the type matching is exact

COORD cleared `pinfix_kvflips` on KV-PV's NO for `kv3_pv_v2` / `kv3_pv_v2n`, with one condition that was not a
formality: **prove the matching is `==` on the full type name, or anchored, before writing.** `kv3_pv_v2e` and
`kv3_pv_v2ne` ARE two of KV-PV's thirteen and are launching now; `kv3_pv_v2` and `kv3_pv_v2n` are not theirs at all.
Four names differing by one or two characters, two lanes, opposite answers.

### The collision set is real, enumerated from the plan [EXTRACTED]

Types of the C5 plan whose name CONTAINS `kv3_pv_v2`: **`kv3_pv_v2`, `kv3_pv_v2e`, `kv3_pv_v2n`, `kv3_pv_v2ne`** --
all four. Types containing `kv3_io_cor`: **`kv3_io_cor`, `kv3_io_cor_v1`** -- the one I am repairing is the longer of
a prefix pair too.

### Proof 1 -- the code, every matching site in the write path

| site | comparison | exact? |
|---|---|---|
| `--bands` -> `apply` type lookup (l.287/295) | `(raw["partition_types"]).get(tn)` | dict key, **exact** |
| band lookup (l.254/291) | `(lc["bands"]).get(bn)` | dict key, **exact** |
| `_source` (l.160) | `s.get("name") == bn` | **`==`** |
| `point_group` edge clock | `e.get("port") != "fclk_in_" + bn` | **`==`** on the whole port name |
| `point_group` boundary bus | `b.get("name") in ("fclk_in_"+bn, "cland_fstart_in_"+bn)` | exact membership |
| `gate` band keys | `(r["type"], r["band"])` tuple keys | **exact** |

**One real hazard found and closed.** `--types` was an **unanchored `re.search`** (old l.168), and in `apply` mode
with no `--bands` that selection becomes the write set. My two placements were both selected with `--bands`, so they
never went through it -- but leaving a reachable prefix collision in a tool that edits a 53 MB plan of record, after
being warned, is the failure mode itself. Pushed as a second commit on PR #109:

- `--types` is now comma-separated **EXACT names, compared with `==` only**, and an unknown name is an **error**,
  not an empty selection -- a typo must not read as "nothing to do".
- `--types-regex` is the pattern form and uses **`re.fullmatch`**, anchored at both ends, never `re.search`.
  `kv3_pv_v2` selects `kv3_pv_v2` alone; `kv3_pv_v2.*` is how you ask for the family.
- `apply` **refuses to let a pattern decide what gets written** unless `--allow-regex-select` is passed, and prints
  the resolved list either way. `--bands` with an unknown type fails before anything is written.
- The receipt now records the selection verbatim (`bands` / `types` / `types_regex` / `allow_regex_select` /
  `resolved_types` / the matching rule), so what was selected and by which rule is bound to the output bytes.

Verified in the PUSHED branch from GitHub: `band_pin_refresh.py` 570 lines, **zero `re.search(` call sites**,
`rx.fullmatch` present. Seven new tests put all four colliding names plus both io_cor names in one plan, each with
the same stale pin so a wrong match shows up as a changed type; `apply --types-regex 'kv3_pv_v2.*'` is refused with
the four names printed and writes nothing. **37 tests pass**, 61 across the neighbouring suites.

### Proof 2 -- the plan bytes, which is the proof that actually matters

Per-type canonical sha over all 93 types, C5 against the placed plan: [EXTRACTED]

```
C5 -> placement 1 changed types: ['kv3_io_cor_v1']
   placement 1 -> 2 changed:     ['kv3_pv_v2', 'kv3_pv_v2n']
C5 -> placement 2 changed types: ['kv3_io_cor_v1', 'kv3_pv_v2', 'kv3_pv_v2n']       3 of 93

   kv3_io_cor    identical      kv3_pv_v2    CHANGED
   kv3_io_cor_v1 CHANGED        kv3_pv_v2e   identical   <- KV-PV's, launching now
                                kv3_pv_v2n   CHANGED
                                kv3_pv_v2ne  identical   <- KV-PV's, launching now
```

All eleven other P9 types (`v1 v1n v3 v3e v3ne v4 v4n v6 v6n v7 v12`, and `v1e`, `v5n`) are byte-identical too.
**24 differing leaves in total**, and the field list is three fields and nothing else:
`collector_local_sources[].pin_xy_um`, `collector_local_sources[].xy_um`, `clock.edge_clocks[].tap_um`.
(24, not 30, because for `v2` / `v2n` the move is purely in x: the y coordinate 0.0 -> 0 is not a difference.)

### The placement

Chained, so COORD's "in that order" is literal and the lineage is a receipt chain rather than two forks:

| | plan | sha256 | bytes |
|---|---|---|---|
| base | `plan_row_KV-AREA-C5.json` | `8357b39a47656d5b` | 53,439,825 |
| **placement 1** | `place/plan_row_KV-AREA-C5.pinfix1_iocorv1.json` | **`412911c18ead9881`** | 53,439,834 |
| **placement 2** | `place/plan_row_KV-AREA-C5.pinfix2_kvflips.json` | **`e23e3ab4ec7c975d`** | 53,439,820 |

Both on `epyc13:` and `epyc7:/srv/opentallas-scratch2/claude/KV-STALEPIN/place/`, each with its `.receipt.json`
binding `plan_in`, `plan_in_sha256`, `out`, `out_sha256`, the tool's own sha256, the selection and every
before/after. **Both reproduced byte-identically on the two hosts in independent runs**, and placement 2 chained on
placement 1 came out byte-identical to the earlier one-shot five-band composition straight from C5 -- so the order
of application makes no difference and no state leaked between steps.

Gate verdicts, all three directions: [EXTRACTED]

```
gate placement1 --base C5            PASS  findings=0  agree=2007  pre_existing=522
gate placement2 --base placement1    PASS  findings=0  agree=2009  pre_existing=520
gate placement2 --base C5            PASS  findings=0  agree=2009  pre_existing=520
audit placement2                     AGREE 2009  NO-WINDOW 95  STALE-PIN 520   flips 5 -> 0
```

**All five KV flip bands are gone: flips 0.** KV stale pins 525 -> 520, and the 520 that remain are the
pin-sound-number-stale and untouched-type populations, reported PRE-EXISTING in every gate run and failed in none.

### What was NOT done, deliberately

**The plan of record was not overwritten.** `plan_row_KV-AREA-C5.json` `8357b39a47656d5b` is untouched: KV-PV-REBUILD's
in-flight binds pin that exact sha (run-item 07ece47 `bind_plan` requires an exact plan-sha match), and rewriting the
file under them would break every bind now running. The placements are receipted candidates in the lane's own
directory, chained to C5 by sha, for whoever adopts them into a kit. That is the placement a lane can make without
taking the fleet down with it; adopting one into the live plan is a COORD/ADOPT decision, not mine.

### PLAN-GATE-PRE on placement 2, full-class, as promised [EXTRACTED]

Same method as placement 1: compose dir `gatedir2` symlinking all 334 plan-of-record siblings so `pins/` and
`cores/` resolve, `OT_PRE_INPUT_STOP=0`, `--no-base-cache`. 283 s.

```
PLAN-GATE-PRE FAIL tree=. plan=.../gatedir2/plan_row_KV-AREA-C5.pinfix2_kvflips.json
               findings=1 classes=GENDRY advisories=870 base=.../plan_row_KV-AREA-C5.json
               inherited=97 gone=0

FAIL GENDRY-SKIPPED 3 changed type(s) were NOT generated, so nothing is proven for them:
     kv3_io_cor_v1, kv3_pv_v2, kv3_pv_v2n
     (a kit-RTL type needs --elab-dir with a finished bind OUT; a timeout needs $OT_PRE_GENDRY_TIMEOUT_S or a rerun)
```

Identical in shape to placement 1 and scaled to three types: **one finding, and it is the proof class saying it
could not run, not a defect in the plan.** Every other class passes; 97 inherited from the base, 0 gone. GENDRY
clears itself inside the bind that an adopter runs anyway (section below).

---

## ADOPTION PROCEDURE (COORD asked for this to be inherited, not re-derived)

I am NOT adopting. This is what adoption needs, written so the next lane does not have to work it out.

### 0. The shas, and which kind goes where

| | file sha256 | canonical sha256 |
|---|---|---|
| C5 plan of record | `8357b39a47656d5bfb01246003379ced6919405708c0294d0fd0e67a10b67850` | `96839e7504579764ca73f43015c74284a647decc8e978822353bb390b66ee30c` |
| placement 1 `pinfix1_iocorv1` | `412911c18ead9881acdafd3f80c1a239e21f3e937b12179895d2f946809c5dac` | **the same** |
| placement 2 `pinfix2_kvflips` | `e23e3ab4ec7c975dff66265482dbafc6ca6b85b19a67e563a7f8a6f32c9a5491` | **the same** |

- `type_overlay.base_plan_sha256` takes the **canonical** sha (sort_keys, compact) -- KV-PV-REBUILD finding 6. For
  C5 that is `96839e75…`, NOT the `8357b39a…` everybody quotes. **For both placements the two shas coincide**,
  because this tool writes the canonical form; quoting either is safe for them and only for them.
- `run-item 07ece47` `bind_plan` requires an **exact plan-sha match**, so each placement needs **its own strict
  bind**. Older run-items (`efa44bf`) did not check, so a bind taken on one of those may silently be against another
  plan -- do not use one.

### 1. A text diff of the placement against C5 is meaningless; use the parsed comparison

C5's file is **not** in canonical form: it is unsorted at the top level and carries a trailing newline
(53,439,825 bytes = 53,439,824 canonical + 1, and it ends `]}\n` where the sorted form ends `"}}`). The placements
are canonical and carry **no** trailing newline. So the two files differ throughout by key order and by one newline,
and only a **parsed / per-type-canonical** comparison says anything. That is how the 3-changed-types and 24-leaf
numbers above were obtained, and it is how an adopter should re-check them:

```
per-type canonical sha over all 93 types   ->  3 changed: kv3_io_cor_v1, kv3_pv_v2, kv3_pv_v2n
leaf walk of the parsed trees              ->  24 differing leaves, in exactly three fields:
      collector_local_sources[].pin_xy_um, collector_local_sources[].xy_um, clock.edge_clocks[].tap_um
```

**KNOWN FIDELITY GAP, on record:** the tool does not preserve the input's trailing newline. Re-cutting either
placement with a fixed tool would change its bytes by exactly that one byte and therefore its sha. I am NOT fixing
it now, because both placements have already been reported and ledgered under the shas above and silently moving
them would be worse than the gap. Filed as a follow-up on PR #109.

### 2. What this event does NOT touch -- which is most of the adopter's worry

**No geometry moves.** The leaf diff is three fields and nothing else: no `rect_um`, no `rects_um`, no
`outline_um`, no `hard_cores[].origin_um`, no tap table, no `max_pin_to_band_hop_um`. Consequences:

- **No counted stage-1 record's layout is invalidated**, and this event owes no "layout to be replaced" mark. The
  five bands' rects are where they were.
- **The reach / hop class is unchanged**: `max_pin_to_band_hop_um` is byte-identical on every band of every type,
  so no reach gate, count or census verdict moves.
- **The only built-artifact consequence is stage 2**: `clock.edge_clocks[fclk_in_<bus>].tap_um` moved for 5 bands in
  3 types, so a CTS run for those three types targets the corrected ring write-clock entry. At stage 1 nothing
  changes, and per owner rule 1 stage 2 never gates stage 1 anyway.

### 3. Quiescence -- what must be true before, and what breaks if it is not

**Do not replace the file at the plan-of-record path while binds are live.** KV-PV-REBUILD has **thirteen in-flight
binds pinning `8357b39a47656d5b` exactly**. Overwriting
`.../varF8/out/view/tree/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-AREA-C5.json` would make every one
of them fail its plan-sha match -- and on an older run-item, silently bind against a plan nobody chose. One of those
arms is the first to reach place today.

Required before adoption:
1. No running `bind_plan` or kit stage pinning the plan sha being replaced. Check by unit, never by pattern
   (COORD 12-07 17:35: a pattern-based dedup stopped 99 live routes).
2. Adopt **beside**, not **over**: keep C5 at its path and add the placement as its own file, then move the
   pointers (step 4). Replacing bytes in place is what the plan-file-fragmentation lesson is about, and it is also
   what breaks the pinned binds.
3. The adopting kit dir needs a live process or a queued `ot-run` client with its `--dir` in the cmdline before it
   is left alone, or the retire sweep deletes it within minutes (owner rule 16; arm A of the columns lost its
   placed db that way).

### 4. Pointers -- there is more than one, and that is the whole fragmentation hazard

A die-plan change that only edits the file the counter reads, or only the one the launcher reads, silently no-ops.
For KV these are known to disagree today:

- the **launcher**: `kit_wave.json` still points at REFLOOR for the pv types (KV-PV-REBUILD finding 2);
- the **counter**: SLOT-OUTLINES / `stage1_tally` read the C5 plan of record;
- the checked-in pointer `tools/die_plan/adopted_plans.json` is **stale for all four dies** -- its four scratch
  paths exist on no host (KV-BAND-CENSUS).

So: after moving a pointer, prove it moved with `tools/autopilot/kit_wave_live_plan.py --all` and read back the
path and sha it reports. Do not assume.

### 5. Gates to re-run, in order, and what each costs

| gate | command | cost | expected |
|---|---|---|---|
| PINWINDOW | `band_pin_refresh.py gate NEW --tree T --base OLD` | seconds | `PASS findings=0`, the pre-existing count unchanged |
| per-type proof | parsed per-type canonical sha, OLD vs NEW | ~1 min | only the intended types changed |
| PLAN-GATE-PRE | `OT_PRE_INPUT_STOP=0 plan_gate_pre.py check --tree . --plan NEW --base OLD --no-base-cache --json J` from a compose dir symlinking the plan-of-record siblings | ~5 min | `findings=1 classes=GENDRY` until the bind exists, then 0 |
| strict bind | the run-item's own `bind_plan` on the new plan sha | **40-60 min, ~320 GB** | needed per plan; also clears GENDRY via `--elab-dir` |
| **kit read-back** | diff `landing_contract.json` out of the built `stage2_kit.tar.gz` against the plan | minutes | **the only check that proves the change reached the KIT and not just the plan** |

The last row is not optional. KV-AREA-BANDS measured the kit's band rect byte-identical to the stale C5 rect on all
73 over-reach bands in the 7 records that still carry a stage2 kit -- the kit saw a moved rect and never re-checked.
A plan edit that passes every plan gate and never reaches a kit is the failure this class is full of.

### 6. Rollback

Trivial and total: the placements are additive files. Point the pointer back at
`plan_row_KV-AREA-C5.json` `8357b39a47656d5b` and nothing of C5 has been altered -- which is the reason for adopting
beside rather than over.

### 7. What adoption buys

KV flip bands 5 -> 0; stale recorded pins 525 -> 520; `kv3_io_cor_v1`'s three ft pins brought inside the outline
before the owner's 12-12 shrink to 1,278.72 um makes them an INOUTLINE finding; and `rows_kv_pvbands --types
kv3_io_cor_v1` stops being a loaded gun. It buys nothing at stage 1 today, because the class is latent -- which is
why it can wait for the thirteen to finish.
