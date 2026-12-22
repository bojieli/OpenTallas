"""NOTREAL-GATE 12-22: a database that holds an OT_NOTREAL_* master is never exported.  Real path: the host PROBE script (hash mode) reads the files' own
bytes, the hub's export_one calls notreal_refuse before anything is exported, the refusal lands in the ledger and in lanes/NOTREAL-MASTER.tsv."""
import hashlib, json, os, subprocess, sys
from pathlib import Path
import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import auto_export as AE  # noqa: E402
import export_gate as EG  # noqa: E402

NAME = b"OT_NOTREAL_START_STAGE_CLK_ANCHOR"


def probe_hash(tmp_path, paths):
    probe = tmp_path / "probe.py"
    probe.write_text(AE.PROBE)
    r = subprocess.run([sys.executable, "-I", str(probe), "hash", json.dumps(dict(paths=[str(p) for p in paths]))],
                       capture_output=True, text=True, cwd=str(tmp_path), env=dict(os.environ, HOME=str(tmp_path)))
    assert r.returncode == 0, r.stderr[-400:]
    return json.loads(r.stdout.splitlines()[-1])


def unit(d, files=("6_final.odb", "6_final.v")):
    return dict(host="h1", odb=str(Path(d) / "6_final.odb"), signoff="/x/signoff.json", files=[(str(d), f) for f in files], display=[])


def mk(tmp_path, odb=b"clean", v=b"module m; endmodule\n"):
    d = tmp_path / "kit"; d.mkdir(exist_ok=True)
    (d / "6_final.odb").write_bytes(odb); (d / "6_final.v").write_bytes(v)
    return d


def test_probe_hash_returns_sha_size_and_the_notreal_names_of_the_real_bytes(tmp_path):
    d = mk(tmp_path, odb=b"a" * ((4 << 20) - 10) + NAME + b"_2" + b"c" * 9 + b" st_s0 " + b"b" * 100)   # the name straddles the 4 MiB read edge
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    o, v = hs[str(d / "6_final.odb")], hs[str(d / "6_final.v")]
    assert o[0] == hashlib.sha256((d / "6_final.odb").read_bytes()).hexdigest() and o[1] == (d / "6_final.odb").stat().st_size
    assert o[2] == [NAME.decode() + "_2" + "c" * 9], o
    assert v[2] == []
    assert o[2] == EG.notreal_scan_file(d / "6_final.odb")               # the probe and the hub-side scanner are one rule


def test_notreal_in_the_netlist_only_is_found_too(tmp_path):
    d = mk(tmp_path, v=b"module m;\n  " + NAME + b" st_s0 (.clk(t));\nendmodule\n")
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    assert AE.notreal_err(unit(d), hs).startswith("NOTREAL-MASTER OT_NOTREAL_START_STAGE_CLK_ANCHOR")


def test_clean_database_passes_and_is_not_refused(tmp_path):
    d = mk(tmp_path)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    L = dict(units={})
    assert AE.notreal_err(unit(d), hs) is None
    assert AE.notreal_refuse(L, unit(d), hs, tsv=str(tmp_path / "n.tsv")) is False and L["units"] == {} and not (tmp_path / "n.tsv").exists()


def test_refusal_goes_into_the_ledger_and_the_tally_file(tmp_path):
    d = mk(tmp_path, odb=b"x" + NAME + b"y")
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    L = dict(units={}); tsv = tmp_path / "lanes" / "N.tsv"
    assert AE.notreal_refuse(L, unit(d), hs, tsv=str(tsv)) is True
    k = "h1:" + str(d / "6_final.odb")
    assert L["units"][k]["state"] == "err" and L["units"][k]["tries"] >= 3 and "NOTREAL-MASTER" in L["units"][k]["err"]
    row = tsv.read_text().split("\t")
    assert row[1:4] == ["h1", str(d / "6_final.odb"), hs[str(d / "6_final.odb")][0]]
    # --list-only drains write nothing
    L2 = dict(units={}); t2 = tmp_path / "l2.tsv"
    assert AE.notreal_refuse(L2, unit(d), hs, list_only=True, tsv=str(t2)) is True and L2["units"] == {} and not t2.exists()


def test_a_file_that_was_not_scanned_fails_closed(tmp_path):
    d = mk(tmp_path)
    hs = {str(d / "6_final.odb"): ["a" * 64, 5], str(d / "6_final.v"): ["b" * 64, 5, []]}     # an old two-value answer
    assert AE.notreal_err(unit(d), hs).startswith("NOTREAL-NOT-SCANNED")


def test_every_die_every_tier_counted_or_not_no_exemption(tmp_path):
    d = mk(tmp_path, odb=NAME)
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v"])
    for extra in (dict(), dict(counted=True), dict(tier="ROUTED"), dict(die="s81"), dict(die="qwen_compute", counted=True)):
        assert AE.notreal_err(dict(unit(d), **extra), hs), extra


