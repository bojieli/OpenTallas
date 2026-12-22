"""M11-EXC 12-17: tools/die_plan/m11_exception.py writes a row that ot-run's layer hold (tools/fleet/ot_m12_hold.py) honours.

Contract, not snapshot: the fixtures are the REAL lanes/M10-M11-EXCEPTIONS.tsv (tolerant-swine hub-coord, 145 data rows,
fetched 12-17) and the REAL config.mk / 5_1_grt.log of the first intended arm (epyc7 S81-DSDV-PREFLOOR/c1x_t6.m11b) and the
M9 config.mk of its comparison kit (epyc14 c1x_t6).  A row the tool writes must be read back by exceptions() and admitted by
judge() / refusal(); a kit not listed must stay HELD; every refusal must fire on its own broken condition."""
import hashlib
import json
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


def granted(exc):
    """every unit the file grants: by name (the old unbound rows) or by a bind to one kit (the rows this tool writes)"""
    g = H.exceptions(str(exc))
    return set(g) | {r["unit"] for r in g.bound}


OLD_WRAPPER = b"#!/usr/bin/env bash\n# an older grt183_make.sh: it writes no GRT run receipt\n"


def make_kit(root, arm, config, grt=True, macro=b"place_macro u0 1 2 R0\n", log_name="5_1_grt.log"):
    k = root / arm / "gen" / UNIT
    (k / "run/logs/asap7/dp_x/base").mkdir(parents=True)
    (k / "config.mk").write_text(config)
    (k / "macro_place.tcl").write_bytes(macro)
    os.utime(k / "macro_place.tcl", (1_000_000, 1_000_000))
    db = k / "run/results/asap7" / ("dp_" + k.name) / "base"          # the placed database a GRT run reads (4_cts.odb): the same bytes in both kits of a pair
    db.mkdir(parents=True)
    (db / "4_cts.odb").write_bytes(b"placed database of one build\n")
    os.utime(db / "4_cts.odb", (1_500_000, 1_500_000))
    resume = k / "resume.json"
    resume.write_text(json.dumps(dict(schema="opentallas.kw_stage_resume.v1", start="grt",
                                      reused_steps=["synth", "floorplan", "place", "cts"])))
    os.utime(resume, (1_700_000, 1_700_000))
    if grt:
        log = k / "run/logs/asap7/dp_x/base" / log_name
        log.write_text(grt if isinstance(grt, str) else (FIX / "m11_5_1_grt.log").read_text())
        os.utime(k / "config.mk", (1_000_000, 1_000_000))
        os.utime(log, (2_000_000, 2_000_000))
    return k


def old_wrapper(m9, tmp_path, monkeypatch):
    """put OLD_WRAPPER in the M9 kit and list it in a table that is the shipped one plus the stand-in"""
    (m9 / "grt183_make.sh").write_bytes(OLD_WRAPPER)
    table = tmp_path / "wrapper_blobs.txt"
    table.write_text(open(X.WRAPPER_BLOBS).read() + X.blob12(OLD_WRAPPER) + "\n")
    monkeypatch.setattr(X, "WRAPPER_BLOBS", str(table))


@pytest.fixture
def env(tmp_path, monkeypatch):
    """an M11 arm + its M9 pair, both from the real files, and a copy of the real exceptions file.  The M9 kit carries an OLDER grt183_make.sh (no receipt stamp): a stand-in
    for a real committed version, listed in a table that replaces the shipped one for the test (the older rule needs the wrapper to be a table version, review of #383)"""
    m11 = make_kit(tmp_path, ARM, (FIX / "m11_config.mk").read_text())
    m9 = make_kit(tmp_path, "c1x_t6", M9_CFG, grt=M9_LOG)
    old_wrapper(m9, tmp_path, monkeypatch)
    exc = tmp_path / "lanes" / "M10-M11-EXCEPTIONS.tsv"
    exc.parent.mkdir()
    shutil.copy(REAL, exc)
    return tmp_path, m11, m9, exc


def add(m11, m9, exc, *extra, cite=True, fs9=None, fs_launch=None):
    c = ["--m9-fail-cite", "%s/%s:358" % (m9, GRT9)] if cite is True else (["--m9-fail-cite", cite] if cite else [])
    return X.main(["add", "--kit", str(m11), "--m9-kit", str(m9), "--coord-ref", "COORD-12-17-M11EXC",
                   "--owner", "S81-DSDV-OUTLINE", "--die", "S81", "--file", str(exc), *c, *extra], fs9=fs9, fs_launch=fs_launch)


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
    assert set(allowed) | {r['unit'] for r in allowed.bound} == {ARM}                    # the only ARM row: legacy rows grant nothing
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


def test_a_written_row_is_bound_to_its_kit_whatever_the_token(env, capsys):
    root, m11, m9, exc = env
    text = (m11 / "config.mk").read_text()
    sibling = str(root / "c1x_t6.m11c" / "gen" / UNIT)                        # same unit dir, another arm
    assert add(m11, m9, exc) == 0, capsys.readouterr().err
    allowed = H.exceptions(str(exc))
    assert H.judge(text, str(m11), allowed) == "" and H.judge(text, sibling, allowed).startswith("HELD")
    shutil.copy(REAL, exc)
    assert add(m11, m9, exc, "--unit", UNIT) == 0, capsys.readouterr().err   # the type-name token no longer widens to every arm of the unit (follow-up review 12-19)
    assert H.judge(text, sibling, H.exceptions(str(exc))).startswith("HELD") and H.judge(text, str(m11), H.exceptions(str(exc))) == ""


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
    assert H.exceptions(str(p)) == {r[0] for r in rows if H.grantable(r[0])} and len(H.exceptions(str(p))) == 19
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
    assert "MAX_ROUTING_LAYER is M10, not M9" in err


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
    assert granted(exc) == {ARM}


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


OTSTATUS = FIX / "otrun-tolerant-swine-3196801.json"     # the real ot-run status record of the cancelled M9 unit (hub, 12-17)
REAL_M9 = "/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t6"


@pytest.fixture
def hub(env, monkeypatch):
    """a hub: the real CANCEL-DESIGN-FAIL row at line 2 of its lanes file, and the real ot-status record of that unit with the
    M9 kit path moved to the test's M9 kit -> (cite of the real row, cancel file path, ot-status dir)"""
    root, m11, m9, exc = env
    lanes = root / "hub" / "lanes"
    lanes.mkdir(parents=True)
    cancel = lanes / "CANCEL-DESIGN-FAIL.tsv"
    shutil.copy(CANCEL, cancel)
    st = root / "ot-status"
    st.mkdir()
    (st / OTSTATUS.name).write_text(OTSTATUS.read_text().replace(REAL_M9, str(m9.parent.parent)))
    monkeypatch.setattr(X, "HUB_CANCEL", (str(cancel),))
    monkeypatch.setattr(X, "OT_STATUS_DIR", str(st))
    return "%s:2" % cancel, cancel, st


def test_cancel_row_cite_passes_its_own_checks_but_the_same_base_rule_fails_closed(env, hub, capsys):
    """the real CANCEL-DESIGN-FAIL row (host epyc14, type dsdv_slice_c1x_C__t6, overflow 10855 -> 24868) + the real ot-status record binding its unit to the M9 kit dir and
    --hosts epyc14 satisfy the M9-FAIL check; but a CANCEL row is not a log of the M9 kit, so it cannot show the log read the placed database: the same-base rule refuses
    (review of #398: the mtime guard was skipped for a cite outside the kit dir) and names the cite and the kit dir"""
    _, m11, m9, exc = env
    cite, cancel, st = hub
    assert (REAL_M9 + "/gen/dsdv_slice_c1x_C__t6 grt") in json.loads(OTSTATUS.read_text())["cmd"]
    before = exc.read_bytes()
    err = refused(capsys, "M9-PAIR", add(m11, m9, exc, cite=cite, fs9=ssh_as("epyc14")))
    assert "is not a file of the M9 kit" in err and cite in err and str(m9) in err and exc.read_bytes() == before


