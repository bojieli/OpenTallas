# PR-REVIEW-151 (REVIEW-151, Sonnet) -- kv_leaf safe pool TQB

PR #151, head dc8624518a5047e0f5329a5eb135b59c51c46fa3 (verified with gh; base 080a1acc, mergeable clean, open).
Scope: exactly 2 files (pool_safe_alternate.sv +5/-1, tools/die_plan/test_pool_safe_params.py new). Nothing else touched.
Work dir: /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-151/ (file-by-file fetch of the PR head, no owner checkout). yosys used: local Yosys 0.9 only.

## VERDICT: REQUEST-CHANGES (one real defect, one open risk; the RTL edit itself is correct)

### Defect 1 (repro): pool_safe_alternate.sv is a GENERATED file; the PR hand-edits it and leaves the generator alone
tools/s81_dv/rtlgap_sukv_1021/pool_safe_source.py renders pool_safe_template.sv into pool_safe_{main,alternate}.sv and writes
the .json manifest with generated_sha256. The template header is `parameter integer LM = 7, LA = 6, MUT = 0` (no HARD, no TQB).
Repro: copy template + pool_safe_source.py + rtl/hdc/v41x/ot_hdc_v41x_sfu.sv into a tree, run the script:
  - output sha256 = 2f559615... = manifest generated_sha256 (so the manifest describes the generator output),
  - `grep -c -E 'TQB|HARD'` on the regenerated pool_safe_alternate.sv = 0.
So anyone who regenerates (or any gate that re-derives the file) silently reverts BOTH the HARD fix (fe967e254ae, which has the same
flaw) and this TQB fix. Committed alternate.sv sha d566db8c... (head) / c2f83242... (main) != manifest 2f559615..., so the
manifest is stale (already stale on main; this PR widens it). Also the sibling variants pool_safe_main.sv, pool_regional_safe_main.sv,
pool_regional_safe_alternate.sv still have neither HARD nor TQB (`parameter integer LM = 7, LA = 6, MUT = 0`), so staging any of them
under kv_leaf reproduces the original `Can't find object for defparam`. Request: put the HARD/TQB parameters + $error guards into
pool_safe_template.sv (and the regional template if it has one), regenerate all variants and manifests, and add a test that the
committed file equals generator output (this is the plan-file-fragmentation pattern, memory note 12-14).

### Risk 2 (not run, needs the kit): the real t2 row asks for KV_CPQ=4 and HARD_RQ=2, both of which the safe pool now rejects
tools/s81_dv/layer_prog/kv_program_builder.py:39 T2B_V5D = {... KV_CPQ=4 ...} and the unit receipt f6e09fa9... has hard_rq=2.
kv_leaf passes `.TQB(KV_CPQ)` and `.HARD((HARD_RQ>=2 && CP_MUT==0)?1:0)`. For that row the safe pool gets TQB=4 and HARD=1, hits both
$error guards: the lint fails loudly instead of with a defparam error, but it still fails. The PR only helps a kit whose KV_CPQ is 3 and
HARD_RQ<2 (the defaults; slice/slice_w3 default KV_CPQ=3). Please state which KV_CPQ/HARD_RQ the t2 kit carries; if it is the
A|B seam variant (KV_CPQ=4) this PR does not unblock it. (Also note the safe pool has LM/LA 7/6 vs the real pool 5/4; pre-existing, unrelated.)

### Weak spot 3 (test): the guard test is textual, default 3->4 survives (mutation M3)
## Claim checks
(a) Netlist unchanged for an instantiation not passing TQB: VERIFIED (yosys 0.9, `read_verilog -sv; hierarchy -top w; proc; opt_clean; write_ilang`,
    src attrs stripped, auto names normalised): base vs head differ only by the added `parameter \TQB` line on the module (no cells/wires).
    176034 vs 176035 lines. Formal equivalence not run.
(b) TQB=3 (and default) elaborates: VERIFIED (exit 0, no error). With explicit .TQB(3) yosys makes `$paramod\ot_s81sl_cmp_pool\TQB=3`;
    body identical to base modulo `parameter \PRIORITY` ids / attribute order (artifacts of autoidx). Not a netlist change.
(c) TQB != 3 errors: VERIFIED with .TQB(4) and .HARD(1): exit 1, but on yosys 0.9 the message is "Can't resolve task name `$error'"
    (0.9 has no elaboration $error; it fires only because the branch is taken, so it is loud but cryptic). The message text
    "only supports TQB=3" is not seen on 0.9. A newer yosys/verilator was not tested (unverified). TQB=3 does NOT trip it.
