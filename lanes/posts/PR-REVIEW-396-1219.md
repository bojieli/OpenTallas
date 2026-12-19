# PR #396 review (tools/die_plan repair_gate: restore + gate5)

Reviewed head: 57fd7e068882335c619553d29f122c6d567f4e34 (head did not move). Reviewer scratch: $CLAUDE_JOB_DIR/tmp/pr396 (own subdir).

## Verdict: APPROVE (no blocker; two non-blocking hardening requests)

## Checks
1. Port vs the lane's real scripts (intel2 .../a_restore_gate5/restore_types.tcl, base_types.tcl, netcount.py, chain_c1f.sh):
   - restore Tcl is byte-identical in logic to restore_types.tcl: same `ne {96}` continue (nets whose base type is not exactly 96, including mixed "64 96", are skipped), same `$ty ne {64}` -> unchanged, same `lset a $j ROUTED` on newPath ops only, same length check, same post `ot_clk_wire_types == 96` check, same `write_db` only when bad == 0. Only change: `source` path now from env OT_CLK_FREEZE_TCL with default /dp/clk_freeze.tcl.
   - types Tcl identical to base_types.tcl (+ env var). netcount.py identical counting rules (special/PG skipped, >=2 conns, wired = getWire not None) + the NETS.txt listing.
   - chain_c1f.sh step-2 expression (signal equal, wired>=base, open==0) is reproduced exactly; PR adds two terms (listed nets present+wired, route log clean) as in the README.
2. GATE-5 verdict: terms signal_nets_equal, wired_not_below_base, open_zero, listed_nets_present_and_wired, route_log_clean; `ok` is the AND of all five. Exit codes gate5: PASS 0, FAIL 1, anything else (NOT_RUN) 2; restore: RESTORED 0, FAILED 1, else 2. A count that cannot be taken (no NETCOUNT line, bad JSON, docker failure, missing input) gives NOT_RUN, rc 2.
3. Tests: `pytest test_repair_gate.py` here (docker present, image openroad/orfs:asap7lock af971398d91e): 28 passed, 0 skipped (13 fake-docker + 15 real-image), 26 s.
4. Diff files: only 5 new files, all under tools/die_plan: repair_gate.py, repair_gate_netcount.py, repair_gate_restore.tcl, repair_gate_types.tcl, test_repair_gate.py. No existing file touched. Nothing in the repo calls the tools (grep clean).
5. Receipt: gate5 JSON carries base_sha256, db_sha256 (full 64 hex), image (12-hex id; verified equal to `docker image inspect` Id af971398d91e), counts, terms, verdict; `--out` writes it. restore returns base_sha256, in_sha256, out_sha256, image but only prints/returns it (no receipt file option). Tests assert the sha fields only by length / equality to RG.sha256, image only truthy.
6. Paths: default OT_CLK_FREEZE_TCL = /dp/clk_freeze.tcl unchanged. BUT the env var is not reachable from the CLI: it is only forwarded when the Python kwarg `clk_freeze=` is passed (used by tests); host OT_CLK_FREEZE_TCL is not forwarded into the container and there is no flag. Default image asap7lock, not the fleet's asap7lock-ot6 used by chain_c1f.sh (overridable via OT_ORFS_IMAGE / --image).

## Mutants (33 applied; every one run against the full 28-test file)
RED 28 / GREEN 5 (details below; GREEN ones are listed with assessment).

| id | mutation | result |
|---|---|---|
| ev1-ev5 | each term in `terms` forced True (5) | all RED (2 tests each) |
| ok1-ok5 | each term dropped from the `ok =` expression (5) | all RED (exactly the matching evaluate test; ok4/ok5 also the real-db test) |
| ex1 | PASS exit 0 -> 1 | RED |
| ex2 | FAIL exit 1 -> 0 | RED |
| ex3 | gate5 NOT_RUN default 2 -> 0 | RED |
| ex4 | restore unknown-status default 2 -> 0 | RED |
| ex5 | restore FAILED 1 -> 0 | RED |
| nr1 | `nb is None or no is None` -> `and` | GREEN: with one count missing evaluate raises TypeError (traceback, rc 1, no PASS): equivalent for safety but exit code becomes 1 (FAIL), not 2 |
| nr2 | gate5 missing-input guard off | GREEN: falls through to count_nets -> NOT_RUN, except a missing route-log path which would raise: defense in depth, near-equivalent |
| nr3 | no-count-line guard off | RED |
| nr4 | FAILED condition (cnt[2]>0 or no out) off | RED (3 tests) |
| nr5 | stale OUT not removed | RED |
| nr6 | K>0 leaves OUT | RED |
| lg1 | LOG_BAD regex replaced (first attempt hit the module docstring and was invalid; redone on the LOG_BAD line) | RED (2) |
| lg2 | route-log hits ignored | RED |
| tc1 | skip `lset a $j ROUTED` | RED (5) |
| tc2 | drop `ne {96}` continue | RED (4) |
| tc3 | write_db unconditional | RED |
| tc4 | length check off | RED |
| tc5 | post-attach type == 96 check off | GREEN: redundant with tc1/tc4 in the fixtures; the check has no test of its own |
| nc1 | unwired listed net not reported | RED |
| nc2 | missing listed net not reported | RED |
| nc3 | every net counted as wired | RED (4) |
| nc4 | special/PG nets no longer skipped | GREEN: no fixture has a PG/special net |
| nc5 | `conns < 2` filter off | GREEN: no fixture has a 1-pin net |

## Findings, ranked
1. (medium, non-blocking) Vacuous PASS corner: `evaluate` passes when both databases have 0 signal nets (base empty and db empty: 0==0, 0>=0, open 0), and passes when `--nets` is given but the file is empty (nets_listed 0) or when the out dict lacks the nets_* keys (`.get(..., 0)`). A truncated/empty pair of databases, or an empty NETS.txt, therefore credits. Verified directly: evaluate({0,0,0},{0,0,0}) is True. Ask: require signal_nets > 0, and when --nets is given require nets_listed > 0 and keys present.
2. (medium, non-blocking) OT_CLK_FREEZE_TCL is not reachable from the CLI (kwarg only); the lane's statement "now an env var" holds only inside the container. Either forward `os.environ.get("OT_CLK_FREEZE_TCL")` or document it as test-only.
3. (low) Untested terms: nc4/nc5 (what counts as a signal net), tc5, the nr1 exit-code mapping for a single missing count (a traceback exits 1 = looks like FAIL, never PASS).
4. (low) Default image `asap7lock` vs fleet `asap7lock-ot6`; callers must pass --image. Receipt records the image id so a wrong image is at least visible.
5. (low) restore with an empty/unreadable base types dump (types.is_file but 0 rows) returns RESTORED 0 and exit 0: same as the lane's real script (he_epc legitimately restores 0), but a zero-row types file cannot be told apart from "nothing to restore"; consider failing when the dump has 0 lines.
6. (info) Same-uid forgeability of sha/receipt is inherent; restore gives no receipt file.

Scratch: pr396 subdir only (delete done after this report; the parent job tmp is left untouched).
