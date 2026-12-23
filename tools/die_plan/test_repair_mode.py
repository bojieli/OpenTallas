"""REPAIR-MODE 12-23: plan type key partition_types.<t>.repair_mode ('none' | 'stage1' | absent).
Schema accept / reject, the four nr_patch.sh items byte-exact, config.mk replace / already-present cases, absent key = byte-identical kit."""
import copy

import pytest

import gen_phys as G
import schema as S
from test_pad_keepout import _gen, _tree

GATE = "/work/gp_noconverge_gate.tcl"
NOREPAIR = (f"source {GATE}\n"
            'proc repair_design_helper {} { puts "OT_NOREPAIR repair_design skipped (stage 1, not timing-ready)" }\n')
MARK = "stage 1 only: 3_4 repair_design skipped, SKIP_INCREMENTAL_REPAIR=1; NOT TIMING-READY (stage 2 needs repair)\n"
OVR = "override export PRE_RESIZE_TCL = /work/norepair.tcl"


def _errs(**keys):
    from test_g2 import PAIR
    d = copy.deepcopy(PAIR)
    d["partition_types"]["fa"].update(keys)
    return S.validate_structure(d)


def test_schema_accepts_none_and_stage1():
    assert _errs(repair_mode="none") == [] and _errs(repair_mode="stage1") == []


@pytest.mark.parametrize("bad", ["full", "", "STAGE1", True, 1, None, ["stage1"]])
def test_schema_rejects_others(bad):
    assert _errs(repair_mode=bad)


def _mk(tmp_path, text):
    (tmp_path / "config.mk").write_text(text)
    return tmp_path


def test_unit_stage1_chains_the_last_hook_and_appends_override(tmp_path):
    _mk(tmp_path, f"export X = 1\nexport PRE_RESIZE_TCL = {GATE}\n")
    assert G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"}) == "norepair.tcl"
    assert (tmp_path / "norepair.tcl").read_text() == NOREPAIR
    assert (tmp_path / "NOT_TIMING_READY").read_text() == MARK
    mk = (tmp_path / "config.mk").read_text().splitlines()
    assert mk[:2] == ["export X = 1", f"export PRE_RESIZE_TCL = {GATE}"]      # the old line stays
    assert mk[-2:] == [OVR, "export SKIP_INCREMENTAL_REPAIR = 1"] and mk[2].startswith("# REPAIR-MODE")
    assert G._last_hook(mk, "PRE_RESIZE_TCL") == "/work/norepair.tcl"


def test_unit_appended_line_is_override_export(tmp_path):
    """a plain 'export PRE_RESIZE_TCL' appended after the original would not win in make: the line must carry 'override export'"""
    _mk(tmp_path, f"export PRE_RESIZE_TCL = {GATE}\n")
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    lines = (tmp_path / "config.mk").read_text().splitlines()
    new = [x for x in lines[1:] if "PRE_RESIZE_TCL" in x and "norepair.tcl" in x]
    assert new == ["override export PRE_RESIZE_TCL = /work/norepair.tcl"]
    assert all(x.startswith("override export ") for x in new)


def test_unit_norepair_sources_whatever_the_last_hook_is(tmp_path):
    _mk(tmp_path, "export PRE_RESIZE_TCL = /work/a.tcl\noverride export PRE_RESIZE_TCL = /work/h4_meta_reflow.tcl\n")
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    assert (tmp_path / "norepair.tcl").read_text().splitlines()[0] == "source /work/h4_meta_reflow.tcl"


def test_unit_stage1_keeps_existing_skip_incremental(tmp_path):
    mk = f"export SKIP_INCREMENTAL_REPAIR = 1   # proof kit\nexport PRE_RESIZE_TCL = {GATE}\n"
    _mk(tmp_path, mk)
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    out = (tmp_path / "config.mk").read_text()
    assert out.count("SKIP_INCREMENTAL_REPAIR") == 1 and out.endswith(OVR + "\n")


def test_unit_stage1_config_without_trailing_newline(tmp_path):
    _mk(tmp_path, f"export PRE_RESIZE_TCL = {GATE}")
    G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    assert (tmp_path / "config.mk").read_text().splitlines()[:2] == [f"export PRE_RESIZE_TCL = {GATE}",
                                                                      "# REPAIR-MODE 12-23 (plan partition_types.<type>.repair_mode = stage1): no 3_4 repair_design, no 5_1 incremental repair; NOT TIMING-READY"]


def test_unit_kit_without_pre_resize_hook_stops_and_writes_nothing(tmp_path):
    _mk(tmp_path, "export X = 1\n")
    with pytest.raises(SystemExit, match="PRE_RESIZE_TCL"):
        G.install_repair_mode(tmp_path, "t", {"repair_mode": "stage1"})
    assert sorted(p.name for p in tmp_path.iterdir()) == ["config.mk"] and (tmp_path / "config.mk").read_text() == "export X = 1\n"


