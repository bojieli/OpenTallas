"""the kit records the --die-cells file (START stages) it was built with, read ONCE: a copy in the kit and its sha in kit.json
(count_align_plan --start-solved-kit); without --die-cells kit.json says {"status": "NONE"}.  Tests run the REAL write_kit body: every other
module-level helper it calls is stubbed (heavy physical steps), the record step, json, hashlib and Path are the real ones."""
import hashlib
import json
import sys
import types
from pathlib import Path
from unittest import mock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import die_trial as DT
import die_owned

STAGES = {"stages": [{"id": "s0", "flop_rects_um": [[0, 0, 1, 1]]}]}
REAL = ("record_die_cells_file", "hashlib", "Path", "bay_count_policy", "_kit_stage")


def _unpacked_helpers():
    import ast, inspect, textwrap
    out = {}
    for n in ast.walk(ast.parse(textwrap.dedent(inspect.getsource(DT.write_kit)))):
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Name):
            for t in n.targets:
                if isinstance(t, ast.Tuple):
                    out[n.value.func.id] = len(t.elts)
    return out


class _Any:
    """tolerant stub of a heavy helper: any call or attribute is another stub; falsy, empty, compares and computes as 0"""
    def __init__(self, name="stub"): self._n = name
    def __call__(self, *a, **k): return _Any(self._n + "()")
    def __getattr__(self, k):
        if k.startswith("__"): raise AttributeError(k)
        if k in ("items", "keys", "splitlines") or (k == "values" and self._n.endswith(".parts")): return lambda: []
        return _Any(self._n + "." + k)
    def __bool__(self): return False
    def __iter__(self): return iter((_Any(self._n + "[0]"),))
    def __len__(self): return 0
    def __getitem__(self, k): return _Any(self._n + "[]")
    def __contains__(self, k): return False
    def __lt__(self, o): return False
    __gt__ = __le__ = __ge__ = __lt__
    def __round__(self, n=None): return 0
    def __float__(self): return 0.0
    def __int__(self): return 0
    def __index__(self): return 0
    def __format__(self, f): return "0"
    def __str__(self): return self._n
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def _arith(self, o): return _Any(self._n)
    __add__ = __radd__ = __sub__ = __rsub__ = __mul__ = __rmul__ = __truediv__ = __rtruediv__ = __neg__ = _arith
    __floordiv__ = __mod__ = __pow__ = _arith


class _P(type(Path())):
    def write_text(self, data, *a, **k): return super().write_text(str(data), *a, **k)    # stubbed generators hand back stubs


def _run_write_kit(out, rec, cells, **kw):
    g = dict(vars(DT))
    for k, v in list(g.items()):
        if k.startswith("__") or k in REAL:
            continue
        if callable(v) or isinstance(v, types.ModuleType):
            g[k] = _Any(name=k)
    g["os"] = mock.MagicMock()
    g["KIT_PREFLIGHT"] = False
    g["Path"] = _P
    g["json"] = types.SimpleNamespace(**{k: getattr(json, k) for k in ("loads", "load", "JSONDecodeError")},
                                      dumps=lambda o, **k: json.dumps(o, default=str, **k))   # meta also holds stub values
    g["DIE_CELLS_FILE"], g["DIE_CELLS"] = rec, cells
    g["bay_count_policy"] = lambda *a, **k: {}
    for k, n in _unpacked_helpers().items():       # a helper whose result write_kit unpacks returns that many stubs
        g[k] = (lambda n, k: lambda *a, **kw: tuple(_Any(name=f"{k}[{i}]") for i in range(n)))(n, k)
    fn = types.FunctionType(DT.write_kit.__code__, g, "write_kit", DT.write_kit.__defaults__, DT.write_kit.__closure__)
    fn.__kwdefaults__ = DT.write_kit.__kwdefaults__
    g["route_netlist"].channel = {"bits": 0}
    plan = out.parent / "plan.json"; plan.write_text("{}")
    try:
        fn(str(plan), out, **kw)
    except SystemExit:
        raise
    return json.loads((out / "kit.json").read_text())