(d) Instantiations of the safe pool in the repo (code search of bojieli/OpenTallas, non-results paths):
    - rtl/dsrom_sys/s81_dv/slice/ot_s81sl_kv_leaf.sv:147 u_pool #(.TQB(KV_CPQ),.MUT(CP_MUT),.HARD(...)): the only RTL instantiation.
      kv_leaf is instantiated by ot_s81sl_slice.sv:173 (KV_CPQ default 3 passthrough), cap_end/ot_s81sl_slice_w3.sv (default 3),
      tb_s81sl_kv_leaf_sukv.sv:18 and tb_s81sl_kv_prog_timed.sv:14 (KV_CPQ passthrough), kv_program_builder.py (T2B_V5D KV_CPQ=4, see Risk 2),
      tools/s81_dv/layer_prog/test_kv_seam.py:115 (KV_CPQ 3).
    - tools/s81_dv/rtlgap_sukv_1021/tb_pool_native.sv:7 and tb_pool_regional.sv:7: positional-port, no parameter override: unaffected
      (TQB defaults 3). pool_safe_run.py compiles pool_safe_{main,alternate}.sv with tb_pool_native.sv: no override, unaffected.
    - Other generated variants (pool_safe_main, pool_regional_safe_*) are separate files, unchanged by the PR (Defect 1).
    - ot_s81sl_cmp_pool.sv (real pool) has TQB/HARD natively; untouched.
(e) Counted types using the safe pool: NOT determinable from the repo. The only references are historical asbuilt_*.json bind records that
    pin frozen copies (e.g. .../rtl_extra/28b04754d/.../pool_safe_alternate.sv) so they do not read the in-tree file; the list of counted
    types is unverified. The in-tree file hash does change (as with the HARD fix), so any unit that re-stages the file from main gets
    the new sha but the same netlist (a above).

## Test run and mutations (work tree = PR files only; 5 tests, all pass on head: 5 passed)
Tests that fail with the RTL reverted (M1): 3 of 5 (test_kv_leaf_overrides_exist_on_pool[alternate], test_safe_pool_rejects_non_default_hard_and_tqb,
test_yosys_resolves_kv_leaf_overrides) -> the PR's claim is TRUE.
| mut | change | result |
|---|---|---|
| M1 | revert RTL fully | 3 fail (as claimed) |
| M2 | drop TQB param, keep $error | 1 fail (override-exists) |
| M3 | default 3 -> 4 | 5 pass: SURVIVES (guard is text only) |
| M4 | drop the TQB $error block | 1 fail |
| M5 | error condition != 3 -> != 4 | 1 fail |
| M6 | condition inverted (== 3) | 1 fail |
| M7 | HARD guard disabled (HARD < 0) | 1 fail |
| M8 | rename TQB -> TQX in decl+use | 3 fail |
| M9 | `$error` -> `$display` | 1 fail |
| M10 | TQB declaration commented out | 1 fail |
| M11 | kv_leaf gains a new override .NEWP | 2 fail (both pools) |
| M12 | kv_leaf drops .TQB override | 2 fail (anti-vacuity assertion works) |
Survivor M3 explanation: with default 4 the shipped kv_leaf (KV_CPQ=3) would hit the new $error, but the tests only regex for `TQB != 3 ... $error`
and the yosys test passes .TQB(3) explicitly, and only asserts the absence of "Can't find object for defparam" (any other elaboration failure,
incl. the $error, passes). Suggest: assert yosys elaborates with the kv_leaf default (no TQB) and fails for .TQB(4), and compare the default to 3.
Neighbour tests (tools/die_plan/test_kv_leaf_bank_sites.py etc.) not run (unrelated files; unverified).

## Not run / unverified
intel3 yosys (not found in PATH there; used local 0.9); the flow's own yosys/verilator version; the actual t2 kit lint; formal netlist equivalence;
the counted-type list.

---
# ROUND 2 -- head 46a117f0e36d8e4134edb591e6d963b1f2267bb5 (verified with gh; base 080a1acc, mergeable clean)

## VERDICT (round 2): APPROVE (no blocking defect; notes below)
Both round-1 findings are addressed: the parameters and guards live in pool_safe_template.sv, all four variants and manifests are generator output, and the
new tests turn a hand edit, a stale manifest or a template/default drift red. Clean extraction: /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-151/tree2
(PR files plus generator inputs fetched file by file at the exact head); regenerated copy in gen2.

## 1. Regeneration reproduced in a clean extraction
Ran pool_safe_source.py and `pool_regional_source.py --safe` (CLI, as the flow does) in a copy of tree2: all 8 files (4 .sv + 4 .json) are byte-identical to the
committed ones. alternate sha d60742c6..., main 15cf72e2... (= manifest generated_sha256).

## 2. What the regeneration changed
- Round-1 generator output (alternate, 2f559615) vs new alternate: ONLY the HARD/TQB parameter lines and the two `generate if ... $error` guards. The claim
  "2f559615 plus the new parameters" is TRUE. Main variant old (06bae7a4) vs new: 11 changed lines, the same parameters and guards.
