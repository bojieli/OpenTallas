"""CLOSURE-DRC 12-19 PR (a): tools/die_plan/repair_gate.py (restore wire types + GATE-5) and its Tcl / OpenROAD helpers.

Three layers:
  * evaluate / log_hits / restore / gate5 with a fake docker runner (always run, no OpenROAD): the verdict terms and the
    exit-code / OUT contract of the Python driver;
  * the real thing: small LEF/DEF databases (nets typed FIXED / ROUTED by the DEF reader) driven through repair_gate_types.tcl,
    repair_gate_restore.tcl and repair_gate_netcount.py in the asap7lock image (skipped only when docker or the image is absent).

Every guard below was mutated in the source once and watched going red (fleet rule 12-16); the mutation each one kills is named."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
IMAGE = "openroad/orfs:asap7lock"
OR_BIN = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"


def _load():
    spec = importlib.util.spec_from_file_location("repair_gate_under_test", HERE / "repair_gate.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RG = _load()


# ------------------------------------------------------------------ layer 1: verdict terms, no OpenROAD

BASE = {"signal_nets": 100, "wired": 98, "open": 2}
GOOD = {"signal_nets": 100, "wired": 100, "open": 0, "nets_missing": 0, "nets_unwired": 0}


def test_evaluate_passes_when_every_term_holds_and_wired_may_grow():
    ok, t = RG.evaluate(BASE, GOOD, [])
    assert ok and all(t.values())


def test_evaluate_fails_on_signal_net_count_change():
    ok, t = RG.evaluate(BASE, dict(GOOD, signal_nets=99), [])
    assert not ok and [k for k, v in t.items() if not v] == ["signal_nets_equal"]
    ok, t = RG.evaluate(BASE, dict(GOOD, signal_nets=101), [])
    assert not ok and [k for k, v in t.items() if not v] == ["signal_nets_equal"]


def test_evaluate_fails_when_wired_drops_below_base():
    ok, t = RG.evaluate({"signal_nets": 100, "wired": 100, "open": 0}, dict(GOOD, wired=99, open=0), [])
    assert not ok and [k for k, v in t.items() if not v] == ["wired_not_below_base"]


def test_evaluate_fails_on_an_open_net():
    ok, t = RG.evaluate({"signal_nets": 100, "wired": 90, "open": 10}, dict(GOOD, wired=99, open=1), [])
    assert not ok and [k for k, v in t.items() if not v] == ["open_zero"]


def test_evaluate_fails_on_listed_net_missing_or_unwired():
    for k in ("nets_missing", "nets_unwired"):
        ok, t = RG.evaluate(BASE, dict(GOOD, **{k: 1}), [])
        assert not ok and [n for n, v in t.items() if not v] == ["listed_nets_present_and_wired"]


def test_evaluate_fails_on_a_route_log_hit():
    ok, t = RG.evaluate(BASE, GOOD, ["[WARNING STA-0361] x"])
    assert not ok and [n for n, v in t.items() if not v] == ["route_log_clean"]


def test_log_hits_match_the_three_patterns_only(tmp_path):
    p = tmp_path / "r.log"
    p.write_text("fine\n[WARNING STA-0361] no liberty\nport foo not found\ninstance has no pins\nSTA-0360 other\n")
    assert [h.split()[0] for h in RG.log_hits(p)] == ["[WARNING", "port", "instance"]


def test_evaluate_fails_closed_when_nothing_was_counted():
    # MUTATION: drop the `signal_nets <= 0` check -> two empty databases (0 == 0, 0 >= 0, open 0) read PASS -> red
    zero = {"signal_nets": 0, "wired": 0, "open": 0}
    for b, o in ((zero, zero), (zero, GOOD), (BASE, dict(GOOD, signal_nets=0, wired=0))):
        with pytest.raises(RG.CannotCount):
            RG.evaluate(b, o, [])


def test_evaluate_fails_closed_on_absent_count_keys():
    # MUTATION: read the keys with .get(k, 0) instead of requiring them -> red
    for k in ("signal_nets", "wired", "open"):
        with pytest.raises(RG.CannotCount):
            RG.evaluate({kk: v for kk, v in BASE.items() if kk != k}, GOOD, [])
        with pytest.raises(RG.CannotCount):
            RG.evaluate(BASE, {kk: v for kk, v in GOOD.items() if kk != k}, [])


def test_evaluate_fails_closed_on_an_empty_or_uncounted_nets_list():
    # MUTATION: drop the `nets_listed <= 0` check, or the nets_* key requirement -> red
    ok, _ = RG.evaluate(BASE, dict(GOOD, nets_listed=3), [], need_nets=True)
    assert ok
    with pytest.raises(RG.CannotCount):
        RG.evaluate(BASE, dict(GOOD, nets_listed=0), [], need_nets=True)
    for k in ("nets_listed", "nets_missing", "nets_unwired"):
        with pytest.raises(RG.CannotCount):
            RG.evaluate(BASE, {kk: v for kk, v in dict(GOOD, nets_listed=3).items() if kk != k}, [], need_nets=True)
    with pytest.raises(RG.CannotCount):
        RG.evaluate(BASE, {kk: v for kk, v in GOOD.items() if kk not in ("nets_listed",)}, [], need_nets=True)


def _counts_runner(base, out):
    def run(argv, capture_output=False, text=False, **kw):
        s = " ".join(argv)
        r = types.SimpleNamespace(returncode=0, stdout="", stderr="")
        if "image inspect" in s:
            r.stdout = "sha256:" + "cd" * 32
        elif "repair_gate_netcount.py" in s:
            d = out if any(a.endswith("/db.odb") for a in argv) else base
            r.stdout = ("NETCOUNT " + json.dumps(d) + "\n") if d is not None else ""
        return r
    return run


def _gate_fake(tmp_path, base, out, nets_text=None):
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "db.odb").write_bytes(b"d")
    nets = None
    if nets_text is not None:
        nets = tmp_path / "n.txt"
        nets.write_text(nets_text)
    return RG.gate5(tmp_path / "base.odb", tmp_path / "db.odb", nets, image=IMAGE, runner=_counts_runner(base, out), dk=["docker"])


def test_gate5_exit_2_not_1_for_zero_nets_empty_nets_file_and_one_missing_count(tmp_path):
    # MUTATION: gate5 reports FAIL instead of NOT_RUN for CannotCount (or lets it propagate) -> red
    zero = {"signal_nets": 0, "wired": 0, "open": 0}
    assert _gate_fake(tmp_path, zero, zero)["verdict"] == "NOT_RUN"
    assert _gate_fake(tmp_path, BASE, dict(GOOD, nets_listed=0), nets_text="")["verdict"] == "NOT_RUN"
    assert _gate_fake(tmp_path, BASE, None)["verdict"] == "NOT_RUN"           # one count did not come back
    assert _gate_fake(tmp_path, None, GOOD)["verdict"] == "NOT_RUN"
    assert _gate_fake(tmp_path, BASE, {"signal_nets": 100, "wired": 100})["verdict"] == "NOT_RUN"   # a key missing
    assert _gate_fake(tmp_path, BASE, GOOD)["verdict"] == "PASS"
    assert _gate_fake(tmp_path, BASE, dict(GOOD, nets_listed=1, nets_missing=1), nets_text="x\n")["verdict"] == "FAIL"


def test_cli_clk_freeze_tcl_reaches_restore(monkeypatch):
    seen = {}
    monkeypatch.setattr(RG, "restore", lambda *a, **k: seen.update(k) or dict(status="RESTORED", restored=0, unchanged=0, failed=0))
    RG.main(["restore", "--base", "b", "--in", "i", "--out", "o", "--clk-freeze-tcl", "/x/cf.tcl"])
    assert seen["clk_freeze"] == "/x/cf.tcl"
    seen.clear()
    RG.main(["restore", "--base", "b", "--in", "i", "--out", "o"])
    assert seen["clk_freeze"] is None


def test_clk_freeze_tcl_is_mounted_and_named_in_the_container_env(tmp_path):
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "rep.odb").write_bytes(b"r")
    d2 = tmp_path / "other"
    d2.mkdir()
    (d2 / "cf.tcl").write_text("")
    run = _fake_runner({})
    RG.restore(tmp_path / "base.odb", tmp_path / "rep.odb", tmp_path / "out.odb", IMAGE, runner=run, dk=["docker"], clk_freeze=d2 / "cf.tcl")
    runs = [c for c in run.calls if "repair_gate_restore.tcl" in " ".join(c)]
    flat = " ".join(runs[0])
    assert "%s:/m" % d2.resolve() in flat and "OT_CLK_FREEZE_TCL=/m" in flat and flat.count("OT_CLK_FREEZE_TCL=") == 1
    assert all("OT_CLK_FREEZE_TCL" not in " ".join(c) for c in _fake_calls_default(tmp_path))


def _fake_calls_default(tmp_path):
    run = _fake_runner({})
    RG.restore(tmp_path / "base.odb", tmp_path / "rep.odb", tmp_path / "out.odb", IMAGE, runner=run, dk=["docker"])
    return run.calls


# fake docker: answers the netcount / restore calls from canned data and records argv

def _fake_runner(counts, restore_line=None, write_out=True):
    calls = []

    def run(argv, capture_output=False, text=False, **kw):
        calls.append(argv)
        r = types.SimpleNamespace(returncode=0, stdout="", stderr="")
        s = " ".join(argv)
        if "image inspect" in s:
            r.stdout = "sha256:" + "ab" * 32 + "\n"
        elif "repair_gate_netcount.py" in s:
            key = "out" if any(a.startswith("/m") and a.endswith("/db.odb") for a in argv) else "base"
            r.stdout = "NETCOUNT " + json.dumps(counts[key]) + "\n"
        elif "repair_gate_types.tcl" in s:
            for a in argv:
                if a.startswith("OT_TYPES="):
                    host = _host(argv, a.split("=", 1)[1])
                    Path(host).write_text("n1\t96\n")
        elif "repair_gate_restore.tcl" in s:
            r.stdout = (restore_line or "OT_RESTORE restored 1 unchanged 0 failed 0") + "\n"
            if write_out:
                for a in argv:
                    if a.startswith("OT_OUT="):
                        Path(_host(argv, a.split("=", 1)[1])).write_bytes(b"restored")
        return r

    run.calls = calls
    return run


def _host(argv, cpath):
    """map /mN/name back to the host dir mounted at /mN"""
    mnt, name = cpath.rsplit("/", 1)
    for i, a in enumerate(argv):
        if a == "-v" and argv[i + 1].split(":")[1] == mnt:
            return "%s/%s" % (argv[i + 1].split(":")[0], name)
    raise AssertionError(cpath)


def test_restore_k_zero_keeps_out_and_reports_counts(tmp_path):
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "rep.odb").write_bytes(b"r")
    res = RG.restore(tmp_path / "base.odb", tmp_path / "rep.odb", tmp_path / "out.odb", IMAGE, runner=_fake_runner({}), dk=["docker"])
    assert res["status"] == "RESTORED" and res["restored"] == 1 and (tmp_path / "out.odb").is_file()
    assert res["out_sha256"] == RG.sha256(tmp_path / "out.odb")


def test_restore_failed_leaves_no_out_even_if_the_script_wrote_one(tmp_path):
    # MUTATION: leave a written OUT in place when K > 0 (drop the unlink in restore) -> red
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "rep.odb").write_bytes(b"r")
    run = _fake_runner({}, restore_line="OT_RESTORE FAIL n1 length\nOT_RESTORE restored 0 unchanged 0 failed 1", write_out=True)
    res = RG.restore(tmp_path / "base.odb", tmp_path / "rep.odb", tmp_path / "out.odb", IMAGE, runner=run, dk=["docker"])
    assert res["status"] == "FAILED" and res["failed"] == 1 and not (tmp_path / "out.odb").exists()


def test_restore_without_a_count_line_is_not_run(tmp_path):
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "rep.odb").write_bytes(b"r")
    res = RG.restore(tmp_path / "base.odb", tmp_path / "rep.odb", tmp_path / "out.odb", IMAGE,
                     runner=_fake_runner({}, restore_line="garbage", write_out=False), dk=["docker"])
    assert res["status"] == "NOT_RUN"


def test_restore_removes_a_stale_out_before_running(tmp_path):
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "rep.odb").write_bytes(b"r")
    (tmp_path / "out.odb").write_bytes(b"stale")
    res = RG.restore(tmp_path / "base.odb", tmp_path / "rep.odb", tmp_path / "out.odb", IMAGE,
                     runner=_fake_runner({}, restore_line="OT_RESTORE restored 0 unchanged 0 failed 0", write_out=False), dk=["docker"])
    assert res["status"] == "FAILED" and not (tmp_path / "out.odb").exists()


def test_main_exit_codes_restore_and_gate5(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(RG, "restore", lambda *a, **k: dict(status="FAILED", restored=0, unchanged=0, failed=2))
    assert RG.main(["restore", "--base", "b", "--in", "i", "--out", "o"]) == 1
    monkeypatch.setattr(RG, "restore", lambda *a, **k: dict(status="RESTORED", restored=3, unchanged=1, failed=0))
    assert RG.main(["restore", "--base", "b", "--in", "i", "--out", "o"]) == 0
    assert "OT_RESTORE restored 3 unchanged 1 failed 0" in capsys.readouterr().out
    monkeypatch.setattr(RG, "restore", lambda *a, **k: dict(status="NOT_RUN", reason="x"))
    assert RG.main(["restore", "--base", "b", "--in", "i", "--out", "o"]) == 2
    for verdict, rc in (("PASS", 0), ("FAIL", 1), ("NOT_RUN", 2)):
        monkeypatch.setattr(RG, "gate5", lambda *a, _v=verdict, **k: dict(verdict=_v))
        out = tmp_path / ("r_%s.json" % verdict)
        assert RG.main(["gate5", "--base", "b", "--db", "d", "--out", str(out)]) == rc
        assert json.loads(out.read_text())["verdict"] == verdict


def test_gate5_missing_input_is_not_run(tmp_path):
    (tmp_path / "base.odb").write_bytes(b"b")
    assert RG.gate5(tmp_path / "base.odb", tmp_path / "nope.odb")["verdict"] == "NOT_RUN"
    (tmp_path / "db.odb").write_bytes(b"d")
    assert RG.gate5(tmp_path / "base.odb", tmp_path / "db.odb", route_log=tmp_path / "nolog")["verdict"] == "NOT_RUN"


def test_gate5_uncountable_database_is_not_run_never_a_pass(tmp_path):
    (tmp_path / "base.odb").write_bytes(b"b")
    (tmp_path / "db.odb").write_bytes(b"d")
    run = lambda argv, **k: types.SimpleNamespace(returncode=1, stdout="", stderr="boom")
    assert RG.gate5(tmp_path / "base.odb", tmp_path / "db.odb", runner=run, dk=["docker"])["verdict"] == "NOT_RUN"


# ------------------------------------------------------------------ layer 2: real databases in the image

LEF = """VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
UNITS
  DATABASE MICRONS 1000 ;
