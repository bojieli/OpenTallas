"""C-COMPOSE-DROP-FORM-SCHEMA (QC-R3-TT 11-29): the drop list row_gate seals into a plan (compose_drop_guard.seal) is a schema key,
so PRE SCHEMA-UNKNOWN-KEY never stops a gate whose rows declare a drop."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compose_drop_guard as CDG  # noqa: E402
import schema  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def _unknown(errs):
    return [e for e in errs if "unknown key" in e]


def test_sealed_key_is_declared():
    assert CDG.SEALED_KEY in schema.SCHEMA["properties"]


def test_sealed_plan_validates():
    prev = copy.deepcopy(EX)
    new = copy.deepcopy(EX)
    gone = new["ports"].pop()
    CDG.seal(prev, new, CDG.load_drop_list_lines(["DROP ports[[]id=%s]" % gone["id"], "DROP ports[[]id=%s].*" % gone["id"]]))
    assert new.get(CDG.SEALED_KEY), "seal wrote no drop list"
    assert _unknown(schema.validate(new)) == []


def test_drop_list_lines_only():
    p = copy.deepcopy(EX)
    p[CDG.SEALED_KEY] = ["not a drop line"]
    assert schema.validate(p) != []
    p[CDG.SEALED_KEY] = ["DROP ports[[]id=x]  # intended"]
    assert schema.validate(p) == schema.validate(EX)
