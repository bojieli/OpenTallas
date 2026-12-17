"""M11-EXC 12-17: tools/die_plan/m11_exception.py writes a row that ot-run's layer hold (tools/fleet/ot_m12_hold.py) honours.

Contract, not snapshot: the fixtures are the REAL lanes/M10-M11-EXCEPTIONS.tsv (tolerant-swine hub-coord, 145 data rows,
fetched 12-17) and the REAL config.mk / 5_1_grt.log of the first intended arm (epyc7 S81-DSDV-PREFLOOR/c1x_t6.m11b) and the
M9 config.mk of its comparison kit (epyc14 c1x_t6).  A row the tool writes must be read back by exceptions() and admitted by
judge() / refusal(); a kit not listed must stay HELD; every refusal must fire on its own broken condition."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
FIX = HERE / "fixtures" / "m11_exception"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
import m11_exception as X  # noqa: E402
import ot_m12_hold as H  # noqa: E402

REAL = FIX / "M10-M11-EXCEPTIONS.tsv"
REAL_ROWS = 145                                   # data rows of the real file (146 lines: header + 145)
UNIT = "dsdv_slice_c1x_C__t6"
BUILD = ["bash", "run_kit.sh", "route"]


def make_kit(root, arm, config, grt=True, macro=b"place_macro u0 1 2 R0\n", log_name="5_1_grt.log"):
    k = root / arm / "gen" / UNIT
    (k / "run/logs/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text(config)
    (k / "macro_place.tcl").write_bytes(macro)
    if grt:
        log = k / "run/logs/asap7/dp_x/base" / log_name
        log.write_text(grt if isinstance(grt, str) else (FIX / "m11_5_1_grt.log").read_text())
        os.utime(k / "config.mk", (1_000_000, 1_000_000))
        os.utime(log, (2_000_000, 2_000_000))
    return k


@pytest.fixture
def env(tmp_path):
    """an M11 arm + its M9 pair, both from the real files, and a copy of the real exceptions file"""
    m11 = make_kit(tmp_path, "c1x_t6.m11b", (FIX / "m11_config.mk").read_text())
    m9 = make_kit(tmp_path, "c1x_t6", (FIX / "m9_config.mk").read_text(), grt=False)
    exc = tmp_path / "lanes" / "M10-M11-EXCEPTIONS.tsv"
    exc.parent.mkdir()
    shutil.copy(REAL, exc)
    return tmp_path, m11, m9, exc


def add(m11, m9, exc, *extra):
    return X.main(["add", "--kit", str(m11), "--m9-kit", str(m9), "--coord-ref", "COORD-12-17-M11EXC",
                   "--owner", "S81-DSDV-OUTLINE", "--die", "S81", "--file", str(exc), *extra])


def refused(capsys, code, rc):
    err = capsys.readouterr().err
    assert rc == 2 and ("REFUSED (%s)" % code) in err, err
    return err


# (1) a row written by the tool is honoured by the admission hold, with the real header ---------------------------------
def test_written_row_admits_the_arm_and_only_it(env, monkeypatch, capsys):
    root, m11, m9, exc = env
    text = (m11 / "config.mk").read_text()
    other = make_kit(root / "other", "arm", text.replace(UNIT, "x"))           # same config, a kit NOT listed
    other = other.rename(other.parent / "dsdv_slice_c1x_C__t7")
    monkeypatch.setattr(H, "EXCEPTIONS", str(exc))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    before = H.refusal(str(m11), BUILD, env={})
    assert before.startswith("HELD") and "EXCEPTIONS" in before               # the denominator: held before the row exists
    old = exc.read_bytes()

    assert add(m11, m9, exc) == 0, capsys.readouterr().err
    new = exc.read_bytes()
    assert new.startswith(old) and new.count(b"\n") == old.count(b"\n") + 1   # every existing byte kept, one line added
    row = new.decode().rstrip("\n").split("\n")[-1].split("\t")
    assert len(row) == 7 and row[0] == UNIT and row[1] == "M11" and row[4] == "arm (not counted)" and row[6] == "-"
    assert "5_1_grt.log:284" in row[2] and "5_1_grt.log:358" in row[2] and "5_1_grt.log:373" in row[2]
    assert "resource 279028844 demand 58218827 usage 20.86% H/V/total 4/0/17" in row[2] and "COORD-12-17-M11EXC" in row[2]

    allowed = H.exceptions(str(exc))
    assert UNIT in allowed and len(allowed) == REAL_ROWS + 1
    assert H.judge(text, str(m11), allowed) == ""
    assert H.refusal(str(m11), BUILD, env={}) == ""                            # ot-run's own entry point, real file
    held = H.refusal(str(other), BUILD, env={})
    assert held.startswith("HELD") and "EXCEPTIONS" in held                    # not listed: still held


def test_unit_token_can_narrow_to_one_arm(env, monkeypatch, capsys):
    root, m11, m9, exc = env
    assert add(m11, m9, exc, "--unit", "c1x_t6.m11b") == 0, capsys.readouterr().err
    allowed = H.exceptions(str(exc))
    text = (m11 / "config.mk").read_text()
    assert H.judge(text, str(m11), allowed) == ""
    sibling = str(root / "c1x_t6.m11c" / "gen" / UNIT)                        # same unit dir, another arm: held
    assert H.judge(text, sibling, allowed).startswith("HELD")


def test_remote_read_gives_the_same_row(env, capsys):
    """the ssh path: the generated remote commands run through a real shell against the same files"""
    root, m11, m9, exc = env

    def run(argv, capture_output=True, timeout=None):
        assert argv[0] == "ssh" and argv[-2] in ("hostA", "hostB")
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)

    rc = X.main(["add", "--kit", str(m11), "--host", "hostA", "--m9-kit", str(m9), "--m9-host", "hostB",
                 "--coord-ref", "R", "--file", str(exc), "--dry-run"], fs=X.Fs("hostA", run), fs9=X.Fs("hostB", run))
    out = capsys.readouterr()
    assert rc == 0, out.err
    assert "hostA:%s/run/logs/asap7/dp_x/base/5_1_grt.log:284" % m11 in out.out and "hostB:%s" % m9 in out.out
    assert exc.read_bytes() == REAL.read_bytes()                               # dry run writes nothing


# (2) the existing rows still parse ------------------------------------------------------------------------------------
def test_all_existing_rows_parse_and_what_newly_matches():
    text = REAL.read_text()
    rows = [ln.split("\t") for ln in text.split("\n") if ln.strip() and not ln.startswith("#")]
    assert len(rows) == REAL_ROWS and all(len(r) == 7 for r in rows)
    assert X.header_columns(text) == list(X.COLUMNS)
    allowed = H.exceptions(str(REAL))
    assert allowed == {r[0] for r in rows} and len(allowed) == REAL_ROWS
    assert not allowed & {"M10", "M11", "M12", "layer"}                       # the old bug: column 1 (the layer) was the set
    # judge() matches whole path components: a column-0 value with a space ("QC tile t9_38") matches only a directory
    # literally named that way -- no kit path has one -- so none of its words is granted on its own
    pathlike = sorted(u for u in allowed if not any(c in u for c in " /"))
    assert len(pathlike) == 19 and len(allowed) - len(pathlike) == 126
    m11 = "override export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /w/stack13.lef\n"
    for u in pathlike:
        assert H.judge(m11, "/srv/x/%s/gen" % u, allowed) == "", u                # newly admitted at M10/M11 stack13
    for u in set(allowed) - set(pathlike):
        for word in u.replace("(", " ").replace(")", " ").split():
            if word not in allowed:
                assert H.judge(m11, "/srv/x/%s/gen" % word, allowed).startswith("HELD"), (u, word)
    for u in pathlike:                                                         # an M12 row never grants M12: die layers
        assert H.judge(m11.replace("M11", "M12"), "/srv/x/%s" % u, allowed).startswith("HELD")


# (3) one mutation per refusal -----------------------------------------------------------------------------------------
def edit_config(m11, old, new):
    p = m11 / "config.mk"
    t = p.read_text()
    assert old in t
    p.write_text(t.replace(old, new))
    os.utime(p, (1_000_000, 1_000_000))


@pytest.mark.parametrize("old,new", [
    ("export MAX_ROUTING_LAYER = M11", "export MAX_ROUTING_LAYER = M9"),                 # not M10/M11
    ("export MAX_ROUTING_LAYER = M11", "export MAX_ROUTING_LAYER = M12"),                # die layer
    ("# STACK13 BEGIN", "# STACK13 BEGUN"),                                              # no block
    ("override export TECH_LEF = /work/stack13.lef", "override export TECH_LEF = /work/stack14.lef"),
    ("# STACK13 END", "# STACK13 END\noverride export TECH_LEF = /work/asap7.lef"),      # overridden after the block
])
def test_refuse_a_not_stack13_m10_m11(env, capsys, old, new):
    _, m11, m9, exc = env
    edit_config(m11, old, new)
    refused(capsys, "STACK13", add(m11, m9, exc))
    assert exc.read_bytes() == REAL.read_bytes()


def test_refuse_no_grt_log(env, capsys):
    _, m11, m9, exc = env
    (m11 / "run/logs/asap7/dp_x/base/5_1_grt.log").unlink()
    refused(capsys, "GRT-LOG", add(m11, m9, exc))


def test_tmp_log_is_used_when_no_final_log(env, capsys):
    _, m11, m9, exc = env
    base = m11 / "run/logs/asap7/dp_x/base"
    (base / "5_1_grt.log").rename(base / "5_1_grt.tmp.log")
    assert add(m11, m9, exc, "--dry-run") == 0
    assert "5_1_grt.tmp.log:284" in capsys.readouterr().out


def test_refuse_grt_log_older_than_config(env, capsys):
    _, m11, m9, exc = env
    os.utime(m11 / "config.mk", (3_000_000, 3_000_000))
    refused(capsys, "GRT-STALE", add(m11, m9, exc))


def test_refuse_wrong_layer_in_grt_0021(env, capsys):
    _, m11, m9, exc = env
    log = m11 / "run/logs/asap7/dp_x/base/5_1_grt.log"
    log.write_text(log.read_text().replace("Max routing layer: M11", "Max routing layer: M10"))
    os.utime(log, (2_000_000, 2_000_000))
    err = refused(capsys, "GRT-LAYER", add(m11, m9, exc))
    assert "5_1_grt.log:284" in err


def test_refuse_no_grt_0021(env, capsys):
    _, m11, m9, exc = env
    log = m11 / "run/logs/asap7/dp_x/base/5_1_grt.log"
    log.write_text(log.read_text().replace("[INFO GRT-0021]", "[INFO GRT-0099]"))
    os.utime(log, (2_000_000, 2_000_000))
    refused(capsys, "GRT-LAYER", add(m11, m9, exc))


@pytest.mark.parametrize("old,new", [
    ("[INFO GRT-0096] Final congestion report:", "[INFO GRT-0096] Final report:"),   # no congestion report
    ("Total        279028844", "Totals       279028844"),                            # a table with no Total row
])
def test_refuse_no_congestion_total(env, capsys, old, new):
    _, m11, m9, exc = env
    log = m11 / "run/logs/asap7/dp_x/base/5_1_grt.log"
    log.write_text(log.read_text().replace(old, new))
    os.utime(log, (2_000_000, 2_000_000))
    refused(capsys, "GRT-CONG", add(m11, m9, exc))


def test_refuse_m9_pair_macro_placement_differs(env, capsys):
    _, m11, m9, exc = env
    (m9 / "macro_place.tcl").write_bytes(b"place_macro u0 9 9 R0\n")
    err = refused(capsys, "M9-PAIR", add(m11, m9, exc))
    assert "macro placement differs" in err


def test_refuse_m9_pair_not_m9(env, capsys):
    _, m11, m9, exc = env
    p = m9 / "config.mk"
    p.write_text(p.read_text().replace("MAX_ROUTING_LAYER = M9", "MAX_ROUTING_LAYER = M10"))
    err = refused(capsys, "M9-PAIR", add(m11, m9, exc))
    assert "not M9" in err


def test_refuse_duplicate_unit(env, capsys):
    _, m11, m9, exc = env
    assert add(m11, m9, exc) == 0
    once = exc.read_bytes()
    refused(capsys, "DUP", add(m11, m9, exc))
    assert exc.read_bytes() == once


def test_refuse_existing_real_unit_as_duplicate(env, capsys):
    """a unit already in the real file (t13_22, a QC tile row) is never written twice"""
    root, _, m9, exc = env
    k = make_kit(root / "qc", "t13_22", (FIX / "m11_config.mk").read_text())
    refused(capsys, "DUP", add(k, m9, exc, "--unit", "t13_22"))
    assert exc.read_bytes() == REAL.read_bytes()


def test_refuse_unit_not_a_path_component(env, capsys):
    _, m11, m9, exc = env
    refused(capsys, "UNIT", add(m11, m9, exc, "--unit", "QC tile t6"))
    refused(capsys, "UNIT", add(m11, m9, exc, "--unit", "c1x_t7"))


def test_file_without_final_newline_keeps_its_last_row(env, capsys):
    _, m11, m9, exc = env
    exc.write_bytes(REAL.read_bytes().rstrip(b"\n"))
    assert add(m11, m9, exc) == 0
    lines = exc.read_text().split("\n")
    assert lines[-3].endswith("\tQC\t-") and lines[-2].startswith(UNIT + "\t") and lines[-1] == ""
    assert len(H.exceptions(str(exc))) == REAL_ROWS + 1


def test_refuse_unknown_header(env, capsys):
    _, m11, m9, exc = env
    exc.write_text("die\tunit\tfix\nKV\ta\tx\n")                              # no header line
    refused(capsys, "HEADER", add(m11, m9, exc))
    exc.write_text("# die\tunit\tlayer\treason\towner\tcounted\tdb_sha12\nKV\ta\tM11\tx\to\tc\t-\n")   # columns in another order
    refused(capsys, "HEADER", add(m11, m9, exc))