def cancel_with(cancel, **kw):
    f = CANCEL.read_text().split("\n")[1].split("\t")
    for i, v in kw.items():
        f[int(i[1:])] = v
    cancel.write_text(CANCEL.read_text().split("\n")[0] + "\n" + "\t".join(f) + "\n")
    return "%s:2" % cancel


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
    ({"f1": "oth-ubuntu-1-1"}, "cannot bind unit oth-ubuntu-1-1"),              # a unit with no ot-run record
])
def test_refuse_without_m9_failure(env, hub, capsys, cite, why):
    _, m11, m9, exc = env
    _, cancel, _ = hub
    fs9 = None
    if cite == "GRT:357":
        cite = "%s/%s:357" % (m9, GRT9)
    elif isinstance(cite, str) and cite.startswith("CANCEL"):
        cite, fs9 = "%s:%s" % (cancel, cite.split(":")[1]), ssh_as("epyc14")
    elif isinstance(cite, dict):
        cite, fs9 = cancel_with(cancel, **cite), ssh_as("epyc14")
    err = refused(capsys, "M9-FAIL", add(m11, m9, exc, cite=cite or False, fs9=fs9))
    assert why in err, err
    assert exc.read_bytes() == REAL.read_bytes()


# review R1-172 (5): only the hub's own cancel table, and only a unit that ran THIS M9 kit
def test_refuse_cancel_row_outside_the_hub_file(env, hub, capsys):
    root, m11, m9, exc = env
    copy = root / "elsewhere" / "CANCEL-DESIGN-FAIL.tsv"
    copy.parent.mkdir()
    shutil.copy(CANCEL, copy)
    err = refused(capsys, "M9-FAIL", add(m11, m9, exc, cite="%s:2" % copy, fs9=ssh_as("epyc14")))
    assert "not the hub's lanes/CANCEL-DESIGN-FAIL.tsv" in err


@pytest.mark.parametrize("edit,why", [
    (lambda j, m9: dict(j, cmd=j["cmd"].replace(str(m9), str(m9).replace("/c1x_t6/", "/c1x_t6.other/"))), "cannot bind"),
    (lambda j, m9: dict(j, cmd=j["cmd"].replace("--hosts epyc14", "--hosts epyc8")), "cannot bind"),
    (lambda j, m9: dict(j, unit="oth-ubuntu-9-9", note="follows " + j["unit"]), "cannot bind"),   # names the unit, is not it
])
def test_refuse_unit_not_bound_to_this_m9_kit(env, hub, capsys, edit, why):
    """another M9 kit with the same name on the same host, another host in --hosts, or a record of another unit"""
    _, m11, m9, exc = env
    cite, _, st = hub
    p = st / OTSTATUS.name
    p.write_text(json.dumps(edit(json.loads(p.read_text()), m9)))
    assert why in refused(capsys, "M9-FAIL", add(m11, m9, exc, cite=cite, fs9=ssh_as("epyc14")))


# review R1-172 (1)-(4): a GRT cite must be the M9 kit's OWN last failed run, at M9
def test_refuse_grt_cite_traversing_out_of_the_m9_kit(env, capsys):
    root, m11, m9, exc = env
    make_kit(root, "c1x_t6.other", M9_CFG, grt=M9_LOG)
    cite = "%s/../../../c1x_t6.other/gen/%s/%s:358" % (m9, UNIT, GRT9)
    (m9 / GRT9).write_text(M9_LOG.replace("9 /  3 / 24868", "0 /  0 / 0"))      # the kit's own run passed
    os.utime(m9 / GRT9, (2_000_000, 2_000_000))
    assert "not inside the M9 kit" in refused(capsys, "M9-FAIL", add(m11, m9, exc, cite=cite))


def test_refuse_grt_cite_of_an_older_run_in_the_same_log(env, capsys):
    _, m11, m9, exc = env
    log = m9 / GRT9
    passing = M9_LOG[M9_LOG.index("[INFO GRT-0021]"):].replace("9 /  3 / 24868", "0 /  0 / 0")
    log.write_text(M9_LOG + passing)                                            # failed, then a rerun appended that passed
    os.utime(log, (2_000_000, 2_000_000))
    assert "is not the log's LAST GRT-0096 report" in refused(capsys, "M9-FAIL", add(m11, m9, exc))


def test_refuse_grt_cite_of_an_older_log(env, capsys):
    _, m11, m9, exc = env
    tmp = m9 / GRT9.replace("5_1_grt.log", "5_1_grt.tmp.log")
    tmp.write_text(M9_LOG.replace("9 /  3 / 24868", "0 /  0 / 0"))              # a newer rerun log
    os.utime(tmp, (2_500_000, 2_500_000))
    assert "is not the M9 kit's newest GRT log" in refused(capsys, "M9-FAIL", add(m11, m9, exc))


def test_refuse_grt_cite_whose_run_was_not_m9(env, capsys):
    _, m11, m9, exc = env
    log = m9 / GRT9
    log.write_text(M9_LOG.replace("Max routing layer: M9", "Max routing layer: M8"))
    os.utime(log, (2_000_000, 2_000_000))
    assert "last GRT-0021 Max routing layer is M8, not M9" in refused(capsys, "M9-FAIL", add(m11, m9, exc))


def test_refuse_grt_cite_of_a_commented_line(env, capsys):
    _, m11, m9, exc = env
    log = m9 / GRT9
    log.write_text(M9_LOG.replace("[INFO GRT-0096] Final congestion report:", "# [INFO GRT-0096] Final congestion report:"))
    os.utime(log, (2_000_000, 2_000_000))
    assert "is not a '[INFO GRT-0096]" in refused(capsys, "M9-FAIL", add(m11, m9, exc))


def test_refuse_m9_kit_capped_below_m9(env, capsys):
    _, m11, m9, exc = env
    (m9 / "config.mk").write_text(M9_CFG + "export OT_CONS_SIGNAL_MAX = M8\n")
    os.utime(m9 / "config.mk", (1_000_000, 1_000_000))
    assert "routes at M8, not M9" in refused(capsys, "M9-PAIR", add(m11, m9, exc))


def test_refuse_arm_capped_below_its_layer(env, capsys):
    _, m11, m9, exc = env
    edit_config(m11, "export MAX_ROUTING_LAYER = M11", "export MAX_ROUTING_LAYER = M11\nexport OT_CONS_SIGNAL_MAX = M9")
    assert "routes at M9, not M11" in refused(capsys, "STACK13", add(m11, m9, exc))


# review R1-172 MEDIUM: a lane / arm dir is never a unit
def test_refuse_kit_that_is_not_a_single_kit_dir(env, capsys):
    root, m11, m9, exc = env
    lane = root / "S81-DSDV-PREFLOOR"
    lane.mkdir()
    shutil.copy(m11 / "config.mk", lane / "config.mk")
    assert "is not a kit directory <arm>/gen/<unit>" in refused(capsys, "UNIT", X.main(
        ["add", "--kit", str(lane), "--m9-kit", str(m9), "--coord-ref", "R", "--file", str(exc)]))


def test_exceptions_never_grant_generic_or_lane_names(tmp_path):
    f = tmp_path / "exc.tsv"
    rows = ["S81-DSDV-PREFLOOR", "DIE-QC", "gen", "run", "home", "ok_unit"]
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
                 + "".join("%s\tM11\tx\to\tarm (not counted)\tS81\t-\n" % u for u in rows))
    assert H.exceptions(str(f)) == {"ok_unit"}


# review R1-172 INERT GUARDS ---------------------------------------------------------------------------------------------
def test_exceptions_layer_filter_and_short_rows(tmp_path):
    f = tmp_path / "exc.tsv"
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
                 "arm_m12\tM12\tx\to\tarm (not counted)\tS81\t-\n"                 # an arm row at a die layer: never granted
                 "short_row\tM11\n"                                                # a truncated row: parsed, granted nothing
                 "arm_m11\tM11\tx\to\tarm (not counted)\tS81\t-\n")
    assert H.exceptions(str(f)) == {"arm_m11"}


def test_append_waits_for_the_directory_lock(env):
    """append_row takes an exclusive flock on the file's directory: a holder of that lock makes it wait"""
    import fcntl
    import threading
    _, _, _, exc = env
    dfd = os.open(str(exc.parent), os.O_RDONLY)
    fcntl.flock(dfd, fcntl.LOCK_EX)
    done = []
    t = threading.Thread(target=lambda: done.append(X.append_row(str(exc), ["lock_unit", "M11"] + ["x"] * 5)))
    t.start()
    t.join(0.5)
    try:
        assert t.is_alive() and not done and exc.read_bytes() == REAL.read_bytes()
    finally:
        fcntl.flock(dfd, fcntl.LOCK_UN)
        os.close(dfd)
    t.join(5)
    assert done and exc.read_text().rstrip("\n").split("\n")[-1].startswith("lock_unit\t")


