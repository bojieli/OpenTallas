"""reclass_next_iteration never classifies on partial input (RECLASS-LOG-PATH 12-16, S81-LEAF-OVF / S81-SVC-HI-RELAUNCH 12-15).
Synthetic kits: an H-starved open-area stop whose recorded log 5_1_grt.tmp.log was renamed 5_1_grt.log (main printed OPEN-HOTSPOT), logs
outside run/logs/asap7/*/base, no log at all, a log from another run, an iteration stop named by its GRT log, and kits without macros.tsv."""
import json, os, subprocess, sys, time
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reclass_next_iteration as RC

TOTAL = 8200
TABLE = ("[INFO GRT-0096] Final congestion report:\n"
         "Layer         Resource        Demand        Usage (%%)    Max H / Max V / Total Overflow\n"
         "M3           1000           500           50.00%%             0 /  5 / 200\n"
         "M6           1000           500           50.00%%             9 /  0 / 4000\n"
         "M8           1000           500           50.00%%             9 /  0 / 4000\n"
         "Total        3000          1500           50.00%%             9 /  5 / %d\n")


def rpt(boxes, kind="Horizontal"):
    return "".join("violation type: %s congestion\n\tsrcs: net:u.a[%d]\n\tcomment: capacity:20 usage:30 congestion:10\n"
                   "\tbbox = (%s, %s) - (%s, %s) on Layer -\n" % (kind, i, x, y, x + 0.5, y + 0.5) for i, (x, y) in enumerate(boxes))


def kit(tmp_path, log="5_1_grt.log", logdir="run/logs/asap7/dp_t29/base", recorded="5_1_grt.tmp.log", total=TOTAL, iteration=None):
    """a stopped kit: open-area hot spot, 97 % of the overflow on M6/M8 (H-STARVED with the table, OPEN-HOTSPOT without it), no macros"""
    k = tmp_path / "kit"
    rp = k / "run/reports" / Path(*Path(logdir).parts[2:])       # the run dir of the log (run/logs/<p>/<d>/<v> -> run/reports/<p>/<d>/<v>)
    rp.mkdir(parents=True, exist_ok=True)
    if log:
        (k / logdir).mkdir(parents=True, exist_ok=True)
        (k / logdir / log).write_text(TABLE % total)
    (rp / "congestion.rpt").write_text(rpt([(x, y) for x in range(150, 190, 4) for y in range(200, 240, 4)]))
    (k / "config.mk").write_text("export DIE_AREA = 0 0 1000 1000\nexport MAX_ROUTING_LAYER = M9\n"
                                 "export ADDITIONAL_LEFS += $(PLATFORM_DIR)/lef/asap7sc7p5t_28_L_1x_220121a.lef\n")
    (k / "NEXT_ITERATION.json").write_text(json.dumps({"schema": "opentallas.next_iteration.v1", "type": "t29", "work": "/work",
                                                       "rule": "FINAL_OVERFLOW", "overflow": TOTAL, "cong_class": "H-STARVED",
                                                       "fix": "grow-height", "cong": {"total": TOTAL}, "iteration": iteration,
                                                       "log": recorded}))
    return k


def add_macros(k, tsv=True):
    """two macro blocks over the hot spot; their LEF in macros/ (and the review dump unless tsv=False)"""
    (k / "macros").mkdir()
    (k / "macros/blk.lef").write_text("MACRO blk\n  SIZE 100 BY 100 ;\n  OBS\n" +
                                      "".join("    LAYER M%d ;\n      RECT 0 0 100 100 ;\n" % i for i in range(1, 6)) + "  END\nEND blk\n")
    rows = "name\tmaster\tx0\ty0\tx1\ty1\nu0\tblk\t140\t190\t170\t250\nu1\tblk\t172\t190\t200\t250\n"
    if tsv:
        (k / "review").mkdir()
        (k / "review/macros.tsv").write_text(rows)
    return rows


def test_renamed_stop_log_is_found_and_classified_with_its_layer_table(tmp_path):
    k = kit(tmp_path)                       # recorded 5_1_grt.tmp.log, on disk 5_1_grt.log (the leaf1/F case)
    out = RC.reclass(k)
    assert out["now"]["cong_class"] == "H-STARVED", out["now"]
    assert "M6:4000" in out["now"]["evidence"] and out["inputs"]["log"].endswith("run/logs/asap7/dp_t29/base/5_1_grt.log")
    assert json.loads((k / "NEXT_ITERATION.reclass.json").read_text())["now"]["cong_class"] == "H-STARVED"


