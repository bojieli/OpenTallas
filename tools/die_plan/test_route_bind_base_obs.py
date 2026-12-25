"""BASE-OBS-1219 (COORD): route_bind check accepts obstructions the counted base holds IDENTICALLY (design obstructions, e.g. the
11535 M8 blockages of slw_su_l1__clcc9d0155 that base 9ceee1712e8e and the repaired fce4b766627d both hold) and still refuses any
obstruction that is not in the base, a changed one, a missing one, and any obstruction when no base is given."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import route_bind as RB  # noqa: E402
from test_route_bind import odb, sha  # noqa: E402
from test_route_receipt_guard import CLEAN_LOG, digest_equal  # noqa: E402,F401

M8 = ["M8 %d %d %d %d - 0 0" % (1000 * i, 0, 1000 * i + 500, 4320) for i in range(11535)]     # the slw_su_l1 shape: 11535 on M8


def obs_log(lines):
    return "OT_OBSTRUCTIONS %d\nOT_HOOK_BLOCKAGES 0\n" % len(lines) + "".join("OT_OBS %s\n" % x for x in lines)


def runner(db_lines, base_lines, seen=None):
    """fake image: check.tcl -> the written database's obstructions + a clean router check; probe.tcl -> the base's"""
    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        if seen is not None:
            seen.append(sorted(p.name for p in work.iterdir()))
        if (work / "probe.tcl").is_file():
            Path(log).write_text(obs_log(base_lines) + "OT_PROBE_DONE\n")
            return 0
        (work / "check.drc.rpt").write_text("")
        (work / "after.odb").write_text("copy of the database")
        Path(log).write_text(obs_log(db_lines) + CLEAN_LOG + "OT_CHECK_DONE\n")
        return 0
    return run


def world(tmp_path):
    return odb(tmp_path / "rep" / "6_final.odb"), odb(tmp_path / "counted" / "base.odb")


def test_design_obstructions_held_identically_by_the_base_are_accepted_and_recorded(tmp_path, digest_equal):
    p, base = world(tmp_path)
    RB.check_only(p, "img", runner=runner(M8, list(reversed(M8))), mem=8, base_odb=base, base_sha256=sha(base))        # order does not matter
    e = RB.receipts(tmp_path / "rep")[0]
    assert e["obstructions"] == 11535 and e["odb_sha256"] == sha(p)
    d = e["design_obstructions"]
    assert d["count"] == 11535 and d["base_odb_sha256"] == sha(base) and len(d["set_sha256"]) == 64
    assert "design obstructions of the counted base" in e["how"]
    assert RB.fault(tmp_path / "rep", e) is None


def test_the_check_lists_every_obstruction_line(tmp_path, digest_equal):
    """the tcl the image runs prints one OT_OBS line per obstruction (layer, box, instance, flags) in the check and the probe"""
    assert "OT_OBS " in RB.CHECK_TCL and "getObstructions" in RB.CHECK_TCL and "isSlotObstruction" in RB.CHECK_TCL
    assert "OT_OBS " in RB.OBS_PROBE_TCL and RB.OBS_PROBE_TCL.endswith("puts OT_PROBE_DONE\n")


def test_a_new_temporary_obstruction_is_still_refused(tmp_path, digest_equal):
    p, base = world(tmp_path)
    with pytest.raises(ValueError, match=r"1 not in the base, 0 of the base missing"):
        RB.check_only(p, "img", runner=runner(M8 + ["M3 0 0 270 270 - 0 0"], M8), mem=8, base_odb=base, base_sha256=sha(base))
    assert RB.receipts(tmp_path / "rep") == []


def test_a_changed_obstruction_is_refused(tmp_path, digest_equal):
    p, base = world(tmp_path)
    moved = list(M8)
    moved[7] = moved[7].replace("M8 7000 0", "M8 7000 54")
    with pytest.raises(ValueError, match=r"1 not in the base, 1 of the base missing or changed"):
        RB.check_only(p, "img", runner=runner(moved, M8), mem=8, base_odb=base, base_sha256=sha(base))
    assert RB.receipts(tmp_path / "rep") == []


def test_a_missing_base_obstruction_and_a_duplicate_are_refused(tmp_path, digest_equal):
    p, base = world(tmp_path)
    with pytest.raises(ValueError, match=r"0 not in the base, 1 of the base missing"):
        RB.check_only(p, "img", runner=runner(M8[:-1], M8), mem=8, base_odb=base, base_sha256=sha(base))
    with pytest.raises(ValueError, match=r"1 not in the base, 0 of the base missing"):
        RB.check_only(p, "img", runner=runner(M8 + [M8[0]], M8), mem=8, base_odb=base, base_sha256=sha(base))     # same set, one more copy
    assert RB.receipts(tmp_path / "rep") == []


def test_without_a_base_any_obstruction_still_refuses(tmp_path, digest_equal):
    p, _ = world(tmp_path)
    with pytest.raises(ValueError, match=r"holds 11535 obstruction\(s\).*--base-odb"):
        RB.check_only(p, "img", runner=runner(M8, M8), mem=8)
    assert RB.receipts(tmp_path / "rep") == []


def test_a_database_without_obstructions_needs_no_base_probe(tmp_path, digest_equal):
    p, base = world(tmp_path)
    seen = []
    RB.check_only(p, "img", runner=runner([], M8, seen=seen), mem=8, base_odb=base, base_sha256=sha(base))
    e = RB.receipts(tmp_path / "rep")[0]
    assert e["obstructions"] == 0 and "design_obstructions" not in e
    assert not any("probe.tcl" in s for s in seen)


def test_a_base_probe_that_lists_fewer_lines_than_it_counts_is_not_believed(tmp_path, digest_equal):
    p, base = world(tmp_path)

    def run(cmd, log):
        work = Path(next(a.split("source=")[1].split(",")[0] for a in cmd if "target=/w" in a))
        if (work / "probe.tcl").is_file():
            Path(log).write_text("OT_OBSTRUCTIONS 11535\n" + "".join("OT_OBS %s\n" % x for x in M8[:10]) + "OT_PROBE_DONE\n")
            return 0
        return runner(M8, M8)(cmd, log)
    with pytest.raises(RuntimeError, match="listed 10 of 11535"):
        RB.check_only(p, "img", runner=run, mem=8, base_odb=base, base_sha256=sha(base))


@pytest.mark.parametrize("field,old,new", [("instance", " - 0 0", " u_macro_7 0 0"), ("layer", "M8 ", "M7 "), ("slot flag", " - 0 0", " - 1 0"),
                                           ("fill flag", " - 0 0", " - 0 1")])
def test_an_obstruction_changed_only_in_one_field_is_refused(tmp_path, digest_equal, field, old, new):
    """review #384: the comparison is over the whole line: the same box with another instance / layer / flag is not the base's"""
    p, base = world(tmp_path)
    changed = list(M8)
    changed[3] = changed[3].replace(old, new, 1)
    assert changed[3] != M8[3]
    with pytest.raises(ValueError, match=r"1 not in the base, 1 of the base missing or changed"):
        RB.check_only(p, "img", runner=runner(changed, M8), mem=8, base_odb=base, base_sha256=sha(base))
    assert RB.receipts(tmp_path / "rep") == []


