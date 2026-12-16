# RT-PIN-TRUTH — does a merge to main ever reach a running job, and how would we know?

Lane RT-PIN-TRUTH. All numbers EXTRACTED unless marked ESTIMATE. Read-only on every other lane's tree, job and
ledger row; no process stopped, started or re-niced; no running job's environment changed.
Measurement window 2026-12-16 13:20–14:00 UTC (05:20–06:00 PST).

## Verdict

**No. As of 13:58 UTC, no merge made today has reached any job, and nothing in the tree could have told you so.**
`rt/current` has been frozen at `5bedadaebd82` since 02:48 PST because the hub's own promotion mechanism fails
every minute on a disk floor. Of 252 genuinely-running jobs fleet-wide, **0 are running a tool tree that contains
PR #81**, which merged five hours ago. Of 3,734 live kit copies of the file that PR changed, **0 contain the check**.

## (1) THE CHAIN, and where it stalls

```
main (GitHub)
  │  hub-only cut: ot-tools-sync sync|follow|catchup, from /srv/opentallas-scratch2/claude/mq1/repo on intel2
  │  STALL 1 — SILENT: hub rt dir under OT_RT_MIN_FREE_GB (100) → "nothing written". Logged only to
  │            ~/merge-queue/log and ~/.local/state/rt-hourly.log. No post, no flag, no lane sees it.
  ▼
rt/<sha12>   (the dir name IS main's commit prefix — see the invariant below)
  │  rsync to each host (OT_RT_HOSTS), then that host's own rt/current flip after its own smoke test
  │  STALL 2 — SILENT per host: host under OT_RT_HOST_MIN_FREE_GB (50) → "SKIPPED (low disk) ... stays on its
  │            old rt/current". The hub's rt/current flips ANYWAY, so the fleet is split until catchup repairs it.
  ▼
<host>:rt/current
  │  resolved ONCE, at unit start, into the unit's OT_TOOLSTALE_RT (ot-run rt_pin_sh)
  │  STALL 3 — BY DESIGN, and the big one: a long job keeps the tree it started on for ever. 931 live processes
  │            hold 46 different snapshots. Promotion can never reach a job already running.
  │  STALL 3b — SILENT AND DESTRUCTIVE: the pinned tree can be DELETED under a live job (43 processes, below).
  ▼
the job's own OT_TOOLSTALE_RT
  │  kit generation COPIES tool files out of that tree: dly_latch_sites.py:45
  │     shutil.copyfile(Path(__file__).with_suffix(".tcl"), kd / "dly_latch_sites.tcl")
  │  STALL 4 — SILENT: the kit's copy is frozen at generation time and never refreshed. Re-promotion does
  │            nothing for an existing kit; only regeneration does.
  ▼
what the EDA tool actually sources at /work/dly_latch_sites.tcl
```

Fifth path, outside the chain entirely, and the one no amount of promotion fixes:

```
STALL 5 — a systemd drop-in that repoints a unit at an out-of-repo fork.
  ~/.config/systemd/user/ot-sweep.service.d/50-markerguard.conf on ALL 8 HOSTS:
    ExecStart=/usr/bin/python3 -I %h/tools-patched/fleet-sweepguard-1214/fleet/ot_sweep.py ...
  fork md5 fe34d1bf326619e0a08e659bec923c82  vs  rt/current md5 7cd0890712d101b4da4e0876a5753338 — they differ.
  Merging and promoting tools/fleet/ot_sweep.py changes nothing until that drop-in is reverted. (Premise 5: CONFIRMED.)
```

Of the five, **four are silent**: 1, 2, 4 and 5 produce no post and no mark anywhere a lane reads. Only stall 3
is visible, and only to someone who already knows to read the job's own `OT_TOOLSTALE_RT`.

### The invariant that makes all of this checkable

An rt snapshot's directory name is the first 12 hex of the main commit it was cut from.
`rt/5bedadaebd82` = `main 5bedadaebd821df9e3eb4de877385273707e12d7`.

    NAMEINV manifests_examined=1599  name_is_main_prefix=1599  mismatch=0  unreadable=0   (epyc7 875, intel3 268,
    epyc13 210, intel2 246)

So a run record's own `rt_pinned` field already states which main commit that run is executing. Nothing in
`tools/` read that field before today (3 hits outside tests — all writers, no readers).

## (2) SNAPSHOTS AND PINS — the blast radius

Snapshots are cut by the **hub only** (intel2, from `mq1/repo`); hosts never cut, they receive rsync copies and
flip their own `rt/current`. Retention is **per-host** (`OT_RT_KEEP=10` newest + anything pinned + 48 h floor), so
the sets diverge:

