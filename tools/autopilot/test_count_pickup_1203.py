"""COUNT-11 12-03: the four reasons passing macro blocks sat uncounted."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
import merged_drc_queue as Q  # noqa: E402
import signed_compress as SC  # noqa: E402


def test_unreadable_file_is_named_not_summed():
    files = [["/a", "x"], ["/a", "y"]]
    assert AE.unreadable(files, {"/a/x": ["s", 1], "/a/y": ["s", 2]}) == ""
    assert "gone" in AE.unreadable(files, {"/a/x": ["s", 1], "/a/y": [None, "gone"]})


def test_runner_copy_covers_every_shipped_tool():
    files = Q.tool_files()
    assert {Path(f).name for f in files} >= set(Q.TOOLS)
    assert all((HERE.parent / f).is_file() for f in files)
    assert "tool-files" in (HERE / "merged_drc_cron.sh").read_text()


def test_signoff_hook_spools_a_merged_drc_only_record(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("so_hook", HERE.parent / "die_plan" / "signoff.py")
    so = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(so)
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "spool"))
    monkeypatch.setenv("OT_AUTO_EXPORT", "1")
    path = tmp_path / "signoff.json"
    for n, reasons in enumerate((["merged_gds_drc: NOT RUN (exact)"], ["merged_gds_drc: NOT RUN (exact)", "drc: FAIL"])):
        rec = dict(profile="minimal", verdict="NOT SIGNED", reasons=reasons, name="b%d" % n)
        path.write_text(json.dumps(rec))
        so.auto_export_enqueue(path, rec)
        assert len(list((tmp_path / "spool").glob("*.json"))) == 1


def test_receipts_go_out_per_unit_and_survive_a_hub_failure(monkeypatch):
    sent = []

    def run(cmd, input=None, **kw):
        if not sent:
            sent.append(None)
            raise OSError("hub down")
        sent.append(input)

    monkeypatch.setattr(AE.subprocess, "run", run)
    reports = [dict(key="k", ok=True)]
    AE.send_receipts("hub", reports)
    assert reports
    AE.send_receipts("hub", reports)
    assert not reports and '"k"' in sent[-1]
    assert "--disk 8" in (HERE / "merged_drc_queue.py").read_text()


def test_compress_keeps_bytes_and_records_hashes(tmp_path):
    p = tmp_path / "die" / "u" / "6_final.def"
    p.parent.mkdir(parents=True)
    p.write_bytes(b"NET x ;\n" * 100000)
    assert SC.candidates(tmp_path, 1000, 0) == [str(p)]
    assert SC.compress(str(tmp_path), str(p)) > 0
    assert not p.exists() and (p.parent / "6_final.def.zst").is_file()
    assert "./die/u/6_final.def" in (tmp_path / SC.LEDGER).read_text()


def test_export_make_room_finds_sibling_under_isolated_python(tmp_path):
    call = (
        "import runpy, sys\n"
        "make_room = runpy.run_path(sys.argv[1])['make_room']\n"
        "make_room.__globals__.update(RTX_ROOT=sys.argv[2], RESERVE_GB=-100)\n"
        "make_room()\n"
    )
    result = subprocess.run(
        [sys.executable, "-I", "-c", call, str(HERE / "auto_export.py"), str(tmp_path)],
        cwd=tmp_path, capture_output=True, text=True, check=True,
    )
    assert result.stdout == ""
    assert result.stderr == ""
