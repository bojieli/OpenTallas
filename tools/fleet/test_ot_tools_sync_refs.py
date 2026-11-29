"""P-RUNTIME-MANIFEST: prune keeps every rt named by an armed unit / its script, a recent coord script or plan, or a live lease; unreadable -> skip"""
import importlib.machinery
import importlib.util
import os
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
A, B, C, D, E = "a1b2c3d4e5f6", "b1b2c3d4e5f7", "c1b2c3d4e5f8", "d1b2c3d4e5f9", "e1b2c3d4e5fa"


def load(monkeypatch):
    loader = importlib.machinery.SourceFileLoader("otts_refs", str(HERE / "ot-tools-sync"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    m = importlib.util.module_from_spec(spec)
    loader.exec_module(m)
    monkeypatch.setattr(m, "log", lambda *a, **k: m.LOGS.append(a[0]))
    m.LOGS = []
    return m


def test_armed_unit_and_script(monkeypatch, tmp_path):
    m = load(monkeypatch)
    sc = tmp_path / "apply.sh"
    sc.write_text(f"#!/bin/bash\nOT_RT_TOOLS=/srv/x/rt/{A}/tools\necho abcdef123456 {E}\n")
    u = tmp_path / "units"; u.mkdir()
    (u / "x.service").write_text(f"[Service]\nExecStart=/bin/bash {sc}\n")
    (u / "y.service").write_text(f"[Service]\nExecStart=/bin/true\nEnvironment=tools_sha={B}0000000000000000000000000000\n")
    got = m.armed_names(unit_dirs=[str(u)], systemctl=False, at=False)
    assert A in got and (B + "0" * 28) in got          # script body + unit text
    assert "abcdef123456" not in got and E not in got   # a bare sha is no rt context
    t = m.refs_text(armed={"unit_dirs": [str(u)], "systemctl": False, "at": False}, sources=("armed",))
    assert f"rt/{A}" in t and any(l.startswith("PRUNE refs: 2 names (armed 2, coord 0, leases 0)") for l in m.LOGS)
    assert m.named_in(B, t)            # 40-hex tools_sha names its 12-hex snapshot by prefix


def test_coord_scripts_recent_only_and_contexts(monkeypatch, tmp_path):
    m = load(monkeypatch)
    ap = tmp_path / "autopilot/x"; ap.mkdir(parents=True)
    (ap / "plan.sh").write_text(f"REBIND_RT={C}\nREBIND: {D}\n")
    (ap / "old.json").write_text(f'{{"tools_rt": "/s/rt/{E}"}}')
    os.utime(ap / "old.json", (1, 1))
    (ap / "note.log").write_text(f"rt/{A}")
    (ap / "plain.tsv").write_text(f"commit {A} 123456789abc\n")
    h = tmp_path / "lanes/handoff"; h.mkdir(parents=True)
    (h / "h.md").write_text(f"run /srv/rt/{B}/tools/x.py")
    got = m.coord_names(roots=[tmp_path])
    assert got == {C, D, B}
    assert m.coord_names(roots=[tmp_path], max_files=1) <= {C, D, B}


def test_lease_and_expiry(monkeypatch, tmp_path):
    m = load(monkeypatch)
    (tmp_path / "autopilot").mkdir()
    now = time.time()
    (tmp_path / "autopilot/rt_leases.tsv").write_text(
        f"# c\n{A}\tHEAD\t{int(now) + 3600}\twhy\n{B}\tKV\t{int(now) - 5}\texpired\n{C}\tX\tbad\tgarbage until holds\nzz\tX\t9999999999\tbad name\n")
    assert m.lease_names(roots=[tmp_path], now=now) == {A, C}
    assert m.lease_names(roots=[tmp_path], now=now + 7200) == {C}


def test_unreadable_keeps_everything(monkeypatch, tmp_path):
    m = load(monkeypatch)
    u = tmp_path / "units"; u.mkdir()
    (u / "z.service").write_text(f"ExecStart=/bin/true\n")
    (u / "z.service").chmod(0)
    if os.access(u / "z.service", os.R_OK):          # running as root: a directory in place of the unit file is unreadable too
        (u / "z.service").unlink(); (u / "z.service").mkdir()
    t = m.refs_text(sources=("armed",), armed={"unit_dirs": [str(u)], "systemctl": False, "at": False})
    assert m.RT_PINS_UNREADABLE in t and any("PRUNE refs unreadable" in l for l in m.LOGS)
    big = tmp_path / "big.sh"; big.write_text(f"rt/{A}" + "x" * (m.REFS_MAX_BYTES + 5))      # larger than 1 MB: read up to 1 MB, never a skip
    (u / "z.service").chmod(0o700) if (u / "z.service").is_file() else None
    # a lease file that cannot be read the same way
    (tmp_path / "autopilot").mkdir()
    (tmp_path / "autopilot/rt_leases.tsv").mkdir()                       # exists but cannot be read
    assert m.RT_PINS_UNREADABLE in m.refs_text(sources=("leases",), leases={"roots": [tmp_path]})
    # prune with the sentinel in its text removes nothing
    rt = tmp_path / "rt"
    for i in range(6):
        d = rt / ("%012x" % (0xabc000 + i)); d.mkdir(parents=True); os.utime(d, (1000 + i, 1000 + i))
    os.symlink("%012x" % 0xabc005, rt / "current")
    monkeypatch.setattr(m, "live_reference_text", lambda *a, **k: "")
    assert m.prune_snapshots(rt, keep=3, text=m.RT_PINS_UNREADABLE) == []


def test_prune_keeps_named(monkeypatch, tmp_path):
    m = load(monkeypatch)
    monkeypatch.setattr(m, "live_reference_text", lambda *a, **k: "")
    monkeypatch.setattr(m, "refs_text", lambda *a, **k: "")
    rt = tmp_path / "rt"; names = ["%012x" % (0xabc000 + i) for i in range(8)]
    for i, n in enumerate(names):
        (rt / n).mkdir(parents=True); os.utime(rt / n, (1000 + i, 1000 + i))
    os.symlink(names[7], rt / "current")
    gone = m.prune_snapshots(rt, keep=3, text=f"x rt/{names[0]}", rm=lambda d: None)
    assert names[0] not in gone and names[1] in gone
