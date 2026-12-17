# PR-REVIEW-173 (Sonnet) -- eco_reroute Kit.env(): OT_HEI_MAX_LAYER over config.mk MAX_ROUTING_LAYER
Head verified with gh: 43185a2eaaf4afa2b0cbf5482db41229ee602eac; 2 files, +44 -2.

## VERDICT: REQUEST-CHANGES (small: validation + receipt line; the mechanism itself is correct)

### Ran
- Path-limited archive of tools/physloop + tools/die_plan (needed for imports) into review-173/; tests: 25 passed (py3.12 venv).
- Mutations (all on eco_reroute.py, source restored after each):
  ignore env -> RED; `os.environ.get(k, default)` (empty not falling back) -> RED; ER_MAX_LAYER not top -> RED; MAX_ROUTING_LAYER not top -> RED;
  drop the `if MIN_ROUTING_LAYER` guard (no-kit case) -> RED (3 tests); wrong env name -> RED; ER_MIN_LAYER=top -> RED.
  Control: adding .strip() stays GREEN (whitespace-only is untested, see 4).
- Direct probe of Kit.env() with OT_HEI_MAX_LAYER set.

### (1)(2) Mechanism and reach: correct
Kit.env() -> session(): `env = dict(kit.env(), ...)` -> `for k,v in env.items(): cmd += ["-e","k=v"]`: every key reaches docker; the test asserts the pairs on the real command line. Consumers: Kit.env() has exactly one caller (session(), eco_reroute.py:129). ER_MAX_LAYER is read only in eco_reroute.tcl:364 (set_routing_layers, non-FASTROUTE_TCL path) and MAX_ROUTING_LAYER by a kit FASTROUTE_TCL; no other physloop action or file touches OT_HEI_MAX_LAYER, MAX_ROUTING_LAYER or ER_MAX_LAYER (verify_pins etc. do not use Kit). Caveat: the knob is process-wide, not per action: a stray OT_HEI_MAX_LAYER in an operator shell changes the ceiling of EVERY eco_reroute session (run/classify/verify/plant/facts, control (a)/(b) included) on every kit with layers, silently. Also detailed_route gets no top-layer arg (only via_in_pin args), so the ceiling acts through global-route guides only; fine for the stated DRT-0155 case but the comment says "ceiling" generally.

### (3) Validation: none -- REPRO
Kit.env() with config.mk M8 returns the raw string for: 'M11'->'M11', 'm9'->'m9', '9'->'9', 'M9 '->'M9 ', 'M99', 'M9;x' (passed through unchanged). Nothing checks the M<n> form, that the layer exists, or that it is >= MIN. 'M11' (above the M1-M9 default stack; M10-M11 are exception-only, never a default) is accepted with no exception flag. A typo ('9', 'm9') reaches OpenROAD and fails late/obscurely (findLayer null) or, in a kit FASTROUTE_TCL, is silently mis-parsed. Also the value is interpolated into "-e K=V" as an argv element (no shell), so injection is not a risk, only garbage.
Requested: regex ^M([1-9]|1[0-3])$ (fail loud with SystemExit); refuse > M9 unless an explicit exception flag/env (e.g. OT_HEI_LAYER_EXCEPTION=1, or the stack-exception record) is also set; refuse top < MIN_ROUTING_LAYER.

### Receipt/source visibility: none
Neither Kit.env() nor session() prints/logs the effective ceiling or whether it came from env or config.mk, and nothing is put in phys_response/session.log. A receipt cannot show which applied (a stray env var is indistinguishable from config.mk). Requested: one line e.g. "eco_reroute: routing ceiling M9 (source OT_HEI_MAX_LAYER; config.mk M8)" to stderr and into the response record; test asserts it.

### (4) Whitespace-only
`os.environ.get(..) or default`: '' falls back (tested) but '   ' is truthy -> ER_MAX_LAYER='   ' sent to docker (probed). Not tested; the strip() control mutation stays green, so the test suite would not notice. Fix by strip() + validation above, add a '   ' test.

### Minor
`v["MAX_ROUTING_LAYER"]` KeyError if config.mk defines MIN but not MAX (pre-existing, now also evaluated even when the env is set only if the `or` falls through -- harmless).

