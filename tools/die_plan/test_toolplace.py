"""PILOT-TOOLPLACE 11-28 (owner pilot via COORD): OT_TOOLPLACE (default on since 11-29, =0 opts out) lets the tools place relay / station / reset-relay flops,
size CTS local clusters, use resistance-aware upper-layer GRT and run the stock CTS repair_timing.  OT_TOOLPLACE=0 = kit as before the flip.
    python3 -m pytest -q tools/die_plan/test_toolplace.py"""
import re
import shutil
import subprocess
from pathlib import Path

import pytest

import gen_phys as GP

HERE = Path(__file__).resolve().parent
FF = (HERE / "face_flops.tcl").read_text()
GPS = (HERE / "gen_phys.py").read_text()


def test_gen_env_switch_and_opt_out_writes_nothing():
    # ONE-DEFAULT 11-29: the default is kit_wave.toolplace_default (gen env OT_TOOLPLACE=1 for unclosed types, counted excluded);
    # gen_phys writes the block only for OT_TOOLPLACE=1, so a counted type (no env) and OT_TOOLPLACE=0 keep the kit as before the flip
    assert GP.toolplace_lines({}) == []
    assert "export OT_TOOLPLACE_UNSEAT = 1" in GP.toolplace_lines({"OT_TOOLPLACE": "1"})
    assert GP.toolplace_lines({"OT_TOOLPLACE": "0"}) == []
    assert GP.toolplace_lines({"OT_TOOLPLACE": " 0 "}) == []


def test_on_writes_the_override_block():
    out = GP.toolplace_lines({"OT_TOOLPLACE": "1", "OT_CTS_NO_NDR": "1"})
    t = "\n".join(out)
    for line in ("export OT_TOOLPLACE = 1", "export OT_TOOLPLACE_UNSEAT = 1",
                 "export OT_TAP_CAP_CASCADE = 1", "export OT_TAP_REASSIGN_UM = 400",
                 "export ENABLE_RESISTANCE_AWARE = 1", "export OT_TOOLPLACE_CTS_REPAIR = 1",
                 "export CTS_ARGS = -sink_clustering_enable -repair_clock_nets -apply_ndr none "
                 "-sink_clustering_size 30 -sink_clustering_max_diameter 60"):
        assert line in out, t


def test_kit_resistance_aware_off_is_kept():
    # M8 grant kits (HEAD-ROUTE-1, head_rp18 DRT-0255) write ENABLE_RESISTANCE_AWARE = 0; the default-on block must not undo it
    out = GP.toolplace_lines({"OT_TOOLPLACE": "1"}, cfg=["export MAX_ROUTING_LAYER = M8", "export ENABLE_RESISTANCE_AWARE = 0"])
    assert not any("ENABLE_RESISTANCE_AWARE" in l for l in out)
    assert "export OT_TOOLPLACE_UNSEAT = 1" in out
    assert "export ENABLE_RESISTANCE_AWARE = 1" in GP.toolplace_lines({"OT_TOOLPLACE": "1"}, cfg=["export MAX_ROUTING_LAYER = M7"])


def test_knobs_and_cts_repair_off():
    out = GP.toolplace_lines({"OT_TOOLPLACE": "1", "OT_TOOLPLACE_CTS_CLUSTER": "20 45", "OT_TOOLPLACE_TAP_REASSIGN_UM": "300",
                              "OT_TOOLPLACE_CTS_REPAIR": "0"})
    assert "export OT_TAP_REASSIGN_UM = 300" in out
    assert any(l.endswith("-sink_clustering_size 20 -sink_clustering_max_diameter 45") and "apply_ndr" not in l for l in out)
    assert not any("OT_TOOLPLACE_CTS_REPAIR" in l for l in out)
    with pytest.raises(SystemExit):
        GP.toolplace_lines({"OT_TOOLPLACE": "1", "OT_TOOLPLACE_CTS_CLUSTER": "x"})


def test_block_is_written_last_and_run_kit_reads_it():
    i = GPS.index("cfg += toolplace_lines(cfg=cfg)")
    assert i < GPS.index('(kd / "config.mk").write_text("\\n".join(cfg) + "\\n")', i)
    assert ("\\$M cts SKIP_CTS_REPAIR_TIMING=\\$(grep -q '^export OT_TOOLPLACE_CTS_REPAIR = 1' /work/config.mk "
            "&& echo 0 || echo 1)") in GPS
    assert "\\$M cts SKIP_CTS_REPAIR_TIMING=1;" not in GPS


def _proc():
    i = FF.index("proc ff_toolplace_unseat {}")
    return FF[i:FF.index("\nff_toolplace_unseat\n", i)]


MOCK = r"""
namespace eval ord { proc get_db_block {} { return blk } }
array set st {}
proc blk {m n} { global st; if {[info exists st($n)]} { return I_$n }; return NULL }
proc inst {n m args} { global st
  switch -- $m { getName { return $n } getPlacementStatus { return $st($n) } setPlacementStatus { set st($n) [lindex $args 0] } } }
proc mk {n s} { global st; set st($n) $s; interp alias {} I_$n {} inst $n }
"""


