"""MDRC-CORES 12-07: exports whose databases live only on the archive are still queued and offered as cores"""
import merged_drc_gate as G
import merged_drc_queue as Q


def test_archived_files_count_as_present(tmp_path, monkeypatch):
    d = tmp_path / "s81" / "core_a__ax_1"
    d.mkdir(parents=True)
    monkeypatch.setattr(Q, "EXPORT", tmp_path)
    monkeypatch.setattr(Q, "ARCHIVE", "u@h:/a")
    monkeypatch.setattr(Q, "_ARCHIVED", [{"s81/core_a__ax_1/6_final.odb", "s81/core_a__ax_1/6_final.def.zst"}])
    assert Q.present(str(d), "6_final.odb") and Q.has_def(str(d)) and not Q.present(str(d), "signoff.json")
    u = dict(element="core_a__ax", dir=str(d), odb_sha="ab" * 32)
    assert Q.core_exports([u], {"core_a"}, store=tmp_path / "none") == {"core_a__abababab": str(d)}
    monkeypatch.setattr(Q, "ARCHIVE", "")
    assert not Q.has_def(str(d)) and Q.core_exports([u], {"core_a"}, store=tmp_path / "none") == {}


def test_owner_empty_allowed_classes():
    for m in ("ot_s81_pma_rxm", "ot_qkvd_ucie_x64_phy", "ot_rom_64x32_m2"):
        assert G.mgd_hard_macros({"corners": {"tt": {"macro_libs": ["x/%s_tt.lib" % m]}}}) == []


def test_masters_named_missing_are_offered():
    row = ["o", "r", "w", "d", "e", "UNVERIFIABLE", "no matching core layout for leaf_a, leaf_b: these logic cells are empty"]
    assert Q.named_missing([row]) == {"leaf_a", "leaf_b"}
    assert Q.wanted_masters(dict(signoff={}, nested=["leaf_a"])) == {"leaf_a"}