@pytest.mark.parametrize("logdir,log", [("run/logs/nangate45/dp_t29/v2", "5_1_grt.log"),          # another platform / variant
                                        ("run/reports/asap7/dp_t29/base", "5_1_grt.tmp.log")])   # the log copied next to the reports
def test_log_outside_the_asap7_base_dir_is_found(tmp_path, logdir, log):
    k = kit(tmp_path, log=log, logdir=logdir)
    out = RC.reclass(k)
    assert out["now"]["cong_class"] == "H-STARVED" and out["inputs"]["log"].endswith(logdir + "/" + log)


def test_recorded_name_wins_over_the_final_log(tmp_path):
    k = kit(tmp_path, recorded="5_1_grt.tmp.log", log="5_1_grt.tmp.log")
    lg = k / "run/logs/asap7/dp_t29/base"
    (lg / "5_1_grt.log").write_text((TABLE % TOTAL).replace("M6 ", "M5 ").replace("M8 ", "M7 "))     # same Total, vertical layers
    out = RC.reclass(k, out_path="-")
    assert out["inputs"]["log"].endswith("/5_1_grt.tmp.log") and out["now"]["cong_class"] == "H-STARVED"


def test_recorded_log_from_another_run_is_passed_over(tmp_path):
    k = kit(tmp_path, recorded="5_1_grt.tmp.log", log="5_1_grt.log")
    (k / "run/logs/asap7/dp_t29/base/5_1_grt.tmp.log").write_text(TABLE % 123)                      # a later rerun's partial log
    out = RC.reclass(k, out_path="-")
    assert out["inputs"]["log"].endswith("/5_1_grt.log") and out["now"]["cong_class"] == "H-STARVED"


def test_no_log_fails_loudly_and_writes_unlocated(tmp_path):
    k = kit(tmp_path, log=None)
    with pytest.raises(RC.ReclassInputError, match=r"GRT log not found: tried run/logs/\*\*/5_1_grt.tmp.log, run/logs/\*\*/5_1_grt.log, "
                                                   r"run/reports/\*\*/5_1_grt\*.log"):
        RC.reclass(k)
    rec = json.loads((k / "NEXT_ITERATION.reclass.json").read_text())
    assert rec["now"]["cong_class"] == "UNLOCATED" and "GRT log not found" in rec["error"]


def test_log_without_a_layer_table_fails(tmp_path):
    k = kit(tmp_path)
    (k / "run/logs/asap7/dp_t29/base/5_1_grt.log").write_text("[INFO GRT-0101] Running extra iterations to remove overflow.\n")
    with pytest.raises(RC.ReclassInputError, match="5_1_grt.log: no final per-layer table"):
        RC.reclass(k, out_path="-")


def test_log_from_another_run_fails(tmp_path):
    k = kit(tmp_path, total=777)
    with pytest.raises(RC.ReclassInputError, match="5_1_grt.log: final Total 777 is not the recorded overflow 8200"):
        RC.reclass(k, out_path="-")


def test_missing_congestion_report_fails(tmp_path):
    k = kit(tmp_path)
    (k / "run/reports/asap7/dp_t29/base/congestion.rpt").unlink()
    with pytest.raises(RC.ReclassInputError, match="congestion report not found"):
        RC.reclass(k, out_path="-")


def test_iteration_stop_reads_its_own_report_not_the_newest(tmp_path):
    k = kit(tmp_path, recorded="5_1_grt.tmp.log", iteration=10)     # iteration stop seen in the GRT log: the record names the log
    rp = k / "run/reports/asap7/dp_t29/base"
    (rp / "congestion-10.rpt").write_text(rpt([(430 + i % 5, 780) for i in range(40)], kind="Vertical"))
    t = time.time()
    os.utime(rp / "congestion-10.rpt", (t - 100, t - 100))
    (rp / "congestion.rpt").write_text("")                          # newer, empty: a later clock-only pass
    out = RC.reclass(k, out_path="-")
    assert out["inputs"]["report"].endswith("congestion-10.rpt") and out["now"]["evidence"].startswith("H 0 V 400"), out


def test_iteration_stop_without_its_report_fails(tmp_path):
    k = kit(tmp_path, recorded="congestion-10.rpt", iteration=10)
    with pytest.raises(RC.ReclassInputError, match=r"tried run/reports/\*\*/congestion-10.rpt"):
        RC.reclass(k, out_path="-")


