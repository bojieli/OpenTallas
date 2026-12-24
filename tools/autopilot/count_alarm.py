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

sys.path.insert(0, str(Path(__file__).resolve().parent))

import count_inputs  # noqa: E402

CODE = ("tools/release_tree_plan.py",)                      # hand-edited counter code: alarmed, never auto-committed


def stamps(coord):
    """-> {what: datetime of the newest published figure, or None}"""
    lanes = Path(coord) / "lanes"
    out = {"PUBLISHED-COUNT.txt": None, "SIGN-RATE.tsv": None, "STAGE1-SERIES.tsv": None}
    for name, pattern in (("PUBLISHED-COUNT.txt", r"written (\d{4}-\d\d-\d\d \d\d:\d\d)"), ("SIGN-RATE.tsv", r"^(\d{4}-\d\d-\d\d \d\d:\d\d) "),
                          ("STAGE1-SERIES.tsv", r"^(\d{4}-\d\d-\d\d \d\d:\d\d)\t")):   # R42 A1: the series was dead 12:41-21:41 and the alarm said OK
        try:
            found = re.findall(pattern, (lanes / name).read_text(), re.M)
        except OSError:
            continue
        if found:
            out[name] = max(dt.datetime.strptime(x, "%Y-%m-%d %H:%M") for x in found[-50:])
    return out


def uncommitted(coord):
    """commit the count tables now; -> what is still uncommitted (plus changed counter code)"""
    ok, said = count_inputs.commit(coord, "count inputs committed by count_alarm")
    out = [] if ok else [said]
    try:
        r = subprocess.run(["git", "-C", str(coord), "status", "--porcelain", "--"] + list(CODE), capture_output=True, text=True, timeout=120)
        out += [ln[3:].strip() for ln in r.stdout.splitlines() if ln]
    except (OSError, subprocess.TimeoutExpired):
        pass
    return out


LOST_WINDOW_MIN = 180      # a lost unit stays alarmed this long; a later row that restores it (signed yes) clears it earlier


def lost_units(coord, now, window_min=LOST_WINDOW_MIN):
    """COUNT-LOSS 12-23: a unit that went from 'signed yes' to 'signed no' with 'reason not recorded' (sle_st_a_v1__cl989804f6__cl18eece69 at 15:14,
    COUNT-ALARM said OK) -> ["<die> <unit>: ..."] for the rows of COUNT-CHANGES.tsv in the window that no later row of the unit has undone."""
    try:
        rows = (Path(coord) / "lanes" / "COUNT-CHANGES.tsv").read_text().splitlines()[-4000:]
    except OSError:
        return []
    lost = {}
    for ln in rows:
        c = ln.split("\t")
        if len(c) < 6:
            continue
        try:
            when = dt.datetime.strptime(c[0][:16], "%Y-%m-%d %H:%M")
        except ValueError:
            continue
        key = (c[1], c[2])
        if c[3].endswith("signed yes") and c[4].endswith("signed no") and "reason not recorded" in c[5]:
            lost[key] = (when, c[5])
        elif c[4].endswith("signed yes"):
            lost.pop(key, None)
    return ["signed unit lost, reason not recorded: %s %s at %s (%s)" % (k[0], k[1], w.strftime("%H:%M"), why[:120])
            for k, (w, why) in sorted(lost.items()) if (now - w).total_seconds() <= window_min * 60]


def problems(found, now, max_age_min, dirty=(), lost=()):
    out = []
    for name, when in sorted(found.items()):
        if when is None:
            out.append("%s has no published stamp" % name)
        elif (now - when).total_seconds() > max_age_min * 60:
            out.append("%s last published %s, older than %d min" % (name, when.strftime("%Y-%m-%d %H:%M"), max_age_min))
    out += list(lost)
    out += ["count input not committed (a hub sync can drop it): %s" % n for n in dirty]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--coord", default=str(Path.home() / "coord"))
    ap.add_argument("--max-age-min", type=int, default=90)
    a = ap.parse_args(argv)
    now = dt.datetime.now()
    bad = problems(stamps(a.coord), now, a.max_age_min, uncommitted(a.coord), lost_units(a.coord, now))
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
