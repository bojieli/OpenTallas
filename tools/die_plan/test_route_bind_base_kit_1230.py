"""BASE-KIT 12-30 (S81-LINK): route_bind check --base-kit accepts exactly the obstructions of the unit's own pre-route database (flow-log anchored),
after the kit's declared die_bays_off.tcl; one added or removed obstruction, an edited base, a foreign design or a changed hook refuses."""
import hashlib
import json
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_bind as RB  # noqa: E402
from test_route_bind import odb, sha  # noqa: E402
from test_route_receipt_guard import CLEAN_LOG, digest_equal  # noqa: E402,F401

STACK = ["M8 %d 0 %d 4320 - 0 0" % (1000 * i, 1000 * i + 500) for i in range(20)]
BAYS = ["M2 %d 9000 %d 9800 - 0 0" % (5000 * i, 5000 * i + 3000) for i in range(3)]


def obs_log(lines, design):
    return "OT_OBSTRUCTIONS %d\nOT_HOOK_BLOCKAGES 0\nOT_DESIGN %s\n" % (len(lines), design) + "".join("OT_OBS %s\n" % x for x in lines)


@pytest.fixture(autouse=True)
def counted(tmp_path, monkeypatch):
    """the counted list of the host: by default it counts something else"""
    p = tmp_path / "counted_dbs.txt"

    def write(*rows, age_h=0):
        p.write_text("# built %d enabled 1\n" % (time.time() - age_h * 3600) + "".join("%s\t%s\tS81\n" % r for r in rows))
        monkeypatch.setattr(RB, "COUNTED_LIST", str(p))
    write(("0" * 64, "other_unit"))
    return write


def make_kit(tmp_path, grt=None, fp=None, bays=False, hook_text=None, route=None, decl="export POST_DETAIL_ROUTE_TCL"):
    kit = tmp_path / "kit"
    base, logs = kit / "run/results/asap7/dp_x/base", kit / "run/logs/asap7/dp_x/base"
    base.mkdir(parents=True)
    logs.mkdir(parents=True)
    grt = STACK if grt is None else grt
    routed = route if route is not None else [x for x in grt if not (bays and x in BAYS)]
    for (name, stage), lines in zip(RB.KIT_ANCHORS, (grt if fp is None else fp, grt, routed)):
        (base / name).write_text(json.dumps(lines))
        (logs / (stage + ".log")).write_text("Log  Ext  Elapsed/s\n%s      .odb   40   1874 %s\n" % (stage, hashlib.sha1((base / name).read_bytes()).hexdigest()[:20]))
    cfg = "export DESIGN_NAME = x\n"
    if bays:
        cfg += decl + " = /work/ot_post_drt_prehook.tcl\n"
        (kit / "ot_post_drt_prehook.tcl").write_text("# wrapper\nsource /work/post_drt_bays_chain.tcl\n")
        (kit / "post_drt_bays_chain.tcl").write_text("source /work/die_bays_off.tcl\n")
        (kit / "die_bays_off.tcl").write_text(hook_text or (RB.HERE / "die_bays_off.tcl").read_text())
        (base / "die_bays.tsv").write_text("x0_um\ty0_um\n")
    (kit / "config.mk").write_text(cfg)
    return kit


def runner(db_lines, design="x", removes=(), seen=None):
    """fake image: check.tcl -> the checked database; probe.tcl -> the obstruction lines stored in the mounted base (less `removes` when the hook runs)"""
    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        if (work / "probe.tcl").is_file():
            db = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/in/final.odb" in a))
            lines, extra = json.loads(db.read_text()), ""
            if "source /hook/die_bays_off.tcl" in (work / "probe.tcl").read_text():
                if seen is not None:
                    seen.append([a for a in cmd if "target=/hook/" in a or "target=/res/" in a])
                lines = [x for x in lines if x not in removes]
                extra = "OT_DIE_BAYS_OFF obstructions_removed=%d\n" % len(removes)
            Path(log).write_text(extra + obs_log(lines, "x") + "OT_PROBE_DONE\n")
            return 0
        (work / "check.drc.rpt").write_text("")
        (work / "after.odb").write_text("copy of the database")
        Path(log).write_text(obs_log(db_lines, design) + CLEAN_LOG + "OT_CHECK_DONE\n")
        return 0
    return run


def final(tmp_path):
    return odb(tmp_path / "rep" / "6_final.odb")


def check(tmp_path, kit, db_lines, **kw):
    return RB.check_only(final(tmp_path), "img", runner=runner(db_lines, **kw), mem=8, base_kit=kit)


def test_exact_set_of_the_own_kit_is_accepted_and_recorded(tmp_path, digest_equal):
    kit = make_kit(tmp_path)
    check(tmp_path, kit, list(reversed(STACK)))
    e = RB.receipts(tmp_path / "rep")[0]
    d = e["design_obstructions"]
    assert e["obstructions"] == 20 and d["count"] == 20 and d["base_kit"] == str(kit) and d["hook"] is None
    assert d["base_odb"].endswith("5_1_grt.odb") and d["base_odb_sha256"] == sha(Path(d["base_odb"]))
    assert "unit's own kit pre-route database" in e["how"] and RB.fault(tmp_path / "rep", e) is None


@pytest.mark.parametrize("db_lines,match", [(STACK + ["M3 1 1 2 2 - 0 0"], r"1 not in the base, 0 of the base missing"),
                                            (STACK[1:], r"0 not in the base, 1 of the base missing")])