| host | snapshots present | rt/current | contains PR #81 |
|---|---|---|---|
| epyc7 | 80 | 5bedadaebd82 | NO |
| epyc8 | 78 | 5bedadaebd82 | NO |
| epyc9 | 84 | 5bedadaebd82 | NO |
| epyc10 | 116 | 5bedadaebd82 | NO |
| epyc13 | 117 | 5bedadaebd82 | NO |
| epyc14 | 74 | 5bedadaebd82 | NO |
| intel2 (hub) | 132 | 5bedadaebd82 | NO |
| intel3 | 70 | 5bedadaebd82 | NO |

Union 156 distinct snapshots; **37 exist on exactly one host** (intel2 18, epyc10 5, epyc13 4, epyc7 3, epyc9 3,
epyc8 2, epyc14 1, intel3 1). Two of those host-unique snapshots are pinned by live work: `b5965366d2d7`
(48 processes) and `405611d6c212` (6) exist only on epyc8. **So yes — a job can pin a snapshot no other host
has, and "is fix F live" has a different answer per host. Any answer must name the host.**

Live processes carrying an `OT_TOOLSTALE_RT` (per-host `/proc` sweep; root-owned processes are not readable and
are excluded, counts given):

| host | procs scanned | environ unreadable | with a pin | distinct snapshots pinned |
|---|---|---|---|---|
| epyc7 | 2031 | 1550 | 190 | 8 |
| epyc8 | 1843 | 1270 | 73 | 6 |
| epyc9 | 1919 | 1281 | 40 | 8 |
| epyc10 | 1939 | 1415 | 182 | 8 |
| epyc13 | 1786 | 1298 | 163 | 5 |
| epyc14 | 1426 | 1202 | 91 | 6 |
| intel2 | 2409 | 1549 | 7 | 2 |
| intel3 | 1848 | 1517 | 185 | 7 |
| **total** | | | **931** | **46 distinct** |

Largest single pin: 113 processes on intel3 on `07ece47e1873`. **Every one of the 46 predates PR #81** — it
cannot be otherwise, since `rt/current` itself does.

### 43 live processes are running a tool tree that has been deleted

| host | processes | snapshots gone |
|---|---|---|
| epyc9 | 34 | 405611d6c212, 6e3787c702b5, 870d8792b87e, 65d27bcfd879, 25d7c5fe66d6, a993a6c8931b, 3ffa05900876 |
| intel3 | 6 | bd39f6f2fcab, 8cf29dcab067 |
| epyc8 | 3 | 870d8792b87e |

These are real kit stages 6–7 days old, and the deleted path is the script they are executing:

    1295008  pin=870d8792b87e  age=7-02:36:15
      bash /srv/.../S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t44__clf6cf8492/kit/gen/run_kit_stage1.sh
    1295012  pin=870d8792b87e  age=7-02:36:15
      /usr/bin/bash /srv/opentallas-scratch2/claude/rt/870d8792b87e/tools/die_plan/stage2_queue.sh ...
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^ this directory does not exist on epyc9

They survive only because bash already holds the script; the next tool they source will fail. `ot-tools-sync`
prune has a `pins_live` guard exactly to prevent this ("PRUNE pins_live 14 rts"), so the deletions most likely
came from a cleaner that does not honour rt pins. Candidates, not yet distinguished (ESTIMATE as to which):
the patched `ot_sweep.py` fork (stall 5), `auto_clean_hub.py`, `fleet-objtrim`, `disk-monitor.sh --reclaim`, or a
manual reclaim. **I have not touched them — resume never restart. This needs an owner.**

## (3) DID THE HOURLY SYNC ACTUALLY RUN? — watched live, not inferred

`~/bin/rt_hourly_sync.sh` exists only on intel2 (`crontab` line 50, `40 * * * *`). It is not the only promoter:
`ot-tools-follow.timer` fires **every minute** and `ot-tools-catchup.timer` every 5 minutes.

Today on the hub: **16 `rt/current` flips, all between 00:17 and 02:48 PST. None since.** 9 of the 16 were
partial — a host under the 50 GB floor kept its old tree while the hub flipped anyway:

    02:48:53  epyc8   SKIPPED (low disk) 34 GB free < 50 GB — caught up 03:28:32 (+40 min)
    02:48:53  intel3  SKIPPED (low disk) 46 GB free < 50 GB — caught up 05:03:35 (+2 h 15 min)