END UNITS
MANUFACTURINGGRID 0.001 ;
LAYER M1
  TYPE ROUTING ;
  DIRECTION HORIZONTAL ;
  PITCH 0.054 ;
  WIDTH 0.018 ;
  SPACING 0.018 ;
END M1
LAYER V1
  TYPE CUT ;
END V1
LAYER M2
  TYPE ROUTING ;
  DIRECTION VERTICAL ;
  PITCH 0.054 ;
  WIDTH 0.018 ;
  SPACING 0.018 ;
END M2
SITE core
  CLASS CORE ;
  SIZE 0.054 BY 0.27 ;
END core
MACRO CELL
  CLASS CORE ;
  ORIGIN 0 0 ;
  SIZE 0.54 BY 0.27 ;
  SITE core ;
  PIN A
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M1 ;
        RECT 0 0.10 0.10 0.14 ;
    END
  END A
  PIN Z
    DIRECTION OUTPUT ;
    USE SIGNAL ;
    PORT
      LAYER M1 ;
        RECT 0.44 0.10 0.54 0.14 ;
    END
  END Z
END CELL
END LIBRARY
"""

# net -> (typed in the repaired db, typed in the base db); None = no wire.  Three-point wire so the length is more than a segment.
NETS = ["a", "b", "c", "d"]


def _def(types_by_net, nets=NETS, extras=False):
    comps = "".join(" - u%d CELL + PLACED ( %d 0 ) N ;\n" % (i, 1000 * i) for i in range(2 * len(nets)))
    body = ""
    for i, n in enumerate(nets):
        t = types_by_net.get(n)
        wire = ""
        if t:
            x = 100 + 1000 * (2 * i)
            wire = "\n   + %s M2 ( %d 120 ) ( %d 500 ) ( %d 900 )" % (t, x, x, x)
        body += " - %s ( u%d Z ) ( u%d A )%s ;\n" % (n, 2 * i, 2 * i + 1, wire)
    nn, nc, special = len(nets), 2 * len(nets), ""
    if extras:
        # nets the count must NOT see, all unwired: a POWER-typed net with 2 pins, a 1-pin signal net, a SPECIALNETS signal net
        comps += "".join(" - u%d CELL + PLACED ( %d 1000 ) N ;\n" % (100 + k, 1000 * k) for k in range(5))
        body += " - pw ( u100 Z ) ( u101 A ) + USE POWER ;\n - one ( u102 Z ) ;\n"
        nn += 2
        nc += 5
        special = "SPECIALNETS 1 ;\n - sp ( u103 Z ) ( u104 A ) + USE SIGNAL ;\nEND SPECIALNETS\n"
    return """VERSION 5.8 ;
