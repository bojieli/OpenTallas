"""die_fit_row.py (STACK-TOOLS-2 12-19 spec): the verdict function on the real 12-10 DIE-FIT rows, the one-row guarded writer, the round trip through
stage1_tally.die_fit_fits and a DIE-BOUND pin swap through the real publish path (S.write)."""
import gzip
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
import die_fit_row as D  # noqa: E402
import hub_coord  # noqa: E402
import stage1_tally as S  # noqa: E402

HERE = Path(__file__).resolve()
SHA = "5" * 64
OTHER = "6" * 64
PREFIX = "# counted database against the die plan's ports; test header\n" + D.HEADER + "\n"
ODD = "S81\todd\tyes\tno\taaaaaaaaaaaa\tFITS\t0\t0\t0\tkeep  \r this exact byte string  \n"        # a rewrite that normalises whitespace changes it

# REAL rows of lanes/DIE-FIT.tsv (12-10), one per class the file carries.  The pin dump behind each is rebuilt below from the row's own counts
# and examples (the dumps live on the hub); PORT-MISSING has no row in the file (the 12-10 census had none), its fixture is built by hand.
REAL = {
    "FITS": "S81\tcol_h10_r0_p4__t1__pvcc166a6d\tyes\tno\t6ccf2bb2e1d6\tFITS\t0\t0\t0\tplan ports from pin_sites.type_pins (plan_s81_trim_die) vs pin dump, 12-10",
    "PIN-MOVED": "S81\tdsdv_idx_tx_n32\tyes\tyes\t5cf8b78f6ea4\tPIN-MOVED\t0\t0\t3\tvi[215],vi[5],vo[199]",
    "CLOCK-TAP-ONLY": "S81\tslice_station__t12\tyes\tyes\t8480dba3396b\tCLOCK-TAP-ONLY\t0\t4\t0\tclk_t20[0],clk_t21[0],clk_t22[0],clk_t23[0] strap/tap-moved 8",
    "STRAP-OR-TAP-POSITION": "S81\tot_s81sl_leaf__t23\tyes\tno\t54781a9dff48\tSTRAP-OR-TAP-POSITION\t0\t0\t0\tarst_n[0] strap/tap-moved 1",
    "OUTLINE": "S81\tot_s81sl_leaf__t44__clf6cf8492\tyes\tno\t\tOUTLINE\t6277\t33\t91\tplan ports from pin_sites.type_pins (plan_s81_trim_die) vs pin dump, 12-10",
}


def pp(layer="M5", x=0.0, y=0.0, face="E"):
    return [layer, x, y, face]


def _names(prefix, n):
    return ["%s[%d]" % (prefix, i) for i in range(n)]


def fixture_for(real):
    """(plan ports, db pins, bbox, slot) that reproduce the counts and examples of a real row; every other pin matches exactly"""
    f = real.split("\t")
    verdict, miss, taps, moved, examples = f[5], int(f[6]), int(f[7]), int(f[8]), f[9]
    soft_n = int(examples.rsplit("strap/tap-moved ", 1)[1]) if "strap/tap-moved" in examples else 0
    named = [e.split(" ")[0] for e in examples.replace(" strap/tap-moved", " strap/tap-moved").split(",")] if "plan ports" not in examples else []
    ports, db = {}, {}

    def put(name, plan, got):
        ports[name] = plan
        if got is not None:
            db[name] = got
    for i in range(7):                                              # pins that match
        put("ok%d[0]" % i, pp(x=float(i), y=2.0), pp(x=float(i), y=2.0)[:3])
    first = {"PIN-MOVED": moved, "CLOCK-TAP-ONLY": taps}.get(verdict, 0)
    names = (named[:4] if named else [])
    tap_names = [n for n in names if n.startswith("clk")] if verdict == "CLOCK-TAP-ONLY" else []
    mv_names = names if verdict == "PIN-MOVED" else []
    for i in range(moved):
        n = mv_names[i] if i < len(mv_names) else "mv%d[0]" % i
        put(n, pp(x=10.0, y=5.0), ["M5", 10.0, 5.1])               # E face, along-face off by 0.1
    for i in range(taps):
        n = tap_names[i] if i < len(tap_names) else "clk_t%d[0]" % (90 + i)
        put(n, pp(x=1.0, y=1.0), None)
    for i in range(miss):
        put("m%d[0]" % i, pp(x=1.0, y=1.0), None)
    for i in range(soft_n):
        n = names[0] if (verdict == "STRAP-OR-TAP-POSITION" and i == 0) else "sp%d[0]" % i
        put(n, pp(x=3.0, y=3.0, face="x"), ["M5", 9.0, 9.0])
    bbox = [0.0, 0.0, 100.0, 50.0]
    slot = (100.0, 50.0) if verdict != "OUTLINE" else (90.0, 50.0)
    del first
    return {"pins": ports, "errors": []}, db, bbox, slot


@pytest.mark.parametrize("cls", sorted(REAL))
def test_each_real_row_class_reproduces_the_12_10_verdict_counts_and_examples(cls):
    real = REAL[cls]
    ports, db, bbox, slot = fixture_for(real)
    v, miss, tap, moved, soft = D.fit_verdict(ports, db, bbox, slot)
    f = real.split("\t")
    assert (v, len(miss), len(tap), len(moved)) == (f[5], int(f[6]), int(f[7]), int(f[8]))
    if "plan ports" not in f[9]:                                    # the FITS / OUTLINE rows carry a hand-written note, not examples
        assert D.examples(miss, tap, moved, soft) == f[9]
    row = D.row_for(f[0], f[1], f[4].ljust(12, "0") + "0" * 52, f[2], f[3], ports, db, bbox, slot)
    assert row.split("\t")[5:9] == f[5:9] and len(row.split("\t")) == 10


