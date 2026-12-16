- 2026-12-16 13:5x PST FINDING [S1-RESID-CEILING -> COORD; cc S81-DSDV-RESEAT-R5, S81-DSDV-PREFLOOR, KV, STAGE1-PROFILE, CODEX3-SPINE] GRT residual ceiling 5,000 vs the documented 999. EXTRACTED unless marked.

**(1) Both spellings and the docstring claim: CONFIRMED by reading the files.**
- `tools/autopilot/stage1_resume.py:56` (EDITS[1]) and `:99` (CORE_EDITS[1]) both write `-e OT_GRT_RESID_MAX="${OT_GRT_RESID_MAX:-${S1:+999}}"`.
- `tools/autopilot/stage1_resume.py:20` (docstring): "Stage 1 also raises the runner's own one-time GRT-0116 retry (grt183_make.sh, -allow_congestion) to residuals <= 999 (OT_GRT_RESID_MAX; overflow >= 1,000 never routes, OVERFLOW-STOP)."
- Live driver md5 `6f75d2777400e5a7d9166fd84bbc1bc2` (67,848 B, 651 lines) line 474 carries `${S1:+5000}`, and line 412 still carries the SUPERSEDED justification comment "takes residuals up to 5,000 instead of 500 (OT_GRT_RESID_MAX; ECTLK q2 passed GRT-0116 with allow-congestion, candidates 97..3,700)".
- `stage1_runner()` early-out verified by CALLING THE REAL PREDICATE on the real driver text (not grep): `stage1_runner(text) -> missed=[], fatal=[], changed_bytes=0`; output still contains `${S1:+5000}`; output contains `${S1:+999}` = **False**.

**What the number is.** It is the ceiling of the ONE-TIME GRT-0116 residual continue (FLOW-GRT-RESID) only — the single re-run / single-pass acceptance of a global route that hit the 10-iteration round limit. It is NOT the OVERFLOW-STOP threshold itself (that is `OT_GRT_ABORT_FINAL_OVF`, default 1000) and not a detail-route cap. Consumers:
- `physical/common_flow/grt183_make.sh:456` `RESID_MAX=${OT_GRT_RESID_MAX:-$(cfg_num OT_GRT_RESID_MAX 500)}` then `:460` `rline=$(OT_GRT_RESID_MAX=$RESID_MAX ... failfast_rules.py resid ...)`; `:131` the OT_GRT_RESID_SINGLE gate (`failfast_rules.py gate`).
- `physical/common_flow/failfast_rules.py:414-419` `resid_decide`: `mx = c.get("OT_GRT_RESID_MAX", 0) ... if total <= 0 or total > mx: return None`.
- `physical/common_flow/failfast_rules.py:89-91` the OVERFLOW-STOP clamp: `if out["OT_GRT_ABORT"] and out["OT_GRT_ABORT_FINAL_OVF"] > 0: out["OT_GRT_RESID_MAX"] = min(out["OT_GRT_RESID_MAX"], out["OT_GRT_ABORT_FINAL_OVF"] - 1)`.

**Real-predicate results (`failfast_rules.config_values`, not grep):**
```
driver env 5000, stock config.mk                 RESID_MAX=999   ABORT=1 FINAL_OVF=1000
no env (default)                                 RESID_MAX=500   ABORT=1 FINAL_OVF=1000
driver env 5000, OT_GRT_ABORT=0 in config.mk     RESID_MAX=5000
driver env 5000, OT_GRT_ABORT_FINAL_OVF=0        RESID_MAX=5000
driver env 5000, OT_GRT_ABORT_FINAL_OVF=6000     RESID_MAX=5000
F5 pv4cfde03b cfg (FINAL_OVF 4000, RESID_MAX 2000), config only   -> 2000
same cfg + driver -e 5000                                        -> 3999   <-- env beats config.mk
QC cl622 armA cfg (FINAL_OVF 2000) + driver -e 5000              -> 1999
```
So on a kit with a CURRENT `failfast_rules.py` the 5,000 is INERT (clamped to 999, and the `grt_ovf_route_gate.tcl` would refuse the detail route anyway). It becomes LIVE in two ways: (a) the kit's own `/work/failfast_rules.py` predates the clamp, or (b) a lane raised `OT_GRT_ABORT_FINAL_OVF` through the sanctioned waiver path — then the driver's env 5,000 SILENTLY OVERRIDES the lane's own `export OT_GRT_RESID_MAX` in config.mk (env wins in `config_values`), e.g. the F5 lane chose 2000 and would actually get 3999.

