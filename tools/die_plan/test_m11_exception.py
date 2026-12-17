"""M11-EXC 12-17: tools/die_plan/m11_exception.py writes a row that ot-run's layer hold (tools/fleet/ot_m12_hold.py) honours.

Contract, not snapshot: the fixtures are the REAL lanes/M10-M11-EXCEPTIONS.tsv (tolerant-swine hub-coord, 145 data rows,
fetched 12-17) and the REAL config.mk / 5_1_grt.log of the first intended arm (epyc7 S81-DSDV-PREFLOOR/c1x_t6.m11b) and the
M9 config.mk of its comparison kit (epyc14 c1x_t6).  A row the tool writes must be read back by exceptions() and admitted by
judge() / refusal(); a kit not listed must stay HELD; every refusal must fire on its own broken condition."""
import hashlib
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
ARM = "c1x_t6.m11b"
BUILD = ["bash", "run_kit.sh", "route"]
GRT9 = "run/logs/asap7/dp_x/base/5_1_grt.log"
# lanes/CANCEL-DESIGN-FAIL.tsv on the hub, its header and real line 415 (the M9 t6 kit cancelled at overflow 10855 -> 24868)
CANCEL = FIX / "CANCEL-DESIGN-FAIL.l1_l415.tsv"
# the real pair differs in PLACE_DENSITY (arm 0.5, M9 kit 0.2) and must be refused (test_real_pair_density_is_refused);
# the accepting fixture is that M9 config with the arm's density -- besides MAX_ROUTING_LAYER the only line in which the two differ
M9_CFG_REAL = (FIX / "m9_config.mk").read_text()
M9_CFG = M9_CFG_REAL.replace("export PLACE_DENSITY = 0.2", "export PLACE_DENSITY = 0.5")
# an M9 GRT log that failed: the real arm log, at M9, with a Total overflow above the 999 gate
M9_LOG = ((FIX / "m11_5_1_grt.log").read_text().replace("Max routing layer: M11", "Max routing layer: M9")
          .replace("4 /  0 / 17", "9 /  3 / 24868"))


