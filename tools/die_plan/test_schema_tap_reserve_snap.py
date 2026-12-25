"""TAP-RESERVE-SNAP: clock.tap_reserve_snap (read by gen_phys / landing_contract since #796/#820/#822) must be a declared plan key:
a plan that carries it failed G0 with "unknown key 'tap_reserve_snap'" (KV-HGI-WIDE whole-die gate 12-23)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402


def _spec():
    return S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reserve_snap"]


def _errs(val):
    errs = []
    S._check(val, _spec(), "$.clock.tap_reserve_snap", errs)
    return errs


def test_boolean_accepted_other_types_refused():
    assert _errs(True) == [] and _errs(False) == []
    assert _errs("yes") != [] and _errs(1) != [] and _errs(None) != []


def test_clock_object_with_the_key_has_no_unknown_key_error():
    clock = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]
    errs = []
    S._check({"tap_reserve_snap": True}, clock, "$.partition_types.t.clock", errs)
    assert not any("unknown key" in str(e) for e in errs), errs


def test_disk_schema_copy_agrees():
    disk = json.loads((Path(__file__).resolve().parent / "die_plan.schema.json").read_text())
    d = disk["properties"]["partition_types"]["additionalProperties"]["properties"]["clock"]["properties"]["tap_reserve_snap"]
    assert d == {"type": "boolean"}
