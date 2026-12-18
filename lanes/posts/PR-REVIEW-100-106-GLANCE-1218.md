# PR-REVIEW-100-106-GLANCE-1218 (independent, read-only)

Heads verified with gh: #100 = b85687273b2d70488de6c108ea3cdb26ea1baa61 (OPEN), #106 = f6a563e6f989f545c077c884ce4ff060a32aa3e2 (OPEN).
Sources: path-limited `git archive` of those shas (autopilot, die_plan, fleet, explorer, common_flow); synthetic fixtures only; kit samples are read-only copies of code files from 12 hub kit directories (intel2, `find`/`tar` read-only). Extracts are deleted at the end.

| PR | head | VERDICT |
|---|---|---|
| #100 | b85687273b2d | **APPROVE** (the COUNT-CHANGES condition of my earlier review is met in effect: published output is byte-identical; two small test gaps) |
| #106 | f6a563e6f989 | **REQUEST-CHANGES**: the new fallback re-opens the original live false refusal on 11 of 18 real generated kits |

---------------------------------------------------------------------------------------------------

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

---------------------------------------------------------------------------------------------------

## #100 macro pin contact: head b85687273b2d (delta since 5fa36180a65d)

Delta is 4 files: `routed_tier.py` (+12), `stage1_tally.py` (1 line), `test_routed_tier.py`, `test_macro_pin_contact_scan.py` (a non-metal pin geometry test, which closes my earlier inert `startswith("M")` mutant).
Tests: test_routed_tier + test_stage1_tally 104 passed; die_plan macro/scan/reuse/odb/signoff suites 94 passed.

### Does the re-scan-pending state change a published count or mark? No.
- `drop_unswept` runs only on a record that is already being excluded as having no pin-pair evidence; the new code only chooses the REASON text (`NO_PIN_PAIR` / `scanner version changed: re-scan pending` / `... (no version recorded)`). The same `result.update(routed=False, ..., excluded=True)` runs for all three; a stored scan that carries block-pin evidence still returns before it (a versionless scan with evidence is untouched).
- The one reason-keyed consumer, `EXPORT_ONLY_OK` (deny-by-default allowlist of label-only reasons), does not contain the old reason and does not contain the new ones: all three remain blockers, identically.
- Real publish path: `stage1_tally.write()` (the same entry `S.write` the tests use, with the seeded ledgers) run with an excluded routed-evidence item whose reason is each of the three strings: **all 31 published files are byte-identical** after masking the reason text (STAGE1-TALLY, summaries, counts, PIN-SCAN-WANTED, SIGNED-DAILY, ...). Counted and signed totals do not move; no mark changes.
- PIN-SCAN-WANTED: each of the three reasons yields the same row `qwen_kvsys  a  <db sha>`.

### Mutants on the new code (11): 8 RED, 3 INERT (no test reaches them)
RED: `<` -> `<=`; the no-version case; `SCAN_SCANNER_VERSION` 2 -> 1; nover label; always-NO_PIN_PAIR; `checks.short_scan` not read; The earlier 36 source mutants were NOT re-run at this head (the scanner source is unchanged by the delta); the new non-metal-pin test targets the one earlier inert mutant but I did not re-mutate it.
INERT: (1) the db-sha filter on the stored scan; (2) the `verdict in (PASS, FAIL)` filter; (3) **all three PIN-SCAN-WANTED reason strings, including the pre-existing one**: no test anywhere reads PIN-SCAN-WANTED (`grep` finds it only in stage1_tally.py). The consumer works (my publish probe), it is just unpinned: add one write() test with the three reasons.

### Remaining notes (carried)
- Verdict flips on the re-scan itself (open_no_contact FAIL) are still unmeasured by the PR; the published-count path is now proven neutral until the re-scan lands, so the COUNT-CHANGES row belongs on the re-scan, not on this merge.
- Real `odb` API only through the fake (unchanged; UNVERIFIED).

What ran: both suites, 25 + 11 + 36 mutants, 10 loader probes, 18-kit measurement (3 scripts), publish-path differential. Not run: real database scans; the full autopilot suite.
