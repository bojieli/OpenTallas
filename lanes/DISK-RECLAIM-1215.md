# DISK-RECLAIM-1215 (OPS, intel3 0 bytes / epyc14 below floor)

Lane: fresh COORD lane, 2026-12-15/16 UTC. Supersedes nothing; documents the disk work that an
earlier review found undocumented.

## Headline

**Nothing was deleted on either host, because under the sanctioned `ot-delete` guard there is
currently nothing deletable on either host.** Measured, not assumed: a full per-entry census of
every lane entry on both scratch roots, classified by the guard's own first refusal reason.

**The retention window the owner decided to shorten is not what is holding intel3.** On intel3 the
keep-marker holds 21 GB of 3.3 TB (0.6 %). On epyc14 it holds 179 GB, which *is* material there.

## Before / after (absolute free, /srv/opentallas-scratch2)

| host | before | after | freed |
|---|---|---|---|
| intel3 | 304 KB (0 at COORD's reading) | 304 KB | 0 |
| epyc14 | 99 G | 99 G | 0 |

No guard alerts were raised; the counted-db pending set (counted units whose DB is not yet in
`exported_records.txt`) is **0** on intel3, so no counted-db WARN was anywhere near being hit.

## Census: where the bytes actually are

Method: for every `<root>/claude/<lane>/<entry>`, take `ot_delete_guard.refuse()`'s first refusal
(falling back to the patched sweep's `marker_below`), then `du -sx`. Same classes the sweep logs.

The census was run with `OT_GUARD_RECENT_MIN` unset, i.e. the stock **15-minute** blind-spot window,
whereas intel3's live timer runs with the `recent24h.conf` **1440-minute** one. The census is
therefore strictly *more permissive* than the live sweep and still finds 0 deletable entries, so
shortening that drop-in back towards 15 min would buy nothing measurable: intel3's 28.2 GB of
`recent-write` entries were written within the last 15 minutes, not merely within 24 h.

intel3 (3.3 TB used):

| class | n | GB | biggest |
|---|---|---|---|
| fleet-live | 10 | 1588.3 | MERGED-DRC/out 947.7, MERGED-DRC/rec 604.7 |
| sealed | 1 | 922.8 | kw43-wave-1109n/runs |
| local-live | 42 | 807.3 | COL-CREDIT/cfg7 203.0, CODEX-VISUAL-1212/r8 131.5 |
| recent-write | 10 | 28.2 | |
| INFRA (skipped) | 3 | 22.0 | |
| marker_below | 9 | 21.0 | HEAD-DRC-A/hd_st_turn 13.0 |
| small (<2 GB) | 1 | 0.6 | |
| **DELETABLE** | **0** | **0** | |

epyc14 (6.8 TB used):

| class | n | GB | biggest |
|---|---|---|---|
| local-live | 65 | 4514.4 | DIE-QC/qc8r 2985.7, CODEX-VISUAL-1212/r8 468.1 |
| sealed | 1 | 2042.4 | kw43-wave-1109n/runs |
| marker_below | 127 | 178.9 | |
| INFRA (skipped) | 3 | 109.1 | |
| fleet-live | 10 | 62.4 | |
| small (<2 GB) | 49 | 12.7 | |
| **DELETABLE** | **0** | **0** | |

## The real retention mechanism (traced, with its real numbers)

Not a 24 h window, and not in this repo. The chain is:

1. **`intel2:~/bin/keep_renew.py`**, driven by `~/bin/keep_renew_all.sh --apply` from the hub
   crontab **every 10 minutes** (`*/10 * * * *`), pushed to each build host over ssh stdin.
   - renews any marker that is expired / wrong-format / `<6 h` to expiry to **`now + 47 h`**;
   - adds a **`now + 30 h`** marker to any lane-root entry whose dir mtime/ctime is `< 24 h` old
     (that is the `[FLEET keep_renew: new lane-root entry < 24 h, auto marker]` text — the 24 h is
     the *eligibility test*, the marker itself is 30 h);
   - adds a `now + 47 h` marker to any entry of a `CRIT` lane (DIE-QC, COL-CREDIT, PLACE-KV,
     SIGN-QC-HEAD, LAYERS2, ... 21 lanes) that was written in the last **48 h**;
   - "written" = `recently_written()`, any file within 3 levels modified in the last **48 h**.
   Net effect: anything still being worked on carries a **perpetually rolling 47 h hold**, renewed
   six times an hour. `ot_delete_guard.KEEP_MAX_S` caps a marker at 48 h past its own mtime, which
   the 10-minute renewal defeats by design.
2. **`ot_delete_guard.keep_marker_refusal()`** reads exactly one marker: `<entry>/.ot-keep-until`
   (or `<lane>/.ot-keep-until`, 7 days via `ot_sweep.LANE_KEEP_MAX_S`), with a free-disk floor of
   `OT_GUARD_KEEP_FLOOR_GB` (**20 GB** in rt/current).
3. On **both** intel3 and epyc14 the sweep timer does *not* run rt/current. An
   `ot-sweep.service.d/50-markerguard.conf` drop-in (OPS-LANE 12-14, COORD B1) points
   `ExecStart` at `~/tools-patched/fleet-sweepguard-1214/fleet/ot_sweep.py`, which adds
   `marker_below(cp, depth=4)`: an entry is refused if **it or anything up to 4 levels below it**
   carries a live marker, **with no disk floor at all**. That is the `keep marker (no floor)` class
   in the sweep log (58 on intel3, 183 on epyc14). It is much broader than the stock rule.
4. intel3 additionally carries `recent24h.conf` drop-ins on ot-sweep / ot-wave-retire /
   ot-store-gc / ot-disk-autoprune setting `OT_GUARD_RECENT_MIN=1440` — the 15-minute
   blind-spot window becomes **24 h** there (FLEET 12-09, after intel3 lost PLACE-S81-SVC/kits).

## Why the hourly cleaners free nothing

- `ot_wave_retire.py` only walks `kw*-wave-*/runs/*/kit-wave/<die>/<plan>/{items,private}`; its
  `classify()` is a hard-coded `delete-candidate`, so its `kept:{guard:N}` is entirely ot-delete.
- `ot_sweep.py` only ever evaluates **one entry per lane** (`<lane>/<entry>`), e.g. `MERGED-DRC/out`
  as a single ~950 GB unit. It never looks inside `out/drc/<job>` or `rec/<job>`.

## PR #15 does not free anything — measured

PR #15 (`claude/mdrc-job-level-retire-1215`, `ot_mdrc_retire.py`) walks the per-job dirs one level
below the sweep, on the premise that "the lane-level marker never applies to it". The premise is
right about the *marker* and wrong about the *outcome*: `live_usage_refusal()` and
`fleet_refusal()` are **ancestor-based** (`live_dir_above`), and the fleet live list contains the
bare lane dir:

```
intel3:~/.local/state/ot-delete-guard/fleet_live.txt
  109: /srv/opentallas-scratch2/claude/MERGED-DRC          <-- refuses every entry beneath it
  112: /srv/.../MERGED-DRC/out/drc/qwen_kvsys__kv3_hgi_v2__cl2862d491__1bf7cf00   <-- correct granularity
```

Direct evidence, one recorded job dir, guard from rt/current:

```
$ ot-delete --dry .../MERGED-DRC/out/drc/qwen_compute__coll_core__272454ab
SKIP ...: inside a directory a running ot-run client or container on another host names:
          /srv/opentallas-scratch2/claude/MERGED-DRC
```

Every `out/drc/<job>` and `rec/<job>` is refused this way for as long as any job in the fleet names
the lane dir — i.e. permanently, at 12-27 jobs/hour. Exhaustive check: all **151** durably-recorded
`out/drc` candidates on intel3 (276.4 GB) were put through `ot-delete --dry` individually.
**0 pass** — 149 refused by the fleet-live lane-dir ancestor, 2 by a local live process. An `--apply`
pass was also started on intel3 and deleted nothing before it was stopped; the exhaustive dry check
above, not that pass, is the evidence.

Second, smaller defect found while proving the above: the tool **blocks itself**. It passes
`--lane-root /srv/.../MERGED-DRC` on its own command line, `live_text()` scrapes *every* process
(unlike the fleet export, which filters to `EXPORT_OK = ("ot-run", "ot-fleet-hold")`), so
`live_dir_above` matches the retire process's own argv. With the tool stopped the refusal changes
from "a running process or container uses it" to the fleet-list one above.

The codebase already has the concept this needs: in the legacy protected list a lane dir is stored
as `"<lane dir>/."` and refuses with *"live lane dir ... **delete its idle trees, not the lane
dir**"*. The live and fleet lists do not make that distinction.

## Also found

- **epyc14 PID 2674568**: `cat /srv/opentallas-scratch2/claude/DIE-QC/qc8r/tiles/t15_19/region.odb`,
  running **4 d 1 h**, RSS 1.3 MB, state `SNs` — a `cat` blocked on a pipe with no reader. It is the
  sole reason `DIE-QC/qc8r` (**2,986 GB**) classifies as local-live. Killing it would *not* free
  anything by itself (`qc8r` is also held by `marker_below`), and `qc8r` is live QC die work in the
  Dec 31 scope, so **nothing was done to it** — reporting only. Note the guard deliberately excludes
  `cat`/`grep` from the cross-host export for this exact reason, but the *local* check counts them.
- `MERGED-DRC/rec/.ot-keep-until`, `core-exact`, `tool` all carry keep_renew auto-markers;
  `MERGED-DRC/out` carries none and is held purely by fleet-live.
- Of 312 `out/drc` job dirs on intel3: 151 have a verdict row in `lanes/MERGED-DRC.tsv`
  (424 odb shas), 100 do not yet, 61 have no parseable `record.json`. 53 of the 151 contain a
  large `mgd/witness_parent.odb`.

## Decisions needed from COORD / owner (nothing applied)

1. **intel3 cannot be fixed by shortening retention** — 21 GB of 3.3 TB. The 1.59 TB fleet-live
   hold needs the lane-dir-ancestor distinction (item 3 below); the 0.92 TB `kw43-wave-1109n/runs`
   needs an unseal decision; the 0.81 TB local-live is genuinely running work.
2. **epyc14 can**: 179 GB is marker-held against the 51 GB it needs to clear the 150 GB floor. The
   targeted change — do not auto-add/renew a marker for an entry whose records are already in
   `exported_records.txt` — lives in `intel2:~/bin/keep_renew.py`, which is **not in the repo**.
   Bringing it in-tree is a prerequisite for doing this as a reviewable PR.
3. **Proposed guard change** (not written): stop promoting a bare lane-root dir in the live /
   fleet lists into an ancestor refusal for every entry beneath it, reusing the existing
   `"<lane dir>/."` convention. This is what would make per-job MERGED-DRC retirement actually work.
   It loosens a safety guard that exists because of real data loss (S81 t40 on epyc10), so it is
   explicitly left for COORD/owner to decide rather than done unilaterally.
4. PR #15's two COORD findings are fixed (`e4cdb9d8dec`), both with regression tests confirmed to
   fail against the pre-fix code; two low-severity re-review findings are also fixed
   (`32e30aaf6c7`, kept-summary keyed by cause not by job, flaky wall-clock assert dropped).
   32 tests pass against the pushed tree (`test_ot_mdrc_retire.py` 26 + `test_merged_drc_recorded.py` 6).
   The PR is **not merged**. It should **not** be merged as a disk fix: it frees
   nothing (above), and the re-review found four further problems that change what it is allowed
   to delete, left deliberately unpatched for a COORD decision:
   - **HIGH** `classify_out_drc` keys "durably recorded" on the ODB sha alone. A retry reuses the
     same `out/drc/<die>__<element>__<sha8>` dir and `UNVERIFIABLE`/`ERROR` rows are retryable, so a
     stale row for the same ODB lets it delete a fresh, not-yet-published `record.json` — the case
     `publish --results DIR` exists to recover. `note_tried()` has already run, so the unit is never
     retried: the verdict is lost and the stale row stands.
   - **MEDIUM** deleting the whole job dir destroys `record.json` / `p/views.json`, the only inputs
     to `merged_drc_queue.py audit`; one `--apply` pass and every PASS row audits unknown for ever.
     Keeping `record.json` and deleting only the klayout scratch + `merged.gds` fixes both.
   - **MEDIUM** `rec/<job>` holds a run's pushed *inputs* before `ot-run` launches; an archived odb
     is in `exported_records.txt` by definition, nothing names the path in that window, and a
     re-run's `_push()` skips existing files so there is no recent write either.
   - **LOW** the lane glob misses `MERGED-DRC-2` / `mdrc8` on epyc8; the second odb-sha cache
     doubles multi-GB reads versus `ot_delete_guard.ODB_SHA_CACHE` and is never pruned.
   Detail posted on the PR: github.com/bojieli/OpenTallas/pull/15#issuecomment-7757182798

## Artifacts

- `intel3:~/ops-mdrc-1215/fleet/` — staged tool + symlinks to rt/current tools (read-only use).
- `intel3:~/.local/state/ot-mdrc-retire/{dry,apply}-1215.jsonl` — pass logs.
- `intel3:~/.local/state/ot-delete-guard/merged_drc_recorded.txt` — 424-sha durable-record list
  built from `lanes/MERGED-DRC.tsv`; data file only, no timer wired.
- `intel3:~/.local/state/ot-delete-guard/alerts.log.pre-mdrc-1215` — pre-change alert snapshot.