def test_a_base_whose_bytes_are_not_the_counted_record_database_is_refused_before_anything_runs(tmp_path, digest_equal):
    """review #384 trust point: a lane-made base holding the repair's own obstructions would pass the set compare; the caller names
    the counted record's database sha and the base must hash to it"""
    p, base = world(tmp_path)
    seen = []
    with pytest.raises(ValueError, match=r"is not the counted record's database"):
        RB.check_only(p, "img", runner=runner(M8, M8, seen=seen), mem=8, base_odb=base, base_sha256="0" * 64)
    assert seen == [] and RB.receipts(tmp_path / "rep") == []


@pytest.mark.parametrize("given", [None, "", "abc", "G" * 64])
def test_a_base_without_a_well_formed_expected_sha_is_refused(tmp_path, digest_equal, given):
    p, base = world(tmp_path)
    with pytest.raises(ValueError, match=r"needs --base-sha256"):
        RB.check_only(p, "img", runner=runner(M8, M8), mem=8, base_odb=base, base_sha256=given)
    assert RB.receipts(tmp_path / "rep") == []


def test_the_receipt_names_the_hashed_base_sha(tmp_path, digest_equal):
    p, base = world(tmp_path)
    RB.check_only(p, "img", runner=runner(M8, M8), mem=8, base_odb=base, base_sha256=sha(base).upper())     # case-insensitive
    assert RB.receipts(tmp_path / "rep")[0]["design_obstructions"]["base_odb_sha256"] == sha(base)


def test_the_cli_passes_base_odb_and_base_sha256_through_to_check_only(monkeypatch, capsys):
    """COORD #384 follow-up: a CLI that dropped --base-sha256 would fail closed silently (every base refused): pin the wiring"""
    got = {}

    def fake(odb, image, docker="sudo docker", **kw):
        got.update(odb=odb, image=image, docker=docker, **kw)
        return "receipt"
    monkeypatch.setattr(RB, "check_only", fake)
    assert RB.main(["check", "--odb", "/r/6_final.odb", "--image", "img", "--base-odb", "/c/base.odb",
                    "--base-sha256", "ab" * 32]) == 0
    assert got["base_odb"] == "/c/base.odb" and got["base_sha256"] == "ab" * 32 and got["odb"] == "/r/6_final.odb"
    got.clear()
    RB.main(["check", "--odb", "/r/6_final.odb", "--image", "img"])
    assert got["base_odb"] is None and got["base_sha256"] is None
