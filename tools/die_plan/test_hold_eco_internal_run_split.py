"""SPLIT 12-25 (S81-COL): hold_eco_internal_run.py as two jobs (--stop-after-route, then --signoff-only), the floor per phase, one corner at a time."""
import json
import os
import subprocess
import sys
import threading
import time
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as H  # noqa: E402
import route_bind as RB  # noqa: E402

CFG = "export MAX_ROUTING_LAYER = M9\nexport DETAILED_ROUTE_ARGS = -droute_end_iter 5\n"


@pytest.fixture
def world(tmp_path, monkeypatch):
    """a saved legal insert whose route is run again (--resume-route-from), so main() goes through route, counts, refill and sign-off with stubbed tools"""
    rt = tmp_path / "rt"
    ro = rt / "tools/die_plan/post_route_drv"
    ro.mkdir(parents=True)
    for f in ("hold_eco_internal_insert.tcl", "hold_eco_internal_route.tcl"):
        (ro / f).write_text("#")
    (rt / "tools/die_plan/hold_eco_internal.py").write_text("#")
    base, kit, so1, old = tmp_path / "asap7/u/base", tmp_path / "kit", tmp_path / "so1", tmp_path / "old"
    base.mkdir(parents=True)
    kit.mkdir()
    (base / "6_final.odb").write_text("base db")
    (base / "6_final.v").write_text("old netlist")
    (kit / "config.mk").write_text(CFG)
    for c in ("tt", "ff"):
        (so1 / c).mkdir(parents=True)
        (so1 / c / "session.tcl").write_text("#")
        (so1 / c / "cmd.sh").write_text("docker run -v /nomcap_src:/nomcap:ro x\n")
    for f in H.RESUME_FILES:
        (old / f).parent.mkdir(parents=True, exist_ok=True)
        (old / f).write_text("x\n")
    (old / "in/6_final.odb").unlink()
    os.link(base / "6_final.odb", old / "in/6_final.odb")
    (old / "ins/drv.log").write_text("removed 7 filler cells\nDRV check_placement OK\n")
    (old / "RESULT.json").write_text(json.dumps({"base": str(base), "kit": str(kit), "name": "u", "routed": str(base / "6_final.odb"), "exit": 3,
                                                 "why": "incremental route failed (ins/route.log)", "limits": {}, "steps": {}}))
    log = []

    def run(cmd, log_=None, dry=False, **kw):
        cmd = [str(x) for x in cmd]
        if any(x.endswith("hold_eco_internal_route.tcl") for x in cmd):
            log.append("route")
            out = Path(next(x for x in cmd if x.endswith(":/out")).rsplit(":", 1)[0])
            (out / "route").mkdir(exist_ok=True)
            (out / "route/hei_routed.odb").write_text("routed")
            (out / "route/hei_drc.rpt").write_text("")
            Path(log_).write_text(world.route_log)
            return 0
        assert any(x.endswith("signoff.py") for x in cmd)
        log.append("signoff serial" if kw["env"].get("OT_SIGNOFF_SERIAL_CORNERS") == "1" else "signoff")
        so = Path(cmd[cmd.index("--out") + 1])
        so.mkdir()
        b = Path(cmd[cmd.index("--base") + 1])
        (so / "signoff.json").write_text(json.dumps({"db": (b / "6_final.odb").read_text(), "v": (b / "6_final.v").read_text()}))
        return 0

    def sub(cmd, **kw):
        cmd = [str(x) for x in cmd]
        if "/wv.tcl" in cmd:
            log.append("netlist")
            b = Path(next(x for x in cmd if x.endswith(":/b")).rsplit(":", 1)[0])
            (b / "6_final.v").write_text("netlist of " + (b / "6_final.odb").read_text())
            return types.SimpleNamespace(stdout="WV_DONE\n", stderr="", returncode=0)
        if "/t.tcl" in cmd:
            mount = next(x for x in cmd if x.endswith((":/d", ":/d:ro")))
            if mount.endswith(":ro"):
                return types.SimpleNamespace(stdout="EMPTY_SITES 4\n", stderr="", returncode=0)
            log.append("refill")
            p = Path(mount.rsplit(":", 1)[0]) / "hei_routed.odb"
            p.write_text(p.read_text() + "+fill")                  # in place, as the real refill: a second one would show
            return types.SimpleNamespace(stdout="EMPTY_SITES_BEFORE 9\nEMPTY_SITES_AFTER 4\nFILL_DONE\n", stderr="", returncode=0)
        if "verdict" in cmd:
            return types.SimpleNamespace(returncode=0)
        assert cmd[0] == "git", cmd
        return types.SimpleNamespace(stdout="", returncode=128)
    receipts = []
    world = types.SimpleNamespace(route_log="OT_HEI_ROUTE obstructions base 5 written 5 temporary 0\nOT_HEI_ROUTE_DONE nets 3\n", count=lambda what: 5)
    monkeypatch.setattr(H, "run", run)
    monkeypatch.setattr(H.subprocess, "run", sub)
    def count(_user, out_, _image, odb_dir, odb_name):
        p = Path(odb_dir) / odb_name
        return world.count("base" if odb_name == "6_final.odb" else "refilled" if p.read_text().endswith("+fill") else "routed")
    monkeypatch.setattr(H, "count_obstructions", count)
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 200.0)
    monkeypatch.setattr(RB, "router_receipt", lambda db, rpt, *a, **k: receipts.append((Path(db).read_text(), k["obstructions"])))
    monkeypatch.setenv("OT_ROUTE_BIND_BUDGET_S", "1")
    base_args = ["--base", str(base), "--kit", str(kit), "--name", "u", "--rt", str(rt)]
    first = base_args + ["--first-signoff", str(so1), "--resume-route-from", str(old)]
    world.__dict__.update(tmp=tmp_path, base=base, args=base_args, first=first, log=log, receipts=receipts)
    return world


