# Runtime qualification host relocation, 2026-11-30

The 03:22 qualification for `10fd714f069d` held `rt/current` at `d8c502953ec9`. Intel1 refused to admit the frozen QC 77f2 PRE, G0 and LAT checks below its 90 GiB scratch floor. The fourth red row was the aggregate self-suite. The qualification receipt is in the hub runtime directory.

COORD authorized relocating these three exact checks to epyc10. The sealed source tree and bind directories have the same absolute path on both hosts. SHA-256 from each host:

| Input | SHA-256 |
|---|---|
| Source manifest JSON | `3dcc23ff640b45beeb12fc30d078482a5265757146f62bc6dd17017d99783391` |
| Recorded source manifest ID | `fef5070a135ad62b5d25217171f0d769e8e7ff7ab232060f4eafa02125db14d1` |
| Sorted complete bind file digest list | `634f55534dc1da486a2725e27942f540256ac5d1019c36f6ca99fba133f1e3bb` |
| Plan | `77f2cc98f6622fc1b719174e674ae63be97d8ca85f64cd643250527f3cb96f6c` |
| Sidecar | `05d2401f8810e40b4886ecf218aa4fa591918deda755764cc54a7912ac7cea56` |
| As-built | `09090d6a41a62a53afacb7745c06c3003793502b21aef5d0ce1376c1f6e24eaa` |

Main `0842046c13d3` updates the three host fields and their matching scheduler arguments. Main `79ac16b350ff` correctly records a fleet refusal as infrastructure when ot-run prints NOT-RUN and exits 78. The canonical push gate passed all 22 qualifier tests.

The transient hub unit `codex-rt-relocate-follow` points `OT_RT_QUALIFIER` at `~/.local/state/ot-rt-relocation-1130/rt_qualify.py` for this transition only. The wrapper delegates to the immutable d8c502953ec9 qualifier and passes a copy of its full suite, changed only in the three host fields and the matching scheduler arguments. It retains the default full suite and the candidate self-suite. There is no change to the qualification thresholds, fixture paths, release mode, or automatic promotion criteria. Canonical qualification receipts remain in the runtime directory.

The scheduled follower already held its lock when the one-off unit started. The same wrapper is now set in the regular follower’s temporary `90-codex-rt-relocation-1130.conf` drop-in. Unit `codex-rt-relocation-cleanup` retires the drop-in and reloads the user daemon as soon as all three checks target epyc10 in the promoted suite. Candidate `79ac16b350ff` entered qualification before the drop-in took effect. The next candidate includes the host correction.

The independent epyc10 replay of the three relocated checks finished at 03:46 PST. PRE compatibility passed with the same two inherited START-SETTLE findings on both runtimes, G0 passed both runtimes, and LAT passed 1,922/1,922 on both. The diagnostic receipt is `/tmp/codex-rt-77f2.2U40CX/result.json` on intel2. Its filtered scope makes it ineligible for promotion. The scheduled full qualification is the promotion authority.

## epyc13 capacity follow-up, 04:05 PST

The 04:01 qualification of `919b3bd4c787` admitted none of the nine pinned design checks on epyc10 because its scratch was 289–293 GiB and the enforced floor was 300 GiB. The reference runner called six of the refusals RED and three INFRA. The candidate self-suite correctly classified all nine as INFRA. This receipt has no design failure from those checks.

COORD authorized moving these nine execution checks and the companion QC glue kit-RTL check to epyc13 after checking identity and stock admission. The source-manifest, named plan/sidecar/as-built, and complete sorted bind-file digests match epyc10 and epyc13 byte for byte. The three bind sets have aggregate digests `5fbcfadf5e35006f276bba6a59bb2babe8776623205ca9ef711023c8e335c41d` (KV), `a602633b44d2c88260d7edbca01edcac3cace302527dff7eb21cf1f98fb8b01e` (S81) and `634f55534dc1da486a2725e27942f540256ac5d1019c36f6ca99fba133f1e3bb` (QC). The QC glue postbind as-built and manifest match too. ORFS image ID `568cd04d203398429d533ffa6b4627813d98d753edf8dc8ab55fa7a0a06bf6f3` and Python executable digest `52e0a13e60a981d8c4b6478be2ba5176f69da07948a056bf49cf6f077e30cb41` match. The stock epyc13 admission smoke exited 0 at 3,518 GiB scratch free. No admission floor changed.

Main candidate `9cd17f1bc9fc` changes only these ten checks’ host fields and corresponding scheduler host arguments. The existing temporary follower drop-in now references `~/.local/state/ot-rt-relocation-1130-epyc13/rt_qualify.py`, which delegates to the immutable reference qualifier and preserves the complete check list. The candidate runs its own full suite. The successor cleanup unit retires the drop-in after the epyc13 suite reaches rt/current.

At 04:23 PST the canonical full suite finished GREEN, 19/19 checks, and the candidate self-suite finished GREEN, 18/18 checks. The normal follower promoted 9cd17f1bc9fc and updated the fleet by 04:23:54. The temporary qualifier drop-in retired at 04:23:55.