def make_kit(root, arm, config, grt=True, macro=b"place_macro u0 1 2 R0\n", log_name="5_1_grt.log"):
    k = root / arm / "gen" / UNIT
    (k / "run/logs/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text(config)
    (k / "macro_place.tcl").write_bytes(macro)
    os.utime(k / "macro_place.tcl", (1_000_000, 1_000_000))
    if grt:
        log = k / "run/logs/asap7/dp_x/base" / log_name
        log.write_text(grt if isinstance(grt, str) else (FIX / "m11_5_1_grt.log").read_text())
        os.utime(k / "config.mk", (1_000_000, 1_000_000))
        os.utime(log, (2_000_000, 2_000_000))
    return k


@pytest.fixture
def env(tmp_path):
    """an M11 arm + its M9 pair, both from the real files, and a copy of the real exceptions file"""
    m11 = make_kit(tmp_path, ARM, (FIX / "m11_config.mk").read_text())
    m9 = make_kit(tmp_path, "c1x_t6", M9_CFG, grt=M9_LOG)
    exc = tmp_path / "lanes" / "M10-M11-EXCEPTIONS.tsv"
    exc.parent.mkdir()
    shutil.copy(REAL, exc)
    return tmp_path, m11, m9, exc


def add(m11, m9, exc, *extra, cite=True, fs9=None):
    c = ["--m9-fail-cite", "%s/%s:358" % (m9, GRT9)] if cite is True else (["--m9-fail-cite", cite] if cite else [])
    return X.main(["add", "--kit", str(m11), "--m9-kit", str(m9), "--coord-ref", "COORD-12-17-M11EXC",
                   "--owner", "S81-DSDV-OUTLINE", "--die", "S81", "--file", str(exc), *c, *extra], fs9=fs9)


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
    assert len(row) == 7 and row[0] == ARM and row[1] == "M11" and row[4] == "arm (not counted)" and row[6] == "-"
    assert "5_1_grt.log:284" in row[2] and "5_1_grt.log:358" in row[2] and "5_1_grt.log:373" in row[2]
    assert "resource 279028844 demand 58218827 usage 20.86% H/V/total 4/0/17" in row[2] and "COORD-12-17-M11EXC" in row[2]

    allowed = H.exceptions(str(exc))
    assert allowed == {ARM}                                                    # the only ARM row: legacy rows grant nothing
    assert H.judge(text, str(m11), allowed) == ""
    assert H.refusal(str(m11), BUILD, env={}) == ""                            # ot-run's own entry point, real file
    assert H.refusal(str(root / ARM), BUILD, env={}) == ""                     # launched by the arm root (config under gen/*/)
    held = H.refusal(str(other), BUILD, env={})
    assert held.startswith("HELD") and "EXCEPTIONS" in held                    # not listed: still held
    # COORD ruling 3: with an arm row present, the 19 legacy names that are path components stay HELD through ot-run's entry
    legacy = sorted(u for u in X.existing_units(REAL.read_text()) if not any(c in u for c in " /"))
    assert len(legacy) == 19
    for u in legacy:
        k = make_kit(root / "legacy", u, text)                                 # arm dir AND (via rename) kit dir named u
        k = k.rename(k.parent / u)
        assert H.refusal(str(k), BUILD, env={}).startswith("HELD"), u


def test_default_token_is_the_arm_and_kit_dir_widens(env, capsys):
    root, m11, m9, exc = env
    text = (m11 / "config.mk").read_text()
    sibling = str(root / "c1x_t6.m11c" / "gen" / UNIT)                        # same unit dir, another arm
    assert add(m11, m9, exc) == 0, capsys.readouterr().err
    allowed = H.exceptions(str(exc))
    assert H.judge(text, str(m11), allowed) == "" and H.judge(text, sibling, allowed).startswith("HELD")
    shutil.copy(REAL, exc)
    assert add(m11, m9, exc, "--unit", UNIT) == 0, capsys.readouterr().err   # the kit dir: every arm of this unit
    assert H.judge(text, sibling, H.exceptions(str(exc))) == ""


def test_remote_read_gives_the_same_row(env, capsys):
    """the ssh path: the generated remote commands run through a real shell against the same files"""
    root, m11, m9, exc = env

    def run(argv, capture_output=True, timeout=None):
        assert argv[0] == "ssh" and argv[-2] in ("hostA", "hostB")
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)

    rc = X.main(["add", "--kit", str(m11), "--host", "hostA", "--m9-kit", str(m9), "--m9-host", "hostB",
                 "--coord-ref", "R", "--file", str(exc), "--dry-run", "--m9-fail-cite", "%s/%s:358" % (m9, GRT9)], fs=X.Fs("hostA", run), fs9=X.Fs("hostB", run))
    out = capsys.readouterr()
    assert rc == 0, out.err
    assert "hostA:%s/run/logs/asap7/dp_x/base/5_1_grt.log:284" % m11 in out.out and "hostB:%s" % m9 in out.out
    assert exc.read_bytes() == REAL.read_bytes()                               # dry run writes nothing