@pytest.mark.parametrize("t", [{}, None, {"repair_mode": "none"}])
def test_unit_absent_or_none_writes_nothing(tmp_path, t):
    (tmp_path / "config.mk").write_text("export PRE_RESIZE_TCL = /work/x.tcl\n")
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    assert G.install_repair_mode(tmp_path, "t", t) is None
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_unit_bad_value_raises(tmp_path):
    (tmp_path / "config.mk").write_text("")
    with pytest.raises(ValueError, match="repair_mode"):
        G.install_repair_mode(tmp_path, "t", {"repair_mode": "full"})


def test_generated_kit_stage1(tmp_path):
    kd = _gen(tmp_path, "fa", {"repair_mode": "stage1"})
    assert (kd / "norepair.tcl").read_text() == NOREPAIR
    assert (kd / "NOT_TIMING_READY").read_text() == MARK
    assert (kd / "gp_noconverge_gate.tcl").is_file()          # what norepair.tcl sources must be in the kit
    mk = (kd / "config.mk").read_text().splitlines()
    assert G._last_hook(mk, "PRE_RESIZE_TCL") == "/work/norepair.tcl" and mk.count(OVR) == 1
    assert (kd / "norepair.tcl").read_text().splitlines()[0] == "source " + G._last_hook(mk[:mk.index(OVR)], "PRE_RESIZE_TCL")
    assert [l for l in mk if "SKIP_INCREMENTAL_REPAIR" in l and not l.lstrip().startswith("#")].count("export SKIP_INCREMENTAL_REPAIR = 1") == 1


def test_generated_kit_without_key_or_none_is_byte_identical(tmp_path, monkeypatch):
    real = _tree(_gen(tmp_path / "real", "fa", {}))
    none = _tree(_gen(tmp_path / "none", "fa", {"repair_mode": "none"}))
    monkeypatch.setattr(G, "install_repair_mode", lambda *a, **k: None)
    off = _tree(_gen(tmp_path / "off", "fa", {}))
    assert len(real) > 50 and "norepair.tcl" not in real and "NOT_TIMING_READY" not in real
    assert real == off == none


def test_schema_json_on_disk_in_step():
    import json
    from pathlib import Path
    on_disk = json.loads((Path(S.__file__).with_name("die_plan.schema.json")).read_text())
    assert on_disk == json.loads(json.dumps(S.SCHEMA)) and on_disk["properties"]["partition_types"]["additionalProperties"]["properties"]["repair_mode"] == {"enum": ["none", "stage1"]}


def test_call_site_is_in_write_type_kit():
    from pathlib import Path
    src = Path(G.__file__).read_text()
    call = "\n    install_repair_mode(kd, tn, t)"
    assert src.count(call) == 1
    assert src.index("\n    install_place_blockages(kd, tn, t)") < src.index(call) < src.index("write_partition_freeze(P, tn, kd, planned_pins")


# ---- signoff.py: a full sign-off refuses a NOT_TIMING_READY kit, stage 1 accepts it ----
import signoff  # noqa: E402


def _kit(tmp_path, marker=True, stage=None):
    k = tmp_path / "kit"
    k.mkdir()
    (k / "config.mk").write_text("export X = 1\n")
    if marker:
        (k / "NOT_TIMING_READY").write_text(MARK)
    if stage:
        (k / "stage").write_text(stage + "\n")
    return k


STAGES = [(None, None), ("1", None), ("2", None), ("3", None), (None, "1"), (None, "2"), (None, "3"), ("1", "2"), ("2", "1")]
REFUSE = r"NOT_TIMING_READY.*signoff\.py stage1.*regenerated kit without repair_mode"


@pytest.mark.parametrize("env,file", STAGES)
def test_run_refuses_marker_kit_whatever_the_stage(tmp_path, monkeypatch, env, file):
    k = _kit(tmp_path, stage=file)
    monkeypatch.delenv("OT_STAGE", raising=False)
    if env:
        monkeypatch.setenv("OT_STAGE", env)
    with pytest.raises(SystemExit, match=REFUSE):
        signoff.refuse_not_timing_ready(k)


@pytest.mark.parametrize("env", ["2", "3"])
def test_signoff_without_marker_unchanged(tmp_path, monkeypatch, env):
    monkeypatch.setenv("OT_STAGE", env)
    assert signoff.refuse_not_timing_ready(_kit(tmp_path, marker=False)) is None
    assert signoff.refuse_not_timing_ready(None) is None


