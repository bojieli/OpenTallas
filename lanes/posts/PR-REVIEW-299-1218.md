# Review: #299 STM1-RXSTG row generator for slw_stm_v1__cle34a73c3 (12-18)

Read-only. One scratch dir (deleted at the end); epyc14 files were only copied out (scp) or listed, nothing there touched; no live tree, plan or ledger written.

Head 81665c17c62bdec8b1215e17fb02794debfb4d7a (gh + forced fetch; OPEN; branch claude/qc-stm1-rxstage-1218; base main 3f7f4c31; files tools/die_plan/rows_qc_stm1_rxstage.py +107, test_rows_qc_stm1_rxstage.py +89). VERDICT: APPROVE the tool, with a warning that merging this PR changes no plan and no tree (findings 1 and 2), and one small test request.

## (1) Replay against the real plan
Inputs: the committed artefact physical/die_plan/qwen_compute/plan_roll_qwen_compute_r002t_por_7180415f8a94.json.gz from main (gunzipped: sha256 7180415f8a947cf4..., 147,775,996 bytes) and the live wave tree's sidecar (copied from epyc14 kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209/.../zz_sidecar_n46r4_final_preview.json, sha 8229d69d03e0f6a5). The tool run on them (exit 0, "plan changed; sidecar 5 -> 6"):
- plan output vs the private overlay plan cd5d84d9bcb5 (epyc14 plan_rx1/plan_roll_qwen_compute_r002t.json, copied): parsed JSON equal, and the bytes equal except that the tool's output has ONE extra trailing newline at the end (147,776,083 vs 147,776,082 bytes). So not literally byte-identical; identical after the final newline.
- sidecar output vs the bound fork's sidecar (tree_rx1_c23 .../zz_sidecar_n46r4_final_preview.json, sha 7c0620d0c61e9018): parsed equal, same one-newline difference (22,214,198 vs 22,214,197).
- The plan output differs from the live plan in exactly the two keys /partition_types/slw_stm_v1__cle34a73c3/landing_relay_rx_stages and .../landing_relay_rx_pin_plain (+87 bytes, formatting of the plan preserved). The sidecar output differs from the live sidecar in exactly /count_aligned/parts/sl_W2_stm/stages (5 -> 6). BUT the sidecar is REFORMATTED: the live file is 14.7 MB (compact), the output is 22.2 MB (indent=1); content equal, bytes very different.
- Rerun on the output: "already carries the row; sidecar already 6", byte-identical files.

## (2) Only that type changes
130 partition types in the plan; the diff above is the whole difference of the plan (parsed, all paths), nothing else. The target has no sibling (no other slw_stm_v1*). The key is opt-in in the generator code (clock_landings.py: "landing_relay_rx_stages, 0 when absent"; pin_plain defaults False and needs stages >= 1; count_align_bind adds rx stages only for partitions that declare it), so a type without the key keeps its RTL; I did not regenerate other units' RTL. The only existing carrier of the key is slw_fw_v1__clf51c11d8__cl592e3d37 (stages 4, pin_plain true), the FWV1-RXSTG precedent.

## (3) Delivery: what merging this PR does and does not do
1. The PR adds a script and a test; it contains NO changed plan artefact. Applying the row means running the tool on the plan of record, committing the new artefact (a new plan sha; the bind reads the plan the tree/ot_build gets via --plan and --remap-base, i.e. the plan-of-record copy inside the wave tree, not only the committed *_por_7180415f8a94.json.gz), and re-pointing the live tree/kit_wave to it. Merge alone changes nothing: a lane that believes "the row is on main" would still bind the old plan (plan-file fragmentation).
2. The sidecar half is a tree-content edit, not a plan edit, and a plan PR cannot deliver it: zz_sidecar_n46r4_final_preview.json is NOT in the repo (the repo's qc_start_1106/runtime has only zz_r8_s29q101O_g0.json.gz and sidecar.json); it exists only in tree snapshots on the epyc hosts, and in the live wave tree it is a read-only hard-linked file (nlink 2, mtime Nov 29). Editing it in place would also change the hard-linked sibling; the author's route (ot-tree-fork to an nlink-1 copy, then edit) is the safe one. So yes, a tree edit by a plan PR is a category error unless the PR is understood as "tool + the recipe", and someone with tree authority (the wave/tree owner) must fork the tree, apply the sidecar row and switch dies.qwen_compute.src. If only the plan is switched, the sidecar stays at 5 and the bind refuses the mismatch (or the regen drops the stage), as the PR body says. The publish rule in the body (do not publish before the row is applied to the live plan + sidecar) is the real gate; it should be a checked step, not a sentence.
3. Latency package: the bound design's lane check on the rebuilt bind is PASS (lane_asbuilt_latency: 1922 lanes passed, 0 failed, 0 unobserved, the as-bound pricing of the overlay plan; the stm lanes such as sl_W0_fw__x_fw_stm and sl_W0_ctl__x_ctl_stm pass). I could not find the lat_pkg/latency.json of that fork on epyc14, so I cannot say per unit whether the SEAL-LATPKG stale values (812, plan digest 1f75a199b441 vs bound 0b33deb3708b) include slw_stm_v1's 6-stage relay. Since the latency package is keyed by the plan digest, the rebuilt tree has a different digest and its package must be regenerated at the rebuild, not reused; check SEAL-LATPKG on the rebuilt bind for the stm unit before the record is sealed.

## (4) Idempotence, conflicts, guards
8 author tests pass. My 16 mutants: 13 killed (plan conflict check, an extra plan key, sidecar base check, stages 7, sidecar extra-diff guard, sidecar idempotence branch, plan changed-flag always true, pin_plain false, rx stages 2, refusal exit 0, missing type not refused, sidecar region renamed). 3 survive:
- the plan "extra diff" guard (and widening its allowed set): dead code, because t.update(PLAN_KEYS) can only change the allowed keys, so the claimed "every output is diff-checked" is vacuous for the plan half (the sidecar half's guard is real and tested);
- a typo in the TYPE constant (slw_stm_v1__cle34a73c4) is not caught: no test pins the literal unit name (my replay against the real plan proves it is right today);
- the `--sidecar-in` without `--sidecar-out` usage guard is untested.

## Findings, ranked
1. (MEDIUM, process) merging changes nothing; make the apply step explicit (who runs the tool on which artefact, who commits the new plan sha, who forks the tree and sets dies.qwen_compute.src) before anyone treats the row as "on main".
2. (MEDIUM, category) the sidecar edit is a tree edit on untracked, hard-linked files; document that it must be done on an nlink-1 fork and that a regen from the plan alone drops it.
3. (LOW) pin TYPE in a test; drop or fix the dead plan diff guard; test the lone --sidecar flag.
4. (LOW) the tool takes plain JSON only (the committed artefact is .json.gz: gunzip first) and writes a trailing newline the overlay lacks; the sidecar is reformatted from 14.7 MB compact to 22.2 MB indented (content equal).
5. (INFO) lat_pkg agreement for the unit not verified (see 3.3).

## Verdict
#299 81665c17c62bdec8b1215e17fb02794debfb4d7a: APPROVE (tool and tests correct on the real data; requests 1-3 above).
