"""recipe key grt_top_over_macro: main's hook runs last, and a kit that reroutes completely afterwards is refused"""
import sys
from pathlib import Path

import pytest

TOOL = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOL))
import grt_top_over_macro as G  # noqa: E402

FLOW = TOOL.parents[1] / "physical/common_flow"
POST = ("grt_post.tcl", "subtree_balance.tcl", "core_drv_repair.tcl", "core_final_repair.tcl")


@pytest.fixture
def kit(tmp_path):
    """the post chain core_flow writes, with the real scripts"""
    for f in POST:
        (tmp_path / f).write_text(next(p for p in (FLOW / f, TOOL / f) if p.is_file()).read_text())
    (tmp_path / "grt_post_core.tcl").write_text("".join(f"source /work/{f}\n" for f in POST))
    (tmp_path / "grt_pre_core.tcl").write_text("source /work/grt_pre.tcl\nsource /work/drv.tcl\n")
    return tmp_path


def names(kit):
    return {p.name: p.read_text() for p in kit.iterdir()}


@pytest.mark.parametrize("rec", [{}, {G.KEY: False}])
def test_off_by_default(kit, rec):
    before = names(kit)
    assert G.stage(kit, rec) is None and names(kit) == before


def test_real_post_chain_is_accepted_and_hook_is_last(kit):
    assert G.stage(kit, {G.KEY: True})["hook"] == G.FILES[0]
    assert (kit / "grt_pre_core.tcl").read_text().splitlines()[-1] == "source /work/grt_macro_top_layer.tcl"
    assert all((kit / f).read_text() == (FLOW / f).read_text() for f in G.FILES)


@pytest.mark.parametrize("line", [
    "global_route", "global_route -allow_congestion", "log_cmd global_route {*}$args", "::global_route \\\n  -verbose",
    "set a {-verbose}\nglobal_route {*}$a", "if {$x} { global_route -verbose; puts -end_incremental }", "source /src/own_route.tcl"])
def test_complete_reroute_is_refused(kit, line):
    (kit / "own_repair.tcl").write_text(line + "\n")
    with (kit / "grt_post_core.tcl").open("a") as f:
        f.write("source /work/own_repair.tcl\n")
    before = names(kit)
    with pytest.raises(SystemExit, match="own_repair.tcl"):
        G.stage(kit, {G.KEY: True})
    assert names(kit) == before


@pytest.mark.parametrize("line", [
    "# global_route", "global_route -start_incremental", "log_cmd global_route -end_incremental -resistance_aware", 'puts "global_route done"',
    "set a {-end_incremental}\nglobal_route {*}$a"])
def test_incremental_reroute_is_accepted(kit, line):
    (kit / "grt_post_core.tcl").open("a").write(line + "\n")
    assert G.check_post(kit) == []


def test_bad_uses(kit):
    for rec, kw in (({G.KEY: "yes"}, {}), ({G.KEY: 1}, {}), ({G.KEY: True}, dict(modern=False)),
                    ({G.KEY: True}, dict(cfg="export OT_GRT_NO_TOP_SHADOW = 1"))):
        with pytest.raises(SystemExit):
            G.stage(kit, rec, **kw)
    (kit / "grt_post_core.tcl").unlink()
    with pytest.raises(SystemExit, match="missing"):
        G.stage(kit, {G.KEY: True})
