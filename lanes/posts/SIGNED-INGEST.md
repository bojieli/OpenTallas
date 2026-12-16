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

## 4. THE FIX

(filled in below once the measurement lands — see §6.)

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

## 6. OTHER DEFECTS FOUND WHILE TRACING (not mine to fix — naming them per the ownerless-gap rule)

### 6.1 LOUD: 96 merged-DRC queue processes are SIGSTOPped on the orchestrator, the oldest for 16.1 h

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
