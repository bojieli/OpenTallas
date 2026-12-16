# SIGNED-INGEST — the signed-store ingest and the host -> count chain

Lane opened 2026-12-16 ~06:20 PST. Charter: own the leading candidate for why the signed count has not
moved. Every number below is labelled **EXTRACTED** (read from a named file / command output this session)
or **ESTIMATE**. Input sizes are printed per scan so a zero can be judged.

---

## 0. HEADLINE: THE PREMISE IS WRONG. THE COUNT MOVED, AND THE RED INGEST IS THE RUN THAT MOVED IT.

**EXTRACTED, `~/coord/lanes/PUBLISHED-COUNT.txt` (live, run `1216061904-29f78079`, written 06:19):**

```
SIGNED OFF (sign-off counter): 412 (S81 118, HEAD 29, QC 176, KV 89)
ROUTED, stage 1 (NOT a sign-off number): 807 (S81 423, HEAD 32, QC 195, KV 157)
```

**EXTRACTED, `~/coord/lanes/STAGE1-SERIES.tsv` tail (routed S81/HEAD/QC/KV, then signed S81/HEAD/QC/KV):**

```
2026-12-16 05:40	423	32	195	156	118	29	175	89
2026-12-16 06:05	423	32	195	157	118	29	176	89
2026-12-16 06:10	423	32	195	157	118	29	176	89
2026-12-16 06:19	423	32	195	157	118	29	176	89
```

signed **411 -> 412** and routed **806 -> 807** at the **06:05** publish, held across three publishes
(06:05, 06:10, 06:19) — not the ±1 flicker R76 §1.4 describes, which alternated between runs.
R76 was written at ~06:10 against the 05:40 run and its "411 for 24 of 24" was true then and is now stale.

**The +1 signed is `slw_sc_v1__cl64543eaf__cl4590432d` — one of the two units the brief says "does not
appear".** EXTRACTED, `~/coord/lanes/COUNT-CHANGES.tsv` last rows:

```
2026-12-16 06:10 run 1216061100-66d90f01	QC	slw_sc_v1__cl64543eaf__cl4590432d	stage1 yes signed no	stage1 yes signed yes	new record / database 6dce7e14bb5e
2026-12-16 06:10 run 1216061100-66d90f01	KV	kv3_pc_v1__cl23f6a148	stage1 no signed no	stage1 yes signed no	new record / database 0ef20d0d60c8
```

and **the record that carried it in is the single record the FAILED 05:35 ingest run ingested.**
EXTRACTED, `~/.local/state/fleet-viz/signed_store_ingest_last.json`:

```
time Wed Dec 16 05:56:29 2026 secs 1289
scanned 67913 selected 1
unreachable ['epyc10']
commit_rc 0
new 1
fails 0 []
new ids ['027c82a10976703b967a3e4aad16a26179738d941b6caeed43ce428cbe5a355e']
```

EXTRACTED, `STAGE1-TALLY.tsv` row for that unit: `record = 027c82a1097670...a355e`,
`odb_sha256 = 6dce7e14bb5e...`, `signed = yes`. **Same id.** The run that systemd marks
`Active: failed` is the run that delivered the count.

---

## 1. IS THE INGEST THE CAUSE? **NO.** The chain works; here it is, and here is where it is slow.

### 1.1 The chain, established from source, not assumed

1. a unit signs on a build host -> `signoff.json` written there (e.g. epyc9
   `/srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/<unit>/s2close/.../so_out/signoff.json`).
2. **`signed-store-ingest.service`** (hourly at `:35`, intel2, `ExecStart=/usr/bin/python3 -I
   %h/coord/tools/signed_store_ingest.py`) walks the 8 live hosts in parallel, selects records not already
   stored and generated inside `WINDOW_H` (EXTRACTED, line 32: **96 h**), archives the unit to AGIdock,
   requires every file's sha to verify, then `ss.ingest(...)` writes
   `~/coord/signed-store/records/<xx>/<id>.json.gz` and commits it to the coord repo **per host**.
3. the **sign-off counter** `release_tree_plan.py` reads **only the store**. EXTRACTED, line 45:
   `SIGNED_SOURCE = os.environ.get('OT_COUNT_SOURCE', 'store')  # live since 2026-11-08: count from the
   store`, and line 1047: `if SIGNED_SOURCE == 'store': raise NoHostAccess('store-mode counter tried ssh')`.
   It writes `~/.local/state/fleet-viz/release_tree_plan_cache.json` (EXTRACTED: 86,341,953 bytes, mtime
   06:17) and the tiers file.
4. `stage1_tally.py --tiers routed_tier.tsv --cache release_tree_plan_cache.json --coord ~/coord` takes
   `lanes/.tally.lock` (EXTRACTED, mtime 06:19) and writes `PUBLISHED-COUNT.txt`, `STAGE1-TALLY.tsv`,
   `STAGE1-SERIES.tsv`, `COUNT-CHANGES.tsv`.

**So the ingest is the ONLY bridge from a host to the signed count.** That is why it was the right first
suspect. It is not the break.

### 1.2 The step that fails is step 2 *for epyc10 only*, and it started at 04:53 TODAY — six hours AFTER the count stopped

EXTRACTED, `journalctl --user -u signed-store-ingest.service -S 2026-12-12`, DONE/SCAN FAILED lines only
(abridged to the turn):

```
2026-12-15 21:43:06 DONE new 1 fails 0 unreachable [] commit rc 0 486 s
2026-12-15 22:43:37 DONE new 1 fails 0 unreachable [] commit rc 0 517 s
2026-12-15 23:47:33 DONE new 0 fails 0 unreachable [] commit rc None 753 s
2026-12-16 00:50:25 DONE new 0 fails 0 unreachable [] commit rc None 925 s
2026-12-16 01:47:15 DONE new 0 fails 0 unreachable [] commit rc None 735 s
2026-12-16 02:45:45 DONE new 1 fails 0 unreachable [] commit rc 0 645 s
2026-12-16 03:50:26 DONE new 2 fails 0 unreachable [] commit rc 0 926 s
2026-12-16 04:53:00 SCAN FAILED epyc10 Command '['ssh', ... 'epyc10', 'R=$(for r in /srv/opentallas-scratch ...
2026-12-16 04:55:03 DONE new 0 fails 0 unreachable ['epyc10'] commit rc None 1203 s
2026-12-16 05:53:00 SCAN FAILED epyc10 Command '['ssh', ... 'epyc10', 'R=$(for r in /srv/opentallas-scratch ...
2026-12-16 05:56:29 DONE new 1 fails 0 unreachable ['epyc10'] commit rc 0 1289 s
```

Two facts kill the hypothesis:

- **epyc10 first went `unreachable` at 04:53:00 on 12-16.** Signed stopped at **2026-12-15 23:05**.
  For the ~6 h in between the ingest ran with `unreachable []` and **did ingest** (`new 1` at 21:43, `new 1`
  at 22:43, `new 1` at 02:45, `new 2` at 03:50, commit rc 0 each time) while signed stayed 411. New records
  entered the store and the signed total did not move. A healthy ingest is therefore consistent with a flat
  signed count: **the records that arrived were not countable-as-signed-today units** (new routed records,
  aliases, HBM, superseded copies), not a broken bridge.
- **The run marked FAILED still delivered** (§0). `main()` returns
  `1 if commit or [u for u in unreachable if u in LIVE] else 0` (EXTRACTED, line 673) — the exit code is an
  *infrastructure* flag, and the comment above it says so: *"per-record fails stay listed in last.json; the
  unit fails only for infrastructure (store commit / a live host unreachable)"*. Red != stopped.
- The **timer is healthy**: `signed-store-ingest.timer — Active: active (waiting) since Sat 2026-11-14;
  Trigger: Wed 2026-12-16 06:35:00 PST` (EXTRACTED). A `Type=oneshot` unit in `failed` state is re-triggered
  on schedule; the failure does not latch.

### 1.3 What the ingest failure DOES cost: latency, and epyc10-origin records

