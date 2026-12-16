# REVIEW-R76-1216 — independent read-only review

**Reviewer:** independent read-only lane. **Scope:** COORD as much as the lanes. **Written:** 2026-12-16 ~06:10 PST.
**Predecessor:** R75 (04:25 PST) and REVIEW-R75-1216-fable (04:46 PST). A previous attempt at R76 was stopped by model safeguards; this is the retry.

## Method and labels

Every claim is **EXTRACTED** (read from a named file, command output or process list, this session) or **ESTIMATE** (my inference, arithmetic or projection). Where a number has a unit I name the metric beside it, because this project carries at least four different "overflow" quantities and comparing across them produced wrong conclusions today (see §4.2).

**Sizes examined**, so a zero can be judged: OWNER-RULES-1206.md 140 lines; PUBLISHED-COUNT.txt (whole); STAGE1-SUMMARY.txt (whole); STAGE1-TALLY.tsv 1079 rows; STAGE1-SERIES.tsv 681 rows; BLOCKERS.tsv 45 class rows; GAP-UNITS.tsv 73 unit rows; COUNT-DO-NOT-COUNT.tsv 1047 rows; 62 lane posts touched 2026-12-16; 16 open PRs and 5 open issues; 8 hosts probed for disk, memory, `~/coord` and `rt`; 104 `rt-data` snapshots and 12+ `rt` release trees on epyc10; 253 `run_*.log` files on epyc10 newer than 12-15; 4,861 `test_*.py` files under `tools/`; source read in `stage1_tally.py`, `tally_marks.py`, `count_inputs.py`, `odb_short_scan.py`, `failfast_rules.py`, `plan_gate_pre.py`, `clock_landing_plan.py`, `.github/workflows/ci.yml`.

**I was wrong once during this review and say so:** I hypothesised that the open-unit drop from 123 to 73 was a roster deletion. It was not. The active-four roster is EXTRACTED at a constant 878 rows across 40 tally commits from 12-15 16:20 to 12-16 05:44, and `not-stage1` fell 105 → 72 over the same window while the routed series rose 773 → 806. The two agree to within the ±1 publish flicker. I withdraw the hypothesis. It is recorded here because it is exactly the cross-metric error this review is meant to catch, and because COORD should assume reviewers make it too.

---

## 1. COUNT INTEGRITY — is 411 / 806 defensible?

### 1.1 Today's published number was NOT produced against a truncated hold list — verified independently

EXTRACTED: `~/coord/lanes/COUNT-DO-NOT-COUNT.tsv` on intel2 is **1047 rows**, `sha256[:12] = fe925aaa175a`. The live `PUBLISHED-COUNT.txt` header (run `1216054100-5dc80917`, written 2026-12-16 05:40) records `COUNT-DO-NOT-COUNT.tsv=fe925aaa175a`. I computed that hash myself. The 05:40 headline of **signed 411 / routed 806** was produced against the full hold list, including all 105 CFG7-CLOCK-OPEN holds (EXTRACTED: `grep -c CFG7-CLOCK-OPEN` = 105) and the 20 real pin-to-pin short holds.

This confirms the PUBLISH-PATH-TRUTH lane's conclusion for today's run. I did **not** accept its reasoning, which is weaker than it claims: "`.tally.lock` exists only on intel2, therefore `write()` was never entered elsewhere" assumes nothing on the fleet ever deletes a zero-byte file in a scratch path, on a fleet whose owner rule 6 says everything not held by a running process is deleted. The hash match is the sound evidence; the lock census is not.

### 1.2 The real defect: no published header survives, so the question is unanswerable for every earlier run

EXTRACTED: `lanes/PUBLISHED-COUNT.txt` is **not tracked** in the `~/coord` git repo (`git ls-files --error-unmatch` → "did not match any file(s)"), and it is **not ignored** either (`git check-ignore` returns nothing). It is simply untracked and overwritten in place. EXTRACTED: it was rewritten at least 24 times today (STAGE1-SERIES rows for 12-16). `git log -- lanes/PUBLISHED-COUNT.txt` returns **0 commits**.

Consequence (ESTIMATE, from the code path): the only record that a given published number used the full hold list is the `inputs:` line of the file that number lived in, and that line is destroyed by the next run. `input_hashes()` records a missing table as the literal string `absent` (`stage1_tally.py:481`) — the one marker that would prove a truncated run — into a file with no history. **There is no way to answer, for any run before the current one, whether its hold list was complete.** This is the finding, not the reassurance.

Remedy: commit `PUBLISHED-COUNT.txt` (or just its header) on every publish, as `STAGE1-TALLY.tsv` and `BLOCKERS.tsv` already are.

### 1.3 The `--coord` default is loaded, and worse than the brief states

EXTRACTED, `stage1_tally.py:852`: `ap.add_argument("--coord", default=str(Path.home() / "coord"))`. EXTRACTED, all 7 non-hub hosts probed:

| host | `~/coord` | `~/coord/lanes/COUNT-DO-NOT-COUNT.tsv` | files in `~/coord/lanes` |
|---|---|---|---|
| epyc7 | **exists** | absent | 0 |
| epyc8 | **exists** | absent | 1 |
| epyc9 | **exists** | absent | 4 |
| epyc10 | **exists** | absent | 1 |
| epyc13 | **exists** | absent | 0 |
| epyc14 | **exists** | absent | 1 |
| intel3 | absent | — | — |
| intel2 (hub) | exists | **1047 rows** | full |

The brief told me there is "NOTHING on epyc7/9/10". That is wrong, and the truth is worse: `~/coord` already **exists** on six of seven non-hub hosts with an empty or near-empty `lanes/`. A `stage1_tally.py` invocation on any of them with `--coord` unset does not fail. It proceeds:

1. `write()` calls `lanes.mkdir(parents=True, exist_ok=True)` — EXTRACTED `stage1_tally.py:766-767` — so a missing tree is **created**, not refused.
2. `count_inputs.commit(coord)` — the gate whose docstring says "REVIEW-R28: never publish from a row a restore could drop" — returns `(True, [])` when `coord/bin/coord-commit.sh` is absent. EXTRACTED, `count_inputs.py:33-35`: *"A coord directory without bin/coord-commit.sh (a test) has nothing to commit."* On all six hosts that script is absent, so **the gate is a no-op there**.
3. `merged_drc_gate.hold_identities(lanes / "COUNT-DO-NOT-COUNT.tsv")` on an absent file yields no holds — all 105 CFG7 + 20 short databases become countable.
4. `held_note(lanes)` catches `OSError` and returns `""` — EXTRACTED `stage1_tally.py:745-747` — so the published text **silently omits the two HELD lines** rather than saying the list was unreadable.
5. `tally_marks._lines()` returns `[]` for every absent table — EXTRACTED `tally_marks.py:430-435` — so every mark column empties: `layout_replace`, `slot_fit`, `die_keepout`, `router_drc`, `open_pins`, `die_obligation`. The file's own docstring sanctions this: *"All inputs are optional tables under `<coord>`; a missing one marks nothing."*

That is a complete publish of a **larger, cleaner, wholly wrong** headline, with the only trace being `absent` strings in an untracked file. ESTIMATE of the magnitude if run today on epyc8: routed +125 held databases and 268 → ~806 "clean routed, no mark". The lane post already names a stray `~/coord/lanes/STAGE1-TALLY.tsv` on epyc8 (1080 rows, mtime 12-10) — proof that outputs do land in this default path.

Remedies, in order of value: (a) make `--coord` **required**, no default; (b) refuse to publish when any of the 11 `PUBLISH_INPUTS` hashes `absent`; (c) make `count_inputs.commit` return `False` when `bin/coord-commit.sh` is missing on a path that contains a `lanes/` directory. PR #94 does (b)'s cousin for GAP-AUDIT ledgers only.

### 1.4 Two writers published contradictory totals for 14 hours yesterday — unreported

This is the most serious count finding and I have seen it in no review or post.

EXTRACTED, `STAGE1-SERIES.tsv`, 2026-12-15 00:05 → 14:05, routed per die:

```
00:05  S81 423 HEAD 32 QC 194 KV 145  = 794
00:10  S81 418 HEAD 32 QC 194 KV 126  = 770
01:05  S81 423 HEAD 32 QC 194 KV 145  = 794
01:10  S81 417 HEAD 32 QC 194 KV 126  = 769
02:05  S81 423 HEAD 32 QC 194 KV 145  = 794
02:10  S81 417 HEAD 32 QC 194 KV 126  = 769
...
05:05  S81 423 HEAD 32 QC 194 KV 145  = 794
05:41  S81 413 HEAD 32 QC 194 KV 126  = 765
```

