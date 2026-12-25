"""budgets.intra_extra_stages (KV-PC-HUB 12-05): +n register stages on matching intra-partition links, default off.
python3 -m pytest -q tools/die_plan/test_bind_intra_extra.py"""
import sys
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bind  # noqa: E402
import os  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402

import pytest  # noqa: E402


def _yosys_usable():
    """the elaborator this host would use exists: the pinned / qualified native Yosys, else the ORFS image (docker alone is not enough)"""
    import bind_elab as E
    y = E.bind_yosys()
    if y:
        return shutil.which(str(y)) is not None
    if not shutil.which("docker"):
        return False
    return subprocess.run(["docker", "image", "inspect", E.YOSYS_IMAGE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0


def _elab_missing():
    """what a real elaboration needs and this host / sparse checkout lacks ( = nothing)"""
    if not (HERE.parent / "die_port_bind.py").is_file():
        return "tools/die_port_bind.py is not in this (sparse) checkout"
    return "" if _yosys_usable() else "no usable Yosys: neither the qualified native build nor the ORFS docker image"


_MISSING = _elab_missing()
needs_yosys = pytest.mark.skipif(bool(_MISSING), reason=_MISSING or "elaboration available")


def _b(budgets):
    cells = [NS(path="u_slg"), NS(path="u_kvpc3_f"), NS(path="u_other")]
    plan = {"partitions": [{"name": "P0", "type": "kv3_pc"}], "budgets": budgets}
    return NS(plan=plan, F=NS(cells=cells)), bind.Binder._intra_extra_stages


def test_off_by_default():
    b, f = _b({})
    assert f(b, "P0", 0, "o_pc0", 1, "i_grp_f") == 0


def test_matching_link_gets_extra_and_others_not():
    rule = {"kv3_pc": [{"src": "u_slg$", "port": "^o_pc[0-3]$", "sink": "u_kvpc\\d_f$", "extra": 2},
                       {"src": "u_slg$", "port": "^o_pc", "sink": ".*", "extra": 1}]}
    b, f = _b({"intra_extra_stages": rule})
    assert f(b, "P0", 0, "o_pc0", 1, "i_grp_f") == 2          # the strictest (largest) matching rule
    assert f(b, "P0", 0, "o_pc0", 2, "x") == 1
    assert f(b, "P0", 0, "o_ctl", 1, "x") == 0
    assert f(b, "P1", 0, "o_pc0", 1, "x") == 0          # unknown partition: no rule


# ---- su_c: pipeline registers on the three red -> su8 status nets (QC-PIPE-RTL 12-24) ---------------------------------------------------
SU_C_TYPES = ("sle_su_c", "slw_su_c__cl92142dac", "slw_su_c__cl19bb38ef")
RED = "dvs_W0.u_core.u_sub.u_red"
SUVM = "dvs_W0.u_core.u_sub.u_suvm.u_su8"          # the leaf path of the real bind (slw_su_c__cl92142dac, 12-25)
SU_C_RULES = [
    {"src": r"(^|\.)u_red$", "port": r"^fault$", "sink": r"(^|\.)u_suvm\.u_su8$", "extra": 2, "class": "rf"},
    {"src": r"(^|\.)u_red$", "port": r"^busy$", "sink": r"(^|\.)u_suvm\.u_su8$", "extra": 2, "class": "rb"},
    {"src": r"(^|\.)u_red$", "port": r"^rd_v$", "sink": r"(^|\.)u_suvm\.u_su8$", "extra": 2, "class": "rv"},
]


def _bs(budgets, ptype="slw_su_c__cl92142dac"):
    cells = [NS(path=RED), NS(path=SUVM), NS(path="dvs_W0.u_core.u_sub.u_other")]
    plan = {"partitions": [{"name": "P0", "type": ptype}], "budgets": budgets}
    return NS(plan=plan, F=NS(cells=cells)), bind.Binder._intra_extra_stages


def test_su_c_rules_hit_exactly_the_three_nets():
    b, f = _bs({"intra_extra_stages": {t: SU_C_RULES for t in SU_C_TYPES}})
    assert f(b, "P0", 0, "fault", 1, "red_fault") == 2
    assert f(b, "P0", 0, "busy", 1, "red_busy") == 2
    assert f(b, "P0", 0, "rd_v", 1, "rd_v") == 2
    # the other red outputs (red_we / red_addr / red_data go to the boundary flops), other sinks and the reverse direction stay 0
    for port in ("red_we", "red_addr", "red_data"):
        assert f(b, "P0", 0, port, 1, "x") == 0
    assert f(b, "P0", 0, "fault", 2, "x") == 0
    assert f(b, "P0", 1, "fault", 0, "red_fault") == 0


def test_su_c_default_is_zero_for_every_type_without_rows():
    for t in SU_C_TYPES + ("some_other_type",):
        b, f = _bs({}, t)
        for port in ("fault", "busy", "rd_v"):
            assert f(b, "P0", 0, port, 1, "x") == 0
    # a rule set for one type leaves the others alone (the routed cl92142dac / cl19bb38ef dbs are rebuilt only when their plan gets rows)
    b, f = _bs({"intra_extra_stages": {"sle_su_c": SU_C_RULES}}, "slw_su_c__cl92142dac")
    assert f(b, "P0", 0, "fault", 1, "x") == 0


def test_class_depths_read_by_the_plan_side():
    cd = bind.Binder.intra_extra_class_depths
    assert cd({"intra_extra_stages": {"sle_su_c": SU_C_RULES}}, "sle_su_c") == {"rf": 2, "rb": 2, "rv": 2}
    assert cd({"intra_extra_stages": {"sle_su_c": SU_C_RULES}}, "slw_su_c__cl92142dac") == {}
    assert cd({}, "sle_su_c") == {}
    bad = SU_C_RULES + [dict(SU_C_RULES[0], extra=3)]
    import pytest
    with pytest.raises(ValueError, match="ISTATION-CLASS-AMBIGUOUS class=rf"):
        cd({"intra_extra_stages": {"sle_su_c": bad}}, "sle_su_c")


def test_class_depths_ignore_rules_without_a_class():
    plain = {"src": "u_slg$", "port": "^o_pc", "sink": ".*", "extra": 1}
    assert bind.Binder.intra_extra_class_depths({"intra_extra_stages": {"sle_su_c": [plain] + SU_C_RULES}}, "sle_su_c") == {"rf": 2, "rb": 2, "rv": 2}
    assert bind.Binder.intra_extra_class_depths({"intra_extra_stages": {"sle_su_c": [plain]}}, "sle_su_c") == {}


def test_schema_accepts_status_class_and_rejects_others():
    """QC-PIPE-RTL 12-24: the real bind refused the rows (SCHEMA-UNKNOWN-KEY 'class'): the schema must know the class key."""
    import jsonschema
    import pytest
    import schema as SC
    sub = SC.SCHEMA["properties"]["budgets"]["properties"]["intra_extra_stages"]
    for c in ("rf", "rb", "rv"):
        jsonschema.validate({"t": [{"src": "a", "port": "^fault$", "sink": "b", "extra": 2, "class": c}]}, sub)
    jsonschema.validate({"t": SU_C_RULES}, sub)
    for bad in ({"t": [{"extra": 2, "class": "xx"}]}, {"t": [{"extra": 2, "klass": "rf"}]}):
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.validate(bad, sub)


def test_a_class_rule_that_matches_no_link_is_an_error():
    """12-25: the real bind passed with the sink `u_suvm` (the leaf is u_suvm.u_su8) and carried no register at all."""
    t = "slw_su_c__cl92142dac"
    wrong = [dict(SU_C_RULES[0], sink=r"(^|\.)u_suvm$"), SU_C_RULES[1], {"src": "nothing$", "extra": 1}]
    b, f = _bs({"intra_extra_stages": {t: wrong}}, t)
    b.errors, b.warns = [], []
    assert f(b, "P0", 0, "fault", 1, "red_fault") == 0
    assert f(b, "P0", 0, "busy", 1, "red_busy") == 2
    bind.Binder.intra_extra_unmatched(b)
    assert len(b.errors) == 1 and "INTRA-EXTRA-NO-MATCH" in b.errors[0] and "rule=0 class=rf" in b.errors[0]
    assert len(b.warns) == 1 and "rule=2 class=None" in b.warns[0]
    b, f = _bs({}, t)
    b.errors, b.warns = [], []
    bind.Binder.intra_extra_unmatched(b)
    assert not b.errors and not b.warns


def test_no_match_error_of_a_type_outside_a_scoped_bind_is_only_a_warning():
    t = "slw_su_c__cl92142dac"
    b, _f = _bs({"intra_extra_stages": {t: SU_C_RULES[:1]}}, t)
    b.errors, b.warns = [], []
    bind.Binder.intra_extra_unmatched(b)
    known = [t, "sle_ctl__cla4f6f12f"]
    keep, warn = bind.probe_scope_split(b.errors, {"emitted": ["sle_ctl__cla4f6f12f"]}, known)
    assert keep == [] and len(warn) == 1 and warn[0].startswith("WARN-OUT-OF-SCOPE INTRA-EXTRA-NO-MATCH " + t)
    keep, warn = bind.probe_scope_split(b.errors, {"emitted": [t]}, known)
    assert keep == b.errors and warn == []


@needs_yosys
def test_analyse_itself_reports_the_unmatched_class_rule(tmp_path):
    """the call inside Binder.analyse (not only the method): bind_tiny, type ta, link u_a.o -> u_b.i"""
    import json
    import bind_elab as E
    ex = HERE / "examples" / "bind_tiny"
    ab = json.loads((ex / "die_plan_lanes.json").read_text())["asbuilt"]
    E.elab(ab, str(ex), str(tmp_path), 4)
    y = json.loads((tmp_path / "asbuilt.json").read_text())
    def run(name, sink):
        p = json.loads((ex / "die_plan_lanes.json").read_text())
        p["asbuilt"]["base"] = str(ex)
        p.setdefault("budgets", {})["intra_extra_stages"] = {"ta": [{"src": r"u_a$", "port": "^o$", "sink": sink, "extra": 1, "class": "rf"}]}
        f = tmp_path / (name + ".json")
        f.write_text(json.dumps(p))
        B = bind.Binder(bind.load_plan(str(f)), y, f.parent, str(ex))
        B.map_cells()
        B.analyse()
        return [e for e in B.errors if "INTRA-EXTRA-NO-MATCH" in e]
    assert run("good", r"u_b$") == []
    bad = run("bad", r"u_b\.u_inner$")
    assert len(bad) == 1 and bad[0].startswith("INTRA-EXTRA-NO-MATCH ta rule=0 class=rf")
