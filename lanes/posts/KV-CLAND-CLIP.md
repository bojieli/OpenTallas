# KV-CLAND-CLIP 2026-12-16 — hardened landing band records: cause census, durable guard, record-to-seat repair

## ADOPTED 2026-12-16 (final): `plan_row_KV-AREA-C5-bandanchor-1216c.json` — 23 records, strict witness rule

Three adoptions in one day, each superseding the last on a measurement that tightened the rule. All retained, none
edited in place, none deleted — a deleted plan file breaks the receipt chain.

| | records | sha256 | status |
|---|---|---|---|
| `…-bandanchor-1216c.json` | **23** | `fc200b583b90552e…` | **current**, witness fully established for every record |
| `…-bandanchor-1216b.json` | 39 | `0107174ad13483e2…` | superseded; 14 floorplan-unverified; **never read** |
| `…-bandanchor-1216.json` | 26 | `54c7adced3f6b07f…` | **WITHDRAWN**; 7 floorplan-unverified |
| `plan_row_KV-AREA-C5.json` | — | `8357b39a47656d5b…` | original predecessor |

**An approval given before a rule existed is not a waiver of that rule** — the 26-record file was approved before the
witness rule had its third outcome, and 7 of its records do not survive it.

**The sharpest result of the day is a sha comparison.** A tiered variant of the repair is byte-identical to
`…-1216b.json`, same sha: two files with identical bytes, one safe to adopt and one not, differing only in what the
record asserts about its own provenance. **The content was never the problem; the claim was.**

## Superseded: the first adoption, `plan_row_KV-AREA-C5-bandanchor-1216.json`

COORD approved adoption on the extended gate's numbers. Written as a **NEW FILE with the predecessor retained**, never
edited in place, byte-identical on **epyc7, epyc10 and epyc13**:

| | path (in the `plan_of_record` dir) | sha256 | canonical_sha256 |
|---|---|---|---|
| **adopted** | `plan_row_KV-AREA-C5-bandanchor-1216.json` | `54c7adced3f6b07f…` | `ee6b4b11ec017273…` |
| supersedes | `plan_row_KV-AREA-C5.json` (**retained, unchanged**) | `8357b39a47656d5b…` | `96839e7504579764…` |

The supersession record, the receipt, the per-record log, the sources and both gate runs sit beside it as
`plan_row_KV-AREA-C5-bandanchor-1216.json.{SUPERSESSION.md,receipt.json,anchor.log,sources.json,gate-before.txt,gate-after.txt}`,
so the next reader finds the evidence without leaving the directory. **`kit_wave.json` is NOT repointed** — a separate
decision COORD has explicitly not made.

## The acceptance evidence now covers the whole fix: PR #92's EXTENDED gate, both copies, four tiers

COORD ruled the candidate **not adopted — not refused, not yet verified**, because the figure certifying it came from a
gate that reads `bands[]` alone and so **could not see half of what the candidate changes**. KV-AREA-BANDS has extended
PR #92 to read both copies, and this is that gate run unmodified on both plans:

| tier | before | after | delta |
|---|---|---|---|
| examined | 418 | 418 | 0 |
| **anchor** | 69 | **43** | **-26** |
| **copy** | 201 | **175** | **-26** |
| **split** | 202 | **176** | **-26** |
| unreadable | 0 | 0 | 0 |

Every tier moves by exactly the 26 records repaired and none moves the wrong way. **No finding carries the gate's
`CLAIMED` tag in either plan** (`grep -ci claim` returns 0 on both), i.e. no record that claims repair is still in a
finding tier: all 26 took. The tiers **overlap by construction** -- on C5, 60 bands are in all three at once -- so they
are separate counts and must not be added.

**A `CLAIMED` count of 0 is not the check failing to look.** The gate's own suite plants repair provenance on a
still-drifted record and asserts the marker fires, so 0 on this candidate means *no repair failed to take*, not that the
marker is inert. Worth stating, because a zero from a check that cannot fire is exactly the shape of defect this lane
spent the day clearing — and because a repair verified by a marker the repair itself could disarm would be the same trap
one level up.