def test_append_refuses_when_another_writer_changed_the_file(env, monkeypatch):
    """a writer that does not take the lock edits the file between our read and the rename: its edit is kept, ours refused"""
    _, _, _, exc = env
    real_fsync = os.fsync

    def fsync(fd):
        real_fsync(fd)
        with open(exc, "a") as f:
            f.write("hand_edit\tM10\tx\to\tc\tQC\t-\n")

    monkeypatch.setattr(X.os, "fsync", fsync)
    with pytest.raises(X.Refused) as e:
        X.append_row(str(exc), ["race_unit", "M11"] + ["x"] * 5)
    assert e.value.code == "RACE"
    assert exc.read_text().endswith("hand_edit\tM10\tx\to\tc\tQC\t-\n") and "race_unit" not in exc.read_text()
    assert not list(exc.parent.glob(".m11exc.*"))                            # no temp file left behind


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


def test_commented_grt_0021_is_not_the_tools(env, capsys):
    """the arm's last REAL GRT-0021 says M10; a later commented copy saying M11 must not stand in for it"""
    _, m11, m9, exc = env
    log = m11 / "run/logs/asap7/dp_x/base/5_1_grt.log"
    t = log.read_text().replace("[INFO GRT-0021] Max routing layer: M11", "[INFO GRT-0021] Max routing layer: M10")
    log.write_text(t.replace("[INFO GRT-0096]", "# [INFO GRT-0021] Max routing layer: M11\n[INFO GRT-0096]", 1))
    os.utime(log, (2_000_000, 2_000_000))
    assert "Max routing layer is M10" in refused(capsys, "GRT-LAYER", add(m11, m9, exc))


def test_cancel_row_cite_over_ssh_reaches_the_same_base_rule(env, hub, capsys):
    """--m9-fail-host: realpath, the cancel row and the ot-status search all run as remote shell commands (find -exec grep); the cite then fails the same-base rule closed"""
    _, m11, m9, exc = env
    cite, _, st = hub

    def run(argv, capture_output=True, timeout=None):
        assert argv[0] == "ssh" and argv[-2] in ("epyc14", "hub")
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)

    assert "is not a file of the M9 kit" in refused(capsys, "M9-PAIR", add(m11, m9, exc, "--m9-fail-host", "hub", cite=cite, fs9=X.Fs("epyc14", run)))


# ---- OWNER WAIVER (S81-LEAF-OVF 12-18: t72's M9 GRT ended on the in-kit overflow stop, rc 21, before the watchdog could cancel it) -----
# the real arm log cut before its GRT-0096 report, at M9, ending on the t72 hub run's real iteration lines (oth-ubuntu-632269-1797603321,
# epyc9 .../t72/armN_ft1north/hubgrt/gen/ot_s81sl_leaf__t72 5_1_grt.log lines 348-1368)
T72_STOP = ("[INFO GRT-9132] OT congestion iteration 0/10: 2D overflow 917451 (H 250427 V 667024) max 78 on 166095 edges.\n"
            "[INFO GRT-9130] OT congestion iteration 8/10: 2D overflow 243580 (H 104266 V 139314) max 29 on 71991 edges, delta -5339.\n"
            "[INFO GRT-9130] OT congestion iteration 9/10: 2D overflow 228650 (H 100884 V 127766) max 28 on 67956 edges, delta -14930.\n"
            "[INFO GRT-0102] Start extra iteration 10/10\n")
_LOG = (FIX / "m11_5_1_grt.log").read_text().replace("Max routing layer: M11", "Max routing layer: M9").split("\n")
M9_STOP_LOG = "\n".join(_LOG[:357]) + "\n" + T72_STOP
STOP_LINE = 357 + 3                                   # the 'iteration 9/10 ... 228650' line
REF = "OWNER 12-18"                                    # the pinned form; the hub's OWNER-RULES line 144 is its 12-18 entry
OT_UNIT = "oth-ubuntu-2956126-1797415368"             # the ot-run unit of the real status record (OTSTATUS)
RULES_12_18 = ("- 2026-12-18 OWNER (via COORD, verbatim): \"yes, fix the abstracts at the source ... go with M11 immediately for all "
               "these types.\" COORD consequences: S81-OVFSTOP-10 owns the abstract.\n")


@pytest.fixture
def stopped(tmp_path, monkeypatch):
    """the M11 arm and an M9 pair whose GRT was STOPPED (no GRT-0096, no CANCEL-DESIGN-FAIL row), and a hub (tmp_path/hub): its
    OWNER-RULES with the 12-18 entry as the last line, COORD's authorisation row for the arm, and the real ot-status record"""
    m11 = make_kit(tmp_path, ARM, (FIX / "m11_config.mk").read_text())
    m9 = make_kit(tmp_path, "c1x_t6", M9_CFG, grt=M9_STOP_LOG)
    old_wrapper(m9, tmp_path, monkeypatch)
    write_runlog(m9)
    exc = tmp_path / "lanes" / "M10-M11-EXCEPTIONS.tsv"
    exc.parent.mkdir()
    shutil.copy(REAL, exc)
    hubd = tmp_path / "hub"
    (hubd / "lanes").mkdir(parents=True)
    (hubd / "OWNER-RULES-1206.md").write_text("# OWNER RULES\n- 2026-12-16 OWNER (via COORD): GEOMETRY GATE IS ADVISORY\n" + RULES_12_18)
    auth_row(tmp_path, m9)
    st = hubd / "ot-status"
    st.mkdir()
    (st / OTSTATUS.name).write_text(OTSTATUS.read_text().replace(REAL_M9, str(m9.parent.parent)))
    monkeypatch.setattr(X, "HUB_OWNER_RULES", (str(hubd / "OWNER-RULES-1206.md"),))
    monkeypatch.setattr(X, "HUB_WAIVER_AUTH", (str(hubd / "lanes" / "M11-WAIVER-AUTH.tsv"),))
    monkeypatch.setattr(X, "HUB_OT_STATUS", str(st))
    monkeypatch.setattr(X, "HUB_HOST", "")                      # the test's hub is this machine
    return tmp_path, m11, m9, exc


REAL_HUB = (X.HUB_OWNER_RULES, X.HUB_WAIVER_AUTH, X.HUB_OT_STATUS)           # the constants as shipped


def auth_row(root, m9, unit=ARM, cite=None, ot=OT_UNIT, expiry="2099-01-01T00:00:00Z", ref=REF, header=True, extra="", sha=None):
    """COORD's append-only ledger, as the test's hub holds it; returns its path"""
    f = root / "hub" / "lanes" / "M11-WAIVER-AUTH.tsv"
    cite = cite or "%s/%s:%d" % (m9, GRT9, STOP_LINE)
    sha = sha or hashlib.sha256((m9 / GRT9).read_bytes()).hexdigest()
    f.write_text(("# unit\tm9_cite\tm9_log_sha256\tm9_ot_unit\texpiry_utc\tref\n" if header else "")
                 + "\t".join((unit, cite, sha, ot, expiry, ref)) + "\n" + extra)
    return f


# KIT/run_grt.log of the t72 hub run (epyc9 .../ot_s81sl_leaf__t72/run_grt.log lines 1382-1388): the same iteration lines, then the
# overflow gate's class line and grt183_make.sh's stop marker
T72_RUNLOG_TAIL = ("[INFO GRT-0102] Start extra iteration 10/10\n"
                   "OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=ot_s81sl_leaf__t72 rule=ITER_OVERFLOW overflow=67816 "
                   "hot=(1161,344)-(1204,387)um share=17% cong_total=67816 cong_class=OVER-MACRO fix=widen-channel; overflow 67816\n"
                   "Terminated\n"
                   "make[1]: *** [Makefile:585: do-5_1_grt] Terminated\n"
                   "make: *** [Makefile:603: do-grt] Terminated\n")
T72_MARK = "OT_GRT_STOP grt_overflow: stage rc 143 -> 21 (no re-run)\n"


def write_runlog(m9, body=None, mtime=2_000_100):
    f = m9 / "run_grt.log"
    f.write_text(body if body is not None else M9_STOP_LOG.replace("[INFO GRT-0102] Start extra iteration 10/10\n", "") + T72_RUNLOG_TAIL + T72_MARK)
    os.utime(f, (mtime, mtime))
    return f


def waive(m11, m9, exc, *extra, ref=REF, line=STOP_LINE, overflow="228,650", fs9=None):
    a = ["--m9-stop-cite", "%s/%s:%d" % (m9, GRT9, line)] if line else []
    a += ["--m9-stop-overflow", overflow] if overflow is not None else []
    a += ["--owner-waiver", ref] if ref is not None else []
    return add(m11, m9, exc, *a, *extra, cite=False, fs9=fs9 or ssh_as("epyc14"))


