"""MACRO-PLACE-PLAN-FIDELITY 12-15 (COORD; OWNER: no new blocking gates): the report-only plan rows fire on a fixture and
never change the kit verdict or the macro_geometry verdict; a skipped geometry block is said out loud; island_macro_clear
resolves place_macro-by-instance masters through the run's plan."""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_contract as KC  # noqa: E402
import kit_preflight as KP  # noqa: E402
from test_kit_contract import write_kit  # noqa: E402

PLACE = "place_macro -macro_name {u_m} -location {%s %s} -orientation R0 -exact\n"


def _plan(outline=(100.0, 100.0), origin=(40.0, 60.0)):
    ent = dict(inst="u_m", module="m", status="new", outline_um=[20.0, 20.0], origin_um=list(origin),
               track_offset_um=[0.0, 0.0])
    return dict(partition_types=dict(t=dict(outline_um=list(outline), contents=[ent])))


@pytest.fixture
def pkit(tmp_path, monkeypatch):
    """a place_macro-by-instance kit (gen_phys partition form) carrying its own kit_plan.json, macro on plan."""
    monkeypatch.delenv("OT_LAUNCH_PLAN", raising=False)
    monkeypatch.setenv("OT_RELAY_ORIENT", "0")
    kd = write_kit(tmp_path / "kit")
    (kd / "island_ft.json").unlink()
    (kd / "budget.json").write_text(json.dumps(dict(type="t")))
    (kd / "macro_place.tcl").write_text(PLACE % (40, 60))
    (kd / "kit_plan.json").write_text(json.dumps(_plan()))
    old = (kd / "kit_plan.json").stat().st_mtime - 3600
    os.utime(kd / "macro_place.tcl", (old, old))        # gen wrote macro_place.tcl, then kit_wave copied the plan
    return kd


def _rows(kd, **kw):
    return KC.run_all(kd, **kw)


def _move_site(kd, x, y):
    t = (kd / "kit_plan.json").stat().st_mtime - 3600
    (kd / "macro_place.tcl").write_text(PLACE % (x, y))
    os.utime(kd / "macro_place.tcl", (t, t))


def test_rows_are_report_only():
    for name in KC.PLAN_REPORT_CHECKS:
        assert name in KC.CHECKS
        assert name not in KC.TOOL_FAIL_CHECKS and name not in KC.MACRO_GEOMETRY_CHECKS


def test_on_plan_kit_is_clean(pkit):
    r = _rows(pkit)
    assert r["plan_fidelity"]["verdict"] == "PASS", r["plan_fidelity"]
    assert r["plan_fidelity"]["info"]["compared"] == 1
    assert r["plan_frame"]["verdict"] == "PASS", r["plan_frame"]


def test_site_within_generator_envelope_is_not_stale(pkit):
    _move_site(pkit, 40 + 4.32, 60 - 8.64)              # grid snap + pinband: the most gen moves a site
    assert _rows(pkit)["plan_fidelity"]["verdict"] == "PASS"


def test_off_plan_site_fires_and_moves_receipt_covers_it(pkit):
    _move_site(pkit, 40, 20)                             # re-placed 40 um south, no receipt
    row = _rows(pkit)["plan_fidelity"]
    assert row["verdict"] == "FAIL" and row["info"]["report_only"] is True
    assert row["info"]["off_plan"] == 1 and row["info"]["max_off_um"] == 40.0
    assert "place_macro u_m at (40, 20) is 40.000 um off its plan site (40.0000, 60.0000)" in row["errors"][0]
    (pkit / "macro_moves.json").write_text(json.dumps(dict(u_m=dict(x=40.0, y=20.0, orient="R0"))))
    assert _rows(pkit)["plan_fidelity"]["verdict"] == "PASS"


def test_macro_place_newer_than_kit_plan_fires(pkit):
    t = (pkit / "kit_plan.json").stat().st_mtime + 7200
    os.utime(pkit / "macro_place.tcl", (t, t))
    row = _rows(pkit)["plan_fidelity"]
    assert row["verdict"] == "FAIL" and row["info"]["off_plan"] == 0
    assert "macro_place.tcl rewritten 2.0 h after kit_plan.json" in row["errors"][0]


