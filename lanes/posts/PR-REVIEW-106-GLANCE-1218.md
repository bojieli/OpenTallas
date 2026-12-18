# PR-REVIEW-106-GLANCE-1218

Head verified: f6a563e6f989f545c077c884ce4ff060a32aa3e2 (OPEN). VERDICT: REQUEST-CHANGES. (Same text as the #106 section of PR-REVIEW-100-106-GLANCE-1218.md.)

## #106 stage1_fast: reads_unnamed() fallback

Tests: `test_stage1_fast.py` 235 passed. My 10 loader probes from the previous round now refuse as on main (`cd DIR; for f in *`, f-string glob), as the author says.

### Mutants (25, this head): 24 RED, 1 INERT
All of my earlier mutants stay red (rule 3/4, no-source refuse, `_admitted`, fnmatch, kit/outside globs and names, code_names raw lines, wildcard gate, unknown-var, receipts), and the two scope labels (`named-text`, `outside`) are now pinned (RED). New code: FOR_STAR off, Python branch off, `PY_READER` requirement off, kit-file call site off, outside call site off (the one found inert earlier is now red), fallback glob value, `reads_unnamed` always False, f-string / `os.path.join` / `+` alternatives of `PY_COMPUTED`: all RED.
INERT: the `.format(` alternative of `PY_COMPUTED` (no test builds a name with `.format`; the PR text claims `.format` is covered). One test line closes it.

### Finding 1 (the blocker): the fallback is on in most real kits, so the narrowing is mostly gone
`reads_unnamed` is applied to every LIVE file of the kit, and generated kits carry copies of flow tools whose ordinary Python lines match `PY_READER and PY_COMPUTED` (`os.walk(os.path.join(root, top))`, `open(os.path.join(...))`, `Path(kd) / "config.mk"`) in `env_provenance.py` and `kit_contract.py`.
Measured on 18 real kit directories from 12 hub kit families (AUTO-CLOSE, F3-S81-LEAF, KV-DISPATCH, PLACE-S81-SVC, S81-DSDV-PREFLOOR x2, S81-DSDV-REVIVE, S81-ENG-RR, S81-OVFSTOP-10 x4): the generated-code tier opens in 12 of 18 (a reached writer), and on all 12 the fallback fires on a live file, so `globs` gets `*` and every text file is admitted.
Consequence, measured: I copied each of the 18 kits and dropped in the author's own motivating EVIDENCE_ONLY prose marker (extensionless, mode 664, the 12-16 13:19 text). `foreign_guards` newly refused the kit for the marker in **11 of 18**. That is the false refusal this PR exists to remove (the live FAIL_PREFLOOR of 12-16 was exactly such a generated kit), back again, because the fallback cannot tell "a loader that reads files I cannot name" from "a tool that opens a computed path".
What it does NOT cost today: with no marker present, scan set and verdict were identical with and without the fallback on all 18 kits (0 false refusals from existing files), and across 12 kit roots only 2 non-code text files mention OT_S1 (`placejob4`, `job1gp`, both docker launcher scripts that `is_launcher()` already skips). So the fallback is harmless on today's kits and defeats the narrowing on any future prose marker.
Request: scope the fallback to what the PR names. (a) For Python lines require the computed name to feed a listing or a read of `/work` content, e.g. the line must contain `/work` or a kit-relative literal, or the file must itself be a writer/evaluator (makes_code), rather than any `open(`/`Path(` with a joined path; (b) do not apply it to files that are byte-identical to a shipped tool in `_SOURCES` (env_provenance.py, kit_contract.py are shipped copies the tool already indexes: they are accounted for). Pin with the 18-kit style test: a copy of a real generated kit's tool files plus a prose marker must still launch. If COORD accepts the trade (a few false refusals against a false negative), the PR must say so and the receipt should record `fallback=reads_unnamed` per kit so a refusal is explainable.

### Other
- The fallback uses a generous `*`; nothing logs which line triggered it. Add the triggering file and line to the receipt.
- No count, ledger or live-state change (kit-local receipt only).