def test_waiver_writes_a_labelled_row_that_admits_and_is_not_counted(stopped, monkeypatch, capsys):
    root, m11, m9, exc = stopped
    old = exc.read_bytes()
    ledger = root / "hub" / "lanes" / "M11-WAIVER-AUTH.tsv"
    lbytes, lns = ledger.read_bytes(), ledger.stat().st_mtime_ns
    assert waive(m11, m9, exc) == 0, capsys.readouterr().err
    assert ledger.read_bytes() == lbytes and ledger.stat().st_mtime_ns == lns        # COORD's ledger is read, never written
    new = exc.read_bytes()
    assert new.startswith(old) and new.count(b"\n") == old.count(b"\n") + 1
    row = new.decode().rstrip("\n").split("\n")[-1].split("\t")
    assert row[0] == ARM and row[1] == "M11"
    assert row[4] == "arm (not counted; basis=OWNER-WAIVER)"                    # the LOUD label, in the counted column
    assert row[2].startswith("basis=OWNER-WAIVER ref=%s; M9 stop evidence %s/%s:%d;" % (REF, m9, GRT9, STOP_LINE))
    assert "2D overflow 228650" in row[2] and "iteration 9/10" in row[2]
    # (#287 review 5) the sha256 of the cited log and of run_grt.log, the authorisation row and the bound unit are in the row
    assert "cited log sha256 %s" % hashlib.sha256((m9 / GRT9).read_bytes()).hexdigest() in row[2]
    assert "run_grt.log sha256 %s" % hashlib.sha256((m9 / "run_grt.log").read_bytes()).hexdigest() in row[2]
    assert "authorisation %s/hub/lanes/M11-WAIVER-AUTH.tsv:2 (unit %s," % (root, ARM) in row[2] and "expires 2099-01-01T00:00:00Z" in row[2]
    assert "unit bound to the M9 kit by %s/hub/ot-status/%s" % (root, OTSTATUS.name) in row[2] and "OWNER-RULES-1206.md entry" in row[2]
    assert granted(exc) == {ARM}                                     # still an ARM row: the hold admits it
    import importlib.util
    spec = importlib.util.spec_from_file_location("tally_marks", HERE.parent / "autopilot" / "tally_marks.py")
    if spec and Path(spec.origin).is_file():
        sys.path.insert(0, str(HERE.parent / "autopilot"))
        try:
            T = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(T)
        except Exception:                                                      # noqa: BLE001 - the counter is optional in a narrow tree
            T = None
        if T is not None:
            assert ARM not in {u for u, *_ in T.m10_m11_exceptions(exc.parent)}   # and never counted


@pytest.mark.parametrize("ref", ["", "   ", "OWNER 12-18 go with M11 immediately", "owner 12-18", "OWNER 12-18x", "go with M11", "OWNER 1-18"])
def test_waiver_without_a_reference_is_refused(stopped, capsys, ref):
    root, m11, m9, exc = stopped
    refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc, ref=ref))
    assert exc.read_bytes() == REAL.read_bytes()


@pytest.mark.parametrize("kw,why", [
    (dict(line=None), "needs --m9-stop-cite"),
    (dict(overflow=None), "is not a number"),
    (dict(overflow="228651"), "shows 2D overflow 228650, --m9-stop-overflow says 228651"),
    (dict(line=STOP_LINE - 1, overflow="243580"), "is not where the run stopped"),
    (dict(line=STOP_LINE + 1), "is not an '[INFO GRT-913x]"),
    (dict(line=200), "is not an '[INFO GRT-913x]"),
])
def test_waiver_with_missing_or_mismatched_evidence_is_refused(stopped, capsys, kw, why):
    root, m11, m9, exc = stopped
    err = refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc, **kw))
    assert why in err, err
    assert exc.read_bytes() == REAL.read_bytes()


def test_waiver_evidence_must_be_the_m9_kits_own_stopped_run(stopped, capsys):
    root, m11, m9, exc = stopped
    log = m9 / GRT9
    # a run that went on to its final report is not a stop (it is cited the normal way)
    log.write_text(M9_STOP_LOG + "[INFO GRT-0096] Final congestion report:\n")
    os.utime(log, (2_000_000, 2_000_000))
    assert "is not where the run stopped" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))
    # a stop at M10 / M11 is not an M9 failure
    log.write_text(M9_STOP_LOG.replace("Max routing layer: M9", "Max routing layer: M10"))
    os.utime(log, (2_000_000, 2_000_000))
    assert "not M9" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))
    # a stop below the gate did not fail
    log.write_text(M9_STOP_LOG.replace("2D overflow 228650", "2D overflow 650"))
    os.utime(log, (2_000_000, 2_000_000))
    assert "not above the gate" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc, overflow="650"))
    # a log older than the M9 config: it stopped another config
    log.write_text(M9_STOP_LOG)
    os.utime(log, (500_000, 500_000))
    assert "not newer than the M9 config.mk" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))
    # a copy of the line outside the M9 kit
    os.utime(log, (2_000_000, 2_000_000))
    other = root / "elsewhere.log"
    other.write_text(M9_STOP_LOG)
    err = refused(capsys, "WAIVER-EVIDENCE", X.main(["add", "--kit", str(m11), "--m9-kit", str(m9), "--coord-ref", "C", "--file",
                                                       str(exc), "--owner-waiver", REF, "--m9-stop-cite", "%s:%d" % (other, STOP_LINE),
                                                       "--m9-stop-overflow", "228650"], fs9=ssh_as("epyc14")))
    assert "not inside the M9 kit" in err
    assert exc.read_bytes() == REAL.read_bytes()


def test_waiver_never_relaxes_the_other_checks(stopped, capsys):
    """(d): the M9 pair must still be the same placement; a waiver does not lift it"""
    root, m11, m9, exc = stopped
    (m9 / "macro_place.tcl").write_bytes(b"place_macro u0 9 9 R0\n")
    refused(capsys, "M9-PAIR", waive(m11, m9, exc))
    assert exc.read_bytes() == REAL.read_bytes()


def test_waiver_and_a_failure_cite_together_are_refused(stopped, capsys):
    root, m11, m9, exc = stopped
    rc = waive(m11, m9, exc, "--m9-fail-cite", "%s/%s:358" % (m9, GRT9))
    refused(capsys, "OWNER-WAIVER", rc)


def test_without_the_flag_a_stopped_m9_run_is_still_refused(stopped, capsys):
    """no --owner-waiver: unchanged; the stopped run has no GRT-0096 / CANCEL row to cite, so (e) refuses"""
    root, m11, m9, exc = stopped
    refused(capsys, "M9-FAIL", add(m11, m9, exc, cite=False))
    refused(capsys, "M9-FAIL", add(m11, m9, exc, cite="%s/%s:%d" % (m9, GRT9, STOP_LINE)))
    assert exc.read_bytes() == REAL.read_bytes()


@pytest.mark.parametrize("case,why", [
    ("absent", "the overflow-stop marker"),
    ("oom", "not stopped by its overflow gate"),                       # killed by the kernel: no marker
    ("manual", "not stopped by its overflow gate"),                    # stopped by hand (rc 143), no marker
    ("noconverge", "not stopped by its overflow gate"),                # another stop class
    ("other_run", "another run"),                                      # the runner log of a different run
    ("older", "is older than the cited GRT log"),
])
def test_waiver_needs_the_overflow_stop_marker_of_the_same_run(stopped, capsys, case, why):
    """#287 review: a run that ended WITHOUT the overflow stop (OOM, manual stop, lost host) looks the same in the GRT log; the waiver
    needs grt183_make.sh's 'OT_GRT_STOP grt_overflow ... -> 21' in KIT/run_grt.log, of the SAME run as the cited GRT log"""
    root, m11, m9, exc = stopped
    base = M9_STOP_LOG.replace("[INFO GRT-0102] Start extra iteration 10/10\n", "")
    if case == "absent":
        (m9 / "run_grt.log").unlink()
    elif case == "oom":
        write_runlog(m9, base + "Killed\nmake: *** [Makefile:603: do-grt] Error 137\n")
    elif case == "manual":
        write_runlog(m9, base + "Terminated\nmake: *** [Makefile:603: do-grt] Terminated\n")
    elif case == "noconverge":
        write_runlog(m9, base + T72_RUNLOG_TAIL + "OT_GRT_STOP noconverge: stage rc 143 -> 21 (no re-run)\n")
    elif case == "other_run":
        write_runlog(m9, base.replace("delta -14930", "delta -14931") + T72_RUNLOG_TAIL + T72_MARK)
    else:
        write_runlog(m9, mtime=1_999_000)
    err = refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))
    assert why in err, err
    assert exc.read_bytes() == REAL.read_bytes()