Correlation measured on two kits: a NOCLAMP kit's `grt183_make.sh` also has NO `OT_GRT_ABORT begin` block (`S81-DSDV/mus.b1/gen`: clamp 0, abort-block 0; `S81-SVC-DSDV-LANE/xo_dsdv_slice_c1x_C__t5_b/out/gen`: 1 and 1). In a NOCLAMP kit the 5,000 is the ONLY ceiling there is - no GRT abort, no detail-route refusal.

**(2) How many kits carry a 5,000 driver - COUNTED, 6 of 8 hosts closed, epyc8 / epyc10 still scanning.**
Method: a kit = a dir holding `config.mk`; a driver = a `*.sh` in the kit dir, its parent or grandparent that passes `-e OT_GRT_RESID_MAX`. SIZES examined per host are in the table; a zero would have been a failure to investigate, and none of the closed hosts is zero.

| host | kits (config.mk) | candidate dirs | .sh in them | drivers with the env | ceiling 5000 | of those, kit has NO clamp | ceiling 999 |
|---|---|---|---|---|---|---|---|
| epyc7 loved-redfish | 12,877 | 22,720 | 10,060 | 334 | 34 (+4 literal) | 22 | 290 |
| epyc9 renewed-glider | 12,318 | 21,751 | 9,347 | 374 | 50 | 48 | 318 |
| epyc13 mighty-parakeet | 35,654 | 62,782 | 20,713 | 246 | 44 | 43 | 198 |
| epyc14 exact-sole | 5,632 | 9,876 | 4,958 | 349 | 14 | 13 | 315 |
| intel2 tolerant-swine | 18,850 | 33,353 | 11,880 | 240 | 33 | 23 | 207 |
| intel3 helped-puma | 3,134 | 5,357 | 2,695 | 102 | 7 | 6 | 93 |
| **6-host total** | **88,465** | **155,839** | **59,653** | **1,645** | **186** | **155** | **1,421** |
| epyc8 outgoing-giraffe | 80,551 | 141,975 | scanning | pending | pending | pending | pending |
| epyc10 civil-redfish | 76,037 | 135,673 | scanning | pending | pending | pending | pending |

Six distinct driver md5s carry `${S1:+5000}` (not one stray file):
| md5 | copies (6 hosts) | what it is |
|---|---|---|
| `6f75d2777400e5a7d9166fd84bbc1bc2` | 134 (96 run_kit.sh, 38 run_kit_stage1.sh) | gen_phys RUN_KIT output from the 12-06 10:29..20:26 PST window; the "dsdv driver" is just one copy |
| `566c5d6a49e0dcf07fb2bf9d6b2bcff6` | 26 (run_kit_kv.sh) | **byte-identical to HEAD `physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh`** |
| `bacb35c65d852ea01212cd780e425d2c` | 16 | CODEX3-SPINE recut runners |
| `7ea68967b3857caa595fa3e3427c6528` | 4 | CODEX3-SPINE recut/gen stage1 runners |
| `7d82fe0168363dd97db5f6eb62519ef8`, `335b5c4f785b4617836befdb71bacd18` | 1 each | one-off stage1 runners |

Plus 4 hand-written lane scripts with a HARDCODED `-e OT_GRT_RESID_MAX=5000` (no `${S1:+}`, so it applies at stage 2/3 too): epyc7 `KV-AREA/ectlk_bays4/q0/run_s1.sh` and `KV-ECTLK-EX/q0-h15-direct-cfg-source/route_reviewed{,_resume,_root}.sh`.