# (2) the existing rows still parse ------------------------------------------------------------------------------------
def test_all_existing_rows_parse_and_grant_nothing(tmp_path):
    text = REAL.read_text()
    rows = [ln.split("\t") for ln in text.split("\n") if ln.strip() and not ln.startswith("#")]
    assert len(rows) == REAL_ROWS and all(len(r) == 7 for r in rows)
    assert X.header_columns(text) == list(X.COLUMNS)
    assert len(X.existing_units(text)) == REAL_ROWS                           # each is a unit the tool refuses to duplicate
    assert {r[1] for r in rows} == {"M10", "M12"} and not any(r[4].startswith("arm") for r in rows)
    allowed = H.exceptions(str(REAL))
    assert allowed == set()                                                    # legacy OLD-STACK DB rows are not arms
    # the same rows as arm rows WOULD be read by unit: proves the empty set is the arm filter, not a parse failure
    as_arms = REAL.read_text().replace("\tM12\t", "\tM11\t")
    as_arms = "\n".join("\t".join(r[:4] + ["arm (not counted)"] + r[5:]) if not r[0].startswith("#") else "\t".join(r)
                        for r in (ln.split("\t") for ln in as_arms.split("\n") if ln))
    p = tmp_path / "as_arms.tsv"
    p.write_text(as_arms + "\n")
    assert H.exceptions(str(p)) == {r[0] for r in rows}
    allowed = {r[0] for r in rows}                                             # read by unit alone (the rejected reading):
    # judge() matches whole path components: a column-0 value with a space ("QC tile t9_38") matches only a directory
    # literally named that way -- no kit path has one -- so none of its words is granted on its own
    pathlike = sorted(u for u in allowed if not any(c in u for c in " /"))
    assert len(pathlike) == 19 and len(allowed) - len(pathlike) == 126
    m11 = "override export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /w/stack13.lef\n"
    for u in pathlike:
        assert H.judge(m11, "/srv/x/%s/gen" % u, allowed) == "", u                # what these would have admitted
        assert H.judge(m11, "/srv/x/%s/gen" % u, H.exceptions(str(REAL))).startswith("HELD"), u   # and now do not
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
    refused(capsys, "UNIT", add(m11, m9, exc, "--unit", "gen"))                # a generic component would admit every kit
    refused(capsys, "UNIT", add(m11, m9, exc, "--unit", m11.parts[1]))          # a top-level dir of the path


def test_refuse_macro_placement_unset_or_newer_than_grt(env, capsys):
    _, m11, m9, exc = env
    os.utime(m11 / "macro_place.tcl", (2_500_000, 2_500_000))
    refused(capsys, "GRT-STALE", add(m11, m9, exc))
    os.utime(m11 / "macro_place.tcl", (1_000_000, 1_000_000))
    edit_config(m11, "export MACRO_PLACEMENT_TCL = /work/macro_place.tcl", "")
    refused(capsys, "M9-PAIR", add(m11, m9, exc))


def test_newer_tmp_log_beats_older_final_log(env, capsys):
    _, m11, m9, exc = env
    base = m11 / "run/logs/asap7/dp_x/base"
    (base / "5_1_grt.tmp.log").write_text((base / "5_1_grt.log").read_text().replace("Max routing layer: M11", "Max routing layer: M10"))
    os.utime(base / "5_1_grt.tmp.log", (2_200_000, 2_200_000))
    err = refused(capsys, "GRT-LAYER", add(m11, m9, exc))                     # the rerun's log is the one judged
    assert "5_1_grt.tmp.log" in err


def test_ssh_failure_is_a_refusal(env, capsys):
    _, m11, m9, exc = env

    def run(argv, capture_output=True, timeout=None):
        return subprocess.CompletedProcess(argv, 255, b"", b"ssh: connect to host hostA: Connection timed out")

    def hang(argv, capture_output=True, timeout=None):
        raise subprocess.TimeoutExpired(argv, timeout)

    for r in (run, hang):
        rc = X.main(["add", "--kit", str(m11), "--host", "hostA", "--m9-kit", str(m9), "--coord-ref", "R", "--file", str(exc)],
                    fs=X.Fs("hostA", r), fs9=X.Fs("hostA", r))
        refused(capsys, "SSH", rc)


def test_file_without_final_newline_keeps_its_last_row(env, capsys):
    _, m11, m9, exc = env
    exc.write_bytes(REAL.read_bytes().rstrip(b"\n"))
    assert add(m11, m9, exc) == 0
    lines = exc.read_text().split("\n")
    assert lines[-3].endswith("\tQC\t-") and lines[-2].startswith(ARM + "\t") and lines[-1] == ""
    assert H.exceptions(str(exc)) == {ARM}


