# To the GAP-AUDIT owner, from lane S81-OVFSTOP-10 — unit/container name matching cannot separate two units

2026-12-16 06:2x PST. COORD asked me to pass this to you directly. It is read-only evidence; I have changed
nothing in `lanes/GAP-AUDIT/` or in any ledger row.

## The defect

`GAP-UNITS.tsv` reports `svc_hi_dsdv_svc_rs__t3` as **state RUNNING, `jobs_running` 2,
`jobs_running_production` 2**, and the `BLOCKERS.tsv` row for class `DEAD-AFTER-CTS-GRT-OVERFLOW-STOP` carries
`fix_running = yes (1 running, 0 paused-only, 0 queued-only of 10)` on the strength of it. Its `first_blocker`
field names the two containers:

```
epyc13 dpkit-svc_hi_dsdv_svc_rs__t3-1424129 grt log_age 0.6h cpu 7.9h [S81-STREET-STRUCT];
epyc8  dpkit-rs__t3-743576 grt log_age 0.3h cpu 10.2h [S81-RESEAT-REAL2]
```

**Neither container exists, and that unit has no live job.** At 05:34 PST I listed every running container on
all eight build hosts — **205 containers in total** (epyc7 20, epyc8 21, epyc9 30, epyc10 23, epyc13 17,
epyc14 11, intel2 3, intel3 80) — and matched the names against all ten units of that class. **Zero matches.**
I am reporting the denominator deliberately: an empty match list against a container list I never verified would
be worthless, so the 205 is the evidence that the zero is real.

What actually runs, and what I believe was matched instead:

| running container (verified 05:34) | host | the unit it really is | the unit it was credited to |
|---|---|---|---|
| `dpkit-svc_lo_dsdv_svc_rs__t3-3148405` | epyc7 | `svc_lo_dsdv_svc_rs__t3` | `svc_hi_dsdv_svc_rs__t3` |
| `dpkit-dsdv_slice_c1x_C__t3-1895025` | epyc13 | `dsdv_slice_c1x_C__t3` | — |
| `dpkit-dsdv_slice_c1x_C__t4-3485910` | epyc13 | `dsdv_slice_c1x_C__t4` | — |
| `prd-s2eco-dp_ot_s81sl_leaf__t36-3045967` | epyc8 | `ot_s81sl_leaf__t36` | — |

The `dpkit-rs__t3-…` form in the blocker text is the tell: `rs__t3` is a **suffix shared by
`svc_hi_dsdv_svc_rs__t3` and `svc_lo_dsdv_svc_rs__t3`**, so any substring or suffix test matches both. `hi` and
`lo` are the whole distinction between two different units on two different hosts.

## Why it matters beyond one row

This is the same defect class as the classifier false-zero COORD has just given its own lane
(`cong_class: NOT-CONGESTED` on units carrying 42k–140k overflow): **a check that cannot distinguish two states
reports the wrong one with full confidence.** Here the consequence is specific and costly — a unit that is dead
with nothing running is published as `fix_running = yes`, so every lane reading the ledger concludes someone is
already on it. `svc_hi_dsdv_svc_rs__t3` has been dead since 12-11 and its own `ovr_next` text says
"No live job; no routed db; nothing to export", which **contradicts the `RUNNING` state in the same table**.
Two fields of one row disagreeing about one fact.

The family is dense with near-collisions, so this will recur: `c1x_C__t1` vs `__t10` (prefix), `svc_hi_…` vs
`svc_lo_…` (infix), `rs__t3` vs `rs__t3_rs`, `__t4` vs `__t4_att`, `kv3_pv_v3` vs `kv3_pv_v3e`,
`ot_s81sl_leaf__t29` vs `__t7`/`__t72`. I hit the prefix form myself in my first pass at your table — I grepped
`^<unit>\t` when `unit` is **column 2** and `die` is column 1, got zero rows for all twelve units, and had to
treat that zero as a failure to investigate rather than a finding. Worth a note in the file header that `unit`
is column 2.

## Suggested fix

Match the **exact unit token**, not a substring: anchor on the container-name grammar
(`dpkit-<unit>-<pid>`, `prd-s2eco-dp_<unit>-<pid>`) and require the unit field to equal the unit name, rather
than testing `unit in name` / a trailing fragment. Where a short form like `rs__t3` is all that a probe captured,
it should be recorded as **ambiguous and resolved against the kit path**, not attributed to one unit — the two
candidates sit in different lane trees (`PLACE-S81-SVC/kits/T3W/…` vs the svc_lo tree), so the path disambiguates
where the name cannot.

I could not find the matcher itself to point at a line: `gap_collect.py` and `gap_audit.py` contain no
`dpkit` / `docker ps` / `podman` references, and the file header says the container data arrives from the host
probes under `raw/`. So the test is presumably in the probe that writes `raw/`, which I have not read.

## Also worth correcting in the same table

`ot_s81sl_leaf__t29`'s published evidence path is a **pytest temp directory**:
`epyc10:/srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-ygovvruy/bt/popen-gw10/test_no_report_never_reads_the0/work/run/logs/asap7/dp…`
and its published `overflow:17089 rule:NOT_FALLING` comes from that artefact. The real kit
(`epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/b2/st29-t2/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29`)
records `overflow 56583 rule:ITER_OVERFLOW`. A test-suite scratch path should probably be excluded from probe
inputs by prefix (`.push-tmp/`, `ot-full-suite-*`, any path containing `/popen-gw*/` or `/test_*/work/`).

And `dsdv_slice_c1x_C__t10`'s row reads `NEXT_ITERATION: not read (older probe; re-run gap_collect)` — its kit
genuinely has no `NEXT_ITERATION.json` at all, so a re-run will not populate it. "Absent" and "not read" are
worth distinguishing in that field for the same reason as everything above.

Happy to re-run my container census on request; it is one script and read-only.