DESIGN top ;
UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 12000 2000 ) ;
COMPONENTS %d ;
%sEND COMPONENTS
%sNETS %d ;
%sEND NETS
END DESIGN
""" % (nc, comps, special, nn, body)


def _docker_ready():
    if not shutil.which("docker"):
        return False
    return subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0


needs_image = pytest.mark.skipif(not _docker_ready(), reason="docker image %s absent: the fake-runner tests above still guard the contract" % IMAGE)


def _orun(d, script, env=None, python=False):
    cmd = ["docker", "run", "--rm", "--network", "none", "-u", "%d:%d" % (os.getuid(), os.getgid()),
           "-v", "%s:/w" % d, "-v", "%s:/dp:ro" % HERE]
    for k, v in (env or {}).items():
        cmd += ["-e", "%s=%s" % (k, v)]
    return subprocess.run(cmd + [IMAGE, OR_BIN, "-no_init"] + (["-python"] if python else []) + ["-exit", script], capture_output=True, text=True)


def _mkdb(d, name, types_by_net, nets=NETS, extras=False):
    (d / "t.lef").write_text(LEF)
    (d / (name + ".def")).write_text(_def(types_by_net, nets, extras))
    (d / "mk.tcl").write_text("read_lef /w/t.lef\nread_def /w/%s.def\nwrite_db /w/%s.odb\n" % (name, name))
    r = _orun(d, "/w/mk.tcl")
    assert (d / (name + ".odb")).is_file(), r.stdout + r.stderr
    return d / (name + ".odb")


def _types(d, odb):
    out = d / (odb.stem + ".types.txt")
    r = _orun(d, "/dp/repair_gate_types.tcl", {"OT_IN": "/w/" + odb.name, "OT_TYPES": "/w/" + out.name})
    assert out.is_file(), r.stdout + r.stderr
    return dict(ln.split("\t") for ln in out.read_text().splitlines())


def _shapes(d, odb):
    """per-net wire point/shape signature: the full op dump of the wire (opcode & operand list) with the type bits masked"""
    (d / "sh.tcl").write_text("""source /dp/clk_freeze.tcl
