"""signed_store_ingest: OT_INGEST_SKIP_RE keeps matching files off the archive (default: nothing changes); OT_INGEST_HOUR_GB caps one run."""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import signed_store_ingest as SSI

FILES = [("/a/x.odb", 1), ("/a/x.lib", 1), ("/a/y.spef.zst", 1), ("/a/signoff.json", 1), ("/a/so_out/r.rpt", 1)]


def names(files):
    return [f[0] for f in files]


def test_default_skips_only_the_routed_db(monkeypatch):
    monkeypatch.delenv("OT_INGEST_SKIP_RE", raising=False)
    monkeypatch.delenv("OT_INGEST_FULL_DB", raising=False)
    assert names(SSI.metadata_only(FILES)) == ["/a/x.lib", "/a/y.spef.zst", "/a/signoff.json", "/a/so_out/r.rpt"]


def test_skip_re_drops_libs_and_spef_keeps_records_and_reports(monkeypatch):
    monkeypatch.delenv("OT_INGEST_FULL_DB", raising=False)
    monkeypatch.setenv("OT_INGEST_SKIP_RE", r"\.(lib|spef)(\.zst)?$")
    assert names(SSI.metadata_only(FILES)) == ["/a/signoff.json", "/a/so_out/r.rpt"]


def test_full_db_switch_still_wins(monkeypatch):
    monkeypatch.setenv("OT_INGEST_FULL_DB", "1")
    monkeypatch.setenv("OT_INGEST_SKIP_RE", r"\.lib$")
    assert names(SSI.metadata_only(FILES)) == names(FILES)


def test_hour_cap_default_is_off(monkeypatch):
    monkeypatch.delenv("OT_INGEST_HOUR_GB", raising=False)
    assert importlib.reload(SSI).HOUR_BYTES == 0
    monkeypatch.setenv("OT_INGEST_HOUR_GB", "2.5")
    assert importlib.reload(SSI).HOUR_BYTES == 2.5e9
    monkeypatch.delenv("OT_INGEST_HOUR_GB")
    importlib.reload(SSI)
