"""R100 (1): the "GRT total <= 999" gate of #627 (m11_exception.check_grt_gate) reached only M10-M11 EXCEPTION rows, and after #635 a 124 nm M11 unit needs no exception row, so a NEW counted M11
unit was never gated and no tally file read the overflow.  Now: signoff records the kit's LAST GRT-0096 Total overflow (checks.route_layer.grt_overflow), routed_tier refuses a route with wire
on M11 or above whose overflow is above 999 (not ROUTED, so not counted), and the publish says how many counted M11 rows were read / not read."""
import json
import os
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import routed_tier as RT  # noqa: E402
import stage1_tally as S  # noqa: E402
import signoff as SO  # noqa: E402
from test_routed_tier import ROW, rec as trec  # noqa: E402
from test_stage1_tally import CACHE, by_unit, item, seed_required_ledgers  # noqa: E402


def grt_log(total="12", n=3, extra=""):
    return ("[INFO GRT-0021] Max routing layer: M11\n[INFO GRT-0096] Final congestion report:\nLayer         Resource        Demand        Usage (%)    Max H / Max V / Total Congestion\n"
            "M2     1   2    10.0%    0 /  0 / 0\n" + "Total        279028844       58218827           20.86%             4 /  0 / " + str(total) + "\n" + extra)


def kit(tmp_path, text, name="5_1_grt.log"):
    d = tmp_path / "kit" / "run" / "logs" / "asap7" / "blk" / "base"
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_text(text)
    return tmp_path / "kit"


# ---- signoff: the number
@pytest.mark.parametrize("total", ["0", "12", "999", "1000", "4871"])
def test_the_last_final_report_total_is_the_overflow(tmp_path, total):
    assert SO.grt_final_overflow(kit(tmp_path, grt_log(total))) == int(total)


def test_unread_is_none_never_zero(tmp_path):
    assert SO.grt_final_overflow(tmp_path / "nokit") is None and SO.grt_final_overflow(None) is None
    assert SO.grt_final_overflow(kit(tmp_path / "a", "no report here\n")) is None
    assert SO.grt_final_overflow(kit(tmp_path / "b", "[INFO GRT-0096] Final congestion report:\nno total row\n")) is None
    assert SO.grt_final_overflow(kit(tmp_path / "c", "  [INFO GRT-0096] Final congestion report:\nTotal 1 2 3.0% 0 / 0 / 5\n")) is None      # an indented / quoted copy is no report


def test_only_the_last_report_counts_and_a_later_report_without_a_total_is_unread(tmp_path):
    two = grt_log("5000") + "[INFO GRT-0018] more\n" + grt_log("40")
    assert SO.grt_final_overflow(kit(tmp_path / "a", two)) == 40                                  # a later run closed GRT
    assert SO.grt_final_overflow(kit(tmp_path / "b", grt_log("40") + grt_log("5000"))) == 5000
    assert SO.grt_final_overflow(kit(tmp_path / "c", grt_log("40") + "[INFO GRT-0096] Final congestion report:\nLayer x\n")) is None


def test_the_newest_log_wins_and_a_tmp_log_beats_an_older_final_log(tmp_path):
    k = kit(tmp_path, grt_log("1"))
    d = k / "run/logs/asap7/blk/base"
    old = time.time() - 3600
    os.utime(d / "5_1_grt.log", (old, old))
    (d / "5_1_grt.tmp.log").write_text(grt_log("7777"))
    assert SO.grt_final_overflow(k) == 7777


def test_route_layer_check_records_the_overflow(tmp_path):
    k = kit(tmp_path, grt_log("321"))
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M11\n")
    out = SO.route_layer_check(str(k), {"wire_layers": {"M2": 5, "M11": 3}})
    assert out["verdict"] == "PASS" and out["grt_overflow"] == 321 and out["grt_max_layer"] == "M11"
    assert SO.route_layer_check(str(k), None)["verdict"] == "NA"                                   # no census: not recorded at all (as before)
    k2 = kit(tmp_path / "n", "[INFO GRT-0021] Max routing layer: M11\n")
    (k2 / "config.mk").write_text("export MAX_ROUTING_LAYER = M11\n")
    assert "grt_overflow" not in SO.route_layer_check(str(k2), {"wire_layers": {"M2": 5}})


# ---- routed_tier: the gate
def record(layers, overflow=None):
    r = trec()
    r["checks"]["route_layer"] = {"verdict": "PASS", "max_routing_layer": "M11", "wire_layers": layers}
    if overflow is not None:
        r["checks"]["route_layer"]["grt_overflow"] = overflow
    return r


@pytest.mark.parametrize("layers,overflow,counted", [
    ({"M2": 5, "M11": 3}, 12, True), ({"M2": 5, "M11": 3}, 999, True), ({"M2": 5, "M11": 3}, 1000, False), ({"M2": 5, "M11": 3}, 4871, False),
    ({"M2": 5, "M12": 3}, 1000, False), ({"M2": 5, "M13": 3}, 5000, False),
    ({"M2": 5, "M10": 3}, 5000, True), ({"M2": 5, "M9": 3}, 5000, True),                           # below M11 the gate is not asked (m11_exception's own scope)
    ({"M2": 5, "M11": 3}, None, True)])                                                            # unread is not a refusal here (counted in the publish line)
