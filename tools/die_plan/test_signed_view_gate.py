"""VIEWSHA (COORD 12-30): every core view a plan row names must be the signed view.  Planted controls: a stale sha, an unsigned view, a
missing table, a revoked view, a stage-1 view on the signature path and a wrong sha in a stage-1 check each FAIL."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core_view_sha as CV  # noqa: E402
import plan_gate_pre as PG  # noqa: E402
import signed_view_gate as G  # noqa: E402

TABLE = "physical/die_plan/s81/plan_inputs/signed_view_sha_s81.json"


def _sha(b):
    return hashlib.sha256(b).hexdigest()


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path_factory):
    monkeypatch.setattr(G, "TOOL_ROOT", tmp_path_factory.mktemp("notool"))      # the committed table is tested on purpose, below
    for k in ("OT_SIGNED_VIEW_SHA", "OT_STAGE1_VIEWS", "OT_STAGE", "OT_REPO_ROOT"):
        monkeypatch.delenv(k, raising=False)


def _world(tmp_path, views, table, row=None, types=("t_a",)):
    """views {name: bytes} under tmp/v; one row of module m on every type -> (plan, plan path)"""
    (tmp_path / "v").mkdir(exist_ok=True)
    for n, b in views.items():
        (tmp_path / "v" / n).write_bytes(b)
    p = tmp_path / TABLE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(table))
    row = row or {"inst": "u", "module": "m", "lef": "v/m.lef", "lib": "v/m_tt.lib"}
    plan = {"die": {"name": "s81"}, "partition_types": {t: {"hard_cores": [row]} for t in types}}
    pp = tmp_path / "plan.json"
    pp.write_text(json.dumps(plan))
    return plan, pp


def _fails(tmp_path, plan, pp, **kw):
    return [x for x in G.findings(plan, str(tmp_path), pp, **kw) if x.startswith("FAIL ")]


GOOD = {"m.lef": b"lef signed", "m_tt.lib": b"lib signed"}
SIGNED = {"m": {".lef": _sha(b"lef signed"), "_tt.lib": _sha(b"lib signed")}}


@pytest.mark.parametrize("name", ["m.lef", "m_tt.lib"])
def test_planted_stale_sha_fails_correct_one_passes(tmp_path, name):
    plan, pp = _world(tmp_path, GOOD, SIGNED)
    assert not _fails(tmp_path, plan, pp)
    (tmp_path / "v" / name).write_bytes(b"old build")
    f = _fails(tmp_path, plan, pp)
    assert len(f) == 1 and f[0].startswith("FAIL VIEWSHA-STALE") and "t_a" in f[0] and _sha(b"old build")[:12] in f[0]


def test_row_pin_never_replaces_the_table(tmp_path):
    views = dict(GOOD, **{"m.lef": b"old"})
    plan, pp = _world(tmp_path, views, SIGNED, row={"module": "m", "lef": "v/m.lef", "lib": "v/m_tt.lib", "lef_sha256": _sha(b"old")})
    assert any("VIEWSHA-STALE .lef" in x for x in _fails(tmp_path, plan, pp))


def test_unsigned_missing_noview_and_no_table(tmp_path):
    plan, pp = _world(tmp_path, GOOD, {"other": SIGNED["m"]})
    assert [x.split()[1] for x in _fails(tmp_path, plan, pp)] == ["VIEWSHA-UNSIGNED"] * 2
    plan, pp = _world(tmp_path, GOOD, SIGNED, row={"module": "m", "lef": "v/gone.lef"})
    assert sorted(x.split()[1] for x in _fails(tmp_path, plan, pp)) == ["VIEWSHA-MISSING", "VIEWSHA-NOVIEW"]
    (tmp_path / TABLE).unlink()
    assert _fails(tmp_path, plan, pp)[0].startswith("FAIL VIEWSHA-NOSIGNED")
    assert _fails(tmp_path, plan, pp, signed=str(tmp_path / "nope.json"))[0].startswith("FAIL VIEWSHA-NOSIGNED")
    (tmp_path / TABLE).write_text("{}")
    assert _fails(tmp_path, plan, pp)[0].startswith("FAIL VIEWSHA-NOSIGNED")


def test_contents_and_physical_parts_rows_are_judged(tmp_path):
    plan, pp = _world(tmp_path, GOOD, SIGNED)
    plan["partition_types"]["t_a"] = {"contents": [{"module": "w", "physical_parts": [{"physical_master": "m", "lef": "v/m_tt.lib", "lib": "v/m_tt.lib"}]}]}
    assert any("VIEWSHA-STALE .lef of core module m" in x for x in _fails(tmp_path, plan, pp))


def test_ff_library_compared_when_signed_named_when_not(tmp_path):
    views = dict(GOOD, **{"m_ff.lib": b"ff"})
    plan, pp = _world(tmp_path, views, SIGNED)
    assert any(x.startswith("WARN VIEWSHA-FF-UNSIGNED") for x in G.findings(plan, str(tmp_path), pp))
    plan, pp = _world(tmp_path, views, {"m": dict(SIGNED["m"], **{"_ff.lib": _sha(b"other ff")})})
    assert any("VIEWSHA-STALE _ff.lib" in x for x in _fails(tmp_path, plan, pp))


def _revoked_table():
    s1 = {".lef": _sha(b"lef s1"), "_tt.lib": _sha(b"lib s1"), "class": "logic core, unsigned", "provenance": "ruling", "owed": "core signature owed"}
    why = "core has a proven open clock"
    return {"other": SIGNED["m"], "stage1_views": {"m": s1}, "revoked_views": {"m": {_sha(b"lef open"): why, _sha(b"lib open"): why}}}


S1 = {"m.lef": b"lef s1", "m_tt.lib": b"lib s1"}


@pytest.mark.parametrize("stage1", [False, True])
def test_revoked_view_fails_in_every_mode_and_names_why(tmp_path, stage1):
    plan, pp = _world(tmp_path, {"m.lef": b"lef open", "m_tt.lib": b"lib open"}, _revoked_table())
    f = _fails(tmp_path, plan, pp, stage1=stage1)
    assert len(f) == 2 and all("VIEWSHA-REVOKED" in x and "proven open clock" in x for x in f)


def test_stage1_view_accepted_for_stage1_refused_on_signature_path_wrong_sha_refused(tmp_path):
    plan, pp = _world(tmp_path, S1, _revoked_table())
    out = G.findings(plan, str(tmp_path), pp, stage1=True)
    assert not [x for x in out if x.startswith("FAIL ")] and sum(x.startswith("WARN VIEWSHA-STAGE1 ") for x in out) == 2
    assert [x.split()[1] for x in _fails(tmp_path, plan, pp)] == ["VIEWSHA-STAGE1-REFUSED"] * 2
    assert _fails(tmp_path, plan, pp, env={"OT_STAGE1_VIEWS": "1", "OT_STAGE": "2"})          # another stage cannot declare it
    assert not _fails(tmp_path, plan, pp, env={"OT_STAGE1_VIEWS": "1"})
    (tmp_path / "v" / "m.lef").write_bytes(b"some other build")
    f = _fails(tmp_path, plan, pp, stage1=True)
    assert len(f) == 1 and "VIEWSHA-STALE .lef" in f[0] and "stage-1 view" in f[0]


def test_stage1_entry_without_records_is_ignored_and_lists_work(tmp_path):
    t = _revoked_table()
    del t["stage1_views"]["m"]["owed"]
    plan, pp = _world(tmp_path, S1, t)
    assert [x.split()[1] for x in _fails(tmp_path, plan, pp, stage1=True)] == ["VIEWSHA-UNSIGNED"] * 2
    t = _revoked_table()
    t["stage1_views"]["m"][".lef"] = [_sha(b"variant 2"), _sha(b"lef s1")]
    plan, pp = _world(tmp_path, S1, t)
    assert not _fails(tmp_path, plan, pp, stage1=True)


def test_macro_class_is_not_called_signed_and_cannot_override_a_signed_entry(tmp_path):
    mv = {".lef": _sha(b"lef signed"), "_tt.lib": _sha(b"lib signed"), "class": "sram", "provenance": "as released"}
    plan, pp = _world(tmp_path, GOOD, {"other": SIGNED["m"], "macro_views": {"m": mv}})
    out = G.findings(plan, str(tmp_path), pp)
    assert not [x for x in out if x.startswith("FAIL ")] and "accepted but not signed: sram 2" in out[0]
    (tmp_path / "v" / "m.lef").write_bytes(b"old")
    assert any("!= pinned" in x for x in _fails(tmp_path, plan, pp))
    plan, pp = _world(tmp_path, GOOD, {"m": {".lef": _sha(b"x"), "_tt.lib": _sha(b"lib signed")}, "macro_views": {"m": mv}})
    assert any("VIEWSHA-STALE .lef" in x and "signed" in x for x in _fails(tmp_path, plan, pp))


def test_cli_scope_is_the_release_bind_types(tmp_path, capsys):
    plan, pp = _world(tmp_path, GOOD, SIGNED, types=("t_a", "t_b"))
    plan["partition_types"]["t_b"] = {"hard_cores": [{"module": "nosign", "lef": "v/m.lef", "lib": "v/m_tt.lib"}]}
    pp.write_text(json.dumps(plan))
    bt = tmp_path / "bt.txt"
    bt.write_text("t_a\n")
    a = ["--tree", str(tmp_path), "--plan", str(pp)]
    assert G.main(a) == 1
    assert G.main(a + ["--types", f"@{bt}"]) == 0
    assert G.main(a + ["--types", "nope"]) == 2


def test_plan_gate_runs_it_and_never_inherits_it(tmp_path):
    plan, pp = _world(tmp_path, dict(GOOD, **{"m.lef": b"old"}), SIGNED)
    f = PG.check_viewsha(str(tmp_path), str(pp))
    assert any(x.startswith("FAIL VIEWSHA-STALE") for x in f)
    assert PG.GP.demote(f) == f and "VIEWSHA" in PG.CLASSES and "VIEWSHA" not in PG.GP.SKIP_IN_BLOCK
    d = PG.pending_never_inherited({"inherited": [x for x in f if x.startswith("FAIL ")], "new": [], "changed": [], "gone": []})
    assert not d["inherited"] and d["new"]
    src = (Path(PG.__file__)).read_text()
    assert "findings += check_viewsha(tree, plan)" in src


def test_stage1_pre_record_vouches_for_no_signature_path(tmp_path, monkeypatch):
    pp = tmp_path / "plan.json"
    pp.write_text("{}")
    monkeypatch.setenv("OT_STAGE1_VIEWS", "1")
    rec = PG.pre_record(str(pp), None, None, None, (), [])
    assert rec["stage1_views"] and PG.store_record(rec, {"OT_PRE_RECORD_DIR": str(tmp_path / "s")}) is None
    j = {"plan_sha256": rec["plan_sha256"], "result": "PASS", "pre_record": rec}
    assert any("stage-1" in x for x in PG.verify_record(j, str(pp)))
    assert not PG.verify_record(j, str(pp), stage1=True)


def test_kit_generator_refuses_revoked_and_undeclared_stage1_views(tmp_path, monkeypatch):
    res = lambda p: tmp_path / p  # noqa: E731
    table = _revoked_table()
    core = {"module": "m", "lef": "lef", "lib": "lib"}

    def put(lef, lib):
        (tmp_path / "lef").write_bytes(lef)
        (tmp_path / "lib").write_bytes(lib)

    put(b"lef open", b"lib open")
    with pytest.raises(ValueError, match="REVOKED"):
        CV.gate(core, res, table)
    put(b"lef s1", b"lib s1")
    with pytest.raises(ValueError, match="no signed"):
        CV.gate(core, res, table)
    monkeypatch.setenv("OT_STAGE1_VIEWS", "1")
    CV.gate(core, res, table)
    put(b"another", b"lib s1")
    with pytest.raises(ValueError, match="STALE-CORE-VIEW"):
        CV.gate(core, res, table)


ROOT = Path(__file__).resolve().parents[2]


def _other_die(tmp_path, views, table_dir=None, die="qwen_compute"):
    for n, b in views.items():
        (tmp_path / n).write_bytes(b)
    plan = {"die": die, "partition_types": {"t_a": {"hard_cores": [{"module": "m", "lef": "m.lef", "lib": "m_tt.lib"}]}}}
    pp = tmp_path / "plan.json"
    pp.write_text(json.dumps(plan))
    return plan, pp


def test_die_without_a_table_is_not_checked_loudly_and_s81_stays_closed(tmp_path, capsys):
    plan, pp = _other_die(tmp_path, GOOD)
    out = G.findings(plan, str(tmp_path), pp)
    assert len(out) == 1 and out[0].startswith("WARN VIEWSHA-NOT-CHECKED die qwen_compute") and "NOT CHECKED" in out[0]
    assert G.main(["--tree", str(tmp_path), "--plan", str(pp)]) == 0 and "VIEWSHA-GATE NOT-CHECKED" in capsys.readouterr().out
    assert PG.promote_crashes(out) == out
    plan, pp = _other_die(tmp_path, GOOD, die="s81")
    assert _fails(tmp_path, plan, pp)[0].startswith("FAIL VIEWSHA-NOSIGNED")


def test_die_with_a_table_is_judged(tmp_path):
    plan, pp = _other_die(tmp_path, {"m.lef": b"old", "m_tt.lib": b"lib signed"})
    t = tmp_path / "physical/die_plan/qwen_compute/por/signed_view_sha_qc.json"
    t.parent.mkdir(parents=True)
    t.write_text(json.dumps(SIGNED))
    assert [x.split()[1] for x in _fails(tmp_path, plan, pp)] == ["VIEWSHA-STALE"]


def test_quiet_check_still_prints_not_checked_and_records_it(tmp_path):
    rec = PG.pre_record(str(tmp_path / "p"), None, None, None, (), ["WARN VIEWSHA-NOT-CHECKED die x: NOT CHECKED"])
    assert rec["viewsha_not_checked"] == ["WARN VIEWSHA-NOT-CHECKED die x: NOT CHECKED"] and rec["result"] == "PASS"
    assert 'w.startswith("WARN VIEWSHA-NOT-CHECKED ")' in Path(PG.__file__).read_text()


@pytest.mark.parametrize("die", ["s81", "qwen_compute"])
def test_revoked_view_fails_under_an_old_table_named_by_env(tmp_path, monkeypatch, die):
    """$OT_SIGNED_VIEW_SHA points at an old copy that still signs the revoked view: the tree's committed table revokes it"""
    old = tmp_path / "old_table.json"
    old.write_text(json.dumps(SIGNED))
    plan, pp = _other_die(tmp_path, GOOD, die=die)
    monkeypatch.setenv("OT_SIGNED_VIEW_SHA", str(old))
    assert not _fails(tmp_path, plan, pp)
    t = tmp_path / "physical/die_plan/s81/plan_inputs/signed_view_sha_s81.json"
    t.parent.mkdir(parents=True)
    t.write_text(json.dumps({"revoked_views": {"m": {_sha(b"lef signed"): "open clock"}}}))
    assert any("VIEWSHA-REVOKED" in x for x in _fails(tmp_path, plan, pp))
    monkeypatch.delenv("OT_SIGNED_VIEW_SHA")
    monkeypatch.setenv("OT_REPO_ROOT", str(tmp_path))
    with pytest.raises(ValueError, match="REVOKED: open clock"):
        CV.gate(plan["partition_types"]["t_a"]["hard_cores"][0], lambda p: tmp_path / p, json.loads(old.read_text()))


