"""routed but unsigned hard children: the view is checked against the database, the mark blocks the sign-off and only real signatures lift it"""
import gzip
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import core_view_db as C  # noqa: E402
import signed_children as S  # noqa: E402
import signoff  # noqa: E402
import unsigned_children as U  # noqa: E402

LEF = """MACRO leaf
  CLASS BLOCK ;
  ORIGIN 0 0 ;
  SIZE 20 BY 30 ;
  PIN a
    DIRECTION INPUT ;
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0 1 0.2 1.024 ;
    END
  END a
  OBS
    LAYER M4 ;
      RECT 0.5 0.5 19 29 ;
  END
END leaf
"""


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def reader(**change):
    """stands in for the router image: what it would read out of the database"""
    def run(_odb, out):
        d = dict(schema="opentallas.core_view_db.v1", block="leaf", size=[20000, 30000], macros_inside=0, unwired=0, cuts={},
                 metal={"M4": [[1000, 1000, 2000, 1024]]}, pins={"a": dict(use="SIGNAL", shapes=[["M4", 0, 1000, 200, 1024]])})
        d.update(change)
        with gzip.open(out, "wt") as f:
            json.dump({k: v for k, v in d.items() if v is not None}, f)
    return run


@pytest.fixture
def core(tmp_path):
    v = tmp_path / "views/leaf"
    v.mkdir(parents=True)
    (v / "leaf.lef").write_text(LEF)
    for n in ("leaf_tt.lib", "leaf_ff.lib", "leaf_bb.v"):
        (v / n).write_text(n)
    db = tmp_path / "6_final.odb"
    db.write_bytes(b"routed database")
    spec = dict(children=[dict(view="leaf", inst="u_leaf", at=[10, 15])])
    return spec, dict(views=dict(leaf=str(v)), routed_unsigned=dict(leaf=dict(odb=str(db), odb_sha256=sha(db)))), v, db


def prepare(core, ex=None, **row):
    spec, hc, _v, _db = core
    hc = json.loads(json.dumps(hc))
    hc["routed_unsigned"]["leaf"].update(row)
    return S.prepare_hard_children(spec, hc, "/", [100, 100], extractor=ex or reader())[1]


def kit(core, tmp_path, name="kit"):
    """the files the generator writes for such a kit"""
    rows = [c["unsigned"] for c in prepare(core)]
    k = tmp_path / name
    (k / "macros").mkdir(parents=True)
    (k / "config.mk").write_text("")
    for f in core[2].glob("leaf*"):
        shutil.copy(f, k / "macros")
    (k / "core.json").write_text(json.dumps(dict(module="top", children_unsigned=rows)))
    U.write(k, rows)
    return k


def sign(k, db, verdict="SIGNED", **change):
    d = k / "children_signed/leaf"
    d.mkdir(parents=True, exist_ok=True)
    (d / "signoff.json").write_text(json.dumps(dict(verdict=verdict, inputs=dict(odb_sha256=sha(db)), **change)))
    (d / "provenance.json").write_text(json.dumps(dict(views_status="signoff", export=dict(
        signoff_sha256=sha(d / "signoff.json"), files_sha256={n: sha(k / "macros" / n) for n in ("leaf.lef", "leaf_tt.lib", "leaf_ff.lib")}))))
    return d


def test_routed_core_with_faithful_view_is_taken_and_recorded(core):
    r = prepare(core)[0]["unsigned"]
    assert r["odb_sha256"] == sha(core[3]) and r["view_sha256"]["leaf.lef"] == sha(core[2] / "leaf.lef")


def test_without_the_recipe_key_an_unsigned_core_is_refused_as_before(core):
    spec, hc, _v, _db = core
    del hc["routed_unsigned"]
    with pytest.raises(ValueError, match="hard children not SIGNED views: leaf: missing provenance.json"):
        S.prepare_hard_children(spec, hc, "/", [100, 100], extractor=reader())


def test_unrouted_core_refused(core):
    with pytest.raises(ValueError, match="is not routed: 7 signal nets"):
        prepare(core, reader(unwired=7))
    with pytest.raises(ValueError, match="does not say which nets"):
        prepare(core, reader(unwired=None))


@pytest.mark.parametrize("change,why", [
    (dict(size=[20000, 30240]), "size"),
    (dict(pins={"a": dict(use="SIGNAL", shapes=[["M4", 0, 2000, 200, 2024]])}), "pins"),
    (dict(metal={"M5": [[1000, 1000, 1024, 9000]]}), "metal"),
    (dict(cuts={"V4": [[100, 1000, 124, 1024]]}), "cuts")])
def test_view_from_another_database_refused(core, change, why):
    with pytest.raises(ValueError, match="not faithful.*" + why):
        prepare(core, reader(**change))


def test_database_is_hashed_not_believed(core):
    core[3].write_bytes(b"another database")
    with pytest.raises(ValueError, match="the recipe names"):
        prepare(core)
    with pytest.raises(ValueError, match="full odb_sha256"):
        prepare(core, odb_sha256=sha(core[3])[:12])
    with pytest.raises(ValueError, match="no routed database"):
        prepare(core, odb="/nowhere.odb")


