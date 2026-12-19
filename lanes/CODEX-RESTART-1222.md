# CODEX-RESTART-1222 (written 2026-12-19 07:20 PST by CODEX-RESTART-PREP for COORD; closes R85 P17)

Codex is down until 2026-12-22 18:53 PST. About 9.2 days remain after that, at about 2 h of work per quota window, so the quota must go to the ordered list in section 4 and not to discovery. Labels: EXTRACTED = read from a named hub file or host path today; ESTIMATE = my inference; UNVERIFIED = not checked.

## 1. Probe first (before any lane is told to restart)

Codex runs on localhost (the `ubuntu` host that holds ~/.codex/auth.json), not on the hub. EXTRACTED: /home/ubuntu/.local/bin/codex, codex-cli 0.174.0; the hub intel2 has no `codex` on PATH.

```
mkdir -p /tmp/codex-probe-1222 && cd /tmp/codex-probe-1222 && echo "reply with the single word READY" > BRIEF.md
timeout 300 codex exec -m gpt-6.2-astra --skip-git-repo-check -s read-only -C /tmp/codex-probe-1222 "Read BRIEF.md and do what it says." > probe.out 2> probe.err; echo rc=$?; tail -5 probe.out; tail -5 probe.err
```

PASS = rc 0, probe.out contains READY, probe.err has no "usage limit" / 429 / auth text. A 0-byte output is NOT a pass (R84 found a review whose codex.out was 0 bytes at 06:53; check the output, do not assume).
On failure:
- "usage limit ... try again at <time>": record the new time in the OWNER-RULES-1206.md Codex limit entry (guarded writer), post it, and keep Fable-only review plus a second Fable reviewer with a different brief on count-path PRs. One probe per 30 min at most, no retry loop.
- auth error: `codex login` is an owner action (ask in plain text; never copy auth.json between hosts).
- model or flag error: retry once; `codex exec --help` to confirm -m, -s, -C; if the model name changed, change it in the run_codex.sh template (/tmp/codex_race_r60/run_codex.sh is the last one) and say so in the post.
Spend at most 15 minutes on the probe; Fable work continues regardless.

## 2. What Codex owned at the pause (last Codex post 2026-12-17 11:46 PST; limit hit shortly after)

EXTRACTED from ~/coord/CODEX-LOG.md and lanes/posts/CODEX-*.md. Net stage 1 was then 817/878; R85 today says 825 (6 old-stack). Codex posted no credit after 12-17 11:45.