The pair of numbers is with COORD for the adoption ruling. **Nothing is adopted and no plan of record has been edited.**

## A LIVE WEDGE NOBODY HAD HIT, and it is not a side effect of this repair

`col_occupancy.REGISTRY` raises `UnmodelledKey` on any coordinate-bearing band key it does not know, and
`halo_repaired_from_um` and `repaired_from_um` **were never registered**. They sit on **19** and **24** bands of the
counted KV plan of record, so **that check would refuse the plan of record today**. Registered now, along with
`band_anchored_from_um`, in `col_occupancy.py` and in `die_frame_stretch.RECT_KEYS` (a stretched type was leaving them in
the old frame beside a moved `rect_um`). Review it on its own terms, not as part of the feature.

## READ THIS FIRST, it is the result that matters to other lanes

**`halo_repair` and the `resize` string record the LAST TOUCHER, not the mover.** `repair_halo_bands` overwrites the single
`resize` key, so the 12 `kv3_hg` records it moved by **0–3.88 um** all read *"clipped clear of the macro placement halo"*,
while the **863–1026 um** displacement was already present in the rect it received. Two lanes and COORD built the whole
causal story of this defect on a field that records who touched a record last. **Any lane reasoning from a history string
has the same exposure.**

Corollary that killed the cheapest repair before anyone tried it: **no value in any record's own history satisfies the
anchor test.** `resized_from_um` abuts its macro at gap 0 but is 250–252 um off in size, so these bands were never the same
size as their macro and "restore the pre-clip rect" was never available. The writer had to synthesize from the macro record.

## Plan-file provenance, stated before anything was edited

| role | file | sha256 | hosts |
|---|---|---|---|
| **COUNTED** plan of record (measured and repaired here) | `/srv/opentallas-scratch2/claude/KV-AREA/hgiland/c5land/varF8/out/view/tree/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-AREA-C5.json` | `8357b39a47656d5bfb01246003379ced6919405708c0294d0fd0e67a10b67850` (re-hashed by this lane on epyc7) | epyc7, epyc10, epyc13; **absent** on epyc8, epyc14, intel2, intel3 |
| **LIVE LAUNCH** plan (`kit_wave`, untouched) | `plan_row_REFLOOR-KV.json` | `5974a7f6a57773dd911f1169c9432520e3086d03ce51831f7c45f1ce25f75971` | epyc10 |

COORD's 12-16 no-repoint ruling stands: `kit_wave.json` was not touched. **No plan of record was edited in place** — the
repair output is a candidate file in this lane's scratch, which also keeps PR #87's adopted-plans sha gate intact.

Tool snapshot used for the repair run: this lane's two edited modules in `epyc7:~/kvclandclip-1216/overlay/`
(`clock_landing_plan.py` md5 `930962c6…` superseded, see the receipt for the final run) over the C5 view tree's own rt
snapshot `…/varF8/out/view/tree/tools/die_plan` for every other module. `OT_TOOLSTALE_RT` was unset. **No running job picks
this up**: the repo edit is PR #116 and reaches a job only when its snapshot is refreshed.

## The census: all 69 explained (EXTRACTED)

418 hardened landing bands examined, 0 unreadable, **69 DRIFTED**, 349 SOUND — reproducing PR #92's numbers exactly with an
independent tool, which is what makes the census trustworthy. Cause, from the `*_from_um` keys the records actually carry:

| key | writer | bands with it | of those, drifted |
|---|---|---|---|
| `repaired_from_um` | `clock_landing_plan.repair_offmargin_bands` | 24 | **24 (all)** |
| `halo_repaired_from_um` | `clock_landing_plan.repair_halo_bands` | 19 | **19 (all)** |
| `resized_from_um` | `clock_landing_plan.resize_undersized_bands` | 388 | 39 |
| `resited_from_um` | `cland_band_fit.run` | 6 | **0 — all sound** |

**PROVEN** and **weak** are kept apart deliberately:

- **PROVEN — `repair_offmargin_bands`**: its key is on 24 bands, all 24 drifted, and for **21** of them the pre-repair rect
  *would* satisfy the anchor test. That pass moved 21 correctly anchored records off their own ring child. 15 of the 21 are
  KV-DISPATCH's `kv3_hgi*`, where it is the sole recorded toucher of all 15.
