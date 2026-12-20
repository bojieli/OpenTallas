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
    """an in-kit config.mk edit is not an option (it is a synth-stage resume input), so the knob must cross docker run.
    gen_phys.py emits a second docker run (RUN_DIE / run_die.sh) whose -e list looks similar: it composes a die from
    already-routed partition kits, runs no ORFS make and no CTS, so it never reaches this gate -- hence LEC_MATCH_DOCKER,
    which selects the kit runner's line only."""
    line, = [x for x in (REPO / "tools/die_plan/gen_phys.py").read_text().splitlines()
             if x.lstrip().startswith("-e HUID=$(id -u)") and "LEC_MATCH_DOCKER" in x]
    assert FORWARD in line


# ----- the gate's reach: which runners can receive the override, DISCOVERED and never hardcoded
#
# Exactly one thing sources routecut.tcl: grt183_make.sh, which patches the container's disposable cts.tcl copy (proved
# below).  A kit therefore executes this gate when it CARRIES routecut.tcl (staged by core_flow.stage_grt183) AND its
# runner routes make through that wrapper.  Staging alone is not evidence: gen_core_kit_legacy.py's --legacy-flow kit
# gets neither file, so its runner can never reach the gate.  Both halves are enumerated here from the tree, so a sixth
# runner or generator added later fails this test instead of silently joining the gap.
WRAP_LINE = "bash /work/grt183_make.sh"          # the runner-side discriminator
STAGES = ("core_flow.apply(", "core_flow.stage_grt183(")    # the generator-side one (the only copiers of ROUTECUT_FILES)
# files that carry a marker but are not a live kit runner / generator -- each with the reason it cannot reach the gate.
# By rule (not by list) test_*.py files are skipped as well: a harness names these markers to drive or assert on them
# (tools/die_plan/test_grt183_kit.py, this file), and none of them generates or launches a production kit.
EXEMPT = {
    "events/leaf_drt73_1113/route_proof.sh": "frozen evidence of a finished 11-13 run: never regenerated, never relaunched",
}


def _git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, timeout=300)


def _text(rel):
    """a candidate's content: the working tree when it is checked out, else the committed blob.

    Most worktrees in this repo are cone-limited sparse checkouts (97 test files already carry a
    "not in this sparse checkout" guard), so a working-tree-only walk would silently stop discovering
    runners exactly where it matters.  Reading the committed blob for a sparse-absent path keeps the
    enumeration complete, while a checked-out path is still read from disk so an UNCOMMITTED gap is
    caught rather than hidden behind HEAD."""
    p = REPO / rel
    if p.is_file():
        return p.read_text(encoding="utf-8", errors="ignore")
    r = _git("show", "HEAD:" + rel)
    return r.stdout if r.returncode == 0 else ""


def _tree(suffixes, markers):
    """every source file in the repo carrying any of `markers` -> {relative path: text}; harnesses excluded by rule.

    Candidates come from the commit (git grep, so sparse-absent files are still seen) UNION the working
    tree (so a brand-new untracked runner is seen too), then are re-filtered on resolved content."""
    cand = set()
    for m in markers:
        r = _git("grep", "-l", "-F", "--", m, "HEAD", "--", *("*" + s for s in suffixes))
        assert r.returncode in (0, 1), "git grep failed: %s" % (r.stderr.strip() or r.returncode)
        cand |= {ln.split(":", 1)[1] for ln in r.stdout.splitlines() if ln.startswith("HEAD:")}
    for dp, dn, fn in os.walk(REPO):
        dn[:] = [d for d in dn if d != ".git"]
        for f in fn:
            if f.endswith(suffixes):
                cand.add((Path(dp) / f).relative_to(REPO).as_posix())
    out = {}
    for rel in cand:
        if Path(rel).name.startswith("test_"):
            continue
        s = _text(rel)
        if any(m in s for m in markers):
            out[rel] = s
    return out


def _gap(found):
    """the found files that are neither exempt nor able to receive the override (themselves or via a sibling runner)"""
    gap = []
    for rel, text in sorted(found.items()):
        if rel in EXEMPT or FORWARD in text:
            continue
        sibs = [x for x in _git("ls-tree", "--name-only", "HEAD", str(Path(rel).parent) + "/").stdout.splitlines()
                if Path(x).name.startswith("run_kit") and x.endswith(".sh")]
        if not any(FORWARD in _text(s) for s in sibs):
            gap.append(rel)
    return gap


def test_no_exemption_is_stale():
    """an EXEMPT entry that nothing discovers is worse than no entry: it reads as 'considered and dismissed' for a file
    the checks never actually look at.  Every key must still be found by one of the two axes, or be deleted."""
    found = set(_tree((".py", ".sh"), (WRAP_LINE,))) | set(_tree((".py",), STAGES))
    assert set(EXEMPT) <= found, "EXEMPT names files no longer discovered: %s" % sorted(set(EXEMPT) - found)