read_db /w/%s
set f [open /w/%s.shapes w]
foreach n [[ord::get_db_block] getNets] { set w [$n getWire]; if {$w eq "NULL" || $w eq ""} continue
  set s {}; for {set i 0} {$i < [$w length]} {incr i} { lappend s "[expr {[$w getOpcode $i] & 0x1F}]:[$w getData $i]" }
  puts $f "[$n getName] [$w length] $s" }
close $f
""" % (odb.name, odb.name))
    r = _orun(d, "/w/sh.tcl")
    p = d / (odb.name + ".shapes")
    assert p.is_file(), r.stdout + r.stderr
    return {ln.split()[0]: ln for ln in p.read_text().splitlines()}


def _restore(d, base, rep, out, shim=None):
    env = {"OT_IN": "/w/" + rep.name, "OT_OUT": "/w/" + out, "OT_TYPES": "/w/" + base.stem + ".types.txt"}
    if shim:
        env["OT_CLK_FREEZE_TCL"] = "/w/" + shim
    r = _orun(d, "/dp/repair_gate_restore.tcl", env)
    return r.stdout, (d / out)


@pytest.fixture(scope="module")
def dbs(tmp_path_factory):
    if not _docker_ready():
        pytest.skip("no image")
    d = tmp_path_factory.mktemp("rg")
    base = _mkdb(d, "base", {"a": "ROUTED", "b": "FIXED", "c": "ROUTED", "d": "ROUTED"})
    rep = _mkdb(d, "rep", {"a": "FIXED", "b": "FIXED", "c": "ROUTED", "d": "FIXED"})
    return d, base, rep


@needs_image
def test_real_fixture_types_are_what_the_tests_assume(dbs):
    d, base, rep = dbs
    assert _types(d, base) == {"a": "96", "b": "64", "c": "96", "d": "96"}
    assert _types(d, rep) == {"a": "64", "b": "64", "c": "96", "d": "64"}


@needs_image
def test_restore_retypes_fixed_in_repaired_routed_in_base_and_keeps_shapes(dbs):
    # MUTATION: skip the `lset a $j ROUTED` -> a and d stay FIXED, the post-check types != 96 counts them failed, no OUT -> red
    d, base, rep = dbs
    _types(d, base)
    out, odb = _restore(d, base, rep, "o1.odb")
    assert "OT_RESTORE restored 2 unchanged 1 failed 0" in out and odb.is_file(), out
    assert _types(d, odb) == {"a": "96", "b": "64", "c": "96", "d": "96"}
    before, after = _shapes(d, rep), _shapes(d, odb)
    assert before == after                                            # same length, same opcode/operand stream, type bits masked


@needs_image
def test_restore_keeps_a_net_fixed_in_both(dbs):
    # MUTATION: drop the `[dict get $want $nm] ne {96}` continue -> b (FIXED in the base too) is restored (restored 3) -> red
    d, base, rep = dbs
    _types(d, base)
    out, odb = _restore(d, base, rep, "o2.odb")
    assert "restored 2 " in out
    assert _types(d, odb)["b"] == "64"


@needs_image
def test_restore_counts_a_net_already_routed_in_repaired_as_unchanged(dbs):
    # MUTATION: drop the `if {$ty ne {64}} { incr same; continue }` -> c is re-encoded (restored 3, unchanged 0) -> red
    d, base, rep = dbs
    _types(d, base)
    out, _ = _restore(d, base, rep, "o3.odb")
    assert "OT_RESTORE restored 2 unchanged 1 failed 0" in out, out     # a, d restored; c (ROUTED in both) unchanged; b untouched


@needs_image
def test_restore_failure_writes_no_out_and_the_driver_exits_nonzero(dbs, tmp_path):
    # MUTATION: write_db unconditionally -> OUT exists although a net failed -> red
    d, base, rep = dbs
    _types(d, base)
    (d / "shim.tcl").write_text("""source /dp/clk_freeze.tcl