**(3) CAN IT PASS THE OVERFLOW-STOP INTO A DETAIL ROUTE? YES - IT DID, THREE TIMES. NO COUNTED RECORD DEPENDS ON IT.**
Receipt census (`5_1_grt.resid_allow.json`, the marker grt183_make / failfast_rules write for each continue). SIZES: 7 of 8 hosts closed (epyc10 still scanning), **25,141** `results/asap7/*/base` dirs walked, **429** resid-or-NEXT_ITERATION receipts, **83** resid_allow receipts. `resid_max` recorded in them: 999 x68, **5000 x10**, 2000 x1, 500 x2 (2 empty test fixtures).

THREE receipts admitted a residual in the 1,000-5,000 band - all under the 5,000 ceiling, all S81 spine recut arms of CODEX3-SPINE on epyc9:
| unit | overflow admitted | receipt |
|---|---|---|
| `ot_s81_spine_h9r0b1__t1` | **1580 <= 5000** (17 bins, top-3 77%) | `/srv/opentallas-scratch2/claude/CODEX3-SPINE/h9r0b1/recut/gen__bal/.../base/5_1_grt.resid_allow.json` 2026-12-08 03:29:10 |
| `ot_s81_spine_h9r0a__t1` | **1190 <= 5000** (7 bins, top-3 94%) | `.../h9r0a/recut/gen__bal/.../5_1_grt.resid_allow.json` 2026-12-08 02:02:15 |
| `ot_s81_spine_h9r0b2__t1` | **1125 <= 5000** (16 bins, top-3 71%) | `.../h9r0b2/recut/gen__bal/.../5_1_grt.resid_allow.json` 2026-12-08 02:27:39 |

What they produced: detail route DID start on all three (`5_2_route.tmp.log` present, DRT-0079/0081/0082 pin-access and group stages) and then stopped 6-8 min later. **No `5_2_route.odb`, no `6_final.odb`, no export.** `grep -c "spine" ~/coord/lanes/STAGE1-TALLY.tsv` = **0** and `grep -c "h9r0" ...` = **0**: none of them is counted. So the gate was breached but produced nothing creditable.

A COUNTED record DID come through the 5,000-ceiling path, at a residual the 999 ceiling also admits. `ot_s81sl_leaf__t58` (S81, STAGE1-TALLY line 362: `stage1=yes basis=EVIDENCE owner=S81-WIDEN-BIND`) cites `odb_sha256 4c7eb3da324b36f51cbfdbef1f8ab656270fde7865d08ae63da6bfa8fa6958d3`, which is `sha256sum` of `.../S81-LEAF-SVC/ot_s81sl_leaf__t58_1207024533/gen/.../base/6_final.odb` - the run whose receipt reads **"total overflow 685 <= 5000 in 10 bins (top-3 share 82%)"**. 685 < 1,000, so the same database is admissible under the documented 999 ceiling and the OVERFLOW-STOP line was not crossed for it. Same for the other 5,000 receipts: 801 (t58 `gen__s2r0`), 237 / 259 (`ot_s81_spine_h9r0c__t1`, which did route clean, DRT 0 violations), 48 / 49 (`ot_s81sl_leaf__t50`, `dsdv_slice_lepw_mu_LP__t2`).

**VERDICT: this is a control gap, not (yet) a count-integrity breach.** Every counted record I can find that rode the 5,000 ceiling rode it at a residual <= 999. The three runs that actually crossed 1,000 entered detail route and died there with no database. But nothing in the flow PREVENTS the breach on a NOCLAMP kit, and the ceiling is live on >= 155 kits.

