"""CONG-MACROS-UNKNOWN 12-16: the in-kit congestion judge (ovf_record -> cong_work -> cong_features / cong_classify) read the kit's macros
from review/macros.tsv only, and a kit without that file was classified as if it had no macros (leaf1/F on epyc9: 27 macros in its
3_place.odb, record H-STARVED with "macros 0% of the die").  Now a kit with macro LEFs and no macro row in review/macros.tsv takes its
macros from its placed ODB -- read by `failfast_rules.py cong-macros` in grt183_make.sh BEFORE the GRT starts (ot_cong_macros.tsv), the
judge only reads that file -- or its class is UNLOCATED with reason "macros unknown": never a zero-macro class.  Local; a stand-in script
plays OpenROAD.
    python3 -m pytest -q tools/die_plan/test_cong_macros_unknown.py"""
import json
import os
import stat
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "physical/common_flow"))
import failfast_rules as R  # noqa: E402

DESIGN = "dp_ot_s81sl_leaf__t29"
PAIR_LEF = ("MACRO pair\n  SIZE 300 BY 800 ;\n  OBS\n" + "".join("    LAYER M%d ;\n      RECT 0 0 300 800 ;\n" % i for i in range(1, 6))
            + "  END\nEND pair\n")
MACROS_TSV = "name\tmaster\tx0\ty0\tx1\ty1\nu0\tpair\t100\t100\t400\t900\nu1\tpair\t460\t100\t760\t900\n"
ODB_DUMP = "OpenROAD banner\nOT_MACRO\tu0\tpair\t100.0\t100.0\t400.0\t900.0\nOT_MACRO\tu1\tpair\t460.0\t100.0\t760.0\t900.0\nOT_MACRO_COUNT 2\n"
DUMP_BODY = "printf '%s'" % ODB_DUMP.replace("\t", "\\t").replace("\n", "\\n")


def rpt(boxes):
    return "".join("violation type: Horizontal congestion\n\tsrcs: net:u.a[%d]\n\tcomment: capacity:20 usage:30 congestion:10\n"
                   "\tbbox = (%s, %s) - (%s, %s) on Layer -\n" % (i, x, y, x + 0.5, y + 0.5) for i, (x, y) in enumerate(boxes))


def kit(tmp_path, macros_tsv=False, macro_lefs=True, odb=True, config_extra="", name="work"):
    """a stopped kit whose overflow sits over macro u0 (x 100-400, y 100-900), nearly all of it on M6 (horizontal): with its macros it
    is OVER-MACRO; read as a kit without macros it is H-STARVED (the leaf1/F record)"""
    k = tmp_path / name
    lg, rp, rs = (k / ("run/%s/asap7/%s/base" % (d, DESIGN)) for d in ("logs", "reports", "results"))
    for d in (lg, rp, rs, k / "review"):
        d.mkdir(parents=True)
    total = 50000
    (lg / "5_1_grt.log").write_text("[INFO GRT-0096] Final congestion report:\nM6   100  50  50.00%%   3 /  0 / %d\nM7   100  50  50.00%%   0 /  3 / 7\n"
                                    "Total        1000       500           50.00%%             3 /  3 / %d\n" % (total - 7, total))
    (rp / "congestion.rpt").write_text(rpt([(x, y) for x in range(150, 350, 8) for y in range(200, 800, 8)]))
    (k / "config.mk").write_text("export DIE_AREA = 0 0 1000 1000\nexport MAX_ROUTING_LAYER = M8\n" + config_extra)
    if macros_tsv:
        (k / "review/macros.tsv").write_text(MACROS_TSV)
    if macro_lefs:
        (k / "macros").mkdir()
        (k / "macros/pair.lef").write_text(PAIR_LEF)
    if odb:
        (rs / "3_place.odb").write_bytes(b"odb")
    return k


def odb_path(k):
    return k / "run/results/asap7" / DESIGN / "base/3_place.odb"