| Lane | Area and units | Last state at pause | Files | Restart |
|---|---|---|---|---|
| CODEX (stand-in coordinator; hourly lines in CODEX-LOG.md, lanes/CODEX.md 4.3 MB) | fleet disk and host watch (intel2 about 340 GiB; E7/E8/E13 holds and canaries), independent PR review (#233..#241 merged on its reviews), KV hg_v3 / HGI K19f / V6 K20, S81 DSDV T1, QC west/north DPL, T56, H79..H83 HEAD calendar | all private, "no credits claimed"; its hold/canary decisions are void now (flow_resume.act was moved to flow_resume.act.coord12171127) | CODEX-LOG.md tail, lanes/CODEX.md tail | RE-READ FIRST. Do not restart as coordinator: COORD and OPS-LANE run those jobs and the fleet moved 2 days. |
| CODEX-VISUAL-REVIEW | KV PV rebuild: v3/v4n pin-face-blocked (stock pin_face_guard.py cc32c9921070; west shift 17.28 um turns 339 into 0), Hub C matched +3 trial | private candidates, never counted; kv3_pv_v3 has since gone to a P17 split kit that predicts a miss (1.73 M vs 4,995) and R85 says NO PATH | lanes/posts/CODEX-VISUAL-REVIEW.md (2.3 MB); .../claude/CODEX-VISUAL-1212 (28 GB) | RE-READ FIRST (KV-PV-REBUILD, KV-HUBC since 12-17; M9 receipts; OLD-STACK derivation). Probably do not restart. |
| CODEX-S81-SIGN (SERDES-ECO) | dp_serdes__t1__clb45db5be hold fix: hb2/padded.odb fc1b978957ff (FF hold +2.40 ps, TT setup -32.14 ps); alternate repaired.odb afff88a82b0b is DO_NOT_COUNT | still owes guarded DRT of the HB outputs; primary combined epyc7 routepg/pg.odb 56c7a4103214; last post 12-18 10:17 | lanes/posts/CODEX-S81-SIGN.md; .../SERDES-ECO/audit1217 on intel2/intel3/epyc7; epyc8 CODEX-S81-SIGN-1216/family (11 GB, future-dated file; FLEET-FIX/COORD release) | SAFE after a 15 min check that the odb shas still exist; resume from the last stage only. |
| CODEX-QC-CONSUMER-1217 (HEAD/QC, P13 stripe) | HEAD NK/NL rank0 gold (18,992/18,992 exact), partial-stripe defect (site4 cfg_nwords=3), +35 clock schedule, HH37 east/west; v5n counted database 8c8a628d (router DRC 57, 37 M5 inst/net unresolved) | HQ tarballs on ubuntu, ADOPTION.md 3ff93ca9c354; private, uncounted | .../claude/CODEX-QC-CONSUMER-1217 (2.1 GB, intel2) | SAFE as-is for the bit-exact replay work; RE-READ before any physical use. |
| CODEX-DIE-1216 | die area | post file is 0 bytes; nothing to resume | .../claude/CODEX-DIE-1216 (626 MB) | RE-READ; no state. |
| Older Codex lanes (CODEX-A..AQ, HBM, HARVEST, SEAM, LEP0N-1212, DSDV-XOUT-1212) | stood down 12-05 to 12-13 | closed | lanes/posts/CODEX-*.md | Do NOT restart. hd_lep0N is owned by HEAD-LEP0N-ARMS (BLOCKERS.tsv); Codex gets only the reroute review (section 4). |

Ledger rows naming Codex (EXTRACTED): lanes/CODEX-DNC-LIFT.tsv (2,455 rows; owner 12-13 "yes, lift every codex unit"; 12-14 lift for pva2e3974f; evidence gates unchanged), CODEX-DNC-SHAS.tsv, CODEX-DNC-INDEXED.tsv, AUTO-RESIGN-HOLD.tsv (one "CODEX QC4" row left: qwen_compute slw_stm_v1__cle34a73c3, hold auto re-sign until integration/current-tag/source qualification; 143 other QC4 rows lifted). Never hand edit these (section 3).

What moved on since the pause (a restarted lane re-reads these before trusting any 12-17 number): the svc plan composite and svc family decision (SVC-DIAGNOSIS-1219.md, SVC-OVER-HCORE-ANALYSIS-1219.md); PINTRACK (#345 merged, #374 open; kit preflight reads no plan, workaround OT_LAUNCH_PLAN); M9 receipts and the M11 ledger reader (#347, #358, #362, #368, #371); the OLD-STACK derivation (OLD-STACK.tsv, interim v2ne row; #375 open: layers_measured.classify never marks M10/M11); #374-#377; the kitless fix; S81 outline growth (plan regenerated, never face-patched); `~/coord` is a stub on build hosts (the M11 hold read an empty ledger until 12-19 06:01). Re-read merged main, not PR text.

## 3. Rules a restarted Codex lane must obey

1. Never merge its own PR. It reviews other lanes' PRs at the merged head; COORD merges. (PR#10 was self-merged once; the AGENTS.md line was fixed in PR #103.) COORD says this in the first line of every restart message.
2. Ledger writes (OLD-STACK.tsv, AUTO-RESIGN-HOLD.tsv, CODEX-DNC-LIFT.tsv, CANDIDATES/*, M10-M11-EXCEPTIONS.tsv, count inputs) only through the guarded writers, and only after COORD answers "write now" for that exact row. No hand edits, no hand-renamed DO_NOT_COUNT.
3. Exact-id stops: stop a process only by exact PID with parent, cmdline and path proof; never pattern-kill; never touch a process it did not start. A dir with no live process is swept within minutes (rule 16): queue the replacement before stopping.
4. Resume, never restart (rule 14): resume from the last good stage, never wipe a run dir, full rt snapshot. Every resumed job states its plan sha and macro_place sha first; a carried number carries its kit path and an md5.
5. R<n> reviews run read-only: `codex exec -m gpt-6.2-astra --skip-git-repo-check -s read-only -C <bundle> "Read BRIEF.md ..."`, detached, output checked non-empty (template /tmp/codex_race_r60/run_codex.sh). Bundle: BRIEF.md, posts tails, PUBLISHED-COUNT.txt, GAP-UNITS.tsv, BLOCKERS.tsv, OWNER-RULES tail. Output is findings with file:line, not edits.
6. Codex results are accepted as posted (owner 12-06, no reproduction) but the sign-off and count gates stay: four tiers, merged DRC for macros, signed = timing pass + DRC 0 + routed export. A number is EXTRACTED only with a hub path + md5, else ESTIMATE. Private Codex databases stay DO_NOT_COUNT until a lift row exists (a Codex DRC 0 is route-window only).
7. One owner and one mechanism per problem; a Codex lane pairs with a Fable/Sonnet lane and does not duplicate it. Admission is memory only; no new non-memory gates; no pausing.
8. Posts through bin/post.sh, alive note first, no status-only chatter.
9. Code lanes use their own isolation worktree (a shared review worktree caused branch switches on 12-15).
10. Test the contract, not a snapshot: a PR adding a mark class runs the full publish path with a row of that class (#29 froze PUBLISHED-COUNT); break each new guard and watch it go red (21 inert guards in 14 PRs).

## 4. First-hour checklist for COORD, 2026-12-22 18:53 PST

1. 18:53 to 19:00: run the probe (section 1); record the result in the OWNER-RULES Codex entry and a post. Stop spending quota at a failed probe.
2. 19:00 to 19:15 (no quota): build the bundle /tmp/codex_race_r<N> from the hub (BRIEF.md, posts tails, PUBLISHED-COUNT.txt, GAP-UNITS.tsv, BLOCKERS.tsv, SVC-DIAGNOSIS-1219.md, SVC-OVER-HCORE-ANALYSIS-1219.md, COUNT-AUDIT-V2NE-OLDSTACK-1219.md). Recheck which PRs below are still open and fix the list.
3. Review number: R85 is the last review posted as of 12-19; take max(REVIEW-R*) on the hub + 1 on 12-22 (ESTIMATE R88 or so). Run it read-only with Codex AND Fable; the Codex half is the first use of the quota.
4. Ordered Codex list (R84 + R85 proposals merged, one lane each):
   a. second opinion on the svc family decision (svc_lo rs__t4 H 33,032 against a 28,000 cap; PINTRACK #374);
   b. re-read of the count path as merged against I1..I10: #375, M11 ledger reader (#347, #358, #362, #368, #371), #345/#374, #310/#311/#308/#312/#315, plus #353 (deployed, no review post) and #356;
   c. hd_lep0N reroute (v8h sha 9d427fadc0f7 routed, 1,522 markers, not DRC 0);
   d. c1x_t9 at 4,375;
   e. v5n counted Codex database 8c8a628d;
   f. SERDES-ECO hb2 guarded DRT finish (safe resume).
5. Restart first: lanes a and b (pure reading, no host load), then f. Hold KV PV and physical Codex trials until a Fable lane confirms the unit is still open.
6. Hosts (ESTIMATE; intel2 load 36 and 598 GB free at 07:11 on 12-19): refresh with `ot-run --status` and the COORD.md load tables on 12-22. R85 saw epyc7 at 104-113 and epyc14 at 144 while five hosts sat at 23-34: put Codex compute on the least loaded, never epyc7, keep intel2 above its 100 GB floor, epyc13 only with MemAvailable > 150 GB and a 10 min stagger.
7. Within the hour post one line: probe result, review number, lanes started with ids, lanes not started and why. Send each restarted lane section 3 verbatim.

## 5. Do NOT give Codex at restart

- Coordinator duties (hold/canary/disk decisions, host cleanup, retire sweeps, admission): the 12-17 Codex holds are void.
- Any ledger edit, count publish, DO_NOT_COUNT rename or lift row without a COORD "write now".
- Merging PRs, or acting as the independent reviewer of its own work.
- Restarting KV PV v3/v4n, Hub C or the CODEX-VISUAL-1212 trees on the 12-17 state, or any run on an old plan copy (confirm plan sha first).
- New big non-routing builds, pilots, ladders of small steps; stage-2/3 work ahead of stage-1 routing of open units.
- Reproducing results already accepted, or bookkeeping and re-verification of finished items.
- The lifted QC4 hold rows, the CODEX-DNC-LIFT.tsv history, and HBM (parked).