def test_refuse_unknown_header(env, capsys):
    _, m11, m9, exc = env
    exc.write_text("die\tunit\tfix\nKV\ta\tx\n")                              # no header line
    refused(capsys, "HEADER", add(m11, m9, exc))
    exc.write_text("# die\tunit\tlayer\treason\towner\tcounted\tdb_sha12\nKV\ta\tM11\tx\to\tc\t-\n")   # columns in another order
    refused(capsys, "HEADER", add(m11, m9, exc))


# COORD 12-17 ruling 4: M9 must have FAILED on the same placement, and the placement includes PLACE_DENSITY -----------------
def test_real_pair_density_is_refused(env, capsys):
    """the real t6 pair: same macro_place.tcl, but the arm places at 0.5 and the M9 kit at 0.2"""
    _, m11, m9, exc = env
    (m9 / "config.mk").write_text(M9_CFG_REAL)
    os.utime(m9 / "config.mk", (1_000_000, 1_000_000))
    err = refused(capsys, "M9-PAIR", add(m11, m9, exc))
    assert "PLACE_DENSITY differs: arm 0.5, M9 kit 0.2" in err
    assert exc.read_bytes() == REAL.read_bytes()


def test_grt_cite_is_recorded(env, capsys):
    _, m11, m9, exc = env
    assert add(m11, m9, exc) == 0, capsys.readouterr().err
    row = exc.read_text().rstrip("\n").split("\n")[-1].split("\t")
    assert "M9 failed: GRT-0096 %s/%s:358 Total overflow 24868" % (m9, GRT9) in row[2]


def ssh_as(host):
    def run(argv, capture_output=True, timeout=None):
        assert argv[0] == "ssh" and argv[-2] == host
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)
    return X.Fs(host, run)


def test_cancel_row_cite_accepted(env, capsys):
    """the real CANCEL-DESIGN-FAIL row (host epyc14, type dsdv_slice_c1x_C__t6, overflow 10855 -> 24868) cites the M9 kit on epyc14"""
    _, m11, m9, exc = env
    assert add(m11, m9, exc, cite="%s:2" % CANCEL, fs9=ssh_as("epyc14")) == 0, capsys.readouterr().err
    row = exc.read_text().rstrip("\n").split("\n")[-1].split("\t")
    assert ("M9 failed: %s:2 oth-ubuntu-2956126-1797415368 5_1_grt overflow 24868" % CANCEL) in row[2]


def cancel_with(tmp_path, **kw):
    f = CANCEL.read_text().split("\n")[1].split("\t")
    for i, v in kw.items():
        f[int(i[1:])] = v
    p = tmp_path / "cancel.tsv"
    p.write_text(CANCEL.read_text().split("\n")[0] + "\n" + "\t".join(f) + "\n")
    return "%s:2" % p


@pytest.mark.parametrize("cite,why", [
    (None, "no --m9-fail-cite"),
    ("nocolon", "not PATH:LINE"),
    ("GRT:357", "is not a '[INFO GRT-0096]"),                                   # a line of the M9 log that is not GRT-0096
    ("CANCEL:1", "is not a CANCEL-DESIGN-FAIL row"),                            # the header line
    ("CANCEL:9", "no line 9"),
    ({"f2": "epyc7"}, "is host epyc7"),                                         # another host
    ({"f3": "dsdv_slice_c1x_C__t5"}, "type dsdv_slice_c1x_C__t5"),              # another kit type
    ({"f5": "4_cts"}, "is stage 4_cts"),
    ({"f7": "GRT-LABEL DESIGN-FAIL: overflow 900 -> 999, no fall"}, "overflow 999 is not above"),
    ({"f7": "GRT-LABEL DESIGN-FAIL: no overflow number"}, "overflow None"),
    ({"f7": "GRT-LABEL STALL: overflow 10855 -> 24868"}, "is not a CANCEL-DESIGN-FAIL row"),
    ({"f0": "999999"}, "it failed another config"),                             # before the M9 config.mk
])
def test_refuse_without_m9_failure(env, tmp_path, capsys, cite, why):
    _, m11, m9, exc = env
    fs9 = None
    if cite == "GRT:357":
        cite = "%s/%s:357" % (m9, GRT9)
    elif isinstance(cite, str) and cite.startswith("CANCEL"):
        cite, fs9 = "%s:%s" % (CANCEL, cite.split(":")[1]), ssh_as("epyc14")
    elif isinstance(cite, dict):
        cite, fs9 = cancel_with(tmp_path, **cite), ssh_as("epyc14")
    err = refused(capsys, "M9-FAIL", add(m11, m9, exc, cite=cite or False, fs9=fs9))
    assert why in err, err
    assert exc.read_bytes() == REAL.read_bytes()