def test_export_one_calls_the_gate_before_anything_is_exported():
    src = Path(AE.__file__).read_text()
    body = src[src.index("    def export_one(u):"):]
    i = body.index("notreal_refuse(L, u, hs")
    for later in ("shas = {f: hs[", "signed_drc_gate(u, osha", "codex_lift_export_err(u, osha", "copy_bulk(", "append_index"):
        j = body.find(later)
        assert j == -1 or i < j, later
    assert body[i - 200:i].count("hs = probe(") == 1 or "hs = probe(" in body[:i]


def test_a_non_list_scan_value_fails_closed(tmp_path):
    d = mk(tmp_path)
    for bad in (None, "OT_NOTREAL_X", 0):
        hs = {str(d / "6_final.odb"): ["a" * 64, 5, bad], str(d / "6_final.v"): ["b" * 64, 5, []]}
        assert AE.notreal_err(unit(d), hs).startswith("NOTREAL-NOT-SCANNED"), bad


def test_display_files_are_scanned_too(tmp_path):
    d = mk(tmp_path)
    (d / "view.def").write_bytes(b"COMPONENTS " + NAME + b"\n")
    u = unit(d); u["display"] = [(str(d), "view.def")]
    hs = probe_hash(tmp_path, [d / "6_final.odb", d / "6_final.v", d / "view.def"])
    assert AE.notreal_err(u, hs).startswith("NOTREAL-MASTER")


# ---- the real drain (AE.drain -> export_one), host answers faked at the probe boundary ---------------------------------------------------------
import argparse
import test_auto_export_supersede_record_1205 as SR


def real_drain(tmp_path, monkeypatch, L, rows, cands, odb_names, list_only=False):
    monkeypatch.setattr(AE, 'STATE', str(tmp_path))
    monkeypatch.setattr(AE, 'NOTREAL_TSV', str(tmp_path / 'lanes' / 'NOTREAL-MASTER.tsv'))
    for f in ('write_guard_exported', 'save_ledger', 'finish', 'kick_view_packs'):
        monkeypatch.setattr(AE, f, lambda *a, **k: None)
    monkeypatch.setattr(AE, 'load_ledger', lambda: L)
    monkeypatch.setattr(AE, 'agi_index', lambda: rows)
    monkeypatch.setattr(AE, 'infer', lambda u, rows: ('s81', 'wing', 't', 'INDEX element'))
    monkeypatch.setattr(AE, 'collect_counted', lambda L, hosts, **k: [])
    monkeypatch.setattr(AE, 'release_held', lambda L, **k: False)
    monkeypatch.setattr(AE, 'probe', lambda h, mode, arg, timeout=0: [{p: ((SR.OSHA if p.endswith('6_final.odb') else 'sha-' + p), 10, odb_names if p.endswith('6_final.odb') else [])
                                                                         for p in arg['paths']}] if mode == 'hash' else [])
    out = []
    monkeypatch.setattr(AE, 'export_agi_meta', lambda u: out.append(dict(u)) and None)
    monkeypatch.setattr(AE, 'collect', lambda hosts, scan, spool=True: [dict(c) for c in cands] if spool else [])
    assert AE.drain(argparse.Namespace(hosts='h1', evidence=False, scan=False, list_only=list_only, budget_s=60)) == 0
    return out


def test_drain_exports_a_clean_unit_and_refuses_the_same_unit_with_a_notreal_master(tmp_path, monkeypatch):
    L, rows = SR.ledger(), [SR.irow()]
    out = real_drain(tmp_path, monkeypatch, L, rows, [SR.cand()], [])
    assert len(out) == 1                                                        # control: the harness exports
    L, rows = SR.ledger(), [SR.irow()]
    out = real_drain(tmp_path, monkeypatch, L, rows, [SR.cand()], ["OT_NOTREAL_START_STAGE_CLK_ANCHOR"])
    assert out == []                                                            # nothing exported
    errs = [v for v in L["units"].values() if v.get("state") == "err" and "NOTREAL-MASTER" in str(v.get("err"))]
    assert len(errs) == 1 and errs[0]["tries"] >= 3
    assert "OT_NOTREAL_START_STAGE_CLK_ANCHOR" in (tmp_path / "lanes" / "NOTREAL-MASTER.tsv").read_text()


def test_drain_list_only_refuses_without_writing(tmp_path, monkeypatch):
    L, rows = SR.ledger(), [SR.irow()]
    before = json.dumps(L['units'], sort_keys=True)
    assert real_drain(tmp_path, monkeypatch, L, rows, [SR.cand()], ["OT_NOTREAL_X"], list_only=True) == []
    assert json.dumps(L['units'], sort_keys=True) == before and not (tmp_path / "lanes").exists()