def _eco(tmp_path, marker=True, parent_stage="2", eco_stage=None):
    """an ECO folder below a kit: <kit>/eco_x/i1 holds config_eco.mk only; the marker / stage file sit in the parent kit"""
    k = _kit(tmp_path, marker=marker, stage=parent_stage)
    e = k / "eco_20261105_015748_1651180" / "i1"
    e.mkdir(parents=True)
    (e / "config_eco.mk").write_text("override export CORNERS = bc\n")
    if eco_stage:
        (e / "stage").write_text(eco_stage + "\n")
    return k, e


@pytest.mark.parametrize("env", [None, "1", "2", "3"])
@pytest.mark.parametrize("pstage,estage", [(None, None), ("1", None), ("2", None), ("3", None), ("2", "1"), ("2", "2"), ("1", "2"), (None, "1")])
def test_run_refuses_eco_below_marked_parent_whatever_the_stage(tmp_path, monkeypatch, env, pstage, estage):
    k, e = _eco(tmp_path, parent_stage=pstage, eco_stage=estage)
    monkeypatch.delenv("OT_STAGE", raising=False)
    if env:
        monkeypatch.setenv("OT_STAGE", env)
    with pytest.raises(SystemExit, match=REFUSE):
        signoff.refuse_not_timing_ready(e)


def test_signoff_eco_below_unmarked_parent_unchanged(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_STAGE", raising=False)
    k, e = _eco(tmp_path, marker=False, parent_stage="2")
    assert signoff.refuse_not_timing_ready(e) is None
    for v in ("1", "3"):
        monkeypatch.setenv("OT_STAGE", v)
        assert signoff.refuse_not_timing_ready(e) is None


def test_kit_stage_agrees_with_stage_profile(tmp_path, monkeypatch):
    import stage_profile
    for env in (None, "1", "2", "3", "x"):
        for file in (None, "1", "2", "3", "junk"):
            monkeypatch.delenv("OT_STAGE", raising=False)
            if env:
                monkeypatch.setenv("OT_STAGE", env)
            k = _kit(tmp_path / f"{env}{file}", stage=file) if (tmp_path / f"{env}{file}").mkdir() is None else None
            assert signoff.kit_stage(k) == stage_profile.stage(kit=k)


def test_marker_name_is_the_generators():
    assert signoff.NOT_TIMING_READY_MARKER == "NOT_TIMING_READY"


def _run_main(monkeypatch, tmp_path, kit, stage_cmd):
    monkeypatch.setattr(signoff, "discover", lambda base, kit=None, sdc=None, record=None: dict(sdc="x.sdc", kit=str(kit)))
    monkeypatch.setattr(signoff, "require_signoff_bundle", lambda: (_ for _ in ()).throw(RuntimeError("REACHED-PAST-GUARD")))
    argv = [stage_cmd, "--base", str(tmp_path), "--kit", str(kit), "--out", str(tmp_path / "o")]
    return signoff.main(argv)


def test_cmd_run_is_guarded_at_stage_2(tmp_path, monkeypatch):
    k = _kit(tmp_path)
    monkeypatch.setenv("OT_STAGE", "2")
    with pytest.raises(SystemExit, match="NOT_TIMING_READY"):
        _run_main(monkeypatch, tmp_path, k, "run")


def test_cmd_run_marker_free_kit_goes_past_the_guard(tmp_path, monkeypatch):
    k = _kit(tmp_path, marker=False)
    monkeypatch.setenv("OT_STAGE", "2")
    with pytest.raises(RuntimeError, match="REACHED-PAST-GUARD"):
        _run_main(monkeypatch, tmp_path, k, "run")


def test_stage1_command_does_not_look_at_the_marker():
    import inspect
    assert "refuse_not_timing_ready" not in inspect.getsource(signoff.cmd_stage1) + inspect.getsource(signoff.stage1_record)



def test_cmd_run_is_guarded_at_stage_1_too(tmp_path, monkeypatch):
    k = _kit(tmp_path)
    monkeypatch.setenv("OT_STAGE", "1")
    with pytest.raises(SystemExit, match="NOT_TIMING_READY"):
        _run_main(monkeypatch, tmp_path, k, "run")


def test_stage1_command_still_takes_a_marked_kit_and_its_eco(tmp_path, monkeypatch):
    """`signoff.py stage1` on a marked kit (and on an ECO folder below a marked parent) goes through to stage1_record: no SystemExit from the marker"""
    k, e = _eco(tmp_path, parent_stage="2")
    monkeypatch.setattr(signoff, "stage1_record", lambda *a, **kw: (_ for _ in ()).throw(RuntimeError("REACHED-STAGE1-RECORD")))
    for kit in (k, e):
        for env in ("1", "2"):
            monkeypatch.setenv("OT_STAGE", env)
            with pytest.raises(RuntimeError, match="REACHED-STAGE1-RECORD"):
                _run_main(monkeypatch, tmp_path, kit, "stage1")
