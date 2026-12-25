"""COUNT-INTEG-2 12-06: the SIGN-RATE '+1 ... signed off' line is written only when the hourly counter would count the record."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import autopilot as AP  # noqa: E402
import merged_drc_gate as G  # noqa: E402

SHA = "a" * 64


def so(verdict="SIGNED", merged=None, libs=("qfd_tile_nk_a0c_tt.lib",), generated="2026-12-06T01:16:01-08:00"):
    return {"path": "/k/signoff/signoff.json", "verdict": verdict, "record_sha": SHA,
            "mgd": {"generated": generated, "checks": {"merged_gds_drc": merged},
                    "corners": {"tt": {"macro_libs": list(libs)}}}}


def verdicts(tmp_path, *rows):
    d = tmp_path / "lanes"
    d.mkdir(exist_ok=True)
    (d / "MERGED-DRC.tsv").write_text("".join("\t".join(r) + "\n" for r in rows))
    return tmp_path


def test_signed_without_hard_macros_counts(tmp_path):
    assert AP.sign_rate_not_counted(so(libs=("ot_sram_1r1w_32x128_m1_tt.lib",)), "h", verdicts(tmp_path)) == ""


def test_not_signed_record_is_an_event(tmp_path):
    why = AP.sign_rate_not_counted(so("NOT SIGNED", {"verdict": "NOT RUN"}), "h", verdicts(tmp_path))
    assert why == "record verdict NOT SIGNED"


def test_signed_with_open_merged_drc_and_no_pass_row_is_an_event(tmp_path):
    why = AP.sign_rate_not_counted(so("SIGNED", {"verdict": "NOT RUN"}), "h", verdicts(tmp_path))
    assert why.startswith("merged DRC NOT RUN, no PASS row")


def test_hard_core_record_after_cutover_needs_a_pass_row(tmp_path):
    assert AP.sign_rate_not_counted(so(), "h", verdicts(tmp_path)) != ""
    row = ("b" * 64, SHA, "-", "qwen_compute", "x", "PASS", "nested_logic=filled", "2026-12-06")
    assert AP.sign_rate_not_counted(so(), "h", verdicts(tmp_path, row)) == ""


def test_pass_row_by_signoff_dir_identity(tmp_path):
    row = ("b" * 64, "c" * 64, "h:/k/signoff/", "qwen_compute", "x", "PASS", "", "2026-12-06")
    assert AP.sign_rate_not_counted(so("SIGNED", {"verdict": "NOT RUN"}), "h", verdicts(tmp_path, row)) == ""


def test_later_fail_cancels_the_pass_row(tmp_path):
    odb = "b" * 64
    rows = [(odb, SHA, "-", "d", "x", "PASS", "", "2026-12-06"), (odb, "d" * 64, "-", "d", "x", "FAIL", "", "2026-12-06")]
    assert AP.sign_rate_not_counted(so(), "h", verdicts(tmp_path, *rows)) != ""


def test_old_probe_result_without_mgd_keeps_old_text(tmp_path):
    assert AP.sign_rate_not_counted({"verdict": "SIGNED", "path": "/k/signoff/signoff.json"}, "h", verdicts(tmp_path)) == ""


def test_probe_script_still_compiles_and_emits_the_fields():
    src = AP.PROBE_CLIENT if hasattr(AP, "PROBE_CLIENT") else ""
    probes = [v for k, v in vars(AP).items() if isinstance(v, str) and "record_sha" in v and "AP_JSON" in v]
    assert probes, "probe string with record_sha not found"
    for p in probes:
        compile(p, "probe", "exec")