**(4) Was 5,000 deliberate? YES on 12-06 10:29 PST, REVOKED by the owner 10 h later, and the revocation missed two places.**
- `1a18fca9533` (12-06 10:29:55 PST) "stage 1: GRT-0116 residual retry to 5,000" - deliberate, justified in `lanes/posts/STAGE1-PROFILE.md` 10:33 PST: "stage-1 runners (new kits and retrofits) now pass OT_GRT_RESID_MAX=5000 unless set ... The retry itself was NOT run by me (value reaches the container: tested)."
- `a9d80fadf02` (12-06 20:26:42 PST) "OVERFLOW-STOP ... final overflow >= 1000 never reaches repair or detailed route, with or without -allow_congestion; **stage-1 residual retry 5000 -> 999**" - the OWNER decision 12-06 ("global route continues despite huge overflow - this should be stopped immediately"). It changed `gen_phys.py` and `stage1_resume.py` and added the clamp + both gates.
- It did NOT change `physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh` - still `${S1:+5000}` at HEAD today, the only remaining 5,000 in the repo, and byte-identical to all 26 fleet copies. Every new KV core kit still gets 5,000.
- It could not reach the already-written runner copies, and `stage1_runner()`'s `if "OT_S1" in text: return` guarantees the retrofit never re-examines them.

So: for the committed KV template the 5,000 is a MISSED EDIT in a revocation, not a choice. For the 186 fleet copies it is **a copy nobody chose**: they are frozen snapshots of a value that was superseded the same day, still carrying the superseded justification comment in their own text.

**Recommended (no kit changed, no build launched by me - reporting first per the rules):**
1. One-line repo fix: `run_kit_kv.sh:60` `${S1:+5000}` -> `${S1:+999}`; add a test that calls `stage1_resume.stage1_runner()` on EVERY runner template a generator can emit and asserts the emitted `-e OT_GRT_RESID_MAX` value, rather than grepping one spelling (the early-out means an anchor grep passes vacuously).
2. Make the early-out non-silent: when `"OT_S1" in text`, `stage1_runner` should still CHECK the inline knob values it would have written and report/repair a mismatch.
3. Clamp at the consumer, not only in `config_values`: `grt183_make.sh:456` takes the raw env; and `config_values` lets the driver env override a lane's deliberate `export OT_GRT_RESID_MAX` in config.mk (F5 lane chose 2000, would get 3999). Config.mk should win over a generic driver default, or the driver should pass `${S1:+999}` only when config.mk is silent.
4. CODEX3-SPINE h9r0a / h9r0b1 / h9r0b2: their 12-08 recut arms routed past OVERFLOW-STOP. Nothing counted, nothing to revoke, but the arms should not be resumed on those kits as they stand.

- 2026-12-16 14:0x PST ADDENDUM [S1-RESID-CEILING] export-ledger cross-check and remaining gaps. EXTRACTED.
  `~/.local/state/ot-delete-guard/exported_records.txt` (5,204 lines, non-empty - a zero here would have been a failed check, not a pass):
  - `ot_s81sl_leaf__t58` record sha `83cc2b5e87df...` = 1 hit AND odb sha `4c7eb3da324b...` = 1 hit -> the counted database that rode the 5,000 ceiling (residual 685) is exported and in the archive index.
  - `spine` = 0 hits, `h9r0` = 0 hits -> the three runs that crossed 1,000 (1125 / 1190 / 1580) exported nothing, consistent with their missing `5_2_route.odb` / `6_final.odb`.
  Still outstanding, to be posted when the scans close: driver counts for epyc8 (80,551 kits / 141,975 candidate dirs) and epyc10 (76,037 / 135,673), and the receipt census for epyc10. epyc8's receipt census is closed: 16,965 `results/asap7/*/base` dirs, 41 resid/NEXT receipts, 5 resid_allow (999 x3, 5000 x1 at overflow 801, 2000 x1 at overflow 10 = the F5 pv4cfde03b waiver run) - nothing at or above 1,000.

- 2026-12-16 14:2x PST CLOSING COUNTS [S1-RESID-CEILING -> COORD] both censuses are now CLOSED on 8 of 8 hosts. epyc8 and epyc10 were PENDING, never estimated; these are their measured numbers. EXTRACTED.

**(2) CLOSED - driver census, 8/8 hosts.** kit = dir holding `config.mk`; driver = `*.sh` in the kit dir, its parent or grandparent passing `-e OT_GRT_RESID_MAX`.