### Not run
No docker/OpenROAD run; DRT-0155 fix on hd_lep0N_w not reproduced; the FASTROUTE_TCL of a real kit not inspected for how it parses MAX_ROUTING_LAYER; full repo tests beyond test_eco_reroute.py.

---
# ROUND 2 -- delta head 3a985048bc25227efcfaf22a07d2c50301d3d4af (verified with gh; 2 files, +205 -10)

## VERDICT: REQUEST-CHANGES (one real gap on the remote path; two small ones). Round-1 points 1-4 are otherwise fixed.

### Ran
test_eco_reroute.py: 29 passed (python 3.12 venv; path-limited extraction of tools/physloop + tools/die_plan). The "49 tests" figure was not reproduced: this file has 29; 49 may count other files, not run.
Probe of Kit.ceiling() with config.mk MAX=M8, MIN=M2 and the bad values from round 1:
- 'M9' -> M9 from OT_HEI_MAX_LAYER (config.mk M8); 'M9 ' and ' M9 ' -> M9 (strip, as specified); whitespace-only -> config.mk M8 (treated as unset)
- 'M11'/'M13' -> REFUSED "above M9 needs OT_HEI_ALLOW_ABOVE_M9"; with the flag =1 -> accepted, source reads "... OT_HEI_ALLOW_ABOVE_M9=1" (echoed)
- 'm9', '9', 'M99', 'M9;x' -> REFUSED "not a routing layer name M1..M13" (fullmatch, so no prefix/suffix leaks); via main() also an argparse usage error (exit 2) for run/apply
- 'M7', 'M1' -> REFUSED below config.mk MAX M8; MIN=M6/MAX=M4 with 'M5' -> REFUSED below MIN
- env read only on run/apply: classify/verify/plant get ('','') even with OT_HEI_MAX_LAYER=M9 exported; run with env 'm9' dies with usage error, classify ignores it (it proceeded to its own file error)
- receipt: cmd_run prints "ECO_REROUTE ceiling M9 from OT_HEI_MAX_LAYER (config.mk M8)" and passes ceiling to tool.ceiling; cmd_apply copies it from the run result (line ~669).
My 16 mutants (strip x3, env read for all ops, fullmatch->match, allow gate, raise-only, below-MIN, M13->M19, source echo, print removed, record removed, remote forward removed, response copy removed, argparse check removed, quote removed): 15 RED, incl. all three strip mutants (round-1 gap closed). 1 GREEN: remove shlex.quote on the forwarded value -- harmless (value is already validated to M1..M13, quote is belt-and-braces), not a finding.

### Findings
1. REAL: remote path vs the above-M9 flag and far-side env. apply_remote forwards only `--max-layer <v>` (confirmed by test + mutant). It does NOT forward OT_HEI_ALLOW_ABOVE_M9, and the far side's Kit.ceiling() reads that flag from ITS OWN environment: an M10+ override approved locally is refused on the kit host (ValueError after the tool tree has been copied and ot-run started) unless the far shell happens to export it; conversely a far-side stray OT_HEI_ALLOW_ABOVE_M9 would silently satisfy the gate there. Same shape for the override itself: with local blank, nothing is sent and the far-side `apply --local` reads ITS OWN OT_HEI_MAX_LAYER (env=True for apply), so the far side CAN apply a different ceiling than the operator's shell asked for (the receipt would at least show "from OT_HEI_MAX_LAYER" in the far response, but the operator did not choose it). The commit message's claim "cannot be set differently on the far side" holds only when the flag is given. Fix: forward the allow value as an explicit flag (e.g. --allow-above-m9 <val>) and, for the --local far invocation, have apply --local ignore OT_HEI_* entirely (env=False when a.local) so the far ceiling is exactly what travelled; add a test for each (M11 + allow forwarded; local blank + far env set -> far ceiling unset).
2. Source-text asserts: acceptable for the "print" (behavioural, capsys) but NOT for tool.ceiling in the response: the only test of `"ceiling": ceiling` / the cmd_apply copy is `src.count('"ceiling": ceiling') == 1 and '...get("ceiling")' in src` after cmd_run is stubbed to stop at full_check. That proves a string exists, not that the response record carries it (a refactor keeping the text in a dead branch passes; I confirmed the two mutants go red only through those asserts). The receipt is the point of round-1 item 2, so this wants one behavioural test: drive cmd_run (stub session/full_check to return) to the written phys_response.json and assert results[0].tool.ceiling == [layer, source]; same for apply_local -> response. Request rather than block-level, but I would not call it acceptable as the sole cover.
3. Minor: an override with NO kit (no --kit, vars empty) is silently dropped: cmd_run guards the ceiling/print on kit.vars MIN_ROUTING_LAYER, Kit.env() adds nothing, ceiling stays None and the tcl default M7 applies, with no message. Probe: Kit(None,'i','M9').env() has no *LAYER keys. Make it refuse ("--max-layer needs --kit") or at least print that it was ignored. Also semantic refusals (below MAX/MIN, above M9) surface as a ValueError traceback from cmd_run rather than a usage error: loud and before any session (tested), so acceptable.