def _run(tmp_path, body, env):
    if not shutil.which("tclsh"):
        pytest.skip("tclsh unavailable")
    (tmp_path / "ot_face_flops.txt").write_text(
        "pinreg\tN\t1\t2\tp\nst_a\tst3\t1\t2\tx\nlst_a\tlst0\t1\t2\tx\nist_a\tist:leafdn_i0\t1\t2\t-\ncst_a\tcst:hi\t1\t2\t-\n"
        "rr_a\trrl:pad4\t1\t2\t-\nring_a\tcland:ring:ft5_i+x+ff\t1\t2\t-\ncoll_a\tcland:collector:rst_rl_3\t1\t2\t-\n"
        "rel_a\trelay\t1\t2\t-\nrentry_a\trentry\t1\t2\t-\nmissing_a\tst1\t1\t2\t-\nplaced_a\tst2\t1\t2\t-\n")
    (tmp_path / "ot_relay_mid.txt").write_text("mid_a\n")
    script = (f"set ::env(RESULTS_DIR) {tmp_path}\n" + env + MOCK + body + _proc() +
              "\nff_toolplace_unseat\nforeach k [lsort [array names st]] { puts \"S $k $st($k)\" }\n")
    return subprocess.run(["tclsh"], input=script, text=True, capture_output=True, timeout=60)


NAMES = ("pinreg st_a lst_a ist_a cst_a rr_a ring_a coll_a rel_a rentry_a mid_a").split()
BODY = "".join(f"mk {n} FIRM\n" for n in NAMES) + "mk placed_a PLACED\n"


def _states(r):
    return dict(l.split()[1:] for l in r.stdout.splitlines() if l.startswith("S "))


def test_unseat_off_keeps_every_seat(tmp_path):
    r = _run(tmp_path, BODY, "")
    assert r.returncode == 0, r.stderr
    assert set(_states(r).values()) == {"FIRM", "PLACED"} and _states(r)["st_a"] == "FIRM"
    assert not (tmp_path / "ot_toolplace_unseat.txt").exists()


def test_unseat_releases_relays_and_keeps_faces(tmp_path):
    r = _run(tmp_path, BODY, "set ::env(OT_TOOLPLACE_UNSEAT) 1\n")
    assert r.returncode == 0, r.stderr
    s = _states(r)
    for n in ("st_a", "lst_a", "ist_a", "cst_a", "rr_a", "coll_a", "rel_a", "mid_a"):
        assert s[n] == "PLACED", (n, r.stdout)
    for n in ("pinreg", "ring_a", "rentry_a"):
        assert s[n] == "FIRM", (n, r.stdout)
    m = re.search(r"OT_TOOLPLACE_UNSEAT released (\d+) generator seats .* (\d+) face/landing rows kept FIRM; (\d+) names not found", r.stdout)
    assert m and m.groups() == ("8", "3", "1"), r.stdout
    lst = (tmp_path / "ot_toolplace_unseat.txt").read_text().split("\n")
    assert "mid_a\trelay_mid" in lst and "st_a\tst3" in lst and len([x for x in lst if x]) == 8


def test_unseat_regex_override(tmp_path):
    r = _run(tmp_path, BODY, "set ::env(OT_TOOLPLACE_UNSEAT) 1\nset ::env(OT_TOOLPLACE_UNSEAT_RE) {^rrl:.*$}\n")
    s = _states(r)
    assert s["rr_a"] == "PLACED" and s["st_a"] == "FIRM" and s["mid_a"] == "PLACED", r.stdout


def test_hook_order_after_relay_mid_before_gpl_guard():
    i = FF.index("\nff_toolplace_unseat\n")
    assert FF.index("ot_ff_tick hook_relay_mid") < i < FF.index("# OT_GPL_GUARD begin")


def test_lines_are_plain_exports_env_effect_reads():
    import re as _re
    a = _re.compile(r"^\s*(?:export\s+)?(OT_[A-Z0-9_]+)\s*([:?+]?=)\s*(.*?)\s*$")
    out = GP.toolplace_lines({"OT_TOOLPLACE": "1"})
    assert not any(l.startswith("override") for l in out)
    assert any(a.match(l) and a.match(l).group(1) == "OT_TOOLPLACE" for l in out)


def test_one_default_mechanism_kit_wave_env_to_kit_block():
    """the wave env of an unclosed type turns the block on; a counted type gets no env and no block (signed types untouched)"""
    import sys
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import kit_wave as KW
    c = {"dies": {"s81": {"event": "e", "counted_items": ["t_signed"]}}}
    assert GP.toolplace_lines(KW.toolplace_default(c, "s81", "t_open"))[1] == "export OT_TOOLPLACE = 1"
    assert GP.toolplace_lines(KW.toolplace_default(c, "s81", "t_signed")) == []