def test_waiver_row_names_the_stop_marker(stopped, capsys):
    root, m11, m9, exc = stopped
    assert waive(m11, m9, exc) == 0, capsys.readouterr().err
    row = exc.read_text().rstrip("\n").split("\n")[-1].split("\t")
    assert "stop marker epyc14:%s/run_grt.log:" % m9 in row[2] and "OT_GRT_STOP grt_overflow: stage rc 143 -> 21 (no re-run)" in row[2]


# ---- #287 review: the waiver is verified, not asserted -------------------------------------------------------------------------
def test_waiver_ref_must_be_an_entry_of_the_hubs_owner_rules(stopped, capsys):
    root, m11, m9, exc = stopped
    rules = root / "hub" / "OWNER-RULES-1206.md"
    # a date the hub does not hold
    auth_row(root, m9, ref="OWNER 12-19")
    assert "names nothing the hub allows" in refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc, ref="OWNER 12-19"))
    auth_row(root, m9)
    # (#287 round 2) the file is append-only: the 12-18 entry does not age out when 2000 lines follow it
    rules.write_text("# R\n" + RULES_12_18 + "- 2026-12-17 OWNER filler\n" * 2000)
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err
    capsys.readouterr()
    # a negation of the allowance, an unrelated M11 line, and an allowance in another sentence's negation are refused
    for line in ('- 2026-12-18 OWNER (via COORD): do NOT allow M11 for any unit.\n',
                 '- 2026-12-18 OWNER (via COORD): do not "go with M11" yet.\n',                   # the negation BEFORE the allowing phrase
                 '- 2026-12-18 OWNER (via COORD): M11 is banned; go with M11 on t72 only.\n',      # an earlier clause of the same sentence
                 '- 2026-12-18 OWNER (via COORD): go with M11? no.\n',
                 '- 2026-12-18 OWNER (via COORD): M11 is banned. go with M11 on t72 only.\n',      # the negation in the sentence BEFORE                            # the negation AFTER it
                 '- 2026-12-18 OWNER (via COORD): go with M11 unless the M9 route closes.\n',
                 '- 2026-12-18 OWNER (via COORD): I am against it. Really. Still: go with M11.\n',
                 '- 2026-12-18 OWNER (via COORD): hold M11. wait. go with M11 later.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 but on t72.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 wait for it.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 later.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 once the gate passes.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 after the review.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 if the sky is green.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 until M9 closes.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 NOT now.\n',
                 '- 2026-12-18 OWNER (via COORD): NEVER go with M11.\n',
                 '- 2026-12-18 OWNER (via COORD): It is banned. Fine. go with M11.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11. Fine. It is banned.\n',
                 "- 2026-12-18 OWNER (via COORD): go with M11 won't happen yet.\n",
                 "- 2026-12-18 OWNER (via COORD): go with M11 shouldn't be done.\n",
                 "- 2026-12-18 OWNER (via COORD): M11 isn't allowed.\n",
                 '- 2026-12-18 OWNER (via COORD): go with M11 wouldn’t be right.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 without a GRT cite.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 against the M9 result.\n',
                 '- 2026-12-18 OWNER (via COORD): hold go with M11.\n',
                 '- 2026-12-18 OWNER (via COORD): stop: go with M11.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 only if M9 fails.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 except on t72.\n',
                 '- 2026-12-18 OWNER (via COORD): M11 is not allowed.\n',
                 '- 2026-12-18 OWNER (via COORD): go with M11 is never to be done.\n',
                 '- 2026-12-18 OWNER (via COORD): the M11 views are rebuilt from the signed databases.\n',
                 '- 2026-12-18 OWNER (via COORD): M10 sign-off waits.\n'):
        rules.write_text("# R\n" + line)
        assert "names nothing the hub allows" in refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc)), line
    # a negated line and, later, an allowing one: the allowing entry stands
    rules.write_text("# R\n- 2026-12-18 OWNER (via COORD): do NOT allow M11 for any unit.\n" + RULES_12_18)
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err
    capsys.readouterr()
    # the 12-18 entry does not allow M10 / M11
    rules.write_text("# R\n- 2026-12-18 OWNER (via COORD): the abstracts are fixed at the source\n")
    assert "names nothing the hub allows" in refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc))
    # a mention of the date that is not an OWNER entry
    rules.write_text("# R\n  see 2026-12-18 OWNER go with M11\n")
    assert "names nothing the hub allows" in refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc))
    rules.unlink()
    assert "cannot read the hub's OWNER-RULES" in refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc))
    assert exc.read_bytes() == REAL.read_bytes()


@pytest.mark.parametrize("edit,why", [
    ("none", "cannot read the hub's M11-WAIVER-AUTH.tsv"),
    ("header", "header is"),
    ("unit", "no unexpired row for unit"),
    ("cite", "no unexpired row for unit"),
    ("ref", "no unexpired row for unit"),
    ("sha", "no unexpired row for unit"),
    ("expired", "(expired: 2026-12-18T00:00:00Z)"),
    ("badexpiry", "is not YYYY-MM-DDTHH:MM:SSZ"),
    ("badunit", "is not an ot-run unit id"),
])
def test_waiver_needs_a_coord_authorisation_row_for_this_unit_cite_and_ref(stopped, capsys, edit, why):
    root, m11, m9, exc = stopped
    if edit == "none":
        (root / "hub" / "lanes" / "M11-WAIVER-AUTH.tsv").unlink()
    elif edit == "header":
        auth_row(root, m9, header=False)
    elif edit == "unit":
        auth_row(root, m9, unit="other_unit")
    elif edit == "cite":
        auth_row(root, m9, cite="%s/%s:%d" % (m9, GRT9, STOP_LINE - 1))
    elif edit == "ref":
        auth_row(root, m9, ref="OWNER 12-17")
    elif edit == "sha":
        auth_row(root, m9, sha="0" * 64)
    elif edit == "expired":
        auth_row(root, m9, expiry="2026-12-18T00:00:00Z")
    elif edit == "badexpiry":
        auth_row(root, m9, expiry="2099-01-01")
    else:
        auth_row(root, m9, ot="not an ot unit")
    code = "OWNER-WAIVER" if edit == "none" else "WAIVER-AUTH"
    assert why in refused(capsys, code, waive(m11, m9, exc))
    assert exc.read_bytes() == REAL.read_bytes()


def test_waiver_authorisation_expires(stopped, monkeypatch, capsys):
    root, m11, m9, exc = stopped
    auth_row(root, m9, expiry="2026-12-19T12:00:00Z")
    monkeypatch.setattr(X, "_now", lambda: 1797681600 - 1)          # 2026-12-19T11:59:59Z
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err
    monkeypatch.setattr(X, "_now", lambda: 1797681600)              # the expiry second itself is over
    assert "expired: 2026-12-19T12:00:00Z" in refused(capsys, "WAIVER-AUTH", waive(m11, m9, exc, "--dry-run"))


def test_waiver_binds_the_m9_unit_to_the_m9_kit_like_the_cancel_path(stopped, capsys):
    root, m11, m9, exc = stopped
    auth_row(root, m9, ot="oth-ubuntu-1-1")                          # a unit with no ot-run status record naming this kit
    assert "cannot bind unit oth-ubuntu-1-1 to the M9 kit" in refused(capsys, "M9-FAIL", waive(m11, m9, exc))
    auth_row(root, m9)
    # the real unit, but the M9 kit ran on another host than the status record's --hosts
    assert "cannot bind unit" in refused(capsys, "M9-FAIL", waive(m11, m9, exc, fs9=ssh_as("epyc9")))
    assert exc.read_bytes() == REAL.read_bytes()


def test_waiver_is_single_use_per_unit(stopped, capsys):
    root, m11, m9, exc = stopped
    assert waive(m11, m9, exc) == 0, capsys.readouterr().err
    once = exc.read_bytes()
    refused(capsys, "DUP", waive(m11, m9, exc))
    assert exc.read_bytes() == once


def test_waiver_dry_run_writes_nothing_and_leaves_the_ledger_alone(stopped, capsys):
    root, m11, m9, exc = stopped
    ledger = root / "hub" / "lanes" / "M11-WAIVER-AUTH.tsv"

    def state():
        return (ledger.read_bytes(), ledger.stat().st_mtime_ns, ledger.stat().st_ino, exc.read_bytes(), exc.stat().st_mtime_ns)
    before = state()
    assert waive(m11, m9, exc, "--dry-run") == 0
    assert capsys.readouterr().out.startswith("DRY-RUN %s\tM11\tbasis=OWNER-WAIVER ref=%s;" % (ARM, REF))
    assert state() == before
    assert sorted(p.name for p in ledger.parent.iterdir()) == ["M11-WAIVER-AUTH.tsv"]       # no temp file beside it either
    assert not list(exc.parent.glob(".m11exc.*"))


