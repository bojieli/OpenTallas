# PR-REVIEW-281-R2-1218 (independent, read-only)

Head verified with gh: #281 = 165886c6b52205537f1c54a0b7d5bcc1217d5b7a (OPEN, base main). Path-limited git archive in one per-task dir (deleted at the end); synthetic kits with the repo's `kit()`/`put()` fixture; no live kit. Tests: config_vars + content + auto = 32 passed.

## VERDICT: REQUEST-CHANGES (one small remaining keep-after-change hole: indirection from an UNCHANGED line; my two earlier holes are closed)

### Closed (re-attacked)
- Make syntax in a changed value: `$(eval ...)`, `${...}`, backtick, `$(shell ...)` in the NEW or the OLD value, a trailing `# $(eval ...)` comment, backslash continuation: all discard (`#` in the whitelist does not hide a `$(`: the `$`, `(`, `{` characters are not whitelisted anywhere in the value, comment included). A plain trailing comment keeps; `A B` -> `A  B` keeps (a later-stage variable); `X = a:=b`, `-x=1:2` keep; `:=`/`+=`/`override export` parse.
- Non-assignment lines in old or new config: target-specific `foo: OT_X=1`, pattern-specific `%.odb: X=1`, `unexport X`, bare `export X`, `ifeq`, `include`, `define`: all discard. A target-specific line already in the baseline then changed discards.
- Stamps: only the exact names; a hook named `stage1_fast.on` or `abstract_exact.py.s1deferred` that config.mk names is an input (edit after cts discards to cts); other `*.s1deferred` names are inputs; the real stamps written after the run are ignored (keeps at grt).

### Still open
1. **MEDIUM (safety direction): an unchanged line that REFERENCES a changed later-stage variable.** Reproduced on a cts checkpoint: baseline `export OT_GRT_ABORT = 1` plus `export PLACE_DENSITY = $(OT_GRT_ABORT)`; change only `OT_GRT_ABORT` to 0: kept (`start=grt`) although PLACE_DENSITY changed meaning; same with `export CTS_ARGS = ${OT_GRT_ABORT}`. The whitelist only inspects the CHANGED values and the per-name stage map sees only `OT_GRT_ABORT` (grt). The reverse direction (a later variable referencing an earlier changed variable) is already right (`OT_GRT_ABORT = $(PLACE_DENSITY)`, PLACE_DENSITY changed: `start=place`). Fix: if any UNCHANGED value contains `$(NAME` or `${NAME` of a changed variable, treat the referencing variable's stage as part of the change (or just discard); cheap and in the same function. Real configs rarely do this; the failure is a stale placement.
2. **LOW: wildcard / glob references to a stamp name.** A hook `foreach f [glob /work/stage1_fast.*]` or config `$(wildcard /work/stage1_fast.*)` does not "name" the stamp, so a file with exactly the stamp name used that way is ignored after an edit (`start=grt`, should be cts). Needs the file to be named exactly `stage1_fast.on`/`abstract_exact.py.s1deferred` AND read only through a glob: contrived; document it in the docstring.

### Mutants (16, mine; the PR's three test files)
RED 11: allow backslash, allow backtick, `fullmatch`->`match`, old-value check dropped, GATE branch dropped, unknown ORFS default (grt), old-value fallback for removed variables, stamp named-check removed, guard-block strip removed, `drop` disabled, plus the earlier-round survivors now red.
INERT 5: (a) whitelist allowing only `$` or only `(` alone (equivalent: both are needed for `$(`; the realistic mutant allowing both is covered through `${`/backtick), (b) **plain check on the NEW value only** (old value ignored): no test has an old value with `$(` and a plain new value (I verified the real code discards it, so this is a test gap), (c) the free-form-line check on the OLD side only and on the NEW side only (each alone green: tests only cover a line present on both sides or in the new file), (d) an extra `.on` suffix in the candidate list (equivalent: the exact-name filter still decides).

Not reproduced: the 438-pass / 1-fail claim (I ran the three kit_resume suites). No count, ledger or live-state effect.
