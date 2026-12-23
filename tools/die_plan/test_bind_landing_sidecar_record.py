"""12-23: the clock-landing sidecar a bind / gen run consumed is recorded (path, sha256) in the landing manifest and
STRAP-AGREE stops on another sidecar.  bind.py line: the real assignment is ast-extracted from _bind_through_landings
and run against a fake B (a full bind is not needed); gen.py / gen_rtl.py: the record reaches gen_clock_landings.json's
Landings object; consumer: strap_sidecar_agree stops on the manifest key.  Chain, not one run: no tiny valid die plan exists
for a full gen run in the tests."""
import ast
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind  # noqa: E402
import gen  # noqa: E402
import gen_rtl  # noqa: E402
import strap_sidecar_agree as G  # noqa: E402


def test_bind_sets_the_sidecar_record_from_the_bytes_it_parsed(tmp_path):
    (tmp_path / "sub").mkdir()
    f = tmp_path / "sub" / "side.json"
    f.write_bytes(b'{"a": 1}\n')
    fn = next(n for n in ast.walk(ast.parse(Path(bind.__file__).read_text()))
              if isinstance(n, ast.FunctionDef) and n.name == "_bind_through_landings")
    stmts = [n for n in ast.walk(fn) if isinstance(n, ast.Assign) and ast.unparse(n.targets[0]) == "B.clock_landings.sidecar"]
    assert len(stmts) == 1
    B = SimpleNamespace(ab={"clock_landing_table": "sub/side.json"}, clock_landings=SimpleNamespace())
    exec(compile(ast.fix_missing_locations(ast.Module(body=stmts, type_ignores=[])), "bind", "exec"),
         {"B": B, "hashlib": hashlib, "landing_bytes": f.read_bytes()})
    assert B.clock_landings.sidecar == {"path": "sub/side.json", "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}


def test_gen_rtl_cli_passes_the_sidecar_record_to_write_rtl(tmp_path, monkeypatch):
    side = tmp_path / "side.json"
    side.write_text("{}")
    seen = {}
    monkeypatch.setattr(gen.S, "load", lambda p: {})
    monkeypatch.setattr(gen_rtl, "write_rtl", lambda *a, **k: seen.update(k) or [])
    gen.main(["rtl", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o"), "--clock-landing", str(side)])
    assert seen["landing_sidecar"] == {"path": str(side), "sha256": hashlib.sha256(side.read_bytes()).hexdigest()}
    seen.clear()
    gen.main(["rtl", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o")])
    assert seen["landing_sidecar"] is None


def test_write_rtl_puts_the_record_on_the_landings_object_that_writes_the_manifest(tmp_path, monkeypatch):
    import clock_landings as CL
    got = []

    class Stub:
        def __init__(self, *a, **k):
            got.append(self)
    monkeypatch.setattr(CL, "Landings", Stub)
    monkeypatch.setattr(gen_rtl.S, "validate", lambda raw: [])
    monkeypatch.setattr(gen_rtl.S, "Plan", lambda raw, path: SimpleNamespace(name="p"))
    monkeypatch.setattr(gen_rtl, "bus_epochs", lambda P: {})
    raw = {"clock": {"landing_network": {"root_observer": "o"}}}
    with pytest.raises(Exception):      # the observer check right after the construction ends the run: the object is what we want
        gen_rtl.write_rtl(raw, tmp_path / "o", landing={"collector": {"observer": "x"}}, landing_sidecar={"path": "p", "sha256": "ab"})
    assert len(got) == 1 and got[0].sidecar == {"path": "p", "sha256": "ab"}
    got.clear()
    with pytest.raises(Exception):
        gen_rtl.write_rtl(raw, tmp_path / "o2", landing={"collector": {"observer": "x"}})
    assert len(got) == 1 and not hasattr(got[0], "sidecar")


def test_consumer_stops_on_the_key_the_gen_manifest_carries(monkeypatch):
    import count_align_bind as B
    monkeypatch.setattr(B, "strap_ties", lambda ca, plan: {"instances": {"a": {"values": {"k": 1}}}})
    top = {"count_straps": {"instances": {"a": {"values": {"k": 1}}}}, "clock_landing_sidecar": {"path": "p", "sha256": "aa"}}
    side, plan = {"count_aligned": {"ports": {}}}, {"clock": {"landing_network": {}}}
    assert G.check(side, plan, top, "aa")["sidecar_record"] == "MATCH"
    assert G.check(side, plan, top, "bb")["sidecar_record"] == "MISMATCH"


def test_gen_phys_cli_passes_the_sidecar_record_to_write_phys(tmp_path, monkeypatch):
    import gen_phys
    side = tmp_path / "side.json"
    side.write_text("{}")
    seen = {}
    monkeypatch.setattr(gen.S, "load", lambda p: {})
    monkeypatch.setattr(gen_phys, "write_phys", lambda *a, **k: seen.update(k) or [])
    gen.main(["phys", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o"), "--clock-landing", str(side)])
    assert seen["landing_sidecar"] == {"path": str(side), "sha256": hashlib.sha256(side.read_bytes()).hexdigest()}
    seen.clear()
    gen.main(["phys", str(tmp_path / "plan.json"), "--out", str(tmp_path / "o")])
    assert seen["landing_sidecar"] is None


def test_write_phys_hands_the_sidecar_record_to_write_rtl():       # ast: the call is inside a long function that needs a full die plan
    import gen_phys
    tree = ast.parse(Path(gen_phys.__file__).read_text())
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "write_phys")
    calls = [n for n in ast.walk(fn) if isinstance(n, ast.Call) and ast.unparse(n.func) == "gen_rtl.write_rtl"]
    assert len(calls) == 1
    kw = {k.arg: ast.unparse(k.value) for k in calls[0].keywords}
    assert kw.get("landing_sidecar") == "landing_sidecar"