def test_refuse_m9_grt_total_at_or_below_gate(env, capsys):
    _, m11, m9, exc = env
    log = m9 / GRT9
    log.write_text(log.read_text().replace("9 /  3 / 24868", "9 /  3 / 999"))
    os.utime(log, (2_000_000, 2_000_000))
    err = refused(capsys, "M9-FAIL", add(m11, m9, exc))
    assert "overflow 999 is not above the gate 999" in err


def test_refuse_m9_grt_log_older_than_m9_config(env, capsys):
    _, m11, m9, exc = env
    os.utime(m9 / "config.mk", (3_000_000, 3_000_000))
    err = refused(capsys, "M9-FAIL", add(m11, m9, exc))
    assert "not newer than the M9 config.mk" in err


# COORD 12-17 GRT-STALE ruling: a post-GRT change made only of ARM-SETTING pairs is not stale, and is recorded -------------
ARMSET = (FIX / "m11_config_armsetting.mk").read_text()       # the real arm config.mk after the 12-17 ARM-SETTING edit
PAIR = ("# ARM-SETTING 12-17 (COORD ruling; S81-DSDV-PREFLOOR): FLOW-GRT-RESID concentration bins 3->8 for this arm only: "
        "final residual 17 lies in 8 43-um bins, top-3 share 59%\nexport OT_GRT_RESID_BINS = 8")


def armset(m11, config=ARMSET, snap=True, snap_t=1_000_000, snap_text=None):
    """the real fleet shape: config.mk edited AFTER the GRT log, the pre-edit file kept as config.mk.pre-armsetting-1217"""
    if snap:
        p = m11 / "config.mk.pre-armsetting-1217"
        p.write_text(snap_text if snap_text is not None else (FIX / "m11_config.mk").read_text())
        os.utime(p, (snap_t, snap_t))
    (m11 / "config.mk").write_text(config)
    os.utime(m11 / "config.mk", (3_000_000, 3_000_000))          # newer than the GRT log (2_000_000)


def test_real_arm_setting_shape_is_not_stale_and_is_recorded(env, capsys):
    _, m11, m9, exc = env
    assert ARMSET.endswith(PAIR + "\n") and ARMSET.replace("\n" + PAIR + "\n", "") == (FIX / "m11_config.mk").read_text()
    armset(m11)
    assert add(m11, m9, exc) == 0, capsys.readouterr().err
    row = exc.read_text().rstrip("\n").split("\n")[-1].split("\t")
    blob = PAIR + "\n"
    assert "config.mk mtime 3000000.0 >= GRT log mtime 2000000.0" in row[2]              # the file-time check, reported
    assert "1 ARM-SETTING line(s) [%s]" % PAIR.replace("\n", " / ") in row[2]
    assert "excluded-set sha256 %s" % hashlib.sha256(blob.encode()).hexdigest() in row[2]
    assert "sha256 %s" % hashlib.sha256((FIX / "m11_config.mk").read_bytes()).hexdigest() in row[2]


