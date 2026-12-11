# OWNER-RULES-KEEP-MARKER-1210 (FLEET, COORD R40): where ot-sweep reads a keep marker

ot-sweep (hourly, every host) scans `<root>/claude/<lane>/<entry>` and deletes every `<entry>` that is >= 2 GB, used by no process/container, and not written for 15 min,
unless the delete guard refuses it. The guard reads exactly one marker per entry:

  <lane>/<entry>/.ot-keep-until      depth 2: the directory directly below the lane dir (what the sweep scans)
  <lane>/.ot-keep-until              depth 1: the whole lane (R39, max 7 days, from the file mtime)

Format: first line = epoch seconds ("until"), then free text. A date string is NOT an epoch and is ignored. Max 48 h for an entry (from the file's mtime), 7 days for a lane; ignored when the filesystem has < 150 GB free.

A marker on a FILE, or deeper than depth 2 (<lane>/<entry>/<sub>/.ot-keep-until), protects NOTHING. On 12-10 23:05 UTC ot-sweep removed epyc14 QC-TOOLS/dbs and QC-TOOLS/tiles (36 GB): the guard saw no valid marker at those entries.

Self-check (read-only): `keep_check.py --paths <lane>/<entry> ...` or `--lane <lane>` prints REFUSED / NOT-REFUSED per entry; `--markers` lists markers at the wrong level
and says whether the entry they were meant for is protected anyway (tools/fleet/keep_check.py, on rt/current once ft-push-r40b lands):
  PYTHONPATH=/srv/opentallas-scratch2/claude/rt/current/tools/fleet python3 /srv/opentallas-scratch2/claude/rt/current/tools/fleet/keep_check.py --paths <lane>/<entry>
Renew a marker by rewriting the file with a new epoch (before it expires, and before 48 h from its mtime).