def test_frame_mismatch_fires(pkit):
    (pkit / "kit_plan.json").write_text(json.dumps(_plan(outline=(80.0, 100.0))))
    row = _rows(pkit)["plan_frame"]
    assert row["verdict"] == "FAIL"
    assert row["errors"] == ["DIE_AREA 100 x 100 um != plan outline_um 80 x 100 um (kit_plan.json)"]


def test_run_plan_wins_over_kit_plan(pkit, tmp_path):
    other = tmp_path / "plan_of_record.json"
    other.write_text(json.dumps(_plan(origin=(40.0, 20.0))))
    r = _rows(pkit, plan=other)
    assert r["plan_fidelity"]["verdict"] == "FAIL" and r["plan_fidelity"]["info"]["plan"] == str(other)


def test_no_plan_and_master_form_are_na(pkit):
    (pkit / "kit_plan.json").unlink()
    r = _rows(pkit)
    assert r["plan_fidelity"]["verdict"] == r["plan_frame"]["verdict"] == "NA"


def _preflight(kd, tmp_path, name, *args):
    out = tmp_path / f"{name}.json"
    rc = KP.main([str(kd), "--no-emit", "--out", str(out), *args])
    return rc, json.loads(out.read_text())


def test_report_rows_never_change_any_verdict(pkit, tmp_path, capsys):
    plan = ["--plan", str(pkit / "kit_plan.json")]
    rc0, clean = _preflight(pkit, tmp_path, "clean", *plan)
    capsys.readouterr()
    # the kit is untouched (same geometry); its plan now says another site and another frame, and is older
    (pkit / "kit_plan.json").write_text(json.dumps(_plan(outline=(80.0, 100.0), origin=(40.0, 20.0))))
    t = (pkit / "macro_place.tcl").stat().st_mtime - 7200
    os.utime(pkit / "kit_plan.json", (t, t))
    rc1, stale = _preflight(pkit, tmp_path, "stale", *plan)
    log = capsys.readouterr().out
    assert stale["contract_advisory"]["plan_fidelity"]["verdict"] == "FAIL"
    assert stale["contract_advisory"]["plan_frame"]["verdict"] == "FAIL"
    assert (rc1, stale["verdict"], stale["issues"]) == (rc0, clean["verdict"], clean["issues"])
    assert stale["macro_geometry"]["verdict"] == clean["macro_geometry"]["verdict"]
    assert "KIT_PLAN_FIDELITY STALE (report-only) off_plan=1/1 max_off_um=40.0" in log
    assert "KIT_PLAN_FRAME MISMATCH (report-only) DIE_AREA 100 x 100 um != plan outline_um 80 x 100 um" in log


def test_skipped_geometry_is_said_out_loud(pkit, tmp_path, capsys):
    rc, skipped = _preflight(pkit, tmp_path, "skip")
    log = capsys.readouterr().out
    g = skipped["macro_geometry"]
    assert g["verdict"] == "SKIP" and g["checked"] is False and g["not_checked_short"] == "no plan"
    assert g["not_checked"] == ["clock_entry_clear", "macro_channels", "macro_pin_grid"]
    assert g["not_checked_reason"] == KC.MACRO_PLAN_UNAVAILABLE
    head = [ln for ln in log.splitlines() if ln.startswith("KIT_PREFLIGHT ") and " issues " in ln][0]
    if skipped["verdict"] == "PASS":
        assert head.endswith("(macro geometry NOT CHECKED: no plan)"), head
    else:                                    # the FAIL line keeps its exact form for the log classifiers
        assert head == f"KIT_PREFLIGHT FAIL issues {len(skipped['issues'])}", head
    rc2, checked = _preflight(pkit, tmp_path, "plan", "--plan", str(pkit / "kit_plan.json"))
    log = capsys.readouterr().out
    assert checked["macro_geometry"]["checked"] is True and "not_checked" not in checked["macro_geometry"]
    assert "NOT CHECKED" not in log
    assert (rc2, checked["verdict"], checked["issues"]) == (rc, skipped["verdict"], skipped["issues"])


