"""BINCAP / HOLD-RESERVE 12-25: --max-cells-per-bin (the insert Tcl, run in tclsh on the real proc text) and --hold-reserve-ps (planner + supplied table)."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal as HEI  # noqa: E402
import hold_eco_internal_run as H  # noqa: E402

TCL = (HERE / "post_route_drv" / "hold_eco_internal_insert.tcl").read_text()
tclsh = pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")


def proc(name):
    m = re.search(r"^proc %s .*?^}\n" % name, TCL, re.M | re.S)
    assert m, name
    return m.group(0)


PROCS = "\n".join(proc(n) for n in ("ot_hei_choose", "ot_hei_bin_cap_refuse", "ot_hei_bin_commit"))
# db units 1000/um: a 10 um bin = 10000.  Rows 270 high from y=-2700..2700 over x 0..20000; cell width 324, site width 54.
PRE = r"""
set dbu 1000; set bindbu 10000; set mw 324; set guard 0; set mh 270; set rejects 0
set rows {}
for {set y -2700} {$y <= 2700} {incr y 270} { lappend rows [list $y 0 20000 R0 54] }
set occ [dict create]; set binc [dict create]; set binmax 0
"""


def run_tcl(body, cap):
    out = subprocess.run(["tclsh"], input=PRE + "set bincap %d\n" % cap + PROCS + "\n" + body, capture_output=True, text=True, timeout=60)
    return out


def sites(stdout):
    return [tuple(map(int, ln.split()[1:3])) for ln in stdout.splitlines() if ln.startswith("SITE")]


def pick(n, cap, pre=""):
    r = run_tcl(pre + "set ch [ot_hei_choose 9800 0 7200 %d]\nforeach s $ch { puts \"SITE $s\" }\nputs \"N [llength $ch]\"\n" % n, cap)
    assert r.returncode == 0, r.stderr + r.stdout
    return sites(r.stdout), r.stdout


def bin_of(s):
    return (s[0] // 10000, s[1] // 10000)


@tclsh
def test_cap_off_is_the_plain_choice():
    off, _ = pick(4, 0)
    assert len(off) == 4 and len({bin_of(s) for s in off}) >= 1
    assert pick(4, 0)[0] == off


@tclsh
def test_cap_limits_cells_per_bin_within_one_choice_and_takes_the_next_site():
    plain, _ = pick(4, 0)
    capped, _ = pick(4, 1)
    assert len(capped) == 4 and len({bin_of(s) for s in capped}) == 4          # one per bin
    assert len({bin_of(s) for s in plain}) < 4                                  # the cap changed the choice
    c2, _ = pick(4, 2)
    counts = {}
    for s in c2:
        counts[bin_of(s)] = counts.get(bin_of(s), 0) + 1
    assert len(c2) == 4 and max(counts.values()) <= 2


@tclsh
def test_cells_placed_so_far_count_and_a_full_bin_is_avoided():
    pre = "dict set binc 0,0 3\ndict set binc 0,-1 3\n"            # the two bins left of x=10000 around cy=0 are full at cap 3
    capped, _ = pick(2, 3, pre)
    assert len(capped) == 2 and all(bin_of(s)[0] == 1 for s in capped)          # sites in the x >= 10000 bins only
    uncapped, _ = pick(2, 0, pre)
    assert any(bin_of(s)[0] == 0 for s in uncapped)


@tclsh
def test_commit_counts_cells_and_keeps_the_maximum():
    r = run_tcl("ot_hei_bin_commit {{100 0} {200 0} {10100 0}}\nputs \"MAX $binmax\"\nputs \"B [dict get $binc 0,0] [dict get $binc 1,0]\"\n"
                "ot_hei_bin_commit {{300 0}}\nputs \"MAX $binmax\"\n", 2)
    assert r.returncode == 0 and r.stdout.split("\n")[:3] == ["MAX 2", "B 2 1", "MAX 3"]


REFUSE = "set ch [ot_hei_choose 9800 0 7200 %d]\nif {[catch {ot_hei_bin_cap_refuse CAP/D $ch %d 9800 0 7200 7.2} m]} { puts \"ERR $m\" } else { puts OK }\n"


@tclsh
def test_an_end_left_short_by_the_cap_alone_is_refused_by_name_and_everything_else_is_not():
    # every site within the radius sits in a full bin: the plain choice finds n sites, the capped one none -> refuse
    full = "foreach bx {-1 0 1} { foreach by {-1 0} { dict set binc $bx,$by 5 } }\n"
    r = run_tcl(full + REFUSE % (2, 2), 5)
    assert r.returncode == 0 and "OT_HEI bin_cap_refused capture CAP/D: 0 of 2 sites below 5 per 10 um bin within 7.2 um" in r.stdout and "ERR OT_HEI bin_cap refused capture CAP/D" in r.stdout
    assert "0,0=5" in r.stdout                                              # the bin counts are named
    # cap off: no refusal
    r = run_tcl(full + REFUSE % (2, 2), 0)
    assert "OK" in r.stdout and "ERR" not in r.stdout
    # enough room: no refusal
    r = run_tcl(REFUSE % (2, 2), 5)
    assert "OK" in r.stdout
    # a plain shortage (the radius holds no n sites at all) stays the old skip, not a cap refusal
    r = run_tcl("set rows {}\nset ch {}\nif {[catch {ot_hei_bin_cap_refuse CAP/D $ch 2 9800 0 7200 7.2} m]} { puts \"ERR $m\" } else { puts OK }\n", 5)
    assert "OK" in r.stdout


def test_the_run_wires_the_cap_in_the_insert():
    assert "ot_hei_bin_cap_refuse $capture $chosen $n $cx $cy $rad $radius" in TCL and "ot_hei_bin_commit $chosen" in TCL
    assert TCL.index("ot_hei_bin_cap_refuse $capture") < TCL.index("OT_HEI skip no_site capture")
    assert 'if {$bincap > 0} { puts "OT_HEI bin_cap cap $bincap max_bin_count $binmax" }' in TCL and "OT_HEI_MAX_PER_BIN" in TCL


# ---- python side -----------------------------------------------------------------------------------------------------------------
def test_insert_cmd_carries_the_cap_only_when_asked():
    base = H.insert_cmd(["docker"], "n", 1, Path("/o"), Path("/ro"), Path("/k"), None, "img")
    assert "OT_HEI_MAX_PER_BIN" not in " ".join(base)
    cap = H.insert_cmd(["docker"], "n", 1, Path("/o"), Path("/ro"), Path("/k"), None, "img", 3)
    i = cap.index("OT_HEI_MAX_PER_BIN=3")
    assert cap[i - 1] == "-e" and i < cap.index("img")


def test_bin_cap_evidence():
    log = "x\nOT_HEI bin_cap cap 3 max_bin_count 2\n"
    assert H.bin_cap_evidence(log, 3) == (2, None)
    assert H.bin_cap_evidence(log, 4) == (None, None)
    assert H.bin_cap_evidence("OT_HEI bin_cap_refused capture a/D: 0 of 2\n", 3) == (None, "OT_HEI bin_cap_refused capture a/D: 0 of 2")


EP = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\ttt_setup_slack_ps\n"


def rows(ff):
    return HEI.read_endpoints(EP + "u/a/D\tu/s/Q\treg\treg\t%s\t600\n" % ff)


def test_planner_reserve_adds_to_the_target_and_default_is_unchanged():
    base = HEI.plan(rows(-20.0))
    assert base["summary"]["target_ps"] == HEI.TARGET_PS and base["cells"] == [("u/a/D", 2)]            # need 30 ps -> 2 cells
    r = HEI.plan(rows(-20.0), reserve_ps=40.0)
    assert r["summary"]["target_ps"] == 50.0 and r["summary"]["reserve_ps"] == 40.0 and r["cells"] == [("u/a/D", 3)]   # need 70 -> 3
    assert HEI.plan(rows(-20.0), reserve_ps=0.0)["cells"] == base["cells"]
    # selection unchanged: slack 5 ps (>= select 2) is not padded even with a reserve
    assert HEI.plan(rows(5.0), reserve_ps=40.0)["cells"] == []
    # the TT room cuts the larger count and the plan reports it partial (the run then refuses it)
    tight = HEI.read_endpoints(EP + "u/a/D\tu/s/Q\treg\treg\t-20\t100\n")
    assert HEI.plan(tight, reserve_ps=40.0)["summary"]["partial"] == 1 or HEI.plan(tight, reserve_ps=40.0)["summary"]["skipped"] == 1


def test_planner_cli_takes_reserve_ps(tmp_path, capsys):
    e, o = tmp_path / "e.tsv", tmp_path / "o.tsv"
    e.write_text(EP + "u/a/D\tu/s/Q\treg\treg\t-20\t600\n")
    assert HEI.main(["x", "plan", str(e), str(o), "--reserve-ps", "40"]) == 0
    assert "u/a/D\t3" in o.read_text() and '"reserve_ps": 40.0' in o.read_text()
    assert HEI.main(["x", "plan", str(e), str(o)]) == 0 and "u/a/D\t2" in o.read_text()
    assert HEI.main(["x", "plan", str(e), str(o), "--reserve-ps", "-1"]) == 2
    assert HEI.main(["x", "plan", str(e), str(o), "--bogus", "1"]) == 2


def test_supplied_table_is_raised_only_where_a_slack_is_measured(tmp_path):
    e = tmp_path / "e.tsv"
    e.write_text(EP + "u/a/D\tu/s/Q\treg\treg\t-20\t300\nu/b/D\tu/s/Q\treg\treg\t-20\t300\nu/b/D\tu/t/Q\treg\treg\t-60\t300\n")
    got, raised, unmatched = H.reserve_supplied([("u/a/D", 1), ("u/b/D", 9), ("u/z/D", 1)], e, 40.0)
    # a: need 70 -> 3 cells (from 1); b: worst slack -60 -> need 110 -> 4 cells, but the table's 9 is kept (max); z: no row, unchanged
    assert got == [("u/a/D", 3), ("u/b/D", 9), ("u/z/D", 1)] and raised == 1 and unmatched == 1
    assert H.reserve_supplied([("u/a/D", 1)], e, 0.0)[0] == [("u/a/D", 2)]            # reserve 0: target 10 -> need 30 -> 2: raised to what the target needs


# ---- main() through argparse ------------------------------------------------------------------------------------------------------
def test_main_refuses_the_new_options_with_a_custom_insert_resume_or_release_only(tmp_path, monkeypatch):
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 200.0)
    base = ["--base", str(tmp_path), "--kit", str(tmp_path), "--name", "x", "--out", str(tmp_path / "o")]
    for extra in (["--insert-tcl", "x"], ["--resume-route-from", str(tmp_path)], ["--release-only"]):
        for opt in (["--max-cells-per-bin", "3"], ["--hold-reserve-ps", "20"]):
            with pytest.raises(SystemExit) as e:
                H.main(base + extra + opt)
            assert "belong to the standard HB4 insert" in str(e.value)
    with pytest.raises(SystemExit) as e:
        H.main(base + ["--max-cells-per-bin", "-1"])
    assert "--max-cells-per-bin must be >= 0" in str(e.value)
    with pytest.raises(SystemExit) as e:
        H.main(base + ["--hold-reserve-ps", "-5"])
    assert "--hold-reserve-ps must be a number >= 0" in str(e.value)


def _fresh(tmp_path, monkeypatch, drv_log, extra, plan_file=None):
    """main() of a fresh run with every container / process stubbed: -> (rc, res, commands)"""
    rt = tmp_path / "rt"
    ro = rt / "tools/die_plan/post_route_drv"
    ro.mkdir(parents=True)
    for f in ("hold_eco_internal_insert.tcl", "hold_eco_internal_route.tcl"):
        (ro / f).write_text("#")
    (rt / "tools/die_plan/hold_eco_internal.py").write_text("#")
    base, kit, out, so1 = tmp_path / "base", tmp_path / "kit", tmp_path / "out", tmp_path / "so1"
    for d in (base, kit):
        d.mkdir()
    (base / "6_final.odb").write_text("odb")
    (kit / "config.mk").write_text("")
    for c in ("ff", "tt"):
        (so1 / c).mkdir(parents=True)
        (so1 / c / "session.tcl").write_text("#")
    (so1 / "tt" / "libraries.json").write_text("{}")
    (so1 / "ff" / "ep_ff.tsv").write_text("x")
    (so1 / "tt" / "ep_tt.tsv").write_text("x")
    calls = []

    def run(cmd, log=None, dry=False, **kw):
        calls.append(list(cmd))
        if log and Path(log).name == "drv.log":
            Path(log).write_text(drv_log)
            return 0
        if log and Path(log).name == "route.log":
            raise SystemExit("STOP after the insert")
        if log and Path(log).name == "plan.log":
            (out / "plan.tsv").write_text("u/a/D\t2\n# summary {}\n")
        return 0
    monkeypatch.setattr(H, "run", run)
    monkeypatch.setattr(H, "own_memory_limit_gb", lambda *a, **k: 200.0)
    monkeypatch.setattr(H, "native_tables", lambda so: True)
    monkeypatch.setattr(H, "libs_from_receipt", lambda p: (["/l/a.lib"], ["/OpenROAD-flow-scripts/a.lib"]))
    monkeypatch.setattr(H, "merge_endpoints", lambda d, o: (Path(o).write_text(EP + "u/a/D\tu/s/Q\treg\treg\t-20\t300\n"), 1)[1])
    monkeypatch.setattr(H, "check_limits", lambda *a, **k: [])
    monkeypatch.setattr(H, "welded_cmd", lambda *a, **k: ["welded"])
    monkeypatch.setattr(H, "welded_check", lambda *a, **k: (0, "", None))
    monkeypatch.setattr(H, "subprocess", type("S", (), {"Popen": staticmethod(lambda *a, **k: type("P", (), {"wait": lambda self: 0})()), "run": staticmethod(lambda *a, **k: type("R", (), {"returncode": 0, "stdout": "", "stderr": ""})()),
                                                         "TimeoutExpired": Exception, "SubprocessError": Exception, "PIPE": -1})())
    monkeypatch.setattr(H.shutil, "copytree", lambda s, d, **k: Path(d).mkdir(parents=True, exist_ok=True))
    argv = ["--base", str(base), "--kit", str(kit), "--name", "u", "--out", str(out), "--rt", str(rt), "--first-signoff", str(so1)] + extra
    try:
        rc = H.main(argv)
    except SystemExit as e:                                           # the stubs end the run somewhere after the insert: the commands up to then are the point
        rc = e.code
    res = json.loads((out / "RESULT.json").read_text()) if (out / "RESULT.json").is_file() else {}
    return rc, res, calls, out


def test_main_passes_the_cap_to_the_insert_container_and_records_the_evidence(tmp_path, monkeypatch):
    rc, res, calls, out = _fresh(tmp_path, monkeypatch, "DRV check_placement OK\nOT_HEI bin_cap cap 3 max_bin_count 2\n", ["--max-cells-per-bin", "3"])
    ins = [c for c in calls if "/out/drv.tcl" in c]
    assert ins and "OT_HEI_MAX_PER_BIN=3" in ins[0]
    assert json.loads((out / "INSERTED.json").read_text())["limits"]["max_cells_per_bin"] == {"cap": 3, "max_bin_count": 2}


def test_main_without_the_flag_adds_nothing(tmp_path, monkeypatch):
    rc, res, calls, out = _fresh(tmp_path, monkeypatch, "DRV check_placement OK\n", [])
    ins = [c for c in calls if "/out/drv.tcl" in c]
    assert ins and "OT_HEI_MAX_PER_BIN" not in " ".join(ins[0])
    lim = json.loads((out / "INSERTED.json").read_text())["limits"]
    assert "max_cells_per_bin" not in lim and "hold_reserve_ps" not in lim
    plan = [c for c in calls if "plan" in c and "hold_eco_internal.py" in " ".join(map(str, c))]
    assert plan and "--reserve-ps" not in plan[0]


def test_main_refuses_a_named_cap_refusal_and_missing_evidence(tmp_path, monkeypatch):
    rc, res, calls, out = _fresh(tmp_path, monkeypatch, "OT_HEI bin_cap_refused capture u/a/D: 0 of 2 sites below 3 per 10 um bin\n", ["--max-cells-per-bin", "3"])
    assert rc == 4 and "bin_cap_refused capture u/a/D" in res["why"]
    rc, res, calls, out = _fresh(tmp_path / "b", monkeypatch, "DRV check_placement OK\n", ["--max-cells-per-bin", "3"]) if (tmp_path / "b").mkdir() is None else None
    assert rc == 3 and "missing bin cap evidence" in res["why"]


def test_main_passes_the_reserve_to_the_planner_and_records_it(tmp_path, monkeypatch):
    rc, res, calls, out = _fresh(tmp_path, monkeypatch, "DRV check_placement OK\n", ["--hold-reserve-ps", "40"])
    plan = [c for c in calls if "hold_eco_internal.py" in " ".join(map(str, c)) and "plan" in c]
    assert plan and plan[0][-2:] == ["--reserve-ps", "40"]
    assert json.loads((out / "INSERTED.json").read_text())["limits"]["hold_reserve_ps"] == 40.0


def test_main_raises_a_supplied_plan_by_the_reserve_and_leaves_it_alone_without(tmp_path, monkeypatch):
    pf = tmp_path / "pad.tsv"
    pf.write_text("u/a/D\t1\n")
    rc, res, calls, out = _fresh(tmp_path, monkeypatch, "DRV check_placement OK\n", ["--plan-file", str(pf), "--skip-setup-room", "--hold-reserve-ps", "40"])
    assert "u/a/D\t3\n" in (out / "plan.tsv").read_text()                      # need 10 + 40 + 20 = 70 ps -> 3 cells
    assert json.loads((out / "INSERTED.json").read_text())["steps"]["reserve_supplied"] == {"raised": 1, "no_measured_slack": 0}
    rc, res, calls, out = _fresh(tmp_path / "b", monkeypatch, "DRV check_placement OK\n", ["--plan-file", str(pf), "--skip-setup-room"]) if (tmp_path / "b").mkdir() is None else None
    assert "u/a/D\t1\n" in (out / "plan.tsv").read_text() and "reserve_supplied" not in json.loads((out / "INSERTED.json").read_text())["steps"]


@tclsh
@pytest.mark.parametrize("val", ["abc", "-1", "2.5", "1e3"])
def test_a_bad_cap_value_fails_the_insert_in_tcl(val, tmp_path):
    """the validation block of ot_hei_run, executed on the real source lines (as a script file: an error ends it with a non-zero exit): a non-integer or
    negative OT_HEI_MAX_PER_BIN is an error, 0 / empty / 3 / unset are not"""
    m = re.search(r"^  set bincap 0\n.*?^  if \{!\[string is integer.*?\n", TCL, re.M | re.S)
    assert m, "validation block not found"
    block = m.group(0)

    def go(setup, tail):
        s = tmp_path / "t.tcl"
        s.write_text(setup + block + tail)
        return subprocess.run(["tclsh", str(s)], capture_output=True, text=True, timeout=60)
    bad = go("set ::env(OT_HEI_MAX_PER_BIN) %s\n" % val, "\nputs DONE\n")
    assert bad.returncode != 0 and "OT_HEI bad OT_HEI_MAX_PER_BIN %s" % val in bad.stderr and "DONE" not in bad.stdout
    for ok in ("0", "", "3"):
        r = go("set ::env(OT_HEI_MAX_PER_BIN) {%s}\n" % ok, "\nputs \"CAP $bincap\"\n")
        assert r.returncode == 0 and r.stdout.strip() == "CAP %s" % (ok or "0")
    unset = go("", "\nputs \"CAP $bincap\"\n")
    assert unset.returncode == 0 and unset.stdout.strip() == "CAP 0"