def test_port_missing_by_hand_and_the_decision_order():
    P = {"pins": {"a[0]": pp(), "b[0]": pp(), "clk[0]": pp()}, "errors": []}
    db = {"a[0]": ["M5", 0.0, 0.0]}
    assert D.fit_verdict(P, db, [0, 0, 1, 1], (1.0, 1.0))[0] == "PORT-MISSING"
    # a missing port beats a moved one (a missing port reported as moved is the wrong class)
    P2 = {"pins": {"a[0]": pp(), "b[0]": pp()}, "errors": []}
    v, miss, tap, moved, soft = D.fit_verdict(P2, {"a[0]": ["M5", 0.0, 5.0]}, [0, 0, 1, 1], (1.0, 1.0))
    assert (v, miss, moved) == ("PORT-MISSING", ["b[0]"], ["a[0]"])
    # moved beats tap-only, tap-only beats soft, OUTLINE beats everything
    P3 = {"pins": {"a[0]": pp(), "clk[0]": pp(), "s[0]": pp(face="x")}, "errors": []}
    db3 = {"a[0]": ["M5", 0.0, 5.0], "s[0]": ["M5", 9.0, 9.0]}
    assert D.fit_verdict(P3, db3, [0, 0, 1, 1], (1.0, 1.0))[0] == "PIN-MOVED"
    db3["a[0]"] = ["M5", 0.0, 0.0]
    assert D.fit_verdict(P3, db3, [0, 0, 1, 1], (1.0, 1.0))[0] == "CLOCK-TAP-ONLY"
    del P3["pins"]["clk[0]"]
    assert D.fit_verdict(P3, db3, [0, 0, 1, 1], (1.0, 1.0))[0] == "STRAP-OR-TAP-POSITION"
    assert D.fit_verdict(P3, db3, [0, 0, 1, 1], (5.0, 5.0))[0] == "OUTLINE"
    assert D.fit_verdict(P2, {"a[0]": ["M5", 0.0, 0.0]}, [0, 0, 1, 1], (5.0, 5.0))[0] == "OUTLINE"


def test_not_checked_rules():
    P = {"pins": {"a[0]": pp()}, "errors": []}
    assert D.fit_verdict(P, {}, [0, 0, 1, 1], (1.0, 1.0))[0] == "NOT-CHECKED layout not read"
    assert D.fit_verdict(None, {"a[0]": ["M5", 0, 0]}, [0, 0, 1, 1], (1.0, 1.0))[0] == "NOT-CHECKED no plan ports"
    assert D.fit_verdict({"pins": {"a": pp()}, "errors": ["bad"]}, {"a[0]": ["M5", 0, 0]}, [0, 0, 1, 1], (1.0, 1.0))[0] == "NOT-CHECKED no plan ports"
    assert D.fit_verdict({"pins": {"a": pp()}, "errors": ["interior pins 3"]}, {"a[0]": ["M5", 0, 0]}, [0, 0, 1, 1], (1.0, 1.0))[0] == "FITS"
    assert D.fit_verdict(P, {"a[0]": ["M5", 0, 0]}, [0, 0, 1, 1], (1.0, 1.0), sha=False)[0].startswith("NOT-CHECKED no database")


def one(face, plan, got, layer="M5"):
    return D.fit_verdict({"pins": {"p[0]": [layer] + plan + [face]}, "errors": []}, {"p[0]": ["M5"] + got}, [0, 0, 1, 1], (1.0, 1.0))[0]


@pytest.mark.parametrize("face,along,across", [("E", 1, 0), ("W", 1, 0), ("N", 0, 1), ("S", 0, 1)])
def test_tolerances_at_the_edge_and_the_axis_of_each_face(face, along, across):
    """along-face 0.0025 ok / 0.0026 moved; across-face 1.0 ok / 1.01 moved; the along axis is y for E/W and x for N/S"""
    def got(d_along, d_across):
        v = [0.0, 0.0]
        v[along] += d_along
        v[across] += d_across
        return v
    assert one(face, [0.0, 0.0], got(0.0025, 0.0)) == "FITS"
    assert one(face, [0.0, 0.0], got(0.0026, 0.0)) == "PIN-MOVED"
    assert one(face, [0.0, 0.0], got(0.0, 1.0)) == "FITS"
    assert one(face, [0.0, 0.0], got(0.0, 1.01)) == "PIN-MOVED"
    assert one(face, [0.0, 0.0], got(0.0, 0.5)) == "FITS"               # well inside across: the swapped axis would call this moved only along
    assert one(face, [0.0, 0.0], got(0.0, 0.0), layer="M6") == "PIN-MOVED"      # a layer change is a move
    assert one(face, [0.0, 0.0], got(0.0, 0.0)) == "FITS"


def test_outline_tolerance():
    P = {"pins": {"a[0]": pp()}, "errors": []}
    db = {"a[0]": ["M5", 0.0, 0.0]}
    assert D.fit_verdict(P, db, [0, 0, 100.009, 50], (100.0, 50.0))[0] == "FITS"
    assert D.fit_verdict(P, db, [0, 0, 100.011, 50], (100.0, 50.0))[0] == "OUTLINE"
    assert D.fit_verdict(P, db, [0, 0, 100, 50.011], (100.0, 50.0))[0] == "OUTLINE"