def fake_openroad(tmp_path, monkeypatch, body):
    """OPENROAD_EXE -> a script that logs its arguments, the dump Tcl and the ODB it was handed, then runs `body`"""
    exe = tmp_path / "bin/openroad"
    exe.parent.mkdir(exist_ok=True)
    exe.write_text("#!/bin/sh\necho \"$@\" >> %s/calls\n/bin/cat \"$4\" >> %s/tcl\necho \"$OT_CONG_MACRO_ODB\" > %s/odb\n%s\n"
                   % (tmp_path, tmp_path, tmp_path, body))
    exe.chmod(exe.stat().st_mode | stat.S_IXUSR)
    monkeypatch.setenv("OPENROAD_EXE", str(exe))
    monkeypatch.delenv("OT_CONG_MACRO_DUMP", raising=False)
    return tmp_path / "calls"


@pytest.fixture(autouse=True)
def no_real_openroad(monkeypatch, tmp_path):
    """no OpenROAD of the test machine: only a test's own stand-in (fake_openroad) is ever found"""
    monkeypatch.setattr(R, "OPENROAD_BIN", str(tmp_path / "no-such-openroad"), raising=False)
    monkeypatch.setenv("PATH", "/nonexistent")
    monkeypatch.delenv("OPENROAD_EXE", raising=False)
    monkeypatch.delenv("OT_CONG_MACRO_DUMP", raising=False)


def cong_macros(k):
    """the grt183_make.sh step before the GRT: failfast_rules.py cong-macros WORK"""
    return R.macros_cache_write(str(k))


# ---------------------------------------------------------------------------------------------------- in-kit judge
def test_macros_read_before_the_grt_make_the_stop_over_macro(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, DUMP_BODY)
    k = kit(tmp_path)
    assert cong_macros(k).startswith("OT_CONG_MACROS written: ")
    args = calls.read_text().split()
    assert args[:3] == ["-no_init", "-no_splash", "-exit"] and not os.path.exists(args[3])      # the Tcl is removed
    tcl = (tmp_path / "tcl").read_text()
    assert "read_db $::env(OT_CONG_MACRO_ODB)" in tcl and "isBlock" in tcl and "write_db" not in tcl      # read only
    assert (tmp_path / "odb").read_text().strip() == str(odb_path(k))
    calls.unlink()
    # the stop: the judge reads the cache, never starts OpenROAD
    line = R.ovf_judge(str(k), 0.0, env={}, route=True)
    assert " cong_class=OVER-MACRO fix=m9-grant; " in line and not calls.exists()
    rec = json.loads((k / R.NEXT_NAME).read_text())
    c = rec["cong"]
    assert rec["cong_class"] == "OVER-MACRO" and c["shares"]["macro"] == 1.0 and c["free_layers_over_macro"] == ["M6", "M7", "M8"]
    assert R.cong_features(str(k))["macros_source"].endswith("ot_cong_macros.tsv (2 block instances of %s)" % odb_path(k))
    # a second grt183_make.sh run keeps a current cache
    assert cong_macros(k).startswith("OT_CONG_MACROS current: ") and not calls.exists()


def test_macro_lefs_without_macros_and_no_cache_are_unlocated_never_zero_macros(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, DUMP_BODY)
    k = kit(tmp_path)
    c = R.cong_work(str(k))
    assert c["class"] == "UNLOCATED" and c["fix"] == "none" and c["gen_env"] == {} and c["reason"] == "macros unknown"
    assert "macros.tsv does not exist" in c["evidence"] and "macros/pair.lef" in c["evidence"] and "no ot_cong_macros.tsv" in c["evidence"]
    assert "shares" not in c and "macro_area_frac" not in c
    line = R.ovf_judge(str(k), 0.0, env={}, route=True)
    assert "cong_class=UNLOCATED fix=none" in line
    rec = json.loads((k / R.NEXT_NAME).read_text())
    assert rec["cong_class"] == "UNLOCATED" and rec["fix"] == "none" and rec["cong"]["reason"] == "macros unknown"
    assert not calls.exists()      # the judge never starts OpenROAD, even when one is there


def test_stale_cache_is_not_used(tmp_path, monkeypatch):
    fake_openroad(tmp_path, monkeypatch, DUMP_BODY)
    k = kit(tmp_path)
    cong_macros(k)
    odb_path(k).write_bytes(b"a new placement")      # placed again after the dump
    c = R.cong_work(str(k))
    assert c["class"] == "UNLOCATED" and "the placed database now is" in c["evidence"]


