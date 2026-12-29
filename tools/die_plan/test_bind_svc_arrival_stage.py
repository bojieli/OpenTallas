"""cmd_bind EXECUTED up to and through the svc arrival decision: every heavy stage is stubbed, the wiring in cmd_bind is real.
full bind -> rc 1 + SVC_ARRIVAL_STOP in the errors / bind_report; scoped bind (OT_BIND_ONLY_TYPES) -> rc unchanged + open_die_obligation;
--allow-torn-words -> rc unchanged + override recorded; a raised check -> stop (full) / recorded (scoped)."""
import argparse
import json
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import bind as BD  # noqa: E402
import svc_arrival_check as SAC  # noqa: E402


class Any(list):
    """absorbs every attribute / call / iteration the stubbed stages of cmd_bind touch; falsy and empty"""
    def __getattr__(self, name):
        return Any()
    def __call__(self, *a, **k):
        return Any()
    def __iter__(self):
        return iter(())
    def __bool__(self):
        return False
    def append(self, x):
        pass
    def extend(self, x):
        pass
    def get(self, k, d=None):
        return d
    def items(self):
        return []
    keys = values = items
    def __getitem__(self, k):
        return Any()
    def __contains__(self, k):
        return False


class StubB:
    def __init__(self, tmp):
        self.errors, self.warns, self.advisories = [], [], []
        self.ab, self.base, self.pc, self.probe_only, self.strict_types = {}, str(tmp), None, None, False
        self.counts, self.tied_pins, self.tied_by_port, self.variants, self.land_pads = {}, {}, {}, [], {}
        self.extra_lib, self.lane_count_pads, self.lane_count_sites, self.param_regen, self.rewire_stats = [], [], {}, {}, {}
        self.instance_path_params, self.type_splits, self.findings, self.sinks, self.cpart = {}, {}, [], {}, {}
        self.parts = {}
        self.F = Any()
        # what the QC lane boot step of cmd_bind reads (it runs for real here: no lane core in the stub bind, so it says nothing)
        self.plan, self.plan_dir = {"die": {"name": "s81"}}, tmp
        self._stream = None
    def __getattr__(self, name):
        return Any()
    def uniform_inner(self): pass
    def regen_params(self): pass
    def check_types(self): pass
    def emit(self, out): return []
    def report(self): return dict(proof={}, partitions=0, types=[], crossings=0, crossing_bits=0), []
    def bump_pins(self): return {}
    def bus_groups(self): return dict(summary={})
    def wavefront_plan(self): return None
    def bound_group_products(self): return []