def _values(out):
    res = json.loads((out / "RESULT.json").read_text())
    return {k: res[k] for k in ("exit", "why", "final_signoff_rc", "filler_removed", "fill")}, (out / "so_out/signoff.json").read_text(), (out / "so.log").exists()


def test_two_jobs_give_the_sign_off_of_one_run(world):
    one, two = world.tmp / "one", world.tmp / "two"
    assert H.main(world.first + ["--out", str(one)]) == 0
    assert world.log == ["route", "refill", "netlist", "signoff"]
    del world.log[:]
    assert H.main(world.first + ["--out", str(two), "--stop-after-route"]) == H.RC_GATES_NOT_RUN
    assert world.log == ["route", "refill"] and not (two / "so_run").exists() and not (two / "so_out").exists()
    res = json.loads((two / "RESULT.json").read_text())
    assert res["exit"] == 5 and res["why"].startswith("ROUTED, SIGN-OFF NOT RUN") and "SIGNED" not in res["why"]
    rec = res["stopped_after_route"]
    assert rec["obstructions_out"] == 5 and rec["hei_routed_sha256"] == H.file_sha256(two / "ins/route/hei_routed.odb")
    assert (two / "ins/route/hei_routed.odb").read_text() == "routed+fill"            # recorded after the refill
    del world.log[:]
    assert H.main(world.args + ["--out", str(two), "--signoff-only"]) == 0
    assert world.log == ["netlist", "signoff"]                                         # no second refill
    assert _values(one) == _values(two)
    assert world.receipts == [("routed+fill", 5)] * 2


def _routed(world, name="o"):
    out = world.tmp / name
    assert H.main(world.first + ["--out", str(out), "--stop-after-route"]) == 5
    del world.log[:]
    return out


@pytest.mark.parametrize("what, text", [("db", "routed database"), ("drc", "DRC report"), ("base", "base database"), ("gone", "routed database"), ("result", "no RESULT.json"),
                                        ("other", "not the result of a --stop-after-route run"), ("name", "name"), ("tail", "already started")])
def test_the_second_job_refuses(world, what, text):
    out = _routed(world)
    args = world.args + ["--out", str(out), "--signoff-only"]
    if what == "db":
        (out / "ins/route/hei_routed.odb").write_text("changed")
    elif what == "drc":
        (out / "ins/route/hei_drc.rpt").write_text("violation type: Short\n")
    elif what == "base":
        (world.base / "6_final.odb").write_text("another base")
    elif what == "gone":
        (out / "ins/route/hei_routed.odb").unlink()
    elif what == "result":
        (out / "RESULT.json").unlink()
    elif what == "other":
        (out / "RESULT.json").write_text(json.dumps({"exit": 3, "why": "incremental route failed"}))
    elif what == "name":
        args[args.index("u")] = "v"
    elif what == "tail":
        (out / "so_run").mkdir()
    with pytest.raises(SystemExit) as e:
        H.main(args)
    assert text in str(e.value) and world.log == []


