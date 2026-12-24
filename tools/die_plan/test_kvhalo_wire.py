"""KVHALO-WIRE: die_trial.write_kit writes <out>/kvhalo_built.json from the kit's own inputs (closed view LEF header / block-metal map) and calls
plan_gate_pre.check_kvhalo with it.  Real functions: kvhalo_built, kvhalo_gate, check_kvhalo, and the real write_kit up to the preflight."""
import json
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT
import halo_check as H

T = "kv3_hub_Ei"
SHA = H.EXEMPT[T]["db_sha256"]


def plan(t=T, v=2.0):
    return {"name": "qwen_kvsys", "partition_types": {t: {"clock": {H.KEY: v}, "hard_cores": [{}]}}}



class _NS:
    def __init__(self, tns, maps=None):
        self.types = {t: {} for t in tns}
        if maps is not None:
            self._counted_db_shas = maps


def view(tmp, tn, sha, unit=None, name=None):
    f = tmp / (name or f"{tn}.lef")
    f.write_text(f"# abstract of unit {unit or tn} db_sha256 {sha}\nMACRO m\nEND m\n")
    return f


def gate(tmp, pl, ns, views):
    return DT.kvhalo_gate(ns, pl, tmp / "plan.json", tmp / "out", views)


def test_view_header_sha_passes_and_file_written(tmp_path):
    f = view(tmp_path, T, SHA)
    assert gate(tmp_path, plan(), _NS([T]), {T: f}) == []
    assert json.loads((tmp_path / "out" / "kvhalo_built.json").read_text()) == {T: SHA}


def test_block_metal_map_sha_passes(tmp_path):
    assert gate(tmp_path, plan(), _NS([T], {T: SHA}), {}) == []


def test_one_hex_digit_off_fails(tmp_path):
    bad = SHA[:-1] + ("0" if SHA[-1] != "0" else "1")
    r = gate(tmp_path, plan(), _NS([T]), {T: view(tmp_path, T, bad)})
    assert r and r[0].startswith("FAIL KVHALO " + T)


def test_missing_provenance_fails_and_names_type(tmp_path):
    r = gate(tmp_path, plan(), _NS([T]), {})
    assert any(x.startswith("FAIL KVHALO " + T + ": no db provenance") for x in r)
    assert json.loads((tmp_path / "out" / "kvhalo_built.json").read_text()) == {}


def test_header_for_other_unit_is_no_provenance(tmp_path):
    r = gate(tmp_path, plan(), _NS([T]), {T: view(tmp_path, T, SHA, unit="kv3_other")})
    assert r


def test_conflicting_sources_not_exempt(tmp_path):
    r = gate(tmp_path, plan(), _NS([T], {T: "1" * 64}), {T: view(tmp_path, T, SHA)})
    assert r and any("conflict" in x for x in r)


def test_unrelated_type_at_2_fails_even_with_a_sha(tmp_path):
    r = gate(tmp_path, plan("kv3_other", 2.0), _NS(["kv3_other"]), {"kv3_other": view(tmp_path, "kv3_other", SHA)})
    assert r and r[0].startswith("FAIL KVHALO kv3_other")


def test_plan_text_sha_is_not_provenance(tmp_path):
    pl = plan(); pl["partition_types"][T]["db_sha256"] = SHA; pl["odb_sha256"] = SHA
    assert gate(tmp_path, pl, _NS([T]), {})


# ---- the real write_kit calls it (up to the preflight; later heavy stages never run) ----
class Stop(Exception):
    pass


def run_kit(tmp_path, monkeypatch, pl, views, maps=None, preflight=True):
    ns = _NS(list(pl["partition_types"]), maps)
    ns.name = "qwen_kvsys"
    monkeypatch.setattr(DT.S, "load", lambda p: pl)
    monkeypatch.setattr(DT.S, "Plan", lambda raw, path: ns)
    import plan_inputs
    monkeypatch.setattr(plan_inputs, "check", lambda P_: None)
    monkeypatch.setattr(DT, "closed_view_candidates", lambda P_, v: (dict(views), {}))
    monkeypatch.setattr(DT, "ensure_view_taps", lambda *a, **k: (None, None))
    monkeypatch.setattr(DT, "require_taps_on_pins", lambda *a, **k: None)
    monkeypatch.setattr(DT, "install_counted_db_shas", lambda P_, d: None)
    monkeypatch.setattr(DT, "install_counted_views", lambda *a, **k: {})
    monkeypatch.setattr(DT, "provisional_reach", lambda *a, **k: None)
    monkeypatch.setattr(DT, "infra_default", lambda P_, f, l, r: (l, r))
    monkeypatch.setattr(DT, "KIT_PREFLIGHT", preflight)
    monkeypatch.setattr(DT, "_kit_stage", lambda *a, **k: None)
    import die_kit_preflight
    monkeypatch.setattr(die_kit_preflight, "run", lambda *a, **k: (_ for _ in ()).throw(Stop()))
    monkeypatch.setattr(DT, "set_gcell_from_coarse", lambda c: (_ for _ in ()).throw(Stop()))
    (tmp_path / "plan.json").write_text("{}")
    out = tmp_path / "kit"
    return out, lambda: DT.write_kit(str(tmp_path / "plan.json"), out)


