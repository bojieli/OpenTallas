"""RT-PINS-LIVE: kit_wave writes <AP_DIR>/rt_pins_live.json, the rt snapshots live work needs, for ot-tools-sync prune."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

A, B, C, D = "a" * 12, "b" * 12, "c" * 12, "d" * 12


def snap(root, name, anchor):
    d = Path(root) / name
    (d / "tools/autopilot").mkdir(parents=True)
    (d / "tools/die_plan").mkdir(parents=True)
    (d / "tools/autopilot/rt_launch_tree.sh").write_text("#\n")
    (d / "tools/die_plan/reset_anchor.py").write_text(anchor)
    return str(d)


def row(tmp, name, status, sp):
    d = Path(tmp) / "rows" / name
    d.mkdir(parents=True)
    (d / "spec.json").write_text(json.dumps(sp))
    return {"die": "s81", "item": name, "status": status, "dir": str(d)}


class AP:
    DRY = False

    def __init__(self):
        self.logs = []

    def log(self, m):
        self.logs.append(m)


def setup(tmp_path, monkeypatch):
    a = snap(tmp_path / "rt", A, "v1")   # scheduler_rt takes only an rt/<sha12> (or manifest) directory for a snapshot
    b = snap(tmp_path / "rt", B, "v2")
    monkeypatch.setattr(KW, "RT_PINS_BIND_CACHE", {})
    stamp = {"tools_sha": "", "generators": KW.rt_generator_hashes(a)}
    monkeypatch.setattr(KW, "BIND_STAMP_LOADER", lambda cfg, die, bo: stamp)
    cfg = {"dies": {"s81": {"enabled": True, "kit_rtl": {"mode": "bind", "bind_out": "/x/bind1"}},
                    "off": {"enabled": False, "kit_rtl": {"mode": "bind", "bind_out": "/x/bind2"}}}}
    return a, b, cfg


def test_bind_stamp_rt_and_live_specs_are_pinned_terminal_ignored(tmp_path, monkeypatch):
    a, b, cfg = setup(tmp_path, monkeypatch)
    st = {"items": {
        "1": row(tmp_path, "r1", "RUNNING", {"tools_rt": f"/srv/rt/{C}", "tools_sha": C + "0" * 28}),
        "2": row(tmp_path, "r2", "ROUTE-HELD", {"tools_rt": b, "gen_pins": {"rt": f"/srv/rt/{D}", "sha": D}}),
        "3": row(tmp_path, "r3", "CANCELLED", {"tools_rt": "/srv/rt/" + "e" * 12}),
        "4": row(tmp_path, "r4", "SIGNED", {"tools_rt": "/srv/rt/" + "f" * 12}),
    }}
    doc = KW.rt_pins_live_doc(cfg, st, now=1000, root=b)
    assert A in doc["reasons"] and "bind:s81" in doc["reasons"][A]       # bind stamp's rt (older than the scheduler rt b)
    assert set(doc["rts"]) == {A, B, C, D}
    assert "e" * 12 not in doc["rts"] and "f" * 12 not in doc["rts"]
    assert doc["errors"] == 0 and doc["t"] == 1000


def test_error_safe_and_atomic(tmp_path, monkeypatch):
    a, b, cfg = setup(tmp_path, monkeypatch)
    bad = {"die": "s81", "item": "x", "status": "RUNNING", "dir": str(tmp_path / "missing")}
    st = {"items": {"1": bad, "2": row(tmp_path, "r2", "RUNNING", {"tools_rt": f"/srv/rt/{C}"})}}
    doc = KW.rt_pins_live_doc(cfg, st, root=b)
    assert doc["errors"] == 1 and C in doc["rts"]
    ap = AP()
    out = tmp_path / "ap"
    out.mkdir()
    monkeypatch.setattr(KW, "scheduler_rt", lambda root=None: (b, B))
    assert KW.rt_pins_live_step(ap, cfg, st, str(out))["rts"]
    assert json.loads((out / "rt_pins_live.json").read_text())["rts"] == doc["rts"]
    assert [p.name for p in out.iterdir()] == ["rt_pins_live.json"]      # no tmp left behind
    before = (out / "rt_pins_live.json").read_text()
    monkeypatch.setattr(KW, "rt_pins_live_doc", lambda *a, **k: 1 / 0)
    assert KW.rt_pins_live_step(ap, cfg, st, str(out)) is None            # a failure never raises, the old file stays
    assert (out / "rt_pins_live.json").read_text() == before and ap.logs
    ap.DRY = True
    monkeypatch.undo()
    assert KW.rt_pins_live_step(ap, {}, {}, str(tmp_path / "nonexistent")) is not None   # dry: nothing written, no raise


def test_registered_as_timed_step():
    assert "rt_pins_live_step" in KW.STEP_TIMED