- **WEAK — `resize_undersized_bands`**: `resized_from_um` sits on 388 of 418 bands and broke only 39. For the 27 records
  where it is the only key it is the only candidate, but this is not proof of the same kind.
- **MY OWN DEAD LEAD, reported rather than dropped — `cland_band_fit.run`**: I suspected it first. All 6 records it touched
  are **sound**; it caused none of the 69. It is guarded anyway, because after the exact-form repair an anchored band's
  macro-free area is ~0, which is precisely its re-site trigger: **this fix creates the condition that would trip it.**

By family: `kv3_hg` 13 (12 resize-then-clip, 1 offmargin), `kv3_hgi` 15 (all offmargin, all 15 with a sound pre-repair
value), `kv3_hub` 25 (24 resize, 1 clip), `kv3_pv` 16 (7 offmargin with 5 sound-before, 5 clip-reseat, 3 resize, 1 both).
Shape of the damage: 11 of the 69 are right-placed but wrong-sized, 3 are right-sized but displaced, 55 are both; **0 are
multi-rect**, which keeps the writer simple. Convention split among the 349 sound: 269 exact-form, 80 abutting.

## There is no sound-record generator, and that inverts the repair

`hard_ring_seat.py:439` (`bands[bus]["hard_core"] = inst`) is the **only** place a band record ever gets its `hard_core`
field anywhere in `tools/`, and that code seats the **macro to the band** — `seat()` takes "least shift from the band centre
on the lattice" and leaves `rect_um` untouched. The 0.528–0.552 um abutment of the sound records is **emergent from the
lattice, not an encoded convention**. Found by KV-AREA-BANDS, independently confirmed here by reading the source.

Consequence, and it is the constraint that shaped everything: the repair is **record-to-seat only**. `_seat_pass` also
appends a name-keyed `clock.taps` row via `core_tap_row`, which is the `FAIL TAPREBIND` that cost KV-PV-REBUILD a gate
cycle. **The band moves to the macro, never the reverse.**

## What was built — PR #116, `claude/kv-cland-clip-1216`, commit `8a21e78460e51fcb`. NOT merged, and I will not merge it.

`hard_core` appeared in **exactly two guards** in all of `clock_landing_plan.py` before this change, and only
`rehome_far_bands` skipped hardened bands — **four of five movers were unguarded**.

- **`hard_ring_band(b, t, bus)`** recognises **both** forms of hardening: the band naming its child, and the type merely
  carrying `cl_<bus>` with no flag on the band. **Only 12 of the 28 records repaired here name their child**, so a
  `hard_core`-only guard would have missed 16 of them. This was caught by the first real run, not by inspection.
- `resize_undersized_bands`, `repair_offmargin_bands`, `repair_halo_bands`, `fill_failed_bands` and `cland_band_fit.run`
  now skip such a band and **report the skip**. `grow_bands_to_need`, whose bands the caller names, refuses loudly.
- **`anchor_hard_bands()`** writes `rect_um` = the macro's own placed box (`origin + track_offset + outline`, outline
  swapped for a rotated orient). The **exact** form, per COORD's ruling: the only one derivable with **no side choice**, so
  no coordinate is hand-computed.
- Registered the band-history rects nothing had registered: `halo_repaired_from_um` and `repaired_from_um` are on 19 and 24
  bands of C5, so `col_occupancy`'s `UnmodelledKey` **would refuse that plan today**, and a die-frame stretch left them in
  the old frame beside a moved `rect_um`.

It **refuses rather than guesses**: no unique ring child; unreadable or zero-area records; `rects_um`; a recorded
`max_pin_to_band_hop_um` that cannot be recomputed; or as-built sources that do not corroborate the plan row. **Where** the
macro is comes from `macro_place.tcl` or the counted DEF, **how big** it is from `kit_plan.json` or the signed master's own
LEF `SIZE` — separate files, neither of them the plan, checked separately, because the case this guards against is an
authoritative size beside an origin 173 um wrong.

## Both copies, measured apart from the population that was already broken

