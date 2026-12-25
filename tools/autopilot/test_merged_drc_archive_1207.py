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


def test_pass_from_a_superseded_deck_is_not_published(monkeypatch):
    import sys, pathlib
    sys.path.append(str(pathlib.Path(Q.__file__).resolve().parent.parent / "die_plan"))
    import merged_gds_drc as M
    old = dict(verdict="PASS", mgd=dict(deck_sha256="d8b963c69872510159604162dd0c0585d97ea58e51940b2cabffed20fdd50ea9"))
    assert not Q.current_deck(old)
    assert Q.current_deck(dict(verdict="PASS", mgd=dict(deck_sha256=M.PINNED_BEOL_DECK_SHA256)))
    assert Q.current_deck(dict(verdict="FAIL", mgd=old["mgd"])) and Q.current_deck(dict(verdict="NA"))
    monkeypatch.setattr(Q, "sh", lambda *a, **k: (_ for _ in ()).throw(AssertionError("hub written")))
    assert Q.publish([(dict(die="d", element="e"), old)]) == "nothing to publish"
