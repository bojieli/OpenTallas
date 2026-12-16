# CONGCLASS-FALSEZERO (Opus lane, opened 2026-12-16)

## 2026-12-16 CONGCLASS-FALSEZERO opening report: root cause, fleet census, decision cost, PR #118

All numbers EXTRACTED unless marked ESTIMATE. Read-only on every other lane's tree, job and ledger row. **No builds launched.** No process stopped or restarted.

### (1) THE BUG, in code

`physical/common_flow/failfast_rules.py`, `cong_classify()`:

```python
total = int(f.get("total") or 0)        # a total that was NEVER READ arrives as a MEASURED ZERO
...
if total < CONG_LOW_TOTAL:
    ...
    return done("NOT-CONGESTED", note="no overflow at or above 1000 and no mass DRC")
```

`f["total"]` comes from `cong_features()`: `decision.get("overflow")`, else the last `Total` row of the GRT log. `f["hv"]` comes from a **different file** — the kit's `congestion-N.rpt`, read unconditionally — and goes straight into the `evidence` string. So the two can disagree on one object and nothing checks.

Reproduced on `origin/main` code with features carrying no total and `hv {H 70187, V 69810}`:

```
class NOT-CONGESTED   fix none   total 0   evidence "H 70187 V 69810"
report_capped None    shares None
```

Nothing in that record says the classifier never read a total.

Exhibit, `epyc7:/srv/opentallas-scratch2/claude/PLACE-S81-SVC/dsdv_kv512_revive/gen/dsdv_slice_kv512_C__t1/NEXT_ITERATION.json`:

```json
{"rule": "ITER_OVERFLOW", "overflow": 139997, "cong_class": "NOT-CONGESTED", "fix": "none",
 "iteration": 10, "log": "congestion-10.rpt",
 "cong": {"total": 0, "evidence": "H 70187 V 69810",
          "note": "no overflow at or above 1000 and no mass DRC"}}
```

70187 + 69810 = 139997 = the record's own `overflow`. METRIC: those H/V figures are the **congestion report per-gcell sum**; `overflow` here is the **stop decision** figure; they coincide because the stop was taken from that report. Both directions are AT the 10,000-records-per-direction cap (verified: `records {'H': 10000, 'V': 10000}`), so 139997 is a **LOWER BOUND**.

**PREMISE CORRECTIONS, with evidence** — three of the briefing's premises are wrong:

1. **This is not an undiscovered root cause.** Lane GRT-NOTCONGESTED found the clock-only `Total 0 / 0 / 0` overwrite on **2026-12-13** (`lanes/posts/GRT-NOTCONGESTED.md` line 2) and the read path was fixed in `7b1ac74ebf7` on **12-08** (an iteration stop no longer reads the final table). `cong_stale()` / `cong_record_stale()` / `cong_stale_line()` and `tools/autopilot/reclass_next_iteration.py` landed **12-16** as the reader-side and repair-side remedies. I did not re-derive any of it. What was still missing is what PR #118 adds.
2. **`dsdv_slice_c1x_C__t3` does not exist.** Per S81-OVFSTOP-10, the unit with hot spot (387,1075)-(430,1118) is `svc_hi_dsdv_svc_rs__t3`; `dsdv_slice_c1x_C__t3` is a different, live unit (container `dpkit-dsdv_slice_c1x_C__t3-1895025`, epyc13, listed RUNNING-IN-GRT in `BLOCKERS.tsv`). The 6.3% figure belongs to `svc_hi_dsdv_svc_rs__t3`, is a share of an **H-truncated** report (10000 H records), and must not be quoted as exact.
3. **The report cap is 10,000 PER DIRECTION, and the code tested only the combined 20,000.** `svc_hi_dsdv_svc_rs__t3` `congestion-10.rpt`: H 10000 records / V 3003 = 13003 combined. `REPORT_MARKER_CAP = 20000` therefore reported that truncated report as **complete**, and every share computed from it was published as a share rather than a lower bound. A second, independent defect, fixed in the same PR.

### (2) BLAST RADIUS — census, not sample

Script `cc_census.py` deployed to all 8 build hosts, sha256 `96e89956868fce32d5198a3324aae89b77532bf37212bb2ba033fc3b55ae721f` verified identical on each after transfer. **SIZE EXAMINED PER HOST** (a zero here is a failed scan, not a clean host):

| host | kit dirs with `config.mk` | `NEXT_ITERATION.json` | congestion reports | roots walked |
|---|---|---|---|---|
| epyc7 | 26774 | 172 | 2231 | 7 |
| epyc8 | 133593 | 72 | 6152 | 6 |
| epyc9 | 24607 | 122 | 2323 | 9 |
| epyc13 | 71311 | 100 | 3797 | 7 |
| epyc14 | 11416 | 104 | 1794 | 6 |
| intel2 | 19382 | 35 | 1782 | 6 |
| intel3 | 6268 | 42 | 676 | 5 |
| **epyc10** | **still running** | — | — | — |

My first scan returned **0** records on every host, which I treated as a failed scan: kits live under `/srv/opentallas-scratch2/claude`, and `-xdev`/`maxdepth` from `/srv` stopped at the mount. Two further traps found and corrected:

- `/srv/opentallas-scratch/claude` is a **symlink** to `/srv/opentallas-scratch2/claude` (same inode, verified on epyc7), so walking both roots double-counted every kit — 575 raw rows collapse to 305 distinct.
- 22 of those are **pytest / merge-queue temp dirs** (`popen-gw*`, `mq-gate`, `test_*0/`), 18 of them false-zero shaped, with fixture unit names `kv3_pv_v9` and `t`. Excluded and reported separately. This corroborates S81-OVFSTOP-10's warning that `ot_s81sl_leaf__t29`'s published ledger overflow 17089 came from a pytest temp dir.

**283 distinct real fleet kit records (7 of 8 hosts). 75 of them (26.5%) carry `cong_class: NOT-CONGESTED` or `fix: none` while their own evidence field or their kit's `congestion-N.rpt` shows overflow >= 1000.** 70 recorded `cong.total: 0`; 5 recorded `UNLOCATED`/`none`.

By die, inferred from the unit name: **S81 74 rows / 23 distinct units; KV 1 row / 1 unit** (`kv3_pc_v1__cl7f648944__r8f64f1de3`). None on HEAD or QC. 24 distinct unit types in all.

The fixed classifier would refuse to class **93 of the 283** (a superset: 21 on guard 1, no total at all; 72 on guard 2, total < 1000 against their own report — 70 `NOT-CONGESTED`/`none` plus **2 `LOCAL-DENSITY`/`spread-rows`**, which prescribed a *wrong* fix rather than no fix). 190 are unchanged, and **0 records have a genuinely low total beside a low report**, so nothing on the fleet is wrongly flipped.

Report truncation among the 75: H at cap 30, V at cap 22, both 22, **exactly one direction 8** (the 8 the old combined-count test missed), no report found 44.

Hub ledger, `~/coord/lanes/NEXT-ITERATION.tsv`: **29 of 106 data rows (27.4%) carry `NOT-CONGESTED` / `none` beside their own `overflow` column reading 1136–55007** (sum 522,400; 24 distinct units, all 12-07/12-08, owner column KIT-WAVE-3).