def test_preflight_pass_line_when_geometry_skipped(pkit, tmp_path, capsys, monkeypatch):
    """the kit verdict is PASS (blocking checks clean) while the geometry is skipped: the PASS line says so."""
    real = KP.check

    def clean(*a, **k):
        rec = real(*a, **k)
        rec.update(issues=[], verdict="PASS")
        return rec
    monkeypatch.setattr(KP, "check", clean)
    rc, rec = _preflight(pkit, tmp_path, "pass")
    log = capsys.readouterr().out
    assert rc == 0 and rec["verdict"] == "PASS" and rec["macro_geometry"]["verdict"] == "SKIP"
    assert "KIT_PREFLIGHT PASS issues 0 (macro geometry NOT CHECKED: no plan)\n" in log


def test_island_macro_clear_resolves_by_instance_masters_through_the_plan(pkit):
    (pkit / "island_ft.json").write_text(json.dumps(dict(arcs=[dict(rect_um=[5.0, 5.0, 25.0, 25.0])])))
    plan = pkit / "kit_plan.json"
    # no plan: the by-instance sites cannot be measured (unchanged)
    assert _rows(pkit)["island_macro_clear"]["errors"] == [KC.MACRO_PLAN_UNAVAILABLE]
    clear = _rows(pkit, plan=plan)["island_macro_clear"]
    assert clear["verdict"] == "PASS" and clear["info"]["mode"] == "static", clear
    (pkit / "island_ft.json").write_text(json.dumps(dict(arcs=[dict(rect_um=[45.0, 65.0, 55.0, 75.0])])))
    over = _rows(pkit, plan=plan)["island_macro_clear"]
    assert over["verdict"] == "FAIL" and "over island rect [45.0, 65.0, 55.0, 75.0]" in over["errors"][0]


def test_hard_core_site_wins_over_contents_entry(pkit):
    """gen_phys.type_macros places a hard_cores inst at its hard_cores site and skips the same inst's contents entry."""
    doc = _plan(origin=(40.0, 0.0))                         # stale contents origin
    doc["partition_types"]["t"]["hard_cores"] = [dict(inst="u_m", module="m", outline_um=[20.0, 20.0],
                                                      origin_um=[40.0, 60.0], track_offset_um=[0.0, 0.0])]
    (pkit / "kit_plan.json").write_text(json.dumps(doc))
    t = (pkit / "kit_plan.json").stat().st_mtime - 3600
    os.utime(pkit / "macro_place.tcl", (t, t))
    assert _rows(pkit)["plan_fidelity"]["verdict"] == "PASS"


def test_mtime_only_against_the_kits_own_plan(pkit, tmp_path):
    """kit_wave's gen preflight (--plan-dir) runs before kit_plan.json is refreshed: no mtime finding then."""
    t = (pkit / "kit_plan.json").stat().st_mtime + 7200
    os.utime(pkit / "macro_place.tcl", (t, t))
    pd = tmp_path / "pd"
    pd.mkdir()
    (pd / "die_plan.json").write_text(json.dumps(_plan()))
    row = _rows(pkit, plan_dir=pd)["plan_fidelity"]
    assert row["verdict"] == "PASS" and "macro_place_newer_than_kit_plan_s" not in row["info"]
    assert _rows(pkit)["plan_fidelity"]["verdict"] == "FAIL"


def test_run_plan_without_this_type_falls_back_to_kit_plan(pkit, tmp_path):
    other = tmp_path / "other.json"
    other.write_text(json.dumps(dict(partition_types=dict(zz=dict(outline_um=[1.0, 1.0])))))
    (pkit / "kit_plan.json").write_text(json.dumps(_plan(outline=(80.0, 100.0))))
    r = _rows(pkit, plan=other)
    assert r["plan_frame"]["verdict"] == "FAIL" and r["plan_frame"]["info"]["plan"] == str(pkit / "kit_plan.json")
    # a plain plan file handed straight to the row is read as a file, not as a dir holding die_plan.json
    assert KC.plan_frame(pkit, pkit / "kit_plan.json")[0]


def test_moves_row_basis_message(pkit):
    _move_site(pkit, 40, 0)
    (pkit / "macro_moves.json").write_text(json.dumps(dict(u_m=dict(x=40.0, y=20.0, orient="R0"))))
    e = _rows(pkit)["plan_fidelity"]["errors"][0]
    assert "off its macro_moves.json site (40.0000, 20.0000)" in e and "no macro_moves.json row" not in e