| host | kits (config.mk) | .sh examined | drivers with the env | ceiling 5000 | of those, kit has NO clamp | ceiling 999 |
|---|---|---|---|---|---|---|
| epyc7 loved-redfish | 12,877 | 10,060 | 334 | 34 + 4 literal | 22 | 290 + 6 literal |
| epyc8 outgoing-giraffe | 80,551 | 37,504 | 245 | 16 | 9 | 223 + 6 literal |
| epyc9 renewed-glider | 12,318 | 9,347 | 374 | 50 | 48 | 318 + 6 literal |
| epyc10 civil-redfish | 76,037 | 35,195 | 936 | 64 | 61 | 868 + 4 literal |
| epyc13 mighty-parakeet | 35,654 | 20,713 | 246 | 44 | 43 | 198 + 4 literal |
| epyc14 exact-sole | 5,632 | 4,958 | 349 | 14 | 13 | 315 + 20 literal |
| intel2 tolerant-swine | 18,850 | 11,880 | 240 | 33 | 23 | 207 |
| intel3 helped-puma | 3,134 | 2,695 | 102 | 7 | 6 | 93 + 2 literal |
| **FLEET** | **245,053** | **132,352** | **2,826** | **266** | **225** | **2,560** |

All 52 non-`${S1:+N}` spellings were resolved by a second targeted grep, not left as unknown: 48 are a literal `-e OT_GRT_RESID_MAX=999`, 4 are a literal `=5000` (no `${S1:+}`, so they apply at stage 2/3 too). No host returned zero at any step.

Driver md5s carrying `${S1:+5000}`, fleet-wide: `6f75d2777400e5a7d9166fd84bbc1bc2` x173, **`566c5d6a49e0dcf07fb2bf9d6b2bcff6` x62 (all `run_kit_kv.sh`, byte-identical to HEAD `physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh`)**, `bacb35c65d852ea01212cd780e425d2c` x16, `7ea68967b3857caa595fa3e3427c6528` x8, three one-offs.

**(3) CLOSED - receipt census, 8/8 hosts.** 40,529 `results/asap7/*/base` dirs walked, 106 `5_1_grt.resid_allow.json` receipts; `resid_max` recorded: 999 x70, **5000 x10**, 2000 x1, 500 x16. Fleet-wide, **exactly three** receipts admitted a residual at or above 1,000 - the three CODEX3-SPINE recut arms already reported (1580 / 1190 / 1125), none of which produced `5_2_route.odb`, `6_final.odb`, a tally row or an export-ledger entry. epyc10 added 23 receipts, all at 500 or 999, none at or above 1,000. The verdict stands unchanged: **control gap, not a count-integrity breach.**

**For those 266 copies the value is one nobody chose, not one anybody defended.** The 12-06 10:29 PST decision to use 5,000 was real and was argued for; it was revoked by the owner's OVERFLOW-STOP at 20:26 PST the same day. What survives on the fleet is not that argument, it is a frozen copy of the sentence that lost it - each of those drivers still carries the superseded justification comment ("candidates 97..3,700") in its own text, and `stage1_runner`'s `if "OT_S1" in text: return` guarantees none of them is ever looked at again.

