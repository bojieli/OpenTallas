"""REGION-LEG-FALLBACK (HEAD-TILE-R4 11-29): a region DME leg whose snake (or plain leg) has no legal chain falls back
to the plain leg, then an L corner, instead of aborting the die clock (HEAD clk_dme5 'no legal channel detour')."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import die_trial as D
from test_die_trial_region_dme_snake import _su_like


def _tree(x, y, taps, snake):
    dn = [dict(x=x + 300.0, y=y, kids=[], taps=list(taps), S=10.0, Smin=10.0, W=0.0),
          dict(x=x, y=y, kids=[0], taps=[], S=20.0, Smin=20.0, W=0.0, snakes={0: snake})]
    return dn, 1, dict(merges=0, imbalanced=0, spread_um=0.0, snakes=1, snake_wire_um=0.0, snake_buffers=0)


def _run(monkeypatch, snake, fail):
    site, taps = _su_like()
    x, y = 100.0, 900.0
    assert site.legal((x, y)) and site.legal((x + 300.0, y))
    monkeypatch.setattr(D, "DME_ACTUAL_MAX_UM", 405.0)
    monkeypatch.setattr(D, "DME_WORKERS", 1)
    monkeypatch.setattr(D, "dme_region_tree", lambda site_, rt, **kw: _tree(x, y, rt, snake))
    real = D.physical_leg

    def leg(site_, a, b, rep_um, points=None):
        if fail(a, b, points):
            raise ValueError("no legal channel detour for physical clock leg")
        return real(site_, a, b, rep_um, points)
    monkeypatch.setattr(D, "physical_leg", leg)
    nodes = {0: dict(id=0, x=x, y=y, parent=None, kids=[], taps=[], level=0, region=[0, 0, 1300, 1400], region_root="r")}
    D.attach_region_dme(nodes, site, taps, {t[0]: "r" for t in taps}, delay_rep_um=250.0, snake="all")
    return nodes


def test_snake_without_legal_chain_falls_back_to_plain(monkeypatch):
    nodes = _run(monkeypatch, [[250.0, 900.0]], lambda a, b, pts: pts is not None)
    fb = [nd for nd in nodes.values() if nd.get("leg_fallback")]
    assert [nd["leg_fallback"] for nd in fb] == ["plain"]
    assert not fb[0].get("snake") and fb[0]["physical_leg"]["stages"] >= 1


def test_no_form_raises_with_region_and_ends(monkeypatch):
    with pytest.raises(ValueError, match=r"no legal channel detour.*region r leg \(100\.000, 900\.000\) -> \(400\.000, 900\.000\)"):
        _run(monkeypatch, [[250.0, 900.0]], lambda a, b, pts: tuple(a) != tuple(b))


def test_legal_leg_takes_no_fallback(monkeypatch):
    nodes = _run(monkeypatch, None, lambda a, b, pts: False)
    assert not any(nd.get("leg_fallback") for nd in nodes.values())