def test_planted_added_or_removed_obstruction_is_refused(tmp_path, digest_equal, db_lines, match):
    with pytest.raises(ValueError, match=match):
        check(tmp_path, make_kit(tmp_path), db_lines)
    assert not RB.receipts(tmp_path / "rep")


def test_declared_bays_hook_is_applied_with_this_trees_copy(tmp_path, digest_equal):
    seen = []
    kit = make_kit(tmp_path, grt=STACK + BAYS, bays=True)
    check(tmp_path, kit, STACK, removes=BAYS, seen=seen)
    d = RB.receipts(tmp_path / "rep")[0]["design_obstructions"]
    assert d["hook"]["removed"] == 3 and d["hook"]["sha256"] == sha(RB.HERE / "die_bays_off.tcl") and d["hook"]["bays_tsv_sha256"]
    assert str(RB.HERE / "die_bays_off.tcl") in seen[0][0] and "die_bays.tsv" in seen[0][1]
    with pytest.raises(ValueError, match=r"3 not in the base"):                      # the bays still on the final database: refused
        check(tmp_path, kit, STACK + BAYS, removes=BAYS)


@pytest.mark.parametrize("make,match", [
    (dict(grt=STACK + ["M3 1 1 2 2 - 0 0"], fp=STACK), "hold different obstructions"),
    (dict(bays=True, hook_text="# mine: remove everything\n"), "is not this tool tree's"),
])
def test_a_base_of_the_callers_own_making_is_refused(tmp_path, digest_equal, make, match):
    with pytest.raises(ValueError, match=match):
        check(tmp_path, make_kit(tmp_path, **make), STACK + ["M3 1 1 2 2 - 0 0"])


def test_edited_database_foreign_design_and_two_bases_are_refused(tmp_path, digest_equal):
    kit = make_kit(tmp_path)
    with pytest.raises(ValueError, match="holds design"):
        check(tmp_path, kit, STACK, design="other")
    (kit / "run/results/asap7/dp_x/base/5_1_grt.odb").write_text(json.dumps(STACK + ["M3 1 1 2 2 - 0 0"]))
    with pytest.raises(ValueError, match="is not the database its flow wrote"):
        check(tmp_path, kit, STACK)
    with pytest.raises(ValueError, match="pass one"):
        RB.check_only(final(tmp_path), "img", runner=runner(STACK), mem=8, base_kit=kit, base_odb=kit / "config.mk", base_sha256="0" * 64)


def test_cli_passes_base_kit_and_prints_the_refusal_code(tmp_path, capsys):
    rc = RB.main(["check", "--odb", str(final(tmp_path)), "--image", "img", "--base-kit", str(tmp_path / "nokit")])
    assert rc == 3 and "ROUTE_BIND REFUSED base-missing" in capsys.readouterr().out


def test_override_export_declaration_is_recognised(tmp_path, digest_equal):
    kit = make_kit(tmp_path, grt=STACK + BAYS, bays=True, decl="override export POST_DETAIL_ROUTE_TCL")
    check(tmp_path, kit, STACK, removes=BAYS)
    assert RB.receipts(tmp_path / "rep")[0]["design_obstructions"]["hook"]["removed"] == 3


def test_a_bays_table_that_removes_more_than_the_router_left_is_refused(tmp_path, digest_equal):
    kit = make_kit(tmp_path, grt=STACK + BAYS, bays=True)
    with pytest.raises(ValueError, match="not those of 5_2_route.odb"):               # an added tsv row also takes a design obstruction
        check(tmp_path, kit, STACK[1:], removes=BAYS + STACK[:1])


def test_a_bays_table_without_a_recognised_removal_is_refused(tmp_path, digest_equal):
    kit = make_kit(tmp_path)
    (kit / "run/results/asap7/dp_x/base/die_bays.tsv").write_text("x0_um\n")
    with pytest.raises(ValueError, match="not recognised"):
        check(tmp_path, kit, STACK)


@pytest.mark.parametrize("row,age_h,match", [(("1" * 64, "x"), 0, "x is COUNTED"), ((None, "other"), 0, "is COUNTED"),
                                             (("1" * 64, "other"), 30, "cannot tell")])
def test_a_counted_unit_or_an_unknown_count_is_refused(tmp_path, digest_equal, counted, row, age_h, match):
    kit = make_kit(tmp_path)
    sha_ = row[0] or sha(kit / "run/results/asap7/dp_x/base/5_1_grt.odb")            # a database of the kit is a counted one
    counted((sha_, row[1]), age_h=age_h)
    with pytest.raises(ValueError, match=match):
        check(tmp_path, kit, STACK)
    assert not RB.receipts(tmp_path / "rep")


def test_counted_by_the_checked_design_name_and_missing_list(tmp_path, digest_equal, counted, monkeypatch):
    kit = make_kit(tmp_path)
    counted(("1" * 64, "real_unit"))
    with pytest.raises(ValueError, match="real_unit is COUNTED"):                     # the kit folder is named something else
        check(tmp_path, kit, STACK, design="s81p_real_unit")
    monkeypatch.setattr(RB, "COUNTED_LIST", str(tmp_path / "nolist"))
    with pytest.raises(ValueError, match="cannot tell"):
        check(tmp_path, kit, STACK)
