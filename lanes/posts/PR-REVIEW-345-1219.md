# PR-REVIEW-345-1219

PR #345, head 43823d8fa6ac82b34573f3d763836ebee8b5e9aa: PINTRACK plan-gate class (blocking) plus kit preflight `macro_pin_track`. Read-only. Path-limited archive of tools/die_plan, tools/autopilot, tools/fleet and physical/common_flow in scratch (deleted afterwards). Real kits and the plan of record were read over ssh from epyc13 and intel2 (read only, copied to local scratch).

## Verdict: REQUEST-CHANGES at 43823d8fa6ac (one small required fix, F1; everything else is non-blocking)

The rule is derived from LEF pin shapes, orientation and the grid, not hard-coded. It refuses the real t9 and passes the real t1 and the plan of record. The blocker is that the kit check is not fail-closed against the very hand edit it was written for: a `macro_place.tcl` line the parser does not match is silently skipped.

## Findings, ranked

**F1 (required): the macro_place.tcl parser fails open on unparsed lines.**
- `_PLACE` needs `-macro_name NAME -location {x y}` in that order, with `-orientation` directly after the location. Anything else is dropped without a trace. If no line matches, `kit_errors` returns `applies=False` with no error. If some lines match, the others are just not judged.
- I made the t9 macro_place.tcl differ from the original only in the xrt1 line, with the same off-track y 97.356:

| Edit to the xrt1 line | Result |
|---|---|
| `-orientation` before `-location` (valid Tcl, OpenROAD takes options in any order) | PASS |
| `-location [list x y]` | PASS |
| `-location "x $var"` | PASS |
| unbraced name | refused (correct) |
| intended format | refused (correct) |

  The incident was a hand-edited macro_place.tcl, so these edits are the ones that most need judging.
- With `-exact` before `-orientation`, the orientation is silently read as R0. That also gives a wrong verdict for MX / MY macros.
- A `macro_place.tcl` that is absent while config.mk names it also passes (`applies=False`).
- Fix: count `place_macro` tokens in the file against parsed lines and error on any difference ("N place_macro lines, M parsed: NOT checked"). Make an absent file an error when `MACRO_PLACEMENT_TCL` is set. Parse options order-independently.

**F2 (medium): plan gate is not fail-closed for missing LEFs.**
- The plan gate says `WARN PINTRACK-NOLEF` for a LEF that is not on disk.
- On the plan of record (33aebeb712b4, 353 types, 21172 hard cores) I could find 57 of the 78 distinct LEFs in the repo trees on intel2. The other 21 modules (3811 cores, mostly `dsfd_*`, `ot_s81_cfg7_seq*`, `ot_v41_*`) were not judged. The xrt1/xrt3 LEFs exist only under `/home/ubuntu/PIN-NORM/src` on intel2, not in the main tree or at git HEAD.
- If a plan gate runs in a tree without `view_eol_views_1130`, the t9-class defect passes with a WARN. The kit gate does fail closed, so this is defence in depth only. Consider counting NOLEF cores in the summary, or blocking when the core's module is known to carry M6/M7 signal pins.

**F3 (low-medium): test coverage gaps (mutation survivors).**
- Orientation coverage:
  - Only R0 and MX are tested.
  - Mutants for MY (y), R180 (y), R90, R270, MXR90, MYR90 and "unknown orient accepted" survive.
  - The kit side hits MY in real kits (the col kits use MY).
  - I checked these formulas by hand against DEF rotation and they are right, but nothing pins them.
- Fixture:
  - A SIZE W/H swap survives, so the fixture macro is probably square.
  - Survivors that are redundant with the parser filter: "all layers judged" and "judge layer filter dropped".
  - Not tested: a GROUND pin being skipped, the `MASK` RECT prefix, and `ADDITIONAL_LEFS` handling.
  - Not tested: the "pin_track.py not staged" branch in `kit_preflight`, and the plan gate's "checker crash gives FAIL" branch.
- Everything else I broke went RED (list below).

**F4 (info): the check is stricter than the router.** It judges the pin rect centre, not "a track inside the rect". It is correct for xrt1 / xrt3 (0.032-wide pins). A macro with a tall M6/M7 rect would be refused even if a track crosses it. No such macro in the sampled kits.

## Verification results

