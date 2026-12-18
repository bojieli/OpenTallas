# PR-REVIEW-106-266-GLANCE3-1218 (independent, read-only)

Heads verified with gh: #266 = d9db1968a1b213b589ffafd4fb8e4b72caca1932 (OPEN), #106 = f7238be690d4dab83a8b3eabee14ca6a88e278ae (OPEN). Sources by path-limited git archive; kit samples are the same read-only code-file copies of 18 hub kit directories (12 kit families) as in the last two rounds. Extracts deleted at the end.

| PR | head | VERDICT |
|---|---|---|
| #266 | d9db1968a1b2 | **APPROVE** (patch identical to the approved 991aa689) |
| #106 | f7238be690d4 | **REQUEST-CHANGES**: still 11 of 18 real kits falsely refused (target 0); 1 loader probe launches that main refuses |

## #266
The head is one commit (parent b3abadb5) on a fresh branch. File patch versus the approved 991aa689 (its diff against #100's 76cda464): `diff` + added/removed lines, ignoring blank-only changes and file-mode headers: **identical, 47 of 47 lines**. Tests on the new tree: test_routed_tier + test_stage1_tally 169 passed (same count as before). My earlier mutant results (10 of 11 red; only the writer call-site `wanted = []` untested) carry over unchanged since the patch is the same.

## #106
Tests: `test_stage1_fast.py` 251 passed.

### 18-kit measurement (the 12-16 prose marker dropped into each real kit)
**Newly refused for the marker: 11 of 18. Previous head: 11. Original head: 11. Target was 0.**
The fallback now fires on 2 files per kit instead of 17 (progress), but those 2 are enough, and they are the same on every refused kit: stale copies of `kit_contract.py` and `signoff.py` (and `lec_async.sh` in one kit). The triggering lines are ordinary path code that merely contains the literal `/work/`:
- `p = Path(kit) / w[len("/work/"):]` (signoff.py)
- `p = Path(kd) / value.replace("/work/", "", 1)` (kit_contract.py)
- `f=Path(k)/net[6:] if net.startswith('/work/') else Path(net)` (lec_async.sh)
These strip a `/work/` prefix to resolve one given path; they list and read no directory. The new rule "a Python computed path counts on a line naming /work" accepts them. The hub kit the author measured (nativeRF1Cold1217_nh) is one of the 7 kits where it does not fire (marker not refused: 0 fallback files), which is why the 7 fixtures from it pass; kit_contract.py and signoff.py copies from any of the other 11 kits would have exposed it.
Fix options: (a) require BOTH a path-building expression and a reader/lister on the SAME line, with a glob/listing word (`glob`, `listdir`, `iterdir`, `scandir`, `walk`, `rglob`) rather than `open(`/`Path(` alone; `Path(kit) / w[...]` has neither a lister nor an open; (b) add the stale `signoff.py`, `kit_contract.py` and `lec_async.sh` of a refused kit (e.g. S81-OVFSTOP-10/codex1217/cluster/place1, S81-ENG-RR/e-source-spread-1208) as fixtures with the marker: they must launch. Re-measure on all 18 before the next head.

### Loader probes (hand fix `fixes/reseat`, extensionless, mode 644, reached by a loader the kit's code runs)
Refuse as on main (13): `cd /work/fixes; for f in *`, `pushd`, `for f in /work/fixes/*`, `cat /work/fixes/* | tclsh`, `glob -directory`, Tcl `cd DIR; glob *`, `Path().iterdir()`, `glob.glob(os.path.join(...))`, f-string glob, **`.format(`** (restored and now refuses), `'/work/' + d + '/*'`, plus your three new ones: `for f in $(ls /work/fixes)`, `find /work -type f -path '*fixes*' | while read f; do . $f; done`, `source $(ls /work/fixes/* | head -1)`.
LAUNCHES but main refuses (regression, 1): `import os; d = os.environ['FIXDIR']; for n in os.listdir(d): exec(open(os.path.join(d, n)).read())`: a directory taken from the environment, no `/work` on the line, so the new "/work on the line" requirement lets it through. (Same shape as the Python limit pinned earlier, but now it also covers `listdir`, which is a lister.) Suggest: a lister (`listdir`/`iterdir`/`scandir`/`walk`/`glob`) on a variable or env path counts without `/work`, the opposite of what the rule above should keep out.
Not regressions: `find /work -name '*.tcl'` and `ls /work/fixes/*.tcl` cannot reach an extensionless hand fix, so launching is correct (main refused only because it scanned every text file).

### Other
- Receipt: `scanned[].fallback` is populated with the triggering line, which made the above diagnosable in minutes.
- No count, ledger or live-state change.

What ran: both suites; 18-kit marker measurement; 18 loader probes (15 + 3). Not run: mutation of the new `/work`-line rule (I stopped at the failed target), real kit launch.
