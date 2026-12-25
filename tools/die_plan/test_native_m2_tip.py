"""Reduced dsdv_gunit_l4 stacked via, private source bd39039f564b."""
from pathlib import Path
import random
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import native_m4_tip as m


SITE = dict(sha="bd39039f564b000d70203de1930effd85038192ff724658ec06391d29661b03a",
            layer="M2", net="_033936_", marker=[141669, 33138, 141678, 33156],
            x=141669, y=33129, old=[-23, -9, 0, 9], new=[-23, -9, 33, 9])
TRUTH = dict(odb_sha256=SITE["sha"], real_candidates=1)
OPS = [("path", "M1", "ROUTED", None), ("pt", 141669, 33129), ("via", "VIA12", True),
       ("path", "M2", "ROUTED", None), ("pt", 141669, 33129), ("via", "VIA23", True),
       ("path", "M2", "ROUTED", None), ("pt", 141669, 33165), ("via", "VIA23", True),
       ("path", "M2", "ROUTED", None), ("pt", 141669, 33129), ("rect", -23, -9, 0, 9)]


@pytest.fixture
def marker():
    near = [dict(kind=kind, owner=SITE["net"], box=[x, y, u, v]) for kind, x, y, u, v in (
        ("via", 141583, 33156, 141611, 33174),
        ("wire", 141588, 33156, 141678, 33174),
        ("rect", 141646, 33120, 141669, 33138),
        ("via", 141655, 33120, 141683, 33138),
        ("via", 141655, 33120, 141683, 33138),
        ("via", 141655, 33156, 141683, 33174),
    )]
    return dict(rule="Lef58EolKeepOut", layer="M2", box=SITE["marker"][:],
                srcs=["net:_033936_"], near=near)


def test_reviewed_m2(marker):
    key = m.validate_m2(SITE, TRUTH, [marker])
    rng = random.Random(23)
    for _ in range(100):
        rng.shuffle(marker["near"])
        assert m.validate_m2(SITE, TRUTH, [marker]) == key
    assert m.edit(OPS, SITE) == OPS[:-1] + [("rect", -23, -9, 33, 9)]


@pytest.mark.parametrize("wrong", [dict(layer="M4"), dict(sha="old"), dict(other="second"),
                                   dict(x=141669.0), dict(y=33130), dict(new=[-23, -9, 34, 9]),
                                   dict(old=[-24, -9, 0, 9]), dict(marker=[1, 2, 3, 4])])
def test_wrong_site(marker, wrong):
    with pytest.raises(ValueError):
        m.validate_m2(SITE | wrong, TRUTH, [marker])


@pytest.mark.parametrize("index", [1, 2, 3, 5])
def test_multiplicity(marker, index):
    row = marker["near"].pop(index)
    with pytest.raises(ValueError):
        m.validate_m2(SITE, TRUTH, [marker])
    marker["near"].extend([row, row])
    with pytest.raises(ValueError):
        m.validate_m2(SITE, TRUTH, [marker])


@pytest.mark.parametrize("owner,box", [("VSS", [141705, 33147, 141734, 33165]),
                                       ("other", [141730, 33120, 141748, 33138]),
                                       ("_033936_", [141690, 33120, 141709, 33138])])
def test_obstruction(marker, owner, box):
    marker["near"].append(dict(kind="wire", owner=owner, box=box))
    with pytest.raises(ValueError):
        m.validate_m2(SITE, TRUTH, [marker])


def test_single_target(marker):
    with pytest.raises(ValueError):
        m.validate_m2(SITE, TRUTH, [marker, marker])
    with pytest.raises(ValueError):
        m.validate_m2(SITE, TRUTH | dict(real_candidates=2), [marker])
    marker["srcs"].append("net:extra")
    with pytest.raises(ValueError):
        m.validate_m2(SITE, TRUTH, [marker])


@pytest.mark.parametrize("ops", [OPS[3:], OPS[:3] + OPS, OPS[:3] * 2 + OPS[6:],
                                 OPS[:5] + [("via", "VIA23", False)] + OPS[6:],
                                 OPS[:7] + [("pt", 141669, 33166)] + OPS[8:],
                                 OPS + OPS[-3:], OPS + [("pt", 141675, 33129)]])
def test_wrong_stack(ops):
    with pytest.raises(ValueError):
        m.edit(ops, SITE)
