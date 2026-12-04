"""SIGNOFF-INTEG 12-03 stage 1 (COORD): OT_MDRC_UNIDENTIFIED = legacy (default) | block.  An unidentified view behaves as
before the exact-core rules and says exact: false; a database that is identified binds in both modes."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402
import merged_drc_record as MDR  # noqa: E402
import merged_gds_drc as M  # noqa: E402
import view_blocked as VB  # noqa: E402
import view_sources as VS  # noqa: E402

A, B = "a" * 64, "b" * 64


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    monkeypatch.delenv(VS.UNIDENTIFIED_ENV, raising=False)
    monkeypatch.delenv("OT_VIEW_SOURCES", raising=False)
    monkeypatch.setenv("OT_CORE_GDS_PACK", "/nonexistent")


def mode(monkeypatch, value):
    monkeypatch.setenv(VS.UNIDENTIFIED_ENV, value)


def view(tmp_path, sidecar=None, gds_db=None, meta=True):
    lef = tmp_path / "ot_core.lef"
    lef.write_text("MACRO ot_core\n  SIZE 1 BY 1 ;\nEND ot_core\n")
    lefsha = hashlib.sha256(lef.read_bytes()).hexdigest()
    if sidecar:
        (tmp_path / "ot_core.odb.sha").write_text("%s %s\n" % (sidecar, lefsha))
    lef.with_suffix(".gds").write_bytes(b"gds")
    if meta:
        lef.with_suffix(".gds.json").write_text(json.dumps(dict(db_sha256=gds_db) if gds_db else {}))
    return lef


def test_default_is_legacy_and_a_typo_falls_back_with_a_warning(monkeypatch, capsys):
    assert VS.unidentified_mode() == "legacy"
    mode(monkeypatch, "BLOCK")
    assert VS.unidentified_mode() == "block" and not G.unidentified_legacy()
    mode(monkeypatch, "blok")
    assert VS.unidentified_mode() == "legacy" and "using legacy" in capsys.readouterr().err


@pytest.mark.parametrize("sidecar,gds_db", [(None, B), (None, None), (A, None)])
def test_kit_gate_missing_digest(tmp_path, monkeypatch, sidecar, gds_db):
    lef = view(tmp_path, sidecar, gds_db)
    core, refused = M.core_gds_check(lef)
    assert core == lef.with_suffix(".gds")
    x = M.core_exactness(lef, core)
    assert x["exact"] is False and x["reason"]
    mode(monkeypatch, "block")
    core, refused = M.core_gds_check(lef)
    assert core is None and refused


@pytest.mark.parametrize("value", ["legacy", "block"])
def test_kit_gate_identified_database_binds_in_both_modes(tmp_path, monkeypatch, value):
    mode(monkeypatch, value)
    lef = view(tmp_path, A, B)
    assert M.core_gds_check(lef)[0] is None
    lef = view(tmp_path, A, A)
    assert M.core_gds_check(lef)[0] == lef.with_suffix(".gds") and M.core_exactness(lef, lef.with_suffix(".gds"))["exact"]


def test_kit_plan_and_binding(tmp_path, monkeypatch):
    (tmp_path / "macros").mkdir()
    lef = view(tmp_path / "macros")
    (tmp_path / "x.def").write_text("DESIGN x ;\n")
    monkeypatch.setattr(M, "needs_gate", lambda l: True)
    kp = M.kit_plan(tmp_path)
    assert kp["cores"] and not kp["refused_core_gds"] and kp["exact"] is False and kp["core_exact"]["ot_core"]["reason"]
    kp["parent_def"] = str(tmp_path / "x.def")
    v = dict(parent_def_sha256=M.sha256_file(tmp_path / "x.def"), deck_sha256=M.PINNED_BEOL_DECK_SHA256, deck="beol",
             halo_um=M.DEFAULT_HALO_UM, allow_empty=kp["allow_empty"], tool_sha256=M.tool_sha256(),
             core_sha256={"ot_core": M.sha256_file(lef.with_suffix(".gds"))})
    assert M._binding_ok(v, kp)
    assert not M._binding_ok(dict(v, core_db_sha256={"ot_core": A}), kp)
    mode(monkeypatch, "block")
    assert not M._binding_ok(v, kp)
    assert M.kit_plan(tmp_path)["refused_core_gds"]


def record_run(tmp_path, monkeypatch, registry_odb):
    """merged_drc_record with extraction and the merged run replaced: one hard core, one offered build"""
    core = tmp_path / "cores" / "ot_core__x"
    core.mkdir(parents=True)
    (core / "6_final.odb").write_bytes(b"core")
    sha = hashlib.sha256(b"core").hexdigest()
    (tmp_path / "p.odb").write_bytes(b"parent")
    (tmp_path / "p.def").write_text("DESIGN p ;\n")

    def extract(odb, out, mem_gb=48):
        out = Path(out)
        (out / "lef").mkdir(parents=True, exist_ok=True)
        (out / "views.json").write_text(json.dumps(dict(design="p", views={"ot_core": dict(insts=1)})))
        (out / "self.json").write_text("{}")
        return out

    def call(cmd, env=None):
        out = Path(cmd[cmd.index("--out") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "verdict.json").write_text(json.dumps(dict(verdict="PASS", core_db_sha256={"ot_core": sha})))
        return 0
    monkeypatch.setattr(MDR, "extract", extract)
    monkeypatch.setattr(MDR.subprocess, "call", call)
    monkeypatch.setattr(MDR, "view_key", lambda v: "k")
    monkeypatch.setattr(MDR, "pin_match", lambda v, c: (1, 1))
    monkeypatch.setattr(MDR, "false_pg_ports", lambda v, c: dict(false=0))
    monkeypatch.setattr(MDR, "extra_pin_metal", lambda v, c: 0)
    monkeypatch.setattr(MDR, "plain_def", lambda s, d: Path(s))
    monkeypatch.setattr(MDR.Path, "unlink", lambda self, missing_ok=False: None)
    monkeypatch.setattr(VS, "geom_of_view", lambda v: None)
    monkeypatch.setattr(VS, "resolve", lambda *a, **k: dict(odb=registry_odb, why=None if registry_odb else "no digest",
                                                            match=None, basis=None, views=[]))
    MDR.main(["--odb", str(tmp_path / "p.odb"), "--def", str(tmp_path / "p.def"), "--cores", str(tmp_path / "cores"),
              "--out", str(tmp_path / "out")])
    return json.loads((tmp_path / "out" / "record.json").read_text())


def test_record_unidentified(tmp_path, monkeypatch):
    rec = record_run(tmp_path / "l", monkeypatch, None)
    assert rec["verdict"] == "PASS" and rec["exact"] is False and "no digest" in rec["reason"]
    row = Q.row_of(dict(odb_sha=A, record=B, where="-", die="d", element="e"), rec, "2026-12-09")
    assert row[5] == "PASS" and row[9] == "nonexact:ot_core" and row[6].startswith("exact: false, reason:")
    mode(monkeypatch, "block")
    assert record_run(tmp_path / "b", monkeypatch, None)["verdict"] == "UNVERIFIABLE"


@pytest.mark.parametrize("value", ["legacy", "block"])
def test_record_identified_core_unavailable_is_unverifiable(tmp_path, monkeypatch, value):
    mode(monkeypatch, value)
    rec = record_run(tmp_path, monkeypatch, A)
    assert rec["verdict"] == "UNVERIFIABLE" and A in rec["why"]


def row(verdict, col=None, date="2026-12-09", odb=A):
    return [odb, B, "h:/d", "die", "el", verdict, "", date, ""] + ([col] if col else [])


def test_counting_rule_by_mode(monkeypatch):
    marked, new = row("PASS", "nonexact:m"), row("PASS")
    for r in (marked, new):
        assert G.effective_rows([r]) == [r]
    proven = row("NONEXACT", G.PROVEN_NONEXACT)
    # voided in legacy mode too, and only an exact PASS restores the record
    for later in ([], [row("PASS", "nonexact:m")], [row("PASS")]):
        assert [f[5] for f in G.effective_rows([row("PASS"), proven] + later)] == ["NONEXACT"]
    exact = row("PASS", "exact:m=%s" % A)
    assert G.effective_rows([row("PASS"), proven, exact])[-1] == exact
    assert [f[5] for f in G.effective_rows([row("PASS"), row("NONEXACT", "nonexact:UNPROVEN"), new])] == ["NONEXACT", "PASS"]
    mode(monkeypatch, "block")
    for r in (marked, new):
        assert G.effective_rows([r]) == []


def test_queue_offers_name_builds_only_in_legacy(tmp_path, monkeypatch):
    (tmp_path / "6_final.odb").write_bytes(b"x")
    units = [dict(element="ot_core", odb_sha=B, dir=str(tmp_path))]
    monkeypatch.setattr(Q, "CORE_STORE", tmp_path / "nostore")
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    assert list(Q.run_offer({"ot_core": []}, units).values()) == [str(tmp_path)]
    assert list(Q.run_offer({"ot_core": [B]}, units)) == ["ot_core__" + B]
    mode(monkeypatch, "block")
    assert Q.run_offer({"ot_core": []}, units) == {}


def test_view_blocked_legacy_lists_only_contradictions(tmp_path):
    types = {}
    for name, sidecar, gds_db in (("t_nodigest", None, B), ("t_wrong", A, B), ("t_ok", A, A)):
        d = tmp_path / name
        d.mkdir()
        view(d, sidecar, gds_db)
        lef = d / "ot_core.lef"
        lef.write_text(lef.read_text() + "# %s\n" % name)
        if sidecar:
            (d / "ot_core.odb.sha").write_text("%s %s\n" % (sidecar, M.sha256_file(lef)))
        types[name] = dict(hard_cores=[dict(module="ot_core", lef="%s/ot_core.lef" % name)])
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(dict(partition_types=types)))
    old = VB.M.needs_gate
    VB.M.needs_gate = lambda l: True
    try:
        rows, state = VB.analyse(str(plan), str(tmp_path), [], mode="legacy")
        assert [r["example"] for r in rows if r["path"] == "kit"] == ["t_wrong"] and state["kit"]["blocked"] == 1
        rows, state = VB.analyse(str(plan), str(tmp_path), [], mode="block")
        assert state["kit"]["blocked"] == 2
    finally:
        VB.M.needs_gate = old


def test_a_legacy_pass_survives_a_later_gds_json(tmp_path, monkeypatch):
    (tmp_path / "macros").mkdir()
    lef = view(tmp_path / "macros", meta=False)
    (tmp_path / "x.def").write_text("DESIGN x ;\n")
    monkeypatch.setattr(M, "needs_gate", lambda l: True)

    def plan():
        kp = M.kit_plan(tmp_path)
        kp["parent_def"] = str(tmp_path / "x.def")
        return kp
    kp = plan()
    v = dict(parent_def_sha256=M.sha256_file(tmp_path / "x.def"), deck_sha256=M.PINNED_BEOL_DECK_SHA256, deck="beol",
             halo_um=M.DEFAULT_HALO_UM, allow_empty=kp["allow_empty"], tool_sha256=M.tool_sha256(),
             core_sha256={"ot_core": M.sha256_file(lef.with_suffix(".gds"))}, core_db_sha256={"ot_core": None})
    assert M._binding_ok(v, kp)
    lef.with_suffix(".gds.json").write_text(json.dumps(dict(db_sha256=A)))          # the digest backfill, same GDS bytes
    assert M._binding_ok(v, plan())
    assert not M._binding_ok(dict(v, core_db_sha256={"ot_core": B}), plan())         # a named database still binds


def queue_unit(tmp_path, monkeypatch):
    (tmp_path / "6_final.odb").write_bytes(b"x")
    monkeypatch.setattr(Q, "CORE_STORE", tmp_path / "store")
    monkeypatch.setattr(Q, "STATE", tmp_path / "state")
    monkeypatch.setattr(Q, "wanted_cores", lambda u, units: {"ot_core": []})
    monkeypatch.setattr(Q.G, "mgd_hard_macros", lambda rec: ["ot_core"])
    u = dict(element="parent", odb_sha=A, record=B, dir=str(tmp_path), signoff={})
    return u, [u, dict(element="ot_core", odb_sha=B, record="", dir=str(tmp_path), signoff={})]


def new_build(tmp_path):
    d = tmp_path / "store" / "ot_core__12345678"
    d.mkdir(parents=True)
    (d / "6_final.odb").write_bytes(b"another")


@pytest.mark.parametrize("later", [[row("PASS", "nonexact:ot_core")], []],         # inexact legacy PASS; unpublished ERROR
                         ids=["inexact-pass", "unpublished-error"])
def test_a_voided_record_is_not_rerun_every_cycle(tmp_path, monkeypatch, later):
    u, units = queue_unit(tmp_path, monkeypatch)
    rows = [row("PASS"), row("NONEXACT", G.PROVEN_NONEXACT)]
    assert Q.retry_ready(u, rows, units)
    Q.note_tried(u, units)
    assert not Q.retry_ready(u, rows + later, units)
    new_build(tmp_path)
    assert Q.retry_ready(u, rows + later, units)


def test_an_older_runners_tried_file_is_read(tmp_path, monkeypatch):
    u, units = queue_unit(tmp_path, monkeypatch)
    rows = [row("UNVERIFIABLE")]
    rows[0][6] = "no matching core layout for ot_core: regenerate the core GDS"
    Q.STATE.mkdir(parents=True)
    f = Q.STATE / ("tried-" + A[:16])
    f.write_text(json.dumps(sorted(Q.core_exports(units, {"ot_core"}))))       # what main writes
    monkeypatch.setattr(Q, "offered", lambda u, units: ["something else", "ot_core=" + B])
    assert not Q.retry_ready(u, rows, units)
    new_build(tmp_path)
    assert Q.retry_ready(u, rows, units)
    # a voided record last run by an older runner is run once under these rules
    assert Q.retry_ready(u, [row("PASS"), row("NONEXACT", G.PROVEN_NONEXACT)], units)


def test_a_pass_written_by_mains_tool_stays_valid_in_legacy(tmp_path, monkeypatch):
    (tmp_path / "macros").mkdir()
    lef = view(tmp_path / "macros", meta=False)
    (tmp_path / "x.def").write_text("DESIGN x ;\n")
    monkeypatch.setattr(M, "needs_gate", lambda l: True)
    kp = M.kit_plan(tmp_path)
    kp["parent_def"] = str(tmp_path / "x.def")
    v = dict(parent_def_sha256=M.sha256_file(tmp_path / "x.def"), deck_sha256=M.PINNED_BEOL_DECK_SHA256, deck="beol",
             halo_um=M.DEFAULT_HALO_UM, allow_empty=kp["allow_empty"], core_sha256={"ot_core": M.sha256_file(lef.with_suffix(".gds"))},
             tool_sha256="9fb0b747b1491cfea5fea09189e9266a8cfcc3dc1f257f256899af36ec58d0d8")      # as main wrote it
    assert M._binding_ok(v, kp)
    assert not M._binding_ok(dict(v, tool_sha256="0" * 64), kp)                  # any other tool
    assert not M._binding_ok(dict(v, core_sha256={"ot_core": A}), kp)            # the other bindings still hold
    assert not M._binding_ok(dict(v, parent_def_sha256=A), kp)
    mode(monkeypatch, "block")
    assert not M._binding_ok(v, kp)
