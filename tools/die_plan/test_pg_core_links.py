"""pg_core_links: the grid pdngen builds over a core with its own M6 wiring fails the judge; after the added links it passes."""
import shutil
import subprocess
import types
from pathlib import Path

import pytest

import pg_core_links as P

U = 1000


def grid(m6_obs=(), m7=True, straps=(("VDD", 20000),)):
    """one 100 x 200 um core; its VDD M5 strap at x = 20 um; parent M7 straps every 8.64 um; vias only at its two ends"""
    L = ["U\t1000", "C\tu0\t0\t0\t100000\t200000"]
    for net, x in straps:
        L.append(f"S\t{net}\tu0\t{x - 60}\t0\t{x + 60}\t200000")
    L += ["V\tVDD\t20000\t1000", "V\tVDD\t20000\t199000"]
    if m7:
        for k in range(12):
            x = 4272 + 8640 * k
            L.append(f"P\tVDD\t{x - 144}\t-5000\t{x + 144}\t0")
            L.append(f"X\tVDD\t{x}\t-4000")
        L.append("W\t6\tVDD\t0\t-4144\t110000\t-3856")        # the parent's M6 strap below the core joins its M7 straps
    L += ["O\t6\t-\t" + "\t".join(map(str, b)) for b in m6_obs]
    return L


def run(tmp_path, lines, *extra):
    (tmp_path / "d").write_text("\n".join(lines) + "\n")
    rc = P.main([str(tmp_path / "d"), "--out", str(tmp_path / "add"), *extra])
    add = [l.split("\t") for l in (tmp_path / "add").read_text().splitlines()] if (tmp_path / "add").exists() else []
    return rc, add


def test_the_grid_as_built_fails_the_judge(tmp_path, capsys):
    rc, add = run(tmp_path, grid(), "--judge-only")
    assert rc == P.STOP_RC and add == []
    assert "200.0 um" in capsys.readouterr().out


