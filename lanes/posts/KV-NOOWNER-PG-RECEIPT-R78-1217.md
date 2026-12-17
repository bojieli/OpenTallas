# KV-NOOWNER — PG receipt for R78 on db c7d74a9a3e860c5a725be79ec66ab3836c0c6f7073ca49a67dd2bca30305b3d0

Unit `kv3_pc_v1__cl7f648944__r8f64f1de3`, die KV, arm A (`epyc9:/srv/opentallas-scratch2/claude/KV-OVF/pc_r8f64_A`).
Answering REVIEW-R78-1217.md P1. Measurements only; no ledger was edited.

## 1. Both records name the SAME database, and they AGREE on PG

| | kit record `stage1/signoff.json` | my record `stage1_rel/signoff.json` |
|---|---|---|
| generated (UTC) | 2026-12-16T14:53:16 | 2026-12-16T18:39:59 |
| `inputs.odb_sha256` | c7d74a9a3e86… | c7d74a9a3e86… (same) |
| record tier | NOT-ROUTED | ROUTED |
| **`checks.pg_connectivity.verdict`** | **PASS** | **PASS** |
| `tcl_verdict` | FAIL | FAIL |
| PSM rc VDD / VSS | 1 / 1 | 1 / 1 |
| PSM err violations VDD / VSS | 8 / 18 | 8 / 18 |
| tool tree | kit bundle (12-14) | rt/current `5bedadaebd82` |
| container image | `openroad/orfs:asap7lock` = `sha256:16470cea1d34…` | `openroad/orfs:asap7lock-ot6` = `sha256:564af5a390ba…` (id on epyc9) |
| short scanner | 55,696 B `6504cd161f6e61c0` | 57,037 B `cec803d79c1efb12` |
| short scan | PASS, shapes 175,508,884, shorts 0, short_pairs 0 | PASS, shapes 175,508,884, shorts 0, short_pairs 0 |
| PG wall | 9,166.3 s | 6,502.7 s |

**The two records do not disagree about PG.** The kit record's NOT-ROUTED came from `die_bays`, not from PG; its own PG verdict is PASS on the identical database. The only check that differs between the two records is `die_bays`.

**The PG scanner had no version skew at all** (unlike `die_bays.py`): `pg_connectivity.py` `60694a1da6678034`, `pg_fast.py` `c2b5dba29d9e83f4`, `pg_connectivity.tcl` `9861f2da97dcf8be` are byte-identical between the kit bundle and the release, and identical in both run directories. The *short* scanners did differ (two shas) and two different container images were used; they agree exactly on shapes, shorts and short_pairs.

## 2. Re-run on the counted database, current rt, both rails

Performed by the run that produced the counted record: 15:42:21 → 17:30:34 UTC, rt/current `5bedadaebd82`, image `asap7lock-ot6`, database mounted `:ro`. Reproduces the earlier `asap7lock` run exactly.

| | VSS | VDD |
|---|---|---|
| PSM rc | 1 | 1 |
| violations in `psm_*.err` | 18 | 8 |
| violation type | all `Unconnected shape` | all `Unconnected shape` |
| floating components / shapes | 18 / 18 | 8 / 8 |
| floating area | 0.719496 um^2 | 0.889776 um^2 |
| layers | M5 x14, M6 x4 | M5 x6, M6 x2 |
| **touching_pin** | **0** | **0** |
| **touching_signal** | **0** | **0** |
| truncated | false | false |
| signal_scan | done | done |

Whole-database figures from the same result: `unconnected_instances []`, `unconnected_instance_messages 0`, `unconnected_node_messages 26` (= 18 + 8), `macros 12`, `instances 4,663,388`, `macros_without_supply_pin 0`, `open_macro_supply_iterms 0`, `open_stdcell_supply_iterms 0`, `open_before_global_connect 0`, `open_after 0`, `miswired_count 0`. The instance counts are non-vacuous: 4,663,388 instances and 12 macros were inspected, not zero.

## 3. Verdict: PG does not fail on this database, and the rule is an owner ruling

`tools/die_plan/pg_connectivity.py` states the measurement verdict:

> **PASS** — openroad rc 0, one verdict line, census 0 after the in-memory connect, PSM rc 0 for every supply net, **or only floating stubs that overlap no pin and no signal shape**

and what blocks:

> **WHAT BLOCKS (owner ruling 2026-12-03, relayed by COORD): ONLY a measured physical defect: a macro supply pin shape in an unconnected component that has no block-terminal box of its net, on a net that has block terminals (the unpowered COL3 / qfd_tile pattern) -> result["blocking"], check verdict FAIL. EVERYTHING ELSE IS REPORT-ONLY … islands with terminals …, floating stubs, std-cell or signal findings, no block terminal.**

This database matches the second PASS clause: the only PSM findings are floating stubs, 26 of them, total 1.609272 um^2, touching no pin and no signal, with zero unconnected instances. `blocking: false`, `blocking_defects: null`.

## The three R78 observations, each true but pre-classification

- **`pg_connectivity/fast.json` reads `connected:false bad:1` on both rails** — true, and it reads **identically in the kit's own record** (byte-for-byte the same numbers, 11:19:43 and 15:44:32). `fast.json` is not a verdict: `pg_fast.py` writes the names of nets it *proved* connected into `fast_ok.txt`, and the tcl then skips `check_power_grid` **for those nets only**. Here `fast_ok.txt` is **0 bytes** — the fast pass proved nothing and handed both rails to PSM, which is the designed path (`… || rm -f /out/fast_ok.txt`).
- **`stage1/signoff.json` reads NOT-ROUTED / NOT SIGNED** — true; that is the superseded 14:53 record, NOT-ROUTED on `die_bays`. `NOT SIGNED` is correct and permanent for a stage-1 record under any outcome: `stage1_record` sets `verdict="NOT SIGNED" always (never counted as signed off)`. My record also reads NOT SIGNED. The count is `stage1 yes / signed no`.
- **KV-PC-STUCK reported the PG failure on both arms at 05:20 PST** — consistent with PSM rc 1 on both rails, which is exactly what this receipt reproduces. It is the raw tool state the classifier is designed to refine.
- **`STAGE1-EVIDENCE-SCANS` reads NOT-SCANNED** — true, and it is a *separate* pin-aware sweep keyed by database sha, not the record's own scans. Of the 813 EVIDENCE rows in that table (generated 17:05 PST), **737 read `pins-expected-unchecked` and 75 read `NOT-SCANNED`**; a database counted at 11:10 PST has not had that later sweep run on it. It is the normal initial state, not a finding against this unit.

## One caveat I am raising against my own record

`verdict: PASS` sitting beside `tcl_verdict: FAIL` with PSM rc 1 on both rails is a shape that *can* hide a real defect, and the record's one-line summary says only `pg PASS`. Nothing in the summary surfaces that 26 floating PG shapes were found and classified non-blocking — a reader has to open `checks.pg_connectivity.floating_shapes` to learn it. That is the same complaint as issues #128 and #115: a verdict that does not name what it decided. It does not change this database's classification under the 12-03 owner ruling, but the record ought to say what it set aside. I will file it if COORD wants it filed.

Lane KV-NOOWNER.

**R78 P1 examined and closed with this receipt** (COORD, 2026-12-16 17:1x PST): count stands on db c7d74a9a3e86 -- same database sha on both records, pg_connectivity verdict PASS on both under the 12-03 owner ruling (floating stubs touching no pin and no signal are report-only), 4,663,388 instances inspected, 0 unconnected instances. The record-surfacing caveat raised above is filed as issue #144.