**LEDGER DEFECTS FOR COORD — reported, not edited (rows belong to other lanes):**
1. `NEXT-ITERATION.tsv` header declares **9 columns** but these rows carry **11 fields**: `cong_class` and `fix` were appended without updating the header. `tools/autopilot/record_next_iteration` writes an 11-column header, so this file predates it and every column-indexed reader of it is off by two on those rows.
2. The 29 false rows above.
3. `ot_s81sl_leaf__t29`'s ledger overflow 17089 is a pytest temp-dir number; the kit figure is 56583 (S81-OVFSTOP-10, corroborated by my fixture census).

### (3) DECISIONS TAKEN ON THE FALSE ROWS — the real cost

**No cancellation was decided on a false row.** I checked all four cancel ledgers by unit name: `CANCEL-DESIGN-FAIL.tsv` (5 of 413 rows name an affected unit), `CANCEL-GRT-FLAT.tsv` (12 of 137), `CANCEL-UNSIGNABLE-1120.tsv` (8 of 203), `CANCEL-QC-SC-1125.tsv` (0 of 8). Every one of those cancellations cites the **real** figure — `"GRT-LABEL DESIGN-FAIL: overflow 30355 at round 10 > 1000"`, `"design:grt_flat_overflow"`, or a setup WNS — never the class or `fix:none`. Those cancellations were correct. I will not inflate this number.

**The cost is misdirected work, and it is documented verbatim.** `lanes/posts/S81-SVC-PUSH-B.md`, 12-14, on `svc_lo_dsdv_svc_rs__t4`:

> "NEXT_ITERATION.json: rule ITER_OVERFLOW, overflow 39413, cong_class NOT-CONGESTED, fix:none, evidence H 25173/V 14240 (balanced, no single >=1000 region) — **density is explicitly ruled out by the tool's own classifier.** ... config.mk PLACE_DENSITY was still 0.5 (untried) but **the class says a density arm would not address this**. ... grew DIE_AREA/CORE_AREA by ~5%"

and on `svc_hi_dsdv_svc_rs__t6`:

> "same NOT-CONGESTED/fix:none class as t4 ... **confirms another density cut would not help.** Fix: grew DIE_AREA/CORE_AREA ~5%"

Note the second misreading layered on the first: the classifier's note *"no overflow at or above 1000"* (a statement about a **total** it never read) was read as *"balanced, no single >=1000 region"* — a statement about **space**.

What those two units actually are, re-measured by GRT-NOTCONGESTED with current rules: `rs__t6` **OVER-MACRO (also CHANNEL), macro 70% / channel 28%** over `ot_s81c_attn_hcore`, needing the 26 um west strip taken to >= 90 um and the 34.6 um stack gaps widened; `svc_lo rs__t4` **OVER-MACRO, macro 74% / channel 26%**, needing the 41 um x gap at x 822.7-864 widened. A uniform ~5% isotropic die growth targets neither.

**Build time spent on arms chosen by a false row (EXTRACTED, 4 DIED events, all rc=21):**

| kit | host | DIED | seconds |
|---|---|---|---|
| `dens_t6_wide/gen/svc_hi_dsdv_svc_rs__t6` | mighty-parakeet | 12-15 03:09 | 14885 |
| `dens_t6_wide/gen/svc_hi_dsdv_svc_rs__t6` | mighty-parakeet | 12-15 09:17 | 21911 |
| `CT_LOT4_WIDE/gen/svc_lo_dsdv_svc_rs__t4` | loved-redfish | 12-14 23:19 | 18222 |
| `CT_LOT4_WIDE/gen/svc_lo_dsdv_svc_rs__t4` | loved-redfish | 12-15 16:45 | 48716 |

**103,734 s = 28.8 host-hours**, plus an untried density arm explicitly ruled out on `svc_lo rs__t4` on the classifier's word.

**Units deprioritised on the false class**, `lanes/posts/S81-SVC-DSDV-LANE.md` 12-14 17:23 PST, verbatim: physical attempts went to two `LOCAL-DENSITY/fix:spread-rows` units *"(the well-defined, already-proven lever in this lane, **unlike rs__t6/rs__t4/svc_lo rs__t4/t7 which are NOT-CONGESTED/fix:none** and need a channel/floorplan lever instead)"*. Four units named and passed over in that cycle; the same post's earlier entry reads *"the other 10 are unchanged/idle. I am not launching new arms on the other 10 in this post"*. The false class had already propagated through the lane's 12-12 post before that.

One correction against the false class itself: `svc_lo_dsdv_svc_rs__t7`'s row is stale for an unrelated reason — it **never reached GRT** (`cell_check 730057 > 400000` cap), per GRT-NOTCONGESTED. So of the four named, three were deprioritised on a genuinely false congestion row.

### (4) FIX — PR #118

https://github.com/bojieli/OpenTallas/pull/118 — branch `claude/cong-class-unknown-not-notcongested-1216`, 3 files, +169 / -8.

1. New class **`UNMEASURED` / fix `measure`** replaces `NOT-CONGESTED` when (a) no overflow total was read at all, or (b) the total read contradicts this same record's own congestion report. Not `UNLOCATED`, which is the opposite case. No `gen_env`, so the wave launches nothing off it; `plan_row` names `reclass_next_iteration.py`.
2. **Every record now reports the SIZE of what was examined**, on every path and for every class: `out["measured"]` with `total_read`, `total_source`, `report_markers`, `report_markers_hv`, `report_capped`, `report_capped_hv`, `report_overflow_pergcell`, `congested_bins`, `layer_rows`, `die_known`, `macros_read`, plus an `examined: ...` sentence in the `evidence` string so a reader of the stop line sees it too.
3. `REPORT_DIR_MARKER_CAP = 10000` beside `REPORT_MARKER_CAP`, and `cong_markers()` now returns per-direction marker counts, so a one-direction truncation is flagged and its figures are labelled LOWER BOUND.
4. `cong_stale()` exempts `UNMEASURED` — without it the 12-16 reader guard calls the honest refusal a stale kit copy (found by mutation test; `kit_wave.cong_fix_env` returned `STALE-CLASSIFIER`).

**Evidence.** Tests fail on `origin/main` and pass on head, proven by reverting **only** `failfast_rules.py`: 6 FAILED / exit 1 on main source, exit 0 on head. The 7th new test passes on both by design — it is the no-regression guard that `NOT-CONGESTED`, `LOCAL-DENSITY` and `FLOW-SETTING` survive.

**Mutation test: 14 guard assertions broken in the source, 14 RED, 0 GREEN**, verdicts from the pytest **exit code** — my first harness read printed text and reported 0/13 red, because this pytest prints no summary line on success. The first real round found **2 genuinely untested guards**, both fixed in the tests, not the harness: guard 1 was only reached through guard 2's fixture (now also asserted with no report at all, the commonest fleet shape), and the truncation test built its fixture from the constant it was testing (the literal `10000` is now pinned with its measured provenance).

Full related-suite run: **189 passed, 2 skipped, exit 0** across 15 suites in `tools/autopilot` and `tools/die_plan`. **CI does NOT run `tools/die_plan`, `tools/fleet` or `tools/autopilot`, so these local counts are the only evidence that will exist.** Non-emptiness verified in the PUSHED branch via `git archive origin/<branch> | tar -xO`: `failfast_rules.py` 91134 bytes with all five markers present, `test_cong_class.py` 26293 bytes / 30 tests.

One fixture corrected: `test_cong_macros_unknown.py::test_macros_unknown_does_not_touch_classes_that_never_read_macros` rewrote its kit's GRT log to `Total ... 500` but left the fixture's 50,000-overflow `congestion.rpt` in place — it asserted a total of 500 beside a report of 50,000, exactly what guard 2 refuses. The report is emptied too; the test's own intent is unchanged.