def test_plan_with_no_core_view_needs_no_table(tmp_path):
    plan = {"die": "s81", "partition_types": {"t_a": {}}}
    assert G.findings(plan, str(tmp_path), tmp_path / "p.json") == ["LIST VIEWSHA no core view row in scope"]


def _committed():
    return json.loads((ROOT / TABLE).read_text())


@pytest.fixture
def named(tmp_path, monkeypatch):
    """judge one row of module m against the COMMITTED table, its two files having the given shas"""
    def run(module, lef, lib, **kw):
        sha = {"a.lef": lef, "a_tt.lib": lib}

        def fake(p, c):
            if Path(p).name not in sha:
                raise FileNotFoundError(p)        # no FF library beside these rows
            return sha[Path(p).name]
        monkeypatch.setattr(G, "file_sha", fake)
        plan = {"partition_types": {"t_a": {"hard_cores": [{"module": module, "lef": "a.lef", "lib": "a_tt.lib"}]}}}
        return [x.split()[1] + " " + x for x in G.findings(plan, str(tmp_path), signed=str(ROOT / TABLE), **kw) if x.startswith("FAIL ")]
    return run


def test_committed_table_rxsf_has_no_signed_view(named):
    t = _committed()
    assert "dsfd_su_t_rxsf" not in t
    open_lef = next(h for h in t["revoked_views"]["dsfd_su_t_rxsf"] if h.startswith("02580c4a"))
    open_lib = next(h for h in t["revoked_views"]["dsfd_su_t_rxsf"] if h.startswith("261337098f7c"))
    for stage1 in (False, True):
        f = named("dsfd_su_t_rxsf", open_lef, open_lib, stage1=stage1)
        assert len(f) == 2 and all("VIEWSHA-REVOKED" in x and "open clock" in x for x in f)
    s1 = t["stage1_views"]["dsfd_su_t_rxsf"]
    assert s1[".lef"].startswith("ab08eb19471c") and s1["_tt.lib"].startswith("04fcefc39e2f")
    assert not named("dsfd_su_t_rxsf", s1[".lef"], s1["_tt.lib"], stage1=True)
    assert [x.split()[0] for x in named("dsfd_su_t_rxsf", s1[".lef"], s1["_tt.lib"])] == ["VIEWSHA-STAGE1-REFUSED"] * 2
    assert any("VIEWSHA-STALE .lef" in x for x in named("dsfd_su_t_rxsf", "0" * 64, s1["_tt.lib"], stage1=True))


