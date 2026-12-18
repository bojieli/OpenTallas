# PR-REVIEW-106-GLANCE5-1218 (independent, read-only)

Head verified with gh: #106 = 52cf5fe9bb3bc4a86c2585cbddc161823550466e (OPEN). Path-limited git archive of that sha; the same 18 hub kit directories (12 families) as the last four rounds; synthetic loader kits built with the repo's own `_chained_kit`. Extracts deleted at the end.

## VERDICT: APPROVE (with two stated limits to record in the PR text)

- Tests: `test_stage1_fast.py` 279 passed.
- **18-kit measurement (12-16 marker dropped into each real kit, same method): 0 of 18 newly refused**; the fallback fires on 0 kits (`scanned[].fallback` empty everywhere). Stays at the target after the new literal-substitution and environment rules.
- **Loader probes, my 25-probe list rebuilt (plus 8 new Python shapes), main refuses every one of them** (hand fix `fixes/reseat`, extensionless, mode 644, reached by a loader the kit runs). The previous seven regressions are closed: all six `d = '/work/fixes'` + `os.listdir(d)` / `os.walk(d)` / `Path(d).glob('*')` / `glob.glob(os.path.join(d,'*'))` / `d.rglob('*')` / `glob.glob(d + '/*')` forms now REFUSE, and so do `os.environ[..]` inline, `d = os.environ[..]`, `d = os.environ.get(..)`, `d = os.getenv(..)` and `os.scandir(sys.argv[1])` with no file-level /work gate. Everything from earlier rounds still refuses: cd/pushd + `for f in *`, `for f in /work/fixes/*`, `cat DIR/* | tclsh`, Tcl `glob -directory`, Tcl `cd DIR; glob *`, `iterdir`, `glob(os.path.join('/work',..))`, f-string, `.format`, `+`, `$(ls /work/fixes)`, `find /work ... | while read`, `source $(ls /work/fixes/* | head -1)`, Tcl `set d` + `glob $d/*`, sh `d=` + `for f in $d/*`, `d = os.path.join('/work','fixes')`, `d = '/tmp/x'; d = '/work/fixes'` (last assignment wins).

## Probes that launch where main refuses (the remaining limit, 4)
| probe | verdict |
|---|---|
| `d = sys.argv[1]` then `os.listdir(d)` | launches. Same shape the author deliberately lets through for a stale tool (argv-fed run dir). `sys.argv` counts only directly in the lister call, not through a variable. Record as a stated limit; a fix would need to tell a run-dir argument from a fix-dir argument, which is not decidable here. |
| `base = Path('/work'); d = base / 'fixes'; d.iterdir()` | launches. A literal chained through a second variable is not substituted (one level only). Cheap to fix (substitute transitively) or pin as a limit. |
| `run = sys.argv[1:]` + `os.listdir('.')` | launches by design (the stale-tool shape the author names); main would refuse only because it scans every text file. |
| `def load(kd): ... Path(kd).glob('*')` (a parameter, never assigned a /work literal or an env value) | launches by design (stale `kit_contract.py` shape); a loader hidden behind a parameter is the true false-negative left. |
So against main: 4 of 33 probes launch, all in one family (a directory held only in a function parameter, an argv value, an argv slice, or a two-hop literal). Zero of the shapes that real kits' loaders use in Tcl, shell or direct Python.

## Notes
- The remaining limit is stated and pinned by the author for the parameter and argv-slice shapes; I would add the two-hop literal (`base = Path('/work'); d = base / 'fixes'`) and `d = sys.argv[1]` to the pinned list or fix the first.
- No count, ledger or live-state effect. Mutation of the new substitution/environment rules was not re-run by me (author reports 7 of 9 red, 2 equivalent).