def test_kit_with_macros_but_no_macros_tsv_refuses(tmp_path):
    k = kit(tmp_path)
    add_macros(k, tsv=False)
    with pytest.raises(RC.ReclassInputError, match=r"macros unknown: .* has no review/macros.tsv but the kit has macros \(macros/blk.lef\)"):
        RC.reclass(k)
    assert json.loads((k / "NEXT_ITERATION.reclass.json").read_text())["now"]["cong_class"] == "UNLOCATED"


def test_config_macro_lefs_count_as_macros(tmp_path):
    k = kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export ADDITIONAL_LEFS = /work/macros/ot_s81_svc_merge_h4.lef\n")
    with pytest.raises(RC.ReclassInputError, match="ADDITIONAL_LEFS /work/macros/ot_s81_svc_merge_h4.lef"):
        RC.reclass(k, out_path="-")


def test_header_only_macros_tsv_with_macro_lefs_refuses(tmp_path):
    k = kit(tmp_path)
    add_macros(k)
    (k / "review/macros.tsv").write_text("name\tmaster\tx0\ty0\tx1\ty1\n")
    with pytest.raises(RC.ReclassInputError, match="holds no macro rows"):
        RC.reclass(k, out_path="-")


def test_macros_file_given_on_the_command_line_is_used(tmp_path):
    k = kit(tmp_path)
    rows = add_macros(k, tsv=False)
    (tmp_path / "dumped.tsv").write_text(rows)
    out = RC.reclass(k, macros=str(tmp_path / "dumped.tsv"), out_path="-")
    assert out["now"]["cong_class"] == "OVER-MACRO" and out["inputs"]["macros"] == str(tmp_path / "dumped.tsv"), out["now"]


def test_kit_macros_tsv_is_used(tmp_path):
    k = kit(tmp_path)
    add_macros(k)
    assert RC.reclass(k, out_path="-")["now"]["cong_class"] == "OVER-MACRO"


def test_cli_exits_2_with_the_reason(tmp_path):
    k = kit(tmp_path, log=None)
    p = subprocess.run([sys.executable, "-I", str(Path(RC.__file__)), str(k), "--out", "-"], capture_output=True, text=True)
    assert p.returncode == 2 and "GRT log not found: tried" in p.stderr and p.stdout == ""
    assert not (k / "NEXT_ITERATION.reclass.json").exists()


@pytest.mark.parametrize("cfg", ["export ADDITIONAL_LEFS += \\\n    /work/macros/big_sram.lef\n",            # continued line
                                 "override export ADDITIONAL_LEFS = /work/macros/big_sram.lef\n",
                                 "export ADDITIONAL_LEFS = $(wildcard /work/macros/*.lef)\n"])
def test_macro_lefs_in_any_config_form_count(tmp_path, cfg):
    k = kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + cfg)
    with pytest.raises(RC.ReclassInputError, match="macros unknown"):
        RC.reclass(k, out_path="-")


@pytest.mark.parametrize("lef", ["/opt/flow/platforms/asap7/lef/asap7sc7p5t_28_SL_1x_220121a.lef", "/work/asap7sc7p5t_28_L_1x_220121a.lef"])
def test_standard_cell_lefs_are_not_macros(tmp_path, lef):
    k = kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export ADDITIONAL_LEFS += %s\n" % lef)
    assert RC.reclass(k, out_path="-")["now"]["cong_class"] == "H-STARVED"


def test_report_comes_from_the_run_dir_of_the_log(tmp_path):
    k = kit(tmp_path)
    other = k / "run/reports/asap7/dp_t29/v2"
    other.mkdir(parents=True)
    (other / "congestion.rpt").write_text("")                     # newer report of another variant
    out = RC.reclass(k, out_path="-")
    assert out["inputs"]["report"].endswith("run/reports/asap7/dp_t29/base/congestion.rpt") and out["now"]["cong_class"] == "H-STARVED"


def test_iteration_report_in_two_run_dirs_is_ambiguous(tmp_path):
    k = kit(tmp_path, iteration=10)
    for d in ("run/reports/asap7/dp_t29/base", "run/reports/asap7/dp_t29/v2"):
        (k / d).mkdir(parents=True, exist_ok=True)
        (k / d / "congestion-10.rpt").write_text(rpt([(430, 780)]))
    with pytest.raises(RC.ReclassInputError, match="ambiguous"):
        RC.reclass(k, out_path="-")


