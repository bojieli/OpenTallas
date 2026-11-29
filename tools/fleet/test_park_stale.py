import importlib.util
import json
import os
import time
from pathlib import Path

spec = importlib.util.spec_from_file_location("park_stale", Path(__file__).with_name("park_stale.py"))
PS = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PS)

NOW = time.mktime(time.strptime("2026-11-28 23:00", "%Y-%m-%d %H:%M"))


def mk(tmp, dies, live=("LIVEL",), fresh=()):
    (tmp / "autopilot").mkdir(parents=True)
    (tmp / "lanes" / "posts").mkdir(parents=True)
    (tmp / "autopilot" / "kit_wave.json").write_text(json.dumps({"dies": dies}))
    (tmp / "lanes" / "LIVE-LANES.tsv").write_text("lane\tdie\tclasses\tagent\tlast_post\tstatus\tintegrator\n" +
                                                  "".join("%s\tX\t-\t-\t-\tlive\t%s\n" % (l, l) for l in live))
    for nm in ("DEADL", "STALEP") + tuple(fresh):
        p = tmp / "lanes" / "posts" / (nm + ".md")
        p.write_text("x")
        age = 1 if nm in fresh else 30 * 3600
        os.utime(p, (NOW - age * (3600 if nm in fresh else 1),) * 2)


def fmt(h):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(NOW + h * 3600))


def test_flags(tmp_path):
    dies = {"a": {"hold_items": {
        "dead_owner": "owner=DEADL eta=%s | x" % fmt(+5),
        "live_future": "owner=LIVEL eta=%s | x" % fmt(+5),
        "past13": "owner=LIVEL eta=%s | x" % fmt(-13),
        "past11": "owner=LIVEL eta=%s | x" % fmt(-11),
        "noterm": "just text"},
        "route_hold_items": {"r1": "DEADL 11-20 stop", "r2": "LIVEL 11-20 stop"}},
        "hbm": {"parked": {"owner": "COORD", "since": "2026-11-22", "reason": "on purpose"}}}
    mk(tmp_path, dies, fresh=("COORD",))
    rows, stale, _ = PS.run(tmp_path, tmp_path / "st.json", NOW, poster=lambda m: None)
    st = {r[2] for r in stale}
    assert st == {"dead_owner", "past13", "r1"}, st
    kinds = {r[2]: r[1] for r in rows}
    assert kinds["parked"] == "PARKED-NO-ETA" and "parked" not in st
    tsv = (tmp_path / "lanes" / "PARK-STALE.tsv").read_text().splitlines()
    assert tsv[0].split("\t") == ["die", "kind", "key", "owner", "eta", "hours_over", "owner_live"]
    assert any(l.startswith("a\tHOLD\tpast13\tLIVEL") and "13.0" in l for l in tsv)


def test_recent_post_makes_dead_lane_live(tmp_path):
    mk(tmp_path, {"a": {"hold_items": {"k": "owner=STALEP eta=%s" % fmt(+1), "k2": "owner=COORDX eta=%s" % fmt(+1)}}}, fresh=("COORDX",))
    _r, stale, _ = PS.run(tmp_path, tmp_path / "s.json", NOW, poster=lambda m: None)
    assert {r[2] for r in stale} == {"k"}


def test_post_only_on_set_change(tmp_path):
    mk(tmp_path, {"a": {"hold_items": {"k": "owner=DEADL eta=%s" % fmt(-20)}}})
    posts = []
    st = tmp_path / "state" / "p.json"
    PS.run(tmp_path, st, NOW, poster=posts.append)
    PS.run(tmp_path, st, NOW + 60, poster=posts.append)
    assert len(posts) == 1 and posts[0].startswith("PARK-STALE 1 stale: a:k owner DEADL (dead, ETA +20h)"), posts
    cfg = json.loads((tmp_path / "autopilot" / "kit_wave.json").read_text())
    cfg["dies"]["a"]["hold_items"]["k2"] = "owner=DEADL eta=%s" % fmt(-30)
    (tmp_path / "autopilot" / "kit_wave.json").write_text(json.dumps(cfg))
    PS.run(tmp_path, st, NOW + 120, poster=posts.append)
    assert len(posts) == 2 and posts[1].startswith("PARK-STALE 2 stale")
    cfg["dies"]["a"]["hold_items"] = {}
    (tmp_path / "autopilot" / "kit_wave.json").write_text(json.dumps(cfg))
    PS.run(tmp_path, st, NOW + 180, poster=posts.append)
    assert len(posts) == 3 and posts[2].startswith("PARK-STALE 0 stale")
    PS.run(tmp_path, st, NOW + 240, poster=posts.append)
    assert len(posts) == 3


def test_cap_25(tmp_path):
    mk(tmp_path, {"a": {"hold_items": {"k%02d" % i: "owner=DEADL eta=%s" % fmt(-20) for i in range(40)}}})
    posts = []
    PS.run(tmp_path, tmp_path / "s.json", NOW, poster=posts.append)
    assert posts[0].count(" owner DEADL") == 25 and "+15 more" in posts[0]


def test_main_never_fails(tmp_path, monkeypatch):
    monkeypatch.setenv("COORD_DIR", str(tmp_path / "none"))
    monkeypatch.setenv("PARK_STALE_STATE", str(tmp_path / "s.json"))
    assert PS.main() == 0