def test_write_kit_exempt_type_passes_the_gate_and_writes_built(tmp_path, monkeypatch):
    out, go = run_kit(tmp_path, monkeypatch, plan(), {T: view(tmp_path, T, SHA)})
    with pytest.raises(Stop):
        go()
    assert json.loads((out / "kvhalo_built.json").read_text()) == {T: SHA}


def test_write_kit_stops_on_wrong_sha(tmp_path, monkeypatch, capsys):
    out, go = run_kit(tmp_path, monkeypatch, plan(), {T: view(tmp_path, T, "f" * 64)})
    with pytest.raises(SystemExit) as e:
        go()
    assert "KVHALO" in str(e.value) and "FAIL KVHALO " + T in capsys.readouterr().out


def test_write_kit_missing_provenance_stops_and_names_type(tmp_path, monkeypatch, capsys):
    out, go = run_kit(tmp_path, monkeypatch, plan(), {})
    with pytest.raises(SystemExit):
        go()
    o = capsys.readouterr().out
    assert f"FAIL KVHALO {T}: no db provenance" in o
    assert json.loads((out / "kvhalo_built.json").read_text()) == {}


def test_write_kit_no_preflight_only_reports(tmp_path, monkeypatch, capsys):
    out, go = run_kit(tmp_path, monkeypatch, plan(), {}, preflight=False)
    with pytest.raises(Stop):
        go()
    assert "FAIL KVHALO " + T in capsys.readouterr().out


# ---- the real kit files: bm/<type>.bm.json.gz carries "type" and "odb_sha256"; the LEF carries neither (KV-DIE-KIT) ----
def _bm(tmp, fname_type, sha, type_field="__same__"):
    import gzip
    d = tmp / "bm"; d.mkdir(exist_ok=True)
    doc = {"schema": "ot_block_metal/1", "odb_sha256": sha}
    if type_field is not None:
        doc["type"] = fname_type if type_field == "__same__" else type_field
    with gzip.open(d / f"{fname_type}.bm.json.gz", "wt") as f:
        json.dump(doc, f)
    return d


def test_gz_block_metal_map_gives_provenance_through_the_real_loader(tmp_path):
    d = _bm(tmp_path, T, SHA)
    ns = _NS([T]); DT.install_counted_db_shas(ns, d)
    assert gate(tmp_path, plan(), ns, {}) == []
    assert json.loads((tmp_path / "out" / "kvhalo_built.json").read_text()) == {T: SHA}


def test_gz_map_with_wrong_sha_fails(tmp_path):
    ns = _NS([T]); DT.install_counted_db_shas(ns, _bm(tmp_path, T, "e" * 64))
    assert gate(tmp_path, plan(), ns, {})


def test_gz_map_filed_under_another_type_is_no_provenance(tmp_path):    # file kv3_hub_Ei.bm.json.gz says "type": "kv3_hgi_v8"
    ns = _NS([T]); DT.install_counted_db_shas(ns, _bm(tmp_path, T, SHA, type_field="kv3_hgi_v8"))
    r = gate(tmp_path, plan(), ns, {})
    assert any("names type kv3_hgi_v8" in x for x in r)


def test_gz_map_without_type_field_still_counts(tmp_path):
    ns = _NS([T]); DT.install_counted_db_shas(ns, _bm(tmp_path, T, SHA, type_field=None))
    assert gate(tmp_path, plan(), ns, {}) == []


def test_stale_halo_check_on_sys_path_does_not_win_in_the_kit_gate(tmp_path, monkeypatch):   # KV-DIE-KIT 12-24: no attribute load_built
    stale = tmp_path / "stale"; stale.mkdir()
    (stale / "halo_check.py").write_text('STALE = True\n')
    monkeypatch.syspath_prepend(str(stale)); monkeypatch.delitem(sys.modules, "halo_check", raising=False)
    import importlib; assert importlib.import_module("halo_check").STALE
    assert gate(tmp_path, plan(), _NS([T]), {T: view(tmp_path, T, SHA)}) == []
    r = gate(tmp_path, plan(), _NS([T]), {})                                  # a failing gate also reads EXEMPT / KEY / HALO_UM: must be the tool's own
    assert any(x.startswith("FAIL KVHALO " + T + ": no db provenance") for x in r)
