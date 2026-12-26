"""core_build_match.py (COORD 12-26): view, database and timing libraries of a core must come from one build; a difference is said aloud and stops nothing."""
import hashlib
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_build_match as M  # noqa: E402

A, B, C = "a" * 64, "b" * 64, "c" * 64
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()


def cuts(*rows):
    out = {}
    for name, base, new, db in rows:
        r = dict(name=name, base_sha256=sha(base), sha256=sha(new), db_sha256=db)
        out[(name, sha(base))] = r
        out[(name, sha(new))] = r
    return out


def kit(tmp, lef="VIEW", db=A, tt="TT", ff="FF", ss=None, core="core_x", receipt=None):
    m = tmp / "macros"
    m.mkdir(parents=True)
    (m / f"{core}.lef").write_text(lef)
    if db:
        (m / f"{core}.odb.sha").write_text(f"{db} {sha(lef)}\n")
    for c, t in (("tt", tt), ("ff", ff), ("ss", ss)):
        if t:
            (m / f"{core}_{c}.lib").write_text(t)
    if receipt:
        (tmp / "core_cuts.json").write_text(json.dumps(dict(rows=receipt)))
    return tmp


CUTS = cuts(("core_x.lef", "OLD", "VIEW", A))
LIBS = {("core_x", "tt", sha("TT")): {A}, ("core_x", "ff", sha("FF")): {A}, ("core_x", "tt", sha("TT_B")): {B}, ("core_x", "ff", sha("FF_AB")): {A, B}}


def run(k, c=CUTS, l=LIBS):
    log = []
    n = M.report(k, cuts=c, libs=l, log=log.append)
    return n, "\n".join(log)


def test_one_build_is_silent(tmp_path):
    n, log = run(kit(tmp_path))
    assert n == 0 and "WARNING" not in log and "NOT CHECKABLE" not in log
    assert "1 cores: 0 differences, 0 cores not fully checkable" in log


def test_new_view_with_old_database(tmp_path):
    n, log = run(kit(tmp_path, db=B))
    assert n == 1
    assert f"WARNING VIEW AND DATABASE DIFFER core_x: view {sha('VIEW')[:12]} belongs to database {A[:12]}, the kit will assemble database {B[:12]}" in log
    assert "LIBRARY OF ANOTHER BUILD" not in log


def test_new_view_with_library_of_the_old_database(tmp_path):
    n, log = run(kit(tmp_path, tt="TT_B"))
    assert n == 1
    assert f"WARNING LIBRARY OF ANOTHER BUILD core_x: view {sha('VIEW')[:12]} belongs to database {A[:12]}, tt library {sha('TT_B')[:12]} was made from {B[:12]}" in log
    assert "VIEW AND DATABASE DIFFER" not in log


def test_a_library_of_several_databases_fits_each_of_them(tmp_path):
    assert run(kit(tmp_path / "a", ff="FF_AB"))[0] == 0
    two = cuts(("core_x.lef", "OLD2", "VIEW2", B))
    n, log = run(kit(tmp_path / "b", lef="VIEW2", db=B, tt="TT_B", ff="FF_AB"), c=two)
    assert n == 0 and "WARNING" not in log


@pytest.mark.parametrize("change, text", [
    (dict(lef="SOMETHING ELSE"), "no record names the database it was compared with"),
    (dict(db=None), "macros/core_x.odb.sha is missing or names no database"),
    (dict(tt="NOBODY KNOWS"), "no record names the database it was made from"),
    (dict(ff=None), "ff library core_x_ff.lib is not in macros/"),
    (dict(ss="SS"), "ss library " + sha("SS")[:12]),
])
def test_unknown_is_said_and_is_no_pass(tmp_path, change, text):
    n, log = run(kit(tmp_path, **change))
    assert n == 0 and text in log
    assert "NOT CHECKABLE core_x" in log and "1 cores not fully checkable" in log


def test_the_uncorrected_view_does_not_inherit_the_database_of_its_successor(tmp_path):
    """gunit_l1: the row leads the old view of database B to the new view of database A; the old view itself is not a view of A"""
    n, log = run(kit(tmp_path, lef="OLD", db=B))
    assert n == 0 and "NOT CHECKABLE core_x: view " + sha("OLD")[:12] in log


def test_the_kits_own_receipt_names_the_database_of_an_older_view(tmp_path):
    row = dict(name="core_x.lef", status="proven", sha256=sha("OLD"), db_sha256=B)
    assert run(kit(tmp_path / "a", lef="OLD", db=B, tt="TT_B", ff="FF_AB", receipt=[row]))[0] == 0
    assert run(kit(tmp_path / "b", lef="OLD", db=A, tt="TT_B", ff="FF_AB", receipt=[row]))[0] == 1
    n, log = run(kit(tmp_path / "c", lef="OLD", db=B, receipt=[dict(row, status="accepted")]))
    assert "NOT CHECKABLE core_x: view" in log


def test_it_never_stops(tmp_path):
    k, log = kit(tmp_path, db=B), []
    assert M.warn_only(k, cuts=CUTS, libs=LIBS, log=log.append) == 1
    (k / "core_cuts.json").write_text("{broken")
    assert M.warn_only(k, cuts=CUTS, libs=LIBS, log=log.append) == 0
    assert "the comparison itself failed" in log[-1]


def test_committed_table():
    t = M.libs_table()
    dbs = lambda core, corner, s: {d[:12] for (c, k, x), v in t.items() if (c, k, x[:12]) == (core, corner, s) for d in v}
    assert dbs("ot_s81dv_eng_finish", "tt", "3352608992ad") == {"5a5c86d969e9", "62632dbdb708"}        # both builds give the same bytes
    assert dbs("dsdv_gunit_l1", "tt", "efc544c83f27") == {"086790649bec", "8ba6362b976e"}
    assert dbs("dsdv_gunit_l0", "tt", "f2a09981f74e") == {"308142268c92"}
    assert not [k for k in t if "INVALID" in k[0] or "SUPERSEDED" in k[0]]


def test_a_bad_row_is_refused(tmp_path):
    f = tmp_path / "t.tsv"
    f.write_text("core_x\t" + "\t".join([A, B, C]) + "\t\n")
    with pytest.raises(ValueError, match="bad row"):
        M.libs_table(f)


def test_both_callers_use_it():
    gen = (HERE / "gen_phys.py").read_text()
    assert gen.index("_CVD.stage_kit(kd") < gen.index("_CBM.warn_only(kd)")
    import lef_view_check as L
    import core_view_db
    import contextlib, io, tempfile
    with tempfile.TemporaryDirectory() as d:
        k = kit(Path(d) / "k", db=B)
        cutfile = Path(d) / "core_cuts.tsv"
        cutfile.write_text("\t".join(["core_x.lef", sha("OLD"), sha("VIEW"), A]) + "\n")
        (Path(d) / "map.json").write_text("{}")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = L.main([str(k), "--map", str(Path(d) / "map.json"), "--cuts", str(cutfile)])
        assert "WARNING VIEW AND DATABASE DIFFER core_x" in out.getvalue()
        assert rc == 0                                # the exit code is the view check's own