def _file(tmp_path, doc=STAGES, name="start_stages.json"):
    f = tmp_path / name
    f.write_text(json.dumps(doc))
    return f


def test_write_kit_records_the_copy_and_its_sha_and_an_absolute_source(tmp_path):
    f = _file(tmp_path)
    rec = die_owned.read_die_cells_file(f)
    kit = _run_write_kit(tmp_path / "kit", rec, die_owned.parse_die_cells(rec["data"]))
    r = kit["die_cells_file"]
    copy = (tmp_path / "kit" / r["name"]).read_bytes()
    assert r["name"] == "die_cells/start_stages.json" and copy == f.read_bytes()
    assert r["sha256"] == hashlib.sha256(copy).hexdigest() == hashlib.sha256(f.read_bytes()).hexdigest()
    assert Path(r["source"]).is_absolute() and r["source"] == str(f.resolve())


def test_a_file_replaced_after_it_was_read_is_recorded_as_the_bytes_that_were_used(tmp_path):
    f = _file(tmp_path)
    rec = die_owned.read_die_cells_file(f)
    cells = die_owned.parse_die_cells(rec["data"])
    v1 = f.read_bytes()
    _file(tmp_path, {"stages": [{"id": "other", "flop_rects_um": [[5, 5, 9, 9]]}]})      # replaced while the build ran
    r = _run_write_kit(tmp_path / "kit", rec, cells)["die_cells_file"]
    assert (tmp_path / "kit" / r["name"]).read_bytes() == v1 and r["sha256"] == hashlib.sha256(v1).hexdigest()
    assert r["sha256"] != hashlib.sha256(f.read_bytes()).hexdigest()


def test_the_cells_are_parsed_from_the_bytes_main_hashed():
    import ast, inspect
    src = inspect.getsource(DT.main)
    assert 'die_owned.parse_die_cells(_dcf["data"]' in src and "read_die_cells_file(a.die_cells)" in src
    assert "load_die_cells(a.die_cells)" not in src


def test_without_die_cells_kit_json_says_NONE(tmp_path):
    kit = _run_write_kit(tmp_path / "kit", None, [])
    assert kit["die_cells_file"] == {"status": "NONE"}


def test_die_cells_without_their_file_refuse_the_kit(tmp_path):
    with pytest.raises(SystemExit):
        _run_write_kit(tmp_path / "kit", None, [("a", 0, 0, 1, 1)])


def test_stale_files_of_an_earlier_build_are_removed_and_a_subdirectory_refuses(tmp_path):
    f = _file(tmp_path)
    rec = die_owned.read_die_cells_file(f)
    stale = tmp_path / "kit" / "die_cells"; stale.mkdir(parents=True)
    (stale / "old.json").write_text("{}")
    _run_write_kit(tmp_path / "kit", rec, [])
    assert sorted(x.name for x in stale.iterdir()) == ["start_stages.json"]
    (stale / "sub").mkdir(); (stale / "keep.json").write_text("{}")
    with pytest.raises(SystemExit):
        _run_write_kit(tmp_path / "kit", rec, [])
    assert (stale / "sub").is_dir() and (stale / "keep.json").exists()      # refused, nothing removed


def test_main_sets_and_resets_the_die_cells_file():
    import inspect
    src = inspect.getsource(DT.main)
    assert 'globals()["DIE_CELLS_FILE"] = _dcf' in src and 'globals()["DIE_CELLS_FILE"] = None' in src
    assert src.index('globals()["DIE_CELLS_FILE"] = None') > src.index("finally")


def test_a_relative_die_cells_path_is_recorded_absolute(tmp_path, monkeypatch):
    _file(tmp_path)
    monkeypatch.chdir(tmp_path)
    rec = die_owned.read_die_cells_file("start_stages.json")
    assert Path(rec["path"]).is_absolute() and rec["path"] == str((tmp_path / "start_stages.json").resolve())
    r = _run_write_kit(tmp_path / "kit", rec, [])["die_cells_file"]
    assert r["source"] == rec["path"] and Path(r["source"]).is_absolute()
