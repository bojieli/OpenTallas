# PR-REVIEW-287-1218

PR #287 bojieli/OpenTallas, head c860e807ef7663ee1c0ba0f069f72fb02902ce78 (files: tools/die_plan/m11_exception.py, tools/die_plan/test_m11_exception.py; lanes/M10-M11-EXCEPTIONS.tsv is NOT touched, no row is written).
Method: git archive of the head, tools/die_plan + tools/fleet/ot_m12_hold.py + tools/autopilot/tally_marks.py + physical/common_flow, in one temp dir, deleted afterwards. Synthetic ledger only (the tests' tmp copies). Nothing written to hub or real ledgers.

VERDICT on c860e807ef7: REQUEST-CHANGES (small; the evidence checks are strong, the "owner" and unit-binding parts are not).

## Tests
tools/die_plan/test_m11_exception.py: 99 passed on the head.

## Own mutants (19; each applied to m11_exception.py, whole test file run)
KILLED 17, SURVIVED 3 (M2, M10, M19).
- KILLED M1 overflow gate (>999) removed; M3 cite outside kit accepted; M4 M9-PAIR lifted (waiver reusable for another unit's placement: 9 fail); M5 DUP check removed; M6 blank owner ref accepted; M7 dry-run writes ledger; M8 waiver + --m9-fail-cite both allowed; M9 any OT_GRT_STOP class accepted; M11 later-iteration/GRT-0096-after check removed; M12 RACE re-read removed; M13 flock removed; M14 GRT-0021 layer M9 check removed; M15 log-newer-than-config removed; M16 counted column label dropped; M17 runlog same-run byte-equality dropped; M18 runlog-older-than-GRT dropped.
- SURVIVED M2: cited log need not be the M9 kit's NEWEST GRT log (the `newest` check is untested; a stale earlier in-kit log with an over-gate last iteration is accepted).
- SURVIVED M10: the marker check uses the last OT_GRT_STOP, mutated to the first: untested (a runlog with an early grt_overflow marker followed by a later different stop is not covered).
- SURVIVED M19: os.replace swapped for an in-place write: atomicity is not tested (same for the pre-existing add path).

## Answers
(1) What --owner-waiver accepts. REF is any non-blank string (only `not waiver.strip()` is checked). Nothing proves "owner": no quoted owner-rules line, no date, no ledger lookup, no check that REF exists. Any lane can pass `--owner-waiver x`. Not bound to unit, evidence or expiry as a record: the only binding is indirect (the cited log must be inside the M9 kit that passes the same-placement M9-PAIR with the arm). No expiry. The row is the same ledger append as the other writer (flock of the directory, temp + fsync + os.replace, DUP refusal); there is no hash chain on this writer or on the existing one, so none is lost, but none is added. The label basis=OWNER-WAIVER plus ref in the reason and the counted column makes rows auditable, not authorised. What actually gates the waiver is the evidence, not the "owner".
(2) Other refusals intact. Yes by code and tests: (a) STACK13, (b)/(c) arm GRT-LOG/STALE/LAYER/CONG, (d) M9-PAIR (M4 kills), UNIT, DUP (M5), dry-run (M7), waiver + fail-cite refused (M8). Without the flag check_m9_fail is called as before. BUT the waiver path skips bind_unit(): the CANCEL-DESIGN-FAIL branch proves via ot-run status that the cancelled unit ran this M9 kit; the waiver branch has no such proof.
(3) Tests run: 99 passed; mutants above.
(4) Write safety: reuses append_row unchanged: directory flock, read old bytes, temp file in same dir + fsync + chmod, re-read compare (RACE) for non-locking writers, os.replace, temp unlinked on error. No .bak (none in the existing path either). Races vs the existing add path are the same code, so equal. Gaps: atomicity untested (M19 survives); the flock is on the directory fd, so a hand editor not taking it relies only on the RACE re-read (tested, M12 killed).
(5) Can a unit get onto M11 with no real over-gate evidence? Not through a casual call: it needs an in-kit GRT log whose last iteration line is >999 2D overflow, GRT-0021 M9, no later iteration/GRT-0096, a run_grt.log whose last OT_GRT_STOP is grt_overflow with a byte-equal last iteration line, mtimes ordered, and same-placement M9 pair. Yes through a lane that writes those files itself: all are plain files in a lane-writable kit dir, mtimes can be touched, and the run is not tied to an ot-run status record (bind_unit is skipped). The existing GRT-0096 path in the kit has the same file-forgery weakness, but the CANCEL path is hub-bound; the waiver is the weakest of the three. Also the 12-18 relaxation is "over the GRT gate", which this evidence matches; the name OWNER-WAIVER overstates, since no owner act is verified.

## Requested changes
1. Make REF verifiable or stop calling it owner proof: require REF to match a pinned owner-rules ticket/date pattern (e.g. `OWNER 12-18 ...`) AND exist in a checked-in/ledger list of authorised waivers (unit-bound: unit + M9 cite + expiry date), or rename the flag/label to what it proves (basis=M9-STOP-EVIDENCE) and drop "owner".
2. Bind the stopped run to the unit the way the CANCEL path does: call bind_unit (ot-run status record naming the unit and the M9 kit/host) in the waiver branch; otherwise a lane-written kit passes.
3. Add expiry (e.g. refuse after a date inside the authorisation record) or a per-unit single-use authorisation, so REF cannot be reused for another unit with another kit.
4. Tests for M2 (non-newest GRT log refused), M10 (earlier marker followed by another stop class), and an atomic-write/in-place regression; add a --dry-run-with-waiver test asserting the ledger bytes are unchanged.
5. Optional: record the sha256 of the cited log and run_grt.log in the row so a later audit can detect an edited log.

# DELTA REVIEW (round 2): head 0625d1331159790d0b534fc9b04a884afd51c63b (supersedes the c860e807 verdict above)

VERDICT on 0625d1331159790d0b534fc9b04a884afd51c63b: REQUEST-CHANGES (narrow). The author's five claims all hold in code and tests; the authorisation is still self-grantable by any lane because of WHERE it is read from and WHO can write it.

Tests: 121 passed on the head (127 with my 6 probes). Mutants: my 19 round-1 mutants are all KILLED now (M2, M10, M19 were the survivors); 12 new mutants (N1 owner-rules check skipped, N2 auth ledger skipped, N3 bind_unit skipped, N4 expiry ignored, N5/N6/N7 auth row unit/cite/ref not matched, N9 owner entry need not mention M10/M11, N10 entry date not matched, N11 cite-log sha256 not recorded, N12 ot-unit shape unchecked, N8 tail limit unlimited) all KILLED, except that N8 is "killed" only by a resource blow-up (the test builds a 10**9-line file), not by an assertion; N13 is a no-op control and survives as it must. 30 real mutants killed, 0 survivors (N8 weakly).

Claim check: (1) pinned form `^OWNER MM-DD$` + hub OWNER-RULES entry `^- YYYY-MM-DD OWNER\b` with `\bM1[01]\b` on the SAME line within the last 40 non-blank lines + hub AUTH row (unit, exact cite, ref, unexpired expiry): true; the tool never writes the ledger. (2) bind_unit(fs_hub, ot_unit, kit9, host) in the waiver branch: true (N3 killed). (3) expiry (N4) + single-use via DUP on the arm ledger (M5, killed): true. (4) tests for M2/M10/M19/dry-run: true. (5) row records sha256 of cited log and run_grt.log, the auth row and the bound unit: true (N11 killed).

## Attacks (probes in my own test file; hub = tmp dir)
A. WHO can write the files. intel2 ~/coord -> /srv/opentallas-scratch2/claude/hub-coord; OWNER-RULES-1206.md is -rw-rw-r-- ubuntu:ubuntu, lanes/ is drwxrwxr-x ubuntu:ubuntu. Every lane runs as uid ubuntu, so every lane can append to OWNER-RULES and create/append lanes/M11-WAIVER-AUTH.tsv (not yet present). "Written only by COORD" is convention, not a control; nothing in a row is signed.
B. WHERE the hub is read from. `fs_hub = Fs(args.m9_fail_host, ...)`: the hub is whatever the caller names; the default (empty) is the LOCAL host's ~/coord (then the /srv path). A lane on any host with a writable ~/coord, or any host it can ssh to via --m9-fail-host, supplies its own OWNER-RULES + AUTH + ot-status and the tool checks those. This defeats claims (1)/(2) for a lane that wants it.
C. Option injection via --m9-fail-host: probe confirms Fs puts the host unquoted and without `--`: argv = [ssh -n -o BatchMode=yes -o ConnectTimeout=10 -oProxyCommand=touch_x 'cat /x'], so a host starting with `-o` is an ssh option (command execution as the caller). Pre-existing in Fs, but --m9-fail-host is now the waiver's trust anchor.
D. Cite whitespace: trailing space, leading space, `//` and `/./` variants of the cite are REFUSED (WAIVER-AUTH, exact string compare). An AUTH row padded with whitespace around cite/ref matches (fields stripped): harmless.
E. Expired row refused; a row for another unit refused; an expired row followed by a valid row for the same tuple is accepted (intended).
F. OWNER text: the check needs only a line starting `- YYYY-MM-DD OWNER` for the pinned date that mentions M10/M11 anywhere. Probe: `- 2026-12-18 OWNER (via COORD): do NOT allow M11 for anyone; the M10 pad rename is cosmetic` is ACCEPTED (rc 0); `- 2026-12-08 OWNER: M11 on stack13 needs the unit in lanes/M10-M11-EXCEPTIONS.tsv` (the HOLD itself) is accepted as basis for `OWNER 12-08`. The hub holds exactly one 12-18 entry (line 144), already at position 40 of the last 40 non-blank lines (115 total): the next line appended to OWNER-RULES makes every waiver refuse. Fragile both ways.

## Answers refreshed
(1) Owner proof is now two lane-writable hub files read from a caller-chosen host: stronger against typos, not against a lane. (2) Other refusals intact; bind_unit added. (3) Tests and mutants as above. (4) Write path unchanged and its atomicity is now tested (M19 killed). (5) A unit cannot reach M11 by accident without over-gate evidence; a lane that fabricates kit logs plus its own hub/OWNER-RULES/AUTH copy can, because none of the proofs is outside lane write access.

## Requested changes (narrow)
1. Do not take the hub from --m9-fail-host for the waiver: pin it (refuse unless it resolves to the hub host/path), validate the host against ^[A-Za-z0-9._-]+$ and put `--` before the host in Fs._ssh (fixes C for all callers).
2. Make AUTH non-self-grantable: COORD signs each row (HMAC with a secret only COORD holds) or the file is root-owned / append-only (chattr +a) written through sudo; state which in the PR.
3. Bind AUTH to the evidence: add the cited log's sha256 as an AUTH column so a log edited after authorisation is refused.
4. Tighten the OWNER entry check: require the allowing phrase (e.g. `go with M11`) and no negation, or drop it as redundant with a signed AUTH; remove the tail-40 fragility (search the whole file for the pinned date entry).
5. Tests for C (host starting with '-') and F (a negative or unrelated M10/M11 line is refused).

# ROUND 3 (head fa080fc61be05adf7a36cb1b2eaf0ace2db90201; supersedes the 0625d133 verdict)

VERDICT on fa080fc61be05adf7a36cb1b2eaf0ace2db90201: REQUEST-CHANGES, two small code fixes plus one PR-text sentence. Everything else claimed is true. With those three done I would APPROVE as a detective control (the docstring's own words: audit trail, not access control).

Tests: 131 pass on the head (the PR says 130). Mutants: all 19 round-1 and 12 round-2 mutants re-run (N8 is obsolete, the tail limit is gone) plus 8 new ones (R1 hub taken from --m9-fail-host again, R2 host regex off, R3 `--` removed, R4 negation ignored, R5 auth cited-log sha not compared, R6 hub commit not recorded, R7 auth-line sha not recorded, R8 hub always local): 39 run, 39 KILLED, 0 survived (N11 not applicable: its pattern is no longer unique).

## Claims verified
1. Hub pinned: build_row uses hub_fs() (constant HUB_HOST intel2 / HUB_HOSTNAME tolerant-swine); --m9-fail-host is no longer read for the waiver (R1 killed). Confirmed intel2's hostname is tolerant-swine.
2. ssh hosts: HOST_OK ^[A-Za-z0-9][A-Za-z0-9._-]*$ checked in Fs.__init__, `--` before the host (R2, R3 killed). Probe results: refused `-oProxyCommand=x`, `-v`, `a b`, `é.example`, `a;b`, `$(id)`, `../x`, `/tmp/x` (a local path is NOT a host), `-`, `.x`, fullwidth `ｈost`, tab; accepted `x.y_z-9`, `localhost` (treated as local). One nit: `host\n` is accepted (`$` matches before a trailing newline; use `\Z` or fullmatch); harmless because it lands as one argv element after `--`.
3. OWNER check: searches the whole file, one-line `- YYYY-MM-DD OWNER` entry of the pinned date, needs an allowing sentence, no negation in that sentence; tail-40 gone. The real hub 12-18 entry (line 144) passes by construction (its "go with M11" sentence has no negation). The 12-08 hold line is refused; an allowing sentence split over two lines is refused; "do not go with M11", "never go with M11", "M11 is not allowed", "no M11 is allowed" are refused.
4. AUTH gains m9_log_sha256, compared with the cited log (R5 killed).
5. Row records the auth line sha256, line number and hub commit (git log -S, or none) (R6, R7 killed); docstring LIMIT paragraph says plainly it is detective, not access control.

## Remaining attacks that work
A. Negation outside the quoted span is not seen. The sentence splitter also splits on `"`, so `- 2026-12-18 OWNER: do not "go with M11" yet` is ACCEPTED (allowing segment `go with M11` has no negation). Same for `... M11 is banned; go with M11 on t72 only` and `go with M11? no.` (the `no` is its own sentence). Negation is only checked inside the one segment that holds the allowing words.
B. $HOME spoof on the hub. When hostname == tolerant-swine the hub is LOCAL and the candidates start with `~/coord/...`; Fs.realpath/grep_json use os.path.expanduser, i.e. the caller's $HOME. Probe: HOME=<tmp>, gethostname patched to tolerant-swine -> check_owner_ref accepts a fake `<tmp>/coord/OWNER-RULES-1206.md`. The same holds for AUTH and for `~/.local/state/ot-status`. So the "pinned hub" is pinned only for the ssh case; on the hub itself an env var redirects it, and the detective hub-commit record then points at the fake tree. This also defeats the audit trail (line_origin runs git in the spoofed dir).
C. No per-line proof that the owner entry itself is genuine (any lane can append `- 2026-12-18 OWNER ... go with M11` to OWNER-RULES). Accepted as the stated LIMIT; the hourly COORD audit is the only control, and it is not in the repo.

## Requested changes
1. Hub-local resolution must not depend on $HOME: use only the absolute /srv/opentallas-scratch2/claude/hub-coord paths (and an absolute ot-status dir, or pwd.getpwuid home) for the waiver; refuse if they do not exist. Add a test with HOME set elsewhere.
2. Negation: apply NEGATION to the whole entry line outside quotes-split segments, or to the whole line (the real 12-18 line contains "never requested" and "not an owner rule", so a whole-line check would refuse it: then check negation within the 12 words before the allowing phrase and the rest of its clause, not per quote segment). Add tests for `do not "go with M11" yet` and `go with M11? no.`.
3. PR description: YES, I require the sentence "this is an audit trail (detective control), not an access control; a lane running as the hub uid can append to any hub ledger" in the PR body, because the title/body currently read as an authorisation gate and the merger would otherwise assume enforcement. Optional: fullmatch for HOST_OK.

# ROUND 4 (head 210f2c14336d5c67ce643986afb96bd58eca1f49; supersedes the fa080fc6 verdict)

VERDICT on 210f2c14336d5c67ce643986afb96bd58eca1f49: APPROVE, as a detective control, with non-blocking nits (below). Both round-3 code requests and the PR-text request are met.

Tests: 136 pass on the head (the PR text said 129). Mutants: my 39 earlier mutants re-ported to the new code plus 7 new ones: 45 run, 44 KILLED, 1 SURVIVED. New and killed: hub paths via `~` for OWNER-RULES (S1), the auth ledger (S2) and ot-status (S3); look-back window dropped (S4); look-ahead window dropped (S5); `never` dropped from NEGATION (S7); host fullmatch -> match (R2). Survivor S6: `except` removed from the NEGATION word list is not caught by any test (cosmetic: only the 'M11 allowed except t72' wording relies on it).

## Verified
1. Absolute hub paths: HUB_OWNER_RULES, HUB_WAIVER_AUTH are /srv/opentallas-scratch2/claude/hub-coord/... only; bind_unit gets HUB_OT_STATUS=/home/ubuntu/.local/state/ot-status explicitly; no `~` in the waiver path (S1-S3 killed). Probe with HOME and TMPDIR both set to a dir holding a fake coord/OWNER-RULES-1206.md and gethostname patched to the hub: the fake is NOT read (refused: the real /srv path does not exist in the test env). A symlinked hub file IS followed (realpath), which is the stated LIMIT (anyone who can write the hub dir can swap files); line_origin then runs git in the resolved dir. HOME/TMPDIR are not used by the waiver path.
2. Negation: window = allowing sentence + the one before + the one after (split on . ! ?). Probe refused: 'M11 is not disallowed' (refused, no allow phrase), 'M11 allowed except t72', 'M11 is allowed except t72', 'NO. no. No. go with M11'. The real 12-18 line (hub line 144, with 'never requested') ACCEPTED.
3. Host fullmatch: trailing newline refused; probe confirmed.
4. PR body now has 'Limit of the waiver control (read this before relying on it)': audit trail, detective control, not an access control; COORD audits hourly. Good.

## Residual (non-blocking; all need a forged hub entry or ledger row to matter, and the PR says so)
a. The negation check is a word-list heuristic. Probes ACCEPTED: 'we won't / shouldn't go with M11', 'we don’t go with M11' (curly apostrophe), 'go with M11 without the gate', 'I am against it. Really. Still: go with M11' , 'hold M11. wait. go with M11 later', 'M11 is allowed only if the sky is green', and a negation TWO sentences away ('do not allow M11 for anyone. Really. go with M11'; 'go with M11. Really. But do not do it'). A dot inside a token ('do not go with M11 on c1x_t6.m11b. go with M11 on t72') also splits the sentence. Suggest adding won't/shouldn't/wouldn't/isn't/aren't/without/against/hold/stop/only if/curly-apostrophe forms and normalising ’ to ' before matching, and a test for S6.
b. Structural fix, if COORD wants more than a heuristic: put the sha256 of the OWNER-RULES entry line in the auth row (COORD copies it) so a later or different entry cannot satisfy the check.
c. HOST/hostname pin: hub is local when socket.gethostname()=='tolerant-swine'; a user with root can change the hostname, same as any local-trust check.

## Answers in final form
(1) owner proof = pinned `OWNER MM-DD` + a hub OWNER-RULES entry + a hub AUTH row bound to unit, exact cite, cited-log sha256, ref, expiry, ot unit; audit line sha256 + hub commit recorded; a lane running as the hub uid can still forge both files (stated, detective only). (2) other refusals intact. (3) tests/mutants above. (4) writer atomicity unchanged and tested (M12, M13, M19 killed). (5) a unit cannot reach M11 without the over-gate evidence, a forged ledger entry, and an audit miss.