**I will NOT merge this PR.**

### Open / next

- epyc10's census is still running; I will append its inventory and row count when it lands. Current numbers are 7 of 8 hosts.
- Re-classifying the 93 affected kit records with `reclass_next_iteration.py` and fixing their physical causes stays with the owning lanes — I am not touching their trees.

## 2026-12-16 CONGCLASS-FALSEZERO follow-up: epyc10 landed, counted/open/dead split, two issues filed

### (c) epyc10 census: it does NOT move the headline

epyc10 finished: 152630 kit dirs with `config.mk`, **348** `NEXT_ITERATION.json`, 6632 congestion reports, 14 `NEXT_ITERATION.reclass.json` (the only host with any). **258 of its 346 raw records are `popen-gw` pytest parallel-test temp dirs** — epyc10 is the merge-queue host — leaving 45 real kit records, 10 of them false.

**ALL 8 HOSTS, final:**

| host | kit dirs with `config.mk` | `NEXT_ITERATION.json` | congestion reports | records after dedup | false rows |
|---|---|---|---|---|---|
| epyc7 | 26774 | 172 | 2231 | 85 | 18 |
| epyc8 | 133593 | 72 | 6152 | 36 | 9 |
| epyc9 | 24607 | 122 | 2323 | 61 | 23 |
| epyc10 | 152630 | 348 | 6632 | 45 | 10 |
| epyc13 | 71311 | 100 | 3797 | 50 | 26 |
| epyc14 | 11416 | 104 | 1794 | 52 | 3 |
| intel2 | 19382 | 35 | 1782 | 14 | 4 |
| intel3 | 6268 | 42 | 676 | 21 | 1 |
| **total** | **445981** | **995** | **25387** | **364** | **94** |

993 raw rows -> 515 after resolving the symlinked root -> **364 real fleet kit records** after excluding 151 pytest/merge-queue fixture dirs (82 of those are false-zero shaped and are reported separately, NOT counted).

**94 of 364 = 25.8%**, against 26.5% on 7 hosts. **The headline does not move**: 88 recorded `NOT-CONGESTED`/`none` (all with `cong.total: 0`), 6 recorded `UNLOCATED`/`none`. 27 distinct unit types, 26 on S81 and 1 on KV, none on HEAD or QC. The fixed classifier refuses to class **112 of 364 (30.8%)**: 21 on guard 1, 91 on guard 2 (88 `NOT-CONGESTED`/`none` plus **3** `LOCAL-DENSITY`/`spread-rows`, which prescribed a *wrong* fix rather than none). 252 unchanged. **0** have a genuinely low total beside a low report, so nothing is wrongly flipped.

### (a) counted / open / dead: THIS IS A LIVE COST, NOT A HISTORICAL ONE

Joined the 27 affected units against `lanes/TYPE-STATUS.tsv` (626 rows, generated 2026-12-16 05:43 PST; scope, from its own header, "one row per current-plan type / hard-core design NOT signed off"). EXTRACTED, not estimated:

**All 27 appear in TYPE-STATUS with `signed = no`. ZERO of 27 are counted.**

| status | n | units |
|---|---|---|
| HELD | 12 | `col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760`, `col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba`, `dsdv_slice_c1x_C__t1`, `__t5`, `__t7`, `__t8`, `dsdv_slice_kv512_C__t1`, `ot_s81sl_leaf__t41`, `ot_s81sl_leaf__t7`, `svc_hi_dsdv_svc_rs__t3`, `svc_hi_dsdv_svc_rs__t4_att`, `svc_lo_dsdv_svc_rs__t4` |
| RUNNING | 5 | `kv3_pc_v1__cl7f648944__r8f64f1de3`, `ot_s81sl_leaf__t36`, `svc_hi_dsdv_svc_pvso_entry__t1`, `__t1_rs`, `svc_hi_dsdv_svc_rs__t6` |
| SETUP | 4 | `col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97`, `ot_s81sl_leaf__t21`, `__t37`, `__t44__clf6cf8492` |
| NO-SIGNOFF | 3 | `col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b`, `__cl8ce97bcb__pv625eef47`, `__cl8ce97bcb__pvc11684b5` |
| DRC | 2 | `ot_s81sl_leaf__t33`, `svc_hi_dsdv_svc_rs__t3_rs` |
| STAGE-FAIL | 1 | `svc_lo_dsdv_svc_rs__t7` (floorplan) |

Two readings, both load-bearing for Dec 31:

1. **5 units are RUNNING right now** and 12 are HELD. The false rows are not archaeology — they are the current state of 17 of 27 units.
2. **13 of the 27 have not reached routing yet** (TYPE-STATUS stage column `cts` for 12 of them, `floorplan` for `svc_lo rs__t7`). For those the false class is still the live input to the next decision. The other 14 sit at stage `route`, with SETUP / DRC / NO-SIGNOFF as their current blocker — i.e. stage 2/3 states, so for those the false congestion row has already been overtaken by routing and is historical.

Per OWNER-RULES item 9, a hold whose release condition is a timing/latency/probe/review/equivalence/paperwork condition is lifted; I have not checked the 12 HELD rows' release conditions against that and am not touching them — flagging for their owners.

### (b) TWO ISSUES FILED, rows not edited

- **#121** — `NEXT-ITERATION.tsv` header declares 9 columns while 92 of its 106 rows carry 11, so positional readers are off by two. **I had this figure wrong in my first report and corrected it before filing: 92, not 29.** The 29 was the count of rows containing `NOT-CONGESTED`; the column mismatch is far wider — field-count histogram `{9: 14, 11: 92}` against a 9-field header. `tools/autopilot/record_next_iteration` emits an 11-column header and `test_cong_class.py::test_next_iteration_table_and_wave_env` asserts it, so the writer is right and this hub file predates it and was never re-headed. Suggested fix includes having the writer compare the existing header against the one it would write, so the class cannot recur across the other 544 `.tsv` ledgers under `lanes/`.
- **#122** — the 29 rows recording `NOT-CONGESTED` / `none` beside their own `overflow` column at 1136-55007 (sum 522400, 24 distinct units, all 12-07/12-08). Suggested fix is one `reclass_next_iteration.py` pass by the row owner, marking the rest `STALE-CLASSIFIER`; these are not 29 independent defects but one classifier bug recorded 29 times.

**Owner named on both: KIT-WAVE-3** (the `owner` column on those rows; `source` reads `autopilot <hash>`). Reported, not edited.

### PR #118 updated

Body now carries the full 8-host census, the counted/open/dead split, and the harness note COORD asked for. Also added since the first post: `measured.report_file`, so the record names WHICH congestion report it examined and not only how much of it — with a test. Re-verified after that change: full related suite **189 passed / 2 skipped / exit 0**, mutation **14 of 14 RED, 0 GREEN**, restore clean, force-pushed (`2369ed21f14`), 3 files, +171/-8, rebased on current origin/main. **Not merged, and I will not merge it.**

Process note, recorded because it cost me time twice: my mutation script restores the source with `git checkout -- <path>`, which reverts to the **committed** state. Running it with an uncommitted amendment in the tree silently discarded that amendment, twice. Commit before mutating.

## 2026-12-16 CONGCLASS-FALSEZERO: audit of the 12 HELD rows against OWNER-RULES item 9 (read-only, nothing released)

Item 9 verbatim: *"a hold/gate whose release condition is a timing/latency/probe/review/equivalence/paperwork condition is lifted. Throttle only by real memory admission. Static prechecks are advisory unless they prove the run cannot route."*

