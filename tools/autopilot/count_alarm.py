#!/usr/bin/env python3
"""count_alarm: the published count must be fresh and its inputs committed (REVIEW-R27: a 3 h count gap raised no alarm; a hub sync
dropped uncommitted count rows).  Writes lanes/COUNT-ALARM.txt every run, appends to lanes/posts/COUNT-ALARM.md when a new alarm starts,
exit 1 while alarming.      count_alarm.py [--coord ~/coord] [--max-age-min 90]"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

INPUTS = ("lanes/COUNT-DO-NOT-COUNT.tsv", "lanes/SIGNED-EXCLUDE.tsv", "lanes/DIE-BOUND.tsv", "lanes/DB-OUTLINE.tsv",
          "lanes/DIE-OBLIGATION.tsv", "lanes/LEC-UNIT.tsv", "lanes/PCCLK-CHECK.tsv", "tools/release_tree_plan.py")


def stamps(coord):
    """-> {what: datetime of the newest published figure, or None}"""
    lanes = Path(coord) / "lanes"
    out = {"PUBLISHED-COUNT.txt": None, "SIGN-RATE.tsv": None}
    for name, pattern in (("PUBLISHED-COUNT.txt", r"written (\d{4}-\d\d-\d\d \d\d:\d\d)"), ("SIGN-RATE.tsv", r"^(\d{4}-\d\d-\d\d \d\d:\d\d) ")):
        try:
            found = re.findall(pattern, (lanes / name).read_text(), re.M)
        except OSError:
            continue
        if found:
            out[name] = max(dt.datetime.strptime(x, "%Y-%m-%d %H:%M") for x in found[-50:])
    return out


def uncommitted(coord):
    """count inputs with local changes older than 10 minutes"""
    try:
        r = subprocess.run(["git", "-C", str(coord), "status", "--porcelain", "--"] + list(INPUTS), capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired):
        return []
    now = dt.datetime.now().timestamp()
    names = [ln[3:].strip() for ln in r.stdout.splitlines() if ln]
    return [n for n in names if (Path(coord) / n).exists() and now - (Path(coord) / n).stat().st_mtime > 600]


def problems(found, now, max_age_min, dirty=()):
    out = []
    for name, when in sorted(found.items()):
        if when is None:
            out.append("%s has no published stamp" % name)
        elif (now - when).total_seconds() > max_age_min * 60:
            out.append("%s last published %s, older than %d min" % (name, when.strftime("%Y-%m-%d %H:%M"), max_age_min))
    out += ["count input not committed (a hub sync can drop it): %s" % n for n in dirty]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--coord", default=str(Path.home() / "coord"))
    ap.add_argument("--max-age-min", type=int, default=90)
    a = ap.parse_args(argv)
    now = dt.datetime.now()
    bad = problems(stamps(a.coord), now, a.max_age_min, uncommitted(a.coord))
    lanes = Path(a.coord) / "lanes"
    state = lanes / "COUNT-ALARM.txt"
    was = state.exists() and state.read_text().startswith("ALARM")
    state.write_text(("ALARM " if bad else "OK ") + now.strftime("%Y-%m-%d %H:%M") + "".join("\n" + b for b in bad) + "\n")
    if bad and not was:
        post = lanes / "posts" / "COUNT-ALARM.md"
        with open(post, "a") as f:
            f.write("- %s ALARM [count_alarm -> COORD, TABLE-AUTO] %s\n" % (now.strftime("%Y-%m-%d %H:%M"), "; ".join(bad)))
    print("; ".join(bad) or "count fresh, inputs committed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