### Not run
No docker/OpenROAD, no real ssh/ot-run (apply_remote tested only through the PR's stubbed subprocess.run), the 49-test count, other test files, the hd_lep0N_w case.

---
# ROUND 3 -- head 22f7f5f84dfbd2ec2312dcb9a28d6382a1e1a59f (verified with gh; +303 -10)

## VERDICT: APPROVE (one non-blocking note)

### Ran
test_eco_reroute.py 31 passed; whole tools/physloop/actions 51 passed (matches the author's 31 / 51). 24 mutants of my own (env_ok ignoring --local; env_ok widened to all ops; cmd_run Kit reading env on the far side; allow flag not forwarded; pre-refusal removed / allow gate removed; remote env ignored for allow / for max-layer; no-kit refusal removed; ceiling record None; ceiling source blanked; ceiling layer = config's; apply copying None / a constant; config source label changed; allow echo dropped; allow flag not read; allow gate; strip of allow x2; verify reading env; print removed; argparse check; below-MIN): 24/24 RED (the two ceiling-record mutants now fail on the behavioural phys_response.json tests, not source text).

### (1) Remote path -- tried to defeat, held (probe with subprocess.run stubbed, counting calls)
- M11, no allow, no env -> ValueError "refused before the remote apply", 0 subprocess calls
- M11 + --allow-above-m9 x -> forwarded "--max-layer M11 --allow-above-m9 x"; M11 + operator env OT_HEI_ALLOW_ABOVE_M9=1 -> forwarded as the flag
- blank local, operator env OT_HEI_MAX_LAYER=M11 without allow -> refused, 0 calls; 'm9' -> refused, 0 calls; 'M9 ' -> forwarded stripped "M9"; whitespace env / whitespace allow -> nothing / no allow flag forwarded
- far side (apply --local): stray OT_HEI_MAX_LAYER=M11/M13 and OT_HEI_ALLOW_ABOVE_M9=1 are ignored with and without --max-layer (flags only: ('', '') with no flags; ('M9','--max-layer') with env M13; M11 without the allow flag has allow '' so the far Kit would refuse it). A blank local override with a far-side env set therefore yields no override on the far side.
- Behavioural tests read the written phys_response.json from cmd_run and from cmd_apply --local: ceiling/source mutants go red (3-4 tests each).
### (3) No-kit override: Kit.ceiling() raises "no kit routing layers to raise (run with --kit)"; an unset override on a no-kit Kit is unaffected.

### Non-blocking note
"Refused before any copy" covers form and above-M9 only; the checks that need the far kit's config.mk (below MAX_ROUTING_LAYER, below MIN) can only fire on the far side after the copy/ot-run (they exit non-zero there, remote apply returns 2 with the message): loud, nothing wrong is run, just not zero-cost. Fine as is; the docstring/commit should not claim every refusal is pre-copy.

### Not run
Docker/OpenROAD, real ssh/ot-run, the hd_lep0N_w case; far-side behaviour inferred from the flags-only argument path with stubs, not a real remote.