def test_key_for_a_core_that_is_no_child_refused(core):
    core[1]["routed_unsigned"]["other"] = {}
    with pytest.raises(ValueError, match="names no child"):
        prepare(core)


def judged(k):
    """signoff.evaluate on an otherwise empty record: -> (check, is it a reason?, verdict)"""
    rec = dict(inputs=dict(kit=str(k)), corners={}, policy={})
    signoff.evaluate(rec)
    return rec["checks"].get("children_unsigned"), any(r.startswith("children_unsigned") for r in rec["reasons"]), rec["verdict"]


def test_mark_stops_the_signoff_until_the_core_is_signed(core, tmp_path):
    k = kit(core, tmp_path)
    c, reason, verdict = judged(k)
    assert c["verdict"] == "FAIL" and "not signed yet" in c["problems"][0] and reason and verdict == "NOT SIGNED"
    sign(k, core[3])
    c, reason, _v = judged(k)
    assert c["verdict"] == "PASS" and not reason


@pytest.mark.parametrize("gone", [U.MARKER, "core.json"])
def test_mark_removed_by_hand_changes_nothing(core, tmp_path, gone):
    k = kit(core, tmp_path)
    (k / gone).unlink()
    assert judged(k)[1]


def test_minimal_profile_cannot_drop_the_reason():
    rec = dict(checks=dict(children_unsigned=dict(verdict="FAIL", problems=["leaf: not signed yet"])), reasons=[], verdict="SIGNED", release_qualified=True)
    signoff.unsigned_children_guard(rec)
    assert rec["verdict"] == "NOT SIGNED" and rec["release_qualified"] is False and rec["reasons"]


def test_signature_must_fit(core, tmp_path):
    k, db = kit(core, tmp_path), core[3]
    other = tmp_path / "other.odb"
    other.write_bytes(b"other")

    def why():
        return " ".join(U.check(k)["problems"])
    sign(k, other)
    assert "is not the routed one of this kit" in why()
    d = sign(k, db)
    (d / "signoff.json").write_text(json.dumps(dict(verdict="SIGNED")))
    assert "signed database ?" in why()                       # the record names no database
    sign(k, db, verdict="NOT SIGNED")
    assert "says 'NOT SIGNED'" in why()
    d = sign(k, db)
    (d / "signoff.json").write_text((d / "signoff.json").read_text() + " ")
    assert "not the complete view export" in why()
    d = sign(k, db)
    (d / "DO_NOT_COUNT").write_text("")
    assert "withdrawn" in why()
    (d / "DO_NOT_COUNT").unlink()
    assert not why()
    (k / "macros/leaf_ff.lib").write_text("another library")
    assert "does not use the signed leaf_ff.lib" in why()
    (k / "macros/leaf.lef").write_text(LEF + "\n")
    sign(k, db)                                               # signed view = kit view, but not the one the kit was routed with
    assert "not the view this kit was routed with" in why()


def test_unreadable_list_blocks(core, tmp_path):
    k = kit(core, tmp_path)
    (k / "core.json").write_text("{")
    assert U.check(k)["verdict"] == "FAIL"


def test_eco_folder_below_a_marked_kit_is_blocked(core, tmp_path):
    e = kit(core, tmp_path) / "eco_1/i1"
    e.mkdir(parents=True)
    assert judged(e)[1]


def test_kits_without_unsigned_cores_are_untouched(tmp_path):
    (tmp_path / "core.json").write_text(json.dumps(dict(module="top")))
    (tmp_path / "config.mk").write_text("")
    assert judged(tmp_path)[:2] == (None, False)


def test_a_signoff_copy_without_the_module_still_blocks(core, tmp_path, monkeypatch):
    k = kit(core, tmp_path)
    (k / U.MARKER).unlink()
    monkeypatch.setitem(sys.modules, "unsigned_children", None)
    assert judged(k)[1]


def test_unwired_nets_are_counted():
    class Net:
        def __init__(self, terms, kind="SIGNAL", special=False):
            self.t, self.k, self.s = terms, kind, special
        getSWires = lambda self: []                           # noqa: E731
        getWire = lambda self: None                           # noqa: E731
        isSpecial = lambda self: self.s                       # noqa: E731
        getSigType = lambda self: self.k                      # noqa: E731
        getITermCount = lambda self: self.t                   # noqa: E731
        getBTermCount = lambda self: 0                        # noqa: E731

    class Block:
        getDbUnitsPerMicron = lambda self: 1000               # noqa: E731
        getDieArea = lambda self: self                        # noqa: E731
        xMin = yMin = lambda self: 0                          # noqa: E731
        dx = dy = lambda self: 1000                           # noqa: E731
        getNets = lambda self: [Net(2), Net(3, "CLOCK"), Net(1), Net(9, "POWER", True)]    # noqa: E731
        getBTerms = getInsts = lambda self: []                # noqa: E731
        getName = lambda self: "leaf"                         # noqa: E731

    class Odb:
        dbWirePathItr = dbWirePath = dbWirePathShape = staticmethod(lambda: None)
    assert C.extract(Odb, Block())["unwired"] == 2
