"""STAGE-PRESENT: a host that holds --dir but not the --stage runner beside it is not placed on; paths under --dir or held nowhere are ignored."""
import importlib.machinery
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
loader = importlib.machinery.SourceFileLoader("ot_run_sp", str(HERE / "ot-run"))
OR = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
loader.exec_module(OR)

K = "/srv/x/gen/kit"
R = "/srv/x/gen/run_kit.sh"


def probe(held):
    return lambda h, paths: {p: p in held.get(h, ()) for p in paths}


def test_host_without_the_runner_is_dropped():
    notes = {}
    rows = OR.drop_missing_stage({"a": 1, "b": 2}, K, [K, R], notes, probe=probe({"a": {R}}))
    assert rows == {"a": 1} and notes["b"] == "no stage path " + R


def test_paths_inside_dir_or_nowhere_do_not_drop():
    assert OR.drop_missing_stage({"a": 1}, K, [K, K + "/x"], {}, probe=probe({})) == {"a": 1}
    assert OR.drop_missing_stage({"a": 1, "b": 2}, K, [K, R], {}, probe=probe({})) == {"a": 1, "b": 2}
