"""SHARED-GATES 11-29 (FABLE-FLOW 1.4 P-VISCOV-ROW-NO-WRITER): a measured final-stage probe promotes / admits a DRAFT VIS-COVERAGE row."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402
import lbl_gate as LBL  # noqa: E402

HDR = "# VIS-COVERAGE header\ndie\ttype\tfamily\tvis_lane\trender_paths\tverdict\tcause_class\tstructural_row\trow_status\tupdated\tstage\n"


def table(*rows):
    return HDR + "".join(f"{d}\t{t}\tf\tVIS\t-\t{v}\tc\tsr\t{s}\t11-28\tGRT\n" for d, t, v, s in rows)


TEXT = table(("S81", "ot_s81sl_leaf__t12", "BAD class defects", "DRAFT"), ("S81", "serdes__t12", "-", "PRE-PASS"), ("S81", "keep", "-", "IN-EVENT"),
             ("QC", "ot_s81sl_leaf__t12", "other die", "DRAFT"))
GOOD = {"stage": "grt", "setup_wns_ps": -30.0, "hold_wns_ps": 5.0, "overflow": 0}


def setup_function(_f):
    LBL.reset_cache()


def test_measured_ok_needs_final_stage_numbers():
    assert LBL.measured_ok(GOOD)[0]
    assert not LBL.measured_ok(dict(GOOD, stage="place"))[0]                       # place numbers / proxies never count
    assert not LBL.measured_ok(dict(GOOD, setup_wns_ps=-42.5))[0]
    assert LBL.measured_ok(dict(GOOD, setup_wns_ps=-42.0))[0]
    assert not LBL.measured_ok(dict(GOOD, hold_wns_ps=-1))[0]
    assert not LBL.measured_ok(dict(GOOD, overflow=3))[0]
    assert not LBL.measured_ok(dict(GOOD, setup_wns_ps=None))[0]
    route = dict(GOOD, stage="route", drc=0)
    assert LBL.measured_ok(route)[0]
    assert not LBL.measured_ok(dict(route, drc=2))[0] and not LBL.measured_ok(dict(route, drc=None))[0]
    assert not LBL.measured_ok(dict(route, hold_wns_ps=None))[0]
    signoff = {"checks": {"setup_tt": {"wns_ps": 10}, "hold_ff": {"wns_ps": -99.2, "verdict": "PASS", "port_only_needs_parent": True},
                          "drc": {"count": 0}}}
    assert LBL.measured_ok(signoff)[0]                                              # port-start-only hold miss is deferred (internal hold)
    signoff["checks"]["hold_ff"].pop("port_only_needs_parent")
    assert not LBL.measured_ok(signoff)[0]


def test_check_admits_a_draft_row_on_measured_evidence_only():
    rows = LBL.parse(TEXT)
    assert LBL.check("ot_s81sl_leaf__t12", die="s81", rows=rows)[1] == "LBL-DRAFT"
    refused, code, why = LBL.check("ot_s81sl_leaf__t12", die="s81", rows=rows, measured=GOOD)
    assert not refused and code == "LBL-MEASURED-OK" and "measured" in why
    assert LBL.check("ot_s81sl_leaf__t12", die="s81", rows=rows, measured=dict(GOOD, stage="place"))[0]      # still refused


def test_promote_text_rewrites_only_the_exact_draft_row():
    new, hit = LBL.promote_text(TEXT, "S81", "ot_s81sl_leaf__t12", "grt setup -30.0", "11-29 05:40")
    assert hit == ["ot_s81sl_leaf__t12"]
    old, cur = TEXT.splitlines(), new.splitlines()
    changed = [i for i, (a, b) in enumerate(zip(old, cur)) if a != b]
    assert len(old) == len(cur) and len(changed) == 1                               # one row, comments and every other row byte for byte
    f = cur[changed[0]].split("\t")
    assert f[8] == "PROBE-PASS" and f[9] == "11-29 05:40" and f[10] == "GRT" and "[LBL-PROMOTE 11-29 05:40 measured: grt setup -30.0]" in f[5]
    assert f[5].startswith("BAD class defects ")
    again, hit2 = LBL.promote_text(new, "S81", "ot_s81sl_leaf__t12", "x", "t")
    assert hit2 == [] and again == new                                              # a later state is never rewritten
    _, none = LBL.promote_text(TEXT, "S81", "keep", "x", "t")
    assert none == []                                                               # IN-EVENT stays


def test_promote_file_and_cli_write_through_the_commit_script(tmp_path):
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    (coord / "bin").mkdir()
    (coord / LBL.REL).write_text(TEXT)
    (coord / "bin/coord-commit.sh").write_text('#!/bin/bash\necho "$@" > "$(dirname "$0")/../commit.log"\n')
    ok, msg = LBL.promote_file(str(coord), "S81", "serdes__t12", dict(GOOD, setup_wns_ps=-50), commit=True)
    assert not ok and "setup" in msg and (coord / LBL.REL).read_text() == TEXT         # refused: nothing written
    ev = tmp_path / "ev.json"
    ev.write_text(json.dumps(GOOD))
    rc = LBL.main(["promote", "--die", "S81", "--type", "serdes__t12", "--evidence", str(ev), "--coord", str(coord), "--commit"])
    assert rc == 0
    assert "PROBE-PASS" in (coord / LBL.REL).read_text() and "LBL-PROMOTE S81/serdes__t12" in (coord / "commit.log").read_text()
    assert LBL.check("serdes__t12", die="s81", rows=LBL.parse((coord / LBL.REL).read_text()))[1] == "LBL-PROBE-PASS-OK"
    assert LBL.main(["promote", "--die", "S81", "--type", "serdes__t12", "--evidence", str(ev), "--coord", str(coord)]) == 1   # nothing left to promote


def test_private_run_item_sign_off_goal_runs_on_measured_evidence(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_LBL_GATE", "refuse")                                # TICK-FAST 11-29: advisory unless enforced
    monkeypatch.setattr(LBL, "CACHE", str(tmp_path / "lbl/c.tsv"))
    monkeypatch.setattr(LBL, "load", lambda **k: (LBL.parse(TEXT), "t"))
    sp = {"private": {"lane": "L"}, "die": "s81", "item": "ot_s81sl_leaf__t12", "gen_env": {}}
    assert KW.private_lbl_refusal(sp, "route").startswith("LBL-DRAFT")
    ev = tmp_path / "ev.json"
    ev.write_text(json.dumps(GOOD))
    assert KW.private_lbl_refusal(dict(sp, private={"lane": "L", "lbl_measured": str(ev)}), "route") == ""
    monkeypatch.setenv("OT_LBL_MEASURED", str(ev))
    assert KW.private_lbl_refusal(sp, "route") == ""
    ev.write_text(json.dumps(dict(GOOD, stage="place")))
    assert KW.private_lbl_refusal(sp, "route").startswith("LBL-DRAFT")
    monkeypatch.setenv("OT_LBL_MEASURED", str(tmp_path / "missing.json"))
    assert KW.private_lbl_refusal(sp, "route").startswith("LBL-DRAFT")              # unreadable evidence never admits
