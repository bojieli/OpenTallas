"""SAME-ODB 12-05 (ECO-SHORT, COORD): two INDEX rows may share one database hash (auto_export SUPERSEDE-RECORD, main 68ee9b2164f):
S81 gapped wing ot_s81_bfwing__t1, ODB ee06d5df92cb: record 2c87809913eb (NOT SIGNED, held: merged DRC not run) and the complete
SIGNED record 7458e2d025a5.  The count takes the element once, from the SIGNED unheld record, and the evidence hold beside the old
record's directory never reaches the new one, whatever the order of the export ledger."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "fleet", HERE.parent / "die_plan"):
    sys.path.insert(0, str(p))
import count_hourly as C  # noqa: E402

ODB = "ee06d5df92cb" + "0" * 52
OLD = "2c87809913ebd936" + "1" * 48
NEW = "7458e2d025a5c202" + "2" * 48
EL = "ot_s81_bfwing__t1"
OLD_SO = "/W/s1/wing/signoff/signoff.json"
NEW_SO = "/W/s1/wing/signoff_gap40_rt193e/signoff.json"
HOLD = ("epyc8:/W/s1/wing/signoff/\tHOLD\tMERGED-DRC-OPEN (COORD order 12-05): ot_s81_bfwing__t1 record 2c87809913ebd936 instantiates hard "
        "macros and its merged-layout DRC is not run\t2026-12-05\n")
HEAD = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"


def row(rec, unit, so, verdict):
    return "\t".join(["s81", EL, "t", rec, "/archive/s81/%s/6_final.odb" % unit, "/home/x/s81/%s/6_final.odb" % unit, "1", ODB, "", "/archive/s81/%s/signoff.json" % unit,
                      "RTX-FULL-AGI-META", "AUTO-EXPORT-1118 epyc8:%s (spool) R-MINIMAL %s" % (so, verdict)])


ROW_OLD = row(OLD, EL + "__ax_ee06d5df92", OLD_SO, "COUNTED (record verdict NOT SIGNED)")
ROW_NEW = row(NEW, EL + "__ax_ee06d5df92__r7458e2d025", NEW_SO, "SIGNED")


def coord(tmp_path, hold=HOLD):
    (tmp_path / "lanes").mkdir(exist_ok=True)
    (tmp_path / "lanes" / "COUNT-DO-NOT-COUNT.tsv").write_text(hold)
    (tmp_path / "lanes" / "MERGED-DRC.tsv").write_text("\t".join([ODB, NEW, "epyc8:" + NEW_SO.rsplit("/", 1)[0], "s81", EL, "PASS", "in-kit", "2026-12-05"]) + "\n")
    return tmp_path


def ledger(tmp_path, order):
    units = {"old": dict(odb_sha=ODB, host="epyc8", signoff=OLD_SO, record=OLD, state="done", shas={"6_final.v": "v1"}),
             "new": dict(odb_sha=ODB, host="epyc8", signoff=NEW_SO, record=NEW, state="done", shas={"6_final.v": "v1"})}
    p = tmp_path / ("ledger_%s.json" % "_".join(order))
    p.write_text(json.dumps({"units": {"epyc8:%s%s" % (ODB[:12], "" if k == "old" else "#record=" + NEW[:16]): units[k] for k in order}}))
    return p


@pytest.mark.parametrize("order", [("old", "new"), ("new", "old")])
def test_evidence_hold_beside_the_old_record_never_holds_the_new_record_of_the_same_database(tmp_path, order):
    held = C.dnc_held_units(coord(tmp_path), [ROW_OLD, ROW_NEW], ledger=ledger(tmp_path, order))
    assert held == {OLD}


def test_negative_control_a_legacy_ledger_unit_without_a_record_still_places_its_row(tmp_path):
    led = tmp_path / "l.json"
    led.write_text(json.dumps({"units": {"k": dict(odb_sha=ODB, host="epyc8", signoff=OLD_SO, state="done")}}))
    only_old = "\t".join(ROW_OLD.split("\t")[:11] + ["hand export"])            # no src place: the ledger is the only place
    assert C.dnc_held_units(coord(tmp_path), [only_old], ledger=led) == {OLD}


def test_negative_control_a_geometry_hold_takes_both_records_of_the_database(tmp_path):
    geo = ("epyc8:/W/s1/wing/signoff/\tHOLD\tKNOWN-DEFECT[C-ROUTE-DRC-REAL]: real M2 short (record 2c87809913ebd936 / ODB ee06d5df92cb; "
           "export kept)\t2026-12-05\n")
    assert C.dnc_held_units(coord(tmp_path, geo), [ROW_OLD, ROW_NEW], ledger=ledger(tmp_path, ("old", "new"))) == {OLD, NEW}


@pytest.mark.parametrize("order", [("old", "new"), ("new", "old")])
def test_the_element_counts_once_from_the_signed_unheld_record(tmp_path, monkeypatch, order):
    c = coord(tmp_path)
    monkeypatch.setattr(C, "COORD", c)
    monkeypatch.setattr(C, "LEDGER", ledger(tmp_path, order))
    monkeypatch.setattr(C, "HOME", tmp_path)
    (tmp_path / ".local" / "state" / "ot-auto-export").mkdir(parents=True)
    (tmp_path / ".local" / "state" / "ot-auto-export" / "ledger.json").write_text(ledger(tmp_path, order).read_text())
    signed = {NEW: True, OLD: False}
    monkeypatch.setattr(C, "index_record_counts", lambda a, r: signed[r["record"]])
    monkeypatch.setattr(C, "index_record", lambda a, r: dict(generated="2026-12-05T21:02:14+00:00", corners={"tt": {"macro_libs": ["/m/ot_v41_bf16_half_tt.lib"]}}))
    idx = tmp_path / "index.json"
    for rows in ([ROW_OLD, ROW_NEW], [ROW_NEW, ROW_OLD]):
        idx.write_text(json.dumps({"agidock_index_tsv": "\n".join([HEAD] + rows)}))
        got = list(C.archived_index_rows(idx))
        assert [r["record"] for r in got] == [NEW]                         # the held, not-SIGNED record never; the SIGNED one once
        assert C.index_rows(idx) == [("s81", EL, "t")]
        assert C.index_units(idx)[0]["record"] == NEW
        assert C.any_plan_extra({"plans": {}}, C.index_rows(idx)) == 1
    # without the merged-DRC PASS row of this database the new record does not count either (owner 11-30): the gate still gates
    (c / "lanes" / "MERGED-DRC.tsv").write_text("")
    assert list(C.archived_index_rows(idx)) == []


def test_current_plan_credit_uses_the_units_own_record_directory(tmp_path):
    name = "wing__cl12345678"
    cache = {"plans": {"p": {"die": "s81", "plan_types": {name: name}, "signed_types": {}}}}
    led = C.ledger_by_odb(ledger(tmp_path, ("new", "old")))
    assert C.ledger_unit(led, dict(odb_sha=ODB, record=NEW))[1] == NEW_SO and C.ledger_unit(led, dict(odb_sha=ODB, record=OLD))[1] == OLD_SO
    assert C.ledger_unit(led, dict(odb_sha=ODB, record="f" * 64))[1] == ""      # a record the ledger does not know: not another record's directory
    hold = ["epyc8:/W/s1/wing/signoff/"]
    unit = lambda rec, so: dict(die="s81", element=name, kind="t", odb_sha=ODB, record=rec, src="AUTO-EXPORT-1118 epyc8:%s (spool)" % so)
    out, credited = C.credit_archived(cache, [unit(NEW, NEW_SO)], led, [], hold, alias={})
    assert [c[:2] for c in credited] == [("s81", name)] and name in out["plans"]["p"]["signed_types"]
    out, credited = C.credit_archived(cache, [unit(OLD, OLD_SO)], led, [], hold, alias={})
    assert credited == []                                                       # negative control: the held record alone credits nothing
    out, credited = C.credit_archived(cache, [unit(OLD, OLD_SO), unit(NEW, NEW_SO), unit(NEW, NEW_SO)], led, [], hold, alias={})
    assert len(credited) == 1                                                   # once per type


def test_explorer_defect_field_follows_the_same_match(tmp_path):
    f = HERE.parent / "explorer" / "tools" / "record_defects.py"
    if not f.is_file():
        pytest.skip("tools/explorer not in this checkout")
    spec = importlib.util.spec_from_file_location("record_defects", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    tsv = "\n".join([HEAD, ROW_OLD, ROW_NEW])
    held = lambda cd, lines: C.dnc_held_units(cd, lines, ledger=ledger(tmp_path, ("new", "old")))
    lec = HOLD.replace("MERGED-DRC-OPEN (COORD order 12-05):", "KNOWN-DEFECT[C-LEC-PROVEN-DIFF]:")
    got = m.defects(coord(tmp_path, lec), tsv, held, set())
    assert set(got) == {"s81/%s__ax_ee06d5df92" % EL}                           # the evidence defect marks the old unit only
    geo = lec.replace("C-LEC-PROVEN-DIFF]:", "C-ROUTE-DRC-REAL]: short (record 2c87809913ebd936 / ODB ee06d5df92cb)")
    got = m.defects(coord(tmp_path, geo), tsv, held, set())
    assert set(got) == {"s81/%s__ax_ee06d5df92" % EL, "s81/%s__ax_ee06d5df92__r7458e2d025" % EL}


PRIVATE = "epyc8:/W/s1\tHOLD\tCodex private canary, never export \t2026-12-17\n"
CONTROL = "epyc8:/W/s1/wing\tHOLD\tprivate controls only \t2026-12-17\n"
LIFT = (f"{ODB}\t{EL}\tCOORD 2026-12-17 WRITTEN LIFT YES assigned receipt only. VERIFIED-RECORD={NEW} "
        f"VERIFIED-SOURCE=epyc8:{NEW_SO} VERIFIED-DIE=s81\n")


def test_only_exact_private_receipt_released(tmp_path):
    c = coord(tmp_path, PRIVATE + CONTROL)
    lifts = c / "lanes/CODEX-DNC-LIFT.tsv"
    led = ledger(tmp_path, ("new", "old"))

    def held(row=ROW_NEW):
        return C.dnc_held_units(c, [ROW_OLD, row], ledger=led)

    assert held() == {OLD, NEW}
    lifts.write_text(LIFT)
    assert held() == {OLD}
    for row in (ROW_NEW + " epyc8:" + OLD_SO, ROW_NEW.replace(EL, "another"), ROW_NEW.replace("s81", "other"), ROW_NEW.replace(ODB, "a" * 64),
                ROW_NEW.replace(NEW_SO, OLD_SO), ROW_NEW.replace("epyc8", "epyc10")):
        assert held(row) == {OLD, NEW}
    for bad in (LIFT.replace("assigned", "WRITTEN LIFT NO"), LIFT.rstrip() + "\tVERIFIED-RECORD=" + OLD + "\n",
                LIFT + LIFT.replace(NEW, OLD), LIFT.replace("12-17", "12-16"), LIFT.replace("12-17", "13-20"),
                LIFT.replace(NEW, NEW[:12]), LIFT.replace(ODB, ODB[:12]), LIFT.replace("YES", "NO"),
                LIFT.replace(NEW, OLD), LIFT.replace(NEW_SO, OLD_SO), LIFT.replace("epyc8", "epyc10"),
                LIFT + ODB[:12] + "\tname\tWITHDRAWN\n", LIFT.replace("COORD", "UNVERIFIED"),
                LIFT.replace("assigned", "VERIFIED-RECORD=" + OLD)):
        lifts.write_text(bad)
        assert held() == {OLD, NEW}
    lifts.write_text(LIFT)
    for extra in (PRIVATE.replace("12-17", "12-18"), CONTROL.replace("12-17", "02-31"),
                  PRIVATE.replace("private", "KNOWN-DEFECT private"), CONTROL.replace("only", "only defect"),
                  "INDEX:s81/" + EL + "/\tHOLD\tprivate controls only\t2026-12-17\n"):
        coord(tmp_path, PRIVATE + CONTROL + extra)
        assert held() == {OLD, NEW}
    coord(tmp_path, PRIVATE + CONTROL)
    doc = json.loads(led.read_text())
    unit = next(u for u in doc["units"].values() if u["record"] == NEW)
    unit["signoff"] = OLD_SO
    led.write_text(json.dumps(doc))
    assert held() == {OLD, NEW}
    unit.update(signoff=NEW_SO, known_defect=True)
    led.write_text(json.dumps(doc))
    assert held() == {OLD, NEW}