def test_platform_macro_lef_in_additional_lefs_counts_as_macros(tmp_path):
    # no macros/ dir: a fakeram LEF from the platform in ADDITIONAL_LEFS is a macro too; standard-cell LEFs are not
    k = kit(tmp_path, macro_lefs=False, config_extra="export ADDITIONAL_LEFS = $(PLATFORM_DIR)/lef/fakeram7_256x32.lef\n"
                                                      "export ADDITIONAL_LEFS += $(PLATFORM_DIR)/lef/asap7sc7p5t_28_L_1x_220121a.lef\n")
    c = R.cong_work(str(k))
    assert c["class"] == "UNLOCATED" and "fakeram7_256x32.lef" in c["evidence"] and "asap7sc7p5t" not in c["evidence"]


def test_platform_macro_lef_gives_blocked_layers(tmp_path, monkeypatch):
    # fakeram from the platform (ADDITIONAL_LEFS $(PLATFORM_DIR)): its OBS layers are read too, so the free layers over it are known
    plat = tmp_path / "platform"
    (plat / "lef").mkdir(parents=True)
    (plat / "lef/fakeram.lef").write_text(PAIR_LEF)
    monkeypatch.setenv("PLATFORM_DIR", str(plat))
    fake_openroad(tmp_path, monkeypatch, DUMP_BODY)
    k = kit(tmp_path, macro_lefs=False, config_extra="export ADDITIONAL_LEFS = $(PLATFORM_DIR)/lef/fakeram.lef\n")
    cong_macros(k)
    c = R.cong_work(str(k))
    assert c["class"] == "OVER-MACRO" and c["free_layers_over_macro"] == ["M6", "M7", "M8"]


def test_header_only_macros_tsv_with_macro_lefs_is_not_zero_macros(tmp_path):
    k = kit(tmp_path)
    (k / "review/macros.tsv").write_text(MACROS_TSV.splitlines()[0] + "\n")      # a dump cut after its header
    c = R.cong_work(str(k))
    assert c["class"] == "UNLOCATED" and c["reason"] == "macros unknown" and "holds no macro row" in c["evidence"]


def test_kit_path_with_glob_characters(tmp_path):
    k = kit(tmp_path, name="leaf[1]")
    assert R.kit_macro_evidence(str(k)) == ["macros/pair.lef"]
    # (the rest of the judge globs run/logs under the raw kit path: a pre-existing limit for such paths, not changed here)


# ---------------------------------------------------------------------------------------------------- cong-macros (before the GRT)
@pytest.mark.parametrize("body, why", [
    ("exec /bin/sleep 5", "took over 1 s"),
    ("printf 'OT_MACRO\\tu0\\tpair\\t100\\t100\\t400\\t900\\nOT_MACRO_COUNT 2\\n'", "could not read the macros"),   # a short dump
    ("printf 'OT_MACRO_COUNT \\n'", "could not read the macros"),                                               # a cut count line
    ("echo '[ERROR ODB-0001] cannot read'; exit 1", "could not read the macros"),
])
def test_failed_odb_read_writes_no_cache_and_the_stop_is_unlocated(tmp_path, monkeypatch, body, why):
    fake_openroad(tmp_path, monkeypatch, body)
    monkeypatch.setattr(R, "CONG_MACRO_DUMP_S", 1, raising=False)
    k = kit(tmp_path)
    out = cong_macros(k)
    assert out.startswith("OT_CONG_MACROS unknown: ") and why in out
    assert not (k / "run/results/asap7" / DESIGN / "base/ot_cong_macros.tsv").exists()
    c = R.cong_work(str(k))
    assert c["class"] == "UNLOCATED" and c["reason"] == "macros unknown"


