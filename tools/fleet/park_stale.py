#!/usr/bin/env python3
"""P-PARK-STALE (COORD 11-28 22:50): hub check -- parked dies and held items whose owner is dead or whose ETA is long past.

Reads ~/coord/autopilot/kit_wave.json (read-only): dies.<die>.parked, dies.<die>.hold_items, dies.<die>.route_hold_items, dies.<die>.route_hold.
A key is STALE when its owner lane is dead (not `live` in lanes/LIVE-LANES.tsv and its lanes/posts/<LANE>.md unchanged for 12 h) or its
`eta=` is more than 12 h in the past.  A die parked on purpose with no ETA is PARKED-NO-ETA: shown, informational, never stale.
Writes lanes/PARK-STALE.tsv (die, kind, key, owner, eta, hours_over, owner_live) every run; posts once to lane PARK-STALE only when the SET of
stale keys changed since the last run (state ~/.local/state/park-stale.json).  Failure never matters to a caller: main() returns 0.
"""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

STALE_H = float(os.environ.get("PARK_STALE_H", "12"))
CAP = 25
OWNER_RE = re.compile(r"\bowner\s*[=:]\s*([A-Za-z0-9_.-]+)", re.I)
ETA_RE = re.compile(r"\beta\s*[=:]\s*(\d{4}-\d\d-\d\d(?:[ T]\d\d:\d\d)?)", re.I)
LANE_TOKEN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
SPLIT = re.compile(r"[/,+&]|\band\b")


def parse_eta(s):
    v = str(s or "").replace("T", " ").strip()
    try:
        if " " in v:
            return time.mktime(time.strptime(v, "%Y-%m-%d %H:%M"))
        return time.mktime(time.strptime(v, "%Y-%m-%d")) + 86399      # a date-only ETA ends that day
    except ValueError:
        return None


def load_live_map(coord):
    """lane (casefold) -> status from LIVE-LANES.tsv / DEAD-LANES.tsv (same columns and reading as tools/post_redirect.load_live_map)"""
    out = {}
    for fn in ("LIVE-LANES.tsv", "DEAD-LANES.tsv"):
        try:
            for ln in (Path(coord) / "lanes" / fn).read_text().splitlines()[1:]:
                f = ln.split("\t") + [""] * 7
                if f[0]:
                    out[f[0].casefold()] = f[5]
        except OSError:
            pass
    return out


class Liveness:
    def __init__(self, coord, now, hours=STALE_H):
        self.coord, self.now, self.win = coord, now, hours * 3600
        self.map = load_live_map(coord)
        self.posts = Path(coord) / "lanes" / "posts"
        self.known = {p[:-3].casefold() for p in os.listdir(self.posts) if p.endswith(".md")} if self.posts.is_dir() else set()

    def is_lane(self, name):
        n = name.casefold()
        return n in self.map or n in self.known

    def lane_live(self, name):
        n = name.casefold()
        if self.map.get(n) == "live":
            return True
        for nm in {name, name.upper(), n}:
            try:
                if self.now - (self.posts / (nm + ".md")).stat().st_mtime < self.win:
                    return True
            except OSError:
                continue
        return False

    def owner_live(self, owner):
        """'' owner -> None (unknown); several owners (A/B) -> live when any is live"""
        parts = [p for p in SPLIT.split(owner or "") if p.strip()]
        if not parts:
            return None
        return any(self.lane_live(p.strip()) for p in parts)


def owner_of(text, lv, allow_first_token=False):
    m = OWNER_RE.search(text)
    if m:
        return m.group(1)
    if allow_first_token:
        tok = str(text).split(None, 1)[0] if str(text).strip() else ""
        if LANE_TOKEN.match(tok) and lv.is_lane(tok):
            return tok
    return ""