def test_real_arm_setting_pair_with_real_m9_still_refused_on_density(env, capsys):
    _, m11, m9, exc = env
    armset(m11)
    (m9 / "config.mk").write_text(M9_CFG_REAL)
    os.utime(m9 / "config.mk", (1_000_000, 1_000_000))
    assert "PLACE_DENSITY differs: arm 0.5, M9 kit 0.2" in refused(capsys, "M9-PAIR", add(m11, m9, exc))


def test_labelled_replacement_of_an_unprotected_key_is_not_stale(env, capsys):
    _, m11, m9, exc = env
    snap = (FIX / "m11_config.mk").read_text()
    cfg = snap.replace("export OT_MAXWIRE_UM = 100", "# ARM-SETTING 12-17 (test): maxwire 100->80\nexport OT_MAXWIRE_UM = 80")
    armset(m11, cfg)
    assert add(m11, m9, exc) == 0, capsys.readouterr().err


@pytest.mark.parametrize("change,why", [
    # an UNLABELLED line changed / added after GRT
    (lambda c: c.replace("export OT_MAXWIRE_UM = 100", "export OT_MAXWIRE_UM = 80"), "differs from"),
    (lambda c: c + "export OT_NEW_KNOB = 1\n", "differs from"),
    (lambda c: c.replace("export OT_TAP_PAIR_UM = 60\n", ""), "differs from"),                  # a line removed
    # an unlabelled second assignment of the labelled key: the label must not cover it
    (lambda c: c + "export OT_GRT_RESID_BINS = 3\n", "differs from"),
    # malformed labels
    (lambda c: c.replace(PAIR, PAIR.replace("\nexport", "\n\nexport")), "not followed by one 'export KEY = VAL'"),
    (lambda c: c + "# ARM-SETTING 12-17 (test): dangling label\n", "not followed by one 'export KEY = VAL'"),
    (lambda c: c.replace(PAIR, PAIR.replace("export OT_GRT", "OT_GRT")), "not followed by one 'export KEY = VAL'"),
    # labels on protected keys are never excludable
    (lambda c: c.replace("export MAX_ROUTING_LAYER = M11", "# ARM-SETTING 12-17 (test)\nexport MAX_ROUTING_LAYER = M11"), "ARM-SETTING on MAX_ROUTING_LAYER"),
    (lambda c: c.replace("export PLACE_DENSITY = 0.5", "# ARM-SETTING 12-17 (test)\nexport PLACE_DENSITY = 0.5"), "ARM-SETTING on PLACE_DENSITY"),
    (lambda c: c + "# ARM-SETTING 12-17 (test)\nexport TECH_LEF = /work/stack13.lef\n", "ARM-SETTING on TECH_LEF"),
])
def test_post_grt_change_beyond_arm_settings_is_stale(env, capsys, change, why):
    _, m11, m9, exc = env
    armset(m11, change(ARMSET))
    assert why in refused(capsys, "GRT-STALE", add(m11, m9, exc))
    assert exc.read_bytes() == REAL.read_bytes()


@pytest.mark.parametrize("kw,why", [
    ({"snap": False}, "no config.mk.pre-armsetting-* older than the GRT log"),
    ({"snap_t": 2_500_000}, "no config.mk.pre-armsetting-* older than the GRT log"),          # snapshot taken after GRT
    ({"snap_text": (FIX / "m11_config.mk").read_text().replace("M11", "M10")}, "differs from"),  # GRT saw another config
])
def test_content_at_grt_time_must_be_proven(env, capsys, kw, why):
    _, m11, m9, exc = env
    armset(m11, **kw)
    assert why in refused(capsys, "GRT-STALE", add(m11, m9, exc))


def test_newer_config_without_labels_is_stale_even_with_a_snapshot(env, capsys):
    _, m11, m9, exc = env
    armset(m11, (FIX / "m11_config.mk").read_text())                  # touched, unlabelled, identical content
    assert "has no ARM-SETTING lines" in refused(capsys, "GRT-STALE", add(m11, m9, exc))