The host-floor skip self-heals via `catchup`, with a 40 min – 2 h 15 min lag during which hosts run different
tool trees. **The hub floor does not self-heal.** Since 04:30:33 PST, every attempt has failed:

    2026-12-16 04:30:33 SYNC FAILED ... 99 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 1)
    ... 57 timestamped failures and climbing, one per minute ...
    2026-12-16 05:57:51 SYNC FAILED ... 79 GB free < 100 GB (OT_RT_MIN_FREE_GB); nothing written (pruned 0)
    systemctl --user status ot-tools-follow.service → Active: failed

**The :40 run, watched as COORD asked** (fired on time, PST = UTC minute):

    2026-12-16 05:40:02  sync 5bedadaebd82 -> c55b044823ac811379a9da3f6e8e8dcd23a3fb1a
    2026-12-16 05:40:11  SYNC PRUNE refs: 120 names (...)
    2026-12-16 05:40:13  SYNC PRUNE pins_live 14 rts (file age 351s)
    2026-12-16 05:40:15  SYNC FAILED RuntimeError: /srv/opentallas-scratch2/claude/rt: 86 GB free < 100 GB
                         (OT_RT_MIN_FREE_GB); nothing written (pruned 0)

Answers to the three questions: it **fired**; it **did not promote**; it **never reached the host stage at all**,
so no host was skipped for the 50 GB floor this time; and **no snapshot carrying #81 or #87 was created**.
`rt/current` is still `5bedadaebd82` and `readlink` is unchanged.

**How many hosts are currently skipped for the host floor: zero** — every host now has ≥ 79 GB. The blocker is
the hub's own 100 GB floor, and the hub is **losing** space: 99 → 93 → 86 → 80 → 79 GB over 90 minutes. It needs
≈ 21 GB freed and will need more by the time anyone acts. Until then **no merge can reach any host, ever.**
Not my lane to clear; flagging it as the single blocking item.

### Correction to a COORD measurement

COORD read intel2's rt directory at 13:36 UTC as holding only `current`, `5bedadaebd82`,
`5bedadaebd82.manifest.json` and `history.log` — one snapshot. That is `ls -1t | head -4`:

    $ cd /srv/opentallas-scratch2/claude/rt && ls -1t | head -6
    history.log
    current
    5bedadaebd82.manifest.json
    5bedadaebd82
    89366b2ad51f.manifest.json
    89366b2ad51f
    $ ls -1 | wc -l
    664
    $ find . -maxdepth 1 -mindepth 1 -type d | wc -l
    133

664 entries, 133 snapshot directories. A time-sorted truncated listing, read as the whole directory. COORD's
*conclusion* — that the rt tree is per-host with different retention — is right, and confirmed above; the
one-snapshot reading is not.

## (4) THE WORKED EXAMPLE — PR #81, traced to every host

PR #81 (`f691df88af056fe8541617e7d7f442e16685b5ee`, merged 2026-12-16T12:59:37Z) adds `ot_dly_site::validate`,
a pre-spread seat check. Blobs at the merge: `dly_latch_sites.tcl` 17,881 B (`a6a14998`), up from 12,696 B
(`6ca9079f`) at the parent `d6b9851bd38e`.

Judged by **calling the real predicate on the real artifact**: PR #81's own
`test_dly_latch_sites_seats.py`, which mocks odb in `tclsh` and sources the tcl under test, run against each
tree's own copy via a symlink. Harness controls first, so the check can tell the three outcomes apart:

    PIN /tmp/rtctl/head         SIZE=17881  VERDICT=HAS-VALIDATE  (8 passed)
    PIN /tmp/rtctl/parent       SIZE=12696  VERDICT=NO-VALIDATE   (8 failed)
    PIN /tmp/rtctl/doesnotexist SIZE=absent VERDICT=FAIL-NO-TREE

**rt snapshots, all 8 hosts, every snapshot on each:**

| host | snapshots examined | HAS-VALIDATE | NO-VALIDATE | no such file |
|---|---|---|---|---|
| epyc7 | 81 | 0 | 81 | 0 |
| epyc8 | 78 | 0 | 77 | 1 |
| epyc9 | 84 | 0 | 82 | 2 |
| epyc10 | 117 | 0 | 117 | 0 |
| epyc13 | 118 | 0 | 118 | 0 |
| epyc14 | 74 | 0 | 74 | 0 |
| intel2 | 133 | 0 | 128 | 5 |
| intel3 | 71 | 0 | 70 | 1 |
| **total** | **756** | **0** | **747** | **9** |

(The lane brief's "0 of 104 snapshots on epyc13" is right in substance; the count here is 118 on epyc13 because
I counted every snapshot directory, including those under `scratch3/rt-data`.)

