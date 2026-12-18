# Review PR #293 (ot_build: forward the R8 pin to land_r8_derive.py check) -- VERDICT: APPROVE at head 275b1c0103d80d32fe54b33807ea62abfc8b5d2e (OPEN); two non-blocking notes
Read-only; path-limited archive in one per-task dir (deleted at the end); epyc14 read over `ssh -T` (find, diff only); nothing killed. 19/19 tests pass at the head (my run).
Diff: new helper _r8_pin_args() (returns [] without --r8-pin-pre, else --pin-pre PRE [+ --pin-extra N]) used for `land_r8_derive.py check` and for r8_refresh (the refresh branch is the same expression as before, moved into the helper); on a `PIN MISSING` BuildError with no pin given the message gets a hint line naming --r8-pin-pre / --r8-pin-extra.

## Private patch on epyc14 (SIGN-QC-HEAD-R2/stm1_rebuild/otb/ot_build.py) vs the PR
diff against the rt copy it was cut from (rt/78581ab14ce5): exactly two changed lines at the check call: `pin = (["--pin-pre", a.r8_pin_pre] + (["--pin-extra", a.r8_pin_extra] if a.r8_pin_extra is not None else [])) if a.r8_pin_pre else []` and the check argv `... + pin`. Same expression and same semantics as the PR's helper for the check (and the refresh already carried it). The PR adds only the shared helper and the hint (no behaviour difference for the lane).

## (1) real land_r8_derive.py + pin_r8_v2.py on a small fixture (built with r8.write_pads, 12 slices dvs_<s>.u_core.u_sub.u_ctl r_d lanes + an su-lane sink; pinned table made with pin_r8_v2.apply_pin(..., extra 2))
- Pinned table, no pin flags: `LAND_R8 PIN MISSING ...` rc 2 (the PR then adds the hint, tested).
- Right pre + --pin-extra 2: rc 0 (`DERIVED ... changed 0`).
- WRONG pre table (su-lane pads differ): rc 1, `LAND_R8 STALE ... STALE u_su.x[0:7]: pad 3->1, landed 8->6`: the real check does not pass it silently.
- Right pre, WRONG extra (0 for a table pinned at 2): rc 1 STALE on the slice lanes. Negative extra: rc 1 STALE. Non-integer extra ('abc'): argparse error, rc 2. Pre path with spaces: works (ot_build passes a list argv, no shell).
IMPORTANT nuance for the flow: rc 1 from the check means 'STALE' to ot_build (ok=(0,1)), so a wrong pre/extra is NOT a stop: the stage proceeds to r8_refresh with the same (wrong) pin and re-pins the tables with it (in place for an unsealed lane tree, else into the overlay). The wrong pin is then self-consistent and the next check passes. Before the PR a pinned table always died at PIN MISSING; now an operator's wrong flags are 'healed' into the tables (the table note records the extra used). Acceptable only if the flags are treated as authoritative; the stage input stamp includes the pin (G.Input.value('pin', ...)), so the rebuild is at least keyed on them.
- A pre table that is missing or unusable (path does not exist; a pre without the members the pin needs): land_r8_derive.py check crashes with a Python traceback (FileNotFoundError / KeyError) and exits 1, which ot_build also reads as STALE; the refresh that follows then crashes too, so the stage still stops, but with an r8_refresh error instead of a clear 'bad --r8-pin-pre'. Suggest check returning 2 on those errors (or ot_build requiring the 'LAND_R8 STALE' line for rc 1).

## (2) argv unchanged without the flags
`test_r8_pin_absent_argv_unchanged` passes on both head and main (stub tools log the argv: `derive check --table X`, no --pin). Running the 4 new tests against main's ot_build.py: the absent-argv test passes, the other 3 fail (the forwarding, the hint, the mismatch): the tests are not vacuous. diff main vs head ot_build.py: 18 changed lines, all in run_r8 / the new helper.

## (3) flag value handling
List argv, no shell: paths with spaces fine; values are passed as strings to argparse(type=int) of the check and of r8_refresh: non-integer rejected by them (rc 2), negative accepted and judged by the table. `--r8-pin-extra` without `--r8-pin-pre` is silently ignored (helper returns []): the PIN MISSING hint then appears for a pinned table, which is the right pointer.

## (4) does the pin go to the check for dies WITHOUT a deliberate pin
Only when the operator passes the flags. land_r8_derive.py applies the pin to the derivation whenever --pin-pre is given, regardless of the table's note. Real fixture: a plain (unpinned) table checked with --pin-pre/--pin-extra 2: rc 1 STALE (`pad 0->2, landed 4->6`), i.e. the flags make the check say STALE and ot_build then refreshes the table WITH the pin, silently turning the pin on for a die that had none. Without the flags a plain table checks rc 0. Recommend the doc/help text say the flags are for tables whose note carries the pin, or have the check ignore --pin-pre when the table has no PIN_MARK note (or refuse).

## Mutants (10, tests = the 19): 8 RED, 2 SURVIVED (both equivalent)
RED: helper returns []; check gets no pin; refresh gets no pin; --pin-extra dropped from the helper; hint never raised; hint text without the flag names; pin forwarded from extra alone (breaks absent argv and hint tests); pin placed before the subcommand. SURVIVED: --pin-extra forced to '0' when absent (same as the check's default 0); hint also raised when a pin WAS given (the check cannot print PIN MISSING when --pin-pre is given).
Not run: a full ot-build run against real kits; r8_refresh on a real table.