- Main-branch committed alternate (the 12-01 hand edit, c2f83242) vs new: only the comment wording of the HARD line, the TQB parameter and the TQB guard. The hand edit is now
  subsumed by the template.
- pool_safe_* manifests: only inputs_sha256 (template sha, sfu sha) and generated_sha256 changed; every other field equal.
- sfu input-sha drift (804cf233 -> 87bf127a) does NOT change any output: my round-1 generation used the 87bf127a sfu and produced exactly the old manifest's output sha
  2f559615; the ln2 table is unchanged, only the recorded input sha was stale.
- Regional variants: diff = parameters + guards + the current ot_s81_land.sv (new GSLOT parameter, default 0, generate branches g_gs / g_ms). Manifest base/land/generated shas
  change accordingly. The OLD committed regional files embedded an older land (land sha a8e2fd36 vs current 3b33fb6f): they were already stale versus main's ot_s81_land.sv.
- The PR touches 10 files: 8 variants/manifests, the template, the test. Nothing else.

## 3. Tests: 17 passed on the clean extraction (local yosys 0.9; the "0.67 alike" claim is unverified)

## 4. Mutants (harness mut2.py, a fresh copy per mutant, 17 tests each): ALL CAUGHT, none survives
A1 hand-edit generated alternate guard (4 fail); A2 same plus manifest sha made consistent (3 fail: byte equality catches it); A3 template default TQB 3->4 not regenerated (6 fail);
A4 template default 4 regenerated (2 fail, default-elaboration test); A4b default AND guard both 4, regenerated (2 fail, `.TQB(4)` must-fail test: the round-1 M3 survivor is dead);
A5 stale generated_sha in manifest (2); A6 stale sfu input sha (2); A7 template TQB $error -> $display regenerated (2); A8 TQB renamed in template regenerated (7);
A8b template HARD guard disabled regenerated (2); A9 ot_s81_land.sv edited, regional not regenerated (4); A10 hand-edit regional alternate (2);
A10b hand-edit regional main plus consistent sha (1, byte equality); A11 kv_leaf drops .TQB (5); A12 kv_leaf KV_CPQ default 4 (1); A13 kv_leaf HARD_RQ default 2 (1);
A14 sfu edited without refresh (4); A16 kv_leaf extra override .NEWP (5); A17 TQB renamed in regional main only (3).
Residual (cosmetic): the guard message says "pool_safe_alternate" in the main and regional variants too; a message-wording change made in the template plus regeneration passes by design.

## 5. Netlist equivalence (my own, yosys 0.9, proc; opt_clean; src attributes and auto names normalised)
- pool_regional_safe_alternate and _main, old committed vs new, top ot_s81sl_cmp_pool, defaults: sorted normalised netlists IDENTICAL (differences were only the added
  parameter declarations and line numbers inside internal names). The GSLOT=0 rewrite of ot_s81_land does not change the elaborated regional netlist.
- pool_safe_alternate: round-1 check still applies (parameter declaration only); the new alternate differs from the round-1 head only in a comment. pool_safe_main: text diff is
  parameters plus untaken guards (netlist not separately run).
- The author's full-t2-top netlist diff (kit + main pool vs kit + this head's pool, yosys 0.67): NOT reproduced (kit not in the extraction): unverified.

## 6. Which types use the safe pool; do the regional variants matter to a bind
- The only RTL instantiation of ot_s81sl_cmp_pool outside the pool test benches is ot_s81sl_kv_leaf u_pool (CP=1, kind 14), reached through ot_s81sl_slice / slice_w3 (KV_CPQ
  default 3). In-tree the safe files are referenced by name only from the generators, the manifests and historical S81 asbuilt_*.json bind records (about 21 files under
  physical/die_plan/s81 and events/s81_ready*), which pin frozen scratch copies (e.g. rtl_extra/28b04754d/.../pool_safe_alternate.sv) and do not read the in-tree file. A per-type
  counted list is NOT derivable from the repo: unverified. The in-tree sha of pool_safe_{main,alternate}.sv changes (as with the HARD fix); the netlist does not.
- pool_regional_safe_{main,alternate}: code search on the default branch finds NO reference except pool_regional_source.py and the files themselves; no asbuilt or bind record names
  them. Their embedded ot_s81_land.sv changes (GSLOT, default 0) but the netlist is identical (section 5), so no bind is affected. Residual: a bind that hashes the file
  would see a new sha; none found.

## 7. Remaining risks (informational)
- "The t2 kit carries HARD_RQ(0) and KV_CPQ default 3": kit not inspected, unverified. The t2B v5d row (KV_CPQ=4, hard_rq=2) still fails loudly by design (round-1 Risk 2) and the new test pins that.
- Not run: flow yosys 0.67 / verilator, intel3, the real kit lint, neighbouring tests.
