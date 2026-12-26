"""PIN-CUT-PLACES: accepted uncovered pin cuts are looked at by name in every parent's merged DRC, in the parent's position."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merged_gds_drc as M

SHA = "a" * 64
W, H = 40.0, 100.0
CUT = [0.096, 30.0, 0.12, 30.024]          # 24 nm cut near the left edge of the core
# lower left corner of the cut when the core sits at (100, 200), worked out by hand from the picture of each DEF orientation
WANT = {"N": (100.096, 230.0), "S": (139.88, 269.976), "FN": (139.88, 230.0), "FS": (100.096, 269.976),
        "W": (169.976, 200.096), "E": (130.0, 239.88), "FW": (130.0, 200.096), "FE": (169.976, 239.88)}


def table(path, cut="0.096,30,0.12,30.024", sha=SHA, core="corex"):
    path.write_text("# note\ncore\tview_sha256\tcore_db_sha256\tpin\tcut_layer\tpin_boxes_um\tparents\taccepted\tcut_boxes_um\n"
                    "%s\tv\t%s\td[3]\tV4\tM4:0,30,0.084,30.024;M4:0.06,30,0.131,30.024\tany\tCOORD\t%s\n" % (core, sha, cut))
    return path


def run_dir(tmp, orient="N", markers=(), db=SHA, outline=None):
    out = tmp / "out"
    (out / "lefs").mkdir(parents=True)
    (out / "lefs" / "0_corex.lef").write_text("MACRO corex\n  CLASS BLOCK ;\n  SIZE %g BY %g ;\nEND corex\n" % (W, H))
    pdef = tmp / "p.def"
    pdef.write_text("VERSION 5.8 ;\nUNITS DISTANCE MICRONS 1000 ;\nCOMPONENTS 2 ;\n- u_std BUFx2 + PLACED ( 1 2 ) N ;\n"
                    "- u_a\\[0\\] corex + SOURCE DIST\n  + FIXED ( 100000 200000 ) %s ;\nEND COMPONENTS\nEND DESIGN\n" % orient)
    w, h = (H, W) if orient in ("W", "E", "FW", "FE") else (W, H)
    cells = dict(dbu=0.00025, filled={"corex": "g"}, hard_core_insts=[dict(inst="u", master="corex", bbox=outline or [100, 200, 100 + w, 200 + h])])
    (out / "parent_cells.json").write_text(json.dumps(cells))
    (out / "run_meta.json").write_text(json.dumps(dict(parent_def=str(pdef), parent_def_sha256=M.sha256_file(pdef), core_db_sha256={"corex": db})))
    (out / "new_markers.jsonl").write_text("".join(json.dumps(dict(category=c, bbox=b, bbox_dbu=[round(v / 0.00025) for v in b], window=0, zone="HARDCORE")) + "\n" for c, b in markers))
    return out


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    for k in ("OT_PIN_CUT_GAPS", "OT_TOOLSTALE_RT", "OT_MDRC_CORE_ODB_MAP"):
        monkeypatch.delenv(k, raising=False)


@pytest.mark.parametrize("orient", sorted(WANT))
def test_converted_place_and_planted_marker(tmp_path, monkeypatch, orient):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv")))
    x, y = WANT[orient]
    out = run_dir(tmp_path, orient, [("V4.S.1", [x + 0.024, y, x + 0.05, y + 0.024])])
    res = M.pin_cut_places(out)
    (p,) = res["places"]
    assert p["parent_box_um"] == pytest.approx([x, y, x + 0.024, y + 0.024], abs=1e-6)
    assert (p["status"], p["markers"], p["pin"], p["inst"]) == ("marker here", {"V4.S.1": 1}, "d[3]", "u_a[0]")
    assert res["warnings"] == []


@pytest.mark.parametrize("orient", sorted(WANT))
def test_marker_at_another_orientations_place_does_not_hit(tmp_path, monkeypatch, orient):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv")))
    other = [("V4.S.1", [x, y, x + 0.024, y + 0.024]) for o, (x, y) in WANT.items() if o != orient]
    assert M.pin_cut_places(run_dir(tmp_path, orient, other))["counts"] == {"place clean": 1, "marker here": 0, "NOT LOOKED AT": 0}


def test_missing_table_is_loud(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(tmp_path / "gone.tsv"))
    res = M.pin_cut_places(run_dir(tmp_path))
    assert res["places"] == [] and "not found" in res["warnings"][0]
    assert "WARNING PIN-CUT-GAPS" in capsys.readouterr().err


@pytest.mark.parametrize("bad", ["core\tpin\n", "", "short row"])
def test_unreadable_table_is_loud(tmp_path, monkeypatch, bad):
    t = table(tmp_path / "t.tsv")
    t.write_text(t.read_text() + "corex\tv\tnot-a-sha\td\tV4\tM4:0,0,1,1\n" if bad == "short row" else bad)
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(t))
    assert "NOT looked at" in M.pin_cut_places(run_dir(tmp_path))["warnings"][0]


def test_unknown_core_database_is_loud_and_other_version_is_named(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv")))
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    assert "sha256 is unknown" in M.pin_cut_places(run_dir(tmp_path / "a", db=None))["warnings"][0]
    res = M.pin_cut_places(run_dir(tmp_path / "b", db="b" * 64))
    assert res["other_versions"] == [dict(core="corex", core_db_sha256="b" * 64)] and res["places"] == [] and res["warnings"] == []


def test_core_given_as_def_uses_the_named_database(tmp_path, monkeypatch):
    odb = tmp_path / "c.odb"
    odb.write_bytes(b"database")
    (tmp_path / "map.json").write_text(json.dumps({"corex": str(odb)}))
    monkeypatch.setenv("OT_MDRC_CORE_ODB_MAP", str(tmp_path / "map.json"))
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv", sha=hashlib.sha256(b"database").hexdigest())))
    assert M.pin_cut_places(run_dir(tmp_path, db=None))["counts"]["place clean"] == 1


def test_no_window_for_the_instance_is_never_clean(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv")))
    res = M.pin_cut_places(run_dir(tmp_path, outline=[500, 200, 540, 300]))
    assert res["counts"]["NOT LOOKED AT"] == 1 and res["warnings"]


def test_row_without_cut_box_searches_the_widened_pin_boxes(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv", cut="")))
    res = M.pin_cut_places(run_dir(tmp_path))
    assert len(res["places"]) == 2 and all(p["searched"].startswith("pin box widened") for p in res["places"])


def test_later_table_works_without_the_parent_def(tmp_path, monkeypatch):
    out = run_dir(tmp_path)
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv", core="other", sha="c" * 64)))
    assert M.pin_cut_places(out)["places"] == []
    (tmp_path / "p.def").unlink()
    (out / "run_complete").write_text("x")
    r = subprocess.run([sys.executable, str(Path(M.__file__)), "pin-cuts", "--out", str(out), "--table", str(table(tmp_path / "t2.tsv"))],
                       capture_output=True, text=True, env=dict(os.environ))
    assert r.returncode == 0 and r.stdout.startswith("place clean\tu_a[0]\tcorex\td[3]\tV4"), r.stdout + r.stderr


def test_verdict_step_writes_the_places_and_never_relaxes(tmp_path, monkeypatch):
    """through _verdict itself: a real marker at the place still fails the run"""
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv")))
    monkeypatch.setenv("OT_MDRC_NET_WITNESS", "0")
    out = run_dir(tmp_path)
    (out / "run_complete").write_text("OT_MGD_DONE\n")
    win = out / "win"
    win.mkdir()
    m = M.WINDOW_MARGIN_UM
    for kind in ("merged", "parent_only", "macros_only"):
        (win / (kind + "_windows.json")).write_text(json.dumps([dict(i=0, master="corex", bbox=[100 - m, 200 - m, 140 + m, 300 + m])]))
        item = "<item><category>'V4.S.1'</category><values><value>box: (100.12,230;100.15,230.024)</value></values></item>" if kind == "merged" else ""
        (win / (kind + "_0.lyrdb")).write_text("<report-database><items>%s</items></report-database>" % item)
    (win / "shorts_0.json").write_text("{}")
    a = type("A", (), dict(out=str(out), halo_um=1.0, _witness_cores=[]))()
    assert M._verdict(a, out) == 1
    v = json.loads((out / "verdict.json").read_text())
    assert v["verdict"] == "FAIL" and v["pin_cut_places"]["counts"]["marker here"] == 1


def test_the_shipped_table_is_readable_and_shipped():
    path = Path(M.__file__).with_name(M.PIN_CUT_TABLE)
    assert len(M.read_pin_cuts(path)) >= 731
    assert M.PIN_CUT_TABLE in (Path(M.__file__).resolve().parents[1] / "autopilot" / "merged_drc_queue.py").read_text()


def test_queue_ships_the_live_table_when_the_hub_has_one(tmp_path, monkeypatch):
    sys.path.insert(0, str(Path(M.__file__).resolve().parents[1] / "autopilot"))
    import merged_drc_queue as Q
    monkeypatch.setattr(Q, "PIN_CUT_LIVE", tmp_path / "live.tsv")
    assert Q.tool_src(M.PIN_CUT_TABLE).resolve() == Path(M.__file__).with_name(M.PIN_CUT_TABLE)
    (tmp_path / "live.tsv").write_text("x")
    assert Q.tool_src(M.PIN_CUT_TABLE) == tmp_path / "live.tsv" and Q.tool_src("merged_gds_drc.py").name == "merged_gds_drc.py"


def ledger_row(places, verdict="PASS", **mgd):
    sys.path.insert(0, str(Path(M.__file__).resolve().parents[1] / "autopilot"))
    import merged_drc_queue as Q
    rec = dict(verdict=verdict, why=None, static=dict(corex=dict(core_odb_sha256=SHA)), mgd=dict(parent_def_sha256="d" * 64, pin_cut_places=places, **mgd))
    return Q.row_of(dict(odb_sha="1" * 64, record="2" * 64, where="h:/k", die="s81", element="e"), rec, "2026-12-26")


@pytest.mark.parametrize("case, want, never", [
    ("clean", "PIN-CUTS 1 places clean: corex 1 [table", "NOT LOOKED AT"),
    ("marker", "PIN-CUTS MARKER at 1 places", "clean"),
    ("no table", "PIN-CUTS NOT LOOKED AT: table PIN-CUT-GAPS.tsv not found", "clean"),
    ("other core", "PIN-CUTS none listed for these cores", "NOT LOOKED AT"),
    ("old tool", "PIN-CUTS NOT LOOKED AT: this run has no pin cut lookup", "clean")])
def test_ledger_row_says_what_became_of_the_places(tmp_path, monkeypatch, case, want, never):
    t = table(tmp_path / "t.tsv", **(dict(core="other", sha="c" * 64) if case == "other core" else {}))
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(tmp_path / "gone" if case == "no table" else t))
    x, y = WANT["N"]
    res = None if case == "old tool" else M.pin_cut_places(run_dir(tmp_path, markers=[("V4.S.1", [x, y, x + 0.024, y + 0.024])] if case == "marker" else ()))
    row = ledger_row(res)
    verdict = {"marker": "FAIL", "no table": "PIN-CUT-WAIT", "old tool": "PIN-CUT-WAIT"}.get(case, "PASS")
    assert row[5] == verdict and want in row[6] and never not in row[6], row
    assert want in ledger_row(res, "FAIL")[6]


def test_unknown_database_of_an_unlisted_name_is_loud(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv", core="other")))
    res = M.pin_cut_places(run_dir(tmp_path, db=None))
    assert "sha256 is unknown" in res["warnings"][0] and "not in the table" in res["warnings"][0]
    assert "NOT LOOKED AT" in ledger_row(res)[6]


def test_listed_core_left_empty_or_nested_is_named(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv", core="inner", sha="c" * 64)))
    out = run_dir(tmp_path)
    p = out / "parent_cells.json"
    cells = json.loads(p.read_text())
    p.write_text(json.dumps(dict(cells, empty_allowed=[dict(inst="e", master="inner")])))
    res = M.pin_cut_places(out)
    assert "inner" in res["warnings"][0] and "left empty" in res["warnings"][0] and "NOT LOOKED AT" in ledger_row(res)[6]
    for nested in (dict(filled={"corex": "g", "inner": "g"}), dict(nested_cells_empty={"corex": ["inner$1"]})):
        p.write_text(json.dumps(dict(cells, **nested)))
        res = M.pin_cut_places(out)
        assert res["nested_not_looked_at"] == ["inner"] and res["warnings"] == []
        assert "NOT LOOKED AT inside another core: inner" in ledger_row(res)[6]


def test_deck_only_row_survives_a_clean_note_and_nothing_else(tmp_path, monkeypatch):
    """from row_of through both readers of the detail: the note must neither switch the deck-only rule off nor hide anything"""
    sys.path.insert(0, str(Path(M.__file__).resolve().parents[1] / "autopilot"))
    import merged_drc_gate as G
    import merged_drc_queue as Q
    import routed_tier as RT
    why = "3 new markers at hard cores {'M4.S.5': 3}; " + G.DECK_CLEAN_LANDING
    if any(len(rx.findall(why)) != 1 for rx in G._DECK_LANDING_COUNTS):
        why = "3 new markers at hard cores {'M4.S.5': 3}; landing check: " + G.DECK_CLEAN_LANDING
    assert G.deck_only(why) and RT.deck_mark_text(why)
    place = dict(table_sha256="e" * 64, warnings=[], nested_not_looked_at=[])
    n = lambda clean=0, marker=0: {"place clean": clean, "marker here": marker, "NOT LOOKED AT": 0}
    for res, ok in ((dict(place, counts=n(4)), True), (dict(place, counts=n()), True), (dict(place, counts=n(4, 1)), False), (dict(place, counts=n(0, 1)), False),
                    (dict(place, counts=n(4), warnings=["x"]), False), (dict(place, counts=n(4), nested_not_looked_at=["inner"]), False),
                    (dict(place, counts=n(), table_sha256=None), False), (None, False)):
        rec = dict(verdict="FAIL", why=why, static=dict(corex=dict(core_odb_sha256=SHA)), mgd=dict(parent_def_sha256="d" * 64, pin_cut_places=res))
        row = Q.row_of(dict(odb_sha="1" * 64, record="2" * 64, where="h:/k", die="s81", element="e"), rec, "2026-12-26")
        assert "PIN-CUTS" in row[6] and G.deck_only(row[6]) is ok and bool(RT.deck_mark_text(row[6])) is ok, row[6]
    good = Q.pin_cut_mark(dict(place, counts=n(4)))
    for bad in (why + " " + good + " " + good, why + " " + good + " 2 shorts", why + " x" + good, why + " " + good.replace("]", "")):
        assert not G.deck_only(bad) and not RT.deck_mark_text(bad), bad


def test_gate_counts_waits_and_blocks_by_the_state(tmp_path):
    """COORD 12-26: marker blocks, not looked at waits (neither), clean or none listed read as before, M4.S.5 / M5.S.5 on the deck side alone do not block, old rows keep their state"""
    sys.path.insert(0, str(Path(M.__file__).resolve().parents[1] / "autopilot"))
    import merged_drc_gate as G
    import merged_drc_queue as Q
    deck = "3 new markers at hard cores {'M4.S.5': 2, 'M5.S.5': 1}; " + G.DECK_CLEAN_LANDING
    if any(len(rx.findall(deck)) != 1 for rx in G._DECK_LANDING_COUNTS):
        deck = deck.replace(G.DECK_CLEAN_LANDING, "landing check: " + G.DECK_CLEAN_LANDING)
    real = deck.replace("M5.S.5", "M4.S.1")
    res = lambda **k: dict(dict(table_sha256="e" * 64, warnings=[], nested_not_looked_at=[], counts={"place clean": 0, "marker here": 0, "NOT LOOKED AT": 0}), **k)
    clean, marker = res(counts={"place clean": 2, "marker here": 0}), res(counts={"place clean": 2, "marker here": 1})
    unseen = (None, res(warnings=["x"]), res(nested_not_looked_at=["i"]), res(table_sha256=None))
    u = dict(odb_sha="1" * 64, record="2" * 64, where="h:/k", die="s81", element="e")
    old = ["1" * 64, "2" * 64, "h:/k", "s81", "e", None, "", "2026-12-20"]

    def state(verdict, why, places, before=None):
        rec = dict(verdict=verdict, why=why, static=dict(corex=dict(core_odb_sha256=SHA)), mgd=dict(parent_def_sha256="d" * 64, pin_cut_places=places))
        rows = ([old[:5] + [before] + old[6:]] if before else []) + [Q.row_of(u, rec, "2026-12-26")]
        p = tmp_path / "v.tsv"
        p.write_text("".join("\t".join(r) + "\n" for r in rows))
        assert (Q.dnc_line(u, rec, "2026-12-26") is not None) == (rows[-1][5] == "FAIL")
        return "counts" if u["odb_sha"] in G.load_gate_passed(str(p)) else "blocks" if u["odb_sha"] in G.load_failed(str(p)) else "waits"

    for places in (res(), clean):
        assert (state("PASS", None, places), state("FAIL", deck, places), state("FAIL", real, places)) == ("counts", "counts", "blocks")
    assert (state("PASS", None, marker), state("FAIL", deck, marker), state("PASS", None, marker, "PASS")) == ("blocks",) * 3
    for places in unseen:
        assert (state("PASS", None, places), state("FAIL", deck, places), state("FAIL", real, places)) == ("waits", "waits", "blocks")
        assert (state("PASS", None, places, "PASS"), state("PASS", None, places, "FAIL")) == ("counts", "blocks")


def on_this_machine(monkeypatch, home):
    """every ssh of the queue runs here instead; the hub is `home`"""
    import merged_drc_queue as Q
    for d in ("lanes", "bin"):
        (home / "coord" / d).mkdir(parents=True, exist_ok=True)
    commit = home / "coord" / "bin" / "coord-commit.sh"
    commit.write_text("#!/bin/sh\necho committed\n")
    commit.chmod(0o755)

    def sh(host, cmd, stdin=None, timeout=900):
        cmd = cmd.replace("/tmp/ot-mdrc-hub.py", str(home / "hub.py"))
        r = subprocess.run(["bash", "-c", cmd], input=stdin, capture_output=True, text=True, env=dict(os.environ, HOME=str(home)))
        assert r.returncode == 0, r.stderr
        return r.stdout
    monkeypatch.setattr(Q, "sh", sh)
    monkeypatch.setattr(Q, "current_deck", lambda r: True)
    monkeypatch.setattr(Q, "STATE", home / "state")
    return Q


def finished(tmp, name, places, db=SHA, pdef="d" * 64, static="corex"):
    """the folder of a finished run as the record step leaves it"""
    d = tmp / "runs" / name
    d.mkdir(parents=True)
    rec = dict(verdict="PASS", why="0 new markers at hard cores", static={static: dict(core_odb_sha256=db)}, mgd=dict(parent_def_sha256=pdef, tool_sha256="ab" * 32, pin_cut_places=places))
    (d / "record.json").write_text(json.dumps(rec))
    return d


@pytest.mark.parametrize("place", ["clean", "marker"])
@pytest.mark.parametrize("old_tool", [False, True])
def test_the_whole_way_from_waiting_to_decided(tmp_path, monkeypatch, place, old_tool):
    """a waiting row, the pin-cuts check, publish again: a finished row that the gate counts (clean) or blocks (marker).  old_tool: nothing kept by the run, its DEF is put back"""
    sys.path.insert(0, str(Path(M.__file__).resolve().parents[1] / "autopilot"))
    import merged_drc_gate as G
    Q = on_this_machine(monkeypatch, tmp_path / "hub")
    x, y = WANT["N"]
    out = run_dir(tmp_path, markers=[("V4.S.1", [x, y, x + 0.024, y + 0.024])] if place == "marker" else ())
    (out / "run_complete").write_text("OT_MGD_DONE\n")
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(tmp_path / "gone"))
    first = None if old_tool else M.pin_cut_places(out)              # no table at the time of the run
    assert old_tool or first["warnings"]
    pdef = json.loads((out / "run_meta.json").read_text())["parent_def_sha256"]
    u = dict(odb_sha="1" * 64, record="2" * 64, where="h:/k", die="s81", element="e")
    monkeypatch.setattr(Q, "exports", lambda *a, **k: [u])
    d = finished(tmp_path, Q.name_of(u), first, pdef=pdef)
    out.rename(d / "mgd")
    kept = tmp_path / "put_back.def"
    (tmp_path / "p.def").rename(kept)
    ledger = tmp_path / "hub" / "coord" / "lanes" / "MERGED-DRC.tsv"
    assert Q.main(["publish", "--results", str(tmp_path / "runs")]) == 0
    assert ledger.read_text().splitlines()[-1].split("\t")[5] == Q.PIN_CUT_WAIT and u["odb_sha"] not in G.load_gate_passed(str(ledger)) and u["odb_sha"] not in G.load_failed(str(ledger))
    cmd = [sys.executable, str(Path(M.__file__)), "pin-cuts", "--out", str(d / "mgd"), "--table", str(table(tmp_path / "t.tsv"))]
    if old_tool:
        r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ))
        assert r.returncode == 1 and "changed or is gone" in r.stderr                             # never a pass by itself
        assert Q.main(["publish", "--results", str(tmp_path / "runs")]) == 0
        assert ledger.read_text().splitlines()[-1].split("\t")[5] == Q.PIN_CUT_WAIT
        kept.write_text(kept.read_text() + "# other\n")
        assert subprocess.run(cmd + ["--parent-def", str(kept)], capture_output=True).returncode == 1        # another DEF is refused
        kept.write_text(kept.read_text()[:-len("# other\n")])
        cmd += ["--parent-def", str(kept)]
    r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ))
    assert r.returncode == (0 if place == "clean" else 1), r.stderr
    assert Q.main(["publish", "--results", str(tmp_path / "runs")]) == 0
    row = ledger.read_text().splitlines()[-1].split("\t")
    assert row[5] == ("PASS" if place == "clean" else "FAIL"), row
    assert (u["odb_sha"] in G.load_gate_passed(str(ledger))) == (place == "clean") and (u["odb_sha"] in G.load_failed(str(ledger))) == (place == "marker")


def test_a_later_look_counts_only_for_the_same_parent_and_never_clears_a_marker():
    import merged_drc_queue as Q
    n = lambda **k: dict(dict({"place clean": 1, "marker here": 0, "NOT LOOKED AT": 0}), **k)
    later = dict(counts=n(), parent_def_sha256="d" * 64)
    rec = lambda old: dict(verdict="PASS", mgd=dict(parent_def_sha256="d" * 64, pin_cut_places=old))
    assert Q.later_pin_cuts(rec(None), later)["mgd"]["pin_cut_places"] is later
    for bad in (None, dict(later, parent_def_sha256="e" * 64), dict(counts=n()), dict(parent_def_sha256="d" * 64)):
        assert Q.later_pin_cuts(rec(None), bad)["mgd"]["pin_cut_places"] is None
    marker = dict(counts=n(**{"marker here": 1}))
    assert Q.later_pin_cuts(rec(marker), later)["mgd"]["pin_cut_places"] is marker


HOLDER = "b" * 64


@pytest.mark.parametrize("case, verdict, says", [
    ("looked", "PASS", "in the direct parent: inner in corex@bbbbbbbbbbbb"), ("no record", "PIN-CUT-WAIT", "inner in corex@bbbbbbbbbbbb has no merged DRC row"),
    ("other sha", "PIN-CUT-WAIT", "has no merged DRC row"), ("marker", "PIN-CUT-WAIT", "does not say"), ("waiting", "PIN-CUT-WAIT", "does not say"),
    ("old row", "PIN-CUT-WAIT", "does not say"), ("other core", "PIN-CUT-WAIT", "does not say"), ("later wait", "PIN-CUT-WAIT", "does not say"),
    ("unknown holder", "PIN-CUT-WAIT", "direct parent not known"), ("two holders", "PIN-CUT-WAIT", "inner in corey@cccccccccccc has no merged DRC row")])
def test_core_inside_another_core_is_settled_by_its_direct_parent(tmp_path, monkeypatch, case, verdict, says):
    sys.path.insert(0, str(Path(M.__file__).resolve().parents[1] / "autopilot"))
    import merged_drc_gate as G
    Q = on_this_machine(monkeypatch, tmp_path / "hub")
    monkeypatch.setenv("OT_PIN_CUT_GAPS", str(table(tmp_path / "t.tsv", core="inner")))
    out = run_dir(tmp_path, db=HOLDER)
    p, m = out / "parent_cells.json", out / "run_meta.json"
    holders = {"inner": ["corex", "corey"] if case == "two holders" else ["corex"]}
    p.write_text(json.dumps(dict(json.loads(p.read_text()), filled={"corex": "g", "inner": "g"}, **({} if case == "unknown holder" else dict(holders=holders)))))
    m.write_text(json.dumps(dict(json.loads(m.read_text()), core_db_sha256={"corex": HOLDER, "corey": "c" * 64, "inner": SHA})))
    res = M.pin_cut_places(out)
    assert res["nested_not_looked_at"] == ["inner"]
    n = lambda **k: dict({"place clean": 0, "marker here": 0, "NOT LOOKED AT": 0}, **k)
    looked = dict(counts=n(**{"place clean": 1}), table_sha256="e" * 64, warnings=[], nested_not_looked_at=[], other_versions=[], places=[dict(core="inner", status="place clean")])
    state = {"marker": dict(looked, counts=n(**{"marker here": 1}), places=[dict(core="inner", status="marker here")]), "waiting": dict(looked, warnings=["x"]),
             "old row": None, "other core": dict(looked, places=[dict(core="another", status="place clean")])}.get(case, looked)
    rec = lambda places, core: dict(verdict="PASS", why="0 new markers", static={core: dict(core_odb_sha256=SHA)}, mgd=dict(parent_def_sha256="d" * 64, pin_cut_places=places))
    U = lambda sha: dict(odb_sha=sha, record="2" * 64, where="h:/" + sha[:3], die="s81", element="e" + sha[:3])
    if case != "no record":
        Q.publish([(U("f" * 64 if case == "other sha" else HOLDER), rec(state, "inner"))])
    if case == "later wait":
        Q.publish([(U(HOLDER), rec(None, "inner"))])
    Q.publish([(U("1" * 64), rec(res, "corex"))])
    ledger = tmp_path / "hub" / "coord" / "lanes" / "MERGED-DRC.tsv"
    row = [r for r in Q.hub_rows() if r[0] == "1" * 64][-1]
    assert row[5] == verdict and says in row[6], row
    assert ("1" * 64 in G.load_gate_passed(str(ledger))) == (verdict == "PASS")
    assert (G.pin_cut_cores(row[6]) is not None) == (verdict == "PASS")


def test_an_empty_cell_names_its_direct_parent_in_older_runs_too():
    cells = dict(filled={"a": "g", "b": "g"}, nested_cells_empty={"a": ["x", "y"], "b": ["y$1"]})
    assert M.nested_holders(cells, {"a"}) == {"b": None, "x": ["a"], "y": None}
    assert M.nested_holders(dict(cells, holders={"b": ["a"], "y": ["b"]}), {"a"}) == {"b": ["a"], "y": ["b"]}


def test_the_layout_names_the_nearest_filled_core_around_each_cell():
    """the lines of merged_gds_drc_pya.py themselves, on a small tree: top > a > (wrap > b$1 > x, y) and top > b; a wrapper that is no core is stepped over"""
    src = (Path(M.__file__).with_name("merged_gds_drc_pya.py")).read_text()
    code = src[src.index("    holders = {}"):src.index("    pins_to_drawing(ly)              # parent BTerms")]
    names, up = ["top", "a", "wrap", "b$1", "x", "y", "b"], {1: [0], 2: [1], 3: [2], 4: [3], 5: [1], 6: [0]}

    class Cell:
        def __init__(self, i):
            self.i, self.name = i, names[i]

        def each_parent_cell(self):
            return up.get(self.i, [])

    class Tree:
        cell = staticmethod(Cell)

        def each_cell(self):
            return [Cell(i) for i in range(len(names))]
    env = dict(ly=Tree(), filled={"a": "g", "b": "g"}, below={"a": ["x", "y"], "b": ["x"]})
    exec("if True:\n" + code, env)
    assert env["holders"] == {"b": ["a"], "x": ["b"], "y": ["a"]}
