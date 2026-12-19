"""P9 12-18 (R84): a PROVISIONAL M10-M11 exception row, written from the M9 fail cite before the M11 kit has run, is read by the admission hold
(tools/fleet/ot_m12_hold.py) AND by stack13_postgen, confirmed in place by the full evidenced row, or struck.  Replaces three separate gates
(LAYER_PROBE file / OT_LAYER_PROBE=1 / a plan stack_exception) that every lane rediscovered.

Contract tests on the real fixtures of test_m11_exception.py (the real exceptions file, the real M11 config / GRT log): each guard is proven by
breaking the guarded condition.
    python3 -m pytest -q tools/die_plan/test_m11_exception_provisional.py"""
import shutil

import pytest

import test_m11_exception as T
from test_m11_exception import ARM, BUILD, FIX, H, X, add, env, make_kit, refused  # noqa: F401  (env is a fixture)
import stack13_postgen as PG

PROV_RULES = ("# OWNER RULES\n- 2026-12-18 OWNER (via COORD, verbatim): \"yes, fix the abstracts at the source ... go with M11 immediately "
              "for all these types.\" COORD consequences: S81-OVFSTOP-10 owns the abstract.\n")
NEW = "c1x_t6.m11n"


@pytest.fixture
def prov(env, monkeypatch):
    """an M11 kit that has NOT run (no GRT), its failed M9 pair, the real exceptions file, a hub with the 12-18 owner entry"""
    root, _m11_ran, m9, exc = env
    m11 = make_kit(root, NEW, (FIX / "m11_config.mk").read_text(), grt=False)
    hubd = root / "hub"
    hubd.mkdir()
    (hubd / "OWNER-RULES-1206.md").write_text(PROV_RULES)
    monkeypatch.setattr(X, "HUB_OWNER_RULES", (str(hubd / "OWNER-RULES-1206.md"),))
    monkeypatch.setattr(X, "HUB_HOST", "")
    monkeypatch.setattr(H, "EXCEPTIONS", str(exc))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    return root, m11, m9, exc


def addp(m11, m9, exc, *extra, ref="OWNER 12-18", **kw):
    return add(m11, m9, exc, "--provisional", ref, *extra, **kw)


def last(exc):
    return exc.read_text().rstrip("\n").split("\n")[-1].split("\t")


def test_provisional_row_is_read_by_the_hold_and_by_postgen(prov, capsys):
    root, m11, m9, exc = prov
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")             # before: no probe file, no env, no row
    assert PG.exception_grant(m11, "M11", str(exc))[0] is None
    assert addp(m11, m9, exc) == 0, capsys.readouterr().err                  # the M11 kit has no GRT at all
    row = last(exc)
    assert row[0] == NEW and row[1] == "M11" and row[4] == X.PROVISIONAL_COUNTED and len(row) == 7
    assert "basis=PROVISIONAL ref=OWNER 12-18" in row[2] and "5_1_grt.log:358" in row[2]
    assert H.refusal(str(m11), BUILD, env={}) == ""                          # the hold admits it: no LAYER_PROBE, no OT_LAYER_PROBE
    got, why = PG.exception_grant(m11, "M11", str(exc))
    assert got and got["unit"] == NEW and got["counted"] == X.PROVISIONAL_COUNTED, why
    assert PG.exception_grant(m11, "M10", str(exc))[0] is None               # the row's layer is the kit's layer


def test_provisional_keeps_every_evidence_it_needs(prov, capsys):
    root, m11, m9, exc = prov
    before = exc.read_bytes()
    refused(capsys, "M9-FAIL", addp(m11, m9, exc, cite=False))               # no M9 fail cite
    refused(capsys, "OWNER-WAIVER", addp(m11, m9, exc, ref="OWNER 12-17"))   # no such owner entry on the hub
    refused(capsys, "OWNER-WAIVER", addp(m11, m9, exc, ref="12-18"))         # not the pinned form
    (m11 / "config.mk").write_text((m11 / "config.mk").read_text().replace("MAX_ROUTING_LAYER = M11", "MAX_ROUTING_LAYER = M9"))
    assert addp(m11, m9, exc) == 2 and capsys.readouterr().err               # not an M10 / M11 stack13 kit
    assert exc.read_bytes() == before                                        # every refusal wrote nothing


def test_the_full_row_confirms_in_place_and_a_second_provisional_is_a_duplicate(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    refused(capsys, "DUP", addp(m11, m9, exc))
    n = len(exc.read_text().splitlines())
    shutil.rmtree(root / NEW)
    ran = make_kit(root, NEW, (FIX / "m11_config.mk").read_text())            # the same arm, now with its own GRT
    assert add(ran, m9, exc) == 0, capsys.readouterr().err
    lines = exc.read_text().splitlines()
    assert len(lines) == n and lines[-1].split("\t")[4] == "arm (not counted)"   # replaced in place, not appended
    assert "basis=PROVISIONAL" not in exc.read_text()
    refused(capsys, "DUP", add(ran, m9, exc))                                # a full row is final


def test_a_full_row_does_not_replace_a_non_provisional_row(prov, capsys):
    root, m11, m9, exc = prov
    ran = make_kit(root, "c1x_t6.m11o", (FIX / "m11_config.mk").read_text())
    assert add(ran, m9, exc) == 0
    refused(capsys, "DUP", add(ran, m9, exc))


def test_strike_removes_the_grant_and_only_for_a_provisional_row(prov, capsys):
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    assert H.refusal(str(m11), BUILD, env={}) == ""
    assert X.main(["strike", "--unit", NEW, "--why", "M11 GRT 1,400", "--file", str(exc), "--dry-run"]) == 0
    assert H.refusal(str(m11), BUILD, env={}) == ""                          # a dry run changes nothing
    assert X.main(["strike", "--unit", NEW, "--why", "M11 GRT 1,400", "--file", str(exc)]) == 0
    row = last(exc)
    assert row[4] == X.STRUCK_COUNTED and "STRUCK: M11 GRT 1,400" in row[2] and len(row) == 7
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")             # the hold grants nothing again
    assert PG.exception_grant(m11, "M11", str(exc))[0] is None               # nor does postgen
    capsys.readouterr()
    assert X.main(["strike", "--unit", NEW, "--why", "again", "--file", str(exc)]) == 2          # already struck
    assert "STRIKE" in capsys.readouterr().err
    assert X.main(["strike", "--unit", "kv3_hgi_v5", "--why", "x", "--file", str(exc)]) == 2     # an old row is not provisional
    assert "not a provisional" in capsys.readouterr().err
    assert X.main(["strike", "--unit", NEW, "--why", " ", "--file", str(exc)]) == 2              # an empty why
    assert "--why is empty" in capsys.readouterr().err
