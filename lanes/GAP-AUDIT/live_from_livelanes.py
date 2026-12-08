"""live_lanes.txt = the lanes marked 'live' in lanes/LIVE-LANES.tsv (ORPHANS 12-07).  An unreadable or empty source keeps the old list."""
import csv, os, sys, time
from pathlib import Path
here = Path(__file__).resolve().parent
try:
    with open(here.parent / "LIVE-LANES.tsv", newline="") as f:
        live = sorted({r["lane"] for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE) if (r.get("status") or "").strip() == "live" and r.get("lane") and (r.get("last_post") or "") >= time.strftime("%Y-%m-%d %H:%M", time.localtime(time.time() - 3 * 3600))})
except (OSError, KeyError, csv.Error) as e:
    sys.exit(f"live_lanes kept: {e}")
if not live:
    sys.exit("live_lanes kept: LIVE-LANES.tsv lists no live lane")
try:
    live = sorted(set(live) | {l.split()[0] for l in (here / "live_lanes_extra.txt").read_text().split("\n") if l.strip() and not l.startswith("#")})
except OSError:
    pass
tmp = here / "live_lanes.txt.tmp"
tmp.write_text("# generated from lanes/LIVE-LANES.tsv (status live, post under 3 h old) before each gap_run; do not edit\n" + "\n".join(live) + "\n")
os.replace(tmp, here / "live_lanes.txt")
print("live_lanes", len(live))