def test_a_finished_sign_off_is_not_run_twice(world):
    out = _routed(world)
    assert H.main(world.args + ["--out", str(out), "--signoff-only"]) == 0
    with pytest.raises(SystemExit, match="not the result of a --stop-after-route run waiting"):
        H.main(world.args + ["--out", str(out), "--signoff-only"])


def test_options_that_do_not_belong_together_are_refused(world):
    out = _routed(world)
    for extra in (["--threads", "4"], ["--allow-congestion=3"], ["--release-pass"], ["--stop-after-route"]):
        with pytest.raises(SystemExit):
            H.main(world.args + ["--out", str(out), "--signoff-only"] + extra)
    with pytest.raises(SystemExit, match="run of its own"):
        H.main(world.first + ["--out", str(world.tmp / "n"), "--stop-after-route", "--dry-run"])
    assert world.log == []


def test_serial_corners_reach_the_sign_off_only_when_asked(world):
    out = _routed(world)
    assert H.main(world.args + ["--out", str(out), "--signoff-only", "--serial-corners"]) == 0
    assert world.log == ["netlist", "signoff serial"]


def test_floor_by_phase_and_size():
    f = H.ask_floor_gb
    assert [f("route", b, on=True) for b in (1.0e9, 1.8e9, 1.8e9 + 1, 2.2e9, 2.2e9 + 1, None)] == [68, 68, 90, 90, 95, 95]
    assert [f(p, 1.0e9, on=True) for p in ("whole", "signoff")] == [95, 95]
    assert H.ROUTE_FLOOR_ON is False and f("route", 1.0e9) == 95            # off until the peaks of the insert and the refill are measured


@pytest.mark.parametrize("name, column", [
    ("dp_col_h9_r0_p6__t1__pv082a7609", True), ("col_h10_r2__t1__clac068e56", True), ("col_h9_r1__t1", True), ("ot_s81sl_leaf__t15", False),
    ("dp_sle_col_h9_r1__t1", False), ("col_pg3", False), ("cbn_col_h9", False), ("col_h9_r1x__t1", False)])
def test_what_a_column_is(name, column):
    assert H.is_column(name) is column


def test_the_column_floor_is_the_highest_peak_plus_a_quarter(monkeypatch):
    assert max(gb for gb, _ in H.COLUMN_PEAKS_GB.values()) * 1.25 <= H.column_floor_gb() == 65
    assert all(H.is_column(n) for n in H.COLUMN_PEAKS_GB)
    monkeypatch.setitem(H.COLUMN_PEAKS_GB, "col_h1_r1__t1", (60.0, "test"))
    assert H.column_floor_gb() == 75                                         # a higher peak raises the floor by itself
    assert [H.ask_floor_gb(p, b, column=True) for p in ("whole", "route", "signoff") for b in (None, 3e9)] == [75] * 6


def test_main_lets_a_column_in_at_its_own_floor_only(world, monkeypatch):
    monkeypatch.delenv("OT_HEI_ALLOW_SMALL_ASK", raising=False)
    args = list(world.first) + ["--out", str(world.tmp / "o"), "--stop-after-route"]
    col = list(args)
    col[col.index("--name") + 1] = "dp_col_h9_r0_p6__t1__pv082a7609"
    for limit, a, ok in ((65, args, False), (64, col, False), (65, col, True)):
        monkeypatch.setattr(H, "own_memory_limit_gb", lambda *x, **k: float(limit))
        if ok:                                                               # past the floor: stopped by the next check, this world's insert has another name
            with pytest.raises(SystemExit, match="needs a matching legal insert"):
                H.main(a)
        else:
            with pytest.raises(SystemExit, match="refusing, this job's memory limit is %d" % limit):
                H.main(a)


@pytest.mark.parametrize("on, limit, stops", [(False, 80, True), (True, 80, False), (True, 60, True)])
def test_main_uses_the_floor_of_the_route_job(world, monkeypatch, on, limit, stops):
    monkeypatch.setattr(H, "ROUTE_FLOOR_ON", on)
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: float(limit))
    monkeypatch.delenv("OT_HEI_ALLOW_SMALL_ASK", raising=False)
    args = world.first + ["--out", str(world.tmp / "o")]
    if stops:
        with pytest.raises(SystemExit, match="memory limit is %d" % limit):
            H.main(args + ["--stop-after-route"])
    else:
        assert H.main(args + ["--stop-after-route"]) == 5
        with pytest.raises(SystemExit, match="memory limit"):
            H.main(world.first + ["--out", str(world.tmp / "whole")])         # the whole job keeps 95