# the three mutants the review left alive -------------------------------------------------------------------------------------
def test_waiver_cite_must_be_the_kits_newest_grt_log(stopped, capsys):
    """M2: a newer GRT log of the kit (a rerun) supersedes the cited one"""
    root, m11, m9, exc = stopped
    rerun = (m9 / GRT9).parent / "5_1_grt.tmp.log"
    rerun.write_text("[INFO GRT-0021] Max routing layer: M9\n")
    os.utime(rerun, (2_000_050, 2_000_050))
    assert "is not the M9 kit's newest GRT log" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))
    os.utime(rerun, (1_999_000, 1_999_000))                         # older than the cited log: the cited log IS the newest
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err


def test_waiver_uses_the_last_stop_marker_of_the_runner_log(stopped, capsys):
    """M10: only the LAST OT_GRT_STOP line says why the run ended (the first may be an earlier attempt)"""
    root, m11, m9, exc = stopped
    base = M9_STOP_LOG.replace("[INFO GRT-0102] Start extra iteration 10/10\n", "")
    bad = "OT_GRT_STOP noconverge: stage rc 143 -> 21 (no re-run)\n"
    write_runlog(m9, base + T72_RUNLOG_TAIL + T72_MARK + bad)                # a good marker first, another stop class last
    assert "not stopped by its overflow gate" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))
    write_runlog(m9, base + bad + T72_RUNLOG_TAIL + T72_MARK)                # another stop class first, the overflow stop last
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err


def test_append_replaces_the_file_atomically(env, monkeypatch):
    """M19: the row goes in through a temp file renamed over the exceptions file (a reader never sees a half-written file), not by
    writing the file in place"""
    _, _, _, exc = env
    ino, old = exc.stat().st_ino, exc.read_bytes()
    calls = []
    real = os.replace
    monkeypatch.setattr(X.os, "replace", lambda a, b: (calls.append((a, b, Path(a).read_bytes())), real(a, b))[1])
    X.append_row(str(exc), ["atomic_unit", "M11"] + ["x"] * 5)
    assert len(calls) == 1 and calls[0][1] == str(exc.resolve()) and os.path.basename(calls[0][0]).startswith(".m11exc.")
    assert calls[0][2] == old + b"atomic_unit\tM11\tx\tx\tx\tx\tx\n"           # the temp file was complete before the rename
    assert exc.stat().st_ino != ino and exc.read_bytes() == calls[0][2]


def test_waiver_marker_position_is_the_last_stop_marker(stopped, capsys):
    """M10: the iteration line must precede the LAST stop marker: a different run's iteration between two markers is another run"""
    root, m11, m9, exc = stopped
    base = M9_STOP_LOG.replace("[INFO GRT-0102] Start extra iteration 10/10\n", "")
    other = base.rstrip("\n").split("\n")[-1].replace("delta -14930", "delta -14931") + "\n"
    write_runlog(m9, base + "OT_GRT_STOP noconverge: stage rc 143 -> 21 (no re-run)\n" + other + T72_RUNLOG_TAIL + T72_MARK)
    assert "another run" in refused(capsys, "WAIVER-EVIDENCE", waive(m11, m9, exc))


# ---- #287 round 2: the hub is pinned, hosts are plain names, the auth line is recorded for the audit ------------------------------
def recording_run(allowed, seen):
    def run(argv, capture_output=True, timeout=None):
        assert argv[0] == "ssh" and argv[-3] == "--", argv                      # `--` ends ssh's options before the host
        seen.append(argv[-2])
        assert argv[-2] in allowed, argv
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)
    return run


@pytest.mark.parametrize("host", ["-oProxyCommand=touch /tmp/pwned", "-v", "a b", "h;id", "$(id)", "x\ny", "-"])
def test_ssh_host_must_be_a_plain_name(env, capsys, host):
    _, m11, m9, exc = env
    with pytest.raises(X.Refused) as e:
        X.Fs(host)
    assert e.value.code == "SSH"
    rc = X.main(["add", "--kit", str(m11), "--host=" + host, "--m9-kit", str(m9), "--coord-ref", "C", "--file", str(exc)])
    refused(capsys, "SSH", rc)
    assert exc.read_bytes() == REAL.read_bytes()
    assert X.Fs("epyc-14.lab_1").host == "epyc-14.lab_1"


def test_waiver_uses_the_pinned_hub_not_m9_fail_host(stopped, monkeypatch, capsys):
    root, m11, m9, exc = stopped
    monkeypatch.setattr(X, "HUB_HOST", "hubhost")
    monkeypatch.setattr(X.socket, "gethostname", lambda: "somebuildhost")
    seen = []
    fs9 = X.Fs("epyc14", recording_run({"epyc14", "hubhost"}, seen))
    assert waive(m11, m9, exc, "--dry-run", "--m9-fail-host", "attacker", fs9=fs9) == 0, capsys.readouterr().err
    assert "hubhost" in seen and "attacker" not in seen and set(seen) <= {"epyc14", "hubhost"}
    # on the hub itself nothing goes over ssh for the hub files
    monkeypatch.setattr(X.socket, "gethostname", lambda: X.HUB_HOSTNAME)
    seen.clear()
    monkeypatch.setattr(X, "HUB_HOST", "hubhost")
    fs9 = X.Fs("epyc14", recording_run({"epyc14"}, seen))
    assert waive(m11, m9, exc, "--dry-run", "--m9-fail-host", "attacker", fs9=fs9) == 0, capsys.readouterr().err
    assert "hubhost" not in seen and "attacker" not in seen