rename ot_clk_wire_ops ot_real_wire_ops
proc ot_clk_wire_ops {n} {
  set ops [ot_real_wire_ops $n]
  if {[$n getName] eq "a"} { return [lrange $ops 0 end-1] }
  return $ops
}
""")
    out, odb = _restore(d, base, rep, "o4.odb", shim="shim.tcl")
    assert "OT_RESTORE FAIL a length" in out and "failed 1" in out, out
    assert not odb.exists()
    # driver level: the same shim through repair_gate.py -> FAILED, no OUT, exit code 1
    work = tmp_path / "w"
    work.mkdir()
    for f in (base, rep, d / "shim.tcl"):
        shutil.copy(f, work / f.name)
    res = RG.restore(work / "base.odb", work / "rep.odb", work / "out.odb", IMAGE, clk_freeze=work / "shim.tcl")
    assert res["status"] == "FAILED" and res["failed"] == 1 and not (work / "out.odb").exists(), res
    cli = ["restore", "--base", str(work / "base.odb"), "--in", str(work / "rep.odb"), "--out", str(work / "out.odb"), "--image", IMAGE]
    # MUTATION: main() does not pass a.clk_freeze_tcl on -> the shim is ignored, the restore succeeds -> red
    assert RG.main(cli + ["--clk-freeze-tcl", str(work / "shim.tcl")]) == 1 and not (work / "out.odb").exists()
    assert RG.main(cli) == 0 and (work / "out.odb").is_file()          # without the shim the same inputs restore (control)


@needs_image
def test_restore_post_attach_type_check_counts_a_net_that_did_not_become_routed(dbs):
    # shim: net a always reports FIXED, so the re-encode "did not take".  MUTATION: drop the post-attach `ne {96}` check -> a counted restored, OUT written -> red
    d, base, rep = dbs
    _types(d, base)
    (d / "shim2.tcl").write_text("""source /dp/clk_freeze.tcl