def test_classifier_error_writes_unlocated_and_exits_3(tmp_path):
    k = kit(tmp_path)
    (k / "NEXT_ITERATION.reclass.json").write_text('{"now": {"cong_class": "H-STARVED"}}')     # an older result
    bad = tmp_path / "rules.py"
    bad.write_text(Path(RC.DEFAULT).read_text() + "\ndef cong_classify(f):\n    raise ValueError('odd input')\n")
    p = subprocess.run([sys.executable, "-I", str(Path(RC.__file__)), str(k), "--rules", str(bad)], capture_output=True, text=True)
    assert p.returncode == 3 and "reclass error" in p.stderr
    assert json.loads((k / "NEXT_ITERATION.reclass.json").read_text())["now"]["cong_class"] == "UNLOCATED"


@pytest.mark.parametrize("args", [["--macros"], ["--out"], ["--rules", "--out", "-"]])
def test_cli_option_without_value_prints_usage(tmp_path, args):
    k = kit(tmp_path)
    p = subprocess.run([sys.executable, "-I", str(Path(RC.__file__)), str(k)] + args, capture_output=True, text=True)
    assert p.returncode == 64 and "needs a value" in p.stderr


def test_cli_option_equals_form(tmp_path):
    k = kit(tmp_path)
    p = subprocess.run([sys.executable, "-I", str(Path(RC.__file__)), str(k), "--out=-"], capture_output=True, text=True)
    assert p.returncode == 0 and json.loads(p.stdout)["now"]["cong_class"] == "H-STARVED" and not (k / "NEXT_ITERATION.reclass.json").exists()


@pytest.mark.parametrize("tok", ["/OpenROAD-flow-scripts/flow/platforms/asap7/lef/fakeram_512x128.lef", "$(MACRO_LEFS)"])
def test_platform_macro_lef_or_unresolved_variable_counts(tmp_path, tok):
    k = kit(tmp_path)
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export ADDITIONAL_LEFS += %s\n" % tok)
    with pytest.raises(RC.ReclassInputError, match="macros unknown"):
        RC.reclass(k, out_path="-")


def test_unreadable_rules_or_record_writes_unlocated(tmp_path):
    k = kit(tmp_path)
    (k / "NEXT_ITERATION.reclass.json").write_text('{"now": {"cong_class": "H-STARVED"}}')
    p = subprocess.run([sys.executable, "-I", str(Path(RC.__file__)), str(k), "--rules", str(tmp_path / "missing.py")], capture_output=True, text=True)
    assert p.returncode == 3 and json.loads((k / "NEXT_ITERATION.reclass.json").read_text())["now"]["cong_class"] == "UNLOCATED"
    (k / "NEXT_ITERATION.json").write_text("{trunc")
    with pytest.raises(RC.ReclassError):
        RC.reclass(k)
    assert json.loads((k / "NEXT_ITERATION.reclass.json").read_text())["now"]["cong_class"] == "UNLOCATED"


def test_unwritable_out_keeps_the_refusal_reason(tmp_path):
    k = kit(tmp_path, log=None)
    p = subprocess.run([sys.executable, "-I", str(Path(RC.__file__)), str(k), "--out", str(tmp_path / "nodir/x.json")], capture_output=True, text=True)
    assert p.returncode == 2 and "GRT log not found" in p.stderr and "could not be written" in p.stderr


def test_macro_lef_from_additional_lefs_gives_blocked_layers(tmp_path):
    k = kit(tmp_path)
    rows = add_macros(k, tsv=False)
    (k / "lefs").mkdir()
    (k / "macros/blk.lef").rename(k / "lefs/blk.lef")          # the LEF lives outside macros/, named in config.mk as /work/...
    (k / "config.mk").write_text((k / "config.mk").read_text() + "export ADDITIONAL_LEFS = /work/lefs/blk.lef\n")
    (tmp_path / "dumped.tsv").write_text(rows)
    out = RC.reclass(k, macros=str(tmp_path / "dumped.tsv"), out_path="-")
    assert out["now"]["cong_class"] == "OVER-MACRO" and "obstructs M1,M2,M3,M4,M5" in out["now"]["evidence"], out["now"]


def test_macro_master_without_a_lef_refuses(tmp_path):
    k = kit(tmp_path)
    rows = add_macros(k)
    (k / "review/macros.tsv").write_text(rows.replace("\tblk\t", "\tghost\t"))
    with pytest.raises(RC.ReclassInputError, match="no LEF for macro masters ghost"):
        RC.reclass(k, out_path="-")


