"""TOOL-SINKLAT: declaration, kit staging (default off = byte-identical), hook chaining, target update, Tcl parser."""
import json, shutil, subprocess, sys
from pathlib import Path
import pytest
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sink_latency as SL

G = [{"name": "rst_rx", "sinks": r"^(rx\[[0-9]+\]|rl2)\$_DFF_P_$", "delay_ps": 70, "tol_ps": 6}]
CFG = ["export X = 1", "export POST_CTS_TCL = /work/leaf_affinity.tcl"]


def test_default_off_is_identity(tmp_path):
    for empty in (None, [], ()):
        assert SL.stage_cfg(tmp_path, CFG, empty) == CFG
    assert list(tmp_path.iterdir()) == []


def test_stage_chains_after_previous_hook(tmp_path):
    new = SL.stage_cfg(tmp_path, CFG, G)
    assert new[:2] == CFG
    assert "export OT_SINKLAT_FILE = /work/sink_latency.txt" in new
    assert new[-1] == "override export POST_CTS_TCL = /work/post_cts_sinklat.tcl"
    chain = (tmp_path / "post_cts_sinklat.tcl").read_text().splitlines()
    assert chain[-2:] == ["source {/work/leaf_affinity.tcl}", "source /work/sink_latency.tcl"]
    assert (tmp_path / "sink_latency.tcl").is_file()
    f = (tmp_path / "sink_latency.txt").read_text().splitlines()[-1].split("\t")
    assert f == ["rst_rx", "70", "6", "ff", "sinks", G[0]["sinks"]]
    with pytest.raises(ValueError):
        SL.stage_cfg(tmp_path, new, G)   # staged twice


def test_stage_without_previous_hook(tmp_path):
    SL.stage_cfg(tmp_path, ["export X = 1"], G)
    assert "source {" not in (tmp_path / "post_cts_sinklat.tcl").read_text()


@pytest.mark.parametrize("bad", [
    [], [{"name": "a", "delay_ps": 5}], [{"name": "a", "sinks": "x", "drives": "y", "delay_ps": 5}],
    [{"name": "a b", "sinks": "x", "delay_ps": 5}], [{"name": "a", "sinks": "x", "delay_ps": 0}],
    [{"name": "a", "sinks": "x", "delay_ps": 999}], [{"name": "a", "sinks": "x", "delay_ps": 5, "tol_ps": 5}],
    [{"name": "a", "sinks": "(", "delay_ps": 5}], [{"name": "a", "sinks": "x y", "delay_ps": 5}],
    [{"name": "a", "sinks": "x", "delay_ps": 5, "corner": "ss"}], [{"name": "a", "sinks": "x", "delay_ps": 5, "q": 1}],
    [{"name": "a", "sinks": "x", "delay_ps": 5}, {"name": "a", "sinks": "y", "delay_ps": 5}]])
def test_bad_declarations(bad):
    with pytest.raises(ValueError):
        SL.normalise(bad)


def test_set_targets(tmp_path):
    SL.stage_cfg(tmp_path, CFG, G + [{"name": "b", "drives": "^u_cl/rst", "delay_ps": 30, "corner": "tt"}])
    t = SL.set_targets(tmp_path, {"b": 44})
    rows = {l.split("\t")[0]: l.split("\t") for l in t.splitlines() if not l.startswith("#")}
    assert rows["b"][1] == "44" and rows["rst_rx"][1] == "70" and rows["b"][3] == "tt"
    with pytest.raises(ValueError):
        SL.set_targets(tmp_path, {"nope": 10})
    with pytest.raises(ValueError):
        SL.set_targets(tmp_path, {"b": 0})


tclsh = shutil.which("tclsh")


@pytest.mark.skipif(not tclsh, reason="tclsh not installed")
def test_tcl_parse_and_stage_count(tmp_path):
    SL.stage_cfg(tmp_path, CFG, G)
    script = tmp_path / "t.tcl"
    # the hook body needs OpenROAD; load only the pure procs (namespace block without run) by sourcing with env unset
    src = (HERE / "sink_latency.tcl").read_text()
    script.write_text(src + f"""
set g [::ot_sl::parse {tmp_path / 'sink_latency.txt'}]
puts "N [llength $g] [dict get [lindex $g 0] delay] [dict get [lindex $g 0] mode]"
puts "S [::ot_sl::stages_needed {{30.0 60.0 75.0 90.0}} 70 6] [::ot_sl::stages_needed {{10 20}} 70 6]"
""")
    out = subprocess.run([tclsh, str(script)], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    assert out.returncode == 0, out.stderr
    assert "N 1 70 sinks" in out.stdout and "S 3 -1" in out.stdout


def test_hook_is_noop_without_env():
    src = (HERE / "sink_latency.tcl").read_text()
    assert 'info exists ::env(OT_SINKLAT_FILE)' in src and 'OT_SINKLAT_EMPTY' in src


def test_subtree_balance_treats_chain_as_terminal():
    """the balancer must not chase the declared group latency (kit_sl70 run 1: it padded every other leaf by ~100 ps)."""
    src = (HERE / "subtree_balance.tcl").read_text()
    i = src.index('string match "sinklat_*"')
    assert i < src.index("if {[stb::is_node $i]}")
    assert "continue" in src[i:i + 700]


def test_stage_installs_balancer_and_cell(tmp_path):
    tool = tmp_path / "tool"; tool.mkdir()
    for f in ("sink_latency.tcl", "subtree_balance.tcl"):
        (tool / f).write_text((HERE / f).read_text())
    kit = tmp_path / "kit"; kit.mkdir()
    (kit / "subtree_balance.tcl").write_text("old copy without the clause\n")
    SL.stage_cfg(kit, CFG, [dict(G[0], cell="BUFx4_ASAP7_75t_R")], tool)
    assert 'string match "sinklat_*"' in (kit / "subtree_balance.tcl").read_text()
    assert (kit / "sink_latency.txt").read_text().splitlines()[-1].split("\t")[-1] == "BUFx4_ASAP7_75t_R"
    (tool / "subtree_balance.tcl").write_text("no clause\n")
    kit2 = tmp_path / "kit2"; kit2.mkdir(); (kit2 / "subtree_balance.tcl").write_text("x\n")
    with pytest.raises(ValueError):
        SL.stage_cfg(kit2, CFG, G, tool)