rename ot_clk_wire_types ot_real_wire_types
proc ot_clk_wire_types {n} { if {[$n getName] eq "a"} { return {64} }; return [ot_real_wire_types $n] }
""")
    out, odb = _restore(d, base, rep, "o5.odb", shim="shim2.tcl")
    assert "OT_RESTORE FAIL a types 64" in out and "restored 1 unchanged 1 failed 1" in out and not odb.exists(), out


@needs_image
def test_restore_driver_end_to_end(dbs, tmp_path):
    d, base, rep = dbs
    work = tmp_path / "w"
    work.mkdir()
    for f in (base, rep):
        shutil.copy(f, work / f.name)
    res = RG.restore(work / "base.odb", work / "rep.odb", work / "out.odb", IMAGE)
    assert res["status"] == "RESTORED" and (res["restored"], res["unchanged"], res["failed"]) == (2, 1, 0), res
    assert (work / "out.odb").is_file() and res["base_sha256"] == RG.sha256(work / "base.odb")
    assert _types(work, work / "out.odb")["a"] == "96"


# ---- GATE-5 on real databases

@pytest.fixture(scope="module")
def gdbs(tmp_path_factory):
    if not _docker_ready():
        pytest.skip("no image")
    d = tmp_path_factory.mktemp("g5")
    allr = {"a": "ROUTED", "b": "ROUTED", "c": "ROUTED", "d": "ROUTED"}
    base = _mkdb(d, "base", allr, extras=True)
    good = _mkdb(d, "good", allr, extras=True)
    destroyed = _mkdb(d, "destroyed", dict(allr, c=None), extras=True)     # net c lost its wire
    deleted = _mkdb(d, "deleted", allr, nets=["a", "b", "c"], extras=True) # net d deleted (and its two cells)
    openbase = _mkdb(d, "openbase", dict(allr, d=None), extras=True)       # base had an open net d
    return d, base, good, destroyed, deleted, openbase


@needs_image
def test_gate5_passes_on_an_identical_database(gdbs):
    d, base, good, *_ = gdbs
    r = RG.gate5(base, good, image=IMAGE)
    assert r["verdict"] == "PASS" and r["out"]["signal_nets"] == 4 and r["out"]["wired"] == 4 and r["out"]["open"] == 0, r
    assert len(r["base_sha256"]) == 64 and len(r["db_sha256"]) == 64 and r["image"]


@needs_image
def test_netcount_ignores_special_power_and_single_pin_nets(gdbs):
    # the fixture carries three unwired nets that are not signal nets: `pw` (USE POWER, 2 pins), `one` (1 pin), `sp` (SPECIALNETS).
    # MUTATION: drop `n.isSpecial()` / drop the POWER|GROUND test / drop the `conns < 2` skip in the helper -> that net reads open -> red
    d, base, good, *_ = gdbs
    r = RG.count_nets(base, image=IMAGE)
    assert r["signal_nets"] == 4 and r["wired"] == 4 and r["open"] == 0 and r["open_names"] == [], r


@needs_image
def test_gate5_fails_on_a_net_with_its_wire_destroyed(gdbs):
    # MUTATION: drop `o['open']==0` (open_zero) from ok -> wired also drops here, so that test for wired is separate: see below
    d, base, good, destroyed, *_ = gdbs
    r = RG.gate5(base, destroyed, image=IMAGE)
    assert r["verdict"] == "FAIL" and r["out"]["open"] == 1 and r["terms"]["open_zero"] is False, r


@needs_image
def test_gate5_fails_when_wired_drops_below_base_with_no_open_net(gdbs):
    # base: 4 nets wired; db: net d has a single connection only -> not a signal net; build via open-base inverse instead:
    # base = all wired, db = openbase has d open (open 1) AND wired 3 < 4: the wired term is False, open_zero False too
    d, base, good, destroyed, deleted, openbase = gdbs
    r = RG.gate5(base, openbase, image=IMAGE)
    assert r["verdict"] == "FAIL" and r["terms"]["wired_not_below_base"] is False, r


@needs_image
def test_gate5_fails_when_a_net_was_deleted(gdbs):
    # MUTATION: drop `o['signal_nets']==b['signal_nets']` from ok -> red
    d, base, good, destroyed, deleted, openbase = gdbs
    r = RG.gate5(base, deleted, image=IMAGE)
    assert r["verdict"] == "FAIL" and r["terms"]["signal_nets_equal"] is False and r["out"]["signal_nets"] == 3, r


@needs_image
def test_gate5_fails_when_a_listed_net_is_absent_or_unwired(gdbs, tmp_path):
    # MUTATION: drop the listed-nets term from ok (or the nets_missing / nets_unwired counts in the netcount helper) -> red
    d, base, good, destroyed, deleted, openbase = gdbs
    nets = tmp_path / "nets.txt"
    nets.write_text("a\nb\nghost_net\n")
    r = RG.gate5(base, good, nets, image=IMAGE)
    assert r["verdict"] == "FAIL" and r["out"]["nets_missing"] == 1 and r["terms"]["listed_nets_present_and_wired"] is False, r
    assert r["out"]["nets_missing_names"] == ["ghost_net"]
    nets.write_text("a\nd\n")                                                # d present but not wired in this db
    r = RG.gate5(openbase, openbase, nets, image=IMAGE)
    assert r["out"]["nets_unwired"] == 1 and r["terms"]["listed_nets_present_and_wired"] is False
    nets.write_text("a\nb\nc\nd\n")
    assert RG.gate5(base, good, nets, image=IMAGE)["verdict"] == "PASS"


@needs_image
def test_gate5_fails_on_a_sta_0361_route_log_line(gdbs, tmp_path):
    # MUTATION: drop the route_log_clean term from ok -> red
    d, base, good, *_ = gdbs
    log = tmp_path / "route.log"
    log.write_text("[INFO DRT-0000] ok\n[WARNING STA-0361] No liberty cell for x.\n")
    r = RG.gate5(base, good, route_log=log, image=IMAGE)
    assert r["verdict"] == "FAIL" and r["route_log_hits"] == 1 and r["terms"]["route_log_clean"] is False, r
    log.write_text("[INFO DRT-0000] ok\n")
    assert RG.gate5(base, good, route_log=log, image=IMAGE)["verdict"] == "PASS"


@needs_image
def test_gate5_passes_when_wired_grows_because_the_repair_wired_a_base_open_net(gdbs):
    # MUTATION: wired >= base -> wired == base (or open == 0 -> open == base open) -> red
    d, base, good, destroyed, deleted, openbase = gdbs
    r = RG.gate5(openbase, good, image=IMAGE)
    assert r["verdict"] == "PASS" and r["base"]["open"] == 1 and r["out"]["wired"] == r["base"]["wired"] + 1, r


@needs_image
def test_gate5_cli_writes_receipt_and_exit_code(gdbs, tmp_path):
    d, base, good, destroyed, *_ = gdbs
    rc = RG.main(["gate5", "--base", str(base), "--db", str(good), "--out", str(tmp_path / "r.json"), "--image", IMAGE])
    assert rc == 0 and json.loads((tmp_path / "r.json").read_text())["verdict"] == "PASS"
    assert RG.main(["gate5", "--base", str(base), "--db", str(destroyed), "--image", IMAGE]) == 1