@pytest.mark.parametrize("stage1", [False, True])
def test_committed_table_old_attn_views_fail_naming_uncovered_metal(named, stage1):
    t = _committed()
    assert "ot_hdc_v41x_attn_tr_x" not in t["stage1_views"]
    rev = t["revoked_views"]["ot_hdc_v41x_attn_tr_x"]
    lefs = [h for h, why in rev.items() if why.startswith("old attn_tr_x view")]
    libs = [h for h, why in rev.items() if why.startswith("TT library")]
    assert len(lefs) == 4 and len(libs) == 8
    for lef in lefs:
        f = named("ot_hdc_v41x_attn_tr_x", lef, libs[0], stage1=stage1)
        assert sum(x.startswith("VIEWSHA-REVOKED") for x in f) == 2 and any("uncovered M4/M5 metal" in x for x in f)
        assert all(x.startswith("VIEWSHA-REVOKED") or "VIEWSHA-MISSING _ff.lib" in x for x in f)


def test_committed_table_entries_are_full_shas():
    t = _committed()
    for m, e in t.items():
        if m not in G.SECTIONS:
            assert all(G._HEX.match(v) for x in (e if isinstance(e, list) else [e]) for v in x.values()), m
    for m, e in t["macro_views"].items():
        assert e["class"] and e["provenance"] and all(G._HEX.match(e[k]) for k in (".lef", "_tt.lib")), m


