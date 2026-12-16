"""CHECK-ROUTECUT: a narrow street over capacity is flagged and named; the same street under capacity, or with a free detour, is silent.
ROUTECUT-FORCE 12-16: and routecut.tcl resolves its mode config.mk -> OT_ROUTECUT -> OT_ROUTECUT_FORCE, last one wins."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import routecut as R  # noqa: E402

LAYERS = ["M2", "M3", "M4", "M5", "M6", "M7", "M8", "M9"]


def make(tmp_path, nets, macros=(), die=(0, 0, 400, 400), obs_top="M8"):
    """nets: [(label, [(x, y), ...])]; macros: [(name, x0, y0, x1, y1)], obstructed M1..obs_top"""
    px, py, ptr, lab, vocab = [], [], [0], [], []
    for name, pins in nets:
        if name not in vocab:
            vocab.append(name)
        lab.append(vocab.index(name))
        px += [p[0] for p in pins]
        py += [p[1] for p in pins]
        ptr.append(len(px))
    boxes = np.array([m[1:] for m in macros], float).reshape(-1, 4)
    arrs = dict(die=np.array(die, float), macros=boxes, mnames=np.array([m[0] for m in macros], str), mmasters=np.array([m[0] for m in macros], str),
                px=np.array(px, np.float32), py=np.array(py, np.float32), ptr=np.array(ptr, np.int64), lab=np.array(lab, np.int32),
                vocab=np.array(vocab, str), max_layer=np.array("M7"), design=np.array("t"))
    for i, layer in enumerate(LAYERS):
        arrs["obs_" + layer] = boxes.astype(np.float32) if i <= LAYERS.index(obs_top) else np.zeros((0, 4), np.float32)
    path = tmp_path / "dump.npz"
    np.savez(path, **arrs)
    return str(path)


def strip_nets(n):
    """n vertical wires that start and end inside a 40 um strip between the die edge and a core"""
    return [("u_bus[]", [(2 + 36 * (i % 97) / 97, 20), (2 + 36 * (i % 89) / 89, 380)]) for i in range(n)]


CORE = [("u_core", 40, 60, 340, 340)]          # blocks every layer: no way over it, 60 um behind it


def test_overfull_edge_strip_fails_and_names_the_bus_and_fix(tmp_path):
    res = R.analyse(make(tmp_path, strip_nets(4000), CORE), margin_um=20)
    assert res["verdict"] == "FAIL"
    c = res["cuts"][0]
    assert c["direction"] == "V" and c["kind"] == "edge-strip" and c["between"] == ["die edge", "u_core"]
    assert c["cut_bits"] > c["cut_tracks"] and c["buses"][0][0] == "u_bus[]"
    assert "shift core u_core" in c["fix"] and "core shape unchanged" in c["fix"]


def test_row_proposed_only_when_there_is_room_behind_the_core(tmp_path):
    res = R.analyse(make(tmp_path, strip_nets(1900), CORE), margin_um=20, fail_excess=50, fail_total=100)
    row = res["cuts"][0]["plan_row"]
    assert row and row["action"] == "shift_core" and row["inst"] == "u_core" and row["delta_um"] > 0 and row["cycles"] == 0
    tight = [("u_core", 40, 60, 395, 340)]
    res = R.analyse(make(tmp_path, strip_nets(1900), tight), margin_um=20, fail_excess=50, fail_total=100)
    assert res["cuts"][0]["plan_row"] is None and "NOT enough" in res["cuts"][0]["fix"]


def test_strip_under_capacity_is_silent(tmp_path):
    res = R.analyse(make(tmp_path, strip_nets(1000), CORE))
    assert res["verdict"] == "PASS" and res["cuts"] == []


def test_free_layer_over_the_core_takes_the_detour(tmp_path):
    # same load, but the core only blocks M1-M4: wires within the margin go over it on M5 / M7
    res = R.analyse(make(tmp_path, strip_nets(1900), CORE, obs_top="M4"), margin_um=100)
    assert res["verdict"] != "FAIL"
    blocked = R.analyse(make(tmp_path, strip_nets(1900), CORE), margin_um=100)
    assert blocked["overflow_v"] > 2 * max(res["overflow_v"], 1)


def test_segments_are_a_tree_over_the_bins(tmp_path):
    z = np.load(make(tmp_path, [("a", [(1, 1), (101, 1)]), ("b", [(1, 1), (101, 1), (51, 101)]),
                                ("c", [(1, 1), (201, 1), (101, 1), (301, 1), (1, 1)]), ("d", [(1, 1), (2, 2)])]))
    x1, y1, x2, y2, lab = R.segments(z, z["die"], 5.0, 80, 80)
    length = np.abs(x2 - x1) + np.abs(y2 - y1)
    assert [int(length[lab == k].sum()) for k in range(4)] == [20, 40, 60, 0]


def test_obstruction_halves_the_layer_above(tmp_path):
    z = np.load(make(tmp_path, [("a", [(1, 1), (9, 9)])], CORE, obs_top="M5"))
    dens = {n: v[2] for n, v in R.LAYERS.items()}
    h, v, caps = R.supply(z, z["die"], 5.0, 80, 80, "M7", dens)
    inside = (20, 20)
    assert caps["M4"][inside] == 0 and caps["M5"][inside] == 0
    assert caps["M6"][inside] == pytest.approx(0.5 * dens["M6"] * 5)
    assert caps["M7"][inside] == pytest.approx(dens["M7"] * 5)
    assert v[inside] == pytest.approx(dens["M7"] * 5)


# ----- ROUTECUT-FORCE 12-16: the mode routecut.tcl hands routecut.py, and how a host sets it for one run

REPO = HERE.parents[1]
FORWARD = '-e OT_ROUTECUT_FORCE="${OT_ROUTECUT_FORCE:-}"'
# stands in for routecut.py: echoes the --mode it was given and exits FAKE_RC (3 = a FAIL verdict)
FAKE_RC_PY = 'import os, sys\nprint("ROUTECUT_FAKE " + " ".join(sys.argv[1:]))\nsys.exit(int(os.environ.get("FAKE_RC", "0")))\n'


def rc_kit(tmp_path, cfg=""):
    """a kit dir as grt183_make.sh sources it: routecut.tcl, a config.mk, a placed ODB and the fake check"""
    k = tmp_path / "work"
    (k / "run").mkdir(parents=True)
    (k / "config.mk").write_text(cfg)
    (k / "routecut.tcl").write_bytes((HERE / "routecut.tcl").read_bytes())
    (k / "routecut.py").write_text(FAKE_RC_PY)
    (k / "run" / "3_place.odb").write_text("odb")
    return k


def rc_run(k, env=None):
    e = dict(os.environ, RESULTS_DIR=str(k / "run"), REPORTS_DIR=str(k / "rep"))
    for v in ("OT_ROUTECUT", "OT_ROUTECUT_FORCE", "FAKE_RC"):
        e.pop(v, None)                                      # a host value must not decide this test
    e.update(env or {})
    return subprocess.run(["tclsh", str(k / "routecut.tcl")], env=e, capture_output=True, text=True, timeout=60)


def rc_mode(p):
    m = re.search(r"ROUTECUT_FAKE .*--mode (\S+)", p.stdout)
    return m.group(1) if m else None


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("cfg,env,mode", [
    ("", {}, "report"),                                                                  # 1. the default
    ("export OT_ROUTECUT = stop\n", {}, "stop"),                                         # 2. config.mk
    ("override export OT_ROUTECUT := stop\n", {}, "stop"),
    ("", {"OT_ROUTECUT": "stop"}, "stop"),                                               # 3. env
    ("export OT_ROUTECUT = stop\n", {"OT_ROUTECUT": "report"}, "report"),
    # 4. the force: it must beat config.mk AND the OT_ROUTECUT that ORFS make re-exports from that same config.mk
    ("export OT_ROUTECUT = stop\n", {"OT_ROUTECUT_FORCE": "report"}, "report"),
    ("export OT_ROUTECUT = stop\n", {"OT_ROUTECUT": "stop", "OT_ROUTECUT_FORCE": "report"}, "report"),
    ("", {"OT_ROUTECUT": "report", "OT_ROUTECUT_FORCE": "stop"}, "stop"),                # and in the other direction
    ("export OT_ROUTECUT = stop\n", {"OT_ROUTECUT_FORCE": ""}, "stop"),                   # empty (the "${VAR:-}" idiom) = unset
])
def test_mode_precedence_force_is_read_last(tmp_path, cfg, env, mode):
    p = rc_run(rc_kit(tmp_path, cfg), env)
    assert p.returncode == 0, p.stdout + p.stderr
    assert rc_mode(p) == mode


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_force_report_keeps_a_stop_kit_going_and_says_so(tmp_path):
    """The measured defect: config.mk says stop, make re-exports it, so a FAIL verdict ended the kit before CTS and the
    placement an arm exists to measure never reached GRT.  OT_ROUTECUT_FORCE=report writes the same report and continues."""
    k = rc_kit(tmp_path, "export OT_ROUTECUT = stop\n")
    fail = {"OT_ROUTECUT": "stop", "FAKE_RC": "3"}                     # as the container sees it: make exported the kit's stop
    p = rc_run(k, fail)
    assert p.returncode != 0 and "ROUTECUT FAIL" in p.stderr
    p = rc_run(k, dict(fail, OT_ROUTECUT_FORCE="report"))
    assert p.returncode == 0 and "ROUTECUT FAIL" not in p.stdout + p.stderr
    assert "ROUTECUT: mode report forced by OT_ROUTECUT_FORCE (config.mk / OT_ROUTECUT said stop)" in p.stdout
    assert rc_mode(p) == "report"                                       # the check still ran and still wrote its report


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_force_0_skips_the_check_like_ot_routecut_0(tmp_path):
    p = rc_run(rc_kit(tmp_path), {"OT_ROUTECUT_FORCE": "0"})
    assert p.returncode == 0 and rc_mode(p) is None


def test_gen_phys_forwards_the_force_into_the_container():
    """an in-kit config.mk edit is not an option (it is a synth-stage resume input), so the knob must cross docker run"""
    line, = [x for x in (REPO / "tools/die_plan/gen_phys.py").read_text().splitlines()
             if x.lstrip().startswith("-e HUID=$(id -u)") and "LEC_MATCH_DOCKER" in x]   # the kit runner's docker run
    assert FORWARD in line