def test_missing_m7_pieces_and_links_are_added_and_it_passes(tmp_path):
    rc, add = run(tmp_path, grid())
    assert rc == 0
    pieces = [a for a in add if a[0] == "K"]
    links = [a for a in add if a[0] == "L"]
    assert pieces and len(links) > 30
    assert all((int(a[2]) + int(a[4])) // 2 % 8640 == 4272 for a in pieces)          # the parent's own M7 positions
    assert all(int(a[2]) == 20000 for a in links)
    d = P.parse((tmp_path / "d").read_text().splitlines())
    assert P.floating(d, P.solve(d)) == []


def test_bars_keep_clear_of_core_m6_wiring_and_of_each_other(tmp_path):
    obs = [(0, y, 100000, y + 500) for y in range(2000, 199000, 3000)]
    rc, add = run(tmp_path, grid(m6_obs=obs))
    assert rc == 0
    ys = sorted(int(a[4]) for a in add if a[0] == "L")
    assert ys and all(b - a >= 2 * 144 + 72 for a, b in zip(ys, ys[1:]))
    for y in ys:
        assert all(y + 144 + 72 <= o[1] or y - 144 - 72 >= o[3] for o in obs)


def test_a_core_that_cannot_be_reached_stops(tmp_path, capsys):
    rc, _ = run(tmp_path, grid(m6_obs=[(0, 40000, 100000, 150000)]))
    assert rc == P.STOP_RC
    assert "SHORT-FED u0 VDD" in capsys.readouterr().out


def test_no_parent_m7_stops(tmp_path):
    assert run(tmp_path, grid(m7=False))[0] == P.STOP_RC


def test_a_piece_nothing_can_feed_is_not_added_and_floating_metal_is_reported():
    # the core's M7 wiring cuts the column in two, and core M6 wiring leaves no row for a tie above the cut
    d = P.parse(grid() + ["O\t7\t-\t0\t100000\t100000\t101000", "O\t6\t-\t0\t101000\t100000\t200000"])
    add = P.solve(d)
    assert add["k"]["VDD"] and all(b[3] <= 100000 for b in add["k"]["VDD"])
    assert P.floating(d, add) == []
    planted = dict(add, k={"VDD": add["k"]["VDD"] + [(12768, 150000, 13056, 160000)]})
    assert [f[0] for f in P.floating(d, planted)] == ["M7"]


def test_a_via_onto_unfed_metal_does_not_count():
    d = P.parse(grid(m7=False) + ["P\tVDD\t12768\t0\t13056\t200000", "P\tVDD\t60000\t-900000\t60288\t-8000"])
    add = dict(P.EMPTY, l=[("VDD", 20000, 12912, 100000)])          # onto an M7 that is not the net's main network
    assert P.coverage(d, add)[0][3] == 0


def test_a_few_short_fed_straps_are_allowed_but_never_a_very_long_one():
    ok = [("VDD", "u", (0, 0, 1, 1), 9, 10000)] * 199 + [("VDD", "u", (0, 0, 1, 1), 2, 120000)]
    assert not P.verdict(ok, 1000)[0]
    assert P.verdict(ok[:-1] + [("VDD", "u", (0, 0, 1, 1), 1, 151000)], 1000)[0]
    assert P.verdict(ok + ok[-1:] * 2, 1000)[0]


def test_a_block_without_core_straps_passes(tmp_path):
    assert run(tmp_path, ["U\t1000"])[0] == 0


def test_default_on_for_kv_parents_with_the_m7_grid_only(monkeypatch):
    G = pytest.importorskip("gen_phys")
    monkeypatch.delenv("OT_PG_CORE_LINKS", raising=False)
    pdn = "add_pdn_stripe -grid {top} -layer {M7}\nadd_pdn_connect -grid {g} -layers {M5 M6}\n"
    kv = types.SimpleNamespace(die={"name": "qwen_kvsys"})
    s81 = types.SimpleNamespace(die={"name": "s81"})
    assert G.pg_core_links_on(kv, "t", pdn, ["m"])
    assert not G.pg_core_links_on(s81, "t", pdn, ["m"])
    assert not G.pg_core_links_on(kv, "t", pdn, [])
    assert not G.pg_core_links_on(kv, "t", "add_pdn_stripe -layer {M5}\n", ["m"])
    monkeypatch.setenv("OT_PG_CORE_LINKS", "0")
    assert not G.pg_core_links_on(kv, "t", pdn, ["m"])
    monkeypatch.setenv("OT_PG_CORE_LINKS", "1")
    assert G.pg_core_links_on(s81, "t", pdn, ["m"])


# SIGNAL-AVOID 12-26: a routed database's M6 / M7 signal wire must reach the solver as obstructions (stand-in odb objects)
MOCK = r"""
set ::ot_pgcl_noauto 1
source [lindex $argv 0]
proc L {name} { proc layer_$name {m} [list return $name]; return layer_$name }
foreach l {M5 M6 M7 V5 V6} { L $l }
foreach {v lo hi} {via56 M5 M6 via67 M6 M7} {
  proc $v {m args} [string map [list LO $lo HI $hi] {if {$m eq "getBottomLayer"} { return layer_LO }; return layer_HI}]
}
proc shape {name via layer box} {
  proc $name {m} [string map [list VIA $via LAYER $layer BOX [list $box]] {
    switch $m { isVia {return [expr {"VIA" ne "-"}]} getTechVia {return VIA} getTechLayer {return layer_LAYER}
      xMin {return [lindex BOX 0]} yMin {return [lindex BOX 1]} xMax {return [lindex BOX 2]} yMax {return [lindex BOX 3]} }
  }]
}
shape s5 - M5 {1 1 2 2}
shape s6 - M6 {10 11 12 13}
shape s7 - M7 {20 21 22 23}
shape v56 via56 - {30 31 32 33}
shape v67 via67 - {40 41 42 43}
shape pw - M6 {90 90 91 91}
set ::queue(sigwire) {s5 s6 s7 v56 v67}
set ::queue(powerwire) {pw}
namespace eval odb {
  proc dbWirePath {} { return path }
  proc dbWirePathShape {} { proc ::ps {m o} { return $::cur }; return ::ps }
  proc dbWirePathItr {} {
    proc ::itr {m args} {
      if {$m eq "begin"} { set ::todo $::queue([lindex $args 0]); set ::first 1; return }
      if {$m eq "getNextPath"} { set r $::first; set ::first 0; return $r }
      if {![llength $::todo]} { return 0 }
      set ::cur [lindex $::todo 0]; set ::todo [lrange $::todo 1 end]; return 1
    }
    return ::itr
  }
}
proc sig {m} { if {$m eq "getSigType"} { return SIGNAL }; return sigwire }
proc pwr {m} { if {$m eq "getSigType"} { return POWER }; return powerwire }
proc block {m} { return {sig pwr} }
ot_pgcl_signals stdout block
"""


def test_signal_wire_on_m6_and_m7_becomes_an_obstruction(tmp_path):
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    (tmp_path / "m.tcl").write_text(MOCK)
    r = subprocess.run(["tclsh", str(tmp_path / "m.tcl"), str(Path(__file__).with_name("pg_core_links.tcl"))],
                       capture_output=True, text=True, check=True)
    got = [l for l in r.stdout.splitlines() if l.startswith("O\t")]
    assert got == ["O\t6\t-\t10\t11\t12\t13", "O\t7\t-\t20\t21\t22\t23", "O\t6\t-\t30\t31\t32\t33", "O\t6\t-\t40\t41\t42\t43",
                   "O\t7\t-\t40\t41\t42\t43"]
    d = P.parse(got)
    assert len(d["obs"][6]) == 3 and len(d["obs"][7]) == 2


def test_the_dump_calls_the_signal_reader():
    text = Path(__file__).with_name("pg_core_links.tcl").read_text()
    body = text[text.index("proc ot_pgcl_dump {path} {"):text.index("proc ot_pgcl_apply")]
    assert "\n  ot_pgcl_signals $f $b\n  close $f\n" in body
