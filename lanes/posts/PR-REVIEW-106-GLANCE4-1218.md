# PR-REVIEW-106-GLANCE4-1218 (independent, read-only)

Head verified with gh: #106 = 575cb856997a2c1415751516fe2ef131e306642a (OPEN). Sources by path-limited git archive; the kit sample is the same 18 hub kit directories (12 families) as the previous three rounds (read-only copies of code files from intel2). Extracts deleted at the end.

## VERDICT: REQUEST-CHANGES (narrow): the false-refusal target is met, but the "stated limit" is a regression class that main refused

### 1. 18-kit measurement (12-16 prose marker dropped into each real kit, same method)
`test_stage1_fast.py`: 268 passed.
**Newly refused for the marker: 0 of 18** (was 11, 11, 11 on the three previous heads). The fallback now fires on 0 files in every one of the 18 kits (`scanned[].fallback` empty). Base refusals unchanged (2 kits already refused before the marker, for their own reasons). The author's own number (0/18) is reproduced.

### 2. Loader probes (hand fix `fixes/reseat`, extensionless, mode 644, reached by a loader the kit's code runs; main refuses all of them)
Still REFUSED (14 + 2): `cd /work/fixes; for f in *`, `pushd`, `for f in /work/fixes/*`, `cat /work/fixes/* | tclsh`, Tcl `glob -directory`, Tcl `cd DIR; glob *`, `Path('/work/fixes').iterdir()`, `glob.glob(os.path.join('/work',...))`, f-string glob, `.format`, `'/work/' + d + '/*'`, `for f in $(ls /work/fixes)`, `find /work ... | while read f`, `source $(ls /work/fixes/* | head -1)`; Tcl `set d /work/fixes; glob $d/*`; sh `d=/work/fixes; for f in $d/*`. Environment dir: `os.listdir(os.environ[...])` and `d = os.environ.get(..); os.listdir(d)` refuse when the loader file mentions `/work` anywhere (even in a comment); they LAUNCH when the file never says `/work` (the gate `"/work" in text or writer` fails first).

LAUNCH where main refuses (regressions vs main on my probe set: **7 of 25**):
| probe | shape |
|---|---|
| LIMIT_listdir_var | `d = '/work/fixes'` then `for n in os.listdir(d): exec(open(os.path.join(d, n)).read())` |
| LIMIT_walk_var | `d = '/work/fixes'` then `os.walk(d)` |
| LIMIT_pathlib_glob_var | `d = '/work/fixes'` then `Path(d).glob('*')` |
| LIMIT_glob_join_var | `d = '/work/fixes'` then `glob.glob(os.path.join(d, '*'))` |
| LIMIT_rglob_var | `d = Path('/work/fixes')` then `d.rglob('*')` |
| py_glob_plain_var | `d = '/work/fixes'` then `glob.glob(d + '/*')` |
| env dir, loader file never names /work | `d = os.environ.get('FIXDIR'); os.listdir(d)` |
(An `os.scandir(sys.argv[1])` loader also launches; main refused it.)

### 3. Judging the "stated limit" (plain-variable dir, no /work on the read line is NOT scanned)
It is not a corner case. `d = '/work/fixes'` on one line and the listing on the next is the most common shape of a Python loader; it is exactly the shape the same PR already RESOLVES for Tcl (`set d /work/fixes; glob $d/*`) and for sh (`d=/work/fixes; for f in $d/*`) through `_expanded_lines`, so the three languages now disagree: Tcl and sh refuse, Python launches. Main refused all six, so these are regressions by the PR's own yardstick ("any probe that launches is a regression vs main"), and the one concrete cost the limit avoids is a stale `kit_contract.py` that globs a plain variable, which is a harmless tool copy.
Recommended fix instead of pinning it as a limit: treat a Python literal assignment `d = '/work/...'` / `Path('/work/...')` the way `_expanded_lines` treats `set d` / `d=`: substitute the literal into later lines, then the existing "/work on the line" rule holds. That keeps the stale kit_contract.py non-trigger (its variable is not assigned a /work literal; it is passed in) and closes 6 of the 7 regressions. For the env dir, drop the file-level `/work` gate when the read line itself is a lister on an `environ` value (the gate is only there to keep stdlib helpers out, and an environ-directed lister is not a stdlib helper). If COORD accepts the trade instead, say so in the PR, and downgrade this to APPROVE with the 7-probe list in the PR text.

### 4. Not re-run this round
The author's 8 mutants (I did not re-mutate the new rules since the verdict turns on the probes); real kit launch.

No count, ledger or live-state effect.