def test_no_placed_odb(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 0")
    out = cong_macros(kit(tmp_path, odb=False))
    assert "no placed database" in out and not calls.exists()


@pytest.mark.parametrize("where", ["env", "config.mk"])
def test_switch_off_never_starts_openroad(tmp_path, monkeypatch, where):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 0")
    if where == "env":
        monkeypatch.setenv("OT_CONG_MACRO_DUMP", "0")
    k = kit(tmp_path, config_extra="export OT_CONG_MACRO_DUMP = 0\n" if where == "config.mk" else "")
    assert "OT_CONG_MACRO_DUMP = 0" in cong_macros(k) and not calls.exists()
    assert R.cong_work(str(k), read_odb=True)["class"] == "UNLOCATED" and not calls.exists()


def test_cong_macros_skips_kits_with_macro_rows_or_no_macro_lef(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 1")
    assert "skip" in cong_macros(kit(tmp_path / "a", macros_tsv=True))
    assert "skip" in cong_macros(kit(tmp_path / "b", macro_lefs=False))
    assert not calls.exists()


def test_odb_of_the_judged_run_dir_only(tmp_path, monkeypatch):
    fake_openroad(tmp_path, monkeypatch, "echo OT_MACRO_COUNT 0")
    k = kit(tmp_path)
    other = k / "run/results/asap7/aaa_old_design/base"
    other.mkdir(parents=True)
    (other / "3_place.odb").write_bytes(b"odb")
    cong_macros(k)
    assert (tmp_path / "odb").read_text().strip() == str(odb_path(k))
    # a stop log handed over by path (reclass_next_iteration.py) names its own run dir
    log = str(k / "run/logs/asap7/aaa_old_design/base/5_1_grt.log")
    assert R.results_dir(str(k), log) == str(other)
    assert R.results_dir(str(k), str(k / "run/reports/asap7/aaa_old_design/base/5_1_grt.log")) == str(other)


def test_odb_with_no_block_instance_is_a_measured_zero(tmp_path, monkeypatch):
    # macro LEFs in the kit but no macro instance in the placed design: zero macros is then measured, and the kit is classified
    fake_openroad(tmp_path, monkeypatch, "echo OT_MACRO_COUNT 0")
    k = kit(tmp_path)
    cong_macros(k)
    c = R.cong_work(str(k))
    assert c["class"] == "H-STARVED" and c["macro_area_frac"] == 0.0


def test_offline_cong_class_reads_the_odb_itself(tmp_path, monkeypatch, capsys):
    fake_openroad(tmp_path, monkeypatch, DUMP_BODY)
    k = kit(tmp_path)
    assert R.main(["cong-class", str(k)]) == 0
    assert json.loads(capsys.readouterr().out)["class"] == "OVER-MACRO"
    assert not (k / "run/results/asap7" / DESIGN / "base/ot_cong_macros.tsv").exists()      # read only


def test_grt183_make_puts_the_dump_at_the_top_of_the_grt_stage(tmp_path):
    # the wrapper runs the whole make (floorplan .. route): the dump goes into the container's global_route.tcl copy, line 1, so it runs
    # once placement is final and before the GRT loads its design
    import subprocess
    sh = (HERE.parents[1] / "physical/common_flow/grt183_make.sh").read_text()
    i = sh.index("OT_CONG_MACROS hook")
    blk = sh[sh.rindex("\nif ", 0, i) + 1:sh.index("\nfi\n", i) + 4]
    assert "cong-macros" not in sh[sh.index('\nwatch_run "$@"; rc=$?') - 400:sh.index('\nwatch_run "$@"; rc=$?')]
    # run the wrapper's block on a stand-in global_route.tcl: the hook is line 1, once, and says when it failed
    w = tmp_path / "w"
    w.mkdir()
    (w / "failfast_rules.py").write_text("")
    gr = tmp_path / "global_route.tcl"
    gr.write_text("load_design 4_cts.odb 4_cts.sdc\n")
    for _ in range(2):
        subprocess.run(["/bin/bash", "-c", blk], env=dict(os.environ, S=str(gr), W=str(w), PATH="/usr/bin:/bin"), check=True)
    lines = gr.read_text().splitlines()
    assert lines[1] == "load_design 4_cts.odb 4_cts.sdc" and lines[0].endswith(";# OT_CONG_MACROS hook")
    assert lines[0].startswith("if {[catch {exec -ignorestderr timeout --foreground 120 python3 -I %s/failfast_rules.py cong-macros %s} ot_cm]} "
                               "{ puts \"OT_CONG_MACROS hook failed: $ot_cm\" } else { puts $ot_cm }" % (w, w))


def test_results_dir_through_a_symlinked_kit_parent(tmp_path):
    k = kit(tmp_path)
    link = tmp_path / "kits"
    link.symlink_to(tmp_path)
    via = link / "work"
    other = k / "run/logs/asap7/hc_other/base"
    other.mkdir(parents=True)
    log = os.path.realpath(str(other / "5_1_grt.log"))      # reclass hands over the resolved log path
    assert R.results_dir(str(via), log) == str(via / "run/results/asap7/hc_other/base")


def test_cong_macros_takes_the_stage_results_dir(tmp_path, monkeypatch):
    fake_openroad(tmp_path, monkeypatch, "echo OT_MACRO_COUNT 0")
    k = kit(tmp_path)
    var = k / "run/results/asap7" / DESIGN / "var2"
    var.mkdir()
    (var / "3_place.odb").write_bytes(b"odb")
    monkeypatch.setenv("RESULTS_DIR", str(var))      # ORFS inside the GRT stage: the run's own platform / design / variant
    assert cong_macros(k).startswith("OT_CONG_MACROS written: ")
    assert (var / "ot_cong_macros.tsv").is_file() and (tmp_path / "odb").read_text().strip() == str(var / "3_place.odb")


def test_cache_is_current_after_the_kit_moves(tmp_path, monkeypatch):
    # written inside the container (/work), read on the host: the stamp is the ODB's name, mtime and size, not its path
    import shutil
    fake_openroad(tmp_path, monkeypatch, DUMP_BODY)
    k = kit(tmp_path)
    cong_macros(k)
    moved = tmp_path / "host_view"
    shutil.copytree(k, moved, copy_function=shutil.copy2)
    os.utime(odb_path(moved), ns=(os.stat(odb_path(k)).st_atime_ns, os.stat(odb_path(k)).st_mtime_ns))
    assert R.cong_work(str(moved))["class"] == "OVER-MACRO"


# ---------------------------------------------------------------------------------------------------- unchanged
def test_kit_with_macros_tsv_is_unchanged_and_never_reads_the_odb(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 1")
    k = kit(tmp_path, macros_tsv=True)
    c = R.cong_work(str(k))
    assert c["class"] == "OVER-MACRO" and c["shares"]["macro"] == 1.0 and not calls.exists()


def test_features_name_the_macros_file_they_read(tmp_path):
    k = kit(tmp_path, macros_tsv=True)
    assert R.cong_features(str(k))["macros_source"] == str(k / "review/macros.tsv")


def test_kit_without_any_macro_is_unchanged_and_never_reads_the_odb(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 1")
    c = R.cong_work(str(kit(tmp_path, macro_lefs=False)), read_odb=True)
    assert c["class"] == "H-STARVED" and not calls.exists()      # nothing in sight says there are macros: the zero is the kit's own


def test_macros_unknown_does_not_touch_classes_that_never_read_macros(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 1")
    k = kit(tmp_path)
    # below 1000 overflow: NOT-CONGESTED as before, and the placed database is never read
    (k / ("run/logs/asap7/%s/base/5_1_grt.log" % DESIGN)).write_text(
        "[INFO GRT-0096] Final congestion report:\nM6   100  50  50.00%   0 /  0 / 500\nTotal        1000       500     50.00%    0 /  0 / 500\n")
    # the fixture's congestion report is the 50000-overflow one; empty it too, or the kit asserts a total of 500 beside a report of 50000
    # and CONG-CLASS-MEASURED 12-16 refuses to class it (UNMEASURED).  This test is about never reading the ODB, not about that conflict.
    (k / ("run/reports/asap7/%s/base/congestion.rpt" % DESIGN)).write_text("")
    assert R.cong_work(str(k), read_odb=True)["class"] == "NOT-CONGESTED" and not calls.exists()


def test_no_report_never_reads_the_odb(tmp_path, monkeypatch):
    calls = fake_openroad(tmp_path, monkeypatch, "exit 1")
    k = kit(tmp_path)
    (k / ("run/reports/asap7/%s/base/congestion.rpt" % DESIGN)).unlink()
    assert R.cong_work(str(k), read_odb=True)["class"] == "H-STARVED" and not calls.exists()      # layers only, as before
