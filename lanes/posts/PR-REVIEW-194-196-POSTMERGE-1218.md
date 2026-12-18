# PR-REVIEW-194-196-POSTMERGE-1218 (independent, read-only, synthetic data)

VERDICT: OK (no blocking defect; 3 low/medium follow-ups)

Verified with gh: #194 MERGED cc6dec63fd05, head 57fe8c3fa69; #196 MERGED 7ba8860a70fd, head 63e174edf99. Code read at those heads via path-limited `git archive` (tools/autopilot, tools/fleet, tools/die_plan, tools/explorer, physical/common_flow; 228 MB, deleted at end).

## What changed 8be84b76 -> 57fe8c3f
57 files, but almost all is main merged in (9 MERGE-QUEUE merges: archived-bytes, kv overlay, stn-src-hop, stage2_close, bind-doom, pad_keepout, ...). The PR's own commits are 4:
1. de9ff87581b "Bind GRT evidence to the routed design, log snapshot and signoff SHA": the probe moves into `checked_grt_layer(inp, odb)`. Needs inputs.kit + inputs.odb_sha256; the odb must be exactly run/results/asap7/<design>/base/6_final.odb, design equal to inputs.design; exactly ONE 5_1_grt.log in the kit; log and odb must have no symlink in the path; record schema + checked=yes + log_rel + log_mtime_ns EQUAL to the log's mtime_ns + log sha + config.mk/run_kit.sh shas equal and not newer than the log. Writer (`grt_layer_checked`) snapshots log+configs before and after the compare and writes nothing if they moved or if >1 log. `grt_layer_row` additionally requires record odb_sha256 == exported sha. grt_layer_table.ensure_file: header published by link of a complete temp file (fixes an empty-table first-row loss).
2. 5f6400415cc: record carries `final_odb_sha256` (sha of 6_final.odb, taken only if the final is not older than the log, with samestat+ctime stability across the hash); exporter requires it == exported sha. A GRT-only check or a later replaced db never labels a database.
3-4. main merges (57fe8c3 keeps the verified row writer).
Also in the 196 range (0c089636..63e174ed): grt183_make.sh now says NOT-RUN loudly (gate absent / old verb / crash) instead of silently; stage1_resume rejects non-literal MAX_ROUTING_LAYER; ot_m12_hold regexes tolerate trailing `# comment`; accept-record OSError -> hold stands. #196 itself adds no new tally logic beyond a main integration (the grt-layer-mismatch mark, keyed by odb sha, was already in 0c089636).

## Is the fix sufficient? YES. Attacks (all run, synthetic kits)
| attack | result |
|---|---|
| re-route rewrites log (different content), db older | refused (log sha) |
| re-route rewrites log with IDENTICAL bytes (new mtime) | refused (log_mtime_ns equality) |
| log newer than db / clock skew (log +1 s) | refused |
| db replaced by different bytes (cp, new sha in .so) | refused (final_odb_sha256) |
| db replaced by byte-identical cp without -p | attached: correct, same sha = same evidence |
| two exports from one kit (second db other sha) | second refused; one record can bind only the one final db |
| second design's log appears in kit | refused (single-log rule), design/sibling/outside/symlink cases refused |
| config.mk edited after the check | refused |
| record has no final sha (GRT-only, old final present) | refused |
Clock skew cannot matter: every comparison is mtime_ns of two files on the same kit filesystem or a sha, never wall clock. The only fail-direction is closed (no row).

## Tests
- Ran: test_grt_layer_table_1217, test_grt_layer_gate_1217, test_grt_layer_truth_1217, test_tally_marks at 57fe8c3f: 118 passed.
- My 7 attack tests (tmp/rv194x/test_attacks.py): 7 passed, including production order (below).
- Mutants (12, on the extracted copy, restored after each): KILLED: drop final_odb_sha256 compare, drop log_mtime_ns equality, drop log sha compare, drop config shas, drop single-log glob, drop row odb_sha match, drop islink(check). SURVIVED: (a) drop `log_mtime_ns > odb mtime` in exporter; (b) drop writer's `final mtime >= log mtime`; (c) drop writer's samestat/ctime stability; (d) drop writer's `before == snapshot()`; (e) drop exporter's `design == parts[3]`. (a)/(b) are the same rule enforced twice (each covers the other; I did not run the pair together), (e) is covered by the single-log/odb-path rule, (c)/(d) are race guards no deterministic test reaches. None open a hole alone.
- grt183_make.sh: `bash -n` ok; the generated gate Tcl run under tclsh with a fake gate: ok / old verb / crash print NOT-RUN and write grt_layer_gate_notrun.log, hold (status 3) still errors.
- Not run: full repo suite, #196 stage1_tally publish end-to-end beyond test_tally_marks, any real kit/hub/ssh state, real-flow timing.

## Findings, ranked
1. MEDIUM (unverified in production): coverage depends on call order. `ot_m12_hold.py grt-layer` runs once at the end of grt183_make.sh (rc 0). The record needs final_odb_sha256, which exists only if 6_final.odb already exists and is not older than the log. If the wrapped make stops at GRT (CMD = GRT-only target) or the check runs before detailed route, no row is ever produced and nothing says so (existing tests all create the final db BEFORE the check; my production-order test confirms no row in that order). The gate lives in detail_route.tcl of the same wrapper, which suggests CMD is the full flow, so this is probably fine; please confirm on one real kit that a completed build writes final_odb_sha256 and a row appears. Also: any later ECO / stage2 that replaces 6_final.odb yields no row (correct but means GRT mismatch marks will not cover ECO'd exports).
2. LOW: `timeout 60 ... grt-layer` now hashes the whole 6_final.odb (twice-stable stat, one full read) plus log and configs; a multi-GB db on cold or loaded disk can exceed 60 s, the timeout is swallowed (`|| true`, stderr to /dev/null) and the kit silently gets no record. Suggest a longer timeout or an explicit NOT-RUN line on rc 124.
3. LOW: a kit copied with cp without -p (or rsync without -t) changes log mtime_ns, so the record is refused (fail closed, no row). Acceptable; worth one line in the table docs so a missing row is not read as "clean".
4. NOTE: 196 range diff is mostly main; I found no author logic in it beyond the integration commit 63e174edf99.

## Cleanup
Extracted dir rv194 and scratch rv194x deleted after the scp.
