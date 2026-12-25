"""TOOL-REGDUP Y1: keep_duplicate_modules is read by gen_phys at plan level and per type; schema must accept both
(KV-SYSC Row G 11-29 failed G0 with "unknown key 'keep_duplicate_modules'" at both places)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402


def _errs(val, spec, path="$.k"):
    errs = []
    S._check(val, spec, path, errs)
    return errs


def test_plan_level_key_declared():
    spec = S.SCHEMA["properties"]["keep_duplicate_modules"]
    assert _errs(["qkd_rlyi_258s"], spec) == []
    assert _errs(["bad name"], spec) != []
    assert _errs("qkd_rlyi_258s", spec) != []


def test_type_level_key_declared():
    spec = S.SCHEMA["properties"]["partition_types"]["additionalProperties"]["properties"]["keep_duplicate_modules"]
    assert _errs(["qkd_rlyi_258s", "m2"], spec) == []
