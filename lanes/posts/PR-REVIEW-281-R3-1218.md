# PR-REVIEW-281-R3-1218 (independent, read-only)

Head verified with gh: #281 = 548d17266fa9c03f89e1cd6a4f13da1347b5da69 (OPEN; main merged in, carries #282). Path-limited git archive in one per-task dir (deleted at the end); synthetic kits with the repo fixture; no live kit. Tests: the four kit_resume suites 36 passed.

## VERDICT: APPROVE (the safety-direction hole of round 2 is closed; three limits to record, one claim of the PR that does not hold in the Tcl bracket form)

### Round-2 hole and the new reference logic (reproduced)
`PLACE_DENSITY = $(OT_GRT_ABORT)` with the knob changed: `start=place`; `CTS_ARGS = ${OT_GRT_ABORT}`: `start=cts`; a bare name in a value, `$(call f,$(N))`, `$(N:%=x%)`, `$(if $(N),a,b)`: `start=place`; a two-hop chain place <- cts <- N: `start=place`; a grt variable reading the knob keeps (`start=grt`); the longer `OT_GRT_ABORT_ITER` and the suffix `X_OT_GRT_ABORT` are not mentions (keep); the reverse (changed place variable referenced by a grt variable): `start=place`; a reference through an UNCHANGED `define` block or `ifeq` line: discards everything (free-form line check); a cycle `A=$(B), B=$(A)` terminates (keep, unrelated) and a cycle through the knob (`N`, `A=$(N)`, `PLACE_DENSITY=$(A)`) discards. A comment line mentioning the name is ignored; a trailing comment on a place variable that mentions the knob discards (conservative direction). Earlier probes unchanged: eval/backtick/`${}`/continuation, target/pattern-specific, unexport, define, unknown OT_ variable, place-variable change, stamps written after the run are all as before.

### Findings
1. **LOW-MEDIUM: the stamp-glob fix fails in the very form the PR names.** `_GLOB_RE` includes `]` in the matched token, so in Tcl `[glob /work/stage1_fast.*]` it extracts `/work/stage1_fast.*]`, whose basename never matches `stage1_fast.on`. Reproduced: a hook `foreach f [glob /work/stage1_fast.*] { source $f }`, `stage1_fast.on` edited after cts: `start=grt` (kept; should be cts). `drop_fast_stamps` itself returns the file list without the stamp. Exact-name references work (edit -> cts), and a generic unnamed file read by glob is already a full discard (control `data.txt`), so only the stamp names are affected. Fix: strip a trailing `]`/`)` from the glob token (or exclude `]` when it is the last character); the PR's glob test evidently uses a form without the closing bracket.
2. **LOW (limit, record it): computed variable names.** `K = ABORT` then `PLACE_DENSITY = $(OT_GRT_$(K))`, with `OT_GRT_ABORT` changed: kept (`start=grt`); the changed name never appears literally in any unchanged value. Needs name construction through make; document next to the closure.
3. **LOW (cost): the closure is cubic in the number of variables.** A pure chain `V0 = $(N)`, `V1 = $(V0)`, ... changed at the end: 100 variables 0.07 s, 300 variables 1.5 s, 600 variables 18.6 s. It terminates (a worklist adds each name once). Real configs are tens to low hundreds of lines; an index name -> referencing variables would make it linear.

### Mutants (mine, 12, the four kit_resume test files)
RED 10: lookahead dropped, whole-word dropped, closure not transitive, stage taken for the changed variables only, skip-already-affected removed (hangs: killed by timeout), stamp glob match disabled, basename cut removed, whitelist allowing `$()`, unknown ORFS default changed to grt, plus the earlier-round survivors. INERT 2, both equivalent: dropping the lookbehind (a suffix would only over-discard), and scanning the OLD instead of the NEW value of the referencing variable (it is unchanged by definition, old == new).
(A mutant of mine left the file half-restored once when my own harness timeout fired; I re-extracted the head file before re-running, so every number above is against the pristine head.)

### Pre-existing failure
`test_stage1_resume.py::test_launch_queues_the_new_client_then_stops_the_old_unit` FAILS on current origin/main (3797eb64d2ee) and on this head alike (same assertion): pre-existing, not caused by #281.

Not reproduced: the 461-pass count (I ran the four kit_resume suites plus the one failing test on both trees). No count, ledger or live-state effect.