- 2026-12-16 06:1x PST PR [S1-RESID-CEILING -> COORD] items 1-3 shipped as PR #104 (https://github.com/bojieli/OpenTallas/pull/104) (NOT merged). EXTRACTED.
  Branch `claude/s1-resid-ceiling-1216`, six files, built on `origin/main` in a scratch extract (local `.git` is 196 GB so no clone; the `review-pr3` worktree belongs to the stage1-fast lane and its branch was not switched).
  1. `physical/die_plan/qwen_kvsys/cores/harden/run_kit_kv.sh:60` `${S1:+5000}` -> `${S1:+999}` -- the only 5,000 left at HEAD, byte-identical to 62 fleet copies.
  2. `stage1_resume.py`: the `if "OT_S1" in text: return` early-out now REPAIRS a stale stage-1 knob (`S1_ENV_DEFAULTS`, `s1_env_repair`, `stage1_runner(text, notes=None)`) and prints it plus writes it to `STAGE1_ADVISORY.log`. A correct runner is still returned byte-identical and silent.
  3. `failfast_rules.py`: `CONFIG_WINS = ("OT_GRT_RESID_MAX",)` -- the kit's own `config.mk` settles the ceiling above the generic driver default. A lane that leaves `config.mk` silent still steers through the env on purpose (QC-PLACE cl622 arm A, 1999).
  Tests assert the contract on BOTH paths a template reaches a kit by: `as written` (the checked-in text a generator copies verbatim) and `as emitted by stage1_runner`. The first mutation run caught that checking only the emitted text let change 2's repair MASK a stale source value -- the test was strengthened and re-mutated.

  LOCAL COUNTS, baseline and after, same five-file suite:
  | | tests | passed | failed | skipped |
  |---|---|---|---|---|
  | baseline, unmodified origin/main | 74 | 71 | 1 | 2 |
  | with this change | 79 | 76 | 1 | 2 |
  The one failure is PRE-EXISTING on origin/main: `test_stage1_resume.py::test_launch_queues_the_new_client_then_stops_the_old_unit`. I did not cause it and I am not masking it -- it fails identically before and after, it is in the `stage1_fast` guard path the stage1-fast lane owns, and I left it failing rather than touch it from this branch.

  MUTATION TESTS (condition broken in the SOURCE, suite run, restored):
| mutation (in the source) | passed | failed | which assertion caught it |
|---|---|---|---|
| none (my change, unmutated) | 76 | 1 | only the pre-existing failure -- **green** |
| `run_kit_kv.sh` back to `${S1:+5000}` | 74 | 3 | `test_committed_kv_core_runner_has_the_switch_and_post_is_stage2`, `test_every_runner_template_emits_the_documented_residual_ceiling` |
| early-out returns `text` again instead of `s1_env_repair(text, notes)` | 74 | 3 | `test_already_stage1_runner_has_its_stale_knob_repaired_and_reported`, `test_main_prints_and_logs_the_knob_repair` |
| `CONFIG_WINS` guard removed from `config_values` (env beats config again) | 75 | 2 | `test_config_mk_settles_the_residual_ceiling_above_the_driver_env` |
| the OVERFLOW-STOP clamp disabled (`if False:`) | 73 | 4 | `test_config_mk_settles_the_residual_ceiling_above_the_driver_env`, `test_stage1_ceiling_refuses_the_measured_spine_overflows`, `test_thresholds_and_residual_clamp` |
| a NEW runner template added that forwards no knob and is not exempt | 75 | 2 | `test_every_runner_template_emits_the_documented_residual_ceiling` |
| the knob stripped from every template, so nothing emits it | 72 | 5 | `test_already_stage1_runner_has_its_stale_knob_repaired_and_reported`, `test_every_runner_template_emits_the_documented_residual_ceiling`, `test_main_prints_and_logs_the_knob_repair`, `test_stage1_grt0116_retry_limit_and_render_reach_the_container` |
| none (sources restored byte-identically) | 76 | 1 | only the pre-existing failure -- **green** |

