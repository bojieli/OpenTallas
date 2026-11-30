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
