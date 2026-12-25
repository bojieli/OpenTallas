"""--require-views (S81-DIE-KIT 12-24): `die_trial.py kit` without --views, or with a views dir lacking a type, silently used the plan abstract
(a day of dry-run results lost: db pin x 731.344 vs plan 653.584 on slice_station__t51).  A listed type that does not use its closed view
now STOPS the kit naming the type and the reason; kit.json records the option; the kit prints `closed views: N used, M plan abstract (names)`."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import die_trial as DT  # noqa: E402
import schema as S  # noqa: E402
from test_reset_counted_view import KIT, built_views, cli, plan, tiny_inputs  # noqa: E402,F401

SHA = "d" * 64


def inputs(tmp_path, sha_for=("src", "mid", "sink")):
    """tiny plan + one closed view per type (and database.sha256 for `sha_for`): -> (views, plan file, views dir)"""
    views = built_views(tmp_path / "views")
    for tn in sha_for:
        (views[tn].parent / DT.VIEW_DATABASE_SHA).write_text(SHA + "  6_final.odb\n")
    pf, vd = tiny_inputs(tmp_path, views)
    return views, pf, vd


def kit_args(pf, vd, out, *more):
    return ["kit", pf, "--out", str(out)] + (["--views", vd] if vd else []) + KIT + list(more)


def stop(args):
    with pytest.raises(SystemExit) as e:
        DT.main(args)
    return str(e.value)


# ---- the three reasons, each named per type
def test_missing_view_file_stops_the_kit_naming_the_type(tmp_path, cli):
    views, pf, vd = inputs(tmp_path)
    views["mid"].unlink()
    msg = stop(kit_args(pf, vd, tmp_path / "k", "--require-views", "mid,src"))
    assert "mid: no file " in msg and f"{plan().types['mid']['module']}.lef" in msg and "src:" not in msg
    assert not (tmp_path / "k" / "kit.json").exists()


def test_no_views_dir_stops_the_kit(tmp_path, cli):
    _views, pf, _vd = inputs(tmp_path)
    msg = stop(kit_args(pf, None, tmp_path / "k", "--require-views", "src"))
    assert "src: no --views directory given" in msg


def test_size_refused_view_stops_the_kit(tmp_path, cli):
    views, pf, vd = inputs(tmp_path)
    views["sink"].write_text(views["sink"].read_text().replace("SIZE ", "SIZE 9", 1))   # wider than the plan outline
    msg = stop(kit_args(pf, vd, tmp_path / "k", "--require-views", "sink"))
    assert "sink: SIZE refused: view SIZE" in msg and "!= plan outline" in msg


def test_view_without_database_sha_stops_the_kit(tmp_path, cli):
    _views, pf, vd = inputs(tmp_path, sha_for=("src", "sink"))
    msg = stop(kit_args(pf, vd, tmp_path / "k", "--require-views", "src,mid,sink"))
    assert "mid: no database.sha256 next to the view" in msg and "src:" not in msg and "sink:" not in msg and "1 of 3" in msg


def test_all_reasons_are_listed_together(tmp_path, cli):
    views, pf, vd = inputs(tmp_path, sha_for=("src",))
    views["mid"].unlink()
    views["sink"].write_text(views["sink"].read_text().replace("SIZE ", "SIZE 9", 1))
    msg = stop(kit_args(pf, vd, tmp_path / "k", "--require-views", "src,mid,sink"))
    assert "2 of 3" in msg and "mid: no file" in msg and "sink: SIZE refused" in msg and "src:" not in msg


# ---- unlisted types still fall back; default untouched
def test_type_not_listed_still_falls_back_and_the_report_names_it(tmp_path, cli, capsys):
    views, pf, vd = inputs(tmp_path)
    views["sink"].write_text(views["sink"].read_text().replace("SIZE ", "SIZE 9", 1))
    DT.main(kit_args(pf, vd, tmp_path / "k", "--require-views", "src,mid"))
    out = capsys.readouterr().out
    meta = json.loads((tmp_path / "k" / "kit.json").read_text())
    assert "closed views: 2 used, 1 plan abstract (sink)" in out
    assert meta["abstracts"]["sink"]["source"] == "plan abstract" and sorted(meta["require_views"]["views"]) == ["mid", "src"]


def test_default_kit_has_no_require_views_key_and_prints_the_line(tmp_path, cli, capsys):
    _views, pf, vd = inputs(tmp_path)
    DT.main(kit_args(pf, vd, tmp_path / "k"))
    meta = json.loads((tmp_path / "k" / "kit.json").read_text())
    assert "require_views" not in meta
    assert "closed views: 3 used, 0 plan abstract (none)" in capsys.readouterr().out


def test_without_views_the_report_line_shows_the_fallback(tmp_path, cli, capsys):
    _views, pf, _vd = inputs(tmp_path)
    DT.main(kit_args(pf, None, tmp_path / "k"))
    assert "closed views: 0 used, 3 plan abstract (mid, sink, src)" in capsys.readouterr().out


# ---- kit.json meta
def test_meta_records_option_list_and_per_type_evidence(tmp_path, cli):
    views, pf, vd = inputs(tmp_path)
    DT.main(kit_args(pf, vd, tmp_path / "k", "--require-views", "src, mid"))
    rv = json.loads((tmp_path / "k" / "kit.json").read_text())["require_views"]
    assert rv["option"] == "src, mid" and rv["types"] == ["mid", "src"]
    assert sorted(rv["views"]) == ["mid", "src"]
    for tn in ("mid", "src"):
        r = rv["views"][tn]
        assert r["view"] == str(views[tn]) and r["database_sha256"] == SHA + "  6_final.odb"
        assert r["source_lef_sha256"] == DT.hashlib.sha256(views[tn].read_bytes()).hexdigest()


# ---- list forms
def test_list_file_form(tmp_path, cli):
    _views, pf, vd = inputs(tmp_path)
    lst = tmp_path / "req.txt"
    lst.write_text("# the counted ones\nsrc\n\nsink  # trailing\n")
    DT.main(kit_args(pf, vd, tmp_path / "k", "--require-views", f"@{lst}"))
    assert json.loads((tmp_path / "k" / "kit.json").read_text())["require_views"]["types"] == ["sink", "src"]


def test_unknown_type_empty_list_and_missing_file_stop(tmp_path):
    P = plan()
    for spec, msg in (("nosuch,src", "not a type of the plan: nosuch"), (" , ", "no type named"),
                      (f"@{tmp_path}/none.txt", "list file")):
        with pytest.raises(SystemExit, match=msg):
            DT.parse_require_views(spec, P)


def test_all_means_the_types_the_plan_marks_closed(tmp_path):
    P = plan()
    with pytest.raises(SystemExit, match="no type named"):                  # the tiny plan marks none
        DT.parse_require_views("all", P)
    P.types["mid"].setdefault("clock", {})["view_taps"] = [[0, 1, 2]]
    P.types["sink"]["signed_parent_source"] = {"views": {"x": "y"}}
    assert DT.parse_require_views("all", P) == ["mid", "sink"]
    assert DT.plan_closed_types(P) == ["mid", "sink"]


def test_all_checks_every_marked_type(tmp_path, cli):
    views, _pf, vd = inputs(tmp_path)
    P = plan()
    P.types["mid"].setdefault("clock", {})["view_taps"] = [[0, 1, 2]]
    P.types["src"].setdefault("clock", {})["view_taps"] = [[0, 1, 2]]
    views["mid"].unlink()
    ok, refused = DT.closed_view_candidates(P, vd)
    with pytest.raises(SystemExit, match="1 of 2 .*mid: no file"):
        DT.check_required_views(P, vd, ok, refused, "all")
    assert DT.check_required_views(P, vd, ok, refused, "src")["types"] == ["src"]


def test_cli_flag_reaches_write_kit(tmp_path, monkeypatch):
    got = {}

    def write(*a, **k):
        got.update(k)
        return dict.fromkeys(("die", "parts", "types", "closed_views", "hard_cores", "clock_tree", "grt", "psm", "sta"))
    monkeypatch.setattr(DT, "write_kit", write)
    DT.main(["kit", "p.json", "--out", str(tmp_path / "k")])
    assert "require_views" not in got
    DT.main(["kit", "p.json", "--out", str(tmp_path / "k"), "--require-views", "a,b"])
    assert got["require_views"] == "a,b"


@pytest.mark.parametrize("spec", ["", " ", ","])
def test_an_empty_option_text_stops_the_kit(tmp_path, cli, spec):
    """a launch script with an unset variable (--require-views "$X") must not run without the check"""
    views, pf, vd = inputs(tmp_path)
    assert "no type named" in stop(kit_args(pf, vd, tmp_path / "k", "--require-views", spec))
    assert not (tmp_path / "k" / "kit.json").exists()