def test_every_kit_runner_that_reaches_the_gate_can_receive_the_force():
    runners = _tree((".py", ".sh"), (WRAP_LINE,))
    assert len(runners) - len(set(runners) & set(EXEMPT)) >= 5, (
        "found %d live kit runners: the marker %r no longer discovers them, so this check proves nothing"
        % (len(runners) - len(set(runners) & set(EXEMPT)), WRAP_LINE))
    assert _gap(runners) == [], (
        "kit runners that source routecut.tcl but cannot receive OT_ROUTECUT_FORCE: %s -- add %s to the docker run, or "
        "name the file in EXEMPT with the reason it cannot reach the gate" % (_gap(runners), FORWARD))


def test_every_generator_that_stages_routecut_can_receive_the_force():
    gens = _tree((".py",), STAGES)
    assert len(gens) - len(set(gens) & set(EXEMPT)) >= 5, "stage_grt183 callers are no longer discovered by %s" % (STAGES,)
    assert _gap(gens) == [], (
        "generators that stage routecut.tcl into a kit whose runner cannot receive OT_ROUTECUT_FORCE: %s" % _gap(gens))


def test_the_wrapper_sources_a_staged_routecut_and_leaves_a_kit_without_one_alone(tmp_path):
    """the staged-vs-sourced distinction the two checks above rest on, run for real"""
    w, s = tmp_path / "work", tmp_path / "scripts"
    for d in (w, s):
        d.mkdir()
    cts = "proc x {} {\n  load_design 3_place.odb\n}\n"
    (s / "global_route.tcl").write_text("  source_step_tcl PRE GLOBAL_ROUTE\n")
    (w / "config.mk").write_text("")
    e = dict(os.environ, OT_GRT183_WORK=str(w), OT_GRT183_SCRIPTS=str(s))
    wrapper = [str(HERE / "grt183_make.sh"), "true"]        # the wrapper patches, then execs its command

    (s / "cts.tcl").write_text(cts)
    (w / "routecut.tcl").write_bytes((HERE / "routecut.tcl").read_bytes())
    p = subprocess.run(wrapper, env=e, capture_output=True, text=True, timeout=120)
    assert p.returncode == 0, p.stdout + p.stderr
    assert "source %s/routecut.tcl ;# OT_ROUTECUT" % w in (s / "cts.tcl").read_text()

    (s / "cts.tcl").write_text(cts)
    (w / "routecut.tcl").unlink()                          # a kit that was never staged the file (e.g. --legacy-flow)
    p = subprocess.run(wrapper, env=e, capture_output=True, text=True, timeout=120)
    assert p.returncode == 0 and "OT_ROUTECUT" not in (s / "cts.tcl").read_text()


ANCHOR_PAIR = "-e HUID=$(id -u) -e HGID=$(id -g)"       # the -e pair stage1_resume.py's CORE_EDITS[1] anchors on


def test_the_forward_never_splits_the_stage1_anchor_pair():
    """stage1_resume.py retrofits a pre-12-06 runner by exact-string edits, two of which anchor on the -e list
    (EDITS[1] on the gen_phys form, CORE_EDITS[1] on `-e HUID=... -e HGID=... -w ... "$IMAGE"`).  Wedging the forward
    between -e HUID and -e HGID would silently break that retrofit, which is why it goes BEFORE the pair everywhere.

    This asserts contiguity, NOT an invariance of stage1_runner's fatal list, because the invariance form was measured
    INERT -- it passes on the very misplacement it was meant to catch:

        gen_phys.RUN_KIT   OT_S1=True  fatal_correct=0  fatal_WEDGED=0   detects misplacement: False
        legacy modern      OT_S1=False fatal_correct=6  fatal_WEDGED=6   detects misplacement: False

    0 either way for the OT_S1 runners because `if "OT_S1" in text:` returns them untouched, and 6 either way for the
    S81-legacy / QC / HBM runners because CORE_EDITS[1] already misses them for unrelated reasons.  The early-out that
    makes retrofitted runners SAFE is the same thing that makes that check BLIND, so the contract has to name the
    property the placement rule actually protects.  An empty-fatal-list form would be worse still: it fails on main."""
    runners = {k: v for k, v in _tree((".py", ".sh"), (WRAP_LINE,)).items() if k not in EXEMPT}
    assert len(runners) >= 4, "no live kit runner discovered: this check proves nothing"
    for rel, text in sorted(runners.items()):
        if FORWARD not in text:                       # forwarded by a sibling run_kit*.sh, checked under its own path
            continue
        assert "-e HUID=$(id -u) " + FORWARD not in text, (
            "%s wedges the forward between -e HUID and -e HGID, splitting the CORE_EDITS anchor" % rel)
        assert ANCHOR_PAIR in text, "%s no longer carries the -e HUID/-e HGID pair unbroken" % rel


