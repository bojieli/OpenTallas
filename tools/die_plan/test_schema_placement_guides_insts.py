"""S81-SERDES 12-01: placement_guides items take exactly one of inst (hierarchy glob) / insts (exact flat-bus names)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402


def _errs(item):
    import jsonschema
    sch = S._PT["placement_guides"]
    return list(jsonschema.Draft7Validator(sch).iter_errors([item]))


BOX = {"bbox_um": [0.0, 0.0, 10.0, 10.0], "kind": "soft_region"}


def test_inst_and_insts_forms_accepted():
    assert not _errs(dict(BOX, inst="u_core.u_enc"))
    assert not _errs(dict(BOX, insts=["u_core.u_dec.u_syn.x0\\[412\\]$_DFF_P_"], note="n"))


def test_exactly_one_selector_and_nonempty_insts():
    assert _errs(dict(BOX))
    assert _errs(dict(BOX, inst="a", insts=["b"]))
    assert _errs(dict(BOX, insts=[]))
    assert _errs(dict(BOX, insts=[""]))
    assert _errs(dict(BOX, inst="a", bogus=1))