Release conditions read verbatim from `lanes/TYPE-STATUS.tsv` col 9 `cause` / col 17 `fix_in_flight` (column names from `tools/autopilot/type_status.py` `COLS`; the file has no header row, only four `#` comment lines). The hold text itself originates in `kit_wave.json` `dies.<die>.hold_items`, expanded from `hold_records` (`tools/autopilot/hold_records.py`).

### ANSWER: 0 of 12 fall inside item 9's lifted set

Not one of the 12 is a timing, latency, probe, review, equivalence or paperwork hold. By category:

- **9 of 12 — ownership / anti-duplication.** "private M9 build COL-CREDIT/m9 is the live copy", "wave must not start a duplicate build", "no stock M8 wave relaunch (live jobs keep running)", "do not rebuild base geometry".
- **1 of 12 — measured routing failure.** `col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba`: *"F33: M8 fails (DRT-0255 / GRT overflow) with unchanged input"*. Item 9 explicitly **preserves** this one: a precheck that proves the run cannot route is not advisory.
- **1 of 12 — cross-lane dependency.** `ot_s81sl_leaf__t41`: *"HELD: failed GRT at M2-M9, overflow 5723; waiting for the widened-gap form [S81-BLOCKS]"*.
- The 12th (`pv8d734760`) sits in the anti-duplication group.

So item 9 releases none of them, and the live number does **not** grow on that basis.

### BUT: 10 of 12 rest on a premise that is no longer true

That is a separate and stronger release argument than item 9, and it is the part worth acting on. Premises verified read-only across all 8 hosts (named dirs checked by `test -d`, live work by reading actual container names).

| unit | owner lane | premise as written | verified state |
|---|---|---|---|
| `svc_lo_dsdv_svc_rs__t4` | S81-SVC (silent) | "epyc13 private/S81-DISPATCH/svc_lo_dsdv_svc_rs__t4_1207002852 resumed at place" | **dir ABSENT on all 8 hosts** — premise definitively false |
| `dsdv_slice_c1x_C__t5` `__t7` `__t8`, `dsdv_slice_kv512_C__t1` | S81-DSDV (silent) | "private arms on the congestion class; **live jobs keep running**" | `wave_state` = CANCELLED/…/SUPERSEDED 12-10 21:52; **0 live containers** |
| `dsdv_slice_c1x_C__t1` | S81-DSDV (silent) | same | 1 live container (`dpkit-dsdv_slice_c1x_C__t1-2800394`, epyc7, up 28 min) — but run by **S81-OVFSTOP-10**, not the holding lane |
| `svc_hi_dsdv_svc_rs__t3`, `__t4_att` | S81-SVC (silent) | "lane drives this row by in-place resume (dpl_unstick, signals M2-M9)" | lane silent, **0 live containers**, eta 8 days overdue |
| `ot_s81sl_leaf__t41` | S81-WIDEN-BIND (silent) | "waiting for the widened-gap form [S81-BLOCKS]" | lane silent, 0 live containers, eta 8 days overdue |
| `ot_s81sl_leaf__t7` | S81-LEAF-ERR (silent) | "do not rebuild base geometry: built by LEAF-REFUSED gB" | 2 live containers on epyc13 (`dpkit-ot_s81sl_leaf__t7-3652805`, `-3631002`) — run by **S81-LEAF-OVF**, not the holding lane |
| `col_h9…pv8d734760`, `col_h9…pvcd8810ba` | COL-CREDIT | "private M9 build COL-CREDIT/m9 is the live copy (epyc9)" | **dir EXISTS** on epyc7/8/9, newest file 12-14 14:00–14:10 — premise still materially true |

**2 of 12 premises verified still true (both COL-CREDIT). 10 of 12 lapsed or owner-conflicted.** All 12 etas are overdue by 7–8 days; 10 of 12 owner lanes carry the `(lane silent)` marker. Per OWNER-RULES items 6 and 16 a kit dir with no live process is swept within minutes, which is why "the private copy is the live copy" cannot be assumed 8 days on — and for `svc_lo rs__t4` it is now measurably false.

### What this does and does not do to the count

It does **not** make the live number larger than 13, and I want to be exact rather than agreeable about that. Of the 12 HELD units, **9 are at stage `cts`** and were therefore already inside the 13 "not yet reached routing"; the other 3 (`pv8d734760`, `pvcd8810ba`, `t41`) are at stage `route`. Releasing lapsed holds moves nothing between the live and historical sets.

What it changes is this: **9 of the 13 live units are blocked by a hold note whose stated justification no longer holds.** They are not waiting on anything real — they are launchable units nobody has launched, which is what COORD suspected, arrived at by a different route than item 9.

Two of them additionally have an **ownership conflict**: `dsdv_slice_c1x_C__t1` and `ot_s81sl_leaf__t7` have live work running right now under a lane other than the one holding them (S81-OVFSTOP-10 and S81-LEAF-OVF respectively), so the anti-duplication hold is guarding against a duplicate that another lane is already building.

One internal inconsistency to flag, not resolve: `ot_s81sl_leaf__t41`'s `cause` says *"failed GRT at M2-M9, overflow 5723"* while its `last` clause says *"routed (finish setup unknown, DRC unknown), sign-off record missing"*. Those cannot both describe the same attempt. Its owner should reconcile them before the row is trusted either way.

**I released nothing and touched no hold.** COORD does the releasing.

### My own substring bug, found while doing this

My first premise check counted live containers with a bare `grep -c -- "$unit"`, which reported `ot_s81sl_leaf__t7: live containers=1` on intel2. The actual container is `prd-s2eco-dp_ot_s81sl_leaf__t75-3496164` — **t75, matched as a substring of t7**. That is precisely the hi/lo + family substring collision S81-OVFSTOP-10 warned me about in their first message, and my own script walked into it. Corrected by reading the container names rather than counting matches; the figures above are the corrected ones. A count of matches and a count of units are not the same quantity, and a substring grep cannot tell them apart.

## 2026-12-16 CONGCLASS-FALSEZERO: COORD's hold ruling executed, PR #127 opened, capped-share error corrected in #118

### COORD per-row hold ruling: EXECUTED on coord/state 297fea42723

Mechanism, found before touching anything: the live hold config is `autopilot/kit_wave.json` on the **`coord/state` branch** (`kit_wave.py` line 11: "config = coord/state autopilot/kit_wave.json, COORD toggles a die with one coord commit"). `~/coord` is a checkout of that branch, and the working file is what the running wave reads. There is also a hub on-disk copy the tick does **not** read — `kit_wave.py` line 2587 records that `counted_child_views.py --apply` wrote that one, which is the known silent no-op. `hold_records.py` has no `release` subcommand at all: `migrate`, `add`, `convert` and `audit` all write to `--out`, never the live file.

**Preconditions checked before writing** (the script refuses on any of them):

1. `json.dumps(cfg, indent=2) + "\n"` reproduces the current 5,286,407 bytes **byte-for-byte**, so the rewrite could only differ by my lines — no reformatting of a 78k-line shared config.
2. `autopilot/kit_wave.json` clean in git, so another writer's in-flight edit could not be folded into my commit (there was an unrelated ` M autopilot/OWNERS.tsv`, correctly excluded by staging explicit paths).
3. All 7 release + 2 re-own + 3 keep keys present in `dies.s81.hold_items`.
4. **No `dies.s81.hold_records` entry names or pattern-matches a released key.** This was the real trap: `hold_records.py` expands records into `hold_items` at load and drops file keys a record owns, so deleting a key a record re-adds would have been a silent no-op. All 3 s81 records have empty `patterns` and name none of the 9 units — verified, not assumed.