def test_stage_grt183_is_what_puts_the_gate_in_a_kit(tmp_path):
    sys.path.insert(0, str(REPO / "tools/die_plan"))
    import core_flow                                        # noqa: PLC0415
    core_flow.stage_grt183(tmp_path)
    for f in core_flow.ROUTECUT_FILES + ("grt183_make.sh",):
        assert (tmp_path / f).is_file(), f
    assert (tmp_path / "routecut.tcl").read_bytes() == (HERE / "routecut.tcl").read_bytes()


@pytest.mark.parametrize("layer", ["M9", "M10", "M11", "M12", "M13"])
def test_full_layer_token_and_unsupported_stack(tmp_path, layer, capsys):
    (tmp_path / "config.mk").write_text("export MAX_ROUTING_LAYER = M8\n"
                                        f"override export MAX_ROUTING_LAYER := {layer} # top\n")
    odb = tmp_path / "run/results/foo/3_place.odb"
    assert R.max_layer_of(odb) == layer
    if layer in ("M12", "M13"):
        with pytest.raises(SystemExit) as ex:
            R.main(["--odb", str(odb), "--out", str(tmp_path), "--mode", "stop"])
        assert ex.value.code == 2
        assert "unsupported routing ceiling" in capsys.readouterr().err
        assert not (tmp_path / "routecut.json").exists()


def test_upper_stack_supply_and_legacy_dump(tmp_path):
    dump = make(tmp_path, strip_nets(50))
    assert R.densities("M9")["M9"] == 0
    assert R.analyse(dump, max_layer="M9")["verdict"] == "PASS"
    with pytest.raises(R.LayerError, match="obs_M10"):
        R.analyse(dump, max_layer="M11")
    z = dict(np.load(dump))
    z["obs_M10"] = np.array([[0, 0, 5, 5]])
    z["obs_M11"] = np.array([[5, 5, 10, 10]])
    np.savez(dump, **z)
    for top in ("M10", "M11"):
        assert R.analyse(dump, max_layer=top)["max_layer"] == top
    _, _, caps = R.supply(z, z["die"], 5, 2, 2, "M11", R.densities("M11"))
    assert caps["M9"][0, 0] == pytest.approx(5 * 8.985, abs=0.01)
    assert caps["M10"][0, 0] == caps["M11"][1, 1] == 0
    assert caps["M10"][1, 1] == pytest.approx(5 * 5.264, abs=0.01)
    assert caps["M11"][0, 0] == pytest.approx(2.5 * 5.265, abs=0.01)


def test_dump_upper_macro_and_block_obstructions(tmp_path, monkeypatch):
    import runpy
    from types import SimpleNamespace
    from unittest.mock import Mock

    def box(layer, x, y, right, top):
        rect = Mock()
        rect.getTechLayer().getName.return_value = layer
        rect.xMin.return_value, rect.yMin.return_value = x, y
        rect.xMax.return_value, rect.yMax.return_value = right, top
        return rect

    design, inst, obstruction = Mock(), Mock(), Mock()
    block = design.getBlock()
    block.getDbUnitsPerMicron.return_value = 1000
    block.getDieArea.return_value = box(None, 0, 0, 50000, 50000)
    block.getName.return_value = "top"
    block.getNets.return_value = []
    block.getInsts.return_value = [inst]
    block.getObstructions.return_value = [obstruction]
    obstruction.getBBox.return_value = box("M11", 0, 1000, 2000, 3000)
    inst.getBBox.return_value = box(None, 10000, 20000, 20000, 30000)
    inst.getName.return_value = "inst"
    inst.getOrient.return_value = "MY"
    master = inst.getMaster()
    master.getName.return_value = "core"
    master.getWidth.return_value = master.getHeight.return_value = 10000
    master.getObstructions.return_value = [box("M10", 1000, 2000, 4000, 5000)]
    monkeypatch.setitem(sys.modules, "openroad", SimpleNamespace(Tech=Mock, Design=lambda tech: design))
    monkeypatch.setenv("OT_ODB", "placed.odb")
    monkeypatch.setenv("OT_MAX_LAYER", "M11")
    monkeypatch.setenv("OT_OUT", str(tmp_path / "dump.npz"))
    runpy.run_path(str(HERE / "routecut_dump.py"))
    with np.load(tmp_path / "dump.npz") as z:
        np.testing.assert_array_equal(z["obs_M10"], [[16, 22, 19, 25]])
        np.testing.assert_array_equal(z["obs_M11"], [[0, 1, 2, 3]])


def test_layer_variable_and_malformed_literal(tmp_path, capsys):
    cfg = tmp_path / "config.mk"
    odb = tmp_path / "3_place.odb"
    cfg.write_text("export MAX_ROUTING_LAYER = M9\nexport MAX_ROUTING_LAYER = $(TOP)\n")
    assert R.max_layer_of(odb) == "M9"
    cfg.write_text("export MAX_ROUTING_LAYER = M11foo # bad suffix\n")
    with pytest.raises(SystemExit) as ex:
        R.main(["--odb", str(odb), "--out", str(tmp_path)])
    assert ex.value.code == 2
    assert "M11foo" in capsys.readouterr().err