Two interleaved streams. The **:05 stream** publishes a flat routed 794 (S81 423, KV 145). The **:1x/:4x stream** publishes 770 decaying to 755 by 14:05 (S81 423→413, KV 126 flat). The gap is entirely S81 (5–10 units) and KV (**19 units**), never HEAD or QC. EXTRACTED: 25 downward steps in the series; between 12-15 00:10 and 14:05 the "routed" number a reader would see depended on which minute they read it.

Mechanism (ESTIMATE, from the code and the sizes): `_write_locked` wraps alias credit in
```python
except (OSError, ValueError) as e:   # no wave files: no alias credit, the tally is still written
    print("stage1_tally: alias credit skipped: %s" % e, file=sys.stderr)
```
(EXTRACTED, `stage1_tally.py:786-792`). The alias credit comes from `<coord>/autopilot/kit_wave.json` + `kit_wave_state.json`. Today's SAME-DATABASE ALIASES are EXTRACTED at 62 (HEAD 1, **KV 30**, QC 26, **S81 5**). A writer that could not read the wave files would lose exactly the KV and S81 alias credit and keep HEAD/QC unchanged — the observed signature. I label the attribution ESTIMATE; the divergence itself is EXTRACTED.

Whatever the cause, the guard that is supposed to stop this does not: `if scanned < last - 0.01: nothing written` compares the **counter-scan timestamp**, not the input set, so two writers with fresh scans and different inputs both publish. The lock serialises them; it does not reconcile them.

It is not over. EXTRACTED today: `04:40 = 806` → `05:05 = 805` (S81 424 → 423) → `05:40 = 806` (QC 194 → 195). The headline still flickers ±1 between runs 25 minutes apart.

**Remedy:** the publish must record and compare the full input-hash set, not a timestamp, and refuse when a later run's inputs are a strict subset of the published run's.

### 1.5 COORD is quoting a stale run

The brief I was given states 805 routed, QC 194, 2 S81 pending removal, 73 types open. EXTRACTED: the live 05:40 publish says **806** routed and **QC 195**, and the 05:40 tally says `active4 … remaining 72`, while GAP-AUDIT's 05:20 run says `Open units 73`. COORD's figures match the **05:18** run, superseded 22 minutes before the brief. Low severity in itself; it demonstrates that with a headline rewritten ~24×/day and no committed history, COORD cannot reliably state its own number.

### 1.6 What 411 and 806 actually mean (EXTRACTED from the three-number table)

| metric | S81 | HEAD | QC | KV | total |
|---|---|---|---|---|---|
| routing (stage-1 routed) | 423 | 32 | 195 | 156 | **806** |
| timing (= "signed", DRC 0 + TT ≥ −42 ps) | 118 | 29 | 175 | 89 | **411** |
| DRC (proven + unknown) | 113 | 14 | 55 | 45 | 227 |
| DRC **proven** (fresh drc_truth real = 0) | 7 | 10 | 41 | 44 | **102** |
| DRC **unknown** (no sweep for that db) | 106 | 4 | 14 | 1 | 125 |
| DRC **fail** (real marker) | 5 | 15 | 120 | 44 | **184** |
| swept (sweep bound to the counted sha) | 12 | 22 | 155 | 88 | 277 |
| signed with **no database** (db_gone) | 30 | 0 | 0 | 0 | 30 |

Read plainly: of 411 signed, **102 (24.8 %) are DRC-proven**; 184 (44.8 %) carry a real DRC marker; 30 have no database at all. Only **12 of S81's 423** routed databases have a DRC sweep bound to the counted sha — so S81's "DRC 113" is 106 units of *unknown* and 7 of *proven*. The published file itself states the strict alternative: **227** signed if units with a fresh `drc_truth real > 0` are withheld. The honest sign-off number for HEAD and QC — the Dec 31 sign-off scope — is **HEAD 14, QC 55** strict, or **HEAD 10, QC 41** proven.

Additional marks that qualify 806 (EXTRACTED, STAGE1-SUMMARY): EQUIVALENCE PENDING 631; LAYOUT TO BE REPLACED 197; MERGED-DRC UNDER RE-CHECK 214 (S81 211); COLUMNS COUNTED AT ROUTED WITH NO VALID DECK 205; DIE KEEPOUT VIOLATED 91; unscanned by block-pin short scan 69; SLOT FIT mismatch 24; router DRC > 0 58; NO READBACK 15; GATE UNVERIFIABLE 2; NOT-EQUIVALENT 1.

**Verdict: 806 routed is defensible as "an exported detailed route exists", which is the owner's stage-1 definition. 411 signed is not defensible as "signed off" under the owner's own 12-03 rule (timing pass + DRC 0 + routed export): only 102 have DRC 0 proven on the counted database.** The published file is commendably honest about this — it prints the 227 and 102 alternatives in its own headline. The defect is that COORD's brief, and every status relay, leads with 411.

---

## 2. THE DEC 31 ARITHMETIC

15 days remain (12-16 → 12-31).

### 2.1 Observed rates, EXTRACTED from STAGE1-SERIES.tsv (last row each day)

| date | routed | signed |
|---|---|---|
| 12-08 | 502 | 381 |
| 12-09 | 616 | 386 |
| 12-10 | 695 | 397 |
| 12-11 | 727 | 401 |
| 12-12 | 744 | 401 |
| 12-13 | 780 | 401 |
| 12-14 | 770 | 401 |
| 12-15 | 800 | 411 |
| 12-16 | 806 | 411 |

ESTIMATE: routed +304 over 8 days = **+38/day** overall, but **+8.7/day** over the last three; note 12-14 is **−10**. Signed +30 over 8 days = **+3.75/day**; over the last five days **+2/day**, and today **0**.

### 2.2 Stage-1 scope on all four dies: REACHABLE, and the binding constraint is replication, not routing

EXTRACTED: 73 open units (GAP-UNITS, 05:20) / 72 (tally, 05:40). By die: S81 51, KV 21, QC 1, HEAD 0.

I grouped the 73 open unit names by family (EXTRACTED):

- **S81, 51 units in 19 families.** Four families hold 27: `dsdv_slice_c1x_C` 9, `svc_lo_dsdv_svc_rs` 7, `svc_hi_dsdv_svc_rs` 7, `svc_hi_dsdv_svc_pvso_entry` 4. Columns hold 11 (`col_h9_r1` 3, `col_h9_r2` 3, `col_h10_r0_p1` 3, `col_h9_r0_p5` 1, `col_h9_r0_p2` 1). Leaves 5 (`ot_s81sl_leaf` 4, `ot_s81sl_kv_leaf` 1). Six singleton `dsdv_slice_*` variants.
- **KV, 21 units in 5 families.** `kv3_pv` **13**, `kv3_pc` 4, `kv3_hg` 2, `kv3_hub_Wi` 1, `kv3_hub_C` 1.
- **QC, 1:** `sle_ctl__cla4f6f12f`.

**ESTIMATE: six routed examples — one each for `dsdv_slice_c1x_C`, `svc_lo_dsdv_svc_rs`, `svc_hi_dsdv_svc_rs`, `svc_hi_dsdv_svc_pvso_entry`, `ot_s81sl_leaf` and `kv3_pv` — would, under the owner's own example-first replication rule, close about 44 of the 73.** The remaining hard residue is the 11 columns (blocked on two core-layout defects, §3.1), `kv3_pc` 4, `kv3_hg` 2, the two KV hubs, QC `sle_ctl`, and the six S81 singletons.

At +8.7 routed/day the arithmetic closes with room. **Stage-1 on all four dies is reachable.** What must change: the fleet is not currently spending its effort on those six examples (§3, §6, §7).

### 2.3 HEAD and QC sign-off: NOT reachable as currently defined, and the gap is measurement, not design

EXTRACTED: HEAD signed 29 of 32 routed; QC signed 175 of 195. Under the owner's 12-03 definition (timing pass + **DRC 0** + routed export) the real figures are **HEAD 14 and QC 55** strict, or **HEAD 10 and QC 41** DRC-proven. The deficits are:

- **HEAD:** 15 of 29 signed units carry a real DRC marker. EXTRACTED from the strict list: `hd_ctl_n`, `hd_host_e`, `hd_host_w`, `hd_mesh`, `hd_serdes`, `hd_spn`, `hd_spn_end`, `hd_st_n3_turn`, `hd_st_turn`, `hd_turn_a`, `hd_turn_b`, `ot_s81_kp4_dchn`, `ot_s81hd_elemA_cv`, `ot_s81hd_he_epc`, `ot_s81hd_lep_pair`. That is most of the HEAD die. Plus `hd_lep0N` is routed-not-DRC-0 (fresh `drc_truth` 1,522 markers, 76 real) and still owes an old-stack reroute.
- **QC:** **120 of 175** signed units carry a real DRC marker. Swept 155 of 195, so coverage is good and the answer is bad.

ESTIMATE: at the observed +2 signed/day, signed reaches ~441 by 12-31 on the current (weak) definition. Under the strict definition, closing HEAD to 29 and QC to 175 requires **135 DRC repairs plus re-sign-off in 15 days = 9/day**, against an observed rate of 0 today and +2/day over five days. **Not reachable.**

**What would have to change — stated plainly, as asked:**

1. **Decide which number is the deliverable, and say so in the headline.** If Dec 31 means "411 by the current counting rule", HEAD and QC are already done and the remaining work is stage-1 routing only. If it means the owner's 12-03 definition, the deliverable is 102 today and the project is 135 repairs short. COORD currently publishes both and leads with the weaker one. This is a **real decision for the owner** and owner rule 12 requires asking it with a recommendation. It has not been asked. **My recommendation: ask today, and recommend the strict number with the 184-unit repair list attached**, because the owner's 12-09 instruction ("other marks should be fixed and rerouted") already implies it.
2. **Fix the 184, or get a waiver, as one campaign with one owner.** The marks are not evenly spread: QC 120 of 184 and HEAD 15. A per-class census of those 184 (the owner's 12-03 "census by class" rule) does not exist; `MARKS-TO-CLEAR.tsv` is per-unit.
3. **Stop the measurement gap growing.** S81 has 106 "DRC unknown" against 7 proven; 12 of 423 swept. The sweep is the cheapest number on the board and it is the one not being produced. R75 records this as "**Worse** · High · SIGNED-DRC-SWEEP2 — additional pin scan coverage fell behind bookings".
4. **Unblock the 105 CFG7 holds with a detector that can fail** (§4.1). They are S81 databases; they are the single largest held block on the board.

---

## 3. WRONG TRACKS — work that cannot close a unit, and arms sized from the wrong metric

### 3.1 S81-COLMERGE-R2: 14+ arms against a defect that is not in the seam

EXTRACTED, BLOCKERS `S81-COLUMN-SEAM-MERGE-NONE-PASSED`: "seam merge tried 14+ arms, none passed"; armA–J died at GRT congestion or DRT-0073 pin access; Codex full7 completed with 564 shorts; armK converged GRT 710,349 → 2,266 **2D bin overflow** but exited GRT-0116 with no database; armL (armK + `-allow_congestion`) launched 12-16 02:58 UTC. Scope: 12 counted + 13 template members + **~170 column types waiting**.

EXTRACTED from the lane's own post tail, and this is the important part: the gating markers are **core-layout defects, not seam defects**. `V4.M5.AUX.2` is 100 % on `ot_s81_sstn_base566` and `M4.W.3` is 100 % on `dsfd_node_NNfd`, in 8 of 8 units with retained `compare_windows.json`. Core-alone: `dsfd_node_NNfd` carries `M4.S.5` 158, `M4.S.3` 8, `V4.M5.AUX.2` 2, `M4.W.5` 2, `M4.S.4` 2, `M4.W.3` 1, `M4.AUX.3` 1; `ot_s81_sstn_base566` carries `M4.S.5` 106, `M4.S.3` 12, `V4.M5.AUX.2` 2. The lane states: *"Read the bucket label as 'blocked by the two core defects', not 'clears with pin edits' — that fix is retracted"*, and *"`M4.S.5` is the class I had wrongly filed as a re-route miss"*, and *"my 'the via selection may be the whole fix' was too optimistic … the detailed router cannot select it for a signal net"*, and *"I did NOT try a 120 nm V4 anywhere."*

**Assessment: the entire seam-merge arm ladder cannot close a column until two core layouts are rebuilt.** Fifteen arms were sized against seam congestion while the blocking markers sit inside two cores. The lane then wrote *"7. STOPPING ON THIS THREAD. I have not started and will not start the re-harden."* — EXTRACTED. **No owner is named for the core re-harden**, and 11 columns plus ~170 waiting column types depend on it. This is the single clearest wrong track on the board and the clearest ownerless gap (owner rules 10 and 11 both breached).

Also EXTRACTED from the same post, and separately serious: `core_db_sha256` is **null for both masters in every unit the lane read** (only `dsfd_qbank_S` carries one). The lane's own words: *"nobody can currently prove which core build a given view came from."* That is the provenance basis of the 214 MERGED-DRC-UNDER-RE-CHECK marks (S81 211). The merged-DRC PASSes cannot be tied to a core build.

### 3.2 Arms sized from a lower bound or the wrong metric

- **armK/armL sized on 2D bin overflow.** EXTRACTED: "GRT converged 710349 → 2266 2D overflow but exited GRT-0116, no database." A 2,266 residual in the **2D bin** metric is not comparable to the `total` final-GRT-overflow metric that the 1,000 threshold in `failfast_rules.cong_classify` uses, nor to the `drt0` detail-route violation count. armL adds `-allow_congestion`, which suppresses the exit without reducing any of the three. ESTIMATE: armL will produce a database that fails the detail route or the deck, i.e. it converts an honest GRT failure into a late DRC failure.
- **`dsdv_slice_c1x_C__t1` carries `overflow:42908 cong_class:NOT-CONGESTED fix:none`** (EXTRACTED, BLOCKERS). Two different metrics printed side by side in one row (§4.2). The class covers **10 units** and its prescribed fix is `none`.
- **S81 die-growth rows are an upper bound presented as a size.** EXTRACTED, `S81-LANE.md:566`: *"If every non-withdrawn row lands in different columns/rows (ESTIMATE, upper bound, sum of the x and y deltas: x +51.84 +56.16 +43.2 +181.44 = +332.64; y +138.24 +25.92 +69.12 +86.4 = +319.68)"*. That sum-of-deltas is a bound, not a prediction, and it is what produces the 34.573 × 26.300 mm figure (§9).
- **`svc_lo_dsdv_svc_rs_w__t1` runs 7 concurrent jobs in one lane** (EXTRACTED, GAP-UNITS). Seven arms on one unit, 15 days out, is a ladder, not a radical-end attempt (owner rule 4).

### 3.3 Work that cannot close a unit

- **23 of 73 open units have zero running jobs** (§6.1). No arm can close those today.
- **`RECORD-BOUND-NOT-ROUTED` ×14** (S81 10, KV 3, QC 1): these units *have* records; the gap is a defect on the database, not an export. The next-action text for the KV rows correctly says so ("fix that defect on the database … not an export"), yet 3 KV rows show jobs running whose purpose is re-export.
- **`sle_ctl__cla4f6f12f`** — QC's single open unit, blocking a die — has **4 jobs across 2 lanes** (QC-SLECTL-1215, KIT-WAVE) and a stale next-action note from 12-13 ending *"COORD next action text to follow"*.

---

## 4. CHECKS THAT CAN PASS WITHOUT LOOKING

Nine, of which five are new in this review. Each names what I examined.

### 4.1 `macro_pin_landing` cannot report the defect it is nominated to clear — and the 105 marks did not come from it (NEW: correct mechanism, and a correction to the brief)

Source read: `tools/die_plan/odb_short_scan.py`, `judge_landings` (lines 358-372), `macro_landings` (323-355), `suspect_rects` (~300-320), `main` exit (1071-1079). Issue #96 reports "0 suspects on confirmed-open units; 0 opens in 969 records".

The reason is structural, not a bug:

```python
for net, pins in landings.items():
    wire = boxes.get(net)
    if not wire:
        continue                       # an unrouted net is skipped entirely
    for inst, pin, real, sus in pins:
        checked += 1
        if not touches(real, wire) and touches(sus, wire):
            bad.append(...)
```

A pin is reported only when the net's wire **touches a suspect rect of that same pin**. And `macro_landings` emits a pin at all only when `suspect_rects` flagged one of **that pin's own abstract rects** — which happens only if the rect overlaps a *supply rect of the same macro on the same layer* (`on_pg`) or self-overlaps a narrower rect of the same pin (`block`).

The CFG7 failure mode is none of those. EXTRACTED from two of the 105 hold rows in `COUNT-DO-NOT-COUNT.tsv`: *"clock wire ends on the CFG7 macro VDD M5 strap (short) and never reaches clk (open): bad clk rectangle in the `ot_s81_cfg7_seq_bfp` abstract"*. The wire terminates on a **power strap away from the pin**. There is no suspect rect of the `clk` pin for it to touch. **The detector is domain-blind to the defect.** "0 opens in 969 records" is its designed output, not a verdict, and the 105 marks therefore cannot be cleared by it either — a replacement database would score 0 whether fixed or not.

**Correction to my brief:** the 105 marks were **not** produced by this detector. EXTRACTED: the hold rows are dated 2026-12-08, attributed to STACK-TOOLS, and carry per-instance evidence (`[{"inst": "u_bound.u_u_s15", "clk_rects": 2, …}]`). A different check found them. The brief's framing ("a detector credited with 105 marks that has never produced a failing verdict") would have led me to conclude the 105 are unfounded. They are founded; what is missing is a *release* path. I flag this because the same framing is presumably in front of the CFG7 lane.

Also: `if not wire: continue` means an unrouted net is silently skipped (documented in the docstring), so a 100 %-unrouted database scores `open_on_suspect = 0` and `checked = 0`, which is indistinguishable in the record from a clean pass unless `checked` is read.

### 4.2 `cong_classify` classifies on `total` alone and never cross-checks its own per-layer evidence (NEW: exact mechanism)

Source read: `physical/common_flow/failfast_rules.py:798-870`.

```python
total = int(f.get("total") or 0)
layers = {k: int(v) for k, v in (f.get("layers") or {}).items() if int(v) > 0}
...
if layers:
    ev.append("layers " + " ".join("%s:%d" % kv for kv in sorted(layers.items(), ...)))
...
if total < 1000:
    ...
    return done("NOT-CONGESTED", note="no overflow at or above 1000 and no mass DRC")
```

If the final-GRT-overflow line fails to parse, `f["total"]` is absent, `total` becomes **0**, and control reaches `NOT-CONGESTED` / `fix: none` — **while `ev` already contains the per-layer overflow string**. That is why the verdict appears beside evidence showing 20,000–140,000: the two numbers are different metrics and nothing in the function reconciles them. A one-line guard (`total = max(total, sum(layers.values()))`, or refuse when `total == 0 and layers`) closes it.

**The four "overflow" metrics now in play, named, because mixing them has produced several wrong conclusions:**

| metric | where | example |
|---|---|---|
| `total` — final GRT overflow | `cong_classify(f["total"])`, threshold 1,000 | `cong_class: NOT-CONGESTED` |
| per-layer GRT overflow | `f["layers"]` = {M3: n, …}, printed in `evidence` | "~140,000" |
| 2D bin overflow | `f["bins"]` on `CONG_BIN_UM` | armK "710349 → 2266 2D overflow" |
| detail-route violations | `drt0` / `drt_last`, thresholds 300,000 / 10,000 | not an overflow at all |
| NEXT_ITERATION `overflow:` | `failfast_rules.py:519,524` (`ITER_OVERFLOW` / `NOT_FALLING`), read off the GRT iteration table | `overflow:42908`, `overflow:333316`, `overflow:17089`, `overflow:79899` |

**Still live.** PR #47 ("a NOT-CONGESTED stop with 20k-140k overflow is a stale kit classifier") merged 05:36 UTC today, and the fix **is** in `rt/current` (I hashed it: `failfast_rules.py` sha256 `2635807401cfbb68` in `rt/5bedadaebd82` == `origin/main`). But the 05:20 BLOCKERS row for `dsdv_slice_c1x_C__t1` still reads `cong_class:NOT-CONGESTED fix:none` and governs **10 units**, and the fix is **not** in the `rt-data` trees that running jobs pin (§11).

### 4.3 `--fail-exit` is passed by no production caller

Searched: every `.py`, `.sh`, `.tcl` in the repo outside `.claude/worktrees`. `--fail-exit` appears in exactly **3 places**: the `add_argument` (`odb_short_scan.py:1008`), the return expression (`:1079`), and two tests (`test_known_bad_corpus.py:45,93`). Every production invocation found (`results/qc_nlcore_1205/full_check.sh`, `finish.sh`, `.s81-scratch/armK_run.sh`, `signoff.py`, `short_scan_backfill.py`) passes `OT_SHORT_SCAN_ARGS` **without** it. A standalone scan that detects shorts, macro overlaps, opens or bad pads therefore exits **0**. `signoff.py` reads the JSON instead, so the record path is covered; the shell path — which is what lanes run by hand — is not. Issue #95 is open on this and unassigned.

### 4.4 CI runs **none** of the tooling tests — measured

Source read: `.github/workflows/ci.yml` (all `run:` steps). The only pytest invocations are `tests/abi3`, `tests/qwen3`, `tests/sim`. Counted test files:

| directory | `test_*.py` files |
|---|---|
| `tools/die_plan` | **2,400** |
| `tools/autopilot` | **650** |
| `tools/fleet` | **380** |
| `physical/common_flow` | 3 |
| **total under `tools/`** | **4,861** |

**4,861 test files, zero executed by CI.** Every merge today — 62 of them — landed on the word of the authoring agent. The non-pytest gates (`make spec-check`, `check-figures`, `check-final-number-readiness`, `check-evidence-grades`, `check-chip-architecture`, `check-s81-frames`, byte-identical regeneration, repo size) cover the paper, not the flow.

### 4.5 The publish does not refuse when its inputs vanish (NEW)

Four distinct silent degradations in one function, all EXTRACTED and all listed in §1.3: `count_inputs.commit` → `(True, [])` with no commit tool; `held_note` → `""` on `OSError`; `tally_marks._lines` → `[]` per absent table ("a missing one marks nothing"); alias credit → `print(..., file=sys.stderr)` and continue. Each of them changes the headline. None of them changes the exit status or adds a line to the published file saying a check did not run. §1.4's 14-hour 794/770 divergence is this class of defect firing in production.

### 4.6 `halo_repair` records the last operation, not the move (CONFIRMED in source)

`tools/die_plan/clock_landing_plan.py:1978` writes `halo_repaired_from_um=list(b["rect_um"]), halo_repair="clip"`; `:1990` writes `halo_repaired_from_um=list(b["rect_um"]), halo_repair="reseat"`. Both read `b["rect_um"]` **as it stands at that moment**. A band clipped and then reseated ends with `halo_repair="reseat"` and a `halo_repaired_from_um` equal to the post-clip rect. The original geometry and the clip are gone. Attribution of a band's displacement is therefore unrecoverable from the record. PRs #89 (213 bad KV bands), #92 and #80 (213 over-reach bands on C5 "passed every gate") all operate on band geometry whose provenance this field was supposed to supply.

### 4.7 A watch has been blind for **2 days 5 hours** (QUANTIFIED)

EXTRACTED, intel2, three `ps` snapshots two seconds apart: PID **1654932**, elapsed **2-04:51**, command
```
bash -c while true; do for h in epyc13 epyc7; do ssh $h "tail -n 3 /srv/opentallas-scratch2/claude/GRT-NOTCONGESTED/out_*.log 2>/dev/null | ..."
```
EXTRACTED: `ls -d /srv/opentallas-scratch*/claude/GRT-NOTCONGESTED` → **No such file or directory**. The `2>/dev/null` swallows the failure, so the loop has reported nothing since ~12-14 01:00 PST while opening two ssh connections per iteration against two hosts.

Noted on method: my first probe for this used a two-level glob (`claude/*/*/run_*.log`) and returned **zero**. The real layout is `claude/<LANE>/<work>/gen/<unit>/run_*.log` — four to five levels. The zero was my glob, not the fleet. I re-ran at `-maxdepth 6` and got 253 files. **This is the same error class as the finding**, which is why the rule "when a scan returns zero, ask first whether it could see the thing at all" is in the brief.

### 4.8 `.ot-keep-until` and `.keep` protect nothing a deleter will actually target (NEW severity)

EXTRACTED from DISK-EPYC10.md, the lane's own words: *"GUARD GAP: `.ot-keep-until` is checked only on the exact delete target. `ot-delete --dry rec/<name>` SKIPs, but `ot-delete --dry rec/<name>/6_final.odb` and `core/<x>/6_final.odb` say WOULD-DELETE."* And: *"**WARNING: these `.keep` files do NOT protect anything from ot-delete or ot-sweep under the current guard.** Only ot-autoclean reads `.keep`, and even it can expire them."*

So the lane wrote **46 `.keep` files plus 48 h `.ot-keep-until` markers on 13 `rec/` and 33 `core/` directories** that do not protect those directories from the two tools most likely to delete them. The staged `6_final.odb` of 13 merged-DRC databases is one `ot-delete <path>/6_final.odb` away. PR #71 ("counted-db check blocking and fail-closed") merged 10:22 UTC; it does not appear to add the ancestor/nested walk the lane says is required ("Only a `.keep` file (ancestor and nested walk, no expiry) closes this").

**This also breaches owner rule 6 verbatim: "No age, lease, `.keep`, post-name, lane-iteration, signed-not-exported or ancestor keeps". COORD authorised the mechanism anyway** ("`.keep` files (COORD 12-16): owner lane S81-COLMERGE-R2"). See §5.3.

### 4.9 Columns that are read as checks but are blank by construction (NEW)

EXTRACTED from PUBLISHED-COUNT: *"OUTLINE COLUMN: filled on **27 of 878** rows (private kit / private outline only); blank means the plan outline is not compared in this column … **NOT outline verified**."* The file says it plainly, to its credit — but 851 blank cells in a column named `outline` is a check-shaped object that looked at nothing, and PR #87 ("make the plan-of-record pointer a gate, not a skip") and issue #97 ("`clock_pin_reconcile` (Rule A) is opt-in and off on the affected S81 plans, while its ground truth is committed and exact") are the same shape. Likewise: *"SLOT NOT CHECKED (own class, no pin dump of the cited database or no plan ports): 4 units"* — not counted as a mismatch, i.e. unmeasured is filed as not-failing.

---

## 5. COORD'S OWN ERRORS

### 5.1 The corrections are not keeping pace — measured

The brief lists eight COORD errors today: an `rm -rf` that would have destroyed ~1 TB of live work; a tree's size reported as bytes freed; an inverted band population; a lane mis-scoped on two false premises; a delete tool prescribed that is absent from the host; the wrong generator named twice; an arm approved whose headline metric moves by construction; a lane's wrong finding confirmed back to it approvingly.

EXTRACTED: I grepped `COORD.md`, `FLEET-OPS-R.md`, `OPS-LANE.md`, `DISK-EPYC10.md`, `PUBLISH-PATH-TRUTH.md`, `S81-NOMOVER.md` and `KV-AREA-BANDS.md` for any 12-16 line containing *wrong / incorrect / correction / retract / misread / miscount / was false / not true / my error*. **Result: one hit**, and it is a *lane's* correction of itself, not COORD's — `DISK-EPYC10.md:284` "## CORRECTION to my own entries above (12-16, DISK-EPYC10)", plus `:263` "**Correction to my own earlier claim.** I cited those 503 refusals as proof the out-of-repo fork is load-bearing."

Size examined: 7 posts, all of today's COORD-authored and COORD-adjacent logs, ~6 MB. **Zero COORD self-corrections are recorded on the hub for eight errors made today.** The lanes correct themselves in writing; COORD does not. The corrections are therefore not keeping pace — they are not being written down at all, which means the next reviewer, the next lane and the next COORD session cannot find them. A lane that received the mis-scoped premise still holds it.

**This is my most severe COORD finding.** Owner rule 12 makes COORD the relay of record. A relay with no erratum column accumulates error silently. Remedy: a `COORD-CORRECTIONS.tsv` on the hub, one row per retracted statement (timestamp, what was said, to whom, what is true), and a relay of each correction to the lane that received the original.

### 5.2 Additional COORD errors found in this review

1. **COORD quotes a superseded headline** (§1.5): 805/QC 194/73 open, against a live 806/QC 195/72. The brief also states "2 S81 pending removal" where the series shows S81 424 → 423 at 05:05, i.e. one already removed.
2. **COORD has not asked the sign-off definition question** (§2.3), although it is precisely the "real decision (capacity, scope changes)" that owner rule 12 reserves for the owner, and it decides whether the Dec 31 deliverable is 411 or 102.
3. **COORD authorised a `.keep` mechanism the owner abolished** (§4.8, owner rule 6, verbatim). Two separate judgement calls were also deferred back to COORD and left unanswered in the post ("Not added: COORDs call" / "Not added: the coordinator decides") — the guard gap is still open.
4. **A duplicated ledger block.** EXTRACTED: `DISK-EPYC10.md` contains the entire "## PROTECT (COORD 12-16, landing re-check after PR #31)" section **twice**, verbatim except the last clause ("Not added: COORDs call" vs "Not added: the coordinator decides"). Two writers wrote the same COORD instruction into one post and neither saw the other.
5. **An S81 outline 240 um past the owner's numeric cap, unflagged** (§9).
6. **Eleven open units still carry "COORD next action text to follow"** from 12-13 — EXTRACTED, `grep -c` on GAP-UNITS = **11 of 73**, three days stale. Fourteen rows have an empty `owner_original`. The owner's 12-13 instruction was "always do them yourself and do not need my push to do the categorization and pushing".
7. **COORD stopped a live batch to reclaim disk and the space was gone in 9.5 hours** (§8.1) — the reclaim was executed, the cause was not.

### 5.3 What COORD is doing right, for calibration

The published count prints its own strict alternatives (227, 102), its own input hashes, its own tool shas, and labels EXTRACTED/ESTIMATE per line. `BLOCKERS.tsv` is generated, not hand-edited, and carries re-measurement verdicts against its own earlier text. GAP-AUDIT reads classes "from processes, kit directories and the queue, not from lane posts". These are good instruments. The failure is not instrumentation; it is that COORD does not act on, or correct, what they say.

---

## 6. STUCK, DUPLICATE, OWNERLESS AND CONFLICTING WORK

### 6.1 Thirty-two per cent of the remaining stage-1 work has nothing running on it

EXTRACTED, GAP-UNITS 05:20, `jobs_running == 0`: **23 of 73 open units**, every one in state DEAD.

| group | units |
|---|---|
| `dsdv_slice_c1x_C` t1, t5, t7, t8, t9, t10 | 6 (of 9 in the family) |
| `col_*` RECORD-BOUND-NOT-ROUTED | 7 |
| `ot_s81sl_leaf` t8, t29 | 2 |
| `kv3_pv` v3, v3e, v4 | 3 |
| `svc_hi_dsdv_svc_rs__t4_att`, `svc_lo_dsdv_svc_rs__t6` | 2 |
| `dsdv_slice_iq_C__t1`, `dsdv_slice_kv512_C__t1`, `kv3_hg_v3` | 3 |

Owner rule 10: "do not stop with jobs unattended". Owner rule 16: a kit dir with no live process is deleted within minutes, so these are not merely idle — they are decaying. `kv3_pv_v3e` already lost its kit (`KIT-DELETED-COPY-ELSEWHERE`; EXTRACTED: "removed by ot-sweep at 15:10:35Z 12-13 (no holder entry; marker ignored under 150 GB free)"), and `kv3_hg_v3`'s kit dir is gone.

Note the class rows claim otherwise: `DEAD-AFTER-CTS-GRT-OVERFLOW-STOP` (10 units) reports `fix_running: yes (1 running …of 10)`. One job for ten units reads as "yes" in the class table.

### 6.2 Eighteen units are being worked twice or more, several by differently-named lanes

EXTRACTED, GAP-UNITS, `jobs_running > 1`:

| unit | jobs | lanes |
|---|---|---|
| `svc_lo_dsdv_svc_rs_w__t1` | **7** | S81-SVC-HPWL-ARMS |
| `dsdv_slice_lepw_mus_C__t1` | **6** | S81-DSDV-XSTREET, S81-DSDV-RESEAT-R5 |
| `kv3_pc_v1__cl7f648944__r8f64f1de3` | 4 | KV-OVF |
| `sle_ctl__cla4f6f12f` | 4 | QC-SLECTL-1215, KIT-WAVE |
| `svc_hi_dsdv_svc_rs__t6` | 3 | S81-RESEAT-LADDER, S81-RESEAT-REAL2 |
| `svc_lo_dsdv_svc_rs__t5` | 3 | S81-SVC-HPWL-ARMS, S81-SVC-STACK13, `COREGDS-PACK ` |
| `kv3_hg_v1__r889141819` | 2 | KV-OVF-hg, KV-OVF |
| `kv3_pv_v4n` | 2 | KV-PV-REBUILD, KV-DENSITY-FAM |
| `dsdv_slice_lepw_mu_C__t1` | 2 | S81-DSDV-CHANLARGE, REDESIGN-DSDV |
| `svc_hi_dsdv_svc_pvso_entry__t1` | 2 | S81-SVC-HI-RELAUNCH, CODEX-VISUAL-1212 |
| `svc_lo_dsdv_svc_rs__t1` | 2 | S81-SVC-DSDV-LANE, S81-SVC-HPWL-ARMS |
| `svc_lo_dsdv_svc_rs__t4` | 2 | S81-RESEAT-LADDER, S81-LANE |
| `svc_lo_dsdv_svc_rs__t7` | 2 | S81-SVC-STACK13, S81-SVC-DSDV-LANE |
| `ot_s81sl_leaf__t7`, `t72` | 2 each | S81-LEAF-OVF, `COREGDS-PACK ` |
| `kv3_pc_v1__cl23f6a148`, `kv3_pv_v1`, `kv3_pv_v5e` | 2 each | KV-LANE / KV-PV1 |

**Eighteen of 73 open units carry duplicate work, 11 of them across two or more differently-named lanes.** Owner rule 11 ("one owner and one mechanism per problem") and the 12-07 consolidation rule ("each with its own units, handover from the previous owner, **no duplicates**") are both breached. Paired with §6.1, the picture is: 23 units with nothing, 18 units with two to seven things. That is not a capacity shortage; it is a dispatch failure.

Minor but real: the lane identity **`COREGDS-PACK `** carries a **trailing space** and appears on three units. Any join on lane name will mis-key it.

### 6.3 Blocker rows whose stated cause is false — five of 45

EXTRACTED by grepping the `evidence` column for self-disproof:

| class row | its own evidence says |
|---|---|
| `KV-PLAN-FORK` | "**RESOLVED 12-11**" |
| `S81-DIE-DETAIL-ROUTE-NEVER-RUN` | "RE-MEASURED 12-12, **verdict: FALSE**" |
| `DIE-CLOCK-PLACEHOLDER-NO-LEGAL-SITES` | "verdict: PARTLY (row text … **is FALSE**)" |
| `M9-ROUTING-NEVER-DETAIL-ROUTED` | "the claim … is **CONTRADICTED** for S81 svc" |
| `PRIVATE-WIDENED-KITS-NOT-ASSEMBLABLE` | "HEAD **FALSE** … KV **FALSE** for plan C5F" |
| (`GRT-USAGE-TABLE-INT32-OVERFLOW`) | `fix_running: "no (**fixed on main 4ecb1927e500**…)"` |

Five class rows carry their own disproof — four of them re-measured **on 12-12, four days ago** — and are still published as open blockers. `BLOCKERS.tsv` is generated from `class_notes.tsv` / `die_rows.tsv`, so a FALSE verdict written into the evidence text does not retire the row. ESTIMATE: a reader of BLOCKERS over-counts die-level blockers by ~5 of 16, which is exactly the inventory COORD uses to tell lanes what is blocking.

### 6.4 Fleet state at the GAP-AUDIT probe

EXTRACTED: containers 132, paused 0. Stage mix: synth 3, floorplan 3, place 26, cts 16, grt 15, route 9, final 5, **other 55**. "Other 55" is 42 % of the fleet in a stage the auditor cannot name. Load: epyc9 104.23/96 threads, epyc10 98.22/96, epyc8 92.89/96 — three hosts over their thread count; epyc13 31.32/96 and intel2 16.25/112 under-used. Swap free 0 GB on epyc13 and intel2.

---

## 7. WASTED CAPACITY, INCLUDING AGENT SPEND

### 7.1 Machine capacity

- **Seven concurrent arms on one unit** and six on another (§6.2) while 23 units have nothing (§6.1).
- **Fifteen-plus seam-merge arms against a core defect** (§3.1). ESTIMATE: this is the largest single block of wasted machine time on the board — `MERGED-DRC-2/mdrc10` alone wrote **134.9 GB in 3.5 h** (EXTRACTED, DISK-EPYC10), about 18 merged-deck runs at 4–5 GB each, and COORD stopped the batch for disk rather than for being on the wrong object.
- **A 2-day blind watch loop** (§4.7) issuing 2 ssh/iteration against epyc13 and epyc7.
- **`signed-store-ingest` burns 1,289 s (21 min) per hourly run** and exits failure (§8.2) — 35 % duty cycle on a service that then marks itself failed.
- **Load skew** (§6.4): epyc13 at 1/3 of its thread count and intel2 at 1/7 while three hosts are over.

### 7.2 Agent token spend

I could not verify the 500k–800k figures from the hub. EXTRACTED: the only `*TOKEN*` files under `~/coord` and `~/coord/lanes` (`TOKEN.md`, `TOKEN-COVERAGE.md`, `CODEX-*TOKEN-*`, `codex-*-token-*-inventory.md`) are **token-embedding inventories for the chip design**, not agent accounting. **There is no agent-spend ledger on the hub.** That is itself the finding: COORD cannot attribute cost to lanes, which is why R75 records "agent cost attribution remain" as open under P24.

On proportionality, judged from what the spend produced rather than from the counter (ESTIMATE):

- **Proportionate:** `PUBLISH-PATH-TRUTH` (9 hosts × 84 paths, a decisive hash-level answer on the count-integrity question, and it states its own limits), `DISK-EPYC10` (measured top-writers table, per-rule deletion accounting, found and published a guard gap against its own interest), `S81-COLMERGE-R2`'s final post (retracted three of its own conclusions with per-marker evidence, and named precisely what it did not try).
- **Disproportionate:** the ~15 seam-merge arms before anyone attributed the markers to the two cores — the attribution table that settled it is 8 units of `compare_windows.json` and could have been produced first. Seven concurrent arms on `svc_lo_dsdv_svc_rs_w__t1`. The 46 `.keep` files written against a guard the same post proves does not read them.
- **Unmeasurable and therefore unmanaged:** everything else.

### 7.3 Review spend

R74, R74-fable, R75, R75-fable and now R76 — **five full reviews in the ~7 hours** 01:03 → 06:10 PST, of which R75's own register shows **one** prior item resolved out of 39 (§10). ESTIMATE: review throughput substantially exceeds remediation throughput. At some point another review is itself the waste. **I would recommend no further full review before the Dec 31 push, and instead one owner decision (§2.3) plus a remediation lane per §12 item.**

---

## 8. DISK, MEMORY AND SAFETY

### 8.1 The fleet is out of disk, now

EXTRACTED, `/srv/opentallas-scratch2`, 2026-12-16 ~05:50 PST:

| host | avail | used |
|---|---|---|
| intel3 | **23 GB** | **100 %** |
| epyc10 | **94 GB** | 99 % |
| epyc14 | 122 GB | 99 % |
| epyc13 | 186 GB | 98 % |
| **intel2 (hub)** | **80 GB** | **98 %** |
| epyc8 | 257 GB | 97 % |
| epyc9 | 307 GB | 96 % |
| epyc7 | 1,168 GB | 85 % |

**Seven of eight hosts are at or above 96 %.** intel2 is at 80 GB against the owner's stated **150 GB scratch2 floor** for the hub as a build host. epyc7 holds 1.17 TB — 58 % of all remaining fleet space — while epyc13 and epyc14 sit at 99/98 % with T3 and the 851-tile cut on them.

**The epyc10 reclaim did not hold.** EXTRACTED, DISK-EPYC10: 88 GB free at 03:58 UTC → **316 GB at 04:21 UTC** after deleting 35.3 GB of merged-DRC terminal output and 144.4 GB of stage-ODB intermediates and stopping the COLMERGE batch. Nine and a half hours later it is at **94 GB**. R75 recorded this as "**Relapsed · Critical** — Reclaim produced space, then writers refilled it". It has relapsed again, same day.

Memory is comparatively healthy (EXTRACTED: 134–933 GB available per host), consistent with the owner's "memory is the limit, CPU is not" and with pausing removed. **Disk, not memory, is the live constraint, and the admission gate does not read it** (owner rule: "admission is memory only").

### 8.2 Two hub services are failing, and one of them is the reason merged work stops at the hub

EXTRACTED, `systemctl --user --failed` on intel2:

**`ot-tools-follow.service`** — described in its own unit file as *"rt/current follows origin/main, fast-forward only, auto-revert on smoke failure"* — failed at **05:57:16 PST**, 12 seconds before I read it, and its timer keeps retrying. Its log:

```
SYNC hub-git-store-check FAIL: FAIL /srv/opentallas-scratch2 free 2% < 10%
SYNC PRUNE refs: 120 names (armed 25, coord 93, leases 0, kits 0, binds 1, lanes 42; …)
SYNC PRUNE pins_live 14 rts (file age 236s)
SYNC FAILED RuntimeError: /srv/opentallas-scratch2/claude/rt: 79 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
```

**The service that carries merged code to the fleet is dead because the hub is out of disk, and it cannot free space because 14 rt trees are pinned live.** This is the mechanism behind §11, and it is a hard dependency loop: no disk → no rt → jobs keep pinning old trees → trees stay pinned → no disk.

**The shortfall is not small, and I had it wrong on my first pass.** There are two thresholds and they differ by an order of magnitude. EXTRACTED: intel2 `/srv/opentallas-scratch2` is `3520G` total, `77G` available, 98 % used. `OT_RT_MIN_FREE_GB` = 100 GB → shortfall **23 GB**. But the check that fails *first*, `hub-git-store-check`, is a **percentage** test — "free 2 % < 10 %" — which on a 3,520 GB filesystem needs **352 GB free**, i.e. a shortfall of **275 GB**. Freeing 25 GB clears the `RuntimeError` and leaves the store check still failing. Whoever acts on this must free **275 GB on the hub**, or the percentage threshold must be changed to an absolute floor for a filesystem this size. I record my own first figure and its correction here because §5.1 faults COORD for not doing exactly this.

**`signed-store-ingest.service`** — *"hourly ingest of new signed records into ~/coord/signed-store"* — failed at 05:56:29 PST after logging `DONE new 1 fails 0 **unreachable ['epyc10']** commit rc 0 **1289 s**` and `pins backfill: entries without pins on live hosts **192**`. It ingests, then exits 1 because **epyc10 was unreachable** — and epyc10 is the host carrying the most lanes. The counter reads `Path(coord)/"signed-store"/"records"/…`, so a signed record produced on epyc10 today may not be in the store the counter reads. **ESTIMATE: this is a candidate explanation for signed sitting at exactly 411 all day.** EXTRACTED: **24 of 24 publishes today** report signed 411, and the number has not moved since **2026-12-15 23:05** — about 7 hours and 24 consecutive publishes. It deserves to be the first thing checked.

Also failing on intel2: `qc-lockup-r3-v2-measure-i2.service`, `systemd-networkd-wait-online.service`.

### 8.3 Model safeguards and the killed lane

I cannot verify the five safeguard blocks across three models from the hub — no such record exists there, which is itself a gap worth closing given that one of them stopped a previous attempt at this very review. What I can verify about the consequences:

- EXTRACTED, GAP-UNITS: `ot_s81sl_kv_leaf__t2` — *"killed by earlyoom SIGTERM of yosys (VmRSS 43 GB) at 13:33:25 epyc8 … = DEAD, host memory"*; place relaunched at `--mem 96`. That is an OOM kill, correctly handled.
- EXTRACTED, `S81-RESEAT-REAL2.md` is **0 bytes**, mtime 2026-12-16 05:28 — a lane post that exists and says nothing, while `svc_hi_dsdv_svc_rs__t6` runs 3 jobs across S81-RESEAT-LADDER and S81-RESEAT-REAL2 (§6.2). `KV-OVF-hg.md` is likewise **0 bytes** (04:19) while `kv3_hg_v1__r889141819` runs two route jobs at 15.9 h and 30.1 h CPU under that lane name. Two empty posts for work that is live and duplicated: that is what a killed or blocked lane leaves behind, and nobody has picked either up.

**The safety issue that matters most:** the `rm -rf` handed to the user, and the `.keep`/`.ot-keep-until` gap (§4.8), are the same failure — a delete path whose guard is not checked where the delete actually lands. On a fleet at 96–100 % disk with seven lanes deleting concurrently, that is the condition under which ~1 TB actually goes. **`ot-delete` should refuse any path beneath a directory carrying `.keep` or `.ot-keep-until`, today, before the next reclaim.**

---

## 9. DIE-SIZE GROWTH RISK AND REPLICATION OUTLOOK

### 9.1 S81 is already past the owner's numeric cap

Owner 12-09, verbatim via COORD: *"S81 combined die candidate 33.90 × 26.53 mm accepted (**limit 34 × 28**)."* Owner 12-08, verbatim: *"the reticle size is not a hard limit, you should grow it if needed."*

EXTRACTED, `S81-LANE.md:328,556`: the **current plan of record (q6c, 3f554b071d84)** is **34,240.32 × 25,980.48 um = 34.240 × 25.980 mm**. That is **240 um over the 34 mm X limit** the owner accepted. EXTRACTED `:566`: the upper-bound growth sum is x +332.64 um, y +319.68 um → about **34.573 × 26.300 mm** (ESTIMATE, upper bound, and the lane labels it so).

**COORD has not flagged that the plan of record exceeds the accepted X cap, and has not asked the owner to reconcile the two statements.** They are reconcilable — "not a hard limit" plausibly governs — but 34.240 is a published fact and 34 × 28 is a published limit, and only the owner can say which binds. R75 names this as "oversize integration width; no composed approved replacement in evidence" (P29, Open · High). Y has 2 mm of headroom, so the risk is confined to X.

KV: EXTRACTED, the KV constraint is "within the reticle 26 × 33" and I found no KV outline today exceeding it. The KV slot shrink to 1278.72 um for `io_cor`, `io_cor_v1`, `hub_Ei` stands (owner 12-12), with no rebuild at 1494.72.

### 9.2 Replication outlook per die (ESTIMATE, from the family grouping in §2.2)

| die | routed | open | families in the open set | outlook |
|---|---|---|---|---|
| **HEAD** | 32/32 | **0** | — | Stage 1 complete. Sign-off is the exposure: 15 of 29 signed carry a real DRC marker, and `hd_lep0N` (1,522 markers, 76 real) still owes an old-stack reroute. |
| **QC** | 195/195 | **1** | `sle_ctl` | Stage 1 is one unit from complete, and that unit has 4 jobs across 2 lanes and a 3-day-stale COORD note. Sign-off exposure is the worst on the board: **120 of 175** signed carry a real marker. |
| **KV** | 156/177 | **21** | `kv3_pv` **13**, `kv3_pc` 4, `kv3_hg` 2, 2 hubs | One routed `kv3_pv` example replicates to 13. KV has the best DRC position (proven 44, unknown 1) — it is measured. The 5 old-stack reroutes are KV's. |
| **S81** | 423/474 | **51** | 19 families; top four hold 27; columns 11; leaves 5 | Four routed examples close 27. The 11 columns are blocked on two core layouts with no owner (§3.1). DRC position is the worst: **7 proven of 423**, 106 unknown, 12 swept. |

**ESTIMATE: 6 examples close ~44 of 73; the residual 29 is concentrated in the columns (11, ownerless) and S81 singletons.** The owner's example-first rule is the right lever and it is being under-used: EXTRACTED next-action text on `kv3_hg_v1__r889141819` and `kv3_hg_v3` reads *"siblings wait for the example `kv3_hg_v1p5` (owner rule)"* — correct — while 18 units run duplicate arms in parallel (§6.2), which is the opposite.

---

## 10. PREVIOUS REVIEW ITEMS NOT DONE

EXTRACTED from R75's "Prior-review disposition register" (04:25 PST today), **39 rows**, counted by me:

| status | rows |
|---|---|
| **Resolved** | **1** (P19, and only "for named leaves") |
| Partial | 19 |
| Open | 13 |
| Unverified | 2 |
| Worse | 1 (R72 P1 / R73 F19 / R74 G16 — SIGNED-DRC-SWEEP2 pin-scan coverage) |
| Relapsed · **Critical** | 1 (P25 — DISK-RECLAIM-R2) |
| Regressed · **Critical** | 1 (P28 — FLEET-OPS-R, fairshare retired but a different disk mechanism froze a container) |
| closed-with-partial-successor | 1 (P13) |

**One of 39 resolved. Three Critical. Twenty-one High.** And of the three worst, I can confirm two have moved again *since* R75 was written 1.5 hours ago: P25 relapsed a second time (epyc10 316 GB → 94 GB, §8.1) and the disk failure has now taken down `ot-tools-follow` (§8.2), which R75 did not have.

Items I independently confirm as still open, with fresh evidence of my own:
- **P17 / F37 / G42–G43 (Open · High · COORD):** "Execution owners, plan-row owners and published owner IDs disagree" — confirmed: 14 GAP-UNITS rows with empty `owner_original`, 11 awaiting COORD next-action text since 12-13, one lane name with a trailing space (§6.2).
- **P22 / F31 / G38 (Open · Medium · OPS-LANE):** "registries … do not identify a resumable responsible agent" — confirmed: two 0-byte lane posts (`S81-RESEAT-REAL2.md`, `KV-OVF-hg.md`) fronting live duplicated work (§8.3).
- **F30/F39 (Partial · Critical · DISK-EPYC10):** "expiry, conflicting deleters" — confirmed and worse: `.keep` protects nothing against the two deleters most likely to fire (§4.8).
- **C4 / F32 / G36 (Open · High · SIGNED-DRC-SWEEP2):** "repeated status still cites the same old newest result" — confirmed by the swept column: S81 12 of 423.
- **P3 (Partial · High · S81-COLMERGE-R2):** now worse than partial — the lane has stopped the thread and named no successor (§3.1).

---

## 11. THE TOOL-SNAPSHOT PROBLEM — how much of today's "landed" work is actually live?

This is the item where my brief's premise was closest to right and the mechanism turned out to be different and fixable.

### 11.1 There are two rt roots, and `rt/current` is not the one jobs pin

EXTRACTED, epyc10:

- `/srv/opentallas-scratch2/claude/rt/current` → `5bedadaebd82`, symlink **re-pointed 2026-12-16 10:48 UTC**; the tree itself was written 10:46 and contains only `tools/`, `physical/`, `rtl/` — **no git metadata and no release marker** (3 entries total). All 7 hosts point at the same `5bedadaebd82`.
- Jobs pin something else. EXTRACTED from live run logs: `ot-run: rt pinned for this unit: OT_TOOLSTALE_RT=/srv/opentallas-scratch3/claude/rt-data/07ece47e1873` and `.../09783a0f75a0` — a **different root**, `scratch3/claude/rt-data/`, holding **104 snapshot trees** on epyc10 (34 of them created today).
- **`rt-data/5bedadaebd82` does not exist.** The release name in `rt/current`, and in the `TOOLS (written by): release 5bedadaebd82` line of every published count, **names a tree no job can pin.**

### 11.2 Content comparison — I hashed the files rather than trusting the names

| file | `origin/main` sha256[:16] | `rt/5bedadaebd82` | `rt-data/89366b2ad51f` (newest, 10:39 UTC) | `rt-data/07ece47e1873` (02:56 UTC, pinned by a live job) |
|---|---|---|---|---|
| `physical/common_flow/failfast_rules.py` | `2635807401cfbb68` | **match** | **match** | `cb4ed8b2112ab566` — **differs** |
| `tools/autopilot/stage1_tally.py` | `f067928d…` (blob) / `e5099be8384a3b27` | **`e5099be8384a3b27`** | **`e5099be8384a3b27`** | `20ae12e20f3f0528` — **differs** |
| `tools/die_plan/odb_short_scan.py` | `cec803d79c1efb12` | **match** | — | `6504cd161f6e61c0` — **differs** |
| `tools/die_plan/adopted_plans.py` | present | **absent** | — | — |

Read this carefully, because it inverts the expected conclusion:

- **`rt/current` and the newest `rt-data` snapshot both equal `origin/main`.** The propagation chain works when it runs. The published count's `stage1_tally.py e5099be8384a3b27` is genuinely the main-HEAD tool.
- **`adopted_plans.py` is absent from `rt/current`** because PR #87 merged at **13:33 UTC**, after the 10:46 snapshot. Consistent.
- **The tree a live job actually pinned (`07ece47e1873`, 02:56 UTC) differs in all three files.** That job is running yesterday's `cong_classify` — i.e. **PR #47's NOT-CONGESTED fix is not in it** — and an older `odb_short_scan` and an older `stage1_tally`.

### 11.3 Quantified answer

EXTRACTED: **62 PRs merged today** (00:00–13:44 UTC). Merge times span 03:54 → 13:33 UTC. The newest `rt-data` snapshot is **10:39 UTC** and `rt/current` is **10:46–10:48 UTC**.

- **Newly launched jobs:** snapshots are cut every 5–10 minutes (34 today), so a job launched now gets main HEAD minus the last ~10 minutes. **Good.**
- **PRs merged after 10:48 UTC — #79 (12:29), #81 (12:59), #87 (13:33) — are in no tree on any host.** ESTIMATE: 3 of 62.
- **Long-running jobs are the real exposure.** The pin is taken at unit start and never refreshed (owner rule 14 requires full rt snapshots, which is why). EXTRACTED from BLOCKERS/GAP-UNITS, the live set includes `kv3_hg_v1__r889141819` at **30.1 h and 15.9 h** route CPU, `col_h9_r2__t1__…` at 11.1 h, and 18 units whose `first_seen` is **2026-12-07**. ESTIMATE: every job older than ~3 hours is running a tool tree that predates today's cong-class, short-scan and delete-guard fixes, and jobs older than a day predate most of this week's.
- **And since 05:57 PST the chain is broken outright.** `ot-tools-follow` is failing on disk (§8.2, `79 GB free < 100 GB … nothing written`). **ESTIMATE: nothing merged after ~10:48 UTC today will reach any host until the hub frees ~21 GB** — and pruning cannot free it because 14 rt trees are pinned live.

**Answer to "how much of today's landed work is actually live": for jobs launched in the last three hours, essentially all of it; for the ~25 live jobs that carry the 73 open units, little to none of today's and none of the last three PRs; and from 05:57 PST onward, none of it reaches anywhere.** The defect is not the pinning design — pinning is correct and owner-mandated. The defects are (a) `rt/current` and `rt-data` are two unreconciled namespaces and the published release name exists in neither of the trees that run, (b) there is **no provenance marker inside a release tree** (no commit sha, no manifest in `rt/5bedadaebd82`), so no job can report which commit it ran, (c) only **4 of 253** recent run logs on epyc10 record the `rt pinned for this unit` line at all, so the pin is not auditable after the fact, and (d) the propagation service has a hard disk dependency with no degraded mode.

---

## 12. WHAT I WOULD DO, IN ORDER

1. **Free 275 GB on intel2 and restart `ot-tools-follow`** (§8.2 — not 25 GB; the failing check is a 10 % test on a 3,520 GB filesystem). Until then no merge reaches the fleet. Then check `signed-store-ingest` against epyc10 and re-run the counter — EXTRACTED: signed has been exactly 411 for **24 of 24 publishes today**, unchanged since 2026-12-15 23:05, and a dead ingest of the busiest host is the leading candidate.
2. **Ask the owner the sign-off-definition question** (§2.3) with the recommendation that Dec 31 means the strict number, and attach the 184-unit marker list. This is the only question on the board that changes what "done" means.
3. **Name an owner for the two S81 core re-hardens** (`dsfd_node_NNfd`, `ot_s81_sstn_base566`) and stop the seam-merge ladder (§3.1). Eleven columns and ~170 waiting column types sit behind it; the current owner has written that it will not do the work.
4. **Fix the dispatch, not the capacity:** 23 open units with zero jobs, 18 with two to seven (§6.1, §6.2). Collapse the duplicates to one arm each and start the six family examples (§2.2, §9.2).
5. **Make `--coord` required and refuse to publish on any `absent` input hash** (§1.3); commit the published header every run (§1.2); compare input-hash sets, not timestamps, between publishes (§1.4).
6. **Make `ot-delete` refuse any path beneath a `.keep` / `.ot-keep-until`** (§4.8), and decide the two questions DISK-EPYC10 deferred to COORD and COORD left open.
7. **Run `tools/` tests in CI** — 4,861 files, zero executed (§4.4). Even `tools/die_plan` alone, on changed paths only, would have caught several of today's 62 merges.
8. **Retire the five self-disproved blocker rows** (§6.3) and clear the 11 three-day-stale "COORD next action text to follow" cells.
9. **Open a `COORD-CORRECTIONS.tsv`** and backfill today's eight (§5.1). An uncorrected relay is how a false premise reaches three lanes.
10. **Kill PID 1654932 on intel2** (§4.7) and grep the fleet for sibling `2>/dev/null` watch loops on paths that do not exist.
11. **Give `cong_classify` the one-line cross-check** (`total = max(total, sum(layers.values()))`) and stamp a commit sha into every rt release tree (§4.2, §11.3).
