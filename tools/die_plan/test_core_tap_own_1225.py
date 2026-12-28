"""CORE-TAP-OWN 12-25 (S81-LEAF-ROWS): a block that gets no clock tap of its own stops the generator; the clock step names it."""
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402
import schema as S  # noqa: E402
import test_clock_taps_groups as TG  # noqa: E402


def plan(taps, cores=("u_a", "u_b"), **ck):
    t = dict(outline_um=[1000.0, 1000.0], hard_cores=[dict(inst=i, module="m") for i in cores], clock=dict(core_taps="early", taps=taps, **ck))
    return SimpleNamespace(types={"t": t}, parts={}, clock={"insertion_ps": 450.0}, budgets={})


def tap(name, **k):
    return dict(kind="core", name=name, xy=[10.0, 10.0], insertion_ps=500.0, **k)


@pytest.fixture(autouse=True)
def quiet(monkeypatch):
    monkeypatch.setattr(G, "bound_core_clock_pins", lambda *a: {})
    monkeypatch.setattr(S, "core_tap_early_ps", lambda *a: 0.0)
    monkeypatch.setattr(S, "core_tap_insertion_ps", lambda *a: 500.0)


def test_normal_rows_are_unchanged():
    rows = [("clk_c0", "u_a", "clk", 0.0, 500.0), ("clk_c1", "u_b", "*", 0.0, 500.0)]
    assert G.core_tap_rows(plan([tap("u_a.clk"), tap("u_b")]), "t") == rows


def test_two_blocks_at_one_tap_stop():
    with pytest.raises(ValueError, match="u_a has unknown field.*pins"):
        G.core_tap_rows(plan([tap("u_a", pins=["u_a", "u_b"])]), "t")


def test_a_field_of_another_tap_kind_is_not_judged():
    assert len(G.core_tap_rows(plan([tap("u_a"), dict(kind="glue", name="g", xy=[1.0, 1.0], pins=["x"])]), "t")) == 1


@pytest.mark.parametrize("a,b", [("u_a", "u_a"), ("u_a", "u_a.clk"), ("u_a.clk", "u_a"), ("u_a.clk", "u_a.clk")])
def test_two_taps_on_one_pin_stop(a, b):
    with pytest.raises(ValueError, match="clk_c0 and clk_c1 both take u_a"):
        G.core_tap_rows(plan([tap(a), tap(b)]), "t")


def test_two_pins_of_one_block_are_fine():
    assert len(G.core_tap_rows(plan([tap("u_a.clk"), tap("u_a.pclk")]), "t")) == 2


def test_block_without_a_tap_stops_only_when_asked_for():
    taps = [tap("u_a.clk")]
    assert len(G.core_tap_rows(plan(taps), "t")) == 1
    with pytest.raises(ValueError, match=r"1 block\(s\) without a core tap.*u_b"):
        G.core_tap_rows(plan(taps, core_tap_every_core=True), "t")
    assert len(G.core_tap_rows(plan(taps + [tap("u_b")], core_tap_every_core=True), "t")) == 2


def test_every_core_without_early_taps_is_refused():
    p = plan([tap("u_a")], core_tap_every_core=True)
    p.types["t"]["clock"]["core_taps"] = "internal"
    with pytest.raises(ValueError, match="needs clock.core_taps early"):
        G.core_tap_rows(p, "t")


def test_a_misspelt_block_stops_in_the_generator():
    with pytest.raises(ValueError, match="u_x names no hard_cores"):
        G.core_tap_rows(plan([tap("u_x")]), "t")


def clock_step(tmp_path, line, env=""):
    f = tmp_path / "core_taps.txt"
    f.write_text("# port inst pin|* early_ps insertion_ps\n" + line + "\n")
    return TG.run(tmp_path, TG.CORETAP + FILL, env=f"set ::env(OT_CORE_TAPS) {{{f}}}\nset ::env(OT_TAP_PITCH_UM) 2400\n" + env)


GOOD = "clk_c0 u_core.u.g_pp[0].u_pair clk 79.22 529.22"
FILL = ''.join(f'mkflop f{i} {0 if i < 60 else 1000}\n' for i in range(120))


def test_clock_step_control(tmp_path):
    p = clock_step(tmp_path, GOOD)
    assert p.returncode == 0 and "core tap clk_c0 <- u_core.u.g_pp[0].u_pair/clk: 1 clock pin(s)" in p.stdout, p.stdout + p.stderr


LOST = [GOOD.replace("u_pair", "u_pear"), GOOD.replace(" clk 79", " ck2 79"), GOOD.replace("clk_c0", "clk_c7")]


@pytest.mark.parametrize("line", LOST)
def test_clock_step_names_a_tap_that_feeds_nothing(tmp_path, line):
    p = clock_step(tmp_path, line)                      # goes on (the mock has no macro object for the nearest-tap split behind it)
    assert "WARN 1 core tap(s) feed nothing" in p.stdout and line.split()[0] + " " + line.split()[1] in p.stdout.split("feed nothing")[1]
    assert "STOP" not in p.stdout + p.stderr


@pytest.mark.parametrize("line", LOST)
def test_clock_step_stops_with_the_switch(tmp_path, line):
    p = clock_step(tmp_path, line, "set ::env(OT_CORE_TAP_MISSING) stop")
    assert p.returncode != 0 and "STOP 1 core tap(s) feed nothing" in p.stdout + p.stderr, p.stdout + p.stderr


def test_the_switch_leaves_a_good_kit_alone(tmp_path):
    p = clock_step(tmp_path, GOOD, "set ::env(OT_CORE_TAP_MISSING) stop")
    assert p.returncode == 0 and "feed nothing" not in p.stdout, p.stdout + p.stderr
