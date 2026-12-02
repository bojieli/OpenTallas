"""P-RUNTIME-MANIFEST: prune keeps every rt named by an armed unit / its script, a recent coord script or plan, a live lease, a kit launch stamp, a bound plan's
bind stamp, a lane private spec, or a running process / container (cmdline, environ, cwd, exe, fds); unreadable -> skip"""
import importlib.machinery
import json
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
    assert f"rt/{A}" in t and any(l.startswith("PRUNE refs: 2 names (armed 2, coord 0, leases 0, kits 0, binds 0, lanes 0;") for l in m.LOGS)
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
    monkeypatch.setattr(m, "refs_text", lambda *args, **kwargs: "")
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



def _fake_proc(root, pid, cmd="sleep 1", environ=None, cwd=None, exe=None, fds=()):
    d = root / str(pid); d.mkdir(parents=True)
    (d / "cmdline").write_bytes(cmd.replace(" ", "\0").encode())
    if environ is not None:
        (d / "environ").write_bytes("\0".join(environ).encode())
    if cwd:
        os.symlink(cwd, d / "cwd")
    if exe:
        os.symlink(exe, d / "exe")
    if fds:
        (d / "fd").mkdir()
        for i, f in enumerate(fds):
            os.symlink(f, d / "fd" / str(i))


def test_kit_stamps_recent_only_incl_gen_provenance(monkeypatch, tmp_path):
    m = load(monkeypatch)
    k = tmp_path / "runs/s81_head/kit-wave/pubgate/pre-x"; k.mkdir(parents=True)
    (k / ".rt_launch_ok").write_text(f'{{"rt": "/srv/c/rt/{A}", "pin_rt": ""}}')
    g = tmp_path / "runs/s81_head/kit-wave/s81_head/kit1/items/it/gen/it"; g.mkdir(parents=True)
    (g / "kit_env_provenance.json").write_text(f'{{"rt": "/srv/c/rt/{B}", "tools_sha": "{C}0000000000000000000000000000"}}')
    (tmp_path / "runs/s81_head/kit-wave/s81_head/kit1/items/it/gen/it/deep").mkdir()
    (tmp_path / "runs/s81_head/kit-wave/s81_head/kit1/items/it/gen/it/deep/kit_env_provenance.json").write_text(f"rt/{E}")   # inside the gen tree: never read
    old = tmp_path / "runs/s81_head/kit-wave/s81_head/old"; old.mkdir()
    (old / ".rt_launch_ok").write_text(f"rt/{D}"); os.utime(old / ".rt_launch_ok", (1, 1))
    skipd = tmp_path / "runs/s81_head/kit-wave/s81_head/kit1/tools"; skipd.mkdir()
    (skipd / "x_stamp.json").write_text(f"rt/{E}")
    got = m.kit_names(roots=[tmp_path])
    assert got == {A, B, C + "0" * 28}
    assert len(m.kit_names(roots=[tmp_path], max_files=1)) >= 1 and any("PRUNE refs cap: kits" in l for l in m.LOGS)
    t = m.refs_text(sources=("kits",), kits={"roots": [tmp_path]})
    assert f"rt/{A}" in t and "kits 3," in m.LOGS[-1] and "kits=" in m.LOGS[-1]


