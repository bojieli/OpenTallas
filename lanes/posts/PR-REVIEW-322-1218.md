# PR #322 review (2026-12-18) - apply_p17_landing_table_rows.py
Head reviewed: f1626778b501a9172683f1355d0fc888ee0dbd6c (matches `gh pr view`). Read-only; scratch deleted.

## Verdict: APPROVE at f1626778b501 (nits below, none blocking)

## (1) Does it do what it claims
Yes. Writes OUT only (tmp + os.replace), never opens the input for writing, refuses on wrong --expect-sha, non-canonical
serialisation, wrong width/duplicate port/lane, missing collector rows, existing OUT, symlinked write path. A structural diff
guard aborts if anything outside the listed paths changed.

## (2) "Byte for byte": VERIFIED independently (epyc7, read-only inputs)
- Input: plan_P17_c5_v3split/sidecar_kvdie_row6_1201.json (symlink to plan_P15b copy), sha 3c1b7044a233133b2612e6eb93516fdc789c33d950f198465a6d24e993063e0d.
- P17 private copy: bind_P17_c5_v3split/proot/physical/die_plan/qwen_kvsys/plan_of_record/sidecar_kvdie_row6_1201.json, sha b252c0f2...7d1.
- Ran PR-head tool with --expect-sha 3c1b7044... -> out sha b252c0f2 (changed=19 paths); `cmp` identical to the P17 copy.
- Input file sha before/after: unchanged. 15/15 tests pass.
- Caveat: "live" was taken as the sha-identical plan_of_record copy on epyc7 (snapshot copies carry the same sha 3c1b7044); the hub's actual live path was not opened.

## (3) Mutation (23 mutants run by me, scratch copies)
Killed 19: crossings, ring_width rounding, port insert position, local_sources/mask insert positions, window/width assignments,
port width, new-port row width, diff guard (if bad / allowed prefix), canonical-serialisation check, expect-sha, band copy, local_sources rename,
count_aligned copy, receipt write, OUT exists, symlink check, `w = nb + 1`.
SURVIVORS (4):
1. `mid = ... (a+1)/(a+b+2)` -> 0.5 split of bus_geometry window: no test pins the window split value (feeds the receiver face centre; the byte compare is the only protection).
2. `live_data_storage_flops = 5*w` -> 4*w: unpinned.
3. `clock_roles.local_read_flops` -> 0: unpinned.
4. os.replace -> write_bytes (atomicity): not observable in a unit test; acceptable.
The PR body says 0 survivors of its 17-guard list; the guard list is fine, but the value-computation rows 1-3 are not mutation-covered.

## (4) Counted-unit / shared sidecar risk
The tool itself cannot change sha 3c1b7044 (never opens it for writing; verified unchanged). It CAN change counted-unit inputs only at the
later "COORD publishes STAGED over LIVE" step: that replaces the shared sidecar (new sha b252c0f2) for every consumer
(e.g. tools/die_plan/kv_reset_names_all.py reads the file). The new port/crossings+1/collector rows are visible to every KV plan that
reads that file. Recommend the apply be a P17-private plan_of_record copy (as the P17 binds did), not an in-place publish, unless COORD has checked all counted KV units pin/regenerate against the new sha.
Not met literally: no dry-run mode (always writes OUT, a private path), no flock, no .bak. Mitigated: never overwrites (refuses existing OUT), so no .bak needed; two concurrent runs to the same OUT could race between exists-check and os.replace (nit).

## Findings, ranked
1. (Medium, process) Publishing over LIVE changes the shared sidecar sha for all KV consumers; prefer private copy / COORD check first.
2. (Low) 3 surviving value mutants (window split, 5*w flops, local_read_flops) - add an assertion on the expected band/geometry numbers.
3. (Nit) No --dry-run flag, no flock on OUT.