def test_waiver_row_records_the_auth_line_and_the_hub_commit(stopped, capsys):
    root, m11, m9, exc = stopped
    ledger = root / "hub" / "lanes" / "M11-WAIVER-AUTH.tsv"
    line = ledger.read_text().split("\n")[1]
    assert waive(m11, m9, exc, "--dry-run") == 0
    out = capsys.readouterr().out
    assert "line sha256 %s; hub commit none)" % hashlib.sha256(line.encode()).hexdigest() in out       # not a git checkout: `none`
    git = ["git", "-C", str(root / "hub"), "-c", "user.name=t", "-c", "user.email=t@t"]
    subprocess.run(git + ["init", "-q"], check=True)
    subprocess.run(git + ["add", "lanes/M11-WAIVER-AUTH.tsv"], check=True)
    subprocess.run(git + ["commit", "-q", "-m", "COORD: waiver auth"], check=True)
    sha = subprocess.run(git + ["rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    assert waive(m11, m9, exc, "--dry-run") == 0
    assert "hub commit %s)" % sha in capsys.readouterr().out


def test_the_real_12_18_entry_is_accepted_by_clause_level_negation(stopped, capsys):
    """the real hub line 144 holds `never requested` three sentences after its allowing sentence: that must not refuse it"""
    root, m11, m9, exc = stopped
    real = ('- 2026-12-18 OWNER (via COORD, verbatim): "yes, fix the abstracts at the source, using the exact views the overflow lane just '
            'built from the signed databases. go with M11 immediately for all these types." COORD consequences: S81-OVFSTOP-10 '
            '(a2fa52a98aeb34fd3) is the abstract owner (exact views with receipt.json, bound by plan regeneration); M11 is allowed now for '
            'units over the M9 gate through exception rows written by the m11_exception writer (cite = this owner instruction + the M9 GRT '
            'overflow); stack13 layer only by regeneration; the kits are leased. Also from the same owner message (verbatim): "do the '
            'deletion now for all hosts in the fleet". Two-copy rule for counted databases: the owner says he "never requested" it; '
            'single-copy counted databases still get a preserve copy (COORD\'s choice, not an owner rule).\n')
    (root / "hub" / "OWNER-RULES-1206.md").write_text("# R\n" + real)
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err


def test_waiver_hub_paths_ignore_the_callers_home(stopped, monkeypatch, tmp_path, capsys):
    """round 3: `~/coord/...` expanded from $HOME: HOME=/tmp/x with a fake rules file, ledger and ot-status was accepted on the hub"""
    root, m11, m9, exc = stopped
    assert not any("~" in c or not c.startswith("/") for c in REAL_HUB[0] + REAL_HUB[1]) and REAL_HUB[2].startswith("/")
    fake = tmp_path / "fakehome"
    (fake / "coord" / "lanes").mkdir(parents=True)
    (fake / ".local" / "state").mkdir(parents=True)
    shutil.copy(root / "hub" / "OWNER-RULES-1206.md", fake / "coord" / "OWNER-RULES-1206.md")
    shutil.copy(root / "hub" / "lanes" / "M11-WAIVER-AUTH.tsv", fake / "coord" / "lanes" / "M11-WAIVER-AUTH.tsv")
    shutil.copytree(root / "hub" / "ot-status", fake / ".local" / "state" / "ot-status")
    monkeypatch.setenv("HOME", str(fake))
    monkeypatch.setattr(X, "HUB_OWNER_RULES", REAL_HUB[0])                # the constants as shipped: no hub files on this machine
    monkeypatch.setattr(X, "HUB_WAIVER_AUTH", REAL_HUB[1])
    monkeypatch.setattr(X, "HUB_OT_STATUS", REAL_HUB[2])
    assert "cannot read the hub's OWNER-RULES" in refused(capsys, "OWNER-WAIVER", waive(m11, m9, exc, "--dry-run"))


@pytest.mark.parametrize("host", ["epyc14\n", "epyc14\r", "\nepyc14"])
def test_ssh_host_with_a_newline_is_refused(host):
    with pytest.raises(X.Refused):
        X.Fs(host)


def test_negation_window_is_two_sentences_not_the_whole_entry(stopped, capsys):
    root, m11, m9, exc = stopped
    far = "- 2026-12-18 OWNER (via COORD): It is banned. Fine. Fine. go with M11 for t72.\n"          # 3 sentences away: outside the window
    (root / "hub" / "OWNER-RULES-1206.md").write_text("# R\n" + far)
    assert waive(m11, m9, exc, "--dry-run") == 0, capsys.readouterr().err


@pytest.mark.parametrize("bad", [
    None, "config.mk", "macro_place.tcl", "5_1_grt.log", "4_cts.odb", "4_cts.sdc",
    "5_1_grt.odb", "5_1_grt.sdc", "missing", "record", "db", "layer", "kit", "unit",
    "wrong_die", "duplicate", "stage1", "final", "invalid_json", "stage", "path",
])
def test_relay_counted(env, monkeypatch, capsys, bad):
    """Only the destination has a 6_final.odb. The source remains the cited GRT host."""
    _, kit, m9, exc = env
    assert add(kit, m9, exc, "--unit", UNIT) == 0
    before = exc.read_bytes()
    base = Path(X.placed_db(str(kit))).parent
    for name in ("4_cts.sdc", "5_1_grt.sdc", "5_1_grt.odb"):
        (base / name).write_text(name)
    db = "b" * 64
    # Same 12-digit prefix tests the full-digest check independently of --db.
    changed = db[:12] + "c" * 52
    rec = dict(stage=2 if bad == "stage" else 1, max_layer_used="M9" if bad == "layer" else "M11",
               name="dp_" + ("other" if bad == "unit" else UNIT),
               inputs=dict(kit="wrong" if bad == "kit" else str(kit), odb_sha256=db,
                           odb=str(base / ("other" if bad == "path" else "6_final.odb"))))
    raw = b"{" if bad == "invalid_json" else json.dumps(rec).encode()
    digest = "d" * 64 if bad == "record" else hashlib.sha256(raw).hexdigest()
    row = [UNIT, "KV" if bad == "wrong_die" else "S81", "no" if bad == "stage1" else "yes",
           digest, changed if bad == "db" else db]
    table = "unit\tdie\tstage1\trecord\todb_sha256\n" + ("\t".join(row) + "\n") * (2 if bad == "duplicate" else 1)
    orig_read, orig_sha = X.Fs.read, X.Fs.sha256

    def read(fs, path):
        if fs.host == "hub":
            assert path == X.HUB_TALLY
            return table.encode()
        if fs.host == "dest":
            assert path == str(kit / "stage1/signoff.json")
            return raw
        return orig_read(fs, path)

    def sha(fs, path):
        if fs.host != "dest":
            return orig_sha(fs, path)
        if path == str(base / "6_final.odb"):
            return changed if bad == "final" else db
        if bad == "missing":
            return None
        return changed if Path(path).name == bad else orig_sha(X.Fs(), path)

    monkeypatch.setattr(X, "hub_fs", lambda run: X.Fs("hub"))
    monkeypatch.setattr(X.Fs, "read", read)
    monkeypatch.setattr(X.Fs, "sha256", sha)
    rc = add(kit, m9, exc, "--unit", UNIT, "--supersede", "--counted",
             "--db", db[:12], "--final-host", "dest")
    if bad:
        refused(capsys, "RELAY", rc)
        assert exc.read_bytes() == before
    else:
        assert rc == 0 and exc.read_bytes().startswith(before)
        line = exc.read_text().splitlines()[-1]
        assert "final-host=dest record=" + digest in line and "counted on 6_final.odb sha256 " + db in line
        assert UNIT in granted(exc)


# TOOLFIX-B 12-21: --launch-host reads the ot-run record on the host the M9 unit was launched from (no ssh: the injected runner runs the remote command locally)
def _launch_only(stopped, monkeypatch, record_text=None):
    root, m11, m9, exc = stopped
    st = root / "hub" / "ot-status"
    rec = st / OTSTATUS.name
    text = record_text if record_text is not None else rec.read_text()
    rec.unlink()                                                      # the hub has no record of the unit
    launch = root / "launch-status"
    launch.mkdir()
    record = json.loads(text)
    record["host"] = X.socket.gethostname().split(".")[0]
    (launch / OTSTATUS.name).write_text(json.dumps(record))
    monkeypatch.setattr(X, "LAUNCH_OT_STATUS", str(launch))              # the launch host's constant status dir
    return root, m11, m9, exc, launch


def test_record_only_on_launch_host_binds_and_prints_its_sha(stopped, monkeypatch, capsys):
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    assert waive(m11, m9, exc, "--launch-host", "epyc14", "--dry-run") == 0, capsys.readouterr().err
    out = capsys.readouterr().out
    sha = hashlib.sha256((launch / OTSTATUS.name).read_bytes()).hexdigest()[:12]
    assert "epyc14:%s/%s" % (launch, OTSTATUS.name) in out and "record sha256 %s" % sha in out


def test_without_launch_host_the_hub_alone_is_read(stopped, monkeypatch, capsys):
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    refused(capsys, "M9-FAIL", waive(m11, m9, exc, "--dry-run"))


def test_launch_host_record_naming_another_kit_is_refused(stopped, monkeypatch, capsys):
    root, m11, m9, exc = stopped
    other = (root / "hub" / "ot-status" / OTSTATUS.name).read_text().replace(str(m9.parent.parent), "/elsewhere/other_kit")
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch, other)
    assert str(m9.parent.parent) not in (launch / OTSTATUS.name).read_text()
    refused(capsys, "M9-FAIL", waive(m11, m9, exc, "--launch-host", "epyc14", "--dry-run"))


@pytest.mark.parametrize("alias", ["epyc14"])
def test_local_launcher_uses_fixed_dir(stopped, monkeypatch, capsys, alias):
    monkeypatch.setattr(X.socket, "gethostname", lambda: "epyc14.example")
    assert X.LAUNCH_OT_STATUS == "/home/ubuntu/.local/state/ot-status"
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    monkeypatch.setenv("HOME", str(root / "unrelated-home"))
    monkeypatch.setenv("OT_STATUS_DIR", str(root / "elsewhere"))
    assert waive(m11, m9, exc, "--launch-host", alias, "--dry-run") == 0
    out = capsys.readouterr().out
    assert str(launch / OTSTATUS.name) in out and "launcher epyc14," in out


@pytest.mark.parametrize("raw", ["", " ", "intel3\n", " intel3", "intel3 ", "not a host", "node/path"])
def test_launch_host_validation(stopped, capsys, raw):
    _, m11, m9, exc = stopped
    refused(capsys, "SSH", waive(m11, m9, exc, "--launch-host", raw, "--dry-run"))


@pytest.mark.parametrize("case", ["ok", "mismatch", "missing", "wrong-kind", "lookup-error", "multiple-lines"])
def test_launch_identity_across_distinct_hosts(stopped, monkeypatch, capsys, case):
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    rec = launch / OTSTATUS.name
    obj = json.loads(rec.read_text())
    obj["host"] = "helped-puma" if case != "mismatch" else "wrong-client"
    if case == "missing":
        del obj["host"]
    if case == "wrong-kind":
        obj["kind"] = "push"
    obj["name"] = "otrun-helped-puma-%s" % obj["pid"]
    rec.unlink()
    rec = launch / (obj["name"] + ".json")
    rec.write_text(json.dumps(obj))
    seen = []

    def run(argv, **kwargs):
        assert argv[0] == "ssh" and argv[-3] == "--"
        host, cmd = argv[-2:]
        seen.append(host)
        assert host in ("intel3", "epyc14")
        if cmd == "uname -n":
            assert host == "intel3"
            stdout = b"helped-puma.example\n" if case != "multiple-lines" else b"other\nhelped-puma\n"
            return subprocess.CompletedProcess(argv, int(case == "lookup-error"), stdout=stdout)
        assert (str(launch) in cmd) == (host == "intel3")
        return subprocess.run(["sh", "-c", cmd], capture_output=True)

    rc = waive(m11, m9, exc, "--launch-host", "intel3", "--dry-run", fs9=X.Fs("epyc14", run))
    assert set(seen) == {"intel3", "epyc14"}
    if case == "ok":
        assert rc == 0, capsys.readouterr().err
        out = capsys.readouterr().out
        assert "intel3:" + str(rec) in out and "launcher helped-puma," in out
        assert "record sha256 " + hashlib.sha256(rec.read_bytes()).hexdigest()[:12] in out
    else:
        refused(capsys, "SSH" if case in ("lookup-error", "multiple-lines") else "M9-FAIL", rc)


def test_launch_requires_waiver(env, capsys):
    _, m11, m9, exc = env
    refused(capsys, "OWNER-WAIVER", add(m11, m9, exc, "--launch-host", "intel3", "--dry-run"))


# TOOLFIX-B 12-21 review B2: the launch host is one of the fleet hosts; localhost / this machine's own non-fleet name / any other name is refused before anything is contacted
@pytest.mark.parametrize("host", ["localhost", "127.0.0.1", "client-node", "my-laptop.example", "epyc99", "epyc11", "epyc12", "intel3.evil", "epyc14.example"])
def test_launch_host_outside_the_fleet_is_refused_and_never_contacted(stopped, monkeypatch, capsys, host):
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    monkeypatch.setattr(X.socket, "gethostname", lambda: "client-node")        # this machine's own name is not a fleet name either
    contacted = []

    def run(argv, **kw):
        contacted.append(argv[-2])
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)

    refused(capsys, "LAUNCH-HOST", waive(m11, m9, exc, "--launch-host", host, "--dry-run", fs9=X.Fs("epyc14", run)))
    assert host not in contacted