**`rt/current`, all 8 hosts:** `SIZE=12696 main=5bedadaebd821df9e3eb4de877385273707e12d7 VERDICT=NO-VALIDATE`
on every one — byte-for-byte the pre-merge blob.

**Kits.** Every live kit copy of `dly_latch_sites.tcl`, grouped by content hash (byte-identical ⇒ identical
behaviour) and judged once per class by the same real predicate:

| host | kit copies | classes | HAS-VALIDATE | NO-VALIDATE | unreadable/empty |
|---|---|---|---|---|---|
| epyc7 | 757 | 5 | 0 | 756 | 1 |
| epyc9 | 527 | 4 | 0 | 527 | 0 |
| epyc13 | 1285 | 5 | 0 | 1285 | 0 |
| epyc14 | 592 | 5 | 0 | 592 | 0 |
| intel2 | 504 | 5 | 0 | 504 | 0 |
| intel3 | 69 | 4 | 0 | 69 | 0 |
| **total (6 of 8)** | **3734** | 5 distinct | **0** | **3733** | **1** |

epyc8 and epyc10 did not finish — the filesystem walk exceeded 2400 s on both. **Coverage is 6 of 8 hosts; I am
not reporting a fleet total as if it were complete.** The 5 content classes are 8184 / 10650 / 10847 / 11280 /
12696 bytes. The newest kit copy in the whole census was written **2026-12-16 13:32 UTC — 32 minutes after #81
merged — and carries the 10,650-byte version**, older even than `rt/current`'s 12,696. So kit generation is
running from trees older than `rt/current`, a sixth lag on top of the five above.

**What still has to happen for one real kit to get the check:**

1. free ≈ 21 GB on intel2's `/srv/opentallas-scratch2` (the only blocking item; currently going the wrong way);
2. one `ot-tools-follow` tick succeeds and cuts `rt/<sha12>` for a main head containing `f691df88af0`;
3. that snapshot rsyncs to the host and its `rt/current` flips — per host, and a host under 50 GB keeps its old
   tree while the hub moves on;
4. a kit is **generated afresh** from that tree (`shutil.copyfile`); existing kits never pick it up;
5. that kit reaches its place stage, where `face_flops_release.tcl` now sources `ot_dly_site::validate`.

