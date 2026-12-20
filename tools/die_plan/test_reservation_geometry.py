"""R25 B6: the M9 / added-layer reservation is judged on the routed database, with stale-stack and empty-map controls"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import signoff as S  # noqa: E402

PADS = dict(pg_pads=10, tap_pads=4, shapes_checked=100, pg_hits=0, tap_hits=0, own_net_excluded=1, first=[])
CHECK = dict(verdict="PASS")


def kit(tmp_path, files=("stack13_kit.json",), top="M9"):
    (tmp_path / "config.mk").write_text("export MAX_ROUTING_LAYER = %s\n" % top)
    for f in files:
        (tmp_path / f).write_text("{}")
    return tmp_path


def scan(**kw):
    return dict(dict(verdict="PASS", die_pads=dict(PADS), tech_top=13, wire_layers={"M9": 3}), **kw)


def test_modes(tmp_path):
    assert S.die_pad_rule(kit(tmp_path)) == "enforce"
    (tmp_path / "stack13_kit.json").unlink()
    assert S.die_pad_rule(tmp_path) == "report"
    (tmp_path / "m9stack.tcl").write_text("# PG stack sites only: no pads over the taps\n")
    assert S.die_pad_rule(tmp_path) == "report"
    for text in ('puts "STACK13 keepout: $n PG stack sites and 263 clock tap pads on M8 M9"', 'puts "M9PADS applied: 4 clock tap pads"',
                 "source /work/s13_keepout.tcl", "# S81B_TAPPADS: M8 / M9 keepout\ns81b_tap_obs"):
        (tmp_path / "m9stack.tcl").write_text(text)
        assert S.die_pad_rule(tmp_path) == "enforce", text
    assert S.die_pad_rule(kit(tmp_path, (), "M7")) is None


def test_good_database_passes_and_reports_what_it_checked(tmp_path):
    got = S.reservation_geometry(kit(tmp_path), CHECK, scan())
    assert got["verdict"] == "PASS" and got["geometry"]["die_pads"]["shapes_checked"] == 100 and got["geometry"]["die_pads"]["own_net_excluded"] == 1


@pytest.mark.parametrize("bad, why", [
    (dict(tech_top=14), "stale stack"),
    (dict(tech_top=9), "stale stack"),
    (dict(die_pads=None), "no pad map"),
    (dict(die_pads=dict(PADS, tap_pads=0)), "nothing to check"),
    (dict(die_pads=dict(PADS, pg_pads=0)), "nothing to check"),
    (dict(die_pads=dict(PADS, tap_hits=1)), "foreign signal metal"),
])
def test_text_pass_does_not_survive_a_bad_database(tmp_path, bad, why):
    got = S.reservation_geometry(kit(tmp_path), CHECK, scan(**bad))
    assert got["verdict"] == "FAIL" and why in got["reason"], got


def test_plain_kit_records_hits_without_a_new_verdict(tmp_path):
    got = S.reservation_geometry(kit(tmp_path, ()), CHECK, scan(die_pads=dict(PADS, tap_hits=3), tech_top=9))
    assert got["verdict"] == "PASS" and got["geometry"]["mode"] == "report" and got["geometry"]["die_pads"]["tap_hits"] == 3
    assert S.reservation_geometry(tmp_path, CHECK, scan(die_pads=None))["geometry"]["die_pads"] == "NOT CHECKED"


def test_report_mode_does_not_fail_the_scan():
    rep = dict(scanner_version=S.SHORT_SCAN_SCANNER_VERSION, shorts=0, shapes=5, stats=dict(wired=5, die_pads=dict(PADS, tap_hits=2)))
    got = S.short_scan_result(rep, 0, die_pads_mode="report")
    assert got["verdict"] == "PASS" and got["die_pads_mark"].startswith("DIE-PAD-HITS pg 0 tap 2") and got["die_pads"]["tap_hits"] == 2
    assert S.short_scan_result(rep, 0, die_pads_mode="enforce")["verdict"] == "FAIL"


def test_no_bays_declared_is_none(tmp_path):
    assert S.run_die_bays(dict(kit=str(kit(tmp_path))), tmp_path) is None


def _bays_kit(tmp_path, with_ref):
    k = tmp_path / "kit"
    b = k / "run/results/asap7/dp_x/base"
    b.mkdir(parents=True)
    (b / "die_bays.tsv").write_text("x0\ty0\tx1\ty1\n1\t2\t3\t4\n")
    (k / "die_spots.tsv").write_text("x0\ty0\tx1\ty1\n1.000\t8.100\t2.620\t8.370\n")
    if with_ref:
        (k / "die_spots_ref.tsv").write_text("x0\ty0\tx1\ty1\n1.000\t8.100\t2.620\t8.370\n")
    odb = tmp_path / "in.odb"
    odb.write_text("x")
    return k, odb


def _run_bays_capture(tmp_path, monkeypatch, with_ref, env_ref=None):
    import json
    k, odb = _bays_kit(tmp_path, with_ref)
    seen = {}

    def fake_call(cmd, shell=False, stdout=None, stderr=None):
        seen["cmd"] = cmd
        out = Path(tmp_path / "out" / "die_bays")
        (out / "check.json").write_text(json.dumps(dict(verdict="PASS", bays=1, bays_with_metal=0, examples=[])))
        return 0

    monkeypatch.setattr(S.subprocess, "call", fake_call)
    if env_ref:
        monkeypatch.setenv("OT_BAYS_REF_LIST", str(env_ref))
    else:
        monkeypatch.delenv("OT_BAYS_REF_LIST", raising=False)
    (tmp_path / "out").mkdir()
    r = S.run_die_bays(dict(kit=str(k), odb=str(odb)), tmp_path / "out")
    return r, seen.get("cmd", "")


def test_signoff_die_bays_passes_the_row_parity_reference_only_when_supplied(tmp_path, monkeypatch):
    r, cmd = _run_bays_capture(tmp_path / "a", monkeypatch, with_ref=False)
    assert r["verdict"] == "PASS" and "BAYS_REF_LIST" not in cmd and "BAYS_SPOTS_LIST=/out/die_spots.tsv" in cmd      # no ref: unchanged sign-off
    r, cmd = _run_bays_capture(tmp_path / "b", monkeypatch, with_ref=True)
    assert "-e BAYS_REF_LIST=/out/die_spots_ref.tsv" in cmd                                                              # the kit's die_spots_ref.tsv
    ext = tmp_path / "ext.tsv"
    ext.write_text("x0\ty0\tx1\ty1\n")
    r, cmd = _run_bays_capture(tmp_path / "c", monkeypatch, with_ref=False, env_ref=ext)
    assert "-e BAYS_REF_LIST=/out/die_spots_ref.tsv" in cmd                                                              # OT_BAYS_REF_LIST