def test_bind_stamps_of_live_rows_and_plan_sidecars(monkeypatch, tmp_path):
    m = load(monkeypatch)
    bo = tmp_path / "kv_bind_1"; bo.mkdir()
    (bo / "bind_tool.json").write_text(f'{{"generators": {{}}, "tools_sha": "{A}"}}')
    (bo / "big_bind_latency.json").write_text(f"rt/{E}")                      # not a stamp file
    pb = tmp_path / "kv_postbind_1"; pb.mkdir()
    (pb / "tree_precheck.json").write_text(f'{{"findings": ["WARN launch rt /srv/c/rt/{B}: x"]}}')
    por = tmp_path / "plan_of_record"; (por / "bind_of_record").mkdir(parents=True)
    (por / "bind_of_record/provenance_bind.json").write_text(f"OT_RT_TOOLS=/s/rt/{C}/tools")
    (tmp_path / "autopilot").mkdir()
    (tmp_path / "autopilot/kit_wave.json").write_text(json.dumps({"dies": {"d": {
        "plan": str(por / "plan.json"), "kit_rtl": {"bind_out": str(bo), "note": "x"}, "bind_copy_of_record": [str(pb), "/nonexistent"],
        "kit_rtl_prev_old": {"bind_out": str(tmp_path / "gone")}}}}))
    assert m.bind_names(roots=[tmp_path]) == {A, B, C}
    t = m.refs_text(sources=("binds",), binds={"roots": [tmp_path]})
    assert f"rt/{B}" in t and "binds 3" in m.LOGS[-1]
    (tmp_path / "autopilot/kit_wave.json").write_text("{not json")
    assert m.RT_PINS_UNREADABLE in m.refs_text(sources=("binds",), binds={"roots": [tmp_path]})        # unreadable -> skip the prune run


def test_lane_private_specs_recent_json_sh_env_depth_3(monkeypatch, tmp_path):
    m = load(monkeypatch)
    rt = tmp_path / "rt"; rt.mkdir()
    (rt / "x.json").write_text(f"rt/{E}")                                      # the rt tree itself is never scanned
    (tmp_path / "LANE/sub").mkdir(parents=True)
    (tmp_path / "LANE/spec.json").write_text(f'{{"tools_rt": "/s/rt/{A}"}}')
    (tmp_path / "LANE/sub/run.sh").write_text(f"OT_RT_TOOLS=/s/rt/{B}/tools")
    (tmp_path / "LANE/sub/a.env").write_text(f"REBIND={C}")
    (tmp_path / "LANE/sub/a.txt").write_text(f"rt/{E}")                        # not a spec extension
    (tmp_path / "LANE/sub/deep/deeper").mkdir(parents=True)
    (tmp_path / "LANE/sub/deep/deeper/x.json").write_text(f"rt/{E}")           # depth 4: out
    (tmp_path / "LANE/old.json").write_text(f"rt/{D}"); os.utime(tmp_path / "LANE/old.json", (1, 1))
    (tmp_path / "top.sh").write_text(f"rt/{E[:-1]}9")
    (tmp_path / "LANE/adm/X1").mkdir(parents=True)
    (tmp_path / "LANE/adm/X1/BUNDLE.json").write_text('{"tools_rt": "/s/rt/f1b2c3d4e5fb"}')       # <lane>/<a>/<b>/file: the admission bundles
    got = m.lane_names(root=tmp_path)
    assert got == {A, B, C, E[:-1] + "9", "f1b2c3d4e5fb"}
    assert m.lane_names(root=tmp_path, max_files=1) and any("PRUNE refs cap: lanes" in l for l in m.LOGS)
    t = m.refs_text(sources=("lanes",), lanes={"root": tmp_path})
    assert f"rt/{A}" in t and "lanes 5" in m.LOGS[-1]


def test_refs_scan_over_budget_skips_the_prune_run(monkeypatch, tmp_path):
    m = load(monkeypatch)
    (tmp_path / "LANE").mkdir(); (tmp_path / "LANE/a.json").write_text(f"rt/{A}")
    monkeypatch.setattr(m, "REFS_BUDGET_S", -1.0)
    assert m.RT_PINS_UNREADABLE in m.refs_text(sources=("lanes",), lanes={"root": tmp_path}) and any("exceeded" in l for l in m.LOGS)


def test_in_use_sees_cmdline_environ_cwd_exe_and_fds(monkeypatch, tmp_path):
    m = load(monkeypatch)
    rt = tmp_path / "rt"; names = ["%012x" % (0xabc000 + i) for i in range(6)]
    for n in names:
        (rt / n / "tools").mkdir(parents=True)
    proc = tmp_path / "proc"; proc.mkdir()
    _fake_proc(proc, 11, cmd=f"python3 {rt / names[0]}/tools/x.py")
    _fake_proc(proc, 12, environ=["A=1", f"OT_RT_TOOLS={rt / names[1]}/tools"])
    _fake_proc(proc, 13, cwd=str(rt / names[2] / "tools"))
    _fake_proc(proc, 14, exe=str(rt / names[3] / "tools"))
    _fake_proc(proc, 15, fds=[str(rt / names[4] / "tools")])
    for i in range(5):
        assert m.in_use(rt / names[i], proc=str(proc)) == [11 + i], i
    assert m.in_use(rt / names[5], proc=str(proc)) == []