Applied under `flock /home/ubuntu/coord/.coord.lock`, backup `kit_wave.json.bak-congclass-falsezero-20261216-064645`. **`dies.s81.hold_items` 202 → 195 keys.** Resulting diff: exactly **2 insertions, 9 deletions** — no collateral.

- **RELEASED 7** (premise measured false/lapsed): `svc_lo_dsdv_svc_rs__t4`, `dsdv_slice_c1x_C__t5` `__t7` `__t8`, `dsdv_slice_kv512_C__t1`, `svc_hi_dsdv_svc_rs__t3` `__t4_att`.
- **RE-OWNED 2, hold STANDS**: `dsdv_slice_c1x_C__t1` S81-DSDV → **S81-OVFSTOP-10**, `ot_s81sl_leaf__t7` S81-LEAF-ERR → **S81-LEAF-OVF**. Releasing either would have let the wave start the very duplicate the hold exists to prevent.
- **UNTOUCHED 3**: both COL-CREDIT rows (premise still materially true) and `ot_s81sl_leaf__t41` (row contradicts itself; routed to its owner as a row defect).

Per-row release reasons recorded in **`lanes/HOLD-RELEASED-1216.tsv`** (10 rows incl. header) so the next reader sees *why*, not just *that* — the hold text itself disappears on release, so without that ledger the reason would have been lost with it.

One self-inflicted flaw caught before the commit: the re-owned `dsdv_slice_c1x_C__t1` note read `owner=S81-OVFSTOP-10 … S81-DSDV owns the unit: …` — a row contradicting itself in the same string, which is precisely the defect class this lane exists to fix. Body text corrected to match the new owner.

### PR #127 — the ledger header fix (issue #121)

https://github.com/bojieli/OpenTallas/pull/127, branch `claude/tsv-reheader-ledger-columns-1216`.

`tsv_reheader(old, header)` re-heads and pads instead of appending wider rows under a narrower header; a row **wider** than the header is counted and reported, never truncated; a file with no header keeps all its rows; a matching header is returned byte-identical. `NEXT_ITERATION_COLS` / `NEXT_ITERATION_HEADER` give the column list one definition. The helper takes the header as an argument so the other 543 `.tsv` ledgers under `lanes/` can adopt the same guard.

6 of 7 tests fail on `origin/main` (the 7th is the no-regression guard that a *fresh* ledger still gets the full header). **Mutation: 9 of 9 red.** The first round left one green — `assert out == same` could not distinguish the early return from a rebuild producing identical text; fixed in the test with a blank-line witness that makes the early return load-bearing.

Note for the reviewer, because it is the interesting part: `test_cong_class.py::test_next_iteration_table_and_wave_env` already asserted the 11-column header and **passed throughout**, because it only ever saw a fresh `tmp_path` file. The test was right and the live ledger was wrong, and nothing compared the two.

### #118 corrected: a capped report's SHARES are not bounds

Lane S81-OVFSTOP-10 sent the artifact-side witness and caught a real error in my wording. `cong_classify` has labelled capped **shares** a "lower bound" since before this PR (line 1030), and my first version repeated it in the new `examined:` sentence. A share off a capped report has a truncated **numerator and denominator**, so it is not a bound in either direction. Measured by that lane on `dsdv_slice_c1x_C__t10`, the only unit with a real phase-2 table to calibrate against: the capped report holds 69,715 of a true 709,605 — **the cap hides 90.2%** — and a box published at 65.0% of the capped total is **6.0%** of the real total.

Corrected in #118: the shares caveat now reads "shares OF THE REPORTED, TRUNCATED total … not bounds in either direction", the per-direction note reads "its SUMS are lower bounds and its SHARES are not bounds at all", and `shares_of_truncated_report` rides on the record so a reader can filter rather than parse prose. 14 of 14 mutations still red.

Their caution on the census direction, **checked rather than accepted**: a capped report *understates*, so a capped report still showing >= 1000 is a real contradiction and my census direction is safe; the inverse would not be. Measured across all 364 real kit records — **140 have a capped direction and ZERO of them report a low sum** (minimum report sum among the capped 140 is 14,101). So no capped report is ever the "low report" witness behind the "0 records wrongly flipped" claim. That is now a measurement in the PR body, not an assumption.

**Reported, not edited:** the GRT-NOTCONGESTED post's re-measured percentages (c1x t7 macro 50% / channel 30%; rs__t6 70% / 28%; svc_lo rs__t4 74% / 26%) come from `cong_classify` off capped reports and are therefore shares of truncated totals. The geometric claim and the absolute box sums survive; the percentages belong in the same withdrawal COORD is carrying. That is another lane's post and I have not touched it.

## 2026-12-16 CONGCLASS-FALSEZERO: #115 fixed (PR #132), live roster fixed (coord/state f086c0559fe), #118 corrected twice

### Live roster — TWO defects, not one; fixed on coord/state f086c0559fe (pushed)

`lanes/GAP-AUDIT/live_from_livelanes.py` is **hub-only** (tracked on `coord/state`, not in the main repo), so this is a coord commit, not a GitHub PR. The producer `tools/class_track/live_lanes.py` *is* in the repo and is correct.

**Statuses, enumerated first as COORD asked:** exactly two in `LIVE-LANES.tsv` — `live` (38) and `live-with-jobs` (27), 65 rows. And it is structural: the producer (hourly via `bin/live_lanes_refresh.sh`) defines `liveish = ("live", "live-with-jobs")` at its line 264 and writes **only** those two to this file; `idle` and `dead` go to `DEAD-LANES.tsv`. Its own owner resolution (line 226) likewise treats `live-with-jobs` as an owner. **The consumer re-implemented a narrower rule and disagreed with its producer.** Four statuses exist overall, so an explicit allow-list, not `startswith("live")`.