def test_newer_empty_report_is_not_used(tmp_path):
    k = kit(tmp_path)
    rp = k / "run/reports/asap7/dp_t29/base"
    log = k / "run/logs/asap7/dp_t29/base/5_1_grt.log"
    t = time.time()
    os.utime(log, (t - 1000, t - 1000))
    os.utime(rp / "congestion.rpt", (t - 1100, t - 1100))
    (rp / "congestion-1.rpt").write_text("")                              # a later clock-only pass
    out = RC.reclass(k, out_path="-")
    assert out["inputs"]["report"].endswith("/congestion.rpt") and out["now"]["cong_class"] == "H-STARVED"


def test_route_and_pack_features_follow_the_found_log_and_report(tmp_path):
    R = RC.load_rules(RC.DEFAULT)
    k = kit(tmp_path, log="5_1_grt.tmp.log", logdir="run/reports/asap7/dp_t29/v2")      # log only next to the v2 reports
    (k / "run/logs/asap7/dp_t29/v2").mkdir(parents=True)
    (k / "run/logs/asap7/dp_t29/v2/5_2_route.log").write_text("Completing 100% with 900000 violations\n")
    base = k / "run/reports/asap7/dp_t29/base"
    base.mkdir(parents=True)
    (base / "pack_check_1.json").write_text('{"verdict": "PACKED"}')                    # another run's verdict
    ni = json.loads((k / "NEXT_ITERATION.json").read_text())
    dec, used = RC.resolve(k, ni, R)
    f = R.cong_features(str(k), dec)
    assert f["drt0"] == 900000 and "pack" not in f and used["report"].endswith("v2/congestion.rpt")


def write_cache(k, rows, design="dp_t29"):
    """CONG-MACROS-UNKNOWN 12-16: what grt183_make.sh's `failfast_rules.py cong-macros` leaves before the GRT (the placed ODB's macros)"""
    res = k / "run/results/asap7" / design / "base"
    res.mkdir(parents=True, exist_ok=True)
    (res / "3_place.odb").write_bytes(b"odb")
    st = (res / "3_place.odb").stat()
    (res / "ot_cong_macros.tsv").write_text("# odb 3_place.odb %d %d\n" % (st.st_mtime_ns, st.st_size) + rows)
    return res / "ot_cong_macros.tsv"


def test_cache_written_in_the_container_is_current_on_the_host(tmp_path):
    # the container sees the kit as /work; the stamp is the ODB's name, mtime and size, so the host path reads the same cache
    k = kit(tmp_path)
    cache = write_cache(k, add_macros(k, tsv=False))
    head = cache.read_text().splitlines()[0]
    assert head.startswith("# odb 3_place.odb ") and "/work" not in head and str(k) not in head
    assert RC.reclass(k, out_path="-")["now"]["cong_class"] == "OVER-MACRO"


def test_measured_zero_cache_is_classified_like_the_in_kit_judge(tmp_path):
    k = kit(tmp_path)
    add_macros(k, tsv=False)
    write_cache(k, "name\tmaster\tx0\ty0\tx1\ty1\n")      # macro LEFs, no block instance in the placed design
    assert RC.reclass(k, out_path="-")["now"]["cong_class"] == "H-STARVED"


def test_stop_log_in_a_subdir_of_the_run_dir_finds_the_cache(tmp_path):
    k = kit(tmp_path, logdir="run/logs/asap7/dp_t29/base/attempt1")
    cache = write_cache(k, add_macros(k, tsv=False))
    out = RC.reclass(k, out_path="-")
    assert out["now"]["cong_class"] == "OVER-MACRO" and out["inputs"]["macros"].startswith(str(cache)), out


def test_current_macro_cache_is_used_and_named(tmp_path):
    k = kit(tmp_path)
    cache = write_cache(k, add_macros(k, tsv=False))
    out = RC.reclass(k, out_path="-")
    assert out["now"]["cong_class"] == "OVER-MACRO" and out["inputs"]["macros"].startswith(str(cache)), out


def test_header_only_macros_tsv_uses_the_cache_and_names_it(tmp_path):
    k = kit(tmp_path)
    cache = write_cache(k, add_macros(k))
    (k / "review/macros.tsv").write_text("name\tmaster\tx0\ty0\tx1\ty1\n")
    out = RC.reclass(k, out_path="-")
    assert out["now"]["cong_class"] == "OVER-MACRO" and out["inputs"]["macros"].startswith(str(cache)), out


def test_stale_macro_cache_refuses(tmp_path):
    k = kit(tmp_path)
    cache = write_cache(k, add_macros(k, tsv=False))
    (cache.parent / "3_place.odb").write_bytes(b"placed again")
    with pytest.raises(RC.ReclassInputError, match="macros unknown"):
        RC.reclass(k, out_path="-")