def test_committed_table_signs_four_attn_variants_and_revokes_the_first_cut():
    t = _committed()
    sets = t["ot_hdc_v41x_attn_tr_x"]
    assert [e[".lef"][:12] for e in sets] == ["448740dcf30f", "e0fb333cfe7c", "25cde82092bd", "b99300858b92"]
    assert all(sorted(e) == sorted(G.KINDS) for e in sets)
    rev = t["revoked_views"]["ot_hdc_v41x_attn_tr_x"]
    assert not {v for e in sets for v in e.values()} & set(rev)
    assert {h[:12] for h in rev} >= {"7004cb7ff22c", "8215a9d3d958"}
    assert "M2/V2 pending" in t["signed_provenance"]["ot_hdc_v41x_attn_tr_x"]


@pytest.mark.parametrize("lef,lib", [("825bff59d57f", "300ef939adae"), ("e0fb333cfe7c", "5e783590eab8"),
                                     ("25cde82092bd", "62d0bdd9a5a3"), ("c627298b97ac", "550e78dfa9f4")])
def test_committed_table_release2_attn_views_are_revoked(named, lef, lib):
    t = _committed()
    signed = [v for e in t["ot_hdc_v41x_attn_tr_x"] for v in e.values()]
    full = lambda h: next(v for v in signed + list(t["revoked_views"]["ot_hdc_v41x_attn_tr_x"]) if v.startswith(h))
    f = named("ot_hdc_v41x_attn_tr_x", full(lef), full(lib))
    assert any(x.startswith("VIEWSHA-REVOKED") and "release2" in x for x in f)