Typical elapsed once step 1 clears (ESTIMATE from today's logs): step 2 ≈ 2 min, step 3 ≈ 3–30 s per host but
**40 min – 2 h 15 min for a host under the floor**, steps 4–5 gated on the wave's own cadence. Jobs already
running are never reached at all — they must finish or be relaunched.

## (5) THE OBSERVABILITY FIX — PR #107 (open, NOT merged)

https://github.com/bojieli/OpenTallas/pull/107 · branch `claude/fix-live-rt-pin-query-1216` · commit `a86a834f61`

`tools/fleet/fix_live.py` turns two hours of archaeology into one command, using data the fleet already
records and nobody read — `rt_pinned` in each `ot-status` run record, plus the name-is-the-commit invariant.

    tools/fleet/fix_live.py --fix <commit> [--hosts h1,h2] [--run SUBSTR] [--running-only] [--json]

Per run: `LIVE` (fix is an ancestor of the run's main commit) / `NOT-LIVE` (it is not — no re-promotion will
change that) / `GONE` (the pinned tree no longer exists on that host, so promotion cannot reach it; it needs a
relaunch) / `UNKNOWN` (no pin, or a commit this clone lacks). Never `LIVE` on a guess. The answer is per host,
as COORD required, because the tree is per host.

The worked example, answered in one line against all 8 hosts:

    $ tools/fleet/fix_live.py --fix f691df88af0 --hosts epyc7,epyc8,epyc9,epyc10,epyc13,epyc14,intel2,intel3 \
        --running-only
    fix f691df88af05: GONE=28, NOT-LIVE=188, UNKNOWN=36  (examined 252 run(s) of 174560 record file(s)
    [epyc7:11079 epyc8:11467 epyc9:11338 epyc10:10905 epyc13:8465 epyc14:708 intel2:120239 intel3:359];
    0 unreadable; 9264 record(s) say running with no live client)

Zero LIVE, ~40 s.

Two defects designed out, both of which I hit while building it:

- **A record says `state=running` until its client finalises it, and a client that dies hard never does.** My
  first version trusted the record and reported 864 runs on deleted tool trees where only 43 processes were
  actually alive — the same vacuous-check defect this lane exists to catch. `--running-only` now reads the pid
  and `pid_start` for real, and the stale count (9,264) is reported as its own number instead of being folded
  into the answer.
- **An empty or unmatched record set exits 2, not 0**, saying "nothing to check is not a pass". Every row reports
  the size in bytes of the record it read.

15 tests in `tools/fleet/test_fix_live.py`, each calling the real predicate against a real git repository and
real record files. **15 fail with only `fix_live.py` removed (the main state); 15 pass on the branch head.**

### What PR #107 does NOT fix, and what should follow

`fix_live.py` answers the question for **runs**. It does not answer it for **kits** (stall 4) or for
**drop-in-repointed units** (stall 5), and it cannot make a promotion happen. Recommended follow-ups, each its
own lane:

1. **The hub disk floor is the single blocking item.** ≈21 GB on intel2 `/srv/opentallas-scratch2`, falling.
   No merge reaches any host until it clears. Worth considering whether `ot-tools-follow` should post to the
   review queue after N consecutive floor failures — right now 57+ failures produced no signal anywhere a lane reads.
2. **Record the generating rt in every kit.** `dly_latch_sites.install()` and its peers should write the
   source snapshot beside the copy, so a kit can be asked the same question. The convention already exists in
   one place (`kv_r6_refloor_1204@5bedadaebd82`) and is not applied generally.
3. **A drop-in census.** Every `~/.config/systemd/user/*.d/*.conf` that replaces an `ExecStart` pointing at
   `rt/current` is a merge that reaches nothing. `ot-sweep` is one on all 8 hosts; nobody has counted the rest.
4. **An owner for the 43 stranded processes**, and for whichever cleaner ignores rt pins.

## Premise check

| premise | verdict |
|---|---|
| 1. `rt/current` is a symlink to `5bedadaebd82` | **CONFIRMED**, on all 8 hosts |
| 2. a live job pinned `rt/89366b2ad51f`, a third tree; two jobs can run different trees | **CONFIRMED and widened**: 46 distinct pinned snapshots, 931 processes; `89366b2ad51f` still pinned by 9 processes on epyc14 |
| 3. `rt_hourly_sync.sh` at minute 40, skips hosts under 50 GB | **CONFIRMED**, and incomplete: `ot-tools-follow` (1 min) and `ot-tools-catchup` (5 min) also promote, and the hub's own 100 GB floor — not the host floor — is what is blocking today |
| 4. 0 of the epyc13 snapshots have `validate`; `rt/current` predates the merge; kits copy the file | **CONFIRMED**, fleet-wide: 0 of 756 snapshots, 0 of 8 `rt/current`, 0 of 3,734 kit copies |
| 5. an `ot_sweep` drop-in on all 8 hosts points at an out-of-repo fork | **CONFIRMED**; the fork's md5 differs from `rt/current`'s |

One correction to the brief: the stall is **not** primarily the minute-40 cron or the 50 GB host floor. It is the
**hub's own 100 GB floor**, which fails a promotion attempt every single minute and produces no signal any lane reads.

## ADDENDUM (COORD question, 2026-12-16 ~14:00 UTC): what moves the wave rt pin

**`kit_wave_state.json` does not pin an rt for launching.** There is no rt field in it. The 58 occurrences of
`ac15acf1d7e8` are in `repeat_ledger/<key>/inputs/tools` (25 rows) and `.../att[]/inputs/tools` (33 attempt
sub-records): the REPEAT-STOP signature of the tools tree a FAILED attempt ran on, read only by
`_digest_of()` / `digest_changed()` to decide whether a retry would rebuild the same thing.

- All 25 rows are **s81**, keys `s81|...@33aebeb712`. None is `qwen_kvsys`, so they cannot be the cause of the
  KV failures.
- 24 of 25 are already terminal: 11 `BLOCKED-PLAN` (preflight FAIL_PREFLOOR / KIT_PREFLIGHT), 10 `BLOCKED-CAP`
  (6-24 attempts). **All 25 have `item_rows=0` - zero live work.**
- A stale value there **releases** retries rather than blocking them: `digest_changed()` treats a tools mismatch
  as a changed input, which lifts the DESIGN-SAME-INPUT refusal. Advancing it would make retries *less* available.
- `ac15acf1d7e8` was **cut 2026-12-03T09:55:33-08:00** (its manifest's own `made` field; COORD independently
  confirmed it from the snapshot's newest internal source file). It is **13 days stale, not 7**. The 12-09 that
  COORD and I both used earlier was the rt directory's mtime on one host - when the snapshot LANDED there, not
  when it was cut. A directory mtime is not a cut date, and on a tree that gets rsynced it never will be.

### What actually pins a launch's tools tree

```
rt_tools_fields(cfg, die)
  -> scheduler_rt()        = Path(__file__).resolve().parents[2] of the RUNNING kit_wave.py
                             (three different rts are executing kit_wave.py on the hub right now)
  -> bind_rt_follow()      = may move the base BACK to the rt the bind's stamp fits (T1 / BIND-GEN-TOOLSKEW
                             11-22), or keep the base and pin the bind's generator FILES forward (BIND-PIN-1124)
  -> overridden by d["gen_tools_pin"], or disabled by opt(cfg, die, "tools_from_rt") is False
```

Per-die config (`~/coord/autopilot/kit_wave.json`, 5,286,407 B): every die has `gen_tools_pin=None`;
`qwen_kvsys` has `tools_from_rt=True`, `kit_rtl.mode=bind`, `bind_out=/srv/.../REFLOOR-KV/gate4/bind`
(whose `bind_tool.json` has an EMPTY `tools_sha`, so the fit is by generator hashes).

Called for real from the rt/current scheduler, `bind_rt_follow` moves **nothing**:

    BINDFOLLOW scheduler_rt(.../rt/5bedadaebd82) = ('.../rt/5bedadaebd82', '5bedadaebd821df9e...')
    hbm / qwen_compute / qwen_kvsys / s81 / s81_head  ->  tools_rt=5bedadaebd82  gen_pins=False

### The real pin: each private spec's own `tools_rt`

From `~/coord/autopilot/private_specs/KV-PV-REBUILD/qwen_kvsys_kv3_pv_v1_1216055132/`:

    spec.json:  tools_rt  = /srv/opentallas-scratch2/claude/rt/ac15acf1d7e8
                tools_sha = ac15acf1d7e89a0586bfa2cd333e0b99fa3d60a4
    gen.log:    $.partition_types.kv3_hg.clock: unknown key 'die_bays_macro_halo_um'
                $.partition_types.kv3_hg_v1__r889141819.clock: unknown key 'die_bays_macro_halo_um'
    launch log: 13 x rt/ac15acf1d7e8, 1 x rt/5bedadaebd82

Census of every private spec on the hub (5,428 specs, 37,962,894 B read, 0 unreadable):

| specs | tools_rt | schema.py | halo verdict | dies |
|---|---|---|---|---|
| 592 | ac15acf1d7e8 | 355,556 B | **REJECTS** | s81 538, qwen_kvsys 54 |
| 188 | 7c67033baee2 | 335,910 B | **REJECTS** | qwen_compute 188 |
| 30 | 07ece47e1873 | 376,243 B | accepts | qwen_kvsys 30 |
| 200 | (no tools_rt) | - | - | tree uses its own tools |
| rest | 30+ other shas | absent here | FAIL-NO-TREE-HERE | - |

**780 specs pin a halo-rejecting snapshot, 54 of them KV** - not 58 ledger rows. **8 live processes** are
running against such a spec right now, matching the 8 dead KV rebuilds. Specs with this pin are **still being
created**: newest `qwen_kvsys_kv3_pv_v6n_1216060006` at 2026-12-16 06:00 PST.

The halo verdict is judged by calling each snapshot's OWN `schema.validate_structure` on a plan that sets
`clock.die_bays_macro_halo_um` - the real predicate on the real artifact, with an absent tree reported
FAIL-NO-TREE and never "accepts":

    rt/current     schema.py=376897B                               ACCEPTS-HALO-KEY
    ac15acf1d7e8   schema.py=355556B cut=2026-12-03T09:55:33-08:00 REJECTS-HALO-KEY  [$.partition_types.kv3_hg.clock: unknown key 'die_bays_macro_halo_um']
    5bedadaebd82   schema.py=376897B cut=2026-12-16T02:46:36-08:00 ACCEPTS-HALO-KEY
    07ece47e1873   schema.py=376243B cut=2026-12-15T18:54:32-08:00 ACCEPTS-HALO-KEY
    73fa940c966d   schema.py=376243B cut=2026-12-15T21:07:50-08:00 ACCEPTS-HALO-KEY
    89366b2ad51f   schema.py=376897B cut=2026-12-16T02:37:05-08:00 ACCEPTS-HALO-KEY
    doesnotexist00 TREE=absent                                     FAIL-NO-TREE

### The skew warning names the wrong half - COORD is right

The newest KV specs state their own provenance:

    rt_from = "wave rt ac15acf1d7e8 + 3 generator(s) pinned from the bind's rt 5bedadaebd82
               (relay_depth.py, reset_port_relays.py, reset_tree.py)"

The **bind is already on rt/current**; the **base tree is the wave rt `ac15acf1d7e8`**, and `bind_pins()` pins
only those three generator files forward onto it. `schema.py` is not among them, so a rebind cannot clear this.
`KW_BIND_PIN_SKEW_SUMMARY`'s "clear by a rebind on rt/current" points at the component that is already current.
I doubted COORD's reading at first; the provenance string settles it in COORD's favour.

Provenance of the 780: 672 inherited (no `--rt`, no `rt_from`), 78 "wave rt ac15acf1d7e8 (fits the bind stamp)",
30 with forward generator pins. **None** was a lane's declared `--rt`.

### Can the pin be advanced, and is it blocked behind the promotion failure?

**Not blocked.** `5bedadaebd82` already exists on all 8 hosts and already accepts the key, so advancing needs no
new promotion and does not wait on the hub disk floor. It is safe for these rows: the 25 ledger rows have zero
live work, and the 8 live processes are already failing at gen, so there is nothing in flight to invalidate.

**RETRACTION (COORD, measured ~14:15 UTC): my second remedy was wrong and would have shipped as a vacuous fix.**
I recommended "have the KV-PV-REBUILD driver invoke rt/current's kit_wave.py instead of a hardcoded snapshot
path". The KV lane made that change and produced the before/after, which disproves it:

    kv3_pv_v6n_1216060006   driver on rt/5bedadaebd82, no --rt   -> spec tools_sha ac15acf1d7e8  (stale)
    kv3_pv_v3_1216054746    driver on rt/5bedadaebd82, no --rt   -> spec tools_sha ac15acf1d7e8  (stale)
    kv3_pv_v3_1216060154    driver on rt/5bedadaebd82, WITH --rt -> spec tools_sha 5bedadaebd82  (current)

All three were created by a driver already running out of the CURRENT snapshot. `scheduler_rt()` resolved to the
current snapshot in all three and the spec still recorded the stale one; only the explicit `--rt` changed it.
**The driver change would have closed 0 of the 54 and looked like it worked** - precisely the defect class this
lane exists to catch, and I produced one. My error was inferring the carrier from `scheduler_rt()`'s definition
instead of measuring it; the provenance string "wave rt ac15acf1d7e8" names the value, not where it came from.
The driver change is still worth keeping (it removes one stale path), but it is not the fix.

**The real carrier is the item's src-tree gen pin.** `private_rt_fields`' own docstring gives the precedence,
verified verbatim in `rt/current/tools/autopilot/kit_wave.py:10235`:

    """... private-spec --rt SHA = the declared rt/<sha12> snapshot whose tools/ + physical/common_flow this
    private kit runs (gen, kit_rtl, every stage), instead of the scheduler's rt or the item's src-tree gen pin."""

The pin rides with the tree, and the composed launch tree carries it in its own directory name. Confirmed on the
gen hosts, including the exact pin hash:

    epyc7   /srv/opentallas-scratch2/claude/S81-DIE-BIND-LANE/rt_tools_launch/ovl2@ac15acf1d7e8+pin7312dd8a1d06
    epyc13  /srv/.../FLEET-OPS-R5-HDLYSEAT/trees/rt_tools_launch/s81_hdlyseat_src@ac15acf1d7e8+pin7312dd8a1d06
    epyc9   /srv/.../S81-INT-R3/formG/rt_tools_launch/source_s81_formG2f_col3pg_25fb_1201@ac15acf1d7e8+pinb810ae6363ed

Every spec built against such a tree inherits the stale snapshot whatever rt the driver uses. Note the KV die's
own config does NOT carry it: `item_inputs[kv3_pv_*].gen_tools_pin` is `null` for all 27 entries and their `src`
is `kv-int-r4/c2/gate_lockup_1130/kv_pvrx_pub_1201`, while the failing specs' `src` is the KV-AREA varF8 view
tree the lane passes in. So the pin travels with the tree handed to `private-spec`, not with the die config.
(What I did NOT establish: the precise file inside the view tree that records it - no file under that tree on
intel2 names `ac15acf1d7e8`, and the composed launch trees live on the gen hosts. COORD's before/after is the
decisive evidence, not my inference.)

**The two remedies that actually work:**

1. pass `--rt <current>` at spec creation - what the KV lane's twelve specs now carry. Closes the specs it is
   applied to and nothing else.
2. **repoint the view tree's own gen pin.** This closes the 54 (and the 538 s81) at source. It belongs to
   whoever owns that tree - **KV-AREA** for the KV view tree - and NOT to the driver owners. Route it there with
   the precedence line and the `@ac15acf1d7e8+pin...` directory name as the evidence.

**Owners:** the gen-pin code path is lane **FORMG-GEN-PIN** (`rt_tools_fields` credits "FORMG-GEN-PIN 12-16,
guarded pin gaps", and `~/coord/lanes/posts/FORMG-GEN-PIN.md` names `ac15acf1d7e8`); tell them plainly that the
driver change is worth keeping and is not the fix. The view-tree repoint is **KV-AREA**'s. Making
`KW_BIND_PIN_SKEW_SUMMARY` name the stale component belongs in `kit_wave.py` and is FORMG-GEN-PIN's.

### What this adds to the observability deliverable

`fix_live.py` (PR #107) already answers the run half per host: for these KV runs it reports
`NOT-LIVE ... main=ac15acf1d7e8`, naming the base commit rather than pointing at the bind. The gap it does not
close is the *spec* half - a spec's frozen `tools_rt` is the thing that needs the same treatment, and the
natural next step is `fix_live.py --specs`, reading `private_specs/**/spec.json` the way it now reads run
records. That is one function, and it would have turned today's KV misdiagnosis into one line.

## `--specs` (PR #107 commit 2c3864815a, COORD-requested after the retraction)

A run record cannot answer for a spec, so `fix_live.py` now reads the spec too.

    tools/fleet/fix_live.py --fix <commit> --specs [--hosts h1,h2] [--run SUBSTR] [--json]

Against the hub, for `0d319c939e46` (2026-12-10 01:07 UTC - the commit that added
`clock.die_bays_macro_halo_um` to `schema.py`, found with `git log -S`):

    fix 0d319c939e46: GONE=4206, LIVE=132, NOT-LIVE=920, UNKNOWN=200
      (examined 5458 private spec(s) of 5458 found [intel2:5458]; 0 unreadable)

**The cross-check that matters.** All 592 specs pinning `ac15acf1d7e8` read NOT-LIVE, all 188 pinning
`7c67033baee2` read NOT-LIVE, and exactly **54** of the 592 are `qwen_kvsys`. That reproduces, to the unit, the
census above - which was taken by a completely unrelated method (loading each snapshot's own
`tools/die_plan/schema.py` and calling `validate_structure` on a plan that sets the key). Two independent methods
agreeing is the point; either alone is an inference, which is the mistake that produced the retracted remedy.

Behaviour, with the day's lessons built in:

- a spec with no `tools_rt` runs the tree's own tools, so no rt snapshot answers for it: **UNKNOWN, never LIVE**;
- a spec naming a pruned snapshot is **GONE**, and the row says that materializing it or repointing the pin -
  not a promotion - is what reaches it;
- `--running-only` is **refused** for `--specs` rather than ignored: a spec has no client process, and silently
  dropping the flag would answer a different question than the one asked;
- every row carries the spec's size in bytes and its `die/item`; an empty or unmatched spec set exits 2.

Tests: 22 total (was 15). With `fix_live.py` reverted to the previous commit `a86a834f61` and the test file
untouched: **8 failed, 14 passed**; restored: **22 passed**.

### Verification of the pushed branch

`git archive origin/<branch> -- <path> | tar -xO` could not complete on this workstation: the local clone is
`--filter=blob:none` (a full clone is barred here - root hit 0 bytes twice today) and the tree walk times out
against the promisor remote, while the build hosts have no outward GitHub access. Reporting that rather than
quietly substituting a weaker check. The pushed content was verified three other ways, all agreeing:

    git show origin/claude/fix-live-rt-pin-query-1216:tools/fleet/fix_live.py      | wc -c  -> 19514
    git show origin/claude/fix-live-rt-pin-query-1216:tools/fleet/test_fix_live.py | wc -c  -> 16023
    gh api .../contents/<path>?ref=<branch>  -> same sizes; ?ref=main -> 404 for both paths
    both files taken FROM THE PUSHED REF into a clean directory and run  -> 22 passed

### Two lessons this lane is handing on

1. **A directory mtime is never a cut date on a tree that gets rsynced.** The "12-09" that COORD and I both
   repeated for `ac15acf1d7e8` was the rt directory's mtime on one host - when the snapshot LANDED, not when it
   was cut (2026-12-03T09:55:33-08:00, from its manifest's own `made` field and confirmed from its newest
   internal source file). 13 days stale, not 7. The same reasoning error clears load-bearing directories read as
   "idle 7 days".
2. **Do not replace a disproved inference with a second inference.** I inferred the stale pin's carrier from
   `scheduler_rt()`'s definition, recommended a remedy, and a before/after disproved it. The correction names
   what measurement showed and stops there: I did NOT establish which file inside the view tree records the pin,
   and I say so rather than guessing again.