@pytest.mark.parametrize("unit, built, slot", [("kv3_io_ft", (1200.96, 1036.8), (3741.12, 1036.8)), ("kv3_io_ft_v1", (1278.72, 1036.8), (3818.88, 1036.8))])
def test_a_block_without_a_slot_line_is_not_checked_and_never_fits(tmp_path, capsys, unit, built, slot):
    """COORD 12-26: both got FITS because their slot lines are commented out"""
    P, db = {"pins": {"a[0]": pp()}, "errors": []}, {"a[0]": ["M5", 0.0, 0.0]}
    v = D.fit_verdict(P, db, [0, 0, *built], None)
    assert v[0] == "NOT-CHECKED no slot outline for this block"
    assert D.fit_verdict(P, db, [0, 0, *built], slot)[0] == "OUTLINE"               # with today's slot line the misfit is seen
    assert D.fit_verdict(P, {"b[0]": ["M5", 0, 0]}, [0, 0, *built], None)[0].startswith("NOT-CHECKED") and D.fit_verdict(P, {"b[0]": ["M5", 0, 0]}, [0, 0, *built], None)[1] == ["a[0]"]
    # through the command line: a slot list that names other blocks only; no row in a dry run, none with --write
    pf, qf, tf, sf, ff = make(tmp_path)
    sf.write_text("# KV u plan row unknown: no slot compared\nKV\tsomebody_else\t10.0\t5.0\tp\n")
    before = ff.read_bytes()
    for extra in ((), ("--write",)):
        assert D.main(args(pf, qf, tf, sf, ff, *extra)) == 2 and "NOT-CHECKED no slot outline" in capsys.readouterr().err
    assert ff.read_bytes() == before


def test_the_read_only_report_names_a_fits_without_a_slot_line(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path)
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    sf.write_text("KV\tsomebody_else\t10.0\t5.0\tp\n")
    capsys.readouterr()
    assert D.main(["stale", "--file", str(ff), "--slot-outlines", str(sf), "--ports", "KV=%s" % pf]) == 0
    assert "FITS-NO-SLOT KV u db 555555555555" in capsys.readouterr().out


def test_clock_tap_regex_is_anchored_and_narrow():
    def v(name):
        return D.fit_verdict({"pins": {name: pp()}, "errors": []}, {"zz[0]": ["M5", 0, 0]}, [0, 0, 1, 1], (1.0, 1.0))[0]
    for ok in ("ck_t18[0]", "clk[0]", "clk_c3[0]", "ck[0]", "clk_t7"):
        assert v(ok) == "CLOCK-TAP-ONLY", ok
    for bad in ("clkx[0]", "ck_x18[0]", "myclk[0]", "clk_t18[1]", "clk_t[0]", "clk_t18x[0]"):
        assert v(bad) == "PORT-MISSING", bad


def test_names_without_an_index_normalise():
    P = {"pins": {"a": pp(), "b[0]": pp()}, "errors": []}
    assert D.fit_verdict(P, {"a[0]": ["M5", 0.0, 0.0], "b": ["M5", 0.0, 0.0]}, [0, 0, 1, 1], (1.0, 1.0))[0] == "FITS"


# ------------------------------------------------------------------ the CLI and the writer
def tally_text(*rows):
    head = "die\tunit\tkind\tstage1\tbasis\tsigned\toutline\trecord\todb_sha256\tdrc_router\n"
    return head + "".join("%s\t%s\ttype\t%s\tEVIDENCE\t%s\t\t%s\t%s\t0.0\n" % (d, u, s1, sg, "1" * 64, sha) for d, u, s1, sg, sha in rows)


def make(tmp_path, verdict_ports=None, sha=SHA, dump_over=None, fit_text=None, tally=None, name="u"):
    d = tmp_path / "in"
    d.mkdir(parents=True, exist_ok=True)
    ports = verdict_ports or {"pins": {"a[0]": pp(), "b": pp(face="N")}, "errors": []}
    pf = d / "ports.json.gz"
    with gzip.open(pf, "wt") as fh:
        json.dump({name: ports}, fh)
    dump = {"sha": sha, "pins": {"a[0]": ["M5", 0.0, 0.0], "b[0]": ["M5", 0.0, 0.0]}, "bbox": [0.0, 0.0, 10.0, 5.0], "error": None}
    dump.update(dump_over or {})
    qf = d / "pins.json"
    qf.write_text(json.dumps(dump))
    tf = d / "tally.tsv"
    tf.write_text(tally if tally is not None else "# tally\n" + tally_text(("KV", name, "yes", "no", SHA)))
    sf = d / "slots.tsv"
    sf.write_text("# die unit w h\nKV\t%s\t10.0\t5.0\tplan.json\n" % name)
    ff = d / "DIE-FIT.tsv"
    ff.write_text(PREFIX + ODD + "KV\tother\tyes\tno\tbbbbbbbbbbbb\tPIN-MOVED\t0\t0\t2\tx[0],y[0]\n" if fit_text is None else fit_text, newline="")
    return pf, qf, tf, sf, ff


def args(pf, qf, tf, sf, ff, *extra, sha=SHA, unit="u"):
    return ["KV", unit, sha, "--ports", str(pf), "--pins", str(qf), "--tally", str(tf), "--slot-outlines", str(sf), "--file", str(ff)] + list(extra)


