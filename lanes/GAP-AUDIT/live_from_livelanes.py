"""live_lanes.txt = the lanes lanes/LIVE-LANES.tsv lists as live (ORPHANS 12-07).  An unreadable or empty source keeps the old list.

LIVE-ROSTER 12-16.  This roster answers one question: IS THERE AN OWNER I MUST NOT DUPLICATE?  gap_audit.py reads it as "lanes with a live
agent", and BLOCKERS' fix_running / owner columns derive from it, so a lane missing here gets a replacement lane stood up on top of it.

It therefore takes the status column as the producer writes it (rt/current/tools/class_track/live_lanes.py, run hourly by
bin/live_lanes_refresh.sh) and does NOT re-derive liveness from post age:

  * LIVE_STATUSES is an explicit allow-list and matches that producer's own `liveish` tuple.  The producer emits four statuses
    (live / live-with-jobs / idle / dead) and writes only these two to LIVE-LANES.tsv -- idle and dead go to DEAD-LANES.tsv -- so this
    file is BY CONSTRUCTION the set we want.  An allow-list rather than a prefix match, so a future `live-*` status has to be added
    here deliberately instead of creeping in.
  * No per-row post window.  The producer already applied --active-hours 6 to decide `live`; `live-with-jobs` is DEFINED as "no recent
    post but a running unit or container", so a post window contradicts the status it is filtering; and `live` also arrives from the
    heartbeat and die-integrator paths, where the post can be days old (QC-PUB on 12-16: status live, last post 7 days earlier).
    Post recency is not the quantity this file records.
  * Staleness is checked on the TABLE instead of on each row: the source is regenerated hourly, so a table older than MAX_TABLE_AGE_H
    means the refresher has stopped, and the old roster is kept rather than a stale one rewritten.

Until 12-16 the selector kept only `status == "live"` with a post under 3 h.  Measured on 12-16 that dropped all 27 `live-with-jobs`
lanes -- every lane whose status explicitly says it has running jobs -- and 6 more the producer had judged live; the roster read 32 of
65.  "Owner is not a live agent" then meant "owner has not posted in three hours", and replacement lanes were spawned on that basis.
"""
import csv
import os
import sys
import time
from pathlib import Path

LIVE_STATUSES = ("live", "live-with-jobs")      # == live_lanes.py `liveish`; see the module docstring before adding to this
MAX_TABLE_AGE_H = 6.0


def select(rows):
    """LIVE-LANES.tsv rows -> the sorted lane names for the roster.  Status only: no post-age filter (see the module docstring)."""
    return sorted({r["lane"] for r in rows if r.get("lane") and (r.get("status") or "").strip() in LIVE_STATUSES})


def extra_lanes(path):
    """live_lanes_extra.txt -> lanes unioned in by hand (missing file = none)"""
    try:
        return {l.split()[0] for l in Path(path).read_text().split("\n") if l.strip() and not l.startswith("#")}
    except OSError:
        return set()


def main():
    here = Path(__file__).resolve().parent
    src = here.parent / "LIVE-LANES.tsv"
    try:
        age_h = (time.time() - src.stat().st_mtime) / 3600.0
        if age_h > MAX_TABLE_AGE_H:
            sys.exit("live_lanes kept: LIVE-LANES.tsv is %.1f h old (over %.1f): the hourly refresh has stopped" % (age_h, MAX_TABLE_AGE_H))
        with open(src, newline="") as f:
            live = select(list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)))
    except (OSError, KeyError, csv.Error) as e:
        sys.exit(f"live_lanes kept: {e}")
    if not live:
        sys.exit("live_lanes kept: LIVE-LANES.tsv lists no live lane")
    live = sorted(set(live) | extra_lanes(here / "live_lanes_extra.txt"))
    tmp = here / "live_lanes.txt.tmp"
    tmp.write_text("# generated from lanes/LIVE-LANES.tsv (status %s) before each gap_run; do not edit\n" % " or ".join(LIVE_STATUSES)
                   + "\n".join(live) + "\n")
    os.replace(tmp, here / "live_lanes.txt")
    print("live_lanes", len(live))


if __name__ == "__main__":
    main()
