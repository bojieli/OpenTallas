# seam_drc: three-pass judgement of drt::check_drc markers (analysis only, changes no count)

`bin/drc_passes.sh ODB OUTDIR THREADS MEM_GB` runs `drt::check_drc` on the database as built (pass 1), on a copy with the gcell origin moved by half
a window (pass 2) and, only if a marker is still undecided, by a quarter window (pass 3); `bin/passes_verdict.py` classifies every marker
REAL / ARTEFACT / UNDECIDED (see its docstring). `bin/drc_passes_seeded.sh` is the variant that keeps a finished pass of an earlier run.
Launch through `ot-run` with an honest `--mem`. The scripts find each other through their own directory (`<root>/bin`).

Hard conditions added here (the owner has not decided rule (a); nothing is credited on this tool):

* A pass that lost entries turns a real marker into an ARTEFACT with no signal on that marker (measured: 20 and 80 entries cut off pass 2 of the
  planted-error database; planted errors 83 and 276, V3 Lef58CutSpacingTable, went from REAL to ARTEFACT; the run still ended with exit 2, but
  only because other cut entries showed up as ANOMALY, and a cut that removes only such markers gives no ANOMALY at all). So `passes_verdict.py` exits 3
  before any verdict unless every pass dir proves it is whole: `done.txt` `rc=0 markers=N ... rpt_md5=M` written by `chk.sh` after the run,
  N = entries in `c.rpt`, M = md5 of `c.rpt`, last entry complete. `chk.sh` deletes `c.rpt`, `done.txt`, `check.log` of an earlier run first, so a run
  that dies leaves no done.txt. Limit: done.txt, c.rpt and the md5 can all be rewritten by hand; there is no defence against that, only against
  truncation, leftovers and a dead run.
* `verdict.json`/`verdict.tsv` of an earlier run are deleted at the start; the verdict after pass 2 is `verdict.partial.*` and is renamed to
  the final names only when the last pass is in and the database sha is unchanged (an interim file was once read as a result).
* `drc_passes_seeded.sh` reuses p1 only with done.txt `rc=0` and this database's sha, p2/p3 only with the stamp it wrote itself (`src=<sha256> shift=<n>`).
* Old done.txt files without `rpt_md5` are refused unless `--legacy-done` is the first argument (then rc and marker count only).

Tests: `python3 tools/seam_drc/tests/test_seam_drc.py` (no OpenROAD; synthetic reports, stub chk/orpy/verdict for the drivers).

Measured with the real image (ot6), one run each: a database with no signal net (clean): `DRC_OWN_COUNT 0`, empty `c.rpt`, done.txt `own=0`; the 56 MB planted-error database:
`own=1759` = the 1759 entries of c.rpt (8 threads; the same count with 16 threads earlier). `check_drc` leaves one marker category named `DRC`; the database
also carries older categories ("DRC - iter N", "Global route ...") from routing, which the tool ignores. `own=-1` (no such category) is therefore refused.