@pytest.mark.parametrize("env, most", [(None, 2), ("1", 1)])
def test_signoff_runs_its_corners_together_unless_serial(env, most, monkeypatch):
    """the executor line of signoff.py itself, run with a corner that counts how many run at once"""
    import concurrent.futures as cf
    src = (HERE / "signoff.py").read_text().splitlines()
    at = [i for i, x in enumerate(src) if "cf.ThreadPoolExecutor(" in x and "len(corners)" in x]
    assert len(at) == 1
    head = src[at[0]].strip()
    monkeypatch.delenv("OT_SIGNOFF_SERIAL_CORNERS", raising=False)
    if env:
        monkeypatch.setenv("OT_SIGNOFF_SERIAL_CORNERS", env)
    now, peak, lock = [0], [0], threading.Lock()

    def corner(c):
        with lock:
            now[0] += 1
            peak[0] = max(peak[0], now[0])
        time.sleep(0.2)
        with lock:
            now[0] -= 1
        return c
    ns = {"cf": cf, "os": os, "corners": ["tt", "ff"], "corner": corner}
    exec(head + "\n    got = [f.result() for f in [ex.submit(corner, c) for c in corners]]", ns)
    assert ns["got"] == ["tt", "ff"] and peak[0] == most


# ---- OBS-INPUT 12-25 (S81-COL col_h9_r2 pvf390b1f5): the obstruction limit compares with the database the route read, not with --base ------------------------------
def _obs(world, line, **count):
    world.route_log = (line + "\n" if line else "") + "OT_HEI_ROUTE_DONE nets 3\n"
    world.count = lambda what: count[what]
    out = world.tmp / "o"
    rc = H.main(world.first + ["--out", str(out)])
    return rc, json.loads((out / "RESULT.json").read_text())


LINE = "OT_HEI_ROUTE obstructions base 189148 written 189148 temporary 4815"


def test_keep_outs_added_before_the_route_are_no_leftover(world):
    rc, res = _obs(world, LINE, base=2278, routed=189148, refilled=189148)
    assert rc == 0
    assert (res["limits"]["obstructions_in"], res["limits"]["obstructions_out"], res["limits"]["obstructions_base_db"]) == (189148, 189148, 2278)


@pytest.mark.parametrize("count, text", [(dict(routed=189149, refilled=189149), "pg_obstructions_left route input 189148 output 189149"),
                                         (dict(routed=189147, refilled=189147), "pg_obstructions_left route input 189148 output 189147"),
                                         (dict(routed=189148, refilled=189149), "after the refill: route input 189148 output 189149"),
                                         (dict(routed=189148, refilled=None), "after the refill: route input 189148 output None"),
                                         (dict(routed=2278, refilled=2278), "pg_obstructions_left route input 189148 output 2278")])
def test_one_obstruction_too_many_or_too_few_is_refused(world, count, text):
    rc, res = _obs(world, LINE, base=2278, **count)
    assert rc == 4 and text in res["why"] and "signoff" not in world.log


@pytest.mark.parametrize("line", ["", "OT_HEI_ROUTE obstructions base", LINE + "\nOT_HEI_ROUTE obstructions base 7 written 7 temporary 0", "x " + LINE])
def test_an_unknown_input_count_is_refused_even_if_base_and_output_agree(world, line):
    rc, res = _obs(world, line, base=189148, routed=189148, refilled=189148)
    assert rc == 4 and "route input None output 189148" in res["why"] and "refill" not in res["why"] and "refill" not in world.log


def test_the_two_forms_of_the_line_the_route_step_writes():
    tcl = (HERE / "post_route_drv/hold_eco_internal_route.tcl").read_text()
    assert 'puts "OT_HEI_ROUTE obstructions base $hei_base_obs written $hei_left temporary [llength $hei_blocks]"' in tcl
    assert 'puts "OT_HEI_ROUTE resume removed $hei_ck_n temporary block rect(s) of the checkpoint, obstructions written $hei_left base $hei_ck_base"' in tcl
    assert H.route_input_obstructions(LINE + "\n" + LINE + "\n") == 189148                                                 # twice the same is one count
    assert H.route_input_obstructions("OT_HEI_ROUTE resume removed 5652 temporary block rect(s) of the checkpoint, obstructions written 387205 base 381553\n") == 381553
