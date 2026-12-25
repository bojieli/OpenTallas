"""P-STREET-NUMPY-JSON (PROP-LEG405): street_rule outputs serialise numpy scalars through one default; Python data keeps its exact bytes;
other objects still raise"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
np = pytest.importorskip("numpy")
import street_rule as SR  # noqa: E402
import street_rule_st2 as SR2  # noqa: E402


@pytest.mark.parametrize("mod", [SR, SR2])
def test_numpy_scalars_serialise(mod):
    rec = {"rows": [{"residual": [{"dense": np.bool_(True), "pins": np.int64(7), "gap": np.float32(0.5)}]}]}
    out = json.loads(json.dumps(rec, indent=1, default=mod._jdefault))
    assert out["rows"][0]["residual"][0] == {"dense": True, "pins": 7, "gap": 0.5}


@pytest.mark.parametrize("mod", [SR, SR2])
def test_python_bytes_unchanged_and_others_raise(mod):
    rec = {"a": [1, 2.5, True, None, "x"]}
    assert json.dumps(rec, separators=(",", ":"), default=mod._jdefault) == json.dumps(rec, separators=(",", ":"))
    with pytest.raises(TypeError):
        json.dumps({"s": {1, 2}}, default=mod._jdefault)
    with pytest.raises(TypeError):
        json.dumps({"arr": np.array([1, 2])}, default=mod._jdefault)


def test_every_output_dump_uses_the_default():
    src = Path(SR.__file__).read_text()
    for needle in ("Path(a.event).write_text(json.dumps(rec, indent=1, default=_jdefault)",
                   "Path(a.out).write_text(json.dumps(rec, indent=1, default=_jdefault)",
                   'json.dumps(nj, separators=(",", ":"), default=_jdefault)'):
        assert needle in src
    assert src.count("json.dumps(Q, indent=1, default=_jdefault)") == 2