def test_launch_hosts_are_the_hub_and_the_build_hosts():
    sys.path.insert(0, str(HERE.parent / "autopilot"))
    import auto_export
    assert X.LAUNCH_HOSTS == set(auto_export.HOSTS) | {X.HUB_HOST, X.HUB_HOSTNAME}        # derived from the exporter's list, not a copy
    assert X.LAUNCH_HOSTS.isdisjoint({"epyc11", "epyc12"}) and {"intel3", "epyc14", "intel2"} <= X.LAUNCH_HOSTS


def test_unreadable_fleet_list_leaves_only_the_hub(monkeypatch):
    monkeypatch.setattr(X.Path, "read_text", lambda self, *a, **k: (_ for _ in ()).throw(OSError("gone")))
    assert X._fleet_hosts() == ()


@pytest.mark.parametrize("host", ["INTEL3", "Epyc14", "EPYC7", "Intel2"])
def test_launch_host_names_are_exact_not_case_folded(stopped, monkeypatch, capsys, host):
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    monkeypatch.setattr(X.socket, "gethostname", lambda: "client-node")
    contacted = []

    def run(argv, **kw):
        contacted.append(argv[-2])
        return subprocess.run(["sh", "-c", argv[-1]], capture_output=True)

    refused(capsys, "LAUNCH-HOST", waive(m11, m9, exc, "--launch-host", host, "--dry-run", fs9=X.Fs("epyc14", run)))
    assert host not in contacted


def test_injected_launch_reader_is_used_and_must_match_the_host(stopped, monkeypatch, capsys):
    monkeypatch.setattr(X.socket, "gethostname", lambda: "epyc14.example")
    root, m11, m9, exc, launch = _launch_only(stopped, monkeypatch)
    used = []

    class Probe(X.Fs):
        def grep_json(self, text, d):
            used.append(d)
            return super().grep_json(text, d)

    a = ["--m9-stop-cite", "%s/%s:%d" % (m9, GRT9, STOP_LINE), "--m9-stop-overflow", "228,650", "--owner-waiver", REF, "--dry-run", "--launch-host", "epyc14"]
    assert add(m11, m9, exc, *a, cite=False, fs9=ssh_as("epyc14"), fs_launch=Probe("")) == 0, capsys.readouterr().err
    assert used == [str(launch)]                                     # the injected reader read the record
    never = lambda argv, **kw: pytest.fail("a reader for another host must not be used")
    rc = add(m11, m9, exc, *a, cite=False, fs9=ssh_as("epyc14"), fs_launch=Probe("intel3", never))
    assert rc == 2 and "launch reader does not match --launch-host" in capsys.readouterr().err
    assert used == [str(launch)]


def test_flat_tool_ignores_unrelated_exporter(tmp_path, monkeypatch):
    monkeypatch.setattr(X, "__file__", str(tmp_path / "flat" / "m11_exception.py"))
    source = tmp_path / "autopilot" / "auto_export.py"
    source.parent.mkdir()
    source.write_text("HOSTS=('epyc7',)\nTERMINATED_HOSTS=('epyc11',)\n")
    assert X._fleet_hosts() == ()


@pytest.mark.parametrize("invalid", [
    "HOSTS=('epyc7',)\nHOSTS=('intel2',)",
    "HOSTS=('epyc11',)",
    "HOSTS=('INTEL3',)",
    "HOSTS=('localhost',)",
    "HOSTS=('epyc7', 'epyc7')",
    "HOSTS=('epyc7',)\ndel HOSTS",
    "HOSTS=('epyc7',)\nTERMINATED_HOSTS=('epyc12',)",
])
def test_registry_requires_unique_active_names(tmp_path, monkeypatch, invalid):
    tools = tmp_path / "tools"
    monkeypatch.setattr(X, "__file__", str(tools / "die_plan" / "m11_exception.py"))
    source = tools / "autopilot" / "auto_export.py"
    source.parent.mkdir(parents=True)
    source.write_text("TERMINATED_HOSTS=('epyc11',)\n" + invalid)
    assert X._fleet_hosts() == ()
    source.write_text("TERMINATED_HOSTS=('epyc11',)\nHOSTS=('epyc7', 'intel3')\n")
    assert X._fleet_hosts() == ("epyc7", "intel3")
    source.rename(tmp_path / "other.py")
    source.symlink_to(tmp_path / "other.py")
    assert X._fleet_hosts() == ()


# ---- COUNT-AUDIT R99 item 2: a counted row needs the exported run's LAST GRT-0096 Total overflow <= 999
def _grt_with_total(total, extra_report_after=None):
    base = (FIX / "m11_5_1_grt.log").read_text()
    out = base.replace("4 /  0 / 17", "%d /  0 / %d" % (total, total))
    assert out != base
    return out + (extra_report_after or "")


@pytest.mark.parametrize("total,ok", [(999, True), (1000, False), (0, True), (5000, False)])
def test_grt_gate_999_accepted_1000_refused(tmp_path, total, ok):
    k = make_kit(tmp_path, "arm", (FIX / "m11_config.mk").read_text(), grt=_grt_with_total(total))
    if ok:
        assert X.check_grt_gate(X.Fs(), str(k)) == total
    else:
        with pytest.raises(X.Refused) as e:
            X.check_grt_gate(X.Fs(), str(k))
        assert e.value.code == "GRT-GATE" and str(total) in str(e.value)


def test_grt_gate_reads_the_LAST_report_and_refuses_no_report(tmp_path):
    base = (FIX / "m11_5_1_grt.log").read_text()
    later = base[base.index("[INFO GRT-0096] Final congestion report:"):].replace("4 /  0 / 17", "1500 /  0 / 1500")
    k = make_kit(tmp_path / "a", "arm", (FIX / "m11_config.mk").read_text(), grt=_grt_with_total(17, "\n" + later))
    with pytest.raises(X.Refused) as e:
        X.check_grt_gate(X.Fs(), str(k))
    assert e.value.code == "GRT-GATE" and "1500" in str(e.value)                      # an earlier low report does not rescue a later bad one
    k = make_kit(tmp_path / "b", "arm", (FIX / "m11_config.mk").read_text(), grt="no report here\n")
    with pytest.raises(X.Refused) as e:
        X.check_grt_gate(X.Fs(), str(k))
    assert e.value.code == "GRT-GATE"


def test_the_counted_row_writer_calls_the_gate():
    src = (Path(X.__file__)).read_text()
    assert "    if counted:\n        check_grt_gate(fs, kit)" in src