1. **Real kits and plan of record.**
   - t9_m11 (epyc13): refused, 1 error. `u_xr (ot_s81sl_xrt1 R0) at (475.308, 97.356): 2114 of 2114 M6/M7 signal pins on M6 off the M6 track grid (offset 0.048 um x2114) ... move y 97.356 -> 97.308 or 97.372`. The other 46 macros are fine. The masters come from the synthesized netlist.
   - t1_m11 at (440.748, 69.276): PASS, 2114 pins judged.
   - Plan of record 33aebeb712b4, whole plan, 57 LEFs on disk: 0 FAIL, and exactly 16 cores with M6/M7 signal pins judged (14 xrt1, 2 xrt3). Moving origin y to 97.2 turns xrt1 (t9, R0), xrt1 (t10, MX) and xrt3 (c3x t1, MX) to FAIL.
   - The plan of record's t9 xrt1 is itself on track: origin [475.2, 69.12] plus track_offset [0.108, 0.156] = (475.308, 69.276). The off-track y 97.356 existed only in the hand-edited kit macro_place, so the kit gate is the one that catches it.
2. **Orientations, by hand.** The xrt1 LEF has H = 164.16 and M6 pin centres at cy = 6.852 (cy mod 0.064 = 0.004). The tool matches my hand values:

| Orient | y | Pin centre y | (y - 0.032) mod 0.064 | Tool |
|---|---|---|---|---|
| R0 | 69.276 | 76.128 | 0 | on track |
| R0 | 97.356 | 104.208 | 0.048 | off, residue 0.048 |
| MX (H - cy = 157.308) | 69.276 | 226.584 | 0.056 | off, residue 0.056 |
| MX | 97.356 | 254.664 | 0.040 | off, residue 0.040 |
| MY | same as R0 for y | | | same as R0 |
| R180 | same as MX for y | | | same as MX |

   The R0 rule "origin_y mod 0.064 = 0.028" follows from the pin geometry (0.032 - 0.004), not from a constant. R90, R270, MXR90 and MYR90 follow the DEF rotation rules, checked analytically; untested (F3).
3. **No false refusals on real kits.** Resolved fully through RTL, with 0 M6/M7 signal pins to judge: hub_C (`KV-LANE/hubc_regen/kv3_hub_C`, 64 macros), a cfg7 column kit (84 macros, MY orientation), an S81 leaf kit (27 macros). All PASS. The KV `sys_c` and the HEAD `kit_elemA` kits in the snapshot are too trimmed to resolve, so I did not count them. Only S81 `xrt1` / `xrt3` carry M6/M7 signal pins among the LEFs I could see.
4. **Fail-closed, tested on a t9 copy with symlinks and one edit.**
   - Netlist or RTL unstaged: 47 "master not found ... NOT checked" errors, closed.
   - xrt1 LEF removed: "master not found ... NOT checked" (the netlist lookup is keyed on kit LEFs, so the message says master not found rather than "no LEF"); closed.
   - Unreadable macro_place.tcl: `PermissionError`. In `kit_preflight.run()` that is an OSError, which is caught and reported as FAIL, so it is closed.
   - Absent macro_place.tcl, and unparsed lines: open (F1).
5. **Real path.**
   - Plan gate: `plan_gate_pre.check` calls it unless `PINTRACK` is in `skip`; a checker crash gives `FAIL PINTRACK not checked`. The class is in `CLASSES` and not in `gate_policy.REPORT_ONLY`, so it blocks. `ot_build` and `bind_doom` run `plan_gate_pre`.
   - Kit: `kit_preflight.run('macro_pin_track', ...)` is blocking. `kit_wave` invokes `kit_preflight.py` with `--plan-dir` before launch. `pin_track.py` is in `signoff.KIT_TOOL_DEPENDENCIES` and `kit_flow_refresh.IMPORTED`, and a missing `pin_track.py` is an error.
   - Limitation: kits whose staged `kit_preflight.py` predates the PR do not get the check until refreshed.
6. **Mutations.** 37 mutants of `pin_track.py`, `kit_preflight.py` and `plan_gate_pre.py`; pass criterion is non-zero pytest exit.
   - RED (22): MX flipped wrong; residue tolerance huge, upper side ignored, always 0, ignores offset; M6 axis x; M7 axis y; POWER pins judged; plan_grid ignores die.layers; plan track_offset ignored; plan orient default ignored; plan NOLEF silently skipped; plan never reports FAIL; kit_tracks parse dropped; kit no-master not an error; kit no-LEF not an error; kit placed-regex orientation default; kit plan-master lookup off; kit netlist lookup off; kit off => no error; kit_preflight check unwired; plan_gate unwired.
   - Survivors (15): MY y flipped; R180 y not flipped; R90 swapped; R270 swapped; MXR90; MYR90; unknown orient accepted; GROUND pins judged; all layers judged; MASK prefix not handled; SIZE W/H swapped; judge layer filter dropped; ADDITIONAL_LEFS ignored; kit_preflight missing-pin_track passes; plan_gate crash swallowed.

## Suite
14 passed at the head.

Cleanup: scratch under /tmp/r345 removed apart from this file; local ref refs/r345 deleted. No writes to any remote host.
