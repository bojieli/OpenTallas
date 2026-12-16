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
