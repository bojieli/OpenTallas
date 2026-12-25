"""Opt-in die scan scope, independent of the ordinary unit receipt."""
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import odb_short_scan as scan  # noqa: E402


def routes():
    return {k: dict(required=0, with_segment=0, missing=[]) for k in ("SIGNAL", "CLOCK")}


def count(rows, kind, segment, terminals=2):
    n = SimpleNamespace(getName=lambda: "link", getSigType=lambda: kind,
                        getITermCount=lambda: terminals - 1, getBTermCount=lambda: 1)
    scan.count_die_route(rows, n, segment)


def test_power_and_singletons_do_not_establish_route():
    rows = routes()
    count(rows, "POWER", True)
    count(rows, "SIGNAL", True, 1)
    assert scan.die_scope(dict(macros=0, die_routes=rows)) == ["no multi-terminal signal or clock nets"]


@pytest.fixture
def die(tmp_path, monkeypatch):
    db = tmp_path / "die.odb"
    db.write_bytes(b"fixture")
    rows = routes()
    count(rows, "SIGNAL", True)
    stats = dict(macros=0, die_routes=rows, nets=100, wired=99)
    s = scan.Shapes()
    s.add("M1", 0, 0, 100, 100, s.owner("first"))

    def load(path, **kwargs):
        assert kwargs["die_top"] == "TOP"
        return s, 1000, stats, "TOP"

    monkeypatch.setattr(scan, "load_odb", load)
    out = tmp_path / "out.json"
    args = [str(db), "--die-top", "TOP", "--die-sha256", scan.die_digest(db), "--out", str(out)]
    return args, stats, out, s


def test_clean_then_abstract(die):
    args, stats, out, _ = die
    assert scan.main(args) == 0
    result = json.loads(out.read_text())
    assert result["schema"] != scan.SCHEMA and result["scope_issues"] == []
    stats["macros"] = 1
    assert scan.main(args) == 3
    assert "abstract" in json.loads(out.read_text())["scope_issues"][0]


@pytest.mark.parametrize("kind", ["CLOCK", "SIGNAL"])
def test_missing_segment_even_at_high_wired_fraction(die, kind):
    args, stats, out, _ = die
    for _ in range(21):
        count(stats["die_routes"], kind, False)
    assert scan.main(args) == 3
    result = json.loads(out.read_text())
    assert result["scope_issues"][0].startswith(kind)
    assert result["stats"]["die_routes"][kind]["missing"] == ["link"] * 20


def test_digest_and_mutation(die, monkeypatch):
    args, _, out, _ = die
    load = scan.load_odb

    def replace(path, **kwargs):
        Path(path).write_bytes(b"changed")
        return load(path, **kwargs)

    monkeypatch.setattr(scan, "load_odb", replace)
    assert scan.main(args) == 2
    monkeypatch.setattr(scan, "load_odb", load)
    assert scan.main(args) == 2
    assert not out.exists()


def test_real_overlap_is_an_error(die):
    args, _, _, s = die
    s.add("M1", 2, 2, 99, 99, s.owner("second"))
    assert scan.main(args) == 1


@pytest.mark.parametrize("extra", ["--allow-unrouted", "--no-macro", "--pins-only", "--macro-only",
                                   "--no-special", "--no-instance-pins", "--min-wired-frac=nan",
                                   "--min-wired-frac=0", "--def=trial", "--rects=trial"])
def test_scope_cannot_be_reduced(die, extra):
    with pytest.raises(SystemExit) as err:
        scan.main(die[0] + [extra])
    assert err.value.code == 2