def scan(cfg, lv, now):
    """-> rows (die, kind, key, owner, eta_epoch|None, hours_over|None, owner_live|None, stale bool)"""
    rows = []
    for die, d in sorted((cfg.get("dies") or {}).items()):
        if not isinstance(d, dict):
            continue
        p = d.get("parked")
        if p:
            if isinstance(p, dict):
                owner, eta = str(p.get("owner") or ""), parse_eta(p.get("eta") or p.get("until"))
            else:
                owner, eta = owner_of(str(p), lv), parse_eta((ETA_RE.search(str(p)) or [None, None])[1])
            if eta is None:
                rows.append((die, "PARKED-NO-ETA", "parked", owner, None, None, lv.owner_live(owner), False))
            else:
                over = (now - eta) / 3600
                rows.append((die, "PARKED", "parked", owner, eta, over, lv.owner_live(owner), over > STALE_H or lv.owner_live(owner) is False))
        for kind, field, first in (("HOLD", "hold_items", False), ("ROUTE-HOLD", "route_hold_items", True)):
            items = d.get(field)
            if not isinstance(items, dict):
                continue
            for key, why in items.items():
                text = str(why or "")
                owner = owner_of(text, lv, first)
                m = ETA_RE.search(text)
                eta = parse_eta(m.group(1)) if m else None
                over = (now - eta) / 3600 if eta is not None else None
                live = lv.owner_live(owner)
                stale = (over is not None and over > STALE_H) or live is False
                if stale or owner or eta is not None:
                    rows.append((die, kind, key, owner, eta, over, live, stale))
        rh = d.get("route_hold")
        if rh:
            text = json.dumps(rh) if not isinstance(rh, str) else rh
            owner = owner_of(text, lv, True) or (str(rh.get("owner")) if isinstance(rh, dict) and rh.get("owner") else "")
            m = ETA_RE.search(text)
            eta = parse_eta(m.group(1)) if m else None
            over = (now - eta) / 3600 if eta is not None else None
            live = lv.owner_live(owner)
            rows.append((die, "ROUTE-HOLD", "route_hold", owner, eta, over, live, (over is not None and over > STALE_H) or live is False))
    return rows


def fmt_row(r):
    die, kind, key, owner, eta, over, live, _s = r
    return "\t".join([die, kind, key, owner, time.strftime("%Y-%m-%d %H:%M", time.localtime(eta)) if eta is not None else "",
                      ("%.1f" % over) if over is not None else "", {True: "live", False: "dead", None: "?"}[live]])


def message(stale):
    names = []
    for die, kind, key, owner, eta, over, live, _s in stale[:CAP]:
        why = "dead" if live is False else "ETA +%dh" % int(over)
        if live is False and over is not None and over > STALE_H:
            why = "dead, ETA +%dh" % int(over)
        names.append("%s:%s owner %s (%s)" % (die, key[:70], owner or "?", why))
    more = " ... +%d more (lanes/PARK-STALE.tsv)" % (len(stale) - CAP) if len(stale) > CAP else ""
    return "PARK-STALE %d stale: %s%s" % (len(stale), "; ".join(names), more)


def default_poster(msg):
    post = os.path.join(os.environ.get("COORD_DIR", os.path.expanduser("~/coord")), "bin", "post.sh")
    subprocess.run(["bash", post, "PARK-STALE", msg], check=True, timeout=300, stdout=subprocess.DEVNULL)


def run(coord, state_path, now=None, poster=default_poster):
    now = time.time() if now is None else now
    coord = str(coord)
    cfg = json.loads(Path(coord, "autopilot", "kit_wave.json").read_text())
    rows = scan(cfg, Liveness(coord, now), now)
    out = Path(coord, "lanes", "PARK-STALE.tsv")
    tmp = out.with_name(out.name + ".tmp%d" % os.getpid())
    stale = sorted((r for r in rows if r[7]), key=lambda r: (r[0], r[2]))
    tmp.write_text("die\tkind\tkey\towner\teta\thours_over\towner_live\n" + "".join(fmt_row(r) + "\n" for r in
                   sorted(rows, key=lambda r: (not r[7], r[0], r[1], r[2]))))
    os.replace(tmp, out)
    sig = sorted("%s:%s:%s" % (r[0], r[1], r[2]) for r in stale)
    try:
        prev = json.loads(Path(state_path).read_text()).get("stale")
    except (OSError, ValueError):
        prev = None
    posted = False
    if sig != (prev if prev is not None else []):
        poster(message(stale) if stale else "PARK-STALE 0 stale: all parked/held owners live and ETAs current")
        posted = True
    Path(state_path).parent.mkdir(parents=True, exist_ok=True)
    Path(state_path).write_text(json.dumps({"stale": sig, "at": now}))
    return rows, stale, posted


def main():
    coord = os.environ.get("COORD_DIR", os.path.expanduser("~/coord"))
    state = os.environ.get("PARK_STALE_STATE", os.path.expanduser("~/.local/state/park-stale.json"))
    try:
        rows, stale, posted = run(coord, state)
        print("PARK-STALE rows %d stale %d posted %s" % (len(rows), len(stale), posted))
    except Exception as e:                                # a check failure never fails its caller
        print("PARK-STALE ERROR %s: %s" % (type(e).__name__, e), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