@pytest.fixture
def run_bind(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_BIND_ONLY_TYPES", raising=False)
    monkeypatch.delenv(SAC.OVERRIDE_ENV, raising=False)
    out = tmp_path / "out"
    out.mkdir()
    plan = tmp_path / "plan.json"
    plan.write_text("{}")
    B = StubB(tmp_path)
    raw = {"die": {"name": "s81"}, "partition_types": {}}
    for name in ("_seal_gate",):
        monkeypatch.setattr(BD, name, lambda *a, **k: 0)
    monkeypatch.setattr(BD, "_bind_through_landings", lambda a: (raw, out, B, None, None))
    monkeypatch.setattr(BD, "unknown_plan_keys", lambda raw: [])
    monkeypatch.setattr(BD, "r8_fail_fast", lambda *a, **k: None)
    monkeypatch.setattr(BD, "only_types_select", lambda *a, **k: True)
    monkeypatch.setattr(BD.PB, "layout", lambda B: {})
    monkeypatch.setattr(BD, "undriven_census", lambda *a, **k: {})
    monkeypatch.setattr(BD, "undriven_census_line", lambda *a, **k: "")
    monkeypatch.setattr(BD, "lockup_key_errors", lambda *a, **k: [])
    monkeypatch.setattr(BD, "rebase_lib_paths", lambda *a, **k: [])
    monkeypatch.setattr(BD.E, "bindf_record", lambda *a, **k: None)
    monkeypatch.setattr(BD.Binder, "_param_all_check", staticmethod(lambda *a, **k: None), raising=False)
    monkeypatch.setattr(BD, "write_r8_all", lambda *a, **k: None)
    monkeypatch.setattr(BD, "write_all_errors", lambda *a, **k: None)
    monkeypatch.setattr(BD, "_stamp_plan", lambda rep: rep)
    monkeypatch.setattr(BD, "_reset_latency_meta", lambda *a, **k: {})
    monkeypatch.setattr(BD, "_count_cls", lambda x: {})
    monkeypatch.setattr(BD, "_desc_json", lambda *a, **k: None)
    import latency_consumers as LC, align_groups as AG, kit_topology
    monkeypatch.setattr(LC, "binder_leaves", lambda *a, **k: [])
    monkeypatch.setattr(LC, "r8_options", lambda *a, **k: {})
    monkeypatch.setattr(LC, "check", lambda *a, **k: dict(stats={}, r8={}, advisory=[], errors=[]))
    monkeypatch.setattr(BD.LT, "validate", lambda raw: [])
    monkeypatch.setattr(AG, "bind_check", lambda *a, **k: (None, []))
    monkeypatch.setattr(kit_topology, "write_bind_receipt", lambda *a, **k: None, raising=False)
    monkeypatch.setattr(kit_topology, "bind_receipt", lambda *a, **k: {}, raising=False)
    monkeypatch.setattr(BD, "_qc_lane_boot", lambda *a, **k: None, raising=False)            # QC cores only; reads the plan folder
    import ft_leg_gate
    monkeypatch.setattr(ft_leg_gate, "check", lambda *a, **k: None)
    monkeypatch.setattr(ft_leg_gate, "resolve_targets", lambda *a, **k: [])

    seen = {}

    def go(decision=None, scoped=False, allow=False, raises=None, die="s81", trial=False, slices_of=None):
        if slices_of:                    # {cell path: types}: the slices the emitted type t1 owns, through the real bound_slices()
            B.probe_only = dict(emitted=["t1"], requested=["t1"])
            monkeypatch.setattr(BD, "_path_types", lambda B: slices_of)
        raw["die"]["name"] = die
        def fake(out_, tree, sha, allow=None, scoped=False, slices=None, trial=None):
            if raises:
                raise raises
            seen.update(slices=slices, trial=trial)
            return decision(out_, tree, sha, allow, scoped)
        if scoped:
            monkeypatch.setenv("OT_BIND_ONLY_TYPES", "t1")
        monkeypatch.setattr(SAC, "bind_check", fake)
        a = argparse.Namespace(plan=str(plan), strict=False, asbuilt=None, allow_torn_words=allow, trial=trial, omit_sink_sidecar=False,
                               all_gaps=False, allow_src_root=[], types=None)
        rc = BD.cmd_bind(a)
        return rc, B, json.loads((out / "bind_report.json").read_text())
    go.seen = seen
    return go


def torn_check(out, tree, sha, allow, scoped):
    """what bind_check returns for a bind with 1 torn word and 2 misaligned nodes (the real check is exercised in test_svc_arrival_check)"""
    lines = ["SVC_TORN_WORD dn_09_08: stage counts {'asbuilt 3 landed 3': 682, 'asbuilt 3 landed 5': 123}",
             "SVC_MISALIGNED_NODE sid 1 a 45 b 40 diff 5", "SVC_MISALIGNED_NODE sid 2 a 38 b 32 diff 6"]
    res = dict(verdict="FAIL", adoption_ok=False, conditions=[], misaligned_nodes=2, torn_words=1,
               override=None, open_die_obligation=None, undetermined_reasons=[], stop=[])
    if scoped:
        res["open_die_obligation"] = dict(torn_words=1, misaligned_nodes=2, findings=lines)
    elif allow:
        res["override"] = dict(flag="--allow-torn-words", torn_words=1, misaligned_nodes=2, findings=lines)
    else:
        res["stop"] = lines
    return res


def test_full_bind_stops_rc1(run_bind, capsys):
    rc, B, rep = run_bind(torn_check)
    assert rc == 1
    assert any(e.startswith("SVC_ARRIVAL_STOP SVC_TORN_WORD dn_09_08") for e in B.errors)
    assert rep["n_errors"] == 3 and rep["svc_arrival"]["stop"]
    assert "STOP svc arrival" in capsys.readouterr().out


def test_scoped_bind_records_obligation_rc_unchanged(run_bind, capsys):
    rc, B, rep = run_bind(torn_check, scoped=True)
    assert rc == 0 and B.errors == []
    assert rep["svc_arrival"]["open_die_obligation"]["torn_words"] == 1
    assert "bind: SVC-ARRIVAL OPEN DIE OBLIGATION (scoped bind): 1 words, 2 nodes" in capsys.readouterr().out


# ---- the REAL bind_check behind cmd_bind: only the report (the lane arithmetic) is given ----
def _real(monkeypatch, run_bind, torn, **kw):
    real = SAC_BIND_CHECK
    monkeypatch.setattr(SAC, "report", lambda *a, **k: dict(verdict="FAIL", torn=torn, nodes=[], errors=[]))
    monkeypatch.setattr(SAC, "groups_sha256", lambda d: "0" * 64)
    return run_bind(lambda out, tree, sha, allow, scoped: real(out, tree, sha, allow=allow, scoped=scoped, slices=run_bind.seen["slices"],
                                                               trial=run_bind.seen["trial"]), scoped=True, **kw)


SAC_BIND_CHECK = SAC.bind_check
TORN = [dict(word="dn_09_08", stages={"asbuilt 3 landed 3": 682, "asbuilt 3 landed 13": 123})]


@pytest.mark.parametrize("path,stops", [("u_die.u_rsv_08.u_x", True), ("u_die.u_rsv_09.u_x", True), ("u_die.u_rsv_03.u_x", False)])
def test_scoped_bind_stops_on_a_torn_word_of_its_own_slice(run_bind, monkeypatch, capsys, path, stops):
    rc, B, rep = _real(monkeypatch, run_bind, TORN, slices_of={path: {"t1"}, "u_die.u_rsv_08.u_y": {"other"}})
    assert (rc, bool(B.errors)) == ((1, True) if stops else (0, False))
    assert rep["svc_arrival"]["open_die_obligation"]["torn_words"] == 1
    assert ("STOP svc arrival" in capsys.readouterr().out) is stops


def test_scoped_trial_passes_loud_and_marked(run_bind, monkeypatch, capsys, tmp_path):
    rc, B, rep = _real(monkeypatch, run_bind, TORN, slices_of={"u_die.u_rsv_08.u_x": {"t1"}}, trial=True)
    assert rc == 0 and B.errors == [] and rep["svc_arrival"]["override"]["flag"] == "--trial"
    assert "bind: DO_NOT_COUNT SVC_TORN_WORD dn_09_08" in capsys.readouterr().out
    assert json.loads((tmp_path / "out" / SAC.TRIAL_MARKER).read_text())["do_not_count"] is True


def test_scoped_equal_words_pass_and_clear_an_old_marker(run_bind, monkeypatch, tmp_path):
    (tmp_path / "out" / SAC.TRIAL_MARKER).write_text("{}")
    rc, B, rep = _real(monkeypatch, run_bind, [], slices_of={"u_die.u_rsv_08.u_x": {"t1"}})
    assert rc == 0 and B.errors == [] and not (tmp_path / "out" / SAC.TRIAL_MARKER).exists()


def test_bound_slices_unknown_svc_cell_is_not_silent():
    assert SAC.bound_slices({"u_die.u_renamed.u_x": {"svc_hi_dsdv_svc_rs__t2"}}, ["svc_hi_dsdv_svc_rs__t2"]) is None
    assert SAC.bound_slices({"u_die.u_gunit": {"gunit__t1"}}, ["gunit__t1"]) == set()


def test_override_rc_unchanged_and_recorded(run_bind, capsys):
    rc, B, rep = run_bind(torn_check, allow=True)
    assert rc == 0 and B.errors == []
    assert rep["svc_arrival"]["override"]["torn_words"] == 1
    assert "bind: OVERRIDE torn words allowed: 1 words, 2 nodes" in capsys.readouterr().out


def test_raised_check_full_stops(run_bind, capsys):
    rc, B, rep = run_bind(raises=RuntimeError("boom"))
    assert rc == 1 and any("SVC_ARRIVAL_STOP SVC_ARRIVAL_CHECK_RAISED RuntimeError: boom" in e for e in B.errors)
    assert "bind: SVC-ARRIVAL CHECK RAISED: RuntimeError: boom" in capsys.readouterr().out


def test_raised_check_scoped_records(run_bind, capsys):
    rc, B, rep = run_bind(raises=RuntimeError("boom"), scoped=True)
    assert rc == 0 and B.errors == [] and rep["svc_arrival"]["verdict"] == "UNDETERMINED"
    assert "bind: SVC-ARRIVAL CHECK RAISED: RuntimeError: boom" in capsys.readouterr().out


def test_other_die_not_checked(run_bind):
    rc, B, rep = run_bind(torn_check, die="kv")
    assert rc == 0 and "svc_arrival" not in rep and B.errors == []


@pytest.mark.parametrize("scoped", [False, True])
def test_decision_itself_raising_is_loud_stops_full_only(run_bind, monkeypatch, capsys, scoped):
    def boom(*a, **k):
        raise ImportError("no svc_arrival_check")
    monkeypatch.setattr(SAC, "bind_decision", boom)
    rc, B, rep = run_bind(torn_check, scoped=scoped)
    assert "bind: SVC-ARRIVAL CHECK RAISED: ImportError: no svc_arrival_check" in capsys.readouterr().out
    assert rep["svc_arrival"]["verdict"] == "UNDETERMINED"
    assert (rc, bool(B.errors)) == ((0, False) if scoped else (1, True))


OPTS = list(SAC.ZERO_CYCLE_OPTIONS)


def clean(*a):
    return dict(verdict="PASS", override=None, open_die_obligation=None, undetermined_reasons=[], stop=[])


@pytest.mark.parametrize("defines,scoped,stop,marked", [
    ([], True, "", False),
    (["OT_SVC_SRX=16"], False, "", False),
    (OPTS, True, "", True),                                     # one type: allowed, marked
    (OPTS, False, "SVC_OPTIONS_DIE_WIDE", True),                # full die bind: the manifest switches them on in all slices
    (OPTS[:3], True, "SVC_OPTIONS_INCOMPLETE", False),
    ([OPTS[1] + "=1"], False, "SVC_OPTIONS_INCOMPLETE", False),
])
def test_zero_cycle_options_of_the_manifest(run_bind, defines, scoped, stop, marked):
    go_b = run_bind.__closure__
    b = next(c.cell_contents for c in go_b if isinstance(c.cell_contents, StubB))
    b.ab = dict(defines=defines)
    rc, B, rep = run_bind(clean, scoped=scoped)
    assert rc == (1 if stop else 0) and any(str(e).startswith(stop) for e in rep["errors"]) is bool(stop)
    if stop == "SVC_OPTIONS_INCOMPLETE":
        assert all(o in " ".join(rep["errors"]) for o in OPTS)                       # the missing ones are named
    out = next(c.cell_contents for c in go_b if isinstance(c.cell_contents, Path) and (c.cell_contents / "bind_report.json").is_file())
    d = SAC.bind_do_not_count(out)
    assert bool(d) is marked and (not marked or "gating bench" in d["findings"][0])


def test_zero_cycle_options_in_a_plan_row_are_judged_per_type(tmp_path):
    f = SAC.zero_cycle_options
    assert f([], {"a": OPTS, "b": ["OT_X"], "c": None}, tmp_path, False) == []
    assert SAC.bind_do_not_count(tmp_path)["findings"] == ["SVC_OPTIONS type a: zero-cycle options, gating bench with this mix of types not run"]
    assert "type a" in f([], {"a": OPTS[:2]}, tmp_path, True)[0]
    assert f([], {}, tmp_path, True) == [] and SAC.bind_do_not_count(tmp_path) == {}            # a rebind removes the old marker


def test_both_markers_travel_together(tmp_path):
    SAC.zero_cycle_options(OPTS, {}, tmp_path, True)
    (tmp_path / SAC.TRIAL_MARKER).write_text(json.dumps(dict(do_not_count=True, flag="--trial", findings=["SVC_TORN_WORD x"])))
    d = SAC.bind_do_not_count(tmp_path)
    assert d["flag"] == "--trial, svc zero-cycle options" and len(d["findings"]) == 2 and d["do_not_count"] is True


def closure(run_bind, kind):
    return next(c.cell_contents for c in run_bind.__closure__ if isinstance(c.cell_contents, kind) and (kind is not dict or "partition_types" in c.cell_contents))


@pytest.mark.parametrize("opts,scoped,stop,marked", [
    (OPTS, True, "", True),
    (OPTS, False, "", True),                                    # released per plan row: a full bind may carry them, but never uncounted
    (OPTS[1:], True, "SVC_OPTIONS_INCOMPLETE type a", False),
    (["OT_SVC_SRX=16"], False, "", False),
])
def test_cmd_bind_hands_the_plan_rows_to_the_check(run_bind, tmp_path, opts, scoped, stop, marked):
    """the row's verilog_defines reach zero_cycle_options() through cmd_bind itself, not only in a direct call"""
    closure(run_bind, dict)["partition_types"].update(a=dict(verilog_defines=opts), b=dict(verilog_defines=["OT_X"]), c={})
    rc, B, rep = run_bind(clean, scoped=scoped)
    assert rc == (1 if stop else 0) and any(str(e).startswith(stop) for e in rep["errors"]) is bool(stop)
    d = SAC.bind_do_not_count(tmp_path / "out")
    assert bool(d) is marked and (not marked or "type a" in d["findings"][0])


def test_a_row_is_judged_with_the_die_wide_defines(tmp_path):
    stop = SAC.zero_cycle_options(OPTS[:2], {"a": OPTS[2:]}, tmp_path, True)
    assert len(stop) == 1 and stop[0].startswith("SVC_OPTIONS_INCOMPLETE the as-built manifest")      # type a itself has all four
    assert "type a" in SAC.bind_do_not_count(tmp_path)["findings"][0]


def test_a_leading_dash_d_in_the_manifest_is_the_same_define(tmp_path):
    assert SAC.zero_cycle_options(["-D" + o for o in OPTS], {}, tmp_path, True) == []
    assert SAC.bind_do_not_count(tmp_path)["do_not_count"] is True
    assert "INCOMPLETE" in SAC.zero_cycle_options(["-D" + o + "=1" for o in OPTS[:3]], {}, tmp_path, True)[0]


# ---- SVC-CORE-REGS: the merge core's pin registers against the define the slices are built with, and one P.V store delay everywhere
LEFS = {"wrapped": b"MACRO with pin registers", "other": b"MACRO nobody read"}


def regs_plan(tmp_path, monkeypatch, rows):
    """rows = {type: (view, its verilog_defines)}"""
    import hashlib
    monkeypatch.setattr(SAC, "MERGE_VIEWS", {hashlib.sha256(LEFS["wrapped"]).hexdigest()[:8]: 2})
    for v, text in LEFS.items():
        (tmp_path / v).mkdir(exist_ok=True)
        (tmp_path / v / "m.lef").write_bytes(text)
    return {t: dict(verilog_defines=d, hard_cores=[dict(module="ot_other", lef="x.lef"), dict(module=SAC.MERGE_CORE, lef=f"{v}/m.lef")])
            for t, (v, d) in rows.items()}


PR = "OT_SVC_MERGE_PR=2"


@pytest.mark.parametrize("wide,rows,stop", [
    ([PR], {"a": ("wrapped", []), "b": ("wrapped", None)}, []),
    (["-D" + PR], {"a": ("wrapped", [])}, []),
    ([], {"a": ("wrapped", [PR]), "b": ("wrapped", [PR])}, []),                                 # per type is as good as die-wide
    ([], {"a": ("wrapped", [PR]), "b": ("wrapped", [])}, ["SVC_MERGE_PR type b"]),
    ([], {"a": ("wrapped", [])}, ["SVC_MERGE_PR type a"]),
    (["OT_SVC_MERGE_PR=1"], {"a": ("wrapped", [])}, ["SVC_MERGE_PR type a"]),
    (["OT_SVC_MERGE_PR"], {"a": ("wrapped", [])}, ["SVC_MERGE_PR type a"]),
    ([PR], {"a": ("wrapped", ["OT_SVC_MERGE_PR=0"])}, ["SVC_MERGE_PR type a"]),                 # the type row decides over the manifest
    ([PR], {"a": ("other", [])}, ["SVC_MERGE_VIEW_UNKNOWN type a"]),                            # never taken as 0 cycles, whatever the define says
    ([], {"a": ("other", [])}, ["SVC_MERGE_VIEW_UNKNOWN type a"]),
    ([PR], {"a": ("missing", [])}, ["SVC_MERGE_VIEW_UNKNOWN type a"]),
    ([PR, "OT_SVC_PVQ_WR=4"], {"a": ("wrapped", []), "b": ("wrapped", [])}, []),
    ([PR], {"a": ("wrapped", ["OT_SVC_PVQ_WR=4"]), "b": ("wrapped", ["OT_SVC_PVQ_WR=4"])}, []),
    ([PR, "OT_SVC_PVQ_WR=4"], {"a": ("wrapped", ["OT_SVC_PVQ_WR=4"]), "b": ("wrapped", [])}, []),     # same value, once per type and once die-wide
    ([PR], {"a": ("wrapped", ["OT_SVC_PVQ_WR=4"]), "b": ("wrapped", [])}, ["SVC_PVQ_WR_MIXED"]),
    ([PR, "OT_SVC_PVQ_WR=4"], {"a": ("wrapped", ["OT_SVC_PVQ_WR=2"]), "b": ("wrapped", [])}, ["SVC_PVQ_WR_MIXED"]),
])
@pytest.mark.parametrize("trial", [False, True])
def test_cmd_bind_checks_the_core_registers(run_bind, tmp_path, monkeypatch, wide, rows, stop, trial):
    """through cmd_bind: a full bind stops (rc 1, bind_report), a trial goes on and is marked"""
    closure(run_bind, dict)["partition_types"].update(regs_plan(tmp_path, monkeypatch, rows))
    closure(run_bind, StubB).ab = dict(defines=wide)
    if trial:
        monkeypatch.setenv(SAC.TRIAL_ENV, "1")
    rc, B, rep = run_bind(clean)
    d = SAC.bind_do_not_count(tmp_path / "out")
    assert rc == (1 if stop and not trial else 0)
    got = d.get("findings", []) if trial else [e for e in rep["errors"] if str(e).startswith(("SVC_MERGE", "SVC_PVQ"))]
    assert len(got) == len(stop) and all(g.startswith(s) for g, s in zip(got, stop))
    assert bool(d) is bool(stop and trial) and (not d or d["do_not_count"] is True)


def test_core_registers_scoped_and_rebind(tmp_path, monkeypatch):
    raw = dict(partition_types=regs_plan(tmp_path, monkeypatch, {"a": ("wrapped", [PR]), "b": ("wrapped", [])}))
    f = lambda **k: SAC.core_regs(raw, [], tmp_path, tmp_path, **k)
    assert f(scoped=True, types={"a"}) == [] and f(scoped=True, types={"b"})[0].startswith("SVC_MERGE_PR type b")
    assert len(f(scoped=True)) == 1 == len(f(types={"a"}))                                      # a full bind judges every type
    raw["partition_types"]["b"]["verilog_defines"] = ["OT_SVC_PVQ_WR=4"]
    assert f(scoped=True, types={"a"})[0].startswith("SVC_PVQ_WR_MIXED")                        # the other slices matter for one drain date
    assert f(trial=True) == [] and "svc core registers" in SAC.bind_do_not_count(tmp_path)["flag"]
    raw["partition_types"]["b"]["verilog_defines"] = [PR]
    assert f() == [] and SAC.bind_do_not_count(tmp_path) == {}                                  # a rebind removes the old marker


def test_merge_view_table_is_the_view_in_the_tree():
    import hashlib
    for sha in SAC.MERGE_VIEWS:
        lef = Path(__file__).resolve().parents[2] / f"physical/die_plan/s81/pgviews_1225/{SAC.MERGE_CORE}_{sha}/{SAC.MERGE_CORE}.lef"
        if not lef.is_file():
            pytest.skip("view not in this checkout")
        assert hashlib.sha256(lef.read_bytes()).hexdigest()[:8] == sha