def _variants(tmp_path, lef, lib):
    """a row of module m whose signed entry holds two variants; lef/lib pick the variant of each file"""
    body = {"a": (b"lef a", b"lib a"), "b": (b"lef b", b"lib b"), "x": (b"lef x", b"lib x")}
    (tmp_path / "m.lef").write_bytes(body[lef][0])
    (tmp_path / "m_tt.lib").write_bytes(body[lib][1])
    table = tmp_path / "t.json"
    table.write_text(json.dumps({"m": [{".lef": _sha(body[v][0]), "_tt.lib": _sha(body[v][1])} for v in "ab"]}))
    core = {"module": "m", "lef": "m.lef", "lib": "m_tt.lib"}
    plan = {"die": "s81", "partition_types": {"t_a": {"hard_cores": [core]}}}
    fails = [x.split()[1] for x in G.findings(plan, str(tmp_path), tmp_path / "plan.json", signed=table) if x.startswith("FAIL ")]
    gen = CV.check(core, lambda p: tmp_path / p, json.loads(table.read_text()))
    return fails, sorted(k for k, *_ in gen)


@pytest.mark.parametrize("lef,lib,fails,gen", [
    ("a", "a", [], []), ("b", "b", [], []), ("a", "b", ["VIEWSHA-STALE"], ["lib"]), ("b", "x", ["VIEWSHA-STALE"], ["lib"]),
    ("x", "x", ["VIEWSHA-STALE", "VIEWSHA-STALE"], ["lef", "lib"])])
def test_signed_variants_pass_whole_and_never_mixed(tmp_path, lef, lib, fails, gen):
    assert _variants(tmp_path, lef, lib) == (fails, gen)