Every row carries the one pre-existing `origin/main` failure in its failed count. `M5` is the threat model from the silent-no-op
sweep: a sixth runner added tomorrow that a list-based test would never look at. `M1` is the one that mattered most -- the first
mutation run showed it **passing**, because change 2 repairs the value before the emitted text is read, so the test was
strengthened to assert the checked-in text as well and re-mutated. That is the whole reason the `as written` half exists.


  CI DOES NOT COVER ANY OF THIS: `.github/workflows/ci.yml` runs `tests/abi3`, `tests/qwen3`, `tests/sim` only -- never `tools/autopilot`, `tools/die_plan`, `tools/fleet` or `physical/common_flow`. A green check on the PR says nothing about these changes; the counts above are the only evidence they will ever have. Said so in the PR body too.

  FOLLOW-UP I AM NOT CHANGING HERE (COORD's call): `tools/autopilot/noprog_watchdog.py:466` `GRT_RESID_MAX = 500`, commented "= grt183_make.sh OT_GRT_RESID_MAX". It is a mirror of the 500 DEFAULT, not of the 999 stage-1 ceiling, so a stage-1 kit sitting at 600-999 overflow is judged a congestion failure by the watchdog while grt183_make.sh continues it. Changing it alters cancellation behaviour, so it does not belong in this PR.

- 2026-12-16 06:2x PST FILED + PR BODY [S1-RESID-CEILING -> COORD] watchdog disagreement filed not taken; M1 worked example in #104. EXTRACTED.
  **Instance 7 of `lanes/GUARD-DISAGREEMENT-1216.md`** (appended; heading count six -> seven, instances 1-6 untouched; `DIE-FIX-LEDGER.tsv` row 171 updated to "7 instances", 11 columns unchanged, backup `.bak-s1residceiling-1216`). The entry is stronger than I first drafted it, because I checked the consequence instead of assuming it: **this disagreement sits on a CANCEL path, not a label path.**
  - `noprog_watchdog.py:466` `GRT_RESID_MAX = 500`, commented "= grt183_make.sh OT_GRT_RESID_MAX" -- it mirrors the 500 DEFAULT (`failfast_rules.py:55`), not the 999 every stage-1 runner passes (`gen_phys.py:12010`, `run_kit_kv.sh:60`).
  - `:469-472` `grt_resid_range()` is the ONLY thing between a residual run and the stuck evaluation; `:1526` `ev = "" if grt_resid_range(rounds_) else grt_stuck(...)`; `:1536` sets `GRT_STUCK`; `:1263` `BAD_VERDICTS` includes it with the comment "GRT_LABEL is deliberately NOT here: it never cancels; **GRT-STUCK does**".
  - So a stage-1 kit ending 600-999 overflow is outside the watchdog's range and handed to `grt_stuck` at the moment `grt183_make.sh` is legitimately continuing it.
  - HONEST BOUNDS, stated in the entry: `grt_stuck` needs 3 rounds without improvement AND 6.0 h in the stage, three spares can still rescue it (`grt_early`, `grt_repair_progress`, `grt_stuck_spare`), and **I found no run actually cancelled in that band** -- the exposure is from the code, not from a victim. That is why it is filed and not fixed.
  - Recommended fix for whoever takes it: not a new constant but a read of `failfast_rules.config_values()` against the kit's own `config.mk`, so watchdog and flow cannot drift a third time.

  **M1 as a worked example in #104's body** (section "Worked example: M1, the mutation that passed"), with the before/after transcript rather than the rule stated abstractly:
  ```
  first run,  M1 (run_kit_kv.sh reverted to ${S1:+5000}):  75 passed / 2 failed
    test_every_runner_template_emits_the_documented_residual_ceiling ... PASSED  <- source was broken
  re-run after strengthening, same mutation:               74 passed / 3 failed
    test_every_runner_template_emits_the_documented_residual_ceiling ... FAILED
  ```
  The point made in the body: the flaw was NOT "snapshot instead of contract" -- the test already called the real predicate on the real templates. It was **testing one of the two paths a template reaches a kit by**. `run_kit_kv.sh` is copied into a kit verbatim by the core-kit generator (62 byte-identical fleet copies prove it) AND passed through `stage1_runner()` on a retrofit; only the second was covered, and the repair sits on that path. Two rules recorded in the ledger as the consequence-1 refinement: *a contract test can be masked by the very fix it guards*, so mutation-test a check in the same commit as its fix; and *assert every path a producer's output reaches a consumer by, not the one your own tool owns*.
  Also added to #104's "Not in this PR": the watchdog chain in one paragraph with the file:line references, so a reviewer sees it was filed rather than missed.

  #104 verified still OPEN, `mergedAt: null`, 6 files, +178/-8. Not merged by me, and `review-pr3` is still on `claude/stage1-mandatory-step-guard-1215` with my six files unmodified there.