def h(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def test_dry_run_prints_the_row_and_the_diff_and_the_file_stays_identical(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path)
    before = ff.read_bytes()
    assert D.main(args(pf, qf, tf, sf, ff)) == 0
    out = capsys.readouterr().out
    assert "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\t" in out and "+KV\tu\tyes\tno\t555555555555\tFITS" in out and "DRY RUN" in out
    assert ff.read_bytes() == before
    assert [p.name for p in ff.parent.iterdir() if "bak" in p.name] == []


def test_write_appends_exactly_one_line_and_leaves_every_other_byte(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path)
    before = ff.read_bytes()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    after = ff.read_bytes()
    assert after.startswith(before) and hashlib.sha256(after[:len(before)]).hexdigest() == hashlib.sha256(before).hexdigest()
    added = after[len(before):].decode()
    assert added.count("\n") == 1 and added.startswith("KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\t") and added.endswith("\n")
    baks = [p for p in ff.parent.iterdir() if ".bak-" in p.name]
    assert len(baks) == 1 and baks[0].read_bytes() == before
    assert ODD.encode() in after                                    # the odd row survived byte for byte


def test_header_less_or_wrong_header_file_is_refused_and_not_touched(tmp_path, capsys):
    for text in ("", "# only a comment\n", "die\tunit\n" + ODD, PREFIX.replace("verdict", "verdikt") + ODD, ODD):
        pf, qf, tf, sf, ff = make(tmp_path, fit_text=text)
        assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2
        assert "header" in capsys.readouterr().err and ff.read_bytes() == text.encode()
    assert not any(".bak-" in p.name for p in (tmp_path / "in").iterdir())


def test_a_torn_last_row_and_a_missing_file_are_refused(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path, fit_text=PREFIX + "KV\tz\tyes\tno\tcccccccccccc")
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "newline" in capsys.readouterr().err
    ff.unlink()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2


def _set_ports(pf, ports, name="u"):
    with gzip.open(pf, "wt") as fh:
        json.dump({name: ports}, fh)


MISSING_PORTS = {"pins": {"a[0]": pp(), "b": pp(face="N"), "c[0]": pp(x=3.0)}, "errors": []}      # the dump has no c[0]: not FITS


def test_a_second_row_for_the_same_unit_and_db_needs_another_plan_sha(tmp_path, capsys):
    """PLAN-SUPERSEDE: the same unit + db + plan stays refused (write and dry run), a row of ANOTHER plan sha is appended, the old line is never touched"""
    pf, qf, tf, sf, ff = make(tmp_path)
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    first = ff.read_bytes()
    capsys.readouterr()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "already exists" in capsys.readouterr().err        # identical unit + db + plan
    assert D.main(args(pf, qf, tf, sf, ff)) == 2
    assert ff.read_bytes() == first
    _set_ports(pf, {"pins": {"a[0]": pp(), "b": pp(face="N"), "z[0]": pp(x=9.0)}, "errors": []})                   # another plan; the dump lacks z[0]
    dump = json.loads(qf.read_text()); dump["pins"]["z[0]"] = ["M5", 9.0, 0.0]; qf.write_text(json.dumps(dump))     # ... but now has it: FITS on the new plan
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    after = ff.read_bytes()
    assert after.startswith(first) and after.count(b"\n") == first.count(b"\n") + 1                               # append only, every old byte kept
    rows = [ln for ln in after.decode().split("\n") if ln.startswith("KV\tu\t")]
    assert len(rows) == 2 and D.row_plan(rows[0]) != D.row_plan(rows[1])
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2                                                          # and that plan again is refused


def test_a_row_without_a_plan_sha_gives_way_to_any_plan_but_never_to_a_planless_one(tmp_path, capsys):
    old = "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tplan ports vs pin dump (die_fit_row)\n"
    pf, qf, tf, sf, ff = make(tmp_path, fit_text=PREFIX + old)
    before = ff.read_bytes()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0                                                          # the new row names a plan, the old one none
    assert ff.read_bytes().startswith(before)
    with pytest.raises(D.Refused):                                                                                   # a new row with no plan sha cannot differ from anything
        D.check_append(ff.read_text(), "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tx")
    with pytest.raises(D.Refused):
        D.check_append(PREFIX + old, "KV\tu\tyes\tno\t555555555555\tMISSING\t1\t0\t0\tx")


def test_a_planless_new_row_is_refused_when_an_older_row_has_a_plan_sha(tmp_path):
    with_plan = "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tplan ports vs pin dump (die_fit_row) plan=aaaaaaaaaaaa\n"
    text = PREFIX + with_plan
    with pytest.raises(D.Refused):
        D.check_append(text, "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tx")                       # no plan sha: nothing to tell it from the older row
    D.check_append(text, "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tx plan=bbbbbbbbbbbb")          # another plan sha is fine
    with pytest.raises(D.Refused):
        D.check_append(text, "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tx plan=aaaaaaaaaaaa")      # the same one is not


def test_append_row_rechecks_under_the_lock_when_the_file_gained_the_row_after_the_dry_run(tmp_path):
    """race: the dry-run check passes, another writer appends the same key and plan, then the write must refuse and leave that file as the other writer left it"""
    ff = tmp_path / "DIE-FIT.tsv"
    ff.write_text(PREFIX)
    row = "KV\tu\tyes\tno\t555555555555\tFITS\t0\t0\t0\tx plan=aaaaaaaaaaaa"
    D.check_append(ff.read_text(), row)                                                                           # the dry run is clean
    ff.write_text(PREFIX + row + "\n")                                                                           # the other writer lands first
    before = ff.read_bytes()
    with pytest.raises(D.Refused):
        D.append_row(ff, row)
    assert ff.read_bytes() == before


def test_a_fits_turning_not_fits_is_written_and_reported_loudly_and_the_newest_row_decides(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path)
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    capsys.readouterr()
    _set_ports(pf, MISSING_PORTS)
    assert D.main(args(pf, qf, tf, sf, ff)) == 0                                                                     # the dry run reports it too
    assert "VERDICT CHANGE" in capsys.readouterr().err
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    err = capsys.readouterr().err
    assert "VERDICT CHANGE KV u db 555555555555: FITS -> " in err
    assert ("KV", "u", "555555555555") not in S.die_fit_fits(ff)                                                                               # old FITS + new not-FITS = not FITS
    # the reverse: not FITS, then a FITS row of another plan = FITS again
    _set_ports(pf, {"pins": {"a[0]": pp(), "b": pp(face="N"), "q": pp(face="N", x=1.0)}, "errors": []})
    dump = json.loads(qf.read_text()); dump["pins"]["q[0]"] = ["M5", 1.0, 0.0]; qf.write_text(json.dumps(dump))
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    assert "VERDICT CHANGE" not in capsys.readouterr().err
    assert ("KV", "u", "555555555555") in S.die_fit_fits(ff)


def test_the_stale_report_judges_only_the_newest_row_of_a_key(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path)
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    _set_ports(pf, MISSING_PORTS)
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    capsys.readouterr()
    assert D.main(["stale", "--file", str(ff), "--slot-outlines", str(sf), "--ports", "KV=%s" % pf]) == 0
    out = capsys.readouterr().out
    assert "STALE" not in out and "MISSING" in out                                  # the superseded FITS row is not reported as a stale FITS


def test_not_checked_is_never_a_row(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path, verdict_ports={"pins": {}, "errors": []})
    before = ff.read_bytes()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "NOT-CHECKED" in capsys.readouterr().err
    assert D.main(args(pf, qf, tf, sf, ff)) == 2
    assert ff.read_bytes() == before
    with pytest.raises(D.Refused):                                  # the writer itself refuses it as well
        D.append_row(ff, "KV\tu\tyes\tno\t555555555555\tNOT-CHECKED layout not read\t0\t0\t0\tx")
    with pytest.raises(D.Refused):
        D.append_row(ff, "KV\tu\tyes\tno\t555555555555\t\t0\t0\t0\tx")
    assert ff.read_bytes() == before


def test_two_writers_serialise_on_the_file_lock(tmp_path):
    """a writer waits while another holds the flock, then lands; two writers of different keys both land, of the same key exactly one"""
    import fcntl
    pf, qf, tf, sf, ff = make(tmp_path)
    before = ff.read_bytes()
    code = "import sys; sys.path.insert(0, %r); import die_fit_row as D; sys.exit(D.main(sys.argv[1:]))" % str(HERE.parent)
    cmd = [sys.executable, "-I", "-c", code] + args(pf, qf, tf, sf, ff, "--write")
    with open(ff, "rb") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(1.0)
        assert p.poll() is None and ff.read_bytes() == before        # blocked on the lock, nothing written
        fcntl.flock(held, fcntl.LOCK_UN)
    out, err = p.communicate(timeout=60)
    assert p.returncode == 0, err
    assert ff.read_bytes().count(b"555555555555\tFITS") == 1
    # two concurrent processes, one key: one row, one refusal; two keys: two rows
    ff.write_bytes(before)
    ps = [subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(4)]
    rcs = sorted(q.wait(timeout=60) for q in ps)
    assert rcs == [0, 2, 2, 2] and ff.read_bytes().count(b"555555555555\tFITS") == 1
    ff.write_bytes(before)
    t2 = tmp_path / "t2.tsv"
    t2.write_text("# tally\n" + tally_text(("KV", "u", "yes", "no", SHA), ("KV", "u2", "yes", "no", SHA)))
    pf2, qf2, _, sf2, _ = make(tmp_path / "x2")
    cmds = [[sys.executable, "-I", "-c", code] + args(pf, qf, tf, sf, ff, "--write")]
    # second unit: its own ports/slot, same tally
    (tmp_path / "in" / "ports2.json").write_text(json.dumps({"u2": {"pins": {"a[0]": pp()}, "errors": []}}))
    sf.write_text(sf.read_text() + "KV\tu2\t10.0\t5.0\tplan.json\n")
    tf.write_text("# tally\n" + tally_text(("KV", "u", "yes", "no", SHA), ("KV", "u2", "yes", "no", SHA)))
    cmds.append([sys.executable, "-I", "-c", code, "KV", "u2", SHA, "--ports", str(tmp_path / "in" / "ports2.json"), "--pins", str(qf), "--tally", str(tf),
                 "--slot-outlines", str(sf), "--file", str(ff), "--write"])
    ps = [subprocess.Popen(c, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for c in cmds]
    assert [q.wait(timeout=60) for q in ps] == [0, 0]
    assert ff.read_bytes().count(b"\tFITS\t0\t0\t0\t") == 3          # ODD plus the two new rows
    assert ff.read_bytes().startswith(before)


def test_a_writer_that_passed_its_dry_check_is_refused_when_the_row_landed_while_it_waited_for_the_lock(tmp_path):
    """two processes, deterministic: B's pre-check sees no row and B blocks on the flock; the other writer appends B's row meanwhile; B must refuse (red without the check under the lock)"""
    import fcntl
    pf, qf, tf, sf, ff = make(tmp_path)
    code = "import sys; sys.path.insert(0, %r); import die_fit_row as D; sys.exit(D.main(sys.argv[1:]))" % str(HERE.parent)
    cmd = [sys.executable, "-I", "-c", code] + args(pf, qf, tf, sf, ff, "--write")
    dry = subprocess.run([sys.executable, "-I", "-c", code] + args(pf, qf, tf, sf, ff), capture_output=True, text=True, timeout=60)
    assert dry.returncode == 0
    row = [ln for ln in dry.stdout.split("\n") if ln.startswith("KV\tu\t")][0]
    with open(ff, "r+b") as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        time.sleep(1.0)
        assert p.poll() is None                                    # B passed its own check and waits on the lock
        held.seek(0, 2)
        held.write((row + "\n").encode())                          # the other writer lands the same row
        held.flush()
        fcntl.flock(held, fcntl.LOCK_UN)
    out, err = p.communicate(timeout=60)
    assert p.returncode == 2 and "already exists" in err.decode()
    assert ff.read_bytes().count(b"555555555555\tFITS") == 1


def test_refusals_dump_of_another_sha_error_not_in_tally_unreadable(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path, dump_over={"sha": OTHER})
    before = ff.read_bytes()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "is of database" in capsys.readouterr().err
    pf, qf, tf, sf, ff = make(tmp_path, dump_over={"error": "no such odb"})
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "has an error: no such odb" in capsys.readouterr().err
    pf, qf, tf, sf, ff = make(tmp_path, tally="# t\n" + tally_text(("KV", "u", "yes", "no", OTHER), ("KV", "v", "yes", "no", SHA), ("QC", "u", "yes", "no", SHA)))
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "neither the tally" in capsys.readouterr().err
    pf, qf, tf, sf, ff = make(tmp_path, dump_over={"pins": {}})
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "layout was not read" in capsys.readouterr().err
    pf, qf, tf, sf, ff = make(tmp_path)
    for bad in ([str(tmp_path / "nope.json")], ):
        a = args(pf, qf, tf, sf, ff, "--write")
        a[a.index("--pins") + 1] = bad[0]
        assert D.main(a) == 2 and "cannot read" in capsys.readouterr().err
    a = args(pf, qf, tf, sf, ff, "--write")
    a[a.index("--ports") + 1] = str(tmp_path / "nope.json.gz")
    assert D.main(a) == 2
    assert D.main(args(pf, qf, tf, sf, ff, "--write", sha="abc")) == 2                 # not 64 hex
    assert D.main(args(pf, qf, tf, sf, ff, "--write", unit="zz")) == 2                 # not in the tally
    assert ff.read_bytes() == before


def cand_text(*rows):
    return "# t die\tunit\tcounted record\tcandidate record\tcandidate database\ttier\tgenerated\n" + "".join(
        "%s\t%s\t%s\t%s\t%s\tt\t1\n" % (d, u, "1" * 64, "2" * 64, sha) for d, u, sha in rows)


def test_an_uncounted_candidate_is_accepted_from_candidates_waiting_and_only_for_its_die_and_unit(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path, tally="# t\n" + tally_text(("KV", "u", "yes", "no", OTHER)))     # the tally counts another database of the unit
    cf = tmp_path / "in" / "CANDIDATES-WAITING.tsv"
    before = ff.read_bytes()
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 2 and "neither the tally" in capsys.readouterr().err
    for rows in ((("KV", "u", OTHER),), (("QC", "u", SHA),), (("KV", "v", SHA),), ()):          # another sha / die / unit, or nothing: refused
        cf.write_text(cand_text(*rows))
        assert D.main(args(pf, qf, tf, sf, ff, "--write", "--candidates", str(cf))) == 2, rows
        assert ff.read_bytes() == before
    cf.write_text(cand_text(("KV", "u", SHA)))
    assert D.main(args(pf, qf, tf, sf, ff, "--write", "--candidates", str(cf))) == 0
    assert "KV\tu\tno\tno\t555555555555\tFITS\t" in ff.read_text()                           # uncounted: stage1 no, signed no


def test_an_uncounted_candidate_is_accepted_from_the_archive_index_by_die_and_element(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path, tally="# t\n")
    ix = tmp_path / "in" / "index.json"

    def index(die, el, sha):
        ix.write_text(json.dumps({"agidock_index_tsv": "die\telement\trecord\todb_sha256\n%s\t%s\t%s\t%s\n" % (die, el, "2" * 64, sha)}))
    before = ff.read_bytes()
    for die, el, sha in (("qwen_kvsys", "u", OTHER), ("qwen_compute", "u", SHA), ("qwen_kvsys", "v", SHA)):
        index(die, el, sha)
        assert D.main(args(pf, qf, tf, sf, ff, "--write", "--index", str(ix))) == 2
        assert ff.read_bytes() == before
    index("qwen_kvsys", "u", SHA)
    assert D.main(args(pf, qf, tf, sf, ff, "--write", "--index", str(ix))) == 0
    assert "KV\tu\tno\tno\t555555555555\tFITS\t" in ff.read_text()
    assert D.main(args(pf, qf, tf, sf, ff, "--index", str(tmp_path / "nope.json"))) == 2


def test_a_core_face_pin_off_position_is_moved_as_in_fitcmp_not_soft():
    """the spec says core-face differences are soft; fitcmp.py (kept as is) calls them moved: pinned here so a change is deliberate"""
    assert one("core", [0.0, 0.0], [0.0, 1.5]) == "PIN-MOVED"
    assert one("x", [0.0, 0.0], [0.0, 1.5]) == "STRAP-OR-TAP-POSITION"


def test_write_needs_the_slot_outlines_and_a_dry_run_notes_without(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path)
    a = args(pf, qf, tf, sf, ff, "--write")
    i = a.index("--slot-outlines")
    del a[i:i + 2]
    before = ff.read_bytes()
    assert D.main(a) == 2 and "--slot-outlines" in capsys.readouterr().err and ff.read_bytes() == before


def test_the_outline_decides_through_the_cli(tmp_path, capsys):
    pf, qf, tf, sf, ff = make(tmp_path, dump_over={"bbox": [0.0, 0.0, 11.0, 5.0]})
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    assert "555555555555\tOUTLINE\t" in ff.read_text()


# ------------------------------------------------------------------ round trip and the real publish path
def test_round_trip_die_fit_fits_and_slotcheck_columns(tmp_path):
    pf, qf, tf, sf, ff = make(tmp_path)
    assert S.die_fit_fits(ff) == set() or ("KV", "u", "555555555555") not in S.die_fit_fits(ff)
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    assert ("KV", "u", "555555555555") in S.die_fit_fits(ff)
    assert ("KV", "other", "bbbbbbbbbbbb") not in S.die_fit_fits(ff)             # PIN-MOVED rows are not FITS
    # slotcheck.py (hub-local) reads  die,u,s1,sg,db,v = f[:6]  of every non-comment line after the header
    fit = [ln.split("\t") for ln in ff.read_text().split("\n") if ln and not ln.startswith("#")][1:]
    die, u, s1, sg, db, v = fit[-1][:6]
    assert (die, u, s1, sg, db, v) == ("KV", "u", "yes", "no", "555555555555", "FITS")
    # a PIN-MOVED row written by the tool is readable too and is not FITS
    pf, qf, tf, sf, ff = make(tmp_path / "m", dump_over={"pins": {"a[0]": ["M5", 0.0, 3.0], "b[0]": ["M5", 0.0, 0.0]}})
    assert D.main(args(pf, qf, tf, sf, ff, "--write")) == 0
    assert ("KV", "u", "555555555555") not in S.die_fit_fits(ff) and "\tPIN-MOVED\t0\t0\t1\ta[0]" in ff.read_text()


X, Y = "7" * 64, "8" * 64
CACHE = {"plans": {"p": {"die": "qwen_kvsys", "plan_types": {"a": None}, "signed_types": {"a": []}, "abutment_credited": {}, "designs": {}, "signed_designs": {}}}}


def _seed(coord):
    lanes = Path(coord) / "lanes"
    lanes.mkdir(parents=True, exist_ok=True)
    for name in hub_coord.REQUIRED_LEDGERS:
        if not (lanes / name).exists():
            (lanes / name).parent.mkdir(parents=True, exist_ok=True)
            (lanes / name).write_text("# seeded by the test: %s\n" % name)
    return lanes


def _item(record, sha, gen):
    return dict(die="qwen_kvsys", element="a", source="INDEX", routed_evidence=True, record=record, src="", odb_sha256=sha, generated=gen)


@pytest.mark.parametrize("with_row", [True, False])
def test_a_die_bound_pin_swaps_only_with_the_row_this_tool_wrote(tmp_path, capsys, with_row):
    """the publish path of #403 (S.write): the pin to Y moves the unit counted on X only when lanes/DIE-FIT.tsv carries a FITS row for Y written by the tool"""
    lanes = _seed(tmp_path)
    cache = tmp_path / "c.json"
    cache.write_text(json.dumps(CACHE))
    S.write([_item("1" * 64, X, "1")], cache, tmp_path, "t1")
    (lanes / "DIE-BOUND.tsv").write_text("# seeded\nKV\ta\t%s\tCOORD pin (test)\n" % Y)
    (lanes / "DIE-FIT.tsv").write_text("# fit\n" + D.HEADER + "\nKV\ta\tyes\tno\t%s\tFITS\t0\t0\t0\tthe counted database\n" % X[:12])
    if with_row:
        sub = tmp_path / "toolin"
        sub.mkdir()
        (sub / "ports.json").write_text(json.dumps({"a": {"pins": {"p[0]": pp()}, "errors": []}}))
        (sub / "pins.json").write_text(json.dumps({"sha": Y, "pins": {"p[0]": ["M5", 0.0, 0.0]}, "bbox": [0, 0, 10, 5], "error": None}))
        (sub / "tally.tsv").write_text(tally_text(("KV", "a", "yes", "no", X)))                 # Y is an uncounted candidate: known from CANDIDATES-WAITING
        (sub / "cand.tsv").write_text(cand_text(("KV", "a", Y)))
        (sub / "slots.tsv").write_text("KV\ta\t10.0\t5.0\tp\n")
        assert D.main(["KV", "a", Y, "--ports", str(sub / "ports.json"), "--pins", str(sub / "pins.json"), "--tally", str(sub / "tally.tsv"),
                       "--slot-outlines", str(sub / "slots.tsv"), "--candidates", str(sub / "cand.tsv"), "--file", str(lanes / "DIE-FIT.tsv"), "--write"]) == 0
    capsys.readouterr()
    rows = S.write([_item("1" * 64, X, "1"), _item("2" * 64, Y, "2")], cache, tmp_path, "t2")
    a = {r["unit"]: r for r in rows}["a"]
    err = capsys.readouterr().err
    if with_row:
        assert (a["record"], a["odb_sha256"]) == ("2" * 64, Y) and "SWAP VIA DIE-BOUND PIN" in err
    else:
        assert (a["record"], a["odb_sha256"]) == ("1" * 64, X) and "candidate waiting: KV a" in err and "SWAP VIA DIE-BOUND PIN" not in err


@pytest.mark.parametrize("change", ["ok", "wrong_die", "wrong_unit", "wrong_db", "prefix", "mismatch",
                                     "absent", "extra", "truncated", "duplicate", "ambiguous", "unrelated", "unknown", "no_path", "streamed", "streamed_no_path"])
def test_live_archive_candidate(tmp_path, change):
    # Same header and status as the hd_lep0N_w export on 12-20.
    header = "die element kind record db rtx_db size sha256 pack meta status src".split()
    fields = ["s81_head", "hd_lep0N_w", "t", OTHER, "", "/export/6_final.odb", "849235870",
              SHA, "display", "meta", "RTX-FULL-AGI-META", "source"]
    if change == "wrong_die":
        fields[0] = "qwen_compute"
    if change == "wrong_unit":
        fields[1] = "hd_lep0N"
    if change == "wrong_db":
        fields[7] = OTHER
    if change == "prefix":
        fields[7] = SHA[:12]
    if change in ("mismatch", "absent"):
        fields[10] = "SHA-DIFFERS-FROM-RECORD" if change == "mismatch" else "NO-DB"
    if change in ("streamed", "streamed_no_path"):        # PR-REVIEW #679: ARCHIVED-STREAM = full copy on AGIdock (db column), rtx_db empty
        fields[10], fields[5], fields[4] = "ARCHIVED-STREAM", "", ("/agi/s81_head/hd_lep0N_w/6_final.odb" if change == "streamed" else "")
    if change == "unknown":
        fields[10] = "UNVERIFIED"
    if change == "no_path":
        fields[5] = ""
    if change == "extra":
        fields.append("extra")
    if change == "truncated":
        fields.pop()
    if change in ("duplicate", "ambiguous"):
        header.append("sha256" if change == "duplicate" else "odb_sha256")
        fields.append(OTHER)
    if change == "unrelated":
        header[5] = "other"
    ix = tmp_path / "archive.json"
    ix.write_text(json.dumps({"agidock_index_tsv": "\t".join(header) + "\n" + "\t".join(fields) + "\n"}))
    assert D.is_candidate("HEAD", "hd_lep0N_w", SHA, index=ix) == (change in ("ok", "streamed"))


@pytest.mark.parametrize("errors", [
    ["interior pins: [Errno 2] No such file or directory: 'sink_bins_8.json'"],
    ["interior pins 3", "interior pins: missing tap"],
    ["interior pins 3 truncated"],
    [None],
])
def test_partial_plan_ports_refuse_dry_run_and_write(tmp_path, capsys, errors):
    # planports.py emits the bus pins even if interior pin generation failed.
    files = make(tmp_path, verdict_ports={"pins": {"a[0]": pp()}, "errors": errors})
    before = files[-1].read_bytes()
    for extra in ((), ("--write",)):
        assert D.main(args(*files, *extra)) == 2
        assert "NOT-CHECKED" in capsys.readouterr().err
        assert files[-1].read_bytes() == before


# ---- #428 MUTATION-CHECK-1221: the duplicate-header and mixed-header refusals of is_candidate each held by a case the other refusal cannot catch
def _index(tmp_path, header, fields):
    ix = tmp_path / "archive.json"
    ix.write_text(json.dumps({"agidock_index_tsv": "\t".join(header) + "\n" + "\t".join(fields) + "\n"}))
    return ix


def test_legacy_index_row_matches_on_odb_sha256(tmp_path):
    ix = _index(tmp_path, ["die", "element", "odb_sha256"], ["s81_head", "hd_lep0N_w", SHA])
    assert D.is_candidate("HEAD", "hd_lep0N_w", SHA, index=ix) is True


def test_a_header_naming_a_column_twice_never_qualifies(tmp_path):
    """no sha256 column, so only the duplicate check can refuse: dict(zip) would take the LAST odb_sha256 (= SHA) and qualify the export"""
    ix = _index(tmp_path, ["die", "element", "odb_sha256", "odb_sha256"], ["s81_head", "hd_lep0N_w", OTHER, SHA])
    assert D.is_candidate("HEAD", "hd_lep0N_w", SHA, index=ix) is False


def test_a_non_fleet_header_with_a_sha256_column_never_qualifies(tmp_path):
    """odb_sha256 matches, a stray sha256 column is present and the header is not the exact fleet schema: refused (an unrelated digest must not qualify)"""
    ix = _index(tmp_path, ["die", "element", "odb_sha256", "sha256"], ["s81_head", "hd_lep0N_w", SHA, OTHER])
    assert D.is_candidate("HEAD", "hd_lep0N_w", SHA, index=ix) is False
