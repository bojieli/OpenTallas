"""NOTREAL-GATE 12-22: signoff.py never spools or signs a record whose database holds an OT_NOTREAL_* master (real functions: auto_export_enqueue, export_gate_rc)."""
import json, os, sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff as S
import export_gate as EG

NAME = b"OT_NOTREAL_START_STAGE_CLK_ANCHOR"


def mk(tmp, odb=b"clean", v=b"module m; endmodule\n", die="s81"):
    d = tmp / "kit"; d.mkdir(exist_ok=True)
    (d / "6_final.odb").write_bytes(odb); (d / "6_final.v").write_bytes(v)
    rec = dict(profile="minimal", verdict="SIGNED", name="u", inputs=dict(odb=str(d / "6_final.odb"), odb_sha256="d" * 64), checks={}, reasons=[])
    so = tmp / "so"; so.mkdir(exist_ok=True)
    p = so / "signoff.json"; p.write_text(json.dumps(rec))
    return p, rec


@pytest.fixture(autouse=True)
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "spool"))
    monkeypatch.setenv("OT_EXPORT_HOLD", str(tmp_path / "none.tsv"))
    monkeypatch.setattr(S, "stage2_kit_capsule", lambda *a, **k: None)
    monkeypatch.delenv("OT_EXPORT_DIE", raising=False)


def test_clean_record_is_spooled_and_keeps_its_exit_code(tmp_path):
    p, rec = mk(tmp_path)
    assert S.auto_export_enqueue(p, rec)
    assert S.export_gate_rc(rec, p, 0) == 0 and json.loads(p.read_text())["verdict"] == "SIGNED"


@pytest.mark.parametrize("where", ["odb", "v"])
def test_notreal_in_the_odb_or_the_netlist_is_never_spooled(tmp_path, where):
    p, rec = mk(tmp_path, **({"odb": b"x" + NAME + b"y"} if where == "odb" else {"v": b"  " + NAME + b" st_s0 (.clk(t));\n"}))
    assert S.auto_export_enqueue(p, rec) is None and not (tmp_path / "spool").exists()


@pytest.mark.parametrize("die", [None, "s81", "s81_head", "qwen_compute", "hbm"])
def test_exit_code_and_record_for_every_die(tmp_path, monkeypatch, die):
    if die:
        monkeypatch.setenv("OT_EXPORT_DIE", die)
    p, rec = mk(tmp_path, odb=NAME)
    assert S.export_gate_rc(rec, p, 0) == S.NOTREAL_RC == 7
    got = json.loads(p.read_text())
    assert got["verdict"] == "NOT SIGNED" and got["notreal_masters"] == [NAME.decode()] and any(r.startswith("notreal_master:") for r in got["reasons"])


def test_a_record_that_already_failed_still_says_notreal(tmp_path):
    p, rec = mk(tmp_path, odb=NAME)
    assert S.export_gate_rc(rec, p, 1) == S.NOTREAL_RC


def test_scanner_is_the_same_rule_as_export_gate_across_chunk_edges(tmp_path):
    d = tmp_path / "kit"; d.mkdir()
    (d / "6_final.odb").write_bytes(b"a" * ((4 << 20) - 10) + NAME + b"_2" + b"b" * 20)
    rec = dict(inputs=dict(odb=str(d / "6_final.odb")))
    assert S.notreal_masters(rec) == EG.notreal_scan_file(d / "6_final.odb") == [NAME.decode() + "_2" + "b" * 20]


def test_missing_database_is_fail_closed_and_a_record_without_one_has_nothing_to_scan(tmp_path):
    r = S.notreal_masters(dict(inputs=dict(odb=str(tmp_path / "nope.odb"))))
    assert len(r) == 1 and r[0].startswith("UNSCANNED: database ") and "nope.odb" in r[0]
    assert S.notreal_masters({}) == [] and S.notreal_masters(dict(inputs={})) == []


def test_missing_database_blocks_the_record_and_the_spool(tmp_path):
    p, rec = mk(tmp_path)
    Path(rec["inputs"]["odb"]).unlink()
    assert S.auto_export_enqueue(p, rec) is None and not (tmp_path / "spool").exists()
    assert S.export_gate_rc(rec, p, 0) == S.NOTREAL_RC
    got = json.loads(p.read_text())
    assert got["verdict"] == "NOT SIGNED" and got["notreal_masters"][0].startswith("UNSCANNED: database")


@pytest.mark.parametrize("magic,suffix", [(b"\x1f\x8b\x08\x00", ""), (b"\x28\xb5\x2f\xfd", ""), (b"\xfd7zXZ\x00", ""), (b"BZh9", ""), (b"PK\x03\x04", "")])
@pytest.mark.parametrize("which", ["odb", "v"])
def test_compressed_files_are_refused_not_skipped(tmp_path, magic, suffix, which):
    d = tmp_path / "kit"; d.mkdir()
    (d / "6_final.odb").write_bytes(magic + b"x" * 40 if which == "odb" else b"clean")
    (d / "6_final.v").write_bytes(b"module m; endmodule\n" if which == "odb" else magic + b"x" * 40)
    rec = dict(inputs=dict(odb=str(d / "6_final.odb")))
    r = S.notreal_masters(rec)
    assert len(r) == 1 and r[0].startswith("UNSCANNED: ") and "compressed" in r[0]


def test_a_gzipped_netlist_beside_a_clean_database_blocks_the_export_rc(tmp_path):
    p, rec = mk(tmp_path, v=b"\x1f\x8b\x08\x00" + b"z" * 30)
    assert S.export_gate_rc(rec, p, 0) == S.NOTREAL_RC


@pytest.mark.parametrize("twin", ["6_final.odb.gz", "6_final.v.zst", "6_final.def.xz"])
def test_a_compressed_twin_beside_the_plain_name_is_refused(tmp_path, twin):
    p, rec = mk(tmp_path)
    (Path(rec["inputs"]["odb"]).parent / twin).write_bytes(b"\x1f\x8b\x08\x00zz")
    r = S.notreal_masters(rec)
    assert len(r) == 1 and r[0] == "UNSCANNED: %s is compressed" % twin