def test_an_m11_route_with_an_overflow_above_999_is_not_routed(layers, overflow, counted):
    x = RT.classify_record(record(layers, overflow), ROW)
    assert x["routed"] is counted, (layers, overflow, x["reason"])
    if not counted:
        assert "GRT overflow %d" % overflow in x["reason"] and "above the gate 999" in x["reason"] and x["tier"] == RT.NONE
    else:
        assert x["grt_overflow"] == ("" if overflow is None else overflow)


def test_a_counter_credited_row_is_refused_the_same_way():
    x = RT.classify_record(record({"M11": 3}, 2500), ROW, clean=True)
    assert not x["routed"] and x["reason"].startswith("signed off by the counter; not ROUTED: GRT overflow 2500")


@pytest.mark.parametrize("bad", [True, False, -3, 12.5, "1200", None, [], {"x": 1}])
def test_a_malformed_overflow_is_unread_not_a_refusal_and_not_zero(bad):
    r = record({"M11": 3})
    r["checks"]["route_layer"]["grt_overflow"] = bad
    assert RT.grt_overflow(r) is None
    assert RT.classify_record(r, ROW)["routed"] is True


def test_the_gate_constant_is_the_exception_writers_999():
    import m11_exception as X
    assert RT.M11_GRT_GATE == X.M9_FAIL_GATE == 999


# ---- the real publish with a row of a NEW M11 unit (no exception row anywhere)
SHA = {u: c * 64 for u, c in (("core_x", "a"), ("b", "b"), ("c", "c"), ("mod_d", "d"))}


def tiers(tmp_path):
    items = []
    for u, layers, ov in (("core_x", {"M2": 5, "M11": 3}, 12), ("b", {"M2": 5, "M11": 3}, None), ("c", {"M2": 5, "M11": 3}, 1500), ("mod_d", {"M2": 5, "M9": 3}, 5000)):
        row = dict(ROW, element=u, record=__import__("hashlib").sha256(u.encode()).hexdigest())
        x = RT.classify_record(record(layers, ov), row)
        items.append(dict(die="qwen_kvsys", element=u, source="INDEX", routed_evidence=x["routed"], record=x["record"], src="", odb_sha256=SHA[u], wire_top=x.get("wire_top", ""),
                          grt_overflow=x.get("grt_overflow", "")))
    return items


def publish(tmp_path):
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    return by_unit(S.write(tiers(tmp_path), cache, tmp_path, "now"))


def test_the_publish_counts_only_the_gated_m11_rows_and_says_how_many_were_read(tmp_path):
    seed_required_ledgers(tmp_path)
    rows = publish(tmp_path)
    assert [rows[u]["stage1"] for u in ("core_x", "b", "c", "d")] == ["yes", "yes", "no", "yes"]               # the new M11 unit above 999 is NOT counted
    text = (tmp_path / "lanes" / "STAGE1-SUMMARY.txt").read_text()
    line = [ln for ln in text.splitlines() if ln.startswith("GRT GATE")]
    assert len(line) == 1 and "2 counted M11 rows, overflow read on 1 (above 999: 0), NOT read on 1 (KV 1)" in line[0], line


def test_the_gate_line_counts_unread_rows_by_die_and_never_calls_them_clean():
    rows = [dict(die="KV", stage1="yes", wire_top=11, grt_overflow=""), dict(die="KV", stage1="yes", wire_top="12", grt_overflow=40), dict(die="QC", stage1="yes", wire_top=11, grt_overflow=""),
            dict(die="QC", stage1="no", wire_top=11, grt_overflow=""), dict(die="HBM", stage1="yes", wire_top=11, grt_overflow=""), dict(die="KV", stage1="yes", wire_top=10, grt_overflow="")]
    line = S.grt_gate_line(rows)
    assert "3 counted M11 rows, overflow read on 1 (above 999: 0), NOT read on 2 (KV 1, QC 1)" in line and line.endswith("\n")
    assert "0 counted M11 rows" in S.grt_gate_line([]) and "none" in S.grt_gate_line([])


def test_an_alias_credited_member_inherits_the_representatives_overflow():
    rep = dict(die="KV", unit="rep", stage1="yes", basis=S.EVIDENCE, record="r1", odb_sha256="7" * 64, drc_router=0, wire_top=11, grt_overflow=12)
    mem = dict(die="KV", unit="mem", stage1="no", basis="", record="", odb_sha256="", drc_router="")
    out = {r["unit"]: r for r in S.apply_aliases([rep, mem], {("KV", "mem"): "rep"})}
    assert out["mem"]["grt_overflow"] == 12 and out["mem"]["wire_top"] == 11