def test_live_reference_text_has_exe_environ_and_fake_docker(monkeypatch, tmp_path):
    m = load(monkeypatch)
    proc = tmp_path / "proc"; proc.mkdir()
    _fake_proc(proc, 21, environ=[f"OT_RT_TOOLS=/srv/c/rt/{A}/tools"], exe=f"/srv/c/rt/{B}/tools/bin/x")
    t = m.live_reference_text(proc=str(proc), admit_logs=(), docker=False)
    assert f"rt/{A}" in t and B in t
    import subprocess
    calls = []

    def fake_run(cmd, **kw):
        calls.append(cmd[:2])
        if cmd[:2] == ["docker", "ps"]:
            return subprocess.CompletedProcess(cmd, 0, "abc123\n", "")
        if cmd[:2] == ["docker", "inspect"]:
            return subprocess.CompletedProcess(cmd, 0, f'/c1 ["OT_RT_TOOLS=/srv/c/rt/{C}/tools"] {{"ot.unit":"oth-x"}} ["sleep"] []\n', "")
        return subprocess.CompletedProcess(cmd, 1, "", "no bus")
    monkeypatch.setattr(m.S, "run", fake_run)
    monkeypatch.setattr("shutil.which", lambda x: "/usr/bin/docker")
    t = m.live_reference_text(proc=str(proc), admit_logs=(), docker=True)
    assert f"rt/{C}" in t and ["docker", "inspect"] in calls and m.RT_PINS_UNREADABLE not in t


def test_docker_that_fails_makes_the_prune_skip(monkeypatch, tmp_path):
    m = load(monkeypatch)
    import subprocess
    monkeypatch.setattr(m.S, "run", lambda cmd, **kw: subprocess.CompletedProcess(cmd, 1, "", "permission denied"))
    monkeypatch.setattr("shutil.which", lambda x: "/usr/bin/docker")
    proc = tmp_path / "proc"; proc.mkdir()
    t = m.live_reference_text(proc=str(proc), admit_logs=(), docker=True)
    assert m.RT_PINS_UNREADABLE in t and any("docker unreadable" in l for l in m.LOGS)
    rt = tmp_path / "rt"
    for i in range(6):
        d = rt / ("%012x" % (0xabc000 + i)); d.mkdir(parents=True); os.utime(d, (1000 + i, 1000 + i))
    os.symlink("%012x" % 0xabc005, rt / "current")
    monkeypatch.setattr(m, "live_reference_text", lambda *a, **k: m.RT_PINS_UNREADABLE)
    monkeypatch.setattr(m, "refs_text", lambda *a, **k: "")
    assert m.prune_snapshots(rt, keep=3, text="", rm=lambda d: None) == []


def test_prune_keeps_a_snapshot_a_process_environ_names(monkeypatch, tmp_path):
    m = load(monkeypatch)
    monkeypatch.setattr(m, "live_reference_text", lambda *a, **k: "")
    monkeypatch.setattr(m, "refs_text", lambda *a, **k: "")
    rt = tmp_path / "rt"; names = ["%012x" % (0xabc000 + i) for i in range(8)]
    for i, n in enumerate(names):
        (rt / n).mkdir(parents=True); os.utime(rt / n, (1000 + i, 1000 + i))
    os.symlink(names[7], rt / "current")
    proc = tmp_path / "proc"; proc.mkdir()
    _fake_proc(proc, 31, environ=[f"X={rt / names[1]}/tools"])
    real = m.in_use
    monkeypatch.setattr(m, "in_use", lambda d: real(d, proc=str(proc)))
    gone = m.prune_snapshots(rt, keep=3, text="", rm=lambda d: None)
    assert names[1] not in gone and names[0] in gone