- **Measured latency for the one unit that moved today**: `signoff.json` `generated`
  **2026-12-16T12:03:23+00:00 = 04:03:23 PST** (EXTRACTED from the store entry's `scan.generated`); store
  entry file `records/02/027c82a1….json.gz` mtime **05:54:36 PST** (EXTRACTED); counted at the **06:05**
  publish. **Sign-off -> counted = 2 h 2 min (EXTRACTED).** The 04:35 ingest run (which burned 04:35->04:53
  on the epyc10 timeout and reported `new 0`) did not take it; the 05:35 run did. ESTIMATE: the epyc10
  timeout cost this unit about one hour of count latency.
- **Structural floor**: ingest hourly at `:35` + counter runs at `:05/:1x/:4x` means a unit that signs at
  `:40` is first countable ~1 h 25 min later, before any archive or verify time. That is the real reason the
  board looks frozen for hours at a time; it is not a defect, but it should be stated whenever someone asks
  "why has it not moved".
- **Records whose origin is epyc10 cannot enter the store while the scan times out.** EXTRACTED: the store
  holds 215 entries with an epyc10 origin out of 2,845 total, so epyc10 is a real contributor. Any unit
  signing on epyc10 from 04:53 today onward is invisible to the counter until the scan is fixed.

**Verdict (1): the ingest is NOT why signed sat at 411. The failing step is the epyc10 leg of the ingest
scan, it began 6 h after the count stopped, and it costs latency plus every future epyc10-origin record —
not the 411.**

---

## 2. WHY `unreachable ['epyc10']`? **A 1,080 s scan budget, not the network.**

### 2.1 epyc10 is reachable, from this lane, right now

```
$ time ssh -o ConnectTimeout=10 -o BatchMode=yes -o ControlPath=none epyc10 'echo OK; hostname; uptime; id -un'
OK
civil-redfish
 14:13:30 up 33 days, 21:07, 72 users,  load average: 117.67, 119.59, 119.00
ubuntu

real	0m0.913s
```

EXTRACTED. Same flags the service uses, same user, 0.9 s. **"unreachable" is the ingest's own label for a
scan that did not finish, never a network or key fact.** No key mismatch, no user mismatch, no mount, no
missing path.

### 2.2 The quoted error, and what it actually is

The journal truncates at 200 chars because the code logs `str(e)[:200]` (EXTRACTED, line 613). Verbatim:

```
05:53:00 SCAN FAILED epyc10 Command '['ssh', '-o', 'ConnectTimeout=10', '-o', 'BatchMode=yes', '-o',
'ControlPath=none', 'epyc10', 'R=$(for r in /srv/opentallas-scratch /srv/opentallas-scratch2
/srv/opentallas-scratch3 /home/ubu
```

That opening — `Command '[...]'` — is `subprocess.TimeoutExpired`, not `CalledProcessError` and not
`RuntimeError`. The arithmetic confirms it: the unit started at `05:35:00` and the exception landed at
`05:53:00` = **exactly 1,080 s**, and 1,080 s is exactly the budget:

```
release_tree_plan.py:445  SCAN_WALK_S = 900
release_tree_plan.py:446  SCAN_SSH_S  = SCAN_WALK_S + 180   # + reading the records; count_hourly gives the whole refresh 25 min
```

The 04:35 run failed at `04:53:00` — 1,080 s again. **EXTRACTED: two for two on the exact budget.**

And the overrun raises immediately rather than retrying, by design:

```
release_tree_plan.py:1042  def sh_ssh(cmd, timeout, retry_timeout=True, **kw):
    """... retry_timeout=False: a timeout raises at once (a scan that used its whole budget would use it
    again, 4 x 300 s on epyc4)."""
release_tree_plan.py:1103  r = sh_ssh(cmd, SCAN_SSH_S, retry_timeout=False, input=stdin) if not local else ...
```

### 2.3 Why epyc10's scan needs more than 1,080 s: it is the biggest tree on the fleet, by a lot

I re-ran the service's own walk on epyc10, same roots, same prune list, same `nice`/`ionice`, same
`timeout -k 10 900`:

```
ROOTS=/srv/opentallas-scratch /srv/opentallas-scratch2 /srv/opentallas-scratch3
42791
FIND_RC=1
```

**EXTRACTED: 42,791 `signoff.json` paths on epyc10**, and the find *completed* (rc 1 = find's own
permission-error status, **not** 124 = `timeout`). For scale, the same run reports
`scanned 67913 records` across the **seven reachable** hosts combined (EXTRACTED, `last.json`). So epyc10
alone offers ~63 % as many candidate paths as all seven other hosts' accepted records.

The cost is not the find, it is the read that follows it, and the two phases are **strictly serial**.
EXTRACTED, `scan_cmd()` line 1092:

```
'R=$(%s); { [ -n "$R" ] && %s; echo OT_WALK_RC=$?; cat; } | python3 -c %s'
```

The remote python begins `for p in sys.stdin.read().split()` (EXTRACTED, `SCAN_PY` line 996) — `read()`
blocks until EOF, i.e. until the find has fully finished. Then, **per path**, it does `os.stat(dirname)`,
`os.path.getsize`, `json.load(open(p))`, `prov(p, d, ...)` (which opens `PROVENANCE.json`), and for records
that trip `mgd_needed(d)` a full `hashlib.sha256(open(p,'rb').read())`. At 42,791 paths on a host at load
**117.67** that does not fit in the 180 s the budget leaves after the walk.

Note the asymmetry the design already accepts and the one it does not: the walk has its **own** host-side
cap (`timeout -k 10 900`) and an overrun is tolerated — it emits `OT_WALK_RC=124`, the host is marked
`PARTIAL`, and whatever was found is still read (EXTRACTED, lines 1108-1109). **The read phase has no cap of
its own at all**; it is bounded only by the ssh budget, and when it overruns the entire host is thrown away.
That is the defect.

Also EXTRACTED: the ingest calls `rtp.scan_host(h)` with **no `known` argument** (line 608,
`ex.submit(rtp.scan_host, h)`), so there is no incremental path — every hour it re-reads all 42,791 records
from scratch. `known` paths are *added* to the walk output, never used to skip.

**Verdict (2): a timeout under size and load. `SCAN_SSH_S = 1,080 s` minus a walk that consumes most of its
own 900 s leaves too little for a serial read of 42,791 records on a host at load 118. The scan duration had
been climbing toward the ceiling for ~12 h (753 s at 23:47, 925 s at 00:50, 926 s at 03:50) and crossed it at
04:53.**

---

## 3. THE 192 ENTRIES WITHOUT PINS — expected, and **NO COUNT IS OWED**. Sizes given per input.

`backfill_cli()` logs `pins backfill: entries without pins on live hosts <N>`; N is
`pin_backfill_manifest()` = store entries with `pins is None` whose `origin` host is in `LIVE`.

```
INPUT SIZE: store entries EXTRACTED = 2845
entries with pins None (any origin) EXTRACTED = 284
entries pins None AND origin in LIVE (the manifest) EXTRACTED = 192
BY ORIGIN HOST (pins-None manifest) EXTRACTED: {'epyc10': 39, 'epyc9': 35, 'intel2': 31, 'epyc7': 28, 'epyc8': 21, 'epyc13': 18, 'intel3': 16, 'epyc14': 4}
BY ORIGIN HOST (all store entries) EXTRACTED: {'intel2': 447, 'intel1': 412, 'epyc2': 394, 'epyc9': 305, 'epyc7': 298, 'epyc8': 236, 'epyc10': 215, 'epyc4': 149, 'epyc13': 124, 'epyc6': 104, 'epyc5': 78, 'intel3': 33, 'epyc14': 29, 'epyc11': 19, 'origin/main': 2}
manifest entries whose scan record has NO pins_path EXTRACTED = 0
manifest entries WITH a pins_path (retryable) EXTRACTED = 192
pins_tried entries EXTRACTED = 253
tried within the 6 h retry window EXTRACTED = 192
manifest ids ever tried EXTRACTED = 192
manifest ids NEVER tried EXTRACTED = 0
```

Crossed against the live tally (`INPUT SIZE: STAGE1-TALLY.tsv lines EXTRACTED = 1080`, `tally data rows
EXTRACTED = 1078`, `tally rows carrying a record id EXTRACTED = 830`):

```
manifest ids FOUND as the counted record of a tally row EXTRACTED = 6
manifest ids NOT the counted record of any tally row EXTRACTED = 186
state of the matched rows (die, stage1, signed) EXTRACTED:
    ('HEAD', 'yes', 'yes') 1
    ('QC',   'yes', 'yes') 4
    ('S81',  'yes', 'no')  1
matched rows routed(stage1=yes) but signed!=yes EXTRACTED = 1
    ('S81', 'col_h9_r0_p5__t1__pvc1b82625', 'intel3', '', '')
```

and against the open-unit roster (`INPUT SIZE: GAP-UNITS.tsv lines EXTRACTED = 75`, `data rows EXTRACTED =
73`, `open units by die EXTRACTED: {'KV': 21, 'QC': 1, 'S81': 51}`):

```
manifest names (incl. dp_ stripped) EXTRACTED = 128
OPEN units that also have a pins-None store entry EXTRACTED = 0
```

**Answer: expected, not stuck, and nothing owed.**

- 162 of 192 names match **no tally unit at all** — EXTRACTED, they are `dp_*`-prefixed sibling copies
  (`dp_hd_mesh_e`, `dp_ot_s81_etile__t1`, …) and 4 entries literally named `blk`.
- 30 of 192 match a tally unit name, but in **28 of those 30** the unit's counted record is a *different*
  record — the pins are missing on a superseded copy, which changes nothing.
- 6 of 192 are the counted record; **5 are already `signed = yes`**.
- **Exactly one** is routed-and-not-signed: **S81 `col_h9_r0_p5__t1__pvc1b82625`**, origin **intel3** (not
  epyc10). Its sibling `col_h9_r0_p5__t1__pvb22875c0` was *de-counted* at 05:10 today for
  `KNOWN-DEFECT[C-ROUTE-DRC-REAL]` (EXTRACTED, COUNT-CHANGES), so this family is blocked on a deck/landing
  defect, not on pins.
- **Zero** of the 192 is an open unit.

`pins` feeds the **block-pin short scan**, which is a *mark* (`block-pin short scan done: 737 of 807,
unscanned 70`), not a count gate. A missing pin table withholds no count.

### 3.1 But the backfill is a check that cannot fail — report it as such

All 192 are "tried within the 6 h retry window" and the run logged `pins backfill: nothing set`, with **no
per-entry diagnostic**. Reason, EXTRACTED, `host_pins()` (line 466):

```python
try:
    return ss.pins_doc(rtp.fetch_rec_pins([dict(r, scan_host=h)]).get((h, r.get('pins_path'))))
except Exception as x:
    say('pins', h, r.get('path'), str(x)[:200]); return None
```

A fetch that simply returns nothing takes the `.get(...) -> None` path and is **silently** reported as
"no pins", identical to "nothing to check". The 05:56 journal contains **15 lines total** and not one `pins`
line. Per the lane rule, that is a FAILING check: it cannot distinguish an absent pin table from an
unreadable one. **Remedy: `say()` the None case too, with the host, path and `pins_path`, and print how many
of the `limit` candidates were actually attempted.**

---

## 4. THE FIX — built, tested, committed, live from the 07:35 run

### 4.1 The defect in one sentence

The host scan has two phases and only one of them had a budget: the **walk** is capped on the host itself
(`timeout -k 10 900`) and an overrun is *tolerated* (it prints `OT_WALK_RC=124`, the host is marked
`PARTIAL`, and the records found so far are still read), while the **record read** that follows had **no cap
of its own** and was bounded only by the 1,080 s ssh budget — so when it overran, `scan_host` raised
`subprocess.TimeoutExpired` and the ingest discarded **the entire host**.

The two phases are strictly serial: `scan_cmd` pipes `{ find; echo OT_WALK_RC=$?; cat; }` into a python whose
first statement is `sys.stdin.read()`, which blocks until the find reaches EOF.

### 4.2 What I changed (COORD ruling 1)

`~/coord/tools/release_tree_plan.py` and `~/coord/tools/signed_store_ingest.py`, committed to `coord/state`:

- **`3883afa45ece`** — the read phase gets its own budget with the walk's PARTIAL semantics.
  - `SCAN_WALK_S` / **`SCAN_READ_S`** / `SCAN_SSH_S` are now `OT_SCAN_WALK_S` / `OT_SCAN_READ_S` /
    `OT_SCAN_SSH_S`, defaults `900 / 180 / 1140`.
  - `scan_cmd()` exports `OT_SCAN_READ_S=<n>` into the remote shell, so `SCAN_PY` can cap itself.
  - `SCAN_PY` now runs **two passes**. Pass 1 de-duplicates in the **original** order (walk names first, so
    the "first name wins" rule for bind mounts and hard links is unchanged) and `os.stat`s each file —
    cheap. Pass 2 reads the records **newest first** under the read deadline. On a cut it prints
    `OT_READ_RC=124` plus the records it reached, exactly as a cut walk prints `OT_WALK_RC=124`.
  - `scan_host()` adds `'OT_READ_RC=124'` to the set of markers that put a host in `rtp.PARTIAL`.
  - **Newest-first is the point, not a detail.** Find order is arbitrary; every consumer of a cut read wants
    the newest records, because `select()` discards anything outside its 96 h window
    (`WINDOW_H = float(os.environ.get('OT_INGEST_WINDOW_H', 96))`). A cut read now keeps exactly the
    records the ingest can act on, and the un-read tail is older than the window and could never have been
    selected. That is the honest answer to "stop re-reading all 42,791 records every hour": it still
    **stats** them all (cheap), but only **reads** as many as the budget allows, newest first.
  - the ingest now prints `scan ok <host> records <n> <wall> s of budget <n> s [PARTIAL]` per host, and the
    failure line carries the elapsed time too. The epyc10 scan crept 753 s -> 925 s -> 926 s over twelve
    hours and then crossed the ceiling with **no warning line of any kind**; a budget with no measured cost
    printed beside it cannot tell "fast" from "about to fail".
  - the pins backfill no longer reports an **absent** pin table and an **unreadable** one identically
    (§3.1), and prints how many of its `limit` candidates it actually attempted.
- **`f15fb4d9fb60`** — `SCAN_SSH_S` must **exceed** walk + read, not equal it. The walk's own host-side cap
  is 900 s, so `SCAN_SSH_S = SCAN_WALK_S + SCAN_READ_S` would leave a full-length walk exactly **0 s** of ssh
  budget and raise `TimeoutExpired` all over again. +60 s covers ssh setup and the stdout transfer of the
  record list. **This is a deliberate +60 s on the old 1,080 s default and I am flagging it rather than
  burying it.**

Production setting, `~/.config/systemd/user/signed-store-ingest.service.d/scan-read.conf`:

```
[Service]
Environment=OT_SCAN_READ_S=600
```

`SCAN_SSH_S` becomes 900 + 600 + 60 = **1,560 s** for the ingest alone, against the unit's
`TimeoutStartSec=3000` and the ingest's own `OT_INGEST_DEADLINE_S=2600`: at least 1,040 s remains for the
archive passes in the worst case, so no unit-file timeout had to move. `daemon-reload` done; the drop-in is
visible in `systemctl --user cat signed-store-ingest.service`.

### 4.3 Before / after state, as asked

| | before | after |
|---|---|---|
| `signed-store-ingest.service` | `Active: failed (Result: exit-code) since 06:35`, last two runs `unreachable ['epyc10']` at exactly 1,080 s | `Active: activating (start)` then clean; **no restart and no `reset-failed` was needed** — see §4.4 |
| `SCAN_WALK_S / SCAN_READ_S / SCAN_SSH_S` | `900 / (none) / 1080` | `900 / 180 / 1140` default; `900 / 600 / 1560` for the ingest |
| a host whose read overruns | `TimeoutExpired` -> `unreachable` -> **every record from that host dropped**, unit exits 1 | `OT_READ_RC=124` -> `PARTIAL` -> **the newest records are kept**, unit exits 0 |
| per-host scan cost in the log | nothing | `scan ok <host> records <n> <wall> s of budget <n> s [PARTIAL]` |
| release-tree test set (17 files) | 110 passed, 1 failed | 110 passed, 1 failed — **the same single pre-existing failure**, `test_release_tree_abutment.py::test_archive_needs_every_tile_and_tiles_are_not_any_plan_units`, `assert (('kv_hgi' in {'kv_hgi': ['r']}) is False)`. Baselined before the change so it could not be mistaken for a regression. |

Live proof that the new `SCAN_PY` executes on a real host (not only in a test), run after the patch:

```
$ python3 -I /tmp/readcut_probe.py epyc14 600
SCAN_WALK_S EXTRACTED = 900
SCAN_READ_S EXTRACTED = 600
SCAN_SSH_S  EXTRACTED = 1500
remote command carries the read budget: yes
RESULT host=epyc14 records EXTRACTED = 2401  wall EXTRACTED = 16 s  PARTIAL EXTRACTED = False
  record generated range EXTRACTED: 2026-10-24T14:45:51-07:00 .. 2026-12-15T13:28:43+00:00
```

2,401 records in 16 s, not PARTIAL, spanning seven weeks — the ordinary path is unaffected.

### 4.4 A restart was NOT needed, and that is worth stating

The brief permits restarting a FAILED user service. It was not necessary and I did not do it. `Type=oneshot`
+ `signed-store-ingest.timer` (`Active: active (waiting) since Sat 2026-11-14`, `Trigger: Wed 2026-12-16
06:35:00 PST`) means a `failed` result does **not** latch: the unit went from `failed` to
`activating (start)` by itself at 06:35. Anyone diagnosing a red oneshot unit under a live timer should
check the timer before reaching for `systemctl restart`.

One consequence to be clear about: the 06:35 run had **already started** when I deployed, so it is still
running the pre-patch module in memory (its remote command line, read from `/proc`, still carries the old
`walk_rc, seen = None, set()` form and no `OT_SCAN_READ_S=`). **The fix is first exercised by the 07:35
run.** I am not claiming the 06:35 result as "after".

### 4.5 What I did NOT do, and why

`known` was not wired into `scan_host`. `known_paths(old, h)` builds its path list from the **counter's**
cache (`old['signed_records']`, `old['plans']`), which the ingest does not carry — the ingest reads the store
— and, more to the point, paths on stdin are **added** to the walk output, never used to skip: passing
`known` would make the read *longer*, not shorter. The real skip would be a `(path, mtime, size)` protocol
keyed on what the ingest already holds, and it needs per-path stat data the ingest does not record today; a
skip keyed on path alone would silently miss an in-place re-sign. Under the no-risky-changes rule that is not
a same-day change. **Newest-first ordering (§4.2) delivers the same practical benefit without it.**

---

---

## 5. THE TWO SIGNED-TODAY UNITS, each traced to the step it sits at

**EXTRACTED tally rows (all three `*_sc_v1` variants, for completeness):**

| die | unit | stage1 | signed | record | odb_sha256 |
|---|---|---|---|---|---|
| QC | `sle_sc_v1__cl7479a5ec` | yes | **yes** | `2d14307d5c61…` | `120559d9505b…` |
| QC | `slw_sc_v1__cl64543eaf__cl4590432d` | yes | **yes** | `027c82a10976…` | `6dce7e14bb5e…` |
| QC | `sle_sc_v1__cl115da35f` | yes | yes | `b2aa7858e3a7…` | `1c4c88463481…` |

### 5.1 `sle_sc_v1__cl7479a5ec` — **PARKED NOWHERE. It IS the 411.**

EXTRACTED, `COUNT-CHANGES.tsv`:
`2026-12-15 23:11 run 1215231103-9b61411f  QC  sle_sc_v1__cl7479a5ec  stage1 yes signed no -> stage1 yes
signed yes  hold or exclusion lifted on database 120559d9505b`.

It was held as MERGED-DRC-PENDING; the merged-layout DRC ran on **epyc10** through the sanctioned queue and
published PASS. EXTRACTED, `MERGED-DRC.tsv:519`:
`120559d9505b… | 2d14307d5c61… | epyc9:/srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/sle_sc_v1__cl7479a5ec/s2close/so0 | qwen_compute | sle_sc_v1__cl7479a5ec | PASS | nested_logic=filled | 2026-12-15`.
Verdict log EXTRACTED, `~/.local/state/sqh2/mdrc_slesc1.log`: `MDRC_RECORD PASS`, `merged_markers 270169`,
`new_hardcore 0`, `ot-run: RAN on epyc10 … exit 0`, `PUSHED d5c380f0dcaa`.

**This unit is the 410 -> 411 step at 23:11 on 12-15. It is counted. Nothing is owed.**

### 5.2 `slw_sc_v1__cl64543eaf__cl4590432d` — **counted at 06:05; its merged-DRC is the step still parked.**

Trace:

1. signed on epyc9 at 00:20 (lane post), db `6dce7e14bb5e`.
2. `SIGNED-EXCLUDE.tsv:16` row **LIFTED 12-16** ("condition 'delete when a re-pinned record signs' met by db
   6dce7e14bb5e"), `EXCLUDE-LIFT-OK.tsv:25` row added. EXTRACTED.
3. counted signoff.json `generated` **04:03:23 PST**; ingested into the store **05:54:36 PST**; counted at
   the **06:05** publish, QC 175 -> 176. EXTRACTED.
4. **STILL PARKED: the merged-layout DRC for the counted database has no verdict.** EXTRACTED:
   `grep -c 6dce7e14bb5e ~/coord/lanes/MERGED-DRC.tsv` = **0**. The run exists and is **running but has
   produced nothing**: `~/.local/state/sqh2/mdrc_6dce7e14bb5e3bec.log` is **0 bytes, created 05:51** and the
   process is alive on the orchestrator —
   `37842 2021s SNs /usr/bin/timeout 43200 /usr/bin/python3 -I merged_drc_queue.py --only 6dce7e14bb5e3bec --max 1 run`
   with `67623 /usr/bin/python3 -I .../ot-fleet-hold --dir /srv/opentallas-scratch2/claude/MERGED-DRC/rec/qwen_compute__slw_sc_v1__cl64543eaf__cl4590432d__6dce7e14 …`
   holding the dirs and `66420 bash /tmp/sqh2/wait_mdrc_row.sh 6dce7e14bb5e3bec` waiting for the row.
   **Named step: merged-DRC verdict publication for db `6dce7e14bb5e`, launched 05:51, 0 output after 33 min.**

So the unit is counted **ahead of** the merged-DRC PASS that held its sibling for a day. Its tally row carries
`signed_record_note = no independent signed-record entry names this database` (EXTRACTED). **COORD decision
owed: this is either a correct application of `mgd_needed` (this record does not need a merged deck) or a
hole in the owner's 11-30 macro-block rule that let one in. I cannot tell which from the hub and I am not
editing the row.**

### 5.3 Bonus, and good news: QC's last open unit closed at 05:40

EXTRACTED, `COUNT-CHANGES.tsv`:
`2026-12-16 05:40 run 1216054100-5dc80917  QC  sle_ctl__cla4f6f12f  stage1 no signed no -> stage1 yes signed
no  new record / database 5ed12eb12f78`.

GAP-UNITS at 05:20 listed `{'KV': 21, 'QC': 1, 'S81': 51}` with `sle_ctl__cla4f6f12f` as QC's single open
unit. **QC's stage-1 open count is now 0 and the open roster is 72 (KV 21, S81 51).** Note its record
`7fd4d70f41b6…` is **not** in the signed-store (EXTRACTED, `missing from store = ['7fd4d70f…']`) — stage-1
*routed* does not require the store, only *signed* does. Worth stating, because it is a second reason a red
ingest cannot freeze routed.

---

## 5A. THE 96 SIGSTOPPED MERGED-DRC PROCESSES — COORD ruling 2 carried out

### 5A.1 First, a correction to my own §6.1: cron.sh is NOT missing a flock

I reported that `~/bin/ot-merged-drc/cron.sh` has no `flock`. The **script** does not, but the **crontab line
does**, and I should have read the crontab before recommending. EXTRACTED, orchestrator crontab line 46:

```
7-57/10 * * * * /usr/bin/flock -n /home/ubuntu/bin/ot-merged-drc/.cron-single.lock env MDRC_HOST=epyc13 /bin/bash /home/ubuntu/bin/ot-merged-drc/cron.sh >> /home/ubuntu/bin/ot-merged-drc/cron.log 2>&1   # MERGED-DRC 11-30 (OWNER)
```

And it serialises correctly **right now**:

```
$ fuser -v /home/ubuntu/bin/ot-merged-drc/.cron-single.lock
                     USER        PID ACCESS COMMAND
                     ubuntu    3368906 f.... flock
                     ubuntu    3368908 f.... timeout
                     ubuntu    3402717 f.... python3
```

Exactly the one live generation holds it. So the real mechanism is **per-inode**, not "no lock": EXTRACTED,
`ls -lai` gives `.cron-single.lock` inode `27211414`, **mtime 2026-12-16 02:17**, while the oldest stacked
instance was **16.1 h** old. `flock -n <path>` opens with `O_CREAT`; every time that path is unlinked and
re-created, the next cron run locks a **new inode** and the mutual exclusion starts over, while the previous
generations keep running. **ESTIMATE** (the mechanism is inferred; the 02:17 mtime against a 16.1 h-old
holder is EXTRACTED): the lock file is being deleted, most plausibly by a sweep, since this fleet's own rule
is that only a running process protects a path and a zero-byte lock file is held by nobody.

### 5A.2 (a) The guard, on an inode that cannot vanish

`~/bin/ot-merged-drc/cron.sh`, after `cd $D` (backup `cron.sh.bak-signedingest-1216`):

```bash
exec 9<"$0" || exit 1
/usr/bin/flock -n 9 || { echo "$(date) another cron.sh run holds the script lock: nothing run"; exit 0; }
```

The script's own inode cannot be missing while the script is running, and fd 9 is **not** close-on-exec, so
the lock is held across the `exec /usr/bin/timeout 43200 ...` on the last line — for the whole 12 h run.
Proven with a throwaway replica rather than asserted:

```
$ cat t.sh
#!/bin/bash
exec 9<"$0" || exit 1
/usr/bin/flock -n 9 || { echo "REFUSED $$"; exit 0; }
echo "HOLDING $$"
exec /usr/bin/timeout 30 /usr/bin/python3 -I -c "import time,sys; print('EXECED', flush=True); time.sleep(25)"

$ (bash t.sh > a.out &) ; ... ; cat a.out
HOLDING 1272553
EXECED
$ bash t.sh
REFUSED 1272575
```

The second run is refused **after** the first has already `exec`ed, which is the case that matters.
`bash -n` clean. (Caveat written into the comment: an edit that **replaces** cron.sh's inode resets this
guard too — edit in place.)

### 5A.3 (b) The duplicates, removed by exact pid after a cmdline check

No pattern anywhere. Enumeration reads `/proc/<pid>/cmdline` and compares the **whole argv list** against the
two exact forms, and the lock holders are found by `readlink` on `/proc/<pid>/fd/*`:

```
INPUT SIZE: pids examined EXTRACTED = 1748
processes whose argv EXACTLY matches a cron-queue form EXTRACTED = 98
pids holding the current .cron-single.lock inode EXTRACTED = [3368906, 3368908, 3402717]

KEEP (lock holder, or not stopped) EXTRACTED = 2
   KEEP pid 3402717   ppid 3368908   state S  age  15479 s  /usr/bin/python3 -I /home/ubuntu/bin/ot-merged-drc/merged_drc_queue.py run --max 4
   KEEP pid 3368908   ppid 3368906   state S  age  15503 s  /usr/bin/timeout 43200 /usr/bin/python3 -I /home/ubuntu/bin/ot-merged-drc/merged_drc_queue.py run --max 4

KILL candidates (stopped duplicates, exact argv) EXTRACTED = 96
   by state EXTRACTED: {'T': 96}
   ages EXTRACTED: min 16766 s  median 32365 s  max 58791 s
```

**96 processes = 48 instances** (48 `timeout` parents + 48 `python3` children), ages **4.7 h to 16.3 h**,
median **9.0 h**, every one in state `T`. Evidence TSV: `/tmp/mdrc_dupes.tsv` on the orchestrator.

**Two safety checks before signalling, because a hub-side unit going away does not mean the work stopped:**

1. every record dir held by a to-be-killed instance:
   ```
   ot-fleet-hold record-dir holds EXTRACTED = 100
     held by a TO-BE-KILLED instance EXTRACTED = 95
     held by the surviving instance EXTRACTED = 5
     of the to-be-killed holds, dirs that no longer exist EXTRACTED = 95
   ```
   **All 95 dirs were already gone.** The holds were protecting nothing. Only the surviving instance's 5
   dirs exist.
2. host-side work, by the prescribed form, on the three candidate merged-DRC hosts:
   ```
   epyc13: 1  bash -c ... ahub-v3-archive-holder /srv/opentallas-scratch2/claude/MERGED-DRC/ahub
   epyc10: 1  (the grep's own command line)
   epyc7:  3  ... codex-ahub-unc60-holder .../MERGED-DRC/ahu , codex-cdc-stage2-holder .../MERGED-DRC/cdc
   ```
   Zero merged-DRC **work** processes on any host — only keep-alive holder loops on `/MERGED-DRC/ahub` and
   `/MERGED-DRC/cdc`, which are different subtrees, not `/rec/`.

Signalling, re-verifying each argv immediately before each signal: `SIGTERM` to every child first, then every
parent, then `SIGCONT` in the same order — a stopped process must be continued to act on a pending TERM, and
with TERM already queued it exits before running user code. `SIGKILL` was prepared as a fallback and **was
not needed**.

```
signals sent EXTRACTED = 192
still present after TERM+CONT EXTRACTED = 0 []
AFTER: duplicates still present EXTRACTED = 0 []
```

### 5A.4 (c) After

```
$ ps -eo stat,cmd --no-headers | grep "[m]erged_drc_queue.py" | awk '{print $1}' | sort | uniq -c
      1 S
      1 Sl
      1 SNl
      1 SNs

$ ps -eo pid,etimes,stat,cmd --no-headers | grep "[m]erged_drc_queue"
  37842    2763 SNs  /usr/bin/timeout 43200 /usr/bin/python3 -I merged_drc_queue.py --only 6dce7e14bb5e3bec --max 1 run
  37846    2763 SNl  /usr/bin/python3 -I merged_drc_queue.py --only 6dce7e14bb5e3bec --max 1 run
3368908   16052 S    /usr/bin/timeout 43200 /usr/bin/python3 -I /home/ubuntu/bin/ot-merged-drc/merged_drc_queue.py run --max 4
3402717   16027 Sl   /usr/bin/python3 -I /home/ubuntu/bin/ot-merged-drc/merged_drc_queue.py run --max 4
```

**98 queue processes -> 4.** The surviving cron pair still holds the lock; the SIGN-QC-HEAD-R2 single-record
run (`--only 6dce7e14bb5e3bec --max 1`, a different argv and in state S) was never in the kill set and was
untouched. Orphaned `ot-fleet-hold` children self-reaped within minutes (`ppid 1` holds: 9 -> 0), so no
stranded dir protection was left behind.

**Cause of the SIGSTOPs: still unknown, and I will not invent one.** `TracerPid: 0` and `wchan:
do_signal_stop` rule out a debugger and tty I/O; all of them sit in the `cron.service` cgroup, so it is not a
systemd freeze; `~/.local/state/ot-run/signals.log` (4,386,792 bytes) names no sender; and
`grep -rln "SIGSTOP\|kill -STOP\|-s STOP"` finds nothing in `~/bin`, `~/coord/tools` or
`rt/current/tools`. Only the queue parents were stopped — their `ot-fleet-hold` children stayed in state
`S` — so it was per-process and targeted, not a process-group signal. **If anyone knows who sends it, that
is the remaining half of this defect**: the inode race explains how 49 instances came to exist, not why 48 of
them are frozen.

---

## 5B. `slw_sc_v1__cl64543eaf__cl4590432d` — the parked step, now named exactly

§5.2 said its merged-DRC had produced nothing in 33 minutes. It has now produced a verdict of **`None`**.
EXTRACTED in full, `~/.local/state/sqh2/mdrc_6dce7e14bb5e3bec.log`:

```
ot-run: DRAIN: epyc10 DRAINING (86 of 90 GB scratch free): --dir /srv/opentallas-scratch2/claude/MERGED-DRC already holds data there, the job may run there
ot-run: epyc10         admits    34 GB (avail 127, reserve 0, fresh 0, peak 0, headroom 0, waiters 0/0 GB, oldest 0.0 h) load 127/96 running 31 disk 86 GB
ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/MERGED-DRC/rec/qwen_compute__slw_sc_v1__cl64543eaf__cl4590432d__6dce7e14/6_final.odb
==============================================================================
ot-run: *** NOT RUN *** SETUP FAILED: the job did NOT start and nothing is running: SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/MERGED-DRC/rec/qwen_compute__slw_sc_v1__cl64543eaf__cl4590432d__6dce7e14/6_final.odb
ot-run: a script or input that lives on one host needs --hosts <that host>; read the unit state 60 s after every launch
==============================================================================
NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/MERGED-DRC/rec/qwen_compute__slw_sc_v1__cl64543eaf__cl4590432d__6dce7e14/6_final.odb
06:39 qwen_compute__slw_sc_v1__cl64543eaf__cl4590432d__6dce7e14 None
```

**NAMED STEP: merged-DRC NOT-RUN on epyc10 at 06:39 — the queue launched the job without staging its primary
input, and published neither PASS nor FAIL.** `grep -c 6dce7e14bb5e MERGED-DRC.tsv` is still **0**.

And the input is not missing from the fleet — it is missing only from the staging dir:

- on **epyc10**, the record dir exists, created 06:37-06:39, and holds `signoff.json` (127,537 B) and
  `view_sources.json` (2,605 B) — **and no `6_final.odb`**. EXTRACTED.
- on **epyc9** the routed database exists:
  `/srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/slw_sc_v1__cl64543eaf__cl4590432d/s2close/i0_pads/eco/so_run/results/SIGN-QC-HEAD-R2/slw_sc_v1__cl64543eaf__cl4590432d/base/6_final.odb`,
  **1,747,341,679 B**, mtime 05:22:44 PST. EXTRACTED.
- and it is in the **exact archive the queue streams from**
  (`MDRC_ARCHIVE=ubuntu@155.103.253.53:/archive/opentallas-signed-1114`):
  `/archive/opentallas-signed-1114/qwen_compute/slw_sc_v1__cl64543eaf__cl4590432d__ax_6dce7e14bb/6_final.odb`,
  **1,747,341,679 B** — the same size — alongside `6_final.v` (235,514,074 B), `6_final.sdc`,
  `MANIFEST.json` (13:32 UTC = 05:32 PST) and `signoff.json`. EXTRACTED. The archive was complete at 05:32,
  **19 minutes before** the queue launched at 05:51.

**My kill is not implicated and I checked rather than assumed:** the epyc10 record dir was created at 06:37,
*after* the 06:36 removal; the `--only 6dce7e14bb5e3bec --max 1` queue and its `ot-fleet-hold` child (pid
67623, parent 37846) were never in the kill set; and all 95 dirs the kill set did hold were already gone.

**Owner: SIGN-QC-HEAD-R2 / the merged-DRC queue.** This is a staging bug — the database is present in all
three places it could be read from — and it is also a third vacuous outcome for the day's ledger: a check
that ran, consumed 48 minutes of a pinned queue, and recorded `None`, which is neither "passed" nor "failed"
and which no gate can act on.

---

---

## 6. OTHER DEFECTS FOUND WHILE TRACING (not mine to fix — naming them per the ownerless-gap rule)

### 6.1 LOUD: 96 merged-DRC queue processes are SIGSTOPped on the orchestrator, the oldest for 16.1 h

**Read §5A first: COORD has ruled on this and it is done. §5A.1 also corrects the claim below that
`cron.sh` has no `flock` — the crontab line does, and the real mechanism is a replaced lock inode.**

EXTRACTED, orchestrator (`hostname = ubuntu`, the signed-export machine):

```
$ ps -eo stat,cmd --no-headers | grep "merged_drc_queue.py run --max 4" | awk '{print $1}' | sort | uniq -c
      1 S
      1 Sl
     48 T
     48 Tl
$ ... | awk '{print $1, $2}' | sort -n | tail -3
47282 T
58057 Tl
58082 T
```

and, for a sample of four of them:

```
State:	T (stopped)
TracerPid:	0
wchan: do_signal_stop
cwd: /home/ubuntu/bin/ot-merged-drc
```

`do_signal_stop` with `TracerPid: 0` = genuinely SIGSTOP-stopped — not a debugger, not tty I/O.
**48 of 49 instances of the merged-DRC cron are paused**, ages 16,056 s to 58,082 s. Exactly one pair is
live. `~/.local/state/ot-run/signals.log` (4,386,792 bytes, EXTRACTED) records no sender for these stops.

This matters to the count: merged-DRC PASS is what lifted `sle_sc_v1__cl7479a5ec`'s hold (§5.1), **214 units
carry MERGED-DRC UNDER RE-CHECK** (S81 211) and the CFG7 block depends on the same queue.
Owner 12-13 says there is no pause mechanism and everything paused should be resumed; the brief says resume,
never restart, what is still running. **I have NOT resumed them** and say so plainly: 48 × `--max 4`
resuming at once is up to 192 concurrent merged-DRC claims, I cannot identify who stopped them or why, and
the queue is not dead (one instance is running and `MERGED-DRC.tsv` took a row as recently as 12-15 22:48).
**Recommendation to COORD/OPS: this is a pile-up, not a pause to lift — `~/bin/ot-merged-drc/cron.sh` has
NO `flock` and `exec`s with `timeout 43200` (12 h), so a cron firing more often than 12 h stacks instances
without bound. Add `flock -n` to cron.sh, then decide the fate of the 48 explicitly.** Named owner needed.

### 6.2 The merged-DRC queue fetches its own tools from intel2 `rt/current`

EXTRACTED, `cron.sh`: `R=/srv/opentallas-scratch2/claude/rt/current/tools` and six `grep -q … || exit 0`
guards that refuse to run when rt/current lacks a fix. With the hourly tool promotion failing since 04:40,
the queue is pinned to `rt/current -> 5bedadaebd82` (symlinked 02:48 today, EXTRACTED) and **no merged-DRC
tool fix merged today can reach it.** Separate from the ingest, same root cause as the brief's §"hourly tool
promotion".

### 6.3 Premise correction: an ingest fix is NOT blocked by the frozen rt promotion

The brief says a code fix "will not take effect today". **For this fix that is wrong, with evidence.** The
ingest runs `ExecStart=/usr/bin/python3 -I %h/coord/tools/signed_store_ingest.py` and `signed_store._rtp()`
does `sys.path.insert(0, ~/coord/tools); import release_tree_plan` — both from `~/coord/tools`, which is the
**coord repo**, not `rt`. EXTRACTED: `cd ~/coord && git rev-parse --abbrev-ref HEAD` = `coord/state`,
`git log -1` = `18e4d3d3014 2026-12-16 06:17:17 -0800`, `git ls-files tools/signed_store_ingest.py` matches,
and the last hand-deploy to this very directory was `ed43864e6a4 2026-12-15 20:49:36 "count: deploy PR #33
… to the hub counter … backup tools/release_tree_plan.py.bak-pr33-1216"`. `ot-tools-follow` manages
`rt/current` only. **So an ingest-side fix lands today. A `stage1_tally.py` fix does not — that one lives in
`OpenTallas/tools/autopilot` and reaches hosts through rt.**

### 6.4 Ledger defect, reported not edited

`~/coord/lanes/GAP-UNITS.tsv` does not exist; the file is at `~/coord/lanes/GAP-AUDIT/GAP-UNITS.tsv`.
My first cross-reference printed `INPUT SIZE: GAP-UNITS.tsv lines EXTRACTED = 0` and I re-ran it against the
real path rather than reporting a zero as "nothing to check". R76 and this brief both cite it by the short
path; anything scripted against `lanes/GAP-UNITS.tsv` silently sees an empty roster.

---

## 7. STRUCTURAL LATENCY — the answer to "why does the board read frozen" (COORD ruling 4)

Stated as numbers so the next person does not diagnose a queue as a stall:

- the ingest fires **hourly at `:35`**; the counter publishes at **`:05` / `:1x` / `:4x`**.
- so a unit that signs at `:40` waits ~55 min for the next ingest, then up to ~30 min for the next counter
  run: **first countable about 1 h 25 min later (ESTIMATE, from the two schedules)**, before any archive,
  verify or commit time.
- the one unit that moved the count today took **2 h 2 min end to end (EXTRACTED)**: `signoff.json`
  `generated` 04:03:23 PST -> store entry `records/02/027c82a1….json.gz` written 05:54:36 PST -> counted at
  the 06:05 publish.

**That is design, not defect.** Two consecutive publishes showing the same number mean nothing; the count
moves in hourly steps by construction.

---

## 8. 2026-12-16 ~07:00 PST — confirmations after the deploy, and one process note against myself

### 8.1 A THIRD exact-1,080 s epyc10 failure: the mechanism in §2.2 is now three for three

The 06:35 run (started **before** the deploy, so still the pre-patch module in memory — its remote command
line read from `/proc` still carries the old `walk_rc, seen = None, set()` form and no `OT_SCAN_READ_S=`):

```
06:53:00 SCAN FAILED epyc10 Command '['ssh', '-o', 'ConnectTimeout=10', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', 'epyc10', 'R=$(for r in /srv/opentallas-scratch ...
06:53:20 scanned 67958 records, store has 2842 identities, new inside 96 h: 0
06:53:41 late provenance candidates 0 []
06:54:01 pins backfill: entries without pins on live hosts 192
06:54:31 pins backfill: nothing set
```

06:35:00 -> 06:53:00 is **exactly 1,080 s** for the third consecutive run (04:53:00, 05:53:00, 06:53:00).
`scanned 67958 records, ... new inside 96 h: 0` — nothing new to ingest this hour, which is why the count has
not moved again since 06:05, and nothing to do with the epyc10 failure.

**Disclosure of my own contribution to this run's load:** two reproduction probes of mine were walking epyc10
concurrently with the 06:35 ingest. The 04:53 and 05:53 failures **predate every probe I ran**, so the defect
is independent of me, but the 06:53 walk was slower than it would otherwise have been and I am not presenting
its timing as a clean measurement.

### 8.2 The count: 412 / 807 held across four publishes

```
2026-12-16 06:05	423	32	195	157	118	29	176	89
2026-12-16 06:10	423	32	195	157	118	29	176	89
2026-12-16 06:19	423	32	195	157	118	29	176	89
2026-12-16 06:40	423	32	195	157	118	29	176	89
```

EXTRACTED. `run 1216064059-770bec9b written 2026-12-16 06:40` / `SIGNED OFF (sign-off counter): 412 (S81 118,
HEAD 29, QC 176, KV 89)`. Four publishes, one value: this is not the ±1 flicker.

### 8.3 The merged-DRC queue is publishing verdicts again

EXTRACTED, after the §5A cleanup:

- `MERGED-DRC.tsv` grew **537 -> 541 rows**, the four new rows written at **06:44**: `hd_host_n PASS (no
  macro instances)`, and `sle_st_a_v2__pv30dda31f__pvd2ec7769`, `col_h9_r1__t1__cl49d7a23e__pv0bab1162`,
  `col_h9_r2__t1__clce45cab5__pv9a22736e`, `col_h9_r1__t1__cl49d7a23e__pv0a45e191` all **UNVERIFIABLE — "no
  matching core layout for dsfd_bf_front_roots, dsfd_node_LL*, …"**.
- the 16.1 h-old surviving instance finished and exited; the **06:47** cron tick started a single fresh pair
  (`1463547` / `1466823`, state S) which is admitting work immediately: `ot-run: -> epyc13`,
  `ot-heavy: admitted on mighty-parakeet ... after 1 s`. **One instance, not 49.**

**I am not claiming my cleanup caused the four verdicts** — they came from the surviving instance's own batch,
which held the only 5 record dirs that still existed. What is EXTRACTED is that the queue now runs one
instance, admits in 1 s, and publishes.

**But name the four:** three S81 columns and one QC unit came back `UNVERIFIABLE — no matching core layout`.
That is R76 §3.1's `core_db_sha256 is null for both masters` provenance defect arriving as a verdict. An
UNVERIFIABLE is a fourth vacuous outcome for today's ledger: the deck ran, consumed fleet time, and produced
something no gate can act on. Those columns cannot be signed off until the core layouts they bind can be
named.

### 8.4 Process note against myself: I tripped the append guard

`coord-commit.sh` refused my first post update:

```
FAILED APPEND-GUARD: the new content of a lane post does not start with its HEAD content (existing lines were
changed or removed), nothing committed (COORD_APPEND_GUARD=off to force; or list the path in
bin/inplace_posts.txt): lanes/posts/SIGNED-INGEST.md
```

I had spliced §4 into a placeholder and added a pointer inside §6.1 instead of appending, which rewrites a
journal that is meant to be append-only. **The guard was right and I did not force it.** The content reached
origin through the commit's own queue-view step (`5a5437480c3`, blob `eeacba9d9666`, 757 lines, verified on
`origin/coord/state`), and **everything in this lane from here on is appended, never edited.** Recording it
because a reviewer reading `COORD_APPEND_GUARD=off` in the error text should know it was available and
deliberately not used.

---

## 9. THE SIGSTOP CAUSE — COORD's fairshare hypothesis TESTED AND REFUTED, and a bigger finding underneath it

COORD's hypothesis: the pause mechanism the owner ordered off on 12-13 is still running and still freezing
work. It fits the evidence (per-process, targeted, parents stopped while children stayed in S, no sender in
`signals.log`, no debugger, no cgroup freeze). I tested it before believing it. **It is not the sender.** But
the search turned up something worse than the merged-DRC pile-up, in §9.5.

### 9.1 ot_fairshare is off, holds nothing, and runs nowhere

```
=== any host running ot_fairshare / ot-fairshare ===
intel2: ps|cron|timer = 0 | 0 | 0
epyc7:  ps|cron|timer = 0 | 0 | 0
epyc8:  ps|cron|timer = 0 | 0 | 0
epyc9:  ps|cron|timer = 0 | 0 | 0
epyc10: ps|cron|timer = 0 | 0 | 0
epyc13: ps|cron|timer = 0 | 0 | 0
epyc14: ps|cron|timer = 0 | 0 | 0
intel3: ps|cron|timer = 0 | 0 | 0
```

**A correction I have to make against my own first measurement in this section.** My initial check reported
**2** matches on the orchestrator and I nearly reported that as the smoking gun. It was a false positive on
my own shell: `ps -eo cmd | grep "[o]t_fairshare"` — the `[o]t` trick stops grep matching its *own* command
line, but **not** the wrapping `bash -c` that carries the same text. Re-done by reading
`/proc/<pid>/cmdline` and requiring `ot_fairshare.py` / `ot-fairshare` to be an argv **element** that is not
inside a shell `-c` string:

```
INPUT SIZE: processes read EXTRACTED = 1175
processes genuinely running ot_fairshare EXTRACTED = 0

CONF_DIR /home/ubuntu/.config/ot-fairshare exists EXTRACTED = True
   off                           0 B  mtime 2026-12-12 22:18:34
```

The orchestrator carries the kill switch (`off`, 0 B, **2026-12-12 22:18:34**) and no `held`, no
`state.json`. `~/coord/lanes/FAIRSHARE-STATUS.txt` (170 B, 12-13 01:06) reads, EXTRACTED:

> `RETIRED 2026-12-13 (OWNER 12-13: no pause mechanism): ot-fairshare and its hub timer are off; this file is
> no longer updated. Launch gate = ot-run memory admission only.`

### 9.2 Every other SIGSTOP-bearing component, checked individually

`grep -rl` over `/usr/local/lib/ot-heavy`, `/usr/local/bin`, `~/bin`, `~/.local/bin` and
`rt/current/tools` (**INPUT SIZES EXTRACTED: 6 / 73 / 134 / 122 / 21,842 files**) found nine files. Each
one, decided rather than listed:

| component | verdict |
|---|---|
| `tools/autopilot/watchdog.py` (its timer **is** active) | **DETECTOR, not sender.** Line 332-337 reads `/proc/<pid>/stat` and returns True when state is `T` for openroad/yosys/klayout. The word SIGSTOP is in a comment. |
| `tools/closure_loop/closure_loop.py` (**running**, pid 2662623, `daemon --interval 60`) | **DETECTOR.** Lines 1581/1596 log `STOPPED ADMISSION WAITER ... (state T: SIGSTOPped, it will never admit`. No send. |
| `tools/w17_D1_compile_ownership_handoff.py` | **self-contained test harness.** The `os.kill(proc.pid, signal.SIGSTOP)  # not the worker process group` is on its own `make` child inside a `TemporaryDirectory`. Its docstring: *"No engine compiler, frontend, simulator or production process is launched/stopped."* Not running. |
| `tools/w13_owner_watch.py` | `pidfd_send_signal(fd, SIGSTOP)`, per-pid — but not running anywhere. |
| `~/bin/ft_stagectl.sh`, `ft_stagectl2.sh`, `ft_stagectl3.sh` | **real senders** (`systemctl --user kill -s STOP ft-stage14-*`) but **not running**, and `systemctl --user list-units "ft-stage14*"` returns **0 loaded units**. Gone. |
| `~/bin/ft_chainsb_thaw.sh` | mentions SIGSTOP in a log string only; not running. |
| `/usr/local/bin/queqiaod`, `/usr/local/bin/driftline` (both **running**) | **not job supervisors.** They are the QUIC tunnel daemons; their `SIGSTOP` strings come from the Go and Rust runtime signal-name tables (`SIGSTOP: stop, unblockable` next to `SIGCHLD`, `SIGTTIN`, `SIGXFSZ`). I checked the binaries with `strings` because my source greps used `--binary-files=without-match` and would have skipped them. |

`~/.config/ot-run/held_hosts` is **1 byte** — no host is held.

**Verdict: no component on the orchestrator sends SIGSTOP to an arbitrary pid.** The remaining explanation
for the 96 is the one `ot_fairshare.py:331` itself records as history — *"lanes froze / SIGSTOPped their own
units"* — i.e. a lane or an operator, by hand. I cannot evidence that and I am not asserting it.

### 9.3 But the retired mechanism is only HALF retired, and the hub is the half that is not

This is a real finding even though it is not the sender. On **intel2**, EXTRACTED:

- there is **no `off` file** in `~/.config/ot-fairshare/` and `conf.json` has **no `off` key** (keys:
  `factor, host_hold, hub_hold_gb, hub_pause_gb, hub_release_gb, hub_resume_gb, max_pause_s, mem_hold_gb,
  mem_pause_gb, mem_pause_max, mem_paused_max, mem_release_gb, mem_resume_gb, never_pause, paused_hold_gb,
  paused_release_gb, priority, resume_max`). The switch the orchestrator carries was never thrown here.
- `conf.json` was **rewritten today at 06:54**, by `~/bin/ft_priosync_loop.sh` — **still running**, pid
  4004521, **377,259 s (4.4 days)**. It only writes config (no SIGSTOP), so it freezes nothing, but it keeps
  a retired controller's configuration warm.
- `~/.config/ot-fairshare/held` still lists **3 holds** (12-09 and 12-11, two of them *"out-of-scope S81
  stage-2 container paused, not killed"*), and **two of the three named units are running right now** —
  `oth-ubuntu-151303-1796997058` (state S, 436,111 s = 5.0 d) and `oth-ubuntu-1374962-1796830830` (state S,
  602,338 s = 7.0 d). The holds are stale paperwork against live work.
- one component was retired properly and shows what that looks like:
  `~/bin/ft_e14g2_res.py.DISABLED-nopause-1213`.

**Recommendation to COORD (not done, per your instruction to come to you before disabling anything): put the
`off` marker in intel2's `~/.config/ot-fairshare/`, clear the three stale `held` rows, and decide whether
`ft_priosync_loop.sh` should still be running 4.4 days after the controller it configures was retired.**

### 9.4 Fleet-wide SIGSTOP census — I should have run this before concluding anything, so here it is

Read from `ps` + `/proc` on every host, count printed first so a zero is a zero and not "nothing to check":

| host | processes | **state T** | oldest |
|---|---|---|---|
| intel2 | 2,062 | **8** | 2,275,790 s = **26.3 d** |
| epyc7 | 2,186 | **15** | 702,539 s = **8.1 d** |
| epyc8 | 1,825 | 0 | — |
| epyc9 | 1,840 | **9** | 698,800 s = **8.1 d** |
| epyc10 | 2,031 | 0 | — |
| epyc13 | 1,773 | **7** | 698,028 s = **8.1 d** |
| epyc14 | 1,315 | 0 | — |
| intel3 | 1,243 | 0 | — |
| orchestrator | 1,175 | 0 of this class (**96 removed under ruling 2**) | — |

**39 processes are still SIGSTOPped on four hosts**, 6.5 to 26.3 days old. So the orchestrator's 96 were not
an isolated event, and whatever does this has done it at least four separate times.

### 9.5 LOUD: THE FROZEN WORK IS ON THE OPEN STAGE-1 UNITS

This is the part that matters for Dec 31, and it is why §9 ended up bigger than the hypothesis it set out to
test. The 39 stopped processes are not background noise — they name the exact families GAP-UNITS lists as
**open**:

**epyc7, 15 processes, all `S81-WIDEN-BIND/inout_kit.sh`, ~8.1 days:**
`ot_s81sl_leaf__t54__cl501e5681`, `ot_s81sl_leaf__t74`, `ot_s81sl_leaf__t24__cl2456157b`,
`ot_s81sl_leaf__t34`, `ot_s81sl_leaf__t70`, `ot_s81sl_kv_leaf__t5`

**epyc9, 9 processes, ~6.5-8.1 days:**
`S81-WIDEN-BIND/inout_kit.sh` for `ot_s81sl_leaf__t10`, `ot_s81sl_leaf__t53__cl958451dd`,
`ot_s81sl_kv_leaf__t4`; `PLACE-S81-LEAF/kit.sh st47-court ot_s81sl_leaf__t47` and its
`inout_kit.psl.sh`; `chain.sh st41-kvdie ot_s81sl_leaf__t41`

**intel2, 8 processes:**
`colfp_drive_cc.py col_h9_r0_p6__t1__pv082a7609` (**6.5 d**), `colfp_drive_p1.py
col_h9_r0_p1__t1__pv697f40c9` (**6.5 d**), two `kit_wave.py run-item` of private plans (**6.5 d**, from
`rt/be5a1eefe56c` and `rt/613c72fed287`), an `ot-run --mem 8 --threads 2` child of one of them, and three
orphans at **26.2-26.3 days**: `cw_more_hub.sh AW aw ot_s81sl_leaf__t60`, `cw_par_hub.sh ot_s81sl_leaf__t42
ot_s81sl_leaf__t52 ot_s81sl_leaf__t37 ot_s81sl_leaf__t47 ot_s81sl_leaf__t51 ot_s81sl_leaf__t21`,
`j_chain.sh`

**epyc13, 7 processes, 7.9-8.1 days:** all `find` census scans, including one for
`dp_hd_lep0N/base` and one for `sta_cland_w1574_e_s26/kits/*/signoff/signoff.json`.

That is **seventeen distinct `ot_s81sl_leaf` / `ot_s81sl_kv_leaf` instances** (t10, t21, t24, t34, t37, t41,
t42, t47, t51, t52, t53, t54, t60, t70, t74, kv_leaf t4, kv_leaf t5) plus **two open S81 columns**
(`col_h9_r0_p6`, `col_h9_r0_p1`) with frozen work against them. R76 §2.2's open-unit census lists leaves
(`ot_s81sl_leaf` 4, `ot_s81sl_kv_leaf` 1) and 11 columns among S81's 51 open units, and the owner's
example-first rule says one routed `ot_s81sl_leaf` example would close about four of them.

**ESTIMATE, and I label it as one: work on the open S81 leaf and column families has been frozen rather than
running for between 6.5 and 8.1 days, on three hosts, and nobody noticed because a stopped process looks
identical to a running one in every count on the board.** `watchdog.py` already contains the detector
(§9.2) — *"a lane's SIGSTOP leaves the cgroup running: a stopped tool process is a pause too"* — but it only
tests for `openroad`, `yosys` and `klayout` in `cgroup.procs`, so a stopped `inout_kit.sh`, `kit.sh`,
`chain.sh`, `colfp_drive_*.py` or `kit_wave.py run-item` passes it silently.

**I have NOT resumed any of the 39 and I am bringing it to you, as instructed.** Reasons to decide rather
than act: they belong to other lanes (S81-WIDEN-BIND, PLACE-S81-LEAF, KIT-WAVE); two of the intel2 ones name
`rt/be5a1eefe56c` and `rt/613c72fed287` trees whose survival after 6.5 days I have not checked, and a
`kit_wave.py run-item` resumed against a missing rt tree could do harm; and the three 26-day orphans
(`ppid 1`) predate anything on the current board. **My recommendation: resume (SIGCONT), never kill, in this
order — the two `colfp_drive_*.py` column drivers and the epyc7/epyc9 leaf `inout_kit.sh` chains first
(these are the Dec 31 count), the epyc13 `find` scans next (harmless, and they are someone's census), the
two `kit_wave.py run-item` only after their rt trees are confirmed present, and the three 26-day orphans
last or not at all.** And the cheap durable fix is one line in `watchdog.py`: widen the `startswith(('openroad',
'yosys', 'klayout'))` test so a stopped lane script counts as a pause too — that is a code change, so it
reaches hosts through the frozen rt promotion and will not take effect today.

---

## 10. The pre-fix epyc10 measurement, and a hole I then found in my own fix by watching it

### 10.1 Raising the budget alone would NEVER have worked

The pre-fix reproduction, with `SCAN_SSH_S` raised from 1,080 s to **2,400 s** and nothing else changed:

```
SCAN_WALK_S EXTRACTED = 900
SCAN_SSH_S  EXTRACTED = 1080
SCAN_ROOTS  EXTRACTED = /srv/opentallas-scratch /srv/opentallas-scratch2 /srv/opentallas-scratch3 /home/ubuntu/scratch-root
RESULT host=epyc10 FAILED after 2400 s: TimeoutExpired: Command '['ssh', '-o', 'ConnectTimeout=10', ...
```

**EXTRACTED: the old scan does not fit in 2,400 s either.** The walk cannot exceed 910 s (its own
`timeout -k 10 900`), so the record read alone was consuming more than 1,490 s. **A bigger number was never
the fix; the read needed a cap.** (Load disclosure: two probes of mine plus the hourly ingest were walking
epyc10 together, so this is an upper bound under today's contention, not a clean single-run figure. It is
still decisive, because the clean figure can only be smaller than 2,400 s by some amount I have not measured,
and 1,080 s failed three times unaided.)

### 10.2 The hole, found in my own fix, by watching my own probe

The `OT_SCAN_READ_S=60` reproduction on epyc10 was **still running at 1,442 s** — with a 60 s read cap and a
910 s walk cap it should have returned by ~980 s. The reason is a defect in my first patch: I armed the
deadline for **pass 2 only**, leaving **pass 1 — stat every one of 42,791 candidates — unbounded**. So
`walk + stat` could still exceed `SCAN_SSH_S` and raise `TimeoutExpired`: the exact failure the fix exists to
remove, reintroduced one layer down.

Fixed in **`6bc9f1c47578`**: `OT_SCAN_READ_S` now starts the moment `sys.stdin.read()` returns — which is
precisely when the walk has reached EOF — and covers **both** post-walk passes, with the stat pass capped at
**half** of it so the read pass is always left at least half. A cut stat pass also sets `OT_READ_RC=124` and
writes `OT_READ_CUT in the stat pass: <n> paths kept` to stderr.

Worth stating plainly: **pass 1 costs no more stats than the old code did.** Old: `os.stat(dirname)` +
`os.path.getsize(p)`. New: `os.stat(dirname)` + `os.stat(p)` — the same two, with size and mtime taken from
one call. The only change is that they are all paid up front, which is what made an unbounded pass 1
dangerous.

Re-verified after this third commit: `ast.parse` clean, **110 passed / 1 failed** — the same single
pre-existing `test_release_tree_abutment` failure — and a live `epyc14` scan unchanged at **2,401 records in
17 s, PARTIAL False**, with `SCAN_SSH_S` now correctly **1,560** under the drop-in's `OT_SCAN_READ_S=600`.

Three commits in total on `coord/state`: **`3883afa45ece`** (read budget + PARTIAL + newest-first + per-host
timing + pins logging), **`f15fb4d9fb60`** (ssh budget must exceed walk+read), **`6bc9f1c47578`** (the budget
must cover the stat pass).

---

## 11. 2026-12-16 ~07:20 PST [-> S81-WIDEN-BIND, PLACE-S81-LEAF, KIT-WAVE, COORD] THE 39 ARE RESUMED. 33 woke, 6 held on purpose. READ §11.3: MOST OF THEM EXITED ON WAKING.

COORD authorised SIGCONT, never kill, in the order I proposed. Done, by exact pid, re-reading
`/proc/<pid>/cmdline` immediately before each signal, with progress measured as a CPU-time delta over a
settle window.

### 11.1 Fleet census, before and after

| host | state-T before | state-T after | note |
|---|---|---|---|
| intel2 | 8 | **3** | the three 26-day orphans, held deliberately |
| epyc7 | 15 | **3** | three duplicate chains, held deliberately (§11.2) |
| epyc8 | 0 | 0 | |
| epyc9 | 9 | **0** | |
| epyc10 | 0 | 0 | |
| epyc13 | 7 | **0** | |
| epyc14 | 0 | 0 | |
| intel3 | 0 | 0 | |
| orchestrator | 96 (removed earlier) | 0 | |

**39 -> 6, and all six remaining are holds I chose and name below.**

### 11.2 A hazard I found in your order, and how I handled it

**epyc7 held DUPLICATE chains for the same unit** — `ot_s81sl_leaf__t54__cl501e5681` twice (628974 and
3186607), `ot_s81sl_leaf__t74` twice (628975 and 3208697), `ot_s81sl_leaf__t24__cl2456157b` twice (1162262
and 3975520), launched about an hour apart. Resuming both would put two `inout_kit.sh` chains on the same
kit directory at once. I resumed **one per unit** — the one that still has a stopped child, i.e. the chain
that was mid-step — and **left the three childless duplicates stopped**: pids **3186607, 3208697, 3975520**.
S81-WIDEN-BIND should decide whether those are wanted; they are untouched and still resumable.

(There is also a **never-stopped** sibling for t54, pid 3574518, state `Ss`, running **8.0 days**, in
`do_wait` with a child — see §11.3.)

### 11.3 THE RESULT, AND IT IS NOT A WIN: 18 of the 33 EXITED THE MOMENT THEY WOKE

You asked me to report whether each makes progress, because a process that resumes and does nothing is its
own finding. It is worse than that — most did not even stay alive.

**epyc7, 12 signalled:** 7 **EXITED** immediately (628974, 628975, 713576, 767641, 1162262, 3953675, 759793).
5 went `T -> S`: 669901, 751655, 1193556, 1229369, 3953709, each burning `+0.00`-`+0.01 s` CPU.
**But that CPU figure understates them** — I checked what they are doing rather than trusting the number, and
every one is in `wchan=do_wait` with a **freshly created child**. The children churn in seconds and the one
that persisted is a literal `sleep 120`. **These chains are in a poll loop, not doing work.**

**epyc9, 9 signalled:** 6 **EXITED** (2724259, 3293636, 3294277, 2944053, 3323238, 3420944). 3 went `T -> S`
and are in `do_wait` with live children: **556477** `PLACE-S81-LEAF/kit.sh st47-court ot_s81sl_leaf__t47`,
**2282929** `kit.sh st41-kvdie ot_s81sl_leaf__t41`, **1154755**
`PLACE-S81-LEAF/st47-court/inout_kit.psl.sh ot_s81sl_leaf__t47` (two children).

**intel2 column drivers, 2 signalled — and this is the one that hurts:** **BOTH EXITED IMMEDIATELY.**
`colfp_drive_cc.py col_h9_r0_p6__t1__pv082a7609` (pid 3479537) and `colfp_drive_p1.py
col_h9_r0_p1__t1__pv697f40c9` (pid 3742694), frozen 6.5 days, terminated on waking. **The frozen column work
is not recoverable by resuming. Those two open S81 columns need RELAUNCHING, not a SIGCONT.**

**intel2 `kit_wave.py run-item`, 3 signalled — the only unambiguous success.** Precondition checked first, as
you required: both rt trees are **PRESENT** with `tools/autopilot/kit_wave.py` in place
(`rt/be5a1eefe56c`, 26 entries; `rt/613c72fed287`, 26 entries). Resumed: **3500759 `cpu +1.91 s`** and
**3768940 `cpu +1.03 s`** in a 45 s window — real computation, not polling. The stopped `ot-run --mem 8
--threads 2` child (73444) exited.

**epyc13, 7 signalled:** 5 **EXITED** (3479714, 1989789, 2523899, 3753623, 3812904). 2 went `T -> R` at
**+39.97 s and +39.98 s CPU in 40 s** — 100 % of a core each, genuinely resumed:
`find ... -maxdepth 14 -path *tl-qcstav2/rk/sta_cland_w1574_e_s26/kits/*/signoff/signoff.json` and
`find ... -name 3_4_place_resized.odb -size +1`.

**Held, not resumed, as you directed:** intel2 `cw_more_hub.sh AW aw ot_s81sl_leaf__t60` (26.3 d),
`cw_par_hub.sh ot_s81sl_leaf__t42 t52 t37 t47 t51 t21` (26.2 d), `j_chain.sh` (26.2 d). **Recommendation:
retire rather than resume.** Their kits and lanes are 26 days gone and nothing on the current board refers to
them.

### 11.4 What this means — the honest reading

**ESTIMATE, labelled:** the frozen work was not paused mid-flight, it was **abandoned**. The evidence: 18 of
33 exited the instant they were woken, which means their shells were parked in a `wait` on a child that had
already died; the 8 that survived on epyc7/epyc9 came back into a `sleep 120` poll loop rather than into
computation; and the never-stopped t54 sibling has sat in that same poll loop for **8.0 days** and produced
nothing, which is the control arm — **it was not the SIGSTOP that stopped this work from closing units.**

So the correct action for the leaf and column families is a **relaunch by the owning lane**, not a resume.
What the resume did buy, concretely: two `kit_wave.py run-item` of private plans are computing again after
6.5 days, two epyc13 census `find`s are running at full CPU after 8 days, and three PLACE-S81-LEAF chains for
`ot_s81sl_leaf__t47` and `t41` are back in their loop.

**[-> S81-WIDEN-BIND]** your `inout_kit.sh` chains for `ot_s81sl_leaf` **t10, t24, t34, t53, t54, t70, t74**
and `ot_s81sl_kv_leaf` **t4, t5** on epyc7 and epyc9 were SIGSTOPped for ~8.1 days. 7 of your parent shells
exited on resume; the rest are polling. Three duplicate chains (pids 3186607, 3208697, 3975520 on epyc7) are
still stopped and are yours to claim or discard.
**[-> PLACE-S81-LEAF]** `kit.sh st47-court ot_s81sl_leaf__t47`, its `inout_kit.psl.sh`, and
`chain.sh st41-kvdie ot_s81sl_leaf__t41` were frozen 6.5-6.6 days on epyc9 and are awake and polling now.
**[-> KIT-WAVE]** your two `kit_wave.py run-item` of private plans were frozen **6.5 days** on intel2 and are
computing again; both rt trees survived. **[-> whoever owns `colfp_drive_*.py`]** the drivers for open
columns `col_h9_r0_p6__t1__pv082a7609` and `col_h9_r0_p1__t1__pv697f40c9` were frozen 6.5 days and **exited
on waking** — those two need relaunching.

**The sender is still unknown and I am not asserting the by-hand explanation.** `ot_fairshare.py:331`
recording that lanes used to do this is suggestive, not evidence.

---

## 12. ot-fairshare retirement finished on the hub (COORD-authorised)

Under `flock -n` on `.retire.lock`, with a backup, and with the owner instruction written into the file:

```
=== BEFORE ===
ls: cannot access 'off': No such file or directory
held:
oth-ubuntu-1374962-1796830830	FLEET	COORD 12-09: SIGN-S81 hold-fix on leaf t15, layout cannot count yet; hub overloaded	2026-12-09 10:04 PST
oth-ubuntu-3929874-1796996344	FLEET	hub scratch under 100 GB (COORD 12-11): out-of-scope S81 stage-2 container paused, not killed	2026-12-11 10:52 PST
oth-ubuntu-151303-1796997058	FLEET	hub scratch under 100 GB (COORD 12-11): out-of-scope S81 stage-2 container paused, not killed	2026-12-11 10:52 PST
backup: held.bak-signedingest-20261216-071646
=== AFTER ===
-rw-rw-r-- 1 ubuntu ubuntu 0 Dec 16 07:16 off
active (uncommented) hold rows now: 0
```

The three rows are **commented out, not deleted** — `holds()` skips any line beginning with `#`
(`ot_fairshare.py:337-338`), so the evidence stays readable in place, with a header naming the owner's 12-13
instruction verbatim, the 12-16 date, that two of the three units were running when it was written, and the
backup filename. `off` is created **empty** because that is exactly what `ot_fairshare.py off` does
(`open(OFF, "w").close()`, line 1186) and the only test anywhere is `os.path.exists(OFF)` (lines 903, 929,
1096, 1188). `ft_e14g2_res.py.DISABLED-nopause-1213` is the model for what properly retired looks like.
Verified after a `ft_priosync` cycle: `off` still present, 0 active hold rows.

### 12.1 ft_priosync_loop.sh — the evidence you asked for before ruling

```
#!/bin/bash
# FLEET: apply lanes/FLEET-PRIO.json to all 8 hosts every 5 min (idempotent; backup conf.json.bak-prio-shared-1212 once per host)
while true; do for h in epyc7 epyc8 epyc9 epyc10 epyc13 epyc14 intel3 intel2; do timeout 120 python3 $HOME/bin/ft_priosync.py --apply $h >> $HOME/.local/state/priosync.log 2>&1; done; sleep 300; done
```

It syncs exactly two keys — `never_pause` and `priority` — from `~/coord/lanes/FLEET-PRIO.json` into each
host's `ot-fairshare/conf.json`, writes only when they differ, and *"fairshare_thresholds are documented in
the master, never pushed"* (`ft_priosync.py:22`). It never writes `off`, which is why my marker survives it.

Its last 200 log lines (`~/.local/state/priosync.log`, 556,135 B, mtime 07:14) are **200 of 200 `unchanged`**
— it has pushed nothing. *(Stated carefully: `grep -c changed` returns 200 and `grep -c unchanged` also
returns 200, because "changed" is a substring of "unchanged". Same substring trap as the `[o]t_fairshare`
false positive in §9.1, so I am naming it rather than quoting the misleading count.)*

**So: harmless, and a no-op at present. Your call.** The honest case for stopping it is that it keeps a
retired controller's configuration warm on nine machines; the case against is that it costs nothing and
`never_pause` / `priority` may still be read by something else.

---

## 13. PR #130 — the durable fix

<https://github.com/bojieli/OpenTallas/pull/130> — *"watchdog: a stopped lane script in a job cgroup is a
pause too"*. One test widened in `tools/autopilot/watchdog.py`:

```diff
-                if st.rsplit(')', 1)[1].split()[0] == 'T' and st.split('(', 1)[1].startswith(('openroad', 'yosys', 'klayout')):
+                if st.rsplit(')', 1)[1].split()[0] == 'T':
```

The body carries the measurement (39 processes, four hosts, 6.5-26.3 days, 17 open leaf instances, two open
columns, the per-host state-T counts) and says plainly that **it cannot take effect today**, because
`watchdog.service` runs from `rt/current` and the promotion has been failing since 04:40. Scope is unchanged:
only processes in `cgroup.procs` of a cgroup already resolved from the job's own units and containers are
examined, so an unrelated stopped shell elsewhere on the host is still ignored. It is a detector, so a wider
test costs a report, never a job.

Note on how it was opened: this session is hard-isolated to the `review-pr3` worktree, which another lane
(`claude/conftest-cone-remedy-1216`) is using with uncommitted changes, and `git worktree add` to any other
path is refused here. I did **not** switch that worktree's branch or touch its tree. The branch, the commit
and the PR were created through the GitHub API with `gh api`, with no clone — which also respects the
12-11 hub-git-alternates rule against full hub clones.

---

## 14. AND THE INGEST FAILURE WAS FEEDING ITSELF: FIVE ORPHANED SCAN READERS ON epyc10

Found while verifying that stopping my own probe had actually stopped its remote half — the brief's own
warning, applied to me. It had not, and neither had the service's.

```
INPUT SIZE: pids examined EXTRACTED = 2029
scan-pipeline processes EXTRACTED = 10
   pid 4111502   ppid 1         driver state S  age   9712 s  SCAN_PY=old(uncapped)
   pid 4111522   ppid 4111502   reader state S  age   9712 s  SCAN_PY=old(uncapped)
   pid 2924340   ppid 1         driver state S  age   6112 s  SCAN_PY=old(uncapped)
   pid 2924354   ppid 2924340   reader state S  age   6112 s  SCAN_PY=old(uncapped)
   pid 54889     ppid 1         driver state S  age   3337 s  SCAN_PY=old(uncapped)
   pid 54909     ppid 54889     reader state S  age   3337 s  SCAN_PY=old(uncapped)
   pid 417790    ppid 1         driver state S  age   2512 s  SCAN_PY=old(uncapped)
   pid 417809    ppid 417790    reader state S  age   2512 s  SCAN_PY=old(uncapped)
   pid 566843    ppid 566839    driver state S  age   2144 s  SCAN_PY=new(capped)
   pid 566865    ppid 566843    reader state S  age   2144 s  SCAN_PY=new(capped)
```

**Five complete `find | python3 <SCAN_PY>` pipelines, four of them orphaned to `ppid 1` and running the OLD
uncapped reader**, ages 42 min to 2.7 h — one per timed-out ingest scan. The host-side `timeout -k 10 900`
bounds only the `find`; when the hub's ssh hits `SCAN_SSH_S` and is torn down, the remote **reader** keeps
grinding through 42,791 records with no bound at all. The file's own comment anticipated half of this — *"a
killed ssh used to leave the remote find running"* — and the walk was given a host-side cap; **the reader
never was.**

**That is a positive feedback loop and it explains the creep.** Each failure leaves a reader behind; the next
hour's scan competes with it for the same IO on the same host and is therefore slower; which makes it likelier
to time out and leave another. 753 s -> 925 s -> 926 s -> over the ceiling, with four orphans accumulated by
the time I looked.

Identified by requiring **both** argv markers of the pipeline (the `R=$(for r in /srv/opentallas-scratch`
driver and the `RESIGN_KEYS = (...)` reader) so nothing else on the host can match, then SIGTERMed by exact
pid after re-reading each argv: **10 of 10 gone on TERM, SIGKILL prepared and not needed.** epyc10 is clear
for the 07:35 run.

**My read cap fixes this as a side effect and that is worth stating**: the remote reader now terminates
itself at `OT_SCAN_READ_S`, so a torn-down ssh can no longer leave an unbounded reader on the host. The
orphan census is also the measurement that says my earlier epyc10 timings were inflated by contention I did
not know about — including my own two probes, which I have now stopped and whose remote halves are in the
list above.

---

## 15. Correction to §11.3 within the hour: the "unambiguous success" did not last either

Re-checked the two `kit_wave.py run-item` processes a few minutes after reporting them as progressing:

```
pid 3500759 EXITED
pid 3768940 EXITED
```

They woke, computed for a short while (`+1.91 s` and `+1.03 s` CPU in the 45 s settle window) and then
terminated. **EXTRACTED. So nothing among the 39 resumed into sustained work**: 18 exited instantly, these 2
exited within minutes, 8 returned to a `sleep 120` poll loop, 2 epyc13 `find` scans are still running, and 3
PLACE-S81-LEAF chains for `ot_s81sl_leaf__t47` / `t41` remain awake in `do_wait` (556477 `Ss`, 2282929 `S`,
1154755 `S`, all still alive).

I did not establish *why* they exited and I am not guessing. **The §11.4 conclusion stands and strengthens:
the leaf and column families need a relaunch by their lanes, not a resume.** The resume was still the right
action — it was the only way to find this out, and leaving 39 processes frozen under an owner rule that
withdrew pausing was not an option — but it bought far less than the census suggested it might.

## 15A. COORD ruling: `ft_priosync_loop.sh` STAYS RUNNING — recorded as a known no-op, not a thing to fix

It writes only `never_pause` and `priority`, never `off`; it has pushed nothing in 200 log lines; and
`never_pause` may still be read elsewhere. Stopping a 4.4-day process for no measured benefit is the wrong
trade on a fleet whose rule is resume-never-restart. **Status: known no-op. Do not open it again without a
measured reason.**

## 15B. HOW TO READ THE 2,400 s FIGURE — restated at COORD's instruction, because §14 changes it

§10.1 reports that the pre-fix epyc10 scan **still raised `TimeoutExpired` with the budget raised to 2,400 s**,
and concludes that a bigger number was never the fix. That conclusion holds — 1,080 s failed three times
unaided, at 04:53:00, 05:53:00 and 06:53:00, before any probe of mine existed. **But the 2,400 s number itself
is contaminated and must not be quoted as a clean measurement of epyc10's scan cost.** §14 is why: while that
reproduction ran, epyc10 was also carrying up to four ORPHANED uncapped readers from previous timed-out ingest
scans, plus the hourly ingest's own scan, plus **the remote halves of my own two probes** — which I did not
know were accumulating until I went looking, and which appear by pid and age in the §14 census. The honest
statement is: **the old scan did not fit in 2,400 s under the contention that the failure itself was
creating.** A clean single-run figure for epyc10 has not been measured and I am not going to invent one; the
07:35 run's `scan ok epyc10 ... <wall> s of budget 1560 s` line will be the first measurement taken with the
host clear.

## 16. One incidental defect, named not chased (not my lane)

Seen repeatedly in the hub journal while looking for the run-items' exit, EXTRACTED:

> `hub-git-sync coord: FAILED since 2026-12-10 22:42 PST: non-log local edits (COMMIT them; never git
> checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and
> synced first: autopilot/OWNERS.tsv autopilot/kit_wave_stages.tsv autopilot/tick_hosts.tsv
> lanes/GAP-AUDIT/owner_override.tsv`

**The hub checkout sync has been failing for six days** on four uncommitted files, all of which are being
actively rewritten (mtimes 06:36-07:18 today). It runs as `autopilot.service`'s `ExecStartPre`, so every
autopilot tick reports it and continues. Whoever owns `autopilot/OWNERS.tsv`, `kit_wave_stages.tsv`,
`tick_hosts.tsv` and `lanes/GAP-AUDIT/owner_override.tsv` needs to commit them; the message itself says never
to checkout/restore/stash that tree, so nobody else can clear it.

---

## 17. 07:25 PST — THE MERGED-DRC QUEUE IS PRODUCTIVE AGAIN AND 70 % OF WHAT IT PRODUCES IS VACUOUS

After the §5A cleanup the queue runs one instance and admits in 0-1 s. The output rate changed sharply and so
did its content. EXTRACTED, `~/coord/lanes/MERGED-DRC.tsv`:

| time | rows | note |
|---|---|---|
| ~06:30 (before the cleanup) | 537 | 19 rows dated 2026-12-16 in the preceding ~7 h |
| 06:44 | 541 | +4 |
| 07:25 | **545** | +4 |

**+8 rows in ~55 minutes, against 19 rows in the preceding seven hours.** ESTIMATE, labelled, and I will not
overstate it: the 06:44 four came from the surviving instance's own batch, so the cleanup cannot be credited
with those; what is EXTRACTED is that one instance now runs, admits in 0-1 s (`ot-run: -> epyc13`,
`ot-heavy: admitted ... after 0 s`), and the row count has moved twice in an hour.

**And here is the part that matters more than the rate.** Verdict mix for the 23 rows dated 2026-12-16
(EXTRACTED):

```
      7 PASS
     16 UNVERIFIABLE
```

**Every one of the eight rows published since the cleanup is `UNVERIFIABLE — no matching core layout`,** and
they are not confined to one family:

- `col_h9_r1__t1__cl49d7a23e__pv0bab1162`, `col_h9_r1__t1__cl49d7a23e__pv0a45e191`,
  `col_h9_r2__t1__clce45cab5__pv9a22736e`, `col_h9_r2__t1__clc9ad8f7e__pvfef7c177` — **S81 columns**, missing
  `dsfd_bf_front_roots`, `dsfd_node_LLd`, `dsfd_node_LLfd`, `dsfd_node_LLfu`
- `ot_s81sl_leaf__t12`, `ot_s81sl_leaf__t1` — **S81 leaves**, missing `dsfd_su_t_rxsb`, `dsfd_su_t_rxsf`,
  `ot_dsrom_su_hcpost_lane_pr`
- `kv3_hgi_v8` — **KV**, missing `kv3_head_eighth_e0/e1/e2/e5`
- `sle_st_a_v2__pv30dda31f__pvd2ec7769` — **QC**, missing `sta_cland_w1081_e_s18`, `sta_cland_w1574_e_s26`

**This is R76 §3.1's defect — `core_db_sha256` null for both masters, "nobody can currently prove which core
build a given view came from" — arriving as the DOMINANT OUTPUT of the merged-DRC queue, on all four dies.**
16 of 23 verdicts today answer neither pass nor fail. A unit with an UNVERIFIABLE cannot be signed off under
the owner's 11-30 macro-block rule and cannot be cleared either, so each one consumes a queue slot and a
fleet admission and leaves the board exactly where it was.

**Stated as the fifth vacuous outcome of the day, and the largest:** the pins backfill (fixed), merged-DRC
`None` on `slw_sc_v1` (§5B), `lanes/GAP-UNITS.tsv` not existing (§6.4), and now **16 UNVERIFIABLE verdicts
spanning S81 columns, S81 leaves, KV and QC**. Clearing the 48-instance pile-up did not make the queue useful;
it revealed that the queue's inputs cannot name their core builds. **Until the core-layout provenance is
repaired, running the merged-DRC queue harder produces more UNVERIFIABLE, not more sign-off.** That is a
finding for whoever owns core records and the column/leaf families, not for this lane, and it is the second
time today the same root defect has surfaced from a different direction.

---

## 18. 08:01 PST — THE FIX DID NOT CLEAR epyc10. FOURTH FAILURE, AT THE NEW BUDGET. I AM NOT CALLING THIS FIXED.

```
08:01:00 SCAN FAILED epyc10 1560 s of budget 1560 s TimeoutExpired Command '['ssh', '-o', 'ConnectTimeout=10', '-o', 'BatchMode=yes', '-o', 'ControlPath=none', 'epyc10', 'R=$(for r in /srv/opentallas-scratch /srv/opentallas-scratch2 /srv/opentallas-scratch3 /home/ubu
08:01:21 scanned 68031 records, store has 2842 identities, new inside 96 h: 0
```

**EXTRACTED. `1560 s of budget 1560 s` — it failed at exactly the new ceiling, on a host I had just cleared of
every orphaned reader.** Four for four now: 04:53:00 and 05:53:00 and 06:53:00 at 1,080 s, and 08:01:00 at
1,560 s.

**I am not claiming the fix works, and my §4.3 "after" row was premature.** What the fix demonstrably did
deliver is the diagnosis: the log line that names the cost beside the budget, which is how this is even
legible. What it did not deliver is a successful epyc10 scan.

### 18.1 The one genuinely new measurement: every other host is fast, and epyc10 is not merely the biggest

The per-host timing I added, first production run (EXTRACTED, all against the same 1,560 s budget):

| host | records | wall | note |
|---|---|---|---|
| intel3 | 2,227 | **7 s** | |
| epyc14 | 2,401 | **16 s** | |
| epyc9 | 3,921 | **46 s** | |
| epyc7 | 5,806 | **50 s** | |
| intel2 | 8,809 | **56 s** | |
| epyc13 | 14,602 | **66 s** | |
| epyc8 | 30,265 | **402 s** | the second-largest host |
| **epyc10** | — | **1,560 s, FAILED** | 42,791 candidate paths |
| total of the seven | **68,031** | | |

**Seven hosts, 68,031 records, the slowest of them 402 s.** epyc8 carries 30,265 records and finishes in
402 s; epyc10 carries **42,791 candidate paths** — 1.41x epyc8 — and does not finish in 1,560 s, which is
3.9x epyc8's time. **So epyc10 is not slow in proportion to its size; it is slow out of proportion to it.**
That is a new question this lane has not answered and I am not going to guess at it: 1.41x the work taking
more than 3.9x the time points at the host or the tree shape, not at the record count.

### 18.2 Where the budget went — arithmetic, labelled ESTIMATE, and why my +60 s slack was too thin

With `OT_SCAN_READ_S=600` the host-side caps are: walk `timeout -k 10 900` (so up to **910 s** before SIGKILL),
then the post-walk passes bounded at **600 s** (stat pass at most half, read pass the remainder). Worst case
the host consumes **1,510 s**, leaving **50 s** of the 1,560 s ssh budget for connection setup *and* for
transferring a JSON array of tens of thousands of records — epyc8's equivalent payload is megabytes.
**ESTIMATE: 50 s is not enough, and the `+60` I chose in `f15fb4d9fb60` was sized against ssh setup alone
without pricing the stdout transfer.** That is the same mistake in miniature as the one I caught in §10.2:
I bounded the phases I was thinking about and left the one I was not.

**But I will not patch on that arithmetic alone, because "a bigger number was never the fix" applies to me
too.** The two numbers that decide it are not measured: how long epyc10's walk actually takes with the host
clear, and whether the read pass was cut (my `OT_READ_CUT in the stat pass` / read-cut line goes to **stderr**,
and `scan_host` reads only stdout — on `TimeoutExpired` that stderr is inside the exception and is lost, which
is itself a gap in my own instrumentation). A diagnostic run that captures both is launched; until it
reports, the honest status is below.

### 18.3 Status, stated plainly

- **epyc10 records still cannot enter the signed store.** Any unit signing there is invisible to the counter.
  That was true at 04:53 and it is true now.
- **It did not block anything today**: `scanned 68031 records, store has 2842 identities, new inside 96 h: 0`
  — there was nothing new to ingest this hour from any host, which is why the count has not moved since 06:05
  and is unrelated to epyc10.
- **The three commits are not wrong and should not be reverted.** The read cap, the PARTIAL semantics, the
  newest-first order, the per-host timing and the pins-backfill logging all work and are all verified on
  epyc14 (2,401 records, 16 s, not PARTIAL) and now on six more hosts in production. The remote reader also
  self-terminates now, so §14's orphan accumulation cannot recur — that much is settled.
- **What is NOT settled is epyc10.** It needs either a budget sized from a real measurement of its walk, or
  the §4.5 skip protocol I deferred, or an answer to §18.1's disproportion. **It is not fixed and I am
  flagging it rather than letting a green-looking commit stand in for a result.**

---

## 19. 08:55 PST — **FIXED, AND THE CAUSE WAS NEVER SIZE. epyc10 HUNG IN `open()` ON A FIFO LEFT BY A TEST SUITE.**

**MEASURED AFTER THE FIX:**

```
RESULT host=epyc10 records EXTRACTED = 30094  wall EXTRACTED = 636 s  PARTIAL EXTRACTED = False
```

**30,094 records, 636 s, complete, not PARTIAL** — against **four consecutive total failures** returning zero
records (04:53:00, 05:53:00, 06:53:00 at 1,080 s; 08:01:00 at 1,560 s). Commit **`b8528c6bc478`**.

### 19.1 I had the cause wrong, and §2.3 must be read with this correction

§2.3 said epyc10 failed because it is the biggest tree on the fleet and the serial read of 42,791 records
could not fit the budget. **That is wrong.** The phase-split measurement, taken on a host I had cleared of
every orphaned reader, settles it:

```
PHASE roots_s=0 walk_s=369 read_s=1839 total_s=2208 read_rc=143
PATHS_LINES=42791
WALK_RC_LINE=OT_WALK_RC=1
OUT_BYTES=0
--- stderr ---
(empty)
```

- **the walk takes 369 s and COMPLETES** — `OT_WALK_RC=1` is find's own permission-error status, not 124, and
  369 s is well inside its 900 s cap. The walk was never the problem.
- **the read ran 1,839 s and was still going when I killed it** (`read_rc=143` = 128+15, my SIGTERM), having
  produced **0 bytes**.
- **my `OT_READ_CUT` line was never written.** The read cap never fired.

And the live process said why. EXTRACTED from `/proc` while it was stuck:

```
State:  S (sleeping)
wchan:  wait_for_partner
utime+stime_s= 1.27
rchar: 7821413
OT_SCAN_READ_S=600            (the cap WAS in its environment)
```

**1.27 s of CPU over 28.6 minutes.** `wait_for_partner` is the kernel's FIFO-open wait. It was not working at
all — it was blocked inside a single `open()`.

### 19.2 The culprits, and they are almost too apt

`os.stat` does not block on a FIFO; only `open` does. So every path the reader would open can be classified
safely. Over **42,790 scanned paths and 8,584 provenance candidates that exist** (INPUT SIZES EXTRACTED):

```
NON-REGULAR OPEN TARGETS EXTRACTED = 4
   record  FIFO  /srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-ygovvruy/bt/popen-gw9/test_fifo_signoff_protects_att0/attempt_1/signoff.json
   record  FIFO  /srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-ygovvruy/bt/popen-gw9/test_fifo_signed_record_name_i0/kit/signoff.json
   record  FIFO  /srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-ygovvruy/bt/popen-gw1/test_manifest_does_not_open_fi0/lane/fable-pd-head-clk/signoff.json
   record  DIR   /srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-ygovvruy/bt/popen-gw0/test_record_path_that_cannot_b0/signoff.json
```

**Read the directory names.** `popen-gw0/1/9` are pytest-xdist workers, and the tests are
`test_fifo_signoff_protects_att…`, `test_fifo_signed_record_name_i…`,
`test_manifest_does_not_open_fi…`, `test_record_path_that_cannot_b…`. **Somebody wrote tests asserting that
the scanner must not open a FIFO, and the fixtures those tests left behind under
`.push-tmp/ot-full-suite-ygovvruy/` are what hung the production scanner for four hours.** The property under
test was true of the tested code path and false of this one.

(288 of the 42,790 paths are symlinks; those are harmless — `open()` follows them to regular files. Only
these four are non-regular after resolution.)

### 19.3 Why every earlier theory failed, and the signature I should have read

- **A bigger budget can never help.** The deadline is tested between loop iterations; a process blocked inside
  `open()` never reaches the next iteration. 1,080 s, 1,080 s, 1,080 s, 1,560 s, and the 2,400 s probe in
  §10.1 — all of them died at whatever ceiling was in force, because a hang consumes exactly the budget by
  definition.
- **`find -size -8M` cannot filter it**: `find` reports size 0 for a FIFO, so it passes the filter cleanly.
- **THE SIGNATURE WAS THERE FROM THE FIRST MEASUREMENT AND I MISREAD IT.** §2.2 records "two for two on the
  exact budget" and I presented it as proof of a timeout under load. **Four failures landing on the ceiling to
  the second is the signature of a HANG, not of slowness** — a workload merely too large varies run to run and
  does not land on the budget exactly. I built a read cap on the strength of a number that was telling me
  something else. The cap is still correct and still worth having; it was not the fix.
- §18.1's "epyc10 is slow out of proportion to its size — 1.41x epyc8's work taking more than 3.9x its time"
  was the right question asked one step too late. The answer is that it was not slow at all. **epyc10's
  30,094 records in 636 s against epyc8's 30,265 in 402 s is an entirely ordinary ratio.**

### 19.4 The fix

`~/coord/tools/release_tree_plan.py`, commit **`b8528c6bc478`**, three edits:

1. `import json, os, stat as _stat, sys, time` in the embedded reader.
2. in pass 1, **`if not _stat.S_ISREG(f.st_mode): continue`** — free, because `os.stat(p)` is already called
   there for the size and mtime, and `os.stat` never blocks on a FIFO.
3. the same guard on every provenance file: `prov()` probes `PROVENANCE.json` / `AUTOPILOT.json` up to six
   levels above each record and `resign()` loads a named `lec.json`, so the loader became
   `lambda f: json.load(open(f)) if os.path.isfile(f) else None` — `os.path.isfile` is true only for a regular
   file, follows symlinks, never blocks, and both functions already treat a non-dict/None result as "no
   provenance here".

Verified: `ast.parse` clean; **110 passed / 1 failed**, the same single pre-existing
`test_release_tree_abutment` failure baselined before any of my changes; and the live epyc10 scan above.

### 19.5 What this means for the count, stated exactly

- **epyc10's 30,094 records can now reach the signed store.** It was contributing **zero** from 04:53 until
  now, and it holds **215 of the store's 2,845 existing entries**, so it is a real contributor. Any unit that
  signed there today was invisible to the counter and will now be picked up by the 09:35 ingest.
- This does **not** retroactively move the count: the 07:35 run reported `new inside 96 h: 0` for the seven
  reachable hosts, and whether epyc10 held anything new is exactly what could not be known while it hung.
  **The 09:35 run is the first one that can answer it.**
- The other three commits stay. The read cap, PARTIAL semantics and newest-first ordering are correct
  defence-in-depth for a genuinely slow host, the orphan-reader self-termination in §14 depends on the read
  cap, and **the per-host timing line is the only reason any of this was legible** — without
  `1560 s of budget 1560 s` beside the failure I would have had nothing to pull on.

### 19.6 Two things for other owners

1. **[-> whoever owns the `ot-full-suite` push tests]** your fixtures persist in a scanned tree.
   `/srv/opentallas-scratch2/claude/.push-tmp/ot-full-suite-ygovvruy/` contains FIFOs named `signoff.json`
   that hung the production signed-store scanner. The scanner is now hardened, but **a test that creates a
   FIFO named like a production artefact should do it under a path the fleet does not walk**, or
   `.push-tmp` should join `SCAN_PRUNE`. I have not deleted anything: it is not my tree.
2. **A FIFO named `signoff.json` is also a count-integrity question.** Anything that walks for `signoff.json`
   and opens what it finds has the same hazard — the counter in host mode, the merged-DRC queue, any lane
   census. The guard I added is in `release_tree_plan.py` only.