`secondcopy.py` (read-only, **not** a gate — PR #92 is the gate) compares `bands[<bus>]` with
`collector_local_sources[<bus>].band` for every hardened band, with this lane's 26 records labelled:

| group | | copies agree | primary anchored | second anchored | **both anchored** |
|---|---|---|---|---|---|
| the 26 repaired here | before | 0 | 0 | 0 | **0** |
| | after | **26** | **26** | **26** | **26** |
| the other 392 | before | 216 | 349 | 217 | 212 |
| | after | 216 | 349 | 217 | 212 |

The other 392 are **unchanged in every column**; hop agreement moves by exactly +26 (215 agree / 203 differ -> 241 / 177).

**TWO PRE-EXISTING FINDINGS, neither of them this lane's.** 176 of the 392 already have their two copies disagreeing (with
my 26 that is KV-AREA-BANDS' 202). And **137 of the 392 have a SOUND primary with a DRIFTED second copy** — they pass
ADV-BAND-SEAT-ANCHOR today and would pass it forever, because a `bands[]`-only checker cannot see them. 349 of the 392
have a sound primary but only 212 have both sound. Handed to KV-AREA-BANDS for the extended gate.

## The record has a SECOND COPY, and both move together

KV-AREA-BANDS' review of PR #116 found this and it was blocking: every hardened band also carries
`collector_local_sources[<bus>].band`, a **second copy with its own `rect_um` and `max_pin_to_band_hop_um`**. Measured on
C5: **418 of 418** hardened bands have one and **202 already disagree** with the primary. Writing `bands[bus]` alone would
have recreated this very defect one level down — and **ADV-BAND-SEAT-ANCHOR cannot see it**, because it reads `bands[]`
alone, so "verified against the gate" would have been true and would not have covered the fix. `anchor_hard_bands` now
writes both copies with the same rect and the same recomputed hop, keeps the secondary's old rect in its own
`band_anchored_from_um`, refuses a multi-rect secondary rather than leaving it behind, and does **not** touch `pin_xy_um`
or `xy_um` — the pin did not move. All 26 repaired records moved both copies. KV-AREA-BANDS is extending #92 to compare
both copies so the acceptance evidence covers it.

## The repair run, and its refusals

Authorised scope: **all 69** — KV-AREA's 13 `kv3_hg`, KV-DISPATCH's 15 `kv3_hgi` **and 25 `kv3_hub`** (COORD approved the
`kv3_hub` 25 on the same absent-owner terms, having noted that "same shape is not same disposition" and that asking was
right), and KV-PV's 16 — **KV-PV consented explicitly**, and told me *not* to drop `kv3_pv_v4n i_vport_E_N_vo_d1` on their account:
P9 fixed it in `plan_row_KV-AREA-C5.pvreach.json` (sha `9bb59217cfba3137`), a lane plan, **not** in `8357b39a4765…`, where
the record is still broken. The day's recurring lesson, quoted with the file it was measured on. **KV-DISPATCH's 25
`kv3_hub` records are still untouched** and need COORD's disposition (same absent owner as the `kv3_hgi` 15).

| | examined | not anchored | unreadable |
|---|---|---|---|
| C5 before (PR #92's gate, unmodified) | 418 | 69 | 0 |
| C5 after | 418 | **43** | 0 |

**69 in scope, 26 re-anchored (all 26 with the second copy moved), 43 REFUSED, 0 sound bands touched.** Receipt:
`plan_in` `8357b39a47656d5b…`, `sources` `b79b20d302597538…`, `out` `54c7adced3f6b07f…`. Widening the scope from 44 to 69
left the output **byte-identical**: every one of the `kv3_hub` 25 is refused for want of an as-built placed point, so
nothing was guessed to fill the gap.

The 43 refusals, and the third one is a **finding about the plan, not a gap in the evidence**:

| n | reason |
|---|---|
| 41 | no as-built placed point on this host — the KV-PV 16 and the `kv3_hub` 25; no counted DEF extract and no `macro_place.tcl` found on epyc7/8/10/13 |
| 1 | `kv3_hg_v1__r889141819`: **no counted database exists for this type** (stage1=no, no `odb_sha256`, no archived record) — a missing *build*, not a missing file |
| 1 | `kv3_hgi_v5 i_ectl_Q_N_tN`: **the plan's placed point disagrees with its own counted DEF by 51.840 um** |

That last one is what `_corroborate` exists for. KV-AREA-BANDS ran the placed half of the same test over all 121 hardened
cores of the 21 counted records: 118 agree, 0 lack a source, and **3 disagree, all in `kv3_hgi_v5`** — `i_ectl_Q_N_tN`
51.840 um, `ft17_i` 8.640 um, `ft23_i` 16.896 um, all whole multiples of the 1.08 um grid, so displacements and not
rounding. **The plan says the macro is where the counted database does not place it**, which is a worse class than band
drift: anchoring such a record to `origin_um` would record a position the silicon does not have. Only `i_ectl_Q_N_tN` is a
drifted band, so only it is in my set, and it stays refused. **`kv3_hgi_v5` needs its own look before any repair.**

One place where the evidence beat the advice, flagged rather than left quiet: KV-AREA-BANDS expected `kv3_hg_v3` to have no
as-built placed point anywhere, but it has a `macro_place.tcl` at
`/srv/opentallas-scratch2/claude/KV-HG-REBUILD/sibF8tp1/kv3_hg_v3/work/gen/kv3_hg_v3/macro_place.tcl` whose `-location`
agrees with the plan row inside 0.5 um. Its two records were therefore corroborated against an **uncounted build's kit** —
not the plan row alone, but not the counted database either. Each repaired record names its two sources in
`band_anchor_sources`, so a reader can tell which; I have asked that lane to rule on whether that is strong enough.

**COORD adopted the rule here**: report, do not refuse, because *the stale hop described a box no database contains, so
refusing would keep the lie*, and **the far corner of a macro is not a wire** — the next reader will otherwise take the
figure for a routing failure. A true 407.4 um hop is a fact; a false 113.6 um is a fabrication.
**9 of the 26 repaired records now carry a TRUE pin-to-band hop over the 402.84 um planning reach** (e.g. `kv3_hg_v3
i_astk_Q__…_u_ctl_qo` 113.6 -> 407.4 um, `kv3_hgi_v3 i_ectl_Q_N_tN` 179.0 -> 428.7 um). Reported with
`hop_over_reach_um`, **not refused**: the stale value described a box no database contains, so refusing would keep the lie,
and the far corner of a macro is not a wire. Those rows belong to the over-reach class (KV-AREA-BANDS' 57 long legs).

**The 41, answered**: of the 14 KV-PV and `kv3_hub` types behind them, only **8 have a counted record** in the live
tally (`kv3_hub_Ei/Eo/Wo`, `kv3_pv_v12e/v2/v2e/v2n/v5ne`); the other **6 have `stage1=no`, no record and no
`odb_sha256`, so no counted database exists to extract** — `kv3_pv_v2ne`, `v3`, `v4n`, `v5e`, `v6`, `v6ne`. Those six
stay drifted until someone builds them, which is stated rather than papered over (`PV-HUB-TALLY.tsv`).

**What would close the other 33**: a DEF extract of `u_bound.u_cland_<bus>`'s PLACED point for the KV-PV types, in the
form at `intel2:~/coord/lanes/evidence/kvareabands-1216/asbuilt-cland/`, for the KV-PV and `kv3_hub` types. Feed it to
`build_sources.py` and re-run; no code changes.

## Verification (CI does NOT run tools/die_plan, so CI green is evidence of nothing here — these are measured local runs)

- new suite `test_clock_landing_hard_band_anchor.py`: **46 passed**
- every test importing `clock_landing_plan` or `cland_band_fit` (32 files) plus the two registries: **380 passed, 1
  skipped**
- **mutation test: 29 guard assertions broken one at a time in the SOURCE, 29/29 went red**; baseline **46 passed**,
  restored **46 passed**. A 30th candidate — a post-write `band_is_anchored()` assertion — **survived every mutation**
  because it cannot fail by construction, so it was **removed** rather than left looking like a safety net.

Two existing `HaloClear` fixtures named their `cl_` child after the band under test, which now means that band is hardened
and the clip must leave it alone; the child is renamed to a bus with no band so they still exercise "a `cl_*` child is not
a halo obstacle". That is a deliberate behaviour change, called out in the PR.

## Nothing counted is at risk

All 69 are **sound in the netlist trace** — the macro the database contains is in the right place. This is plan-record
correctness, not a count emergency.

## Evidence

`intel2:~/coord/lanes/evidence/kvclandclip-1216/`

| file | what |
|---|---|
| `HARDENED-BAND-CAUSE-1216.tsv` | all 418 records: band size, macro size, gap, size delta, every history key, which pass writes it, whether any historical value satisfies the test |
| `HISTORY-KEYS-1216.tsv` | the per-key cross-tab above |
| `census56.py` | its generator; re-run on any plan |
| `ANCHOR-1216.log` | the repair run, one `OT_BAND_ANCHOR` row per record with both sizes and the verdict |
| `GATE-BEFORE.txt` / `GATE-AFTER.txt` | PR #92's gate over the plan, before and after |
| `SOURCES-1216.json` | the as-built corroboration actually used, every entry naming its two files |
| `plan_row_KV-AREA-C5.anchored.json.receipt.json` | the receipt binding plan_in / sources / out |
| `SECONDCOPY-BEFORE.tsv` / `-AFTER.tsv` | both copies per hardened band, this lane's 26 labelled apart from the other 392 |
| `secondcopy.py` | its generator (read-only, not a gate) |
| `MUTATION-1216.txt` | the 29-mutant run |
| `build_sources.py`, `def_origins.py`, `probe_sources.py`, `gate.py`, `run_repair.sh`, `mutate.py` | the tooling |

Candidate plan (NOT installed): `epyc7:~/kvclandclip-1216/plan_row_KV-AREA-C5.anchored.json`, sha256
`54c7adced3f6b07f94bf5bdeeb1f42b9c3498ce24991175c809b224592d5bc3a`.

## THE MOST VALUABLE UNOWNED CHECK ON THIS DIE, and both measuring lanes say so

Nothing compares a **plan row to silicon**. ADV-BAND-SEAT-ANCHOR compares a band to its plan row; `_corroborate` compares
a plan row to an as-built witness but only for cores whose band happens to be drifted. So a hard core whose `origin_um`
disagrees with the counted DEF is invisible unless its band is also broken: `kv3_hgi_v5`'s `ft17_i` and `ft23_i` are
**sound bands whose `hard_cores` row disagrees with the counted DEF** by 8.640 and 16.896 um, and nothing in the fleet
would have reported them.

The check is cheap and general: for every `hard_cores` row with a placed witness, compare `origin_um + track_offset_um`
against the counted DEF's PLACED point at 0.5 um. KV-AREA-BANDS has already run exactly that over 121 cores in 21 records
(`corroborate_hgi.py` in its evidence dir) and found the `kv3_hgi_v5` three, so the method is proven. It wants to be a
**gate over every type with a counted record**, not a side effect of a band repair. Neither of us is claiming it
mid-flight -- this lane's repair and that lane's over-reach work are both live -- and both of us are telling COORD it is
the highest-value unowned item we know of.

## Open, and addressed to their owners

- **KV-DISPATCH** has no reachable agent. Its 15 `kv3_hgi` and 25 `kv3_hub` records are in scope under COORD's
  absent-owner condition, with KV-AREA-BANDS reviewing in place of the owner; all 25 `kv3_hub` ones are refused for want
  of as-built evidence, so none of them was repaired on a guess.
- **KV-PV** (`a6657b6506353f109`) consented to all 16 and declined to own the `cland_band_fit` guard, measuring that the
  condition my fix would create **already exists**: 284 of KV's 289 short bands are covered only by their own `cl_<band>`
  ring child, foreign cover 0.0. So the guard is needed regardless of this repair, and it stays in #116. Their 16 are in
  the refusal set only for want of an as-built placed point.
- **No process was started or stopped by pattern; nothing was paused.** No plan of record was edited; no `kit_wave` edit.