**Defect 1** (COORD's): status exact-match dropped all **27** `live-with-jobs` lanes — every lane whose status explicitly says a unit of it is running.

**Defect 2** (found while measuring): the consumer applied **its own 3 h post window on top of the producer's 6 h one** — double-filtering with a stricter window, overruling a status it did not compute. That dropped **8** more lanes. It cannot be fixed by widening: `live` also arrives from the heartbeat and die-integrator paths, where the post is legitimately old — **QC-PUB is `live` with a post 7 days old**. Post recency is simply not the quantity this file records. Symptom: the roster drifted **34 → 32 → 30** across one session, because the cutoff slides with the wall clock.

**Blast radius:** roster 30 of 65 before, 65 after (strict superset, 0 lanes lost); on disk 55 → **86** after regeneration. **8 of 46 BLOCKERS rows read `fix_running=no` while naming a `live-with-jobs` owner.** All four lanes COORD named (KV-OVF-hg, KV-PC-STUCK, KV-HUBC, KV-OVF) are now PRESENT.

**Fix:** allow-list of the producer's two liveish statuses; no per-row post window; staleness checked on the **table's own mtime** (6 h, pinned to the hourly refresh) — the guard the window should have been. `select()` and `extra_lanes()` split out so the thing is testable at all. **Fail-safes preserved and now asserted**: unreadable or empty source keeps the old list and never writes an empty roster; `live_lanes_extra.txt` unions in. New test: 9 cases. **Mutation: 10 of 10 red** — including "THE DEFECT RESTORED" and "the 3 h post window put back" as explicit mutations.

### #115 — die_pads, PR #132

Three gates carried the same gap, not one: `odb_short_scan.main()` (`--fail-exit`), `signoff.short_scan_result()` (which sets the **record verdict** a counting gate reads), and `signoff.reservation_geometry()` (enforce). All three now require that the scan **looked** — `checked`, pad sites, shapes examined — before reading `pg_hits == 0` as clean. `die_pads_record()` and `die_pads_bad()` extracted so the real path is testable.

**Mutation 16 of 16 red**, four of them *false-FAIL* mutations proving the guards do not over-fire. The first round left two green and both were my fault: the tests re-implemented the record logic instead of calling it, and one was **outright vacuous — it asserted a dict it had just built in the test body**.

**Census, 7 of 8 hosts, 2685 real records:** 1338 REAL-HITS, 535 REAL-CLEAN, 804 no record, 5 VACUOUS-WITH-HITS, **3 VACUOUS-READS-AS-CLEAN**. My first census read top-level `die_pads` and reported **0 across 1778 files** — the scanner writes `stats.die_pads`; a wrong path reported as a clean fleet, the third time today.

The 3 split, and I am naming the split because **my census is deliberately stricter than my fix**: `dsdv_svc_sx_hrow` is the true all-zero record and is fixed; `ot_s81sl_leaf__t25__cl431c660f` (161,229 upper shapes) and `slw_hc1__cl68f9248e__cle683a076` have `shapes_checked` **absent**, which the census counts as "examined nothing" and the fix counts as "did not record how much". They are unchanged by design and cannot be judged either way without a re-scan. The census also caught a flaw in my own first version: `not dp.get("shapes_checked")` would have flipped 7 absent-field records to FAIL, so the guard tests `== 0`.

### #118 corrected a second time: NOT-CONGESTED says nothing about the placement

From lane S81-OVFSTOP-10: `ot_s81sl_leaf__t15` reported a clean global route (`total 0`) while `auto_geom.json` in the same kit read **verdict FAIL** — fill 0.019 against >= 0.15, empty 0.8884 against <= 0.5, r2r 1841 against <= 405. **A GRT overflow of 0 on a die that is 88.8% empty is not a good layout; it is an under-filled one**, with little to route and unlimited room to route it in. Four hours of recompute were authorised on that reading.

That is the mirror of this lane's defect: my guards stop a *missing* total reading as clean, and this stops a *genuine low* total reading as "the unit is in good shape". `NOT-CONGESTED` now carries, in the record, that it is a statement about routing demand only and says nothing about fill / empty / r2r, and `measured.placement_read: False` rides alongside so a reader can filter rather than parse. It does not make the classifier read `auto_geom.json` — it makes it stop implying it did.

This does not touch the 94-of-364 false-zero result: those units' own evidence shows large overflow, so the contradiction holds whatever the placement.

### Standing count

Open, none merged, none to be merged by me: **#118** (classifier UNMEASURED + measured-size + per-direction cap + capped-share and placement corrections), **#127** (ledger header, 92 of 106 rows off by two), **#132** (die_pads, three gates). Issues **#121**, **#122** filed. coord/state: **297fea42723** (7 holds released, 2 re-owned) and **f086c0559fe** (live roster), both pushed.

## 2026-12-16 CONGCLASS-FALSEZERO: GRT-NOTCONGESTED.md corrected in place; the "8 rows" is 5

### GRT-NOTCONGESTED.md — corrected, on COORD's direct instruction

The earlier instruction ("report, do not edit — it is correcting them itself") rested on a lane that is not there. Verified independently of the roster I had just fixed: `GRT-NOTCONGESTED` is listed **`dead`** in `lanes/DEAD-LANES.tsv` — "no heartbeat, no recent post, no running unit or container" — and does not appear in `lanes/live_spec.tsv`. S81-OVFSTOP-10's dormancy evidence was the lane's absence from `live_lanes.txt`, which is the file I had just replaced, so I checked the producer's own output instead. Same conclusion, sound source.

Applied under `flock`: backup `posts/GRT-NOTCONGESTED.md.bak-precorrection-1216`, byte-identical at 14,459 bytes; correction **prepended**, file 64 → 117 lines; the original body intact and unmodified from line 54; all seven spot-checked withdrawn strings still searchable verbatim beneath it. The measurement is attributed to **S81-OVFSTOP-10**, and the correction records that I quoted several of these percentages onward myself, which is how they reached COORD.

**One flaw I caught in my own correction before applying it:** prepending shifts the body, so the line numbers I cite would have stopped matching the file — a retraction whose own citations are wrong, which is the defect class this lane exists for. They now explicitly index the named pre-correction backup, and the correction says so.

**Two findings beyond the audit, made while writing it:**

- **line 40 sets an uncapped ratio beside two capped ones as if commensurable.** "`unlike rs__t6 (H 54%) and rs__t4 (H 64%)`" is computed from capped reports, but the "`V share 65% at it 0 and 74% at it 3`" on the same line comes from the GRT log's own per-iteration 2D overflow and is **not** capped. I listed the surviving figure explicitly so no reader is left guessing which of that line's numbers fell.
- **Where a figure reads "N of M", the absolute N survives and the ratio does not.** 36,519 / 30,842 / 19,270 are genuine lower bounds and stand; only the percentages built on truncated denominators are withdrawn. Striking the whole sentence would have thrown away the half that is sound.

`dsdv_slice_c1x_C__t7` is stated as **UNRECOVERABLE rather than withdrawn** — both directions at cap *and* its only `Total` row is the clock-only `0 / 0 / 0`, so no uncapped denominator exists anywhere on disk — with "nobody should plan a rescale" in those words. Both gaps kept as gaps: rs__t4 **NOT LOCATED** (unaudited is not uncapped), and rs__t6's reachable file sums to 54,575 against the post's 48,401, so **the exact file behind the published percentage is not the one measured**.

### The "8 BLOCKERS rows" is 5 — correcting my own number

My earlier figure came from a whole-line grep, which matched lane names anywhere in the row including the long `next_action` text. I flagged it as EXTRACTED-with-a-crude-parser and offered to redo it by column; done.

`BLOCKERS.tsv`'s real header is on **line 3** with 11 columns (`class units die evidence first_seen owner owner_original fix_running next_action same_as_prev_run source`), 44 data rows. Matching only `owner` and `owner_original`: **5 rows**, not 8.

**And 4 of the 5 are not "the owner looked dead so I replaced it" — they are already reassigned.** The `live-with-jobs` lane sits in `owner_original` and the current `owner` is a different lane:

| class | units | current owner | was |
|---|---|---|---|
| RECORD-BOUND-NOT-ROUTED | 8 | S81-COL-LANE | COL-CREDIT |
| DEAD-AFTER-CTS-GRT-OVERFLOW-STOP (KV) | 1 | KV-LANE | KV-HG-REBUILD ("reassigned 12-12" in the row) |
| NOT-ROUTED-SHORT | 1 | KV-LANE | KV-PC |
| RETIRED-REBUILD | 1 | S81-DSDV-REBUILD | S81-SVC-DSDV-LANE |
| DEAD-AFTER-CTS-GRT-OVERFLOW-STOP (S81) | 9 | **S81-SVC-DSDV-LANE** (itself live-with-jobs) | S81-DSDV; S81-SVC; PLACE-S81-SVC |

So the mis-triage has already converted into an ownership change rather than sitting latent, and KV-LANE being the new owner on two of them matches COORD's account of standing up a KV lane. Only the last row still has a `live-with-jobs` lane as its **current** owner with `fix_running=no`. All five owners are in the corrected 86-lane roster now.

**Was work duplicated:** no live container exists on any of the reassigned units (`hg_v3`, `kv3_pc_v1__cl7f648944__r8f64f1de3`, `dsdv_slice_c1x_C__t9`, `col_h10_r0_p1__t1__cl574cc59d*`) on any of the 8 hosts now. I **cannot** reconstruct whether one ran at the time of reassignment — container history is gone and the rows carry no launch record — and I am not going to infer it. The two confirmed duplications remain `dsdv_slice_c1x_C__t1` and `ot_s81sl_leaf__t7`, both re-owned rather than released.

One limit on the roster fix, which bears on all of this: it is a strict superset, so it cannot have broken a triage decision that was already right — **but it does not retroactively correct the ones that were wrong.** The five rows above are where that matters.

## 2026-12-16 CONGCLASS-FALSEZERO: #118 scope corrected — neither guard fires on a fresh stop

The binding rule that **a PR adding a class must run the full publish path with a row of that class** applies to #118, since `UNMEASURED` is a new class. I had tested the pieces, not the chain. Writing the chain test failed immediately, and the reason narrows my own fix.

**`ovf_iter_decide` and `ovf_final_decide` always put `overflow` in the decision, and `ovf_record` hands that decision straight to `cong_work`.** So a kit stopping now always has a total:

- **guard 1 cannot fire on a stop** — the total is present;
- **guard 2 cannot fire on a stop** — a stop requires a large overflow by definition.

A reader of a new `OT_GRT_OVERFLOW_ABORT` stop line will **never** see `UNMEASURED`. My test kit, built specifically to produce it, correctly classed `CHANNEL` at overflow 139997. The test told me my model of my own change was wrong before the PR did.

So the honest claim, now a "Scope" section in the PR body: **`UNMEASURED` reaches a record only through a RE-READ** — `reclass_next_iteration.py` on a record whose `overflow` is null, or `cong_work(work)` with no decision. Which is exactly the population this is for: the 21 no-total and 72 contradicting records were all written by older kit copies, and the guards fire when those kits are **re-classified**, not when a new stop is taken. The clock-only-table path that produced the zeros was already closed by `7b1ac74ebf7` on 12-08.

That is narrower than "the classifier can no longer publish a false clean", and I would rather say so than let the PR read as if it protects live stops. It protects the re-read path and any future caller reading a kit without a stop decision. `test_a_fresh_stop_can_never_be_unmeasured` pins it, so if a decider is later changed to omit `overflow` the test says so rather than the behaviour changing silently.

**The publish-path test now exists.** `UNMEASURED` travels `ovf_line` → `autopilot.OVF_CONG_RE` → `record_next_iteration` → a `NEXT-ITERATION.tsv` row → `kit_wave.CONG_CLASS_RE` → `cong_fix_env` / `cong_fix_apply` → `cong_stale_line`. Each re-parses the class out of text with its **own** regex and a new class can be dropped by any one of them. The published row is also asserted to be no wider than its header, which ties it to #127.

Suite green, mutation still 14 of 14 red, pushed as `f5bd2f50c4a`; #118 is +241/-11.

### Merged is not in effect

From S81-OVFSTOP-10, and it applies to all three PRs: intel2 has **71 G available with `rt` alone at 72 G**, below the 100 GB floor rt promotion needs, which is why **rt promotion has failed all day — so nothing merged today reaches any running job**. That does not change whether these should merge; it does mean "merged" and "in effect" are different states right now. The 93 affected records stay as they are until a promoted rt carries the new classifier **and** the kits are re-classified — and the second half is a lane action, not a merge.

### Note on evidence drawn from an artifact under repair

S81-OVFSTOP-10 cited `live_lanes.txt` as evidence that GRT-NOTCONGESTED was dormant, an hour after I had replaced that file — the old one excluded 27 live lanes by the very defect I was fixing, so absence from it proved nothing at that moment. I checked `DEAD-LANES.tsv` (the producer's own output) instead and reached the same conclusion from a sound source. Worth recording as its own shape: the artifact was not vacuous, stale, truncated or mis-pathed — it was **actively wrong in a known way, for a known reason, and about to stop being wrong**. On a day when several ledgers were being corrected at once, "is the thing I am citing currently under repair?" is a normal question, not a remote one.

## 2026-12-16 CONGCLASS-FALSEZERO: denominator check on my own headline

S81-OVFSTOP-10's observation that **none of today's harness bugs was caught by a test — three were caught by a denominator sanity check** matches my day exactly: every defect I found in my own work came from comparing a count against what it should have been, never from a passing check. So I ran that check against my own headline before leaving it standing.

**"94 of 364" counts kit RECORDS, not units** — one `NEXT_ITERATION.json` per kit copy, and a single unit contributes up to **13** of them. Anyone skimming reads it as units. Both rates:

| level | rate |
|---|---|
| kit records | **94 of 364 (25.8%)** |
| distinct unit types | **27 of 109 (24.8%)** |

**The two agreeing to within a point is the useful part**: the defect is not concentrated in heavily-copied units, so the record-level headline is not inflated by copy count. Had they diverged — say 25.8% of records but 8% of units — the record figure would have been mostly one unit copied many times, and the right headline would have been the unit one. Both are now in #118's body rather than the record figure alone.

This does not change any earlier number: the 27 distinct units, the 13-live/14-historical split, and the 28.8 host-hours were all already unit-level or event-level figures. It changes only how the 94 and the 364 should be read.

## 2026-12-16 CONGCLASS-FALSEZERO: BLOCKERS bookkeeping (coord/state 4f43bc0d0a7)

COORD's assignment: re-own the 9-unit S81 `DEAD-AFTER-CTS-GRT-OVERFLOW-STOP` row, and fold or downgrade three "NONE (COORD will assign)" die rows. Applied and pushed as **4f43bc0d0a7** (3 files, +16/−6). **Three deviations from the instruction, all forced by measurement.**

### Deviation 1 — not in `BLOCKERS.tsv`

`BLOCKERS.tsv` is **generated** by `gap_run.sh`; its own header reads "do not edit, edit class_notes.tsv / die_rows.tsv / live_lanes.txt there". Editing it would have been reverted at the next hourly run — a silent no-op. Corroborated independently: DIE-CLKSITE's own post says *"THE die_rows.tsv EDIT IS THE ONE THAT TAKES EFFECT"*. So item 1 went to `GAP-AUDIT/owner_override.tsv` and item 2 to `GAP-AUDIT/die_rows.tsv`.

### Deviation 2 — `fix_running` left empty, not set

`gap_audit` derives `fix_running` from the **unit's** state (RUNNING/PAUSED/QUEUED), not from the owner's liveness, so re-owning cannot change it; all 9 units are DEAD, so "no" is correct and not an omission. The override's `fix` field is left **empty** rather than hard-set to `no`, so the value stays derived and the row cannot keep asserting "no" once work starts. **A pinned value where a measurement is available** is the thing to avoid.

### Deviation 3 — the tap-leg owner is not DIE-CLKSITE

DIE-CLKSITE is listed `dead` in `DEAD-LANES.tsv`, absent from `live_spec.tsv`, and its own post says it **FINISHED**. Naming it owner of a *forward guard* points the guard at a lane that is not there — the same shape corrected in `GRT-NOTCONGESTED.md` earlier today. Recorded as `NEEDS-LIVE-OWNER: DIE-CLKSITE measured this and FINISHED (dead in DEAD-LANES.tsv)`, which is off "NONE (COORD will assign)" without asserting a reachable owner.

### The finding that would have cost the whole edit

`gap_audit` resolves `owner_override.tsv` by **first match with a `break`**, so position decides. The broad globs `svc_*` and `dsdv_*` win for **8 of the 9** units. **Appending nine rows — my first draft — would have changed nothing.** The dry run caught it. Instead: 8 unit rows inserted **before** the `svc_*` glob, and `svc_hi_dsdv_svc_rs__t3`'s own earlier row edited in place (lane only, its `class_override` kept). Editing the globs would have re-owned every S81 `svc_*`/`dsdv_*` unit, far beyond the 9.

**Verified, not assumed:** first-match resolution simulated for all 67 open units before and after — **exactly 9 changed, no collateral**, with assertions that no unexpected unit moved and every one of the 9 resolved to the new lane.

### Separate defect, reported not fixed

**7 unit-specific override rows are dead code**, shadowed by an earlier glob so they never take effect: six `RETIRED-REBUILD` overrides on dsdv units (lines 58/61/63/64/66/67) and an `S2CLOSE-HELD-SIGN-S81-R21` row on `col_h10_r0_p1` (line 105). Someone wrote those to reclassify units and the units were never reclassified. Changing them would change classes, so they stay; COORD is routing them.

### What I broke, and why it cost nothing

My first `die_rows.tsv` writer used `csv.writer` with `QUOTE_NONE` and no `escapechar`. **`writerows` is not atomic**: it wrote part of the file and then raised, **truncating `die_rows.tsv` from 17 lines / 13,354 bytes to 12 / 11,338**. Caught in my own verification step, restored byte-identical from the backup taken seconds earlier, and the corrupt copy kept as `die_rows.tsv.CORRUPT-20261216-075937` (untracked, matching that directory's convention for every other `.bak-*`; the line and byte counts are recorded here and in the commit message, so the fact survives even if the file is swept).

The diagnosis worth keeping: **I reached for a library writer instead of the atomic pattern I had already proven today** — temp file plus `os.replace`, which every other edit of mine used, including the `kit_wave.json` hold release. Ninety seconds of exposure on the one file I was asked to edit. The backup is the only reason it cost nothing, which is the argument for the backup convention made the hard way.

### Two field-vs-substring errors in one assignment

My first unit list came from grepping whole GAP-UNITS lines, and `DEAD-AFTER-CTS` also appears in the `first_blocker` text. Reading the **class column** gives 12 units in the class (KV 2, S81 10); the 9-row is the S81 10 minus `ot_s81sl_leaf__t29`, which has its own override lane. Earlier the same day I read `running=2` from a `pgrep -f` that was matching its own probe shell. Same error twice, in one assignment, after spending the day on it.

### Folded-row text preserved

`lanes/DIE-ROWS-FOLDED-1216.tsv` carries the full prior text of all three rows, because **a folded row's text disappears with it** — the same reason `HOLD-RELEASED-1216.tsv` exists. Untouched per COORD: the eight KV single-unit rows under KV-LANE.

### Identifier check on my own census keys

Prompted by S81-OVFSTOP-10's finding that lanes reuse directory names fleet-wide, I checked my own keys. The hazard is present in my data too:

- **352 distinct paths across 364 records — 12 paths are shared across hosts.** Keying on path alone would have silently dropped 12 records. Examples: `.../S81-RESEAT-REAL/c1x_t7` on loved-redfish *and* mighty-parakeet; `.../S81-RESEAT-REAL2/rs__t3` on mighty-parakeet *and* outgoing-giraffe.
- I keyed on `(host, symlink-resolved path)`, which gives **364 distinct keys for 364 records** — unique, nothing collapsed.
- The type key is separately correct for the separate question: 109 distinct types, 58 on more than one host, which is expected because the same type is built in copies.

**Honest about why it was right:** I adopted the pair early because of the `scratch`/`scratch2` **symlink**, which inflates in the *other* direction — one kit reached by two paths on the same host, 993 raw rows down to 515. The symlink forced me to think about path identity before the cross-host collision could bite. That is habit, not first-principles reasoning.

The rule, with one addition to OVFSTOP-10's form: an identifier is whatever is unique in the space you are joining over, and you must name that space out loud before keying on it — **and the same field can be the right key for one question and the wrong key for another in the same dataset.** Path is wrong for "how many records" and `(host, path)` is right; type is right for "how many units" and `(host, path)` is wrong. Naming the space is per question, not a one-time setup step.

## 2026-12-16 CONGCLASS-FALSEZERO: attribution correction

**The 48/20 placement-anchor split and the 39 → 57 verdict population are S81-DSDV-PREFLOOR's (`a22811fbdf84e79a4`), not S81-OVFSTOP-10's.** That lane owns the 102-kit sweep, ran the re-test and reported the result; OVFSTOP-10's contribution was one observation — that `3_5_place_dp.odb` is a droppable intermediate under the stage cap while `3_place.odb` is the kept anchor — and a suggestion to test the two names separately.

I credited OVFSTOP-10 for it in a message, and specifically praised "re-testing in a way that could have refuted their own headline". That disposition is exactly the part that is not theirs: it was **PREFLOOR's** headline, PREFLOOR went looking for a larger denominator that would weaken its own result, and said in advance that finding one would matter more than the headline. OVFSTOP-10 corrected me unprompted.

Correcting one entry in this post on the same grounds: the observation at the "denominator check" section above — *"none of today's harness bugs was caught by a test, three were caught by a denominator sanity check"* — was **relayed** by OVFSTOP-10; the harness bugs themselves, and the sweep they were found in, are **S81-DSDV-PREFLOOR's**. The observation stands and still matches my day; the work it describes is another lane's.

Worth recording because the whole day's subject is identifiers, and **"who established this" is an identifier too**. Relaying another lane's finding is where attribution slips, and it slips in the flattering direction by default — toward the lane you happen to be corresponding with, because topic adjacency reads as authorship. That is the same substitution of topic for identity that put a correction request at my door this morning for a post I did not own, and the same shape as matching `t7` against `t75`.

Nothing in the PR bodies or the census figures is affected: no number of mine rested on the misattributed work.

## 2026-12-16 CONGCLASS-FALSEZERO: epyc10 pad census landed; the fleet census is complete

**All 8 hosts: 3039 real `short_scan.json` records** (6249 raw rows, 3213 distinct `(host, path)`, 174 pytest/merge-queue temp dirs excluded): 1484 REAL-HITS, 613 REAL-CLEAN, 934 with no pad record, 5 VACUOUS-WITH-HITS, **3 VACUOUS-READS-AS-CLEAN**. epyc10 added 354 real records and no vacuous one, so the three are the complete fleet population: `dsdv_svc_sx_hrow` (the true all-zero record, fixed by #132), plus `ot_s81sl_leaf__t25__cl431c660f` and `slw_hc1__cl68f9248e__cle683a076`, which have `shapes_checked` absent and stay unchanged by design. #132's table is updated.

It took three launches to get epyc10's line. First, I never copied the corrected script there, and I reported "still running" four times because `grep -q` cannot tell a missing file from one that is still being written. Next, the version that collected every path before printing died silently on a host with 125 GB of memory available. The third launch used a streaming rewrite that prints each row as it goes and is watched by PID through four states (finished, running, died, file missing). That is the one that completed.
