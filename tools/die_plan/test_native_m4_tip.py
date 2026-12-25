"""Reduced guard cases from S81 dsdv_gunit_l1 cce90e90465e."""
from collections import Counter
from pathlib import Path
import random
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import native_m4_tip as m
import native_pin_landing as n


SITE = dict(sha="cce90e90465e03415cf459dfbc2df60fabc9351b82fdd31806fd1ae89f8c5fce",
            layer="M4", net="net1166", other="net14326", marker=[297260, 209160, 297260, 209184],
            x=297297, y=209148, old=[-37, -12, 0, 12], new=[-89, -12, 0, 12])
TRUTH = dict(odb_sha256=SITE["sha"], real_candidates=1)
OPS = [("path", "M4", "ROUTED", None), ("pt", 297297, 209148, 45), ("rect", -37, -12, 0, 12)]


@pytest.fixture
def marker():
    near = [dict(kind=kind, owner=net, box=[x, y, u, v]) for kind, net, x, y, u, v in (
        ("wire", "_01744_", 296313, 209280, 299973, 209304),
        ("wire", "net14326", 296880, 209184, 297237, 209208),
        ("via", "net14326", 297205, 209184, 297245, 209208),
        ("rect", "net14326", 297245, 209184, 297261, 209208),
        ("rect", "net1166", 297260, 209136, 297297, 209160),
        ("via", "net1166", 297277, 209136, 297317, 209160),
        ("wire", "net1166", 297285, 209136, 297336, 209160),
        ("via", "net1166", 297301, 209136, 297347, 209160),
    )]
    return dict(rule="Lef58EolKeepOut", layer="M4", box=SITE["marker"][:],
                srcs=["net:net1166", "net:net14326"], near=near)


def test_reviewed(marker):
    key = m.validate(SITE, TRUTH, [marker])
    rng = random.Random(37)
    for _ in range(100):
        rng.shuffle(marker["near"])
        rng.shuffle(marker["srcs"])
        assert m.validate(SITE, TRUTH, [marker]) == key
    assert m.edit(OPS, SITE) == OPS[:2] + [("rect", -89, -12, 0, 12)]


@pytest.mark.parametrize("wrong", [dict(layer="M5"), dict(sha="old"), dict(net="net14326"),
                                   dict(x=297297.0), dict(y=209149), dict(new=[-90, -12, 0, 12]),
                                   dict(old=[-36, -12, 0, 12]), dict(marker=[1, 2, 3, 4])])
def test_wrong_site(marker, wrong):
    with pytest.raises(ValueError):
        m.validate(dict(SITE, **wrong), TRUTH, [marker])


@pytest.mark.parametrize("index", [3, 4, 5])
def test_missing_ambiguous_or_unrelated(marker, index):
    for marks in ([], [marker, marker]):
        with pytest.raises(ValueError):
            m.validate(SITE, TRUTH, marks)
    g = marker["near"].pop(index)
    with pytest.raises(ValueError):
        m.validate(SITE, TRUTH, [marker])
    marker["near"].extend([g, g])
    with pytest.raises(ValueError):
        m.validate(SITE, TRUTH, [marker])


@pytest.mark.parametrize("owner,box", [("net1166", [297230, 209136, 297250, 209160]),
                                       ("VDD", [297210, 209100, 297240, 209113]),
                                       ("signal", [297100, 209136, 297161, 209160])])
def test_neighbors(marker, owner, box):
    marker["near"].append(dict(kind="wire", owner=owner, box=box))
    with pytest.raises(ValueError):
        m.validate(SITE, TRUTH, [marker])


@pytest.mark.parametrize("ops", [OPS + OPS, OPS + [("pt", 1, 1, 1)], OPS[1:],
                                 [("path", "M3", "ROUTED", None)] + OPS[1:]])
def test_compound(ops):
    with pytest.raises(ValueError):
        m.edit(ops, SITE)


def test_delta(monkeypatch, marker):
    base, out = Path("base"), Path("trial")
    key = m.validate(SITE, TRUTH, [marker])
    raw, after = Counter({key: 1}), Counter()
    digest = "a" * 64
    root = Path(m.__file__).parent
    receipt = dict(site=SITE, candidate=digest, helper=m.sha(Path(m.__file__)))
    rails = {name: dict(type=kind, sshapes=5, bterms=1, iterms=8, psm=dict(mode="bterm", rc=0))
             for name, kind in (("VDD", "POWER"), ("VSS", "GROUND"))}
    coverage = {name: dict(pin_rects=10, pins=10, pieces=9, untouched=0, partial_pins=0, unreached_pieces=0)
                for name in rails}
    pg = dict(schema="opentallas.pg_connectivity.v1", rc=0, tcl_verdict="PASS", errors=[], tcl_reasons=[],
              open_macro_supply_iterms=0, open_stdcell_supply_iterms=0, open_after=0,
              unconnected_instances=[], unconnected_nodes=[], unconnected_instance_messages=0,
              unconnected_node_messages=0, nets=rails, macros_without_supply_pin=0,
              pin_coverage=dict(checked=True, miswired_count=0, miswired=[], untouched_pins=0,
                                unreached_pieces=0, nets=coverage),
              odb_sha256=digest, tcl_sha256=n.sha(root / "pg_connectivity.tcl"), blocking=False, verdict="PASS")
    short = dict(schema="opentallas.signoff_short_scan.v1", shorts=0, short_pairs=0, first=[],
                 macro_pin_landing=dict(open_on_suspect=0), macro_pin_contact=dict(open_no_contact=0),
                 odb_sha256=digest, scanner_version=3, verdict="PASS",
                 tool_sha256=n.sha(root / "odb_short_scan.py"))
    docs = {"trial.json": receipt, "pg.json": pg, "short.json": short}
    monkeypatch.setattr(m, "read", lambda p: docs[p.name])
    monkeypatch.setattr(m, "baseline", lambda b, s: (key, raw))
    monkeypatch.setattr(m, "evidence", lambda p: (dict(real_candidates=0, odb_sha256=digest), after))
    m.verify(base, out)
    for row, field, bad in ((receipt, "helper", "stale"), (receipt, "candidate", "old"),
                            (pg, "tcl_sha256", "old"), (pg, "open_after", 1),
                            (short, "scanner_version", 2), (short, "shorts", 1),
                            (short, "odb_sha256", "old"), (short, "verdict", "NOT RUN")):
        with monkeypatch.context() as scoped:
            scoped.setitem(row, field, bad)
            with pytest.raises(ValueError):
                m.verify(base, out)
    for extra in (key, ("Short", "M4", (1, 2, 3, 4), ("net:a", "net:b"))):
        after.clear()
        after[extra] += 1
        with pytest.raises(ValueError):
            m.verify(base, out)
