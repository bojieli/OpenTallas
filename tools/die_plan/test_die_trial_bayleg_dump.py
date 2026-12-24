"""bay_legalize: OT_BAYLEG_STATE writes the legaliser's inputs (replayable), a LegalError lists every failed cell with its reason on stderr and
(OT_BAYLEG_DUMP) in a json, a dump error never kills the kit, and without the variables nothing is written or printed."""
import json
import pickle
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT  # noqa: E402
import clock_bay_legal  # noqa: E402

STATE = lambda: dict(place=[("c0", 1.0, 2.0)], parent_of={"c0": None}, pins={"c0": [(1.0, 2.0)]}, reach_um=300.0, reuse_um=0.0, row_sites=False,  # noqa: E731
                     has_site=True, die_cells=[], bay_columns_types=["t"], cell_secs=None)


def test_state_is_written_complete_replayable_and_numbered(tmp_path, capsys):
    base = str(tmp_path / "st")
    a = DT.bayleg_dump_state(base, STATE)
    b = DT.bayleg_dump_state(base, STATE)
    assert a == base + ".1" and b == base + ".2"
    assert pickle.load(open(a, "rb")) == STATE()
    assert not list(tmp_path.glob("*.part"))                                   # the rename left no partial file
    assert "state written" in capsys.readouterr().err


def test_a_dump_error_is_swallowed_and_reported(tmp_path, capsys):
    def boom(): raise RuntimeError("state not picklable")
    assert DT.bayleg_dump_state(str(tmp_path / "st"), boom) is None
    assert "state dump failed" in capsys.readouterr().err
    assert DT.bayleg_dump_state(str(tmp_path / "nodir" / "st"), STATE) is None     # an unwritable path too
    assert not list(tmp_path.glob("st.*"))
    assert DT.bayleg_dump_state(str(tmp_path / "st"), lambda: dict(x=lambda: 0)) is None   # an unpicklable state
    assert not [p for p in tmp_path.glob("st.*") if not p.name.endswith(".part")]       # nothing complete was published


def _err():
    e = clock_bay_legal.LegalError("OT_CLOCK_BAY_LEGAL: 2 clock cells without a legal site")
    e.failed = [dict(cell="c1", type="t", at=[1, 2], reason="occupied_or_pruned", nearest_legal_bay_um=412.5),
                dict(cell="c2", type="t", at=[3, 4], reason="reach", edges=[dict(len=310.0, limit=300.0, excess=10.0)])]
    return e


def test_failure_lists_every_cell_with_its_reason_and_writes_the_json(tmp_path, capsys):
    out = tmp_path / "d.json"
    DT.bayleg_report_failure(_err(), str(out))
    err = capsys.readouterr().err
    assert err.count("[baylegal] FAILED ") == 2 and "occupied_or_pruned" in err and '"reason": "reach"' in err
    d = json.loads(out.read_text())
    assert [x["reason"] for x in d["failed"]] == ["occupied_or_pruned", "reach"] and "OT_CLOCK_BAY_LEGAL" in d["msg"]


def test_failure_report_never_raises(tmp_path, capsys):
    DT.bayleg_report_failure(_err(), str(tmp_path / "nodir" / "d.json"))            # unwritable dump path
    assert "failure report failed" in capsys.readouterr().err
    DT.bayleg_report_failure(ValueError("no failed attribute"), None)               # an error without .failed
    assert "0 failed cells" in capsys.readouterr().err


def test_bay_legalize_hooks_sit_around_the_legaliser_and_the_error_is_reraised():
    import ast, inspect, textwrap
    fn = ast.parse(textwrap.dedent(inspect.getsource(DT.bay_legalize))).body[0]
    body = fn.body
    tries = [n for n in body if isinstance(n, ast.Try)]
    assert len(tries) == 1
    t = tries[0]
    assert any(isinstance(c, ast.Call) and getattr(c.func, "attr", "") == "legalize" for c in ast.walk(ast.Module(body=t.body, type_ignores=[])))
    h = t.handlers[0]
    assert ast.unparse(h.type) == "clock_bay_legal.LegalError" and isinstance(h.body[-1], ast.Raise) and h.body[-1].exc is None      # bare re-raise
    assert any(getattr(c.func, "id", "") == "bayleg_report_failure" for c in ast.walk(ast.Module(body=h.body, type_ignores=[])) if isinstance(c, ast.Call))
    ifs = [n for n in body[:body.index(t)] if isinstance(n, ast.If) and "OT_BAYLEG_STATE" in ast.unparse(n.test)]
    assert len(ifs) == 1 and "bayleg_dump_state" in ast.unparse(ifs[0])                                  # state only when the variable is set
    assert not any(isinstance(n, ast.Call) and getattr(n.func, "id", "") in ("bayleg_dump_state", "bayleg_report_failure")
                   for n in ast.walk(ast.Module(body=[x for x in body if x is not t and x is not ifs[0]], type_ignores=[])))   # and nowhere else
